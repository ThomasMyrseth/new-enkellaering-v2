"""POST /upload-new-class with a lesson checklist, through the real insert and reads, against the LOCAL Supabase only.

Uses the seeded dev users (dev-teacher, dev-student; `scripts/` seed). Every class row it creates is deleted again.
The module refuses to run against any other host: it raises at import, so the whole run fails loudly (no skip).
The email task is replaced by a recorder (and conftest blanks the Cloud Tasks settings anyway).
"""

from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from flask import Flask
from sqlalchemy import text
from sqlalchemy.engine import make_url

LOCAL_HOSTS = {"127.0.0.1", "localhost"}
_host = make_url(os.environ["POSTGRES_URL"]).host
if _host not in LOCAL_HOSTS:
    raise RuntimeError(f"REFUSING to run DB integration tests: POSTGRES_URL host is {_host!r}, not local.")

from db import session as db_session  # noqa: E402  (POSTGRES_URL must be checked first)
from db.gets import get_classes_for_student, get_classes_for_teacher  # noqa: E402

ENGINE = db_session._get_engine()
if ENGINE.url.host not in LOCAL_HOSTS:  # the engine is cached: check the one actually in use
    raise RuntimeError(f"REFUSING to run DB integration tests: the engine points at {ENGINE.url.host!r}")

from server_routes import classes as classes_routes  # noqa: E402
from server_routes import config  # noqa: E402

TEACHER, STUDENT = "dev-teacher", "dev-student"
TEST_SECRET = "classes-pensum-integration-secret"
COMMENT = "pytest-classes-pensum"  # marks this test's rows, so cleanup can never touch others
PICKS = [
    {"subject_id": "r2", "chapter_id": "integrasjon", "topic_id": "integrasjonsmetoder", "rule_id": "delvis-integrasjon"},
    {"subject_id": "r2", "chapter_id": "integrasjon", "topic_id": "integrasjonsmetoder", "rule_id": "substitusjon"},
]


def _db(sql, **params):
    with ENGINE.begin() as conn:
        result = conn.execute(text(sql), params)
        return result.all() if result.returns_rows else None


@pytest.fixture
def client(monkeypatch):
    if not _db("select 1 from teachers where user_id = :t", t=TEACHER) or not _db(
        "select 1 from students where user_id = :s", s=STUDENT
    ):
        raise RuntimeError(f"seed the local DB first: {TEACHER} and {STUDENT} must exist")
    monkeypatch.setattr(config, "SECRET_KEY", TEST_SECRET)
    enqueued = []
    monkeypatch.setattr(classes_routes, "enqueue_email_task", lambda path, payload: enqueued.append(payload))
    app = Flask(__name__)
    db_session.init_app(app)
    app.register_blueprint(classes_routes.classes_bp)
    yield app.test_client(), enqueued
    _db("delete from classes where teacher_user_id = :t and comment = :c", t=TEACHER, c=COMMENT)


def _post(client, **body):
    now = datetime.now(timezone.utc)
    token = jwt.encode({"user_id": TEACHER, "iat": now, "exp": now + timedelta(minutes=10)}, TEST_SECRET, algorithm="HS256")
    payload = {"student_user_ids": [STUDENT], "started_at": "2026-12-03T15:00:00Z", "ended_at": "2026-12-03T16:00:00Z",
               "comment": COMMENT, **body}
    return client.post("/upload-new-class", json=payload, headers={"Authorization": f"Bearer {token}"})


def _rows():
    return _db("select pensum, jsonb_typeof(pensum) from classes where teacher_user_id = :t and comment = :c",
               t=TEACHER, c=COMMENT)


def test_pensum_round_trips_through_the_db(client):
    c, enqueued = client
    assert _post(c, pensum=PICKS).status_code == 200
    ((pensum, kind),) = _rows()
    assert kind == "array"  # stored as a JSON array, not a JSON string holding one
    assert [(p["topic"], p["rule"]) for p in pensum] == [
        ("Integrasjonsmetoder", "Delvis integrasjon"),
        ("Integrasjonsmetoder", "Substitusjon"),
    ]
    assert pensum[0]["subject"] == "Matematikk R2" and pensum[0]["chapter"] == "Integrasjon"
    assert enqueued[0]["pensum"] == pensum

    # both Min sides read it back with no new endpoint: as_dict() carries the column
    app = Flask(__name__)
    db_session.init_app(app)
    with app.app_context():
        mine = [x for x in get_classes_for_student(STUDENT) if x["comment"] == COMMENT]
        theirs = [x for x in get_classes_for_teacher(TEACHER) if x["comment"] == COMMENT]
    assert [x["pensum"] for x in mine] == [pensum]
    assert [x["pensum"] for x in theirs] == [pensum]


def test_lesson_without_pensum_is_sql_null(client):
    c, _ = client
    assert _post(c).status_code == 200
    assert _rows() == [(None, None)]  # SQL NULL, not the JSON value null


def test_invalid_pensum_inserts_nothing(client):
    c, _ = client
    r = _post(c, pensum=[{**PICKS[0], "rule_id": "finnes-ikke"}])
    assert r.status_code == 400
    assert _rows() == []
