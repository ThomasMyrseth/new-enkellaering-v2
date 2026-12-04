"""SQL adapters for the tutoring ports, against the LOCAL Supabase Postgres only (`supabase start`, migration b7c1d2e3f4a5).

The module refuses to run against any other host: it raises at import, so the whole run fails loudly (no skip).
Every row it creates belongs to a `test-<uuid>` user and is deleted afterwards. Real rows are only read.
"""

from __future__ import annotations

import os
import uuid
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import text
from sqlalchemy.engine import make_url

LOCAL_URL = "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
LOCAL_HOSTS = {"127.0.0.1", "localhost"}

os.environ.setdefault("POSTGRES_URL", LOCAL_URL)
_host = make_url(os.environ["POSTGRES_URL"]).host
if _host not in LOCAL_HOSTS:
    raise RuntimeError(
        f"REFUSING to run DB integration tests: POSTGRES_URL host is {_host!r}, not local. "
        f"Unset POSTGRES_URL or set it to {LOCAL_URL}."
    )

from db import session as db_session  # noqa: E402  (POSTGRES_URL must be checked first)
from db.session import session_scope  # noqa: E402

ENGINE = db_session._get_engine()
if ENGINE.url.host not in LOCAL_HOSTS:  # the engine is cached: check the one actually in use
    raise RuntimeError(f"REFUSING to run DB integration tests: the engine points at {ENGINE.url.host!r}")

from db.models.pensum import PensumChat, PensumChatMessage  # noqa: E402
from pensum.container import SystemClock  # noqa: E402
from pensum.infrastructure.sql_chat_repository import SqlChatRepository, SqlUsageLedger  # noqa: E402
from pensum.infrastructure.user_directory import SqlUserDirectory  # noqa: E402
from pensum.tests.tutoring_fakes import golden_curriculum  # noqa: E402
from pensum.tutoring.application.ports import AssistantReply  # noqa: E402
from pensum.tutoring.application.use_cases import ChatService  # noqa: E402
from pensum.tutoring.domain.chat import Attachment, Chat, Message, MessageRole, Owner, Role  # noqa: E402
from pensum.tutoring.domain.policies import ChatQuotaPolicy  # noqa: E402

T0 = datetime(2026, 12, 3, 12, 0, 0, 123456, tzinfo=timezone.utc)
FUTURE = datetime(2100, 1, 1, tzinfo=timezone.utc)  # usage rows far ahead, so real rows can't change global counts
FIG = Attachment("s2/integrasjon/figur/areal-under-graf", "figure", "Areal under grafen")
TASK = Attachment("s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2", "task", "Finn f ut fra f′ og et areal")


def _new_id() -> str:
    return str(uuid.uuid4())


@pytest.fixture
def users():
    """Hands out unique test user ids and deletes every row they own afterwards."""
    made: list[str] = []

    def make() -> str:
        made.append(f"test-{uuid.uuid4()}")
        return made[-1]

    yield make
    if made:
        assert all(u.startswith("test-") for u in made)
        with session_scope() as s:
            p = {"ids": made}
            # copies first: a chat copied from another test user's chat is still a test row
            s.execute(text("delete from pensum_chats where owner_user_id = any(:ids)"), p)  # messages cascade
            s.execute(text("delete from pensum_usage where user_id = any(:ids)"), p)
            s.execute(text("delete from teachers where user_id = any(:ids)"), p)
            s.execute(text("delete from students where user_id = any(:ids)"), p)
        with session_scope() as s:
            left = s.execute(
                text(
                    "select (select count(*) from pensum_chats where owner_user_id = any(:ids))"
                    " + (select count(*) from pensum_usage where user_id = any(:ids))"
                    " + (select count(*) from teachers where user_id = any(:ids))"
                    " + (select count(*) from students where user_id = any(:ids))"
                ),
                {"ids": made},
            ).scalar()
        assert left == 0


@pytest.fixture(autouse=True)
def no_leaked_connections():
    yield
    assert ENGINE.pool.checkedout() == 0


def _chat(owner_id: str, role=Role.TEACHER, subject="s2", chapter="integrasjon", at=T0) -> Chat:
    return Chat.start(_new_id(), Owner(owner_id, role), subject, chapter, at)


def _exchange(chat: Chat, question: str, answer: str, at: datetime, attachments=()) -> None:
    chat.add_exchange(
        Message(_new_id(), MessageRole.USER, question, at),
        Message(_new_id(), MessageRole.ASSISTANT, answer, at + timedelta(seconds=2), attachments, 120, 45),
        at + timedelta(seconds=2),
    )


def _message_count(chat_id: str) -> int:
    with session_scope() as s:
        return s.execute(text("select count(*) from pensum_chat_messages where chat_id = :id"), {"id": chat_id}).scalar()


# --- session_scope ------------------------------------------------------------------------------


def test_session_scope_returns_its_connection_and_rolls_back_on_error(users):
    user = users()
    with session_scope() as s:
        s.execute(text("select 1"))
        assert ENGINE.pool.checkedout() == 1
    assert ENGINE.pool.checkedout() == 0

    with pytest.raises(RuntimeError):
        with session_scope() as s:
            s.execute(
                text("insert into pensum_usage (user_id, input_tokens, output_tokens, created_at) values (:u, 1, 1, now())"),
                {"u": user},
            )
            raise RuntimeError("boom")
    assert ENGINE.pool.checkedout() == 0
    assert SqlUsageLedger().count_since(datetime(2000, 1, 1, tzinfo=timezone.utc), user) == 0


# --- SqlChatRepository ----------------------------------------------------------------------------


def test_save_and_get_round_trip(users):
    repo = SqlChatRepository()
    chat = _chat(users())
    _exchange(chat, "Hva er et integral?", "Et areal, se [figur](kb:...)", T0, attachments=(FIG, TASK))
    _exchange(chat, "Og ubestemt?", "En antiderivert.", T0 + timedelta(minutes=1))
    expected = list(chat.messages)

    repo.save(chat)
    assert chat.pending_messages == []
    assert ENGINE.pool.checkedout() == 0

    loaded = repo.get(chat.id)
    assert loaded is not chat
    assert (loaded.id, loaded.owner, loaded.subject_id, loaded.chapter_id, loaded.title) == (
        chat.id,
        chat.owner,
        "s2",
        "integrasjon",
        "Hva er et integral?",
    )
    assert (loaded.created_at, loaded.updated_at) == (chat.created_at, chat.updated_at)
    assert (loaded.share_token, loaded.shared_at, loaded.copied_from_chat_id) == (None, None, None)
    assert loaded.messages == expected  # order, roles, content, times (microseconds), attachments, tokens
    assert loaded.messages[1].attachments == (FIG, TASK)
    assert loaded.pending_messages == []
    with session_scope() as s:
        raw = s.execute(
            text("select attachments from pensum_chat_messages where id = :id"), {"id": expected[1].id}
        ).scalar()
    assert raw == [{"ref": FIG.ref, "kind": "figure", "title": FIG.title}, {"ref": TASK.ref, "kind": "task", "title": TASK.title}]


def test_saving_again_inserts_only_new_messages(users):
    repo = SqlChatRepository()
    chat = _chat(users())
    _exchange(chat, "1", "1", T0)
    repo.save(chat)
    loaded = repo.get(chat.id)
    repo.save(loaded)  # nothing pending: no duplicate rows
    assert _message_count(chat.id) == 2
    _exchange(loaded, "2", "2", T0 + timedelta(minutes=5))
    repo.save(loaded)
    assert _message_count(chat.id) == 4
    again = repo.get(chat.id)
    assert [m.content_md for m in again.messages] == ["1", "1", "2", "2"]
    assert [m.role for m in again.messages] == [MessageRole.USER, MessageRole.ASSISTANT] * 2
    assert again.updated_at == T0 + timedelta(minutes=5, seconds=2)


@pytest.mark.parametrize("bad", ["ikke-en-uuid", "", "00000000-0000-0000-0000-000000000000"])
def test_get_unknown_or_malformed_id_is_none(bad):
    assert SqlChatRepository().get(bad) is None


def test_list_for_owner_filters_and_orders_newest_first(users):
    repo = SqlChatRepository()
    me, other = users(), users()
    old = _chat(me, at=T0)
    new = _chat(me, at=T0 + timedelta(hours=2))
    mid = _chat(me, subject="r2", chapter="derivasjon", at=T0 + timedelta(hours=1))
    theirs = _chat(other, at=T0 + timedelta(hours=3))
    for c in (old, new, mid, theirs):
        repo.save(c)
    new.share("tok-" + uuid.uuid4().hex, T0, Role.TEACHER)
    repo.save(new)

    summaries = repo.list_for_owner(me)
    assert [c.id for c in summaries] == [new.id, mid.id, old.id]
    assert [c.shared for c in summaries] == [True, False, False]
    assert [c.id for c in repo.list_for_owner(me, subject_id="s2")] == [new.id, old.id]
    assert [c.id for c in repo.list_for_owner(me, subject_id="r2", chapter_id="derivasjon")] == [mid.id]
    assert repo.list_for_owner(me, chapter_id="finnes-ikke") == []
    assert [c.id for c in repo.list_for_owner(other)] == [theirs.id]


def test_share_token_lookup_and_unshare(users):
    repo = SqlChatRepository()
    chat = _chat(users())
    _exchange(chat, "Hei", "Hallo", T0)
    repo.save(chat)
    token = "tok-" + uuid.uuid4().hex
    chat.share(token, T0 + timedelta(minutes=1), Role.TEACHER)
    repo.save(chat)

    shared = repo.get_by_share_token(token)
    assert shared.id == chat.id and [m.content_md for m in shared.messages] == ["Hei", "Hallo"]
    assert shared.shared_at == T0 + timedelta(minutes=1)
    assert repo.get_by_share_token("tok-" + uuid.uuid4().hex) is None

    chat.unshare()
    repo.save(chat)
    assert repo.get_by_share_token(token) is None
    assert repo.get(chat.id).share_token is None and repo.get(chat.id).shared_at is None
    assert _message_count(chat.id) == 2


def test_delete_cascades_messages(users):
    repo = SqlChatRepository()
    chat = _chat(users())
    _exchange(chat, "Hei", "Hallo", T0)
    repo.save(chat)
    assert _message_count(chat.id) == 2
    repo.delete(chat.id)
    assert repo.get(chat.id) is None
    assert _message_count(chat.id) == 0
    repo.delete(chat.id)  # deleting twice, or a malformed id, is a no-op
    repo.delete("ikke-en-uuid")


def test_copy_is_saved_as_a_new_chat_and_survives_deleting_the_source(users):
    repo = SqlChatRepository()
    teacher, student = users(), users()
    source = _chat(teacher)
    _exchange(source, "Hva er et integral?", "Et areal.", T0, attachments=(FIG,))
    repo.save(source)
    source = repo.get(source.id)

    copy = source.copy_for(Owner(student, Role.STUDENT), _new_id, T0 + timedelta(days=1))
    repo.save(copy)

    loaded = repo.get(copy.id)
    assert loaded.owner == Owner(student, Role.STUDENT)
    assert loaded.copied_from_chat_id == source.id
    assert [(m.role, m.content_md, m.created_at, m.attachments) for m in loaded.messages] == [
        (m.role, m.content_md, m.created_at, m.attachments) for m in source.messages
    ]
    assert not {m.id for m in loaded.messages} & {m.id for m in source.messages}
    assert repo.get(source.id).messages == source.messages  # the source is untouched
    assert _message_count(source.id) == 2 and _message_count(copy.id) == 2

    repo.delete(source.id)
    survivor = repo.get(copy.id)
    assert survivor.copied_from_chat_id is None  # ON DELETE SET NULL
    assert len(survivor.messages) == 2


# --- SqlUsageLedger ----------------------------------------------------------------------------------


def test_usage_ledger_counts_per_user_and_globally(users):
    ledger = SqlUsageLedger()
    a, b = users(), users()
    ledger.record(a, 100, 20, FUTURE)
    ledger.record(a, 100, 20, FUTURE + timedelta(minutes=30))
    ledger.record(b, 1, 1, FUTURE + timedelta(minutes=10))
    ledger.record(a, 1, 1, FUTURE - timedelta(hours=2))  # older than the window

    since = FUTURE
    assert ledger.count_since(since, a) == 2  # `since` itself counts
    assert ledger.count_since(since, b) == 1
    assert ledger.count_since(since) == 3
    assert ledger.count_since(since + timedelta(minutes=31)) == 0
    assert ledger.count_since(FUTURE - timedelta(days=1), a) == 3
    with session_scope() as s:
        tokens = s.execute(
            text("select sum(input_tokens), sum(output_tokens) from pensum_usage where user_id = :u"), {"u": a}
        ).one()
    assert tuple(tokens) == (201, 41)


def test_deleting_a_chat_does_not_touch_usage(users):
    user = users()
    repo, ledger = SqlChatRepository(), SqlUsageLedger()
    chat = _chat(user)
    _exchange(chat, "Hei", "Hallo", T0)
    repo.save(chat)
    ledger.record(user, 1, 1, FUTURE)
    repo.delete(chat.id)
    assert ledger.count_since(FUTURE, user) == 1


# --- SqlUserDirectory ---------------------------------------------------------------------------------


def _insert(table: str, user_id: str, status: str) -> None:
    assert table in ("teachers", "students") and user_id.startswith("test-")
    with session_scope() as s:
        s.execute(text(f"insert into {table} (user_id, status) values (:u, :s)"), {"u": user_id, "s": status})


def test_dev_users_resolve_to_their_roles():
    directory = SqlUserDirectory()
    assert directory.role_of("dev-teacher") is Role.TEACHER
    assert directory.role_of("dev-student") is Role.STUDENT
    assert directory.role_of(f"test-unknown-{uuid.uuid4()}") is None


def test_role_rules_for_active_and_inactive_rows(users):
    directory = SqlUserDirectory()
    inactive_teacher, teacher_and_student, inactive_teacher_active_student, inactive_student = (
        users(),
        users(),
        users(),
        users(),
    )
    _insert("teachers", inactive_teacher, "inactive")
    _insert("teachers", teacher_and_student, "active")
    _insert("students", teacher_and_student, "active")
    _insert("teachers", inactive_teacher_active_student, "inactive")
    _insert("students", inactive_teacher_active_student, "active")
    _insert("students", inactive_student, "inactive")

    assert directory.role_of(inactive_teacher) is None
    assert directory.role_of(teacher_and_student) is Role.TEACHER  # an active teacher wins
    assert directory.role_of(inactive_teacher_active_student) is Role.STUDENT
    assert directory.role_of(inactive_student) is None


# --- grants (CLAUDE.md: service_role only) -------------------------------------------------------------


@pytest.mark.parametrize("table", ["pensum_chats", "pensum_chat_messages", "pensum_usage"])
def test_new_tables_are_granted_to_service_role_only_and_have_rls(table):
    with session_scope() as s:
        def has(role, priv):
            return s.execute(text("select has_table_privilege(:r, :t, :p)"), {"r": role, "t": f"public.{table}", "p": priv}).scalar()

        for priv in ("SELECT", "INSERT", "UPDATE", "DELETE"):
            assert has("service_role", priv), f"service_role lacks {priv} on {table}"
            assert not has("anon", priv), f"anon has {priv} on {table}"
            assert not has("authenticated", priv), f"authenticated has {priv} on {table}"
        assert s.execute(text("select relrowsecurity from pg_class where oid = cast(:t as regclass)"), {"t": f"public.{table}"}).scalar()


def test_usage_sequence_is_granted_to_service_role():
    with session_scope() as s:
        assert s.execute(text("select has_sequence_privilege('service_role', 'public.pensum_usage_id_seq', 'USAGE')")).scalar()


# --- ChatService on the real adapters: no connection is held during the model call -----------------------


class PoolCheckingModel:
    def __init__(self):
        self.checked_out_during_call: list[int] = []

    def answer(self, request, tools):
        self.checked_out_during_call.append(ENGINE.pool.checkedout())
        return AssistantReply(f"Se [figuren](kb:{FIG.ref}) og [x](kb:s2/finnes-ikke).", 12, 8)


def test_send_message_holds_no_connection_while_the_model_answers(users):
    teacher = users()
    _insert("teachers", teacher, "active")
    model = PoolCheckingModel()
    service = ChatService(
        chats=SqlChatRepository(),
        usage=SqlUsageLedger(),
        users=SqlUserDirectory(),
        model=model,
        curriculum=golden_curriculum(),
        quota=ChatQuotaPolicy(hourly_per_user=30, daily_total=1_000_000),
        clock=SystemClock(),
    )
    chat = service.start_chat(teacher, "s2", "integrasjon")
    answer = service.send_message(teacher, chat.id, "Hva er arealet under grafen?")

    assert model.checked_out_during_call == [0]
    assert answer.attachments == (FIG,)
    stored = service.get_chat(teacher, chat.id)
    assert [m.role for m in stored.messages] == [MessageRole.USER, MessageRole.ASSISTANT]
    assert stored.messages[1].attachments == (FIG,) and stored.title == "Hva er arealet under grafen?"
    assert SqlUsageLedger().count_since(datetime.now(timezone.utc) - timedelta(hours=1), teacher) == 1
    token = service.share_chat(teacher, chat.id)
    assert service.get_shared(token).messages == tuple(stored.messages)
