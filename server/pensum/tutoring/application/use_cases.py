"""Tutoring use cases. Orchestration only: rules live in the domain, I/O behind ports."""

from __future__ import annotations

import secrets
import uuid
from dataclasses import dataclass
from datetime import timedelta
from typing import Callable

from pensum.curriculum.queries import CurriculumQueries
from pensum.tutoring.application.knowledge_tools import KnowledgeTools
from pensum.tutoring.application.ports import AssistantModel, AssistantRequest, Clock, UsageLedger, UserDirectory
from pensum.tutoring.domain.chat import (
    AssistantUnavailable,
    Chat,
    ChatNotFound,
    ChatSummary,
    Message,
    MessageRole,
    NotAllowed,
    Owner,
    Role,
)
from pensum.tutoring.domain.policies import HISTORY_WINDOW, ChatQuotaPolicy, validate_user_message
from pensum.tutoring.domain.repository import ChatRepository


@dataclass(frozen=True)
class SharedChatView:
    """What anyone with a share link may see. Deliberately has no owner id or name."""

    title: str
    subject_id: str
    chapter_id: str
    shared_by_role: Role
    messages: tuple[Message, ...]


def _new_id() -> str:
    return str(uuid.uuid4())


def _new_token() -> str:
    return secrets.token_urlsafe(16)


class ChatService:
    def __init__(
        self,
        chats: ChatRepository,
        usage: UsageLedger,
        users: UserDirectory,
        model: AssistantModel,
        curriculum: CurriculumQueries,
        quota: ChatQuotaPolicy,
        clock: Clock,
        new_id: Callable[[], str] = _new_id,
        new_token: Callable[[], str] = _new_token,
    ):
        self._chats = chats
        self._usage = usage
        self._users = users
        self._model = model
        self._curriculum = curriculum
        self._quota = quota
        self._clock = clock
        self._new_id = new_id
        self._new_token = new_token

    # --- helpers ---------------------------------------------------------------------

    def _owner(self, user_id: str) -> Owner:
        role = self._users.role_of(user_id)
        if role is None:
            raise NotAllowed()
        return Owner(user_id, role)

    def _own_chat(self, user_id: str, chat_id: str) -> Chat:
        chat = self._chats.get(chat_id)
        if chat is None:
            raise ChatNotFound()
        chat.ensure_owner(user_id)
        return chat

    # --- use cases ---------------------------------------------------------------------

    def start_chat(self, user_id: str, subject_id: str, chapter_id: str) -> Chat:
        owner = self._owner(user_id)
        if not self._curriculum.chapter(subject_id, chapter_id):
            raise ChatNotFound("Kapittelet finnes ikke")
        chat = Chat.start(self._new_id(), owner, subject_id, chapter_id, self._clock.now())
        self._chats.save(chat)
        return chat

    # Reading, deleting and unsharing your own chats needs no active role: an owner who is no longer
    # active must still be able to delete chats and stop sharing them (privacy page, section 5).
    def list_chats(self, user_id: str, subject_id: str | None = None, chapter_id: str | None = None) -> list[ChatSummary]:
        return self._chats.list_for_owner(user_id, subject_id, chapter_id)

    def get_chat(self, user_id: str, chat_id: str) -> Chat:
        return self._own_chat(user_id, chat_id)

    def delete_chat(self, user_id: str, chat_id: str) -> None:
        self._own_chat(user_id, chat_id)
        self._chats.delete(chat_id)

    def send_message(self, user_id: str, chat_id: str, content: str) -> Message:
        """Ask the model. Each repository call is its own short transaction; none is open during the model call."""
        owner = self._owner(user_id)
        chat = self._own_chat(user_id, chat_id)
        question_text = validate_user_message(content)
        now = self._clock.now()
        self._quota.check(
            user_answers_last_hour=self._usage.count_since(now - timedelta(hours=1), user_id),
            site_answers_last_day=self._usage.count_since(now - timedelta(days=1)),
        )

        found = self._curriculum.chapter(chat.subject_id, chat.chapter_id)
        if found:
            subject, chapter = found
            context, subject_name, stage = CurriculumQueries.chapter_markdown(subject, chapter), subject.name, subject.stage
        else:  # the chapter was unpublished after the chat started; answer without chapter context
            context, subject_name, stage = "(Kapittelet er ikke tilgjengelig lenger.)", chat.subject_id, ""
        history = tuple((m.role, m.content_md) for m in chat.messages[-HISTORY_WINDOW:])
        tools = KnowledgeTools(self._curriculum, chat.subject_id)

        try:
            reply = self._model.answer(
                AssistantRequest(
                    role=owner.role,
                    subject_name=subject_name,
                    stage=stage,
                    chapter_context_md=context,
                    history=history,
                    question=question_text,
                ),
                tools,
            )
        except AssistantUnavailable:
            # A failed run can still have spent tokens; count the attempt so retries can't get around the quota.
            self._usage.record(user_id, 0, 0, self._clock.now())
            raise

        answered_at = self._clock.now()
        self._usage.record(user_id, reply.input_tokens, reply.output_tokens, answered_at)
        question = Message(self._new_id(), MessageRole.USER, question_text, now)
        answer = Message(
            self._new_id(),
            MessageRole.ASSISTANT,
            reply.text_md,
            answered_at,
            attachments=tools.extract_attachments(reply.text_md),
            input_tokens=reply.input_tokens,
            output_tokens=reply.output_tokens,
        )
        chat.add_exchange(question, answer, answered_at)
        self._chats.save(chat)
        return answer

    def share_chat(self, user_id: str, chat_id: str) -> str:
        owner = self._owner(user_id)  # the current role, not the one stored on the chat
        chat = self._own_chat(user_id, chat_id)
        token = chat.share(self._new_token(), self._clock.now(), owner.role)
        self._chats.save(chat)
        return token

    def unshare_chat(self, user_id: str, chat_id: str) -> None:
        chat = self._own_chat(user_id, chat_id)
        chat.unshare()
        self._chats.save(chat)

    def _live_share(self, token: str) -> Chat:
        """A shared chat whose owner is still an active teacher. A link stops working when the teacher leaves."""
        chat = self._chats.get_by_share_token(token) if token else None
        if chat is None or self._users.role_of(chat.owner.user_id) is not Role.TEACHER:
            raise ChatNotFound()
        return chat

    def get_shared(self, token: str) -> SharedChatView:
        chat = self._live_share(token)
        return SharedChatView(chat.title, chat.subject_id, chat.chapter_id, chat.owner.role, tuple(chat.messages))

    def copy_shared(self, user_id: str, token: str) -> Chat:
        owner = self._owner(user_id)
        source = self._live_share(token)
        copy = source.copy_for(owner, self._new_id, self._clock.now())
        self._chats.save(copy)
        return copy
