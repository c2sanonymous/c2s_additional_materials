from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from .llm_usage import json_safe


Message = dict[str, str]


@dataclass
class HistorySession:
    """A bounded message history used by one controlled LLM phase."""

    name: str
    seed_messages: list[Message] = field(default_factory=list)
    messages: list[Message] = field(default_factory=list)
    initial_user_prompt: str | None = None
    accepted_output: str | None = None

    @classmethod
    def from_seed(cls, name: str, messages: list[Message]) -> HistorySession:
        return cls(name=name, seed_messages=[dict(message) for message in messages])

    def mark_initial_prompt(self, prompt: str) -> None:
        if self.initial_user_prompt is None:
            self.initial_user_prompt = prompt

    def mark_accepted_output(self, output: Any) -> None:
        self.accepted_output = render_response_content(output)

    def request_messages(self, user_content: str) -> list[Message]:
        history = [dict(message) for message in [*self.seed_messages, *self.messages]]
        return [*history, user_message(user_content)]

    def record_user_only(self, user_content: str) -> None:
        self.messages.append(user_message(user_content))

    def record_exchange(self, user_content: str, assistant_content: Any) -> None:
        self.messages.append(user_message(user_content))
        self.messages.append(assistant_message(render_response_content(assistant_content)))

    def accepted_exchange(self) -> list[Message]:
        if self.initial_user_prompt is None or self.accepted_output is None:
            return []
        return [
            user_message(self.initial_user_prompt),
            assistant_message(self.accepted_output),
        ]

    def candidate_exchange(self, output: Any) -> list[Message]:
        if self.initial_user_prompt is None:
            return []
        return [
            user_message(self.initial_user_prompt),
            assistant_message(render_response_content(output)),
        ]


def user_message(content: str) -> Message:
    return {"role": "user", "content": content}


def assistant_message(content: str) -> Message:
    return {"role": "assistant", "content": content}


def render_response_content(content: Any) -> str:
    if isinstance(content, str):
        return content
    if hasattr(content, "model_dump_json"):
        return content.model_dump_json()
    if hasattr(content, "model_dump"):
        return json.dumps(json_safe(content.model_dump()), ensure_ascii=False)
    return json.dumps(json_safe(content), ensure_ascii=False)
