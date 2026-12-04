"""ChatService (tutoring use cases) with in-memory fakes for every port and the real golden knowledge base."""

from __future__ import annotations

from dataclasses import fields
from datetime import timedelta

import pytest

from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tests.kb_builder import valid_files, write
from pensum.tests.tutoring_fakes import T0, golden_curriculum, make_service
from pensum.tutoring.application.knowledge_tools import MAX_ATTACHMENTS, KnowledgeTools
from pensum.tutoring.application.use_cases import SharedChatView
from pensum.tutoring.domain.chat import (
    DEFAULT_TITLE,
    AssistantUnavailable,
    Attachment,
    Chat,
    ChatNotFound,
    InvalidMessage,
    Message,
    MessageRole,
    NotAllowed,
    NotChatOwner,
    Owner,
    QuotaExceeded,
    Role,
    SharingNotAllowed,
)
from pensum.tutoring.domain.policies import HISTORY_WINDOW

TEACHER, STUDENT, STRANGER = "teacher-1", "student-1", "nobody"
ROLES = {TEACHER: Role.TEACHER, STUDENT: Role.STUDENT, "teacher-2": Role.TEACHER}
TASK_REF = "s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2"
FIG_REF = "s2/integrasjon/figur/areal-under-graf"


@pytest.fixture(scope="module")
def golden():
    return golden_curriculum()


@pytest.fixture
def svc(golden):
    return make_service(ROLES, golden)


def _start(service, user=TEACHER):
    return service.start_chat(user, "s2", "integrasjon")


# --- start ------------------------------------------------------------------------------------


def test_start_chat_saves_a_new_chat_owned_by_the_users_current_role(svc):
    service, repo, *_ = svc
    chat = _start(service, STUDENT)
    stored = repo.rows[chat.id]
    assert stored.owner == Owner(STUDENT, Role.STUDENT)
    assert (stored.subject_id, stored.chapter_id, stored.title) == ("s2", "integrasjon", DEFAULT_TITLE)
    assert stored.messages == []


def test_start_chat_unknown_chapter_is_not_found_and_saves_nothing(svc):
    service, repo, *_ = svc
    for subject, chapter in [("s2", "finnes-ikke"), ("finnes-ikke", "integrasjon")]:
        with pytest.raises(ChatNotFound):
            service.start_chat(TEACHER, subject, chapter)
    assert repo.rows == {}


def test_start_chat_on_an_unpublished_chapter_is_not_found(tmp_path):
    files = {**valid_files("synlig", navn="Synlig"), **valid_files("skjult", navn="Skjult", publisert="nei")}
    service, repo, *_ = make_service(ROLES, CurriculumQueries(FileKnowledgeBase(write(tmp_path, files))))
    with pytest.raises(ChatNotFound):
        service.start_chat(TEACHER, "skjult", "integrasjon")
    assert repo.rows == {}
    assert service.start_chat(TEACHER, "synlig", "integrasjon").subject_id == "synlig"  # control


def test_start_chat_without_a_role_is_not_allowed(svc):
    service, repo, *_ = svc
    with pytest.raises(NotAllowed):
        service.start_chat(STRANGER, "s2", "integrasjon")
    assert repo.rows == {}


# --- ownership: only the owner sees or changes a chat --------------------------------------


def test_only_the_owner_can_get_list_delete_send_share_unshare(svc):
    service, repo, usage, _, model, _ = svc
    chat = _start(service, TEACHER)
    other = "teacher-2"
    with pytest.raises(NotChatOwner):
        service.get_chat(other, chat.id)
    with pytest.raises(NotChatOwner):
        service.delete_chat(other, chat.id)
    with pytest.raises(NotChatOwner):
        service.send_message(other, chat.id, "Hei")
    with pytest.raises(NotChatOwner):
        service.share_chat(other, chat.id)
    service.share_chat(TEACHER, chat.id)
    with pytest.raises(NotChatOwner):
        service.unshare_chat(other, chat.id)
    assert service.list_chats(other) == []
    # nothing changed: the chat is still there, still shared, no model call, no usage
    assert chat.id in repo.rows and repo.rows[chat.id].share_token is not None
    assert model.calls == [] and usage.rows == []


def test_unknown_chat_is_not_found(svc):
    service, *_ = svc
    for call in (service.get_chat, service.delete_chat, service.share_chat, service.unshare_chat):
        with pytest.raises(ChatNotFound):
            call(TEACHER, "00000000-0000-0000-0000-000000000000")
    with pytest.raises(ChatNotFound):
        service.send_message(TEACHER, "00000000-0000-0000-0000-000000000000", "Hei")


@pytest.mark.parametrize("method", ["start", "send", "share"])
def test_a_user_who_lost_their_role_cannot_start_ask_or_share(svc, method):
    service, repo, usage, users, model, _ = svc
    chat = _start(service, TEACHER)
    del users.roles[TEACHER]  # e.g. the teacher was set inactive
    calls = {
        "start": lambda: service.start_chat(TEACHER, "s2", "integrasjon"),
        "send": lambda: service.send_message(TEACHER, chat.id, "Hei"),
        "share": lambda: service.share_chat(TEACHER, chat.id),
    }
    with pytest.raises(NotAllowed):
        calls[method]()
    assert list(repo.rows) == [chat.id] and repo.rows[chat.id].share_token is None
    assert model.calls == [] and usage.rows == []


def test_an_inactive_owner_can_still_read_unshare_and_delete_own_chats(svc):
    # privacy page, section 5: chats are kept until you delete them, and a teacher can stop sharing at any time
    service, repo, _, users, _, _ = svc
    chat = _start(service, TEACHER)
    service.share_chat(TEACHER, chat.id)
    del users.roles[TEACHER]
    assert [c.id for c in service.list_chats(TEACHER)] == [chat.id]
    assert service.get_chat(TEACHER, chat.id).id == chat.id
    service.unshare_chat(TEACHER, chat.id)
    assert repo.rows[chat.id].share_token is None
    service.delete_chat(TEACHER, chat.id)
    assert chat.id not in repo.rows


def test_a_shared_link_stops_working_when_the_teacher_is_no_longer_active(svc):
    service, _, _, users, _, _ = svc
    chat = _start(service, TEACHER)
    token = service.share_chat(TEACHER, chat.id).rsplit("/", 1)[-1]
    service.get_shared(token)  # works while the teacher is active
    del users.roles[TEACHER]
    with pytest.raises(ChatNotFound):
        service.get_shared(token)
    with pytest.raises(ChatNotFound):
        service.copy_shared(STUDENT, token)


def test_list_chats_returns_own_chats_newest_first_with_filters(tmp_path):
    files = {**valid_files("fag-a"), **valid_files("fag-b")}
    service, *_ = make_service(ROLES, CurriculumQueries(FileKnowledgeBase(write(tmp_path, files))))
    first = service.start_chat(TEACHER, "fag-a", "integrasjon")
    second = service.start_chat(TEACHER, "fag-b", "integrasjon")
    service.start_chat("teacher-2", "fag-a", "integrasjon")
    assert [c.id for c in service.list_chats(TEACHER)] == [second.id, first.id]
    assert [c.id for c in service.list_chats(TEACHER, subject_id="fag-a")] == [first.id]
    assert [c.id for c in service.list_chats(TEACHER, subject_id="fag-a", chapter_id="nei")] == []


def test_delete_removes_the_chat(svc):
    service, repo, *_ = svc
    chat = _start(service)
    service.delete_chat(TEACHER, chat.id)
    assert repo.rows == {}
    with pytest.raises(ChatNotFound):
        service.get_chat(TEACHER, chat.id)


# --- send_message ---------------------------------------------------------------------------


def test_send_message_saves_question_and_answer_and_records_usage(svc):
    service, repo, usage, _, model, _ = svc
    chat = _start(service, STUDENT)
    answer = service.send_message(STUDENT, chat.id, "  Hva er et integral?\n")

    stored = repo.rows[chat.id]
    q, a = stored.messages
    assert (q.role, q.content_md) == (MessageRole.USER, "Hva er et integral?")
    assert (a.role, a.content_md, a.input_tokens, a.output_tokens) == (MessageRole.ASSISTANT, "Svar", 11, 7)
    assert a == answer
    assert q.created_at < a.created_at == stored.updated_at  # question time is before the model call
    assert stored.title == "Hva er et integral?"
    assert repo.saved_pending[-1] == [q, a]  # only the new exchange is inserted
    assert usage.rows == [(STUDENT, 11, 7, a.created_at)]
    assert len(model.calls) == 1


def test_send_message_request_has_role_chapter_context_and_question(svc, golden):
    service, _, _, _, model, _ = svc
    chat = _start(service, TEACHER)
    service.send_message(TEACHER, chat.id, "Hva er viktig?")
    (request, tools), = model.calls
    subject, chapter = golden.chapter("s2", "integrasjon")
    assert request.role is Role.TEACHER
    assert (request.subject_name, request.stage) == ("Matematikk S2", "VG3")
    assert request.chapter_context_md == CurriculumQueries.chapter_markdown(subject, chapter)
    assert "kb:s2/integrasjon/bestemt-integral-og-areal" in request.chapter_context_md
    assert request.question == "Hva er viktig?"
    assert request.history == ()
    assert isinstance(tools, KnowledgeTools)
    hits = tools.search_kb("integral", only_this_subject=True)
    assert hits and all(h["ref"].startswith("kb:s2/") for h in hits)


def test_send_message_uses_the_current_role(svc):
    service, _, _, users, model, _ = svc
    chat = _start(service, TEACHER)
    users.roles[TEACHER] = Role.STUDENT  # now only active as a student
    service.send_message(TEACHER, chat.id, "Hei")
    assert model.calls[0][0].role is Role.STUDENT


def test_history_is_the_previous_messages_oldest_first(svc):
    service, _, _, _, model, _ = svc
    chat = _start(service)
    model.reply = model.reply.__class__("Første svar", 1, 1)
    service.send_message(TEACHER, chat.id, "Første")
    model.reply = model.reply.__class__("Andre svar", 1, 1)
    service.send_message(TEACHER, chat.id, "Andre")
    assert model.calls[1][0].history == ((MessageRole.USER, "Første"), (MessageRole.ASSISTANT, "Første svar"))
    assert model.calls[1][0].question == "Andre"


def test_history_sent_to_the_model_is_capped_at_20_messages(svc):
    service, repo, _, _, model, _ = svc
    chat = _start(service)
    stored = repo.rows[chat.id]
    for i in range(15):  # 30 messages
        stored.add_exchange(
            Message(f"q{i}", MessageRole.USER, f"spørsmål {i}", T0),
            Message(f"a{i}", MessageRole.ASSISTANT, f"svar {i}", T0),
            T0,
        )
    stored.mark_persisted()
    service.send_message(TEACHER, chat.id, "Nytt")
    history = model.calls[0][0].history
    assert HISTORY_WINDOW == 20 and len(history) == 20
    assert history == tuple((m.role, m.content_md) for m in stored.messages[-20:])
    assert history[0] == (MessageRole.USER, "spørsmål 5") and history[-1] == (MessageRole.ASSISTANT, "svar 14")
    assert len(repo.rows[chat.id].messages) == 32  # the window limits the prompt, not the saved chat


def test_chapter_unpublished_after_start_answers_without_chapter_context(svc):
    service, repo, _, _, model, _ = svc
    gone = Chat.start("c-gone", Owner(TEACHER, Role.TEACHER), "borte", "kapittel", T0)
    repo.save(gone)
    service.send_message(TEACHER, "c-gone", "Hei")
    request, tools = model.calls[0]
    assert request.chapter_context_md == "(Kapittelet er ikke tilgjengelig lenger.)"
    assert (request.subject_name, request.stage) == ("borte", "")
    assert len(repo.rows["c-gone"].messages) == 2


@pytest.mark.parametrize("text", ["", "   ", "x" * 2001])
def test_invalid_message_is_rejected_before_quota_and_model(svc, text):
    service, repo, usage, _, model, _ = svc
    chat = _start(service)
    with pytest.raises(InvalidMessage):
        service.send_message(TEACHER, chat.id, text)
    assert model.calls == [] and usage.rows == [] and repo.rows[chat.id].messages == []


def test_hourly_quota_blocks_before_the_model_is_called():
    service, repo, usage, _, model, clock = make_service(ROLES, golden_curriculum(), hourly=2)
    chat = _start(service)
    service.send_message(TEACHER, chat.id, "1")
    service.send_message(TEACHER, chat.id, "2")
    with pytest.raises(QuotaExceeded):
        service.send_message(TEACHER, chat.id, "3")
    assert len(model.calls) == 2 and len(usage.rows) == 2
    assert len(repo.rows[chat.id].messages) == 4
    # other users have their own hourly budget
    service.send_message(STUDENT, _start(service, STUDENT).id, "Hei")
    # an hour later the user may ask again
    clock.t += timedelta(hours=1)
    service.send_message(TEACHER, chat.id, "4")
    assert len(model.calls) == 4


def test_daily_site_quota_counts_every_user():
    service, _, usage, _, model, _ = make_service(ROLES, golden_curriculum(), daily=3)
    for i in range(3):
        usage.record(f"someone-{i}", 1, 1, T0)
    chat = _start(service, STUDENT)
    with pytest.raises(QuotaExceeded, match="dagens grense"):
        service.send_message(STUDENT, chat.id, "Hei")
    assert model.calls == []


def test_daily_site_quota_ignores_answers_older_than_a_day():
    service, _, usage, _, model, _ = make_service(ROLES, golden_curriculum(), daily=3)
    for i in range(3):
        usage.record(f"someone-{i}", 1, 1, T0 - timedelta(days=1, seconds=10))
    service.send_message(STUDENT, _start(service, STUDENT).id, "Hei")
    assert len(model.calls) == 1


def test_deleting_chats_does_not_reset_the_quota():
    service, _, usage, _, model, _ = make_service(ROLES, golden_curriculum(), hourly=1)
    chat = _start(service)
    service.send_message(TEACHER, chat.id, "1")
    service.delete_chat(TEACHER, chat.id)
    assert usage.count_since(T0, TEACHER) == 1
    fresh = _start(service)
    with pytest.raises(QuotaExceeded):
        service.send_message(TEACHER, fresh.id, "2")
    assert len(model.calls) == 1


def test_model_failure_saves_no_messages_but_counts_the_attempt(svc):
    service, repo, usage, _, model, _ = svc
    chat = _start(service)
    model.error = AssistantUnavailable("nede")
    with pytest.raises(AssistantUnavailable):
        service.send_message(TEACHER, chat.id, "Hei")
    assert repo.rows[chat.id].messages == [] and repo.rows[chat.id].title == DEFAULT_TITLE
    # a failed run may still have spent tokens, so it counts toward the quota (with 0 known tokens)
    assert [(u, i, o) for u, i, o, _ in usage.rows] == [(TEACHER, 0, 0)]


def test_failed_runs_cannot_get_around_the_hourly_cap():
    service, _, usage, _, model, _ = make_service(ROLES, golden_curriculum(), hourly=2)
    chat = _start(service)
    model.error = AssistantUnavailable("nede")
    for _ in range(2):
        with pytest.raises(AssistantUnavailable):
            service.send_message(TEACHER, chat.id, "Hei")
    model.error = None
    with pytest.raises(QuotaExceeded):
        service.send_message(TEACHER, chat.id, "Hei igjen")
    assert len(usage.rows) == 2


def test_known_kb_links_become_attachments_and_unknown_ones_are_dropped(svc):
    service, repo, _, _, model, _ = svc
    model.reply = model.reply.__class__(
        f"Se [oppgaven](kb:{TASK_REF}), [figuren]( kb:{FIG_REF} ), [igjen](kb:{TASK_REF}), "
        "[oppdiktet](kb:s2/integrasjon/finnes-ikke), [annet fag](kb:r2/integrasjon), "
        "[ugyldig](kb:../../etc/passwd), [web](https://example.com) og kb:s2 uten lenke.",
        1,
        1,
    )
    answer = service.send_message(TEACHER, _start(service).id, "Hei")
    assert answer.attachments == (
        Attachment(TASK_REF, "task", "Finn f ut fra f′ og et areal"),
        Attachment(FIG_REF, "figure", "Areal under grafen"),
    )
    assert repo.rows[next(iter(repo.rows))].messages[1].attachments == answer.attachments


def test_attachments_are_capped(svc, golden):
    service, _, _, _, model, _ = svc
    refs = ["s2", "s2/integrasjon", FIG_REF, TASK_REF] + [
        f"s2/integrasjon/{t.id}" for t in golden.chapter("s2", "integrasjon")[1].topics
    ] + ["s2/integrasjon/ubestemt-integral/oppgave/oving-1"]
    assert len(refs) > MAX_ATTACHMENTS
    model.reply = model.reply.__class__(" ".join(f"[x](kb:{r})" for r in refs), 1, 1)
    answer = service.send_message(TEACHER, _start(service).id, "Hei")
    assert [a.ref for a in answer.attachments] == refs[:MAX_ATTACHMENTS]


# --- share, unshare, shared view, copy --------------------------------------------------------


def test_teacher_shares_and_sharing_twice_returns_the_same_token(svc):
    service, repo, *_ = svc
    chat = _start(service, TEACHER)
    token = service.share_chat(TEACHER, chat.id)
    assert token and repo.rows[chat.id].share_token == token
    assert service.share_chat(TEACHER, chat.id) == token
    assert service.list_chats(TEACHER)[0].shared is True


def test_student_cannot_share(svc):
    service, repo, *_ = svc
    chat = _start(service, STUDENT)
    with pytest.raises(SharingNotAllowed):
        service.share_chat(STUDENT, chat.id)
    assert repo.rows[chat.id].share_token is None


def test_sharing_rechecks_the_role_at_share_time(svc):
    service, repo, _, users, *_ = svc
    chat = _start(service, TEACHER)  # stored owner role: teacher
    users.roles[TEACHER] = Role.STUDENT  # no longer an active teacher, still an active student
    with pytest.raises(SharingNotAllowed):
        service.share_chat(TEACHER, chat.id)
    assert repo.rows[chat.id].share_token is None


def test_shared_view_has_messages_and_no_owner_id(svc):
    service, *_ = svc
    chat = _start(service, TEACHER)
    service.send_message(TEACHER, chat.id, "Hva er et integral?")
    view = service.get_shared(service.share_chat(TEACHER, chat.id))
    assert isinstance(view, SharedChatView)
    assert {f.name for f in fields(view)} == {"title", "subject_id", "chapter_id", "shared_by_role", "messages"}
    assert TEACHER not in repr(view)
    assert view.shared_by_role is Role.TEACHER
    assert [m.content_md for m in view.messages] == ["Hva er et integral?", "Svar"]


@pytest.mark.parametrize("token", ["", "finnes-ikke-123456789"])
def test_unknown_or_empty_share_token_is_not_found(svc, token):
    service, *_ = svc
    with pytest.raises(ChatNotFound):
        service.get_shared(token)
    with pytest.raises(ChatNotFound):
        service.copy_shared(STUDENT, token)


def test_unshare_makes_the_old_token_not_found(svc):
    service, repo, *_ = svc
    chat = _start(service, TEACHER)
    token = service.share_chat(TEACHER, chat.id)
    service.unshare_chat(TEACHER, chat.id)
    assert repo.rows[chat.id].share_token is None
    with pytest.raises(ChatNotFound):
        service.get_shared(token)
    with pytest.raises(ChatNotFound):
        service.copy_shared(STUDENT, token)
    assert service.share_chat(TEACHER, chat.id) != token  # sharing again gives a new link


def test_copy_shared_creates_a_new_chat_for_the_copier_and_leaves_the_source_alone(svc):
    service, repo, *_ = svc
    source = _start(service, TEACHER)
    service.send_message(TEACHER, source.id, "Hva er et integral?")
    token = service.share_chat(TEACHER, source.id)
    before = repo.get(source.id)

    copy = service.copy_shared(STUDENT, token)

    assert copy.id != source.id and copy.id in repo.rows
    assert copy.owner == Owner(STUDENT, Role.STUDENT)
    assert copy.copied_from_chat_id == source.id
    assert copy.share_token is None
    assert [(m.role, m.content_md) for m in copy.messages] == [(m.role, m.content_md) for m in before.messages]
    assert not {m.id for m in copy.messages} & {m.id for m in before.messages}
    assert repo.saved_pending[-1] == copy.messages  # every copied message is inserted
    after = repo.get(source.id)
    assert (after.owner, after.messages, after.share_token, after.title) == (before.owner, before.messages, before.share_token, before.title)
    assert [c.id for c in service.list_chats(STUDENT)] == [copy.id]
    # the copier owns the copy, the source owner does not
    service.send_message(STUDENT, copy.id, "Og så?")
    with pytest.raises(NotChatOwner):
        service.get_chat(TEACHER, copy.id)
    assert len(repo.get(source.id).messages) == 2


def test_copy_shared_requires_a_role(svc):
    service, repo, *_ = svc
    token = service.share_chat(TEACHER, _start(service, TEACHER).id)
    with pytest.raises(NotAllowed):
        service.copy_shared(STRANGER, token)
    assert len(repo.rows) == 1
