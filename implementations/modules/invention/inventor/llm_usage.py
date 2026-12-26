from __future__ import annotations

from dataclasses import dataclass
from typing import Any


# ---------------------------------------------------------------------------
# Model metadata and request-level accounting
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ModelConfig:
    config: str
    provider: str
    model_id: str
    output_mode: str
    reasoning_effort: str | None


class UsageTracker:
    def __init__(self, model: ModelConfig) -> None:
        self.model = model
        self.requests: list[dict[str, Any]] = []

    def record(
        self,
        *,
        response_model: str | None,
        status: str,
        token_usage: dict[str, Any] | None,
        raw_usage: Any = None,
        error: str | None = None,
    ) -> None:
        record: dict[str, Any] = {
            "request_index": len(self.requests) + 1,
            "response_model": response_model,
            "status": status,
            "token_usage": token_usage or {},
        }
        if raw_usage not in (None, {}):
            record["raw_usage"] = json_safe(raw_usage)
        if error:
            record["error"] = str(error)
        self.requests.append(record)

    def token_usage(self) -> dict[str, Any]:
        return merge_token_usage(*(record.get("token_usage", {}) for record in self.requests))

    def request_history(self) -> list[dict[str, Any]]:
        return list(self.requests)


# ---------------------------------------------------------------------------
# Public usage normalization API
# ---------------------------------------------------------------------------

def plain_usage_value(value: Any) -> Any:
    if hasattr(value, "model_dump"):
        return value.model_dump()
    if hasattr(value, "__dict__") and not isinstance(value, (str, bytes)):
        return vars(value)
    return value


def json_safe(value: Any) -> Any:
    value = plain_usage_value(value)
    if isinstance(value, dict):
        return {str(key): json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    if isinstance(value, tuple):
        return [json_safe(item) for item in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def normalize_token_usage(metrics: Any) -> dict[str, Any]:
    if metrics is None:
        return {}

    prompt_tokens = _metric_number(metrics, "prompt_tokens")
    completion_tokens = _metric_number(metrics, "completion_tokens")
    input_tokens = _metric_number(metrics, "input_tokens") or prompt_tokens
    output_tokens = _metric_number(metrics, "output_tokens") or completion_tokens
    if prompt_tokens == 0:
        prompt_tokens = input_tokens
    if completion_tokens == 0:
        completion_tokens = output_tokens
    total_tokens = _metric_number(metrics, "total_tokens") or input_tokens + output_tokens
    cache_creation_input_tokens = _metric_number(metrics, "cache_creation_input_tokens")
    cache_write_tokens = (
        _metric_number(metrics, "cache_write_tokens")
        or _nested_metric_number(metrics, "input_tokens_details", "cache_write_tokens")
    )
    cache_read_input_tokens = _metric_number(metrics, "cache_read_input_tokens")
    cached_tokens = (
        _metric_number(metrics, "cached_tokens")
        or _nested_metric_number(metrics, "prompt_tokens_details", "cached_tokens")
        or _nested_metric_number(metrics, "input_tokens_details", "cached_tokens")
    )
    reasoning_tokens = (
        _metric_number(metrics, "reasoning_tokens")
        or _nested_metric_number(metrics, "completion_tokens_details", "reasoning_tokens")
        or _nested_metric_number(metrics, "output_tokens_details", "reasoning_tokens")
    )

    usage: dict[str, Any] = {
        "input": {
            "total_tokens": input_tokens,
            "details": {
                "prompt_tokens": prompt_tokens if prompt_tokens != input_tokens else 0,
                "cache_creation_input_tokens": cache_creation_input_tokens,
                "cache_write_tokens": cache_write_tokens,
                "cache_read_input_tokens": cache_read_input_tokens,
                "cached_tokens": cached_tokens,
            },
        },
        "output": {
            "total_tokens": output_tokens,
            "details": {
                "completion_tokens": completion_tokens if completion_tokens != output_tokens else 0,
                "reasoning_tokens": reasoning_tokens,
            },
        },
        "total_tokens": total_tokens,
    }
    return _prune_empty_usage(usage)


def merge_token_usage(*items: dict[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for item in items:
        if isinstance(item, dict):
            _merge_nested_numbers(merged, _nest_token_usage(item))
    return _prune_empty_usage(merged)


# ---------------------------------------------------------------------------
# Usage normalization internals
# ---------------------------------------------------------------------------

def _metric_number(metrics: Any, key: str) -> int:
    value = _current_metric_value(metrics, key)
    number = _current_number(value)
    return number if number is not None else 0


def _nested_metric_number(metrics: Any, parent_key: str, child_key: str) -> int:
    parent = _current_metric_value(metrics, parent_key)
    value = _current_metric_value(parent, child_key)
    number = _current_number(value)
    return number if number is not None else 0


def _current_metric_value(metrics: Any, key: str) -> Any:
    metrics = plain_usage_value(metrics)
    if metrics is None:
        return None
    if isinstance(metrics, list):
        for item in reversed(metrics):
            value = _current_metric_value(item, key)
            if value is not None:
                return value
        return None
    if isinstance(metrics, dict):
        if key not in metrics:
            return None
        return plain_usage_value(metrics.get(key))
    if hasattr(metrics, key):
        return plain_usage_value(getattr(metrics, key))
    return None


def _current_number(value: Any) -> int | None:
    value = plain_usage_value(value)
    if isinstance(value, list):
        for item in reversed(value):
            number = _current_number(item)
            if number is not None:
                return number
        return None
    if isinstance(value, (int, float)):
        return int(value)
    return None


def _prune_empty_usage(value: Any) -> Any:
    if isinstance(value, dict):
        pruned = {
            key: _prune_empty_usage(item)
            for key, item in value.items()
            if item not in (None, 0, {}, [])
        }
        return {key: item for key, item in pruned.items() if item not in (None, 0, {}, [])}
    return value


def _merge_nested_numbers(target: dict[str, Any], item: dict[str, Any]) -> None:
    for key, value in item.items():
        if isinstance(value, (int, float)):
            target[key] = int(target.get(key, 0)) + int(value)
        elif isinstance(value, dict):
            child = target.setdefault(key, {})
            if isinstance(child, dict):
                _merge_nested_numbers(child, value)


def _nest_token_usage(item: dict[str, Any]) -> dict[str, Any]:
    if "input" in item or "output" in item:
        return item

    input_tokens = item.get("input_tokens") or item.get("prompt_tokens") or 0
    output_tokens = item.get("output_tokens") or item.get("completion_tokens") or 0
    prompt_tokens = item.get("prompt_tokens") or 0
    completion_tokens = item.get("completion_tokens") or 0
    usage: dict[str, Any] = {
        "input": {
            "total_tokens": input_tokens,
            "details": {
                "prompt_tokens": prompt_tokens if prompt_tokens != input_tokens else 0,
                "cache_creation_input_tokens": item.get("cache_creation_input_tokens") or 0,
                "cache_write_tokens": item.get("cache_write_tokens") or 0,
                "cache_read_input_tokens": item.get("cache_read_input_tokens") or 0,
                "cached_tokens": item.get("cached_tokens") or 0,
            },
        },
        "output": {
            "total_tokens": output_tokens,
            "details": {
                "completion_tokens": completion_tokens if completion_tokens != output_tokens else 0,
                "reasoning_tokens": item.get("reasoning_tokens") or 0,
            },
        },
        "total_tokens": item.get("total_tokens") or input_tokens + output_tokens,
    }
    return _prune_empty_usage(usage)
