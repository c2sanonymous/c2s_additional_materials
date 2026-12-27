from __future__ import annotations

import logging
import os
import time
from dataclasses import dataclass
from functools import cache
from typing import Any, Callable, TypeVar

from agno.agent import Agent
from agno.exceptions import ModelProviderError
from agno.models.openai.like import OpenAILike
from agno.models.openrouter import OpenRouter
from jinja2 import Environment

from ...invention.inventor.llm_agent import OpenRouterAgent, read_openrouter_max_tokens
from ...invention.inventor.llm_history import HistorySession
from .llm_usage import (
    json_safe,
    merge_token_usage,
    normalize_token_usage,
    request_elapsed_seconds,
    request_record,
)
from .prompts import CORRECTION_PROMPT_TEMPLATE, SYSTEM_PROMPT


LOGGER = logging.getLogger(__name__)
MAX_GENERATION_ATTEMPTS = 5
REQUEST_TIMEOUT_SECONDS = 3600
ResponseT = TypeVar("ResponseT")
CONTEXT_ERROR_MARKERS = ("context", "token", "maximum length", "too long", "request too large")
TIMEOUT_ERROR_MARKERS = ("timeout", "timed out", "readtimeout", "read timeout")
REASONING_EFFORT = "high"
EXPERIMENT_MODELS = {
    "deepseek-flash",
    "deepseek-v4.1-flash",
    "deepseek-v4.1-flash-1017",
    "gpt-5.6-terra",
    "claude-sonnet-5",
}


class LLMGenerationError(RuntimeError):
    """Generation failure that preserves usage from completed LLM requests."""

    def __init__(
        self,
        message: str,
        *,
        token_usage: dict[str, Any] | None = None,
        request_history: list[dict[str, Any]] | None = None,
    ) -> None:
        super().__init__(message)
        self.token_usage = token_usage or {}
        self.request_history = request_history or []


class ContextLimitError(LLMGenerationError):
    """Raised when the configured model rejects a prompt due to context size."""


class ConstraintDeadlineExceeded(TimeoutError):
    """Raised when one constraint exhausts its shared generation budget."""


def _remaining_deadline_seconds(deadline: float) -> float:
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise ConstraintDeadlineExceeded(
            f"LLM constraint generation timed out after {REQUEST_TIMEOUT_SECONDS} seconds."
        )
    return remaining


@dataclass
class LLMResponse:
    content: Any
    token_usage: dict[str, Any]
    raw_token_usage: Any


@dataclass
class ValidationFeedback:
    """A missing correction prompt ends the current synthesis attempt."""

    error: str
    prompt: str | None


class AgnoClient:
    def __init__(self, agent: Agent) -> None:
        self.agent = agent

    def run(
        self,
        prompt: str,
        response_model: type[ResponseT],
        deadline: float,
        *,
        history_session: HistorySession | None = None,
    ) -> LLMResponse:
        self.agent.response_model = response_model
        messages = history_session.request_messages(prompt) if history_session is not None else None
        # Agno caches the SDK client, so pass the remaining time on each request.
        self.agent.model.request_params["timeout"] = _remaining_deadline_seconds(deadline)
        if messages is None:
            response = self.agent.run(prompt, stream=False)
        else:
            response = self.agent.run(None, messages=messages, stream=False)
        _remaining_deadline_seconds(deadline)
        if history_session is not None:
            history_session.record_exchange(prompt, response.content)
        metrics = getattr(response, "metrics", None)
        return LLMResponse(
            content=response.content,
            token_usage=normalize_token_usage(metrics),
            raw_token_usage=json_safe(metrics),
        )


@cache
def _warn_once_about_reasoning_effort(model_id: str) -> None:
    LOGGER.warning(
        "LLM-Direct defaults to a reasoning effort of '%s'. Please ensure that '%s' supports this setting.",
        REASONING_EFFORT,
        model_id,
    )


def _read_model_config() -> tuple[str, str]:
    model_config = os.getenv("LLM_MODEL") or os.getenv("C2S_MODEL", "")
    provider, _, model_id = model_config.partition(":")
    if provider.lower() not in {"ds", "openrouter"} or not model_id:
        raise ValueError("Set LLM_MODEL or C2S_MODEL to ds:<model_id> or openrouter:<model_id>.")
    model_name = model_id.partition(":")[0].rsplit("/", 1)[-1].lower()
    if model_name not in EXPERIMENT_MODELS:
        _warn_once_about_reasoning_effort(model_id)
    return provider.lower(), model_id


def model_settings() -> dict[str, str]:
    provider, model_id = _read_model_config()
    if provider == "openrouter":
        read_openrouter_max_tokens()
    return {
        "model": f"{provider}:{model_id}",
        "reasoning_effort": REASONING_EFFORT,
        "effective_reasoning_effort": REASONING_EFFORT,
    }


def create_client(instructions: str = SYSTEM_PROMPT, *, add_history_to_messages: bool = True) -> AgnoClient:
    provider, model_id = _read_model_config()
    api_key = os.getenv("LLM_API_KEY") or os.getenv("C2S_API_KEY")
    if not api_key:
        raise RuntimeError("Set LLM_API_KEY or C2S_API_KEY.")

    if provider == "ds":
        model = OpenAILike(
            base_url="https://api.deepseek.com",
            id=model_id,
            api_key=api_key,
            max_retries=0,
            temperature=1.0,
            reasoning_effort=REASONING_EFFORT,
            request_params={"extra_body": {"thinking": {"type": "enabled"}}},
        )
    else:
        model = OpenRouter(
            id=model_id,
            api_key=api_key,
            max_retries=0,
            temperature=1.0,
            max_tokens=read_openrouter_max_tokens(),
            request_params={"extra_body": {"reasoning": {"effort": REASONING_EFFORT}}},
        )

    agent_class = OpenRouterAgent if provider == "openrouter" else Agent
    return AgnoClient(
        agent_class(
            model=model,
            instructions=instructions,
            add_history_to_messages=add_history_to_messages,
            num_history_responses=1000,
            use_json_mode=True,
            telemetry=False,
        )
    )


def is_context_error(exc: Exception) -> bool:
    if isinstance(exc, ModelProviderError):
        if exc.status_code == 413:
            return True
        if exc.status_code not in (400, 422):
            return False
    message = str(exc).lower()
    return any(marker in message for marker in CONTEXT_ERROR_MARKERS)


def is_timeout_error(exc: Exception) -> bool:
    message = f"{type(exc).__name__}: {exc}".lower()
    return any(marker in message for marker in TIMEOUT_ERROR_MARKERS)


class GenerationSession:
    """Track requests across the phases and conversations of one synthesis attempt."""

    def __init__(self, deadline: float) -> None:
        self.deadline = deadline
        self.start_new_conversation()
        self.token_usage: dict[str, Any] = {}
        self.request_history: list[dict[str, Any]] = []

    def start_new_conversation(self) -> None:
        self.client = create_client(add_history_to_messages=False)

    def failure(self, message: str, error_type: type[LLMGenerationError] = LLMGenerationError) -> LLMGenerationError:
        return error_type(message, token_usage=self.token_usage, request_history=self.request_history)

    def _request_with_retries(
        self,
        prompt: str,
        response_model: type[ResponseT],
        history_session: HistorySession,
        attempt: int,
        data_rows_requested: int | None,
    ) -> tuple[LLMResponse, float]:
        """Retry the same request without consuming another phase attempt."""
        transport_retry = 0
        retry_delay = 2.0
        while True:
            started_at = time.monotonic()
            budget = self.deadline - started_at
            if budget <= 0:
                raise self.failure(f"LLM constraint generation timed out after {REQUEST_TIMEOUT_SECONDS} seconds.")
            try:
                response = self.client.run(prompt, response_model, self.deadline, history_session=history_session)
                return response, request_elapsed_seconds(started_at, budget)
            except Exception as exc:
                elapsed = request_elapsed_seconds(started_at, budget)
                if isinstance(exc, ModelProviderError) and (exc.status_code in (408, 409, 425, 429) or 500 <= exc.status_code < 600):
                    transport_retry += 1
                    delay = min(retry_delay, max(0.0, self.deadline - time.monotonic()))
                    self.request_history.append(request_record(
                        phase=history_session.name,
                        attempt=attempt,
                        data_rows_requested=data_rows_requested,
                        status="http_524" if exc.status_code == 524 else "transport_error",
                        error=str(exc),
                        elapsed_seconds=elapsed,
                        transport_retry=transport_retry,
                        retry_delay_seconds=delay,
                    ))
                    LOGGER.warning("LLM request failed (%s). Retrying in %gs: %s", exc.status_code, delay, exc)
                    time.sleep(delay)
                    retry_delay = min(2 * retry_delay, 30.0)
                    continue
                if is_timeout_error(exc):
                    status = "timeout"
                elif is_context_error(exc):
                    status = "context_limit"
                else:
                    status = "request_failed"
                self.request_history.append(request_record(
                    phase=history_session.name,
                    attempt=attempt,
                    data_rows_requested=data_rows_requested,
                    status=status,
                    error=str(exc),
                    elapsed_seconds=elapsed,
                ))
                if status == "context_limit":
                    raise self.failure(str(exc), ContextLimitError) from exc
                raise self.failure(f"LLM request failed: {exc}") from exc

    def request_phase(
        self,
        *,
        history_session: HistorySession,
        response_model: type[ResponseT],
        initial_prompt: str,
        validate: Callable[[ResponseT], str | ValidationFeedback | None],
        schema_error_prompt: str | None = None,
        data_rows_requested: int | None = None,
    ) -> ResponseT:
        phase = history_session.name
        history_session.mark_initial_prompt(initial_prompt)
        prompt = initial_prompt
        last_error = ""
        for attempt in range(1, MAX_GENERATION_ATTEMPTS + 1):
            LOGGER.info("Requesting %s attempt %s/%s", response_model.__name__, attempt, MAX_GENERATION_ATTEMPTS)
            response, elapsed = self._request_with_retries(
                prompt, response_model, history_session, attempt, data_rows_requested
            )
            self.token_usage = merge_token_usage(self.token_usage, response.token_usage)
            content = response.content
            retry_prompt = None
            retryable = True
            if isinstance(content, response_model):
                feedback = validate(content)
                if isinstance(feedback, ValidationFeedback):
                    validation_error = feedback.error
                    retry_prompt = feedback.prompt
                    retryable = retry_prompt is not None
                else:
                    validation_error = feedback
                status = "accepted" if validation_error is None else "validation_failed"
            else:
                status = "schema_failed"
                retry_prompt = schema_error_prompt
                validation_error = (
                    "The response did not match the required JSON schema. "
                    f"Received type: {type(content).__name__}."
                )
            self.request_history.append(request_record(
                phase=phase,
                attempt=attempt,
                data_rows_requested=data_rows_requested,
                status=status,
                token_usage=response.token_usage,
                raw_usage=response.raw_token_usage,
                error=validation_error,
                elapsed_seconds=elapsed,
            ))
            if validation_error is None:
                LOGGER.info(
                    "%s accepted on attempt %s/%s (%.2fs)",
                    response_model.__name__, attempt, MAX_GENERATION_ATTEMPTS, elapsed,
                )
                return content
            if not retryable:
                raise self.failure(validation_error)
            last_error = validation_error
            LOGGER.warning(
                "%s attempt %s/%s failed (%.2fs): %s",
                response_model.__name__, attempt, MAX_GENERATION_ATTEMPTS, elapsed, last_error,
            )
            prompt = retry_prompt if retry_prompt is not None else self._render_correction_prompt(last_error)

        raise self.failure(
            f"LLM failed to generate a valid {response_model.__name__} response. "
            f"Last error: {last_error}"
        )

    def _render_correction_prompt(self, error: str) -> str:
        return Environment(trim_blocks=True, lstrip_blocks=True).from_string(CORRECTION_PROMPT_TEMPLATE).render(
            error=error
        )
