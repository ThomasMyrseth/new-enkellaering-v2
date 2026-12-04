"""Driven ports the tutoring use cases need. Implemented in pensum/infrastructure."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING, Protocol

from pensum.tutoring.domain.chat import MessageRole, Role

if TYPE_CHECKING:
    from pensum.tutoring.application.knowledge_tools import KnowledgeTools


class UserDirectory(Protocol):
    def role_of(self, user_id: str) -> Role | None:
        """The user's current role: an active teacher first, else an active student, else None."""
        ...


class UsageLedger(Protocol):
    """Append-only record of model answers, independent of chats (deleting a chat can't reset the quota)."""

    def record(self, user_id: str, input_tokens: int, output_tokens: int, at: datetime) -> None: ...

    def count_since(self, since: datetime, user_id: str | None = None) -> int: ...


class Clock(Protocol):
    def now(self) -> datetime: ...


@dataclass(frozen=True)
class AssistantRequest:
    role: Role
    subject_name: str
    stage: str
    chapter_context_md: str  # the chapter's aims, rules, key points and task list
    history: tuple[tuple[MessageRole, str], ...]  # oldest first, already windowed
    question: str


@dataclass(frozen=True)
class AssistantReply:
    text_md: str
    input_tokens: int
    output_tokens: int


class AssistantModel(Protocol):
    def answer(self, request: AssistantRequest, tools: KnowledgeTools) -> AssistantReply:
        """Raises AssistantUnavailable when the model can't answer (network, limits, provider errors)."""
        ...
