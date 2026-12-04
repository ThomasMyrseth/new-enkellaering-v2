"""SQLAlchemy adapters for the tutoring ports. Every method opens and closes its own short transaction."""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import delete, func, select

from db.models.pensum import PensumChat, PensumChatMessage, PensumUsage
from db.session import session_scope
from pensum.tutoring.domain.chat import Attachment, Chat, ChatSummary, Message, MessageRole, Owner, Role

LIST_LIMIT = 50


def _uuid(value: str) -> uuid.UUID | None:
    try:
        return uuid.UUID(value)
    except (ValueError, TypeError, AttributeError):
        return None


def _to_message(row: PensumChatMessage) -> Message:
    return Message(
        id=str(row.id),
        role=MessageRole(row.role),
        content_md=row.content_md,
        created_at=row.created_at,
        attachments=tuple(Attachment(a["ref"], a["kind"], a["title"]) for a in (row.attachments or [])),
        input_tokens=row.input_tokens,
        output_tokens=row.output_tokens,
    )


def _to_chat(row: PensumChat, messages: list[PensumChatMessage]) -> Chat:
    return Chat(
        id=str(row.id),
        owner=Owner(row.owner_user_id, Role(row.owner_role)),
        subject_id=row.subject_id,
        chapter_id=row.chapter_id,
        title=row.title,
        created_at=row.created_at,
        updated_at=row.updated_at,
        share_token=row.share_token,
        shared_at=row.shared_at,
        copied_from_chat_id=str(row.copied_from_chat_id) if row.copied_from_chat_id else None,
        messages=[_to_message(m) for m in messages],
    )


class SqlChatRepository:
    """Implements pensum.tutoring.domain.repository.ChatRepository."""

    def _load(self, session, row: PensumChat | None) -> Chat | None:
        if row is None:
            return None
        messages = session.scalars(
            select(PensumChatMessage)
            .where(PensumChatMessage.chat_id == row.id)
            .order_by(PensumChatMessage.created_at, PensumChatMessage.id)
        ).all()
        return _to_chat(row, list(messages))

    def get(self, chat_id: str) -> Chat | None:
        key = _uuid(chat_id)
        if key is None:
            return None
        with session_scope() as s:
            return self._load(s, s.get(PensumChat, key))

    def get_by_share_token(self, token: str) -> Chat | None:
        with session_scope() as s:
            return self._load(s, s.scalars(select(PensumChat).where(PensumChat.share_token == token)).first())

    def list_for_owner(self, user_id: str, subject_id: str | None = None, chapter_id: str | None = None) -> list[ChatSummary]:
        query = select(PensumChat).where(PensumChat.owner_user_id == user_id)
        if subject_id:
            query = query.where(PensumChat.subject_id == subject_id)
        if chapter_id:
            query = query.where(PensumChat.chapter_id == chapter_id)
        with session_scope() as s:
            rows = s.scalars(query.order_by(PensumChat.updated_at.desc()).limit(LIST_LIMIT)).all()
            return [
                ChatSummary(str(r.id), r.title, r.subject_id, r.chapter_id, r.updated_at, r.share_token is not None)
                for r in rows
            ]

    def save(self, chat: Chat) -> None:
        with session_scope() as s:
            row = s.get(PensumChat, uuid.UUID(chat.id))
            if row is None:
                row = PensumChat(
                    id=uuid.UUID(chat.id),
                    owner_user_id=chat.owner.user_id,
                    owner_role=chat.owner.role.value,
                    subject_id=chat.subject_id,
                    chapter_id=chat.chapter_id,
                    created_at=chat.created_at,
                    copied_from_chat_id=_uuid(chat.copied_from_chat_id) if chat.copied_from_chat_id else None,
                )
                s.add(row)
            row.title = chat.title
            row.share_token = chat.share_token
            row.shared_at = chat.shared_at
            row.updated_at = chat.updated_at
            s.flush()  # the chat row must exist before its messages reference it
            for m in chat.pending_messages:
                s.add(
                    PensumChatMessage(
                        id=uuid.UUID(m.id),
                        chat_id=row.id,
                        role=m.role.value,
                        content_md=m.content_md,
                        attachments=[{"ref": a.ref, "kind": a.kind, "title": a.title} for a in m.attachments],
                        input_tokens=m.input_tokens,
                        output_tokens=m.output_tokens,
                        created_at=m.created_at,
                    )
                )
        chat.mark_persisted()

    def delete(self, chat_id: str) -> None:
        key = _uuid(chat_id)
        if key is None:
            return
        with session_scope() as s:
            s.execute(delete(PensumChat).where(PensumChat.id == key))


class SqlUsageLedger:
    """Implements pensum.tutoring.application.ports.UsageLedger (append-only pensum_usage table)."""

    def record(self, user_id: str, input_tokens: int, output_tokens: int, at: datetime) -> None:
        with session_scope() as s:
            s.add(PensumUsage(user_id=user_id, input_tokens=input_tokens, output_tokens=output_tokens, created_at=at))

    def count_since(self, since: datetime, user_id: str | None = None) -> int:
        query = select(func.count()).select_from(PensumUsage).where(PensumUsage.created_at >= since)
        if user_id is not None:
            query = query.where(PensumUsage.user_id == user_id)
        with session_scope() as s:
            return int(s.scalar(query) or 0)
