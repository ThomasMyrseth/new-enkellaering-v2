"""The Chat aggregate. Pure Python: no framework, database or LLM imports."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime
from enum import Enum
from typing import Callable

DEFAULT_TITLE = "Ny chat"
TITLE_LENGTH = 60


class Role(str, Enum):
    TEACHER = "teacher"
    STUDENT = "student"


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"


# --- errors ----------------------------------------------------------------------------


class TutoringError(Exception):
    """Base class. The HTTP adapter maps each subclass to a status code."""


class NotAllowed(TutoringError):
    """The user has no teacher or student role (or is not active)."""


class ChatNotFound(TutoringError):
    pass


class NotChatOwner(TutoringError):
    pass


class SharingNotAllowed(TutoringError):
    pass


class InvalidMessage(TutoringError):
    pass


class QuotaExceeded(TutoringError):
    pass


class AssistantUnavailable(TutoringError):
    pass


# --- value objects -----------------------------------------------------------------------


@dataclass(frozen=True)
class Owner:
    user_id: str
    role: Role


@dataclass(frozen=True)
class Attachment:
    """A knowledge-base item linked from an assistant answer, shown as a card."""

    ref: str  # kb ref, e.g. "s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2"
    kind: str  # topic | task | figure | chapter | subject
    title: str


@dataclass(frozen=True)
class Message:
    id: str
    role: MessageRole
    content_md: str
    created_at: datetime
    attachments: tuple[Attachment, ...] = ()
    input_tokens: int | None = None
    output_tokens: int | None = None


@dataclass(frozen=True)
class ChatSummary:
    id: str
    title: str
    subject_id: str
    chapter_id: str
    updated_at: datetime
    shared: bool


# --- aggregate root --------------------------------------------------------------------


@dataclass
class Chat:
    id: str
    owner: Owner
    subject_id: str
    chapter_id: str
    title: str
    created_at: datetime
    updated_at: datetime
    share_token: str | None = None
    shared_at: datetime | None = None
    copied_from_chat_id: str | None = None
    messages: list[Message] = field(default_factory=list)
    # Messages added since the chat was loaded. Messages are append-only, so the repository
    # only ever inserts these and never rewrites old ones.
    pending_messages: list[Message] = field(default_factory=list)

    @staticmethod
    def start(chat_id: str, owner: Owner, subject_id: str, chapter_id: str, now: datetime) -> Chat:
        return Chat(
            id=chat_id,
            owner=owner,
            subject_id=subject_id,
            chapter_id=chapter_id,
            title=DEFAULT_TITLE,
            created_at=now,
            updated_at=now,
        )

    def ensure_owner(self, user_id: str) -> None:
        if self.owner.user_id != user_id:
            raise NotChatOwner()

    def add_exchange(self, question: Message, answer: Message, now: datetime) -> None:
        if question.role is not MessageRole.USER or answer.role is not MessageRole.ASSISTANT:
            raise ValueError("an exchange is one user message followed by one assistant message")
        if self.title == DEFAULT_TITLE and not self.messages:
            first_line = question.content_md.strip().splitlines()[0] if question.content_md.strip() else ""
            self.title = (first_line[: TITLE_LENGTH - 1] + "…") if len(first_line) > TITLE_LENGTH else (first_line or DEFAULT_TITLE)
        for m in (question, answer):
            self.messages.append(m)
            self.pending_messages.append(m)
        self.updated_at = now

    def share(self, token: str, now: datetime, sharer_role: Role) -> str:
        """Only teachers may publish a chat. `sharer_role` is the owner's role now, not when the chat started,
        so a teacher who is no longer active can't share. Sharing twice keeps the first link."""
        if sharer_role is not Role.TEACHER:
            raise SharingNotAllowed()
        if self.share_token is None:
            self.share_token = token
            self.shared_at = now
        return self.share_token

    def unshare(self) -> None:
        self.share_token = None
        self.shared_at = None

    def copy_for(self, new_owner: Owner, new_id: Callable[[], str], now: datetime) -> Chat:
        """A new chat owned by `new_owner` with copies of every message. This chat is not changed."""
        copied = [replace(m, id=new_id()) for m in self.messages]
        return Chat(
            id=new_id(),
            owner=new_owner,
            subject_id=self.subject_id,
            chapter_id=self.chapter_id,
            title=self.title,
            created_at=now,
            updated_at=now,
            copied_from_chat_id=self.id,
            messages=list(copied),
            pending_messages=list(copied),
        )

    def mark_persisted(self) -> None:
        self.pending_messages.clear()

    def summary(self) -> ChatSummary:
        return ChatSummary(self.id, self.title, self.subject_id, self.chapter_id, self.updated_at, self.share_token is not None)
