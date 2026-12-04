"""POST /upload-new-class with the optional lesson checklist (`pensum`), on a bare Flask app with only classes_bp.

The DB lookups, the insert and the Cloud Tasks enqueue are replaced by recorders, so nothing here touches a database
or production (conftest blanks the production settings first). The real round trip through the local DB is in
integration/test_classes_pensum.py.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import jwt
import pytest
from flask import Flask

from pensum import container
from pensum.curriculum.queries import MAX_LESSON_RULES, CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tests.kb_builder import golden_root
from server_routes import classes as classes_routes
from server_routes import config

TEACHER = "route-teacher"
TEST_SECRET = "upload-class-test-secret"
STUDENTS = ["route-student-1", "route-student-2"]


def _pick(topic="ubestemt-integral", rule="potensregelen", **extra):
    return {"subject_id": "s2", "chapter_id": "integrasjon", "topic_id": topic, "rule_id": rule, **extra}


def _snapshot(topic_id, topic, rule_id, rule):
    return {
        "subject_id": "s2", "chapter_id": "integrasjon", "topic_id": topic_id, "rule_id": rule_id,
        "subject": "Matematikk S2", "chapter": "Integrasjon", "topic": topic, "rule": rule,
    }


POTENS = _snapshot("ubestemt-integral", "Antiderivert og ubestemt integral", "potensregelen", "Potensregelen")
AREAL = _snapshot("bestemt-integral-og-areal", "Bestemt integral og areal", "areal-mellom-to-grafer", "Areal mellom to grafer")


@pytest.fixture
def env(monkeypatch):
    q = CurriculumQueries(FileKnowledgeBase(golden_root()))
    monkeypatch.setattr(container, "curriculum", lambda: q)
    monkeypatch.setattr(config, "SECRET_KEY", TEST_SECRET)  # never mint test logins with a real key
    rec = SimpleNamespace(inserted=[], enqueued=[], looked_up=[])

    def student(sid):
        rec.looked_up.append(sid)
        return [{"firstname_student": sid, "lastname_student": "Elev", "firstname_parent": "Forelder",
                 "email_parent": f"{sid}@example.invalid"}]

    monkeypatch.setattr(classes_routes, "get_student_by_user_id", student)
    monkeypatch.setattr(classes_routes, "get_teacher_by_user_id",
                        lambda uid: [{"firstname": "Tina", "lastname": "Lærer", "email": "teacher@example.invalid"}])
    monkeypatch.setattr(classes_routes, "insert_classes", lambda rows: rec.inserted.append(rows) or True)
    monkeypatch.setattr(classes_routes, "enqueue_email_task", lambda path, payload: rec.enqueued.append((path, payload)))
    app = Flask(__name__)
    app.register_blueprint(classes_routes.classes_bp)
    return app.test_client(), rec


def _auth(user_id=TEACHER):
    now = datetime.now(timezone.utc)
    token = jwt.encode({"user_id": user_id, "iat": now, "exp": now + timedelta(minutes=10)}, TEST_SECRET, algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}


def _post(client, students=STUDENTS, **body):
    payload = {
        "student_user_ids": students,
        "started_at": "2026-12-03T15:00:00Z",
        "ended_at": "2026-12-03T16:30:00Z",
        "comment": "Bra økt",
        "groupclass": len(students) > 1,
        **body,
    }
    return client.post("/upload-new-class", json=payload, headers=_auth())


def test_valid_pensum_is_stored_on_every_row_of_a_group_lesson(env):
    client, rec = env
    r = _post(client, pensum=[_pick(), _pick("bestemt-integral-og-areal", "areal-mellom-to-grafer"), _pick()])
    assert r.status_code == 200, r.get_data(as_text=True)
    (rows,) = rec.inserted
    assert [c.student_user_id for c in rows] == STUDENTS
    assert all(c.teacher_user_id == TEACHER and c.number_of_students == 2 for c in rows)
    assert [c.pensum for c in rows] == [[POTENS, AREAL], [POTENS, AREAL]]  # same list on each row, duplicate dropped


def test_the_email_task_carries_the_pensum(env):
    client, rec = env
    assert _post(client, pensum=[_pick()]).status_code == 200
    ((path, message),) = rec.enqueued
    assert path == "/tasks/send-class-email"
    assert message["pensum"] == [POTENS]
    assert [s["email_parent"] for s in message["students"]] == [f"{s}@example.invalid" for s in STUDENTS]


def test_names_come_from_the_kb_not_the_client(env):
    client, rec = env
    forged = {**_pick(), "rule": "<script>alert(1)</script>", "subject": "Falsk fag", "topic": "x"}
    assert _post(client, students=STUDENTS[:1], pensum=[forged]).status_code == 200
    (rows,) = rec.inserted
    assert rows[0].pensum == [POTENS]
    assert rec.enqueued[0][1]["pensum"] == [POTENS]


INVALID = [
    ("unknown-rule", [_pick(rule="finnes-ikke")], "finner ikke pensumvalget"),
    ("unknown-topic", [_pick(topic="finnes-ikke")], "finner ikke pensumvalget"),
    ("one-bad-among-good", [_pick(), _pick(rule="finnes-ikke")], "finner ikke pensumvalget"),
    ("not-a-list", "s2/integrasjon/ubestemt-integral/potensregelen", "må være en liste"),
    ("object-not-list", {"0": _pick()}, "må være en liste"),
    ("item-missing-rule-id", [{k: v for k, v in _pick().items() if k != "rule_id"}], "trenger subject_id"),
    ("item-not-object", [["s2", "integrasjon"]], "trenger subject_id"),
    ("over-the-cap", [_pick()] * (MAX_LESSON_RULES + 1), f"maks {MAX_LESSON_RULES}"),
]


@pytest.mark.parametrize("pensum, message", [c[1:] for c in INVALID], ids=[c[0] for c in INVALID])
def test_invalid_pensum_is_400_before_anything_is_read_or_written(env, pensum, message):
    client, rec = env
    r = _post(client, pensum=pensum)
    assert r.status_code == 400, r.get_data(as_text=True)
    assert message in r.get_json()["message"]
    assert rec.inserted == [] and rec.enqueued == [] and rec.looked_up == []


@pytest.mark.parametrize("body", [{}, {"pensum": []}, {"pensum": None}, {"pensum": {}}],
                         ids=["absent", "empty-list", "null", "empty-object"])
def test_no_pensum_stores_null_and_sends_an_empty_list(env, body):
    client, rec = env
    assert _post(client, **body).status_code == 200
    (rows,) = rec.inserted
    assert [c.pensum for c in rows] == [None, None]
    assert rec.enqueued[0][1]["pensum"] == []


def test_a_lesson_without_pensum_never_reads_the_kb(env, monkeypatch):
    # a broken KB must not stop teachers from registering lessons
    client, rec = env

    def broken():
        raise RuntimeError("KB is broken")

    monkeypatch.setattr(container, "curriculum", broken)
    assert _post(client).status_code == 200
    assert len(rec.inserted) == 1


def test_upload_needs_a_login(env):
    client, rec = env
    r = client.post("/upload-new-class", json={"student_user_ids": STUDENTS, "pensum": [_pick()]})
    assert r.status_code == 401
    assert rec.inserted == [] and rec.enqueued == []
