"""Chat aggregate and tutoring policies. Pure domain: no mocks, no I/O."""

from __future__ import annotations

import itertools
from datetime import datetime, timedelta, timezone

import pytest

from pensum.tutoring.domain.chat import (
    DEFAULT_TITLE,
    TITLE_LENGTH,
    Attachment,
    Chat,
    InvalidMessage,
    Message,
    MessageRole,
    NotChatOwner,
    Owner,
    QuotaExceeded,
    Role,
    SharingNotAllowed,
)
from pensum.tutoring.domain.policies import MAX_MESSAGE_CHARS, ChatQuotaPolicy, validate_user_message

T0 = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)
TEACHER = Owner("teacher-1", Role.TEACHER)
STUDENT = Owner("student-1", Role.STUDENT)
FIG = Attachment("s2/integrasjon/figur/areal-under-graf", "figure", "Areal under grafen")


def _chat(owner=TEACHER) -> Chat:
    return Chat.start("chat-1", owner, "s2", "integrasjon", T0)


def _q(text="Hva er et integral?", mid="q1", at=T0) -> Message:
    return Message(mid, MessageRole.USER, text, at)


def _a(text="Et areal.", mid="a1", at=T0, attachments=()) -> Message:
    return Message(mid, MessageRole.ASSISTANT, text, at, attachments=attachments, input_tokens=5, output_tokens=3)


def _ids(prefix="n"):
    counter = itertools.count(1)
    return lambda: f"{prefix}{next(counter)}"


# --- start, ownership ---------------------------------------------------------------------


def test_start_is_an_empty_unshared_chat():
    chat = _chat()
    assert (chat.title, chat.created_at, chat.updated_at) == (DEFAULT_TITLE, T0, T0)
    assert chat.messages == [] and chat.pending_messages == []
    assert (chat.share_token, chat.shared_at, chat.copied_from_chat_id) == (None, None, None)
    assert chat.summary().shared is False


def test_ensure_owner():
    chat = _chat()
    chat.ensure_owner("teacher-1")
    with pytest.raises(NotChatOwner):
        chat.ensure_owner("student-1")
    with pytest.raises(NotChatOwner):
        chat.ensure_owner("")


# --- exchanges and titles --------------------------------------------------------------------


def test_add_exchange_appends_question_then_answer_and_marks_them_pending():
    chat = _chat()
    later = T0 + timedelta(minutes=1)
    q, a = _q(), _a(attachments=(FIG,))
    chat.add_exchange(q, a, later)
    assert chat.messages == [q, a]
    assert chat.pending_messages == [q, a]
    assert chat.updated_at == later and chat.created_at == T0


def test_mark_persisted_clears_pending_but_keeps_messages():
    chat = _chat()
    chat.add_exchange(_q(), _a(), T0)
    chat.mark_persisted()
    assert chat.pending_messages == [] and len(chat.messages) == 2
    chat.add_exchange(_q(mid="q2"), _a(mid="a2"), T0)
    assert [m.id for m in chat.pending_messages] == ["q2", "a2"]


@pytest.mark.parametrize(
    "question, title",
    [
        ("Hva er et integral?", "Hva er et integral?"),
        ("  \n\nFørste linje\nAndre linje", "Første linje"),
        ("x" * TITLE_LENGTH, "x" * TITLE_LENGTH),
        ("x" * (TITLE_LENGTH + 1), "x" * (TITLE_LENGTH - 1) + "…"),
        ("   ", DEFAULT_TITLE),
        ("", DEFAULT_TITLE),
    ],
)
def test_title_comes_from_the_first_line_of_the_first_question(question, title):
    chat = _chat()
    chat.add_exchange(_q(question), _a(), T0)
    assert chat.title == title
    assert len(chat.title) <= TITLE_LENGTH


def test_title_is_set_only_by_the_first_exchange():
    chat = _chat()
    chat.add_exchange(_q("Første"), _a(), T0)
    chat.add_exchange(_q("Andre", mid="q2"), _a(mid="a2"), T0)
    assert chat.title == "Første"


@pytest.mark.parametrize(
    "question, answer",
    [
        (_a(mid="x"), _a()),  # two assistant messages
        (_q(), _q(mid="y")),  # two user messages
        (_a(), _q()),  # reversed
    ],
)
def test_add_exchange_rejects_wrong_roles_without_changing_the_chat(question, answer):
    chat = _chat()
    with pytest.raises(ValueError):
        chat.add_exchange(question, answer, T0 + timedelta(hours=1))
    assert chat.messages == [] and chat.pending_messages == []
    assert chat.updated_at == T0 and chat.title == DEFAULT_TITLE


# --- sharing ---------------------------------------------------------------------------------


def test_teacher_can_share_and_sharing_twice_keeps_the_first_link():
    chat = _chat()
    later = T0 + timedelta(hours=1)
    assert chat.share("tok-1", T0, Role.TEACHER) == "tok-1"
    assert chat.share("tok-2", later, Role.TEACHER) == "tok-1"
    assert (chat.share_token, chat.shared_at) == ("tok-1", T0)
    assert chat.summary().shared is True


@pytest.mark.parametrize("owner", [STUDENT, TEACHER])
def test_student_role_cannot_share_even_on_a_chat_started_as_teacher(owner):
    chat = _chat(owner)
    with pytest.raises(SharingNotAllowed):
        chat.share("tok", T0, Role.STUDENT)
    assert (chat.share_token, chat.shared_at) == (None, None)


def test_unshare_clears_the_link_and_a_new_share_gets_a_new_token():
    chat = _chat()
    chat.share("tok-1", T0, Role.TEACHER)
    chat.unshare()
    assert (chat.share_token, chat.shared_at) == (None, None)
    assert chat.summary().shared is False
    assert chat.share("tok-2", T0, Role.TEACHER) == "tok-2"


def test_unshare_of_an_unshared_chat_is_a_no_op():
    chat = _chat()
    chat.unshare()
    assert chat.share_token is None


# --- copy ------------------------------------------------------------------------------------


def test_copy_for_creates_a_new_chat_with_copied_messages_and_never_mutates_the_source():
    source = _chat()
    q, a = _q(at=T0), _a(at=T0 + timedelta(seconds=5), attachments=(FIG,))
    source.add_exchange(q, a, T0 + timedelta(seconds=5))
    source.mark_persisted()
    source.share("tok", T0, Role.TEACHER)
    before = (list(source.messages), list(source.pending_messages), source.owner, source.share_token, source.title, source.updated_at)

    copy_time = T0 + timedelta(days=1)
    copy = source.copy_for(STUDENT, _ids(), copy_time)

    assert (list(source.messages), list(source.pending_messages), source.owner, source.share_token, source.title, source.updated_at) == before
    assert copy.id not in {source.id, *(m.id for m in source.messages)}
    assert copy.owner == STUDENT
    assert copy.copied_from_chat_id == source.id
    assert (copy.subject_id, copy.chapter_id, copy.title) == (source.subject_id, source.chapter_id, source.title)
    assert (copy.created_at, copy.updated_at) == (copy_time, copy_time)
    assert (copy.share_token, copy.shared_at) == (None, None)
    # same content, role, time, attachments and tokens; only the ids change
    assert [m.id for m in copy.messages] != [m.id for m in source.messages]
    assert len({m.id for m in copy.messages}) == 2
    strip = lambda ms: [(m.role, m.content_md, m.created_at, m.attachments, m.input_tokens, m.output_tokens) for m in ms]
    assert strip(copy.messages) == strip(source.messages)
    # every copied message is new, so the repository must insert all of them
    assert copy.pending_messages == copy.messages


def test_copy_does_not_share_lists_with_the_source():
    source = _chat()
    source.add_exchange(_q(), _a(), T0)
    copy = source.copy_for(STUDENT, _ids(), T0)
    copy.add_exchange(_q(mid="q9"), _a(mid="a9"), T0)
    copy.mark_persisted()
    assert len(source.messages) == 2 and len(source.pending_messages) == 2


def test_copy_of_an_empty_chat():
    copy = _chat().copy_for(STUDENT, _ids(), T0)
    assert copy.messages == [] and copy.pending_messages == [] and copy.copied_from_chat_id == "chat-1"


# --- policies --------------------------------------------------------------------------------


def test_validate_user_message_strips():
    assert validate_user_message("  hei \n") == "hei"


@pytest.mark.parametrize("text", ["", "   ", "\n\t", None])
def test_validate_user_message_rejects_empty(text):
    with pytest.raises(InvalidMessage):
        validate_user_message(text)


def test_validate_user_message_length_limit_counts_after_strip():
    assert validate_user_message("x" * MAX_MESSAGE_CHARS) == "x" * MAX_MESSAGE_CHARS
    assert validate_user_message("  " + "x" * MAX_MESSAGE_CHARS + "  ") == "x" * MAX_MESSAGE_CHARS
    with pytest.raises(InvalidMessage):
        validate_user_message("x" * (MAX_MESSAGE_CHARS + 1))


def test_quota_allows_below_both_caps():
    ChatQuotaPolicy(hourly_per_user=3, daily_total=10).check(user_answers_last_hour=2, site_answers_last_day=9)


@pytest.mark.parametrize("used", [3, 4])
def test_quota_blocks_at_the_hourly_cap(used):
    with pytest.raises(QuotaExceeded, match="3 spørsmål denne timen"):
        ChatQuotaPolicy(hourly_per_user=3, daily_total=10).check(user_answers_last_hour=used, site_answers_last_day=0)


@pytest.mark.parametrize("used", [10, 11])
def test_quota_blocks_at_the_daily_site_cap(used):
    with pytest.raises(QuotaExceeded, match="dagens grense"):
        ChatQuotaPolicy(hourly_per_user=3, daily_total=10).check(user_answers_last_hour=0, site_answers_last_day=used)
