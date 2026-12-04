"""In-memory fakes for the tutoring ports, shared by the ChatService and chat route tests (no conftest)."""

from __future__ import annotations

import copy
from datetime import datetime, timedelta, timezone

from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tutoring.application.ports import AssistantReply
from pensum.tutoring.application.use_cases import ChatService
from pensum.tutoring.domain.policies import ChatQuotaPolicy

T0 = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)


class FakeChatRepository:
    """Stores snapshots like a database would: get() returns a fresh copy with no pending messages."""

    def __init__(self):
        self.rows = {}
        self.saved_pending: list[list] = []  # the pending messages of every save(), in order

    def get(self, chat_id):
        chat = self.rows.get(chat_id)
        return copy.deepcopy(chat) if chat else None

    def get_by_share_token(self, token):
        chat = next((c for c in self.rows.values() if c.share_token == token), None)
        return copy.deepcopy(chat) if chat else None

    def list_for_owner(self, user_id, subject_id=None, chapter_id=None):
        chats = [
            c
            for c in self.rows.values()
            if c.owner.user_id == user_id
            and (not subject_id or c.subject_id == subject_id)
            and (not chapter_id or c.chapter_id == chapter_id)
        ]
        return [c.summary() for c in sorted(chats, key=lambda c: c.updated_at, reverse=True)]

    def save(self, chat):
        self.saved_pending.append(list(chat.pending_messages))
        snapshot = copy.deepcopy(chat)
        snapshot.pending_messages = []
        self.rows[chat.id] = snapshot
        chat.mark_persisted()

    def delete(self, chat_id):
        self.rows.pop(chat_id, None)


class FakeUsageLedger:
    def __init__(self):
        self.rows: list[tuple[str, int, int, datetime]] = []

    def record(self, user_id, input_tokens, output_tokens, at):
        self.rows.append((user_id, input_tokens, output_tokens, at))

    def count_since(self, since, user_id=None):
        return sum(1 for u, _, _, at in self.rows if at >= since and (user_id is None or u == user_id))


class FakeUserDirectory:
    def __init__(self, roles=None):
        self.roles = dict(roles or {})

    def role_of(self, user_id):
        return self.roles.get(user_id)


class FakeAssistant:
    """Returns `reply`, or raises `error`. Records every request and the tools it got."""

    def __init__(self, text="Svar", input_tokens=11, output_tokens=7):
        self.reply = AssistantReply(text, input_tokens, output_tokens)
        self.error: Exception | None = None
        self.calls: list[tuple] = []

    def answer(self, request, tools):
        self.calls.append((request, tools))
        if self.error:
            raise self.error
        return self.reply


class FakeClock:
    """Each now() is one second after the previous one, so question and answer times differ."""

    def __init__(self, start=T0):
        self.t = start

    def now(self):
        self.t += timedelta(seconds=1)
        return self.t


def golden_curriculum() -> CurriculumQueries:
    from pensum.tests.kb_builder import golden_root

    return CurriculumQueries(FileKnowledgeBase(golden_root()))


def make_service(
    roles=None,
    curriculum: CurriculumQueries | None = None,
    hourly: int = 30,
    daily: int = 2000,
) -> tuple[ChatService, FakeChatRepository, FakeUsageLedger, FakeUserDirectory, FakeAssistant, FakeClock]:
    repo, usage, users, model, clock = (
        FakeChatRepository(),
        FakeUsageLedger(),
        FakeUserDirectory(roles),
        FakeAssistant(),
        FakeClock(),
    )
    service = ChatService(
        chats=repo,
        usage=usage,
        users=users,
        model=model,
        curriculum=curriculum or golden_curriculum(),
        quota=ChatQuotaPolicy(hourly_per_user=hourly, daily_total=daily),
        clock=clock,
    )
    return service, repo, usage, users, model, clock
