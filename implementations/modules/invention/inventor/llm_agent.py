from __future__ import annotations

import json
import os
import re
import time
from contextlib import contextmanager
from dataclasses import replace
from functools import cache
from types import SimpleNamespace
from typing import Any, Iterator

from agno.agent import Agent
from agno.agent.metrics import SessionMetrics
from agno.exceptions import ModelProviderError
from agno.models.message import Message
from agno.models.openai.like import OpenAILike
from agno.models.openrouter import OpenRouter
from openai import APIConnectionError, APIStatusError

from ...utils import SYNTHESIS_TIMEOUT_SECONDS, log_error, log_info, log_warning
from .. import LOGGER_NAME
from .prompts import SYSTEM_PROMPT
from .llm_history import HistorySession
from .llm_usage import (
    ModelConfig,
    UsageTracker,
    normalize_token_usage,
    plain_usage_value,
)


REASONING_EFFORT = "high"
THINKING_ONLY_MODEL = "deepseek-v3.2"
EXPERIMENT_MODELS = {
    THINKING_ONLY_MODEL,
    "deepseek-flash",
    "deepseek-v4.1-flash",
    "deepseek-v4.1-flash-1017",
    "gpt-5.6-terra",
    "claude-sonnet-5",
}


# ---------------------------------------------------------------------------
# Agno agent wrappers
# ---------------------------------------------------------------------------

class OpenRouterAgent(Agent):
    def calculate_session_metrics(self, messages: list[Message]) -> SessionMetrics:
        # Agno 1.2.16 sums token details as numbers. Preserve nested details on the original messages.
        session_messages = []
        for message in messages:
            metrics = message.metrics
            if metrics is not None:
                updates = {}
                for field in ("prompt_tokens_details", "completion_tokens_details"):
                    details = getattr(metrics, field)
                    if not details:
                        continue
                    numeric = {key: value for key, value in details.items() if isinstance(value, (int, float))}
                    if len(numeric) != len(details):
                        updates[field] = numeric
                if updates:
                    message = message.model_copy(update={"metrics": replace(metrics, **updates)})
            session_messages.append(message)
        return super().calculate_session_metrics(session_messages)


class UsageTrackingAgent:
    def __init__(self, agent: Agent, tracker: UsageTracker) -> None:
        self.agent = agent
        self.tracker = tracker
        self.deadline = time.monotonic() + SYNTHESIS_TIMEOUT_SECONDS

    @property
    def response_model(self) -> Any:
        return self.agent.response_model

    @response_model.setter
    def response_model(self, value: Any) -> None:
        self.agent.response_model = value

    def run(self, prompt: str, *args: Any, **kwargs: Any) -> Any:
        history_session = _pop_history_session(kwargs)
        response = _run_with_retries(self, prompt, history_session, *args, **kwargs)
        if history_session is not None:
            history_session.record_exchange(prompt, response.content)
        return response


class PromptOnlyAgent:
    def __init__(self, agent: Agent, tracker: UsageTracker) -> None:
        self.agent = agent
        self.tracker = tracker
        self.deadline = time.monotonic() + SYNTHESIS_TIMEOUT_SECONDS
        self.response_model = None

    def run(self, prompt: str, *args: Any, **kwargs: Any) -> Any:
        history_session = _pop_history_session(kwargs)
        if self.response_model is None:
            response = _run_with_retries(self, prompt, history_session, *args, **kwargs)
            if history_session is not None:
                history_session.record_exchange(prompt, response.content)
            return response

        schema = json.dumps(self.response_model.model_json_schema(), ensure_ascii=False)
        prompt_with_schema = (
            f"{prompt}\n\n"
            "Return only one valid JSON object. Do not wrap it in Markdown. "
            f"The JSON object must satisfy this schema:\n{schema}"
        )
        response = _run_with_retries(self, prompt_with_schema, history_session, *args, **kwargs)
        raw_content = response.content
        try:
            parsed = json.loads(_extract_json_object(str(raw_content)))
            content = self.response_model.model_validate(parsed)
        except Exception:
            # Schema parsing failures are model-output errors, not transport errors.
            # Return raw content so the phase-level retry logic can issue a correction prompt.
            content = raw_content
        if history_session is not None:
            history_session.record_exchange(prompt_with_schema, content)

        try:
            response.content = content
            return response
        except Exception:
            return SimpleNamespace(content=content)


# ---------------------------------------------------------------------------
# Request retries and accounting
# ---------------------------------------------------------------------------

def _is_transport_error(exc: Exception) -> bool:
    if not isinstance(exc, ModelProviderError):
        return False
    # Agno also wraps local errors (e.g., schema parsing failures) as HTTP 502.
    if exc.status_code == 502 and exc.__cause__ is not None:
        return isinstance(exc.__cause__, (APIConnectionError, APIStatusError))
    return exc.status_code in (408, 409, 425, 429) or 500 <= exc.status_code < 600


def _remaining_seconds(deadline: float) -> float:
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError(f"Template synthesis timed out after {SYNTHESIS_TIMEOUT_SECONDS} seconds.")
    return remaining


def _run_with_retries(
    wrapper: UsageTrackingAgent | PromptOnlyAgent,
    prompt: str,
    history_session: HistorySession | None,
    *args: Any,
    **kwargs: Any,
) -> Any:
    """Retry the same request within the template budget without advancing the phase."""
    agent = wrapper.agent
    response_model = _response_model_name(wrapper.response_model)
    retry_delay = 2.0
    while True:
        # Agno caches the SDK client. Set the timeout on each individual request.
        agent.model.request_params["timeout"] = _remaining_seconds(wrapper.deadline)
        try:
            if history_session is None:
                response = agent.run(prompt, *args, **kwargs)
            else:
                request_messages = history_session.request_messages(prompt)
                with _without_internal_history(agent):
                    response = agent.run(None, *args, messages=request_messages, **kwargs)
        except Exception as exc:
            retryable = _is_transport_error(exc)
            # The SDK can attach a completion even when it cannot parse the response.
            completion = getattr(exc.__cause__ or exc, "completion", None)
            raw_usage = plain_usage_value(getattr(completion, "usage", None))
            wrapper.tracker.record(
                response_model=response_model,
                status="transport_error" if retryable else "failed",
                token_usage=normalize_token_usage(raw_usage),
                raw_usage=raw_usage,
                error=str(exc),
            )
            if not retryable:
                if history_session is not None:
                    history_session.record_user_only(prompt)
                raise

            delay = min(retry_delay, _remaining_seconds(wrapper.deadline))
            log_warning(LOGGER_NAME, f"LLM request failed. Retrying in {delay:g}s: {exc}")
            time.sleep(delay)
            retry_delay = min(2 * retry_delay, 30.0)
            continue

        raw_usage = plain_usage_value(getattr(response, "metrics", None))
        wrapper.tracker.record(
            response_model=response_model,
            status="succeeded",
            token_usage=normalize_token_usage(raw_usage),
            raw_usage=raw_usage,
        )
        _remaining_seconds(wrapper.deadline)
        return response


# ---------------------------------------------------------------------------
# History message boundary
# ---------------------------------------------------------------------------

def _pop_history_session(kwargs: dict[str, Any]) -> HistorySession | None:
    history_session = kwargs.pop("history_session", None)
    if history_session is not None and not isinstance(history_session, HistorySession):
        raise TypeError("history_session must be a HistorySession.")
    return history_session


@contextmanager
def _without_internal_history(agent: Agent) -> Iterator[None]:
    original = agent.add_history_to_messages
    agent.add_history_to_messages = False
    try:
        yield
    finally:
        agent.add_history_to_messages = original


# ---------------------------------------------------------------------------
# Public construction and usage collection
# ---------------------------------------------------------------------------

def init_agent() -> Any | None:
    model = _read_model_config()
    if model is None:
        return None

    api_key = os.getenv("C2S_API_KEY")
    if not api_key:
        log_error(
            LOGGER_NAME,
            "C2S_API_KEY environment variable is not set. "
            "Please set it with: export C2S_API_KEY='your-api-key'",
        )
        return None

    tracker = UsageTracker(model)
    log_info(
        LOGGER_NAME,
        f"C2S using model {model.config} "
        f"(provider={model.provider}, model_id={model.model_id})",
    )
    log_info(LOGGER_NAME, f"C2S LLM output mode: {model.output_mode}")
    if model.reasoning_effort is None:
        log_info(LOGGER_NAME, "C2S uses thinking mode without setting a reasoning effort for DeepSeek-V3.2.")
    else:
        log_info(LOGGER_NAME, f"C2S LLM reasoning effort: {model.reasoning_effort}")

    if model.provider == "ds":
        llm_model = OpenAILike(
            base_url="https://api.deepseek.com",
            id=model.model_id,
            api_key=api_key,
            max_retries=0,
            temperature=1.0,
            reasoning_effort=model.reasoning_effort,
            request_params={"extra_body": {"thinking": {"type": "enabled"}}},
        )
    else:
        reasoning = {"enabled": True} if model.reasoning_effort is None else {"effort": model.reasoning_effort}
        llm_model = OpenRouter(
            api_key=api_key,
            id=model.model_id,
            max_retries=0,
            temperature=1.0,
            max_tokens=read_openrouter_max_tokens(),
            request_params={"extra_body": {"reasoning": reasoning}},
        )

    agent_class = OpenRouterAgent if model.provider == "openrouter" else Agent
    if model.output_mode == "json":
        agent = agent_class(
            debug_mode=True,
            instructions=SYSTEM_PROMPT,
            model=llm_model,
            add_history_to_messages=True,
            num_history_responses=1000,
            use_json_mode=True,
            structured_outputs=None,
        )
        return UsageTrackingAgent(agent, tracker)

    base_agent = agent_class(
        debug_mode=True,
        instructions=SYSTEM_PROMPT,
        model=llm_model,
        add_history_to_messages=True,
        num_history_responses=1000,
        use_json_mode=False,
        structured_outputs=False,
    )
    return PromptOnlyAgent(base_agent, tracker)


def collect_agent_usage(agent: Any) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any] | None]:
    tracker = getattr(agent, "tracker", None)
    if tracker is None:
        return {}, [], None
    model = {
        "provider": tracker.model.provider,
        "model_id": tracker.model.model_id,
        "config": tracker.model.config,
        "output_mode": tracker.model.output_mode,
        "reasoning_effort": tracker.model.reasoning_effort,
        "effective_reasoning_effort": tracker.model.reasoning_effort,
    }
    return tracker.token_usage(), tracker.request_history(), model


# ---------------------------------------------------------------------------
# Model configuration
# ---------------------------------------------------------------------------

def read_openrouter_max_tokens() -> int:
    value = os.getenv("C2S_MAX_TOKENS", "").strip()
    if not value.isdecimal() or int(value) < 1:
        raise ValueError("OpenRouter requires a positive integer for C2S_MAX_TOKENS (e.g., export C2S_MAX_TOKENS=16384).")
    return int(value)


@cache
def _warn_once_about_reasoning_effort(model_id: str) -> None:
    log_warning(
        LOGGER_NAME,
        f"C2S defaults to a reasoning effort of '{REASONING_EFFORT}'. Please ensure that '{model_id}' supports this setting.",
    )


def _read_model_config() -> ModelConfig | None:
    c2s_model = os.getenv("C2S_MODEL", "")
    provider, _, model_id = c2s_model.partition(":")
    provider = provider.lower()
    if provider not in {"ds", "openrouter"} or not model_id.strip():
        log_error(LOGGER_NAME, "Set C2S_MODEL to ds:<model_id> or openrouter:<model_id>.")
        return None

    output_mode = os.getenv("C2S_LLM_OUTPUT_MODE")
    if not output_mode:
        log_error(
            LOGGER_NAME,
            "C2S_LLM_OUTPUT_MODE environment variable is not set. "
            "Set C2S_LLM_OUTPUT_MODE to 'json' or 'prompt'.",
        )
        return None

    normalized_output_mode = output_mode.strip().lower()
    if normalized_output_mode not in {"json", "prompt"}:
        log_error(
            LOGGER_NAME,
            f"Invalid C2S_LLM_OUTPUT_MODE: '{output_mode}'. "
            "Expected 'json' or 'prompt'.",
        )
        return None

    model_name = model_id.partition(":")[0].rsplit("/", 1)[-1].lower()
    if model_name not in EXPERIMENT_MODELS:
        _warn_once_about_reasoning_effort(model_id)

    return ModelConfig(
        config=c2s_model,
        provider=provider,
        model_id=model_id,
        output_mode=normalized_output_mode,
        reasoning_effort=None if model_name == THINKING_ONLY_MODEL else REASONING_EFFORT,
    )


def _response_model_name(response_model: Any) -> str | None:
    if response_model is None:
        return None
    return getattr(response_model, "__name__", str(response_model))


# ---------------------------------------------------------------------------
# Response parsing helpers
# ---------------------------------------------------------------------------

def _extract_json_object(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = re.sub(r"^```(?:json)?\s*", "", stripped)
        stripped = re.sub(r"\s*```$", "", stripped)
    if stripped.startswith("{") and stripped.endswith("}"):
        return stripped
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ValueError("No JSON object found in LLM response.")
    return stripped[start : end + 1]
