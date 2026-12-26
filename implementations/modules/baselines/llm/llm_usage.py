from __future__ import annotations

import time
from typing import Any


def _plain_usage_value(value: Any) -> Any:
    if hasattr(value, "model_dump"):
        return value.model_dump()
    if hasattr(value, "__dict__") and not isinstance(value, (str, bytes)):
        return vars(value)
    return value


def json_safe(value: Any) -> Any:
    value = _plain_usage_value(value)
    if isinstance(value, dict):
        return {str(key): json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(item) for item in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def _current_metric_value(metrics: Any, key: str) -> Any:
    metrics = _plain_usage_value(metrics)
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
        return _plain_usage_value(metrics.get(key))
    if hasattr(metrics, key):
        return _plain_usage_value(getattr(metrics, key))
    return None


def _current_number(value: Any) -> int | None:
    value = _plain_usage_value(value)
    if isinstance(value, list):
        for item in reversed(value):
            number = _current_number(item)
            if number is not None:
                return number
        return None
    if isinstance(value, (int, float)):
        return int(value)
    return None


def _metric_number(metrics: Any, key: str) -> int:
    number = _current_number(_current_metric_value(metrics, key))
    return number if number is not None else 0


def _nested_metric_number(metrics: Any, parent_key: str, child_key: str) -> int:
    number = _current_number(
        _current_metric_value(_current_metric_value(metrics, parent_key), child_key)
    )
    return number if number is not None else 0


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

    usage: dict[str, Any] = {
        "input": {
            "total_tokens": input_tokens,
            "details": {
                "prompt_tokens": prompt_tokens if prompt_tokens != input_tokens else 0,
                "cache_creation_input_tokens": _metric_number(metrics, "cache_creation_input_tokens"),
                "cache_write_tokens": (
                    _metric_number(metrics, "cache_write_tokens")
                    or _nested_metric_number(metrics, "input_tokens_details", "cache_write_tokens")
                ),
                "cache_read_input_tokens": _metric_number(metrics, "cache_read_input_tokens"),
                "cached_tokens": (
                    _metric_number(metrics, "cached_tokens")
                    or _nested_metric_number(metrics, "prompt_tokens_details", "cached_tokens")
                    or _nested_metric_number(metrics, "input_tokens_details", "cached_tokens")
                ),
            },
        },
        "output": {
            "total_tokens": output_tokens,
            "details": {
                "completion_tokens": completion_tokens if completion_tokens != output_tokens else 0,
                "reasoning_tokens": (
                    _metric_number(metrics, "reasoning_tokens")
                    or _nested_metric_number(metrics, "completion_tokens_details", "reasoning_tokens")
                    or _nested_metric_number(metrics, "output_tokens_details", "reasoning_tokens")
                ),
            },
        },
        "total_tokens": _metric_number(metrics, "total_tokens") or input_tokens + output_tokens,
    }
    return _prune_empty_usage(usage)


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


def merge_token_usage(*items: dict[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for item in items:
        if isinstance(item, dict):
            _merge_nested_numbers(merged, item)
    return _prune_empty_usage(merged)


def request_record(
    *,
    phase: str,
    attempt: int,
    data_rows_requested: int | None,
    status: str,
    token_usage: dict[str, Any] | None = None,
    raw_usage: Any = None,
    error: str | None = None,
    elapsed_seconds: float = 0.0,
    transport_retry: int | None = None,
    retry_delay_seconds: float | None = None,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "phase": phase,
        "attempt": attempt,
        "status": status,
        "token_usage": token_usage or {},
        "elapsed_seconds": elapsed_seconds,
    }
    if data_rows_requested is not None:
        record["data_rows_requested"] = data_rows_requested
    if transport_retry is not None:
        record["transport_retry"] = transport_retry
    if retry_delay_seconds is not None:
        record["retry_delay_seconds"] = retry_delay_seconds
    if raw_usage not in (None, {}):
        record["raw_usage"] = json_safe(raw_usage)
    if error:
        record["error"] = error
    return record


def renumber_request_history(request_history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {"request_index": index, **{key: value for key, value in record.items() if key != "request_index"}}
        for index, record in enumerate(request_history, start=1)
    ]


def request_elapsed_seconds(started_at: float | None, budget_seconds: float) -> float:
    if started_at is None:
        return 0.0
    return min(max(0.0, time.monotonic() - started_at), budget_seconds)


def timing_summary(
    request_history: list[dict[str, Any]],
    generation_seconds: float,
) -> dict[str, Any]:
    phase_elapsed_seconds: dict[str, float] = {}
    for request in request_history:
        elapsed_seconds = request.get("elapsed_seconds")
        if not isinstance(elapsed_seconds, (int, float)):
            continue
        phase = request.get("phase", "unknown")
        phase_elapsed_seconds[phase] = phase_elapsed_seconds.get(phase, 0.0) + elapsed_seconds
    request_elapsed_seconds = sum(phase_elapsed_seconds.values())
    return {
        "phase_elapsed_seconds": phase_elapsed_seconds,
        "request_elapsed_seconds": request_elapsed_seconds,
        "unattributed_elapsed_seconds": max(0.0, generation_seconds - request_elapsed_seconds),
    }
