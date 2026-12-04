"""Repository port for the Chat aggregate. Implemented in infrastructure (SQLAlchemy)."""

from __future__ import annotations

from typing import Protocol

from pensum.tutoring.domain.chat import Chat, ChatSummary


class ChatRepository(Protocol):
    """Every method is its own short transaction, so no DB connection is held while the model thinks."""

    def get(self, chat_id: str) -> Chat | None: ...

    def get_by_share_token(self, token: str) -> Chat | None: ...

    def list_for_owner(self, user_id: str, subject_id: str | None = None, chapter_id: str | None = None) -> list[ChatSummary]: ...

    def save(self, chat: Chat) -> None:
        """Insert or update the chat row, insert its pending messages, then call chat.mark_persisted()."""
        ...

    def delete(self, chat_id: str) -> None: ...
