"""Stream A ownership checks through the REAL db.gets helpers, against the LOCAL Supabase only.

test_route_auth.py stubs every helper; this file proves the checks also hold with the real row shapes
(UUID row_id vs the string the browser sends, the nested help_sessions key, Text user ids). Uses the seeded dev users
(dev-teacher, dev-student). Every row it creates carries MARK and is deleted again. Refuses to run on any other host.
"""

from __future__ import annotations

import os
import uuid

import pytest
from flask import Flask
from sqlalchemy import text
from sqlalchemy.engine import make_url

LOCAL_HOSTS = {"127.0.0.1", "localhost"}
_host = make_url(os.environ["POSTGRES_URL"]).host
if _host not in LOCAL_HOSTS:
    raise RuntimeError(f"REFUSING to run DB integration tests: POSTGRES_URL host is {_host!r}, not local.")

from db import session as db_session  # noqa: E402  (POSTGRES_URL must be checked first)

ENGINE = db_session._get_engine()
if ENGINE.url.host not in LOCAL_HOSTS:  # the engine is cached: check the one actually in use
    raise RuntimeError(f"REFUSING to run DB integration tests: the engine points at {ENGINE.url.host!r}")

from server_routes import config  # noqa: E402
from server_routes import help as help_routes  # noqa: E402
from server_routes import order as order_routes  # noqa: E402
from server_routes import review as review_routes  # noqa: E402
from server_routes import student as student_routes  # noqa: E402

TEACHER, STUDENT, STRANGER = "dev-teacher", "dev-student", "pytest-route-ownership-stranger"
MARK = "pytest-route-ownership"


def _db(sql, **params):
    with ENGINE.begin() as conn:
        result = conn.execute(text(sql), params)
        return result.all() if result.returns_rows else None


def _cleanup():
    _db("delete from help_queue where student_name = :m", m=MARK)
    _db("delete from help_sessions where zoom_link = :m", m=MARK)
    _db("delete from teacher_student where order_comments = :m", m=MARK)
    _db("delete from reviews where student_user_id = :s and comment = :m", s=STUDENT, m=MARK)


@pytest.fixture
def client(monkeypatch):
    if not _db("select 1 from teachers where user_id = :t", t=TEACHER) or not _db(
        "select 1 from students where user_id = :s", s=STUDENT
    ):
        raise RuntimeError(f"seed the local DB first: {TEACHER} and {STUDENT} must exist")
    monkeypatch.setattr(config, "SECRET_KEY", "route-ownership-integration-secret")
    emails = []
    monkeypatch.setattr(order_routes, "enqueue_email_task", lambda path, payload: emails.append(payload))
    monkeypatch.setattr(help_routes, "enqueue_email_task", lambda path, payload: emails.append(payload))
    app = Flask(__name__)
    db_session.init_app(app)
    for bp in (order_routes.order_bp, review_routes.review_bp, help_routes.help_bp, student_routes.student_bp):
        app.register_blueprint(bp)
    _cleanup()
    yield app.test_client(), emails
    _cleanup()


def _auth(user_id):
    return {"Authorization": f"Bearer {config.generate_token(user_id)}"}


def _link(accepted):
    row_id = uuid.uuid4()
    _db("insert into teacher_student (row_id, teacher_user_id, student_user_id, teacher_accepted_student, order_comments)"
        " values (:r, :t, :s, :a, :m)", r=row_id, t=TEACHER, s=STUDENT, a=accepted, m=MARK)
    return str(row_id)


def _row(row_id):
    return _db("select teacher_accepted_student, hidden from teacher_student where row_id = :r", r=row_id)[0]


def test_cansel_order_only_by_the_family_that_ordered(client):
    c, _ = client
    row_id = _link(accepted=None)
    assert c.post("/cansel-order", json={"row_id": row_id}, headers=_auth(STRANGER)).status_code == 403
    assert _row(row_id).hidden is False
    assert c.post("/cansel-order", json={"row_id": row_id}, headers=_auth(STUDENT)).status_code == 200
    assert _row(row_id).hidden is True


def test_teacher_accepts_only_own_pending_row(client):
    c, emails = client
    row_id = _link(accepted=None)
    body = {"row_id": row_id, "student_user_id": STUDENT, "firstname_student": "F",
            "mail_student": "f@example.invalid", "accept": True}
    assert c.post("/teacher-accepts", json=body, headers=_auth(STRANGER)).status_code == 403
    assert _row(row_id).teacher_accepted_student is None and emails == []
    assert c.post("/teacher-accepts", json=body, headers=_auth(TEACHER)).status_code == 200
    assert _row(row_id).teacher_accepted_student is True and len(emails) == 1
    # no longer pending, so a second click (or a replay) is refused
    assert c.post("/teacher-accepts", json=body, headers=_auth(TEACHER)).status_code == 403


def test_upload_review_needs_accepted_link(client):
    c, _ = client
    body = {"teacher_user_id": TEACHER, "rating": 5, "comment": MARK, "name": "Kari"}
    pending = _link(accepted=None)
    if not _db("select 1 from teacher_student where teacher_user_id = :t and student_user_id = :s"
               " and teacher_accepted_student and hidden is not true", t=TEACHER, s=STUDENT):
        # only a pending order so far: not enough to review
        assert c.post("/upload-review", json=body, headers=_auth(STUDENT)).status_code == 403
    _db("update teacher_student set teacher_accepted_student = true where row_id = :r", r=pending)
    assert c.post("/upload-review", json=body, headers=_auth(STRANGER)).status_code == 403
    assert c.post("/upload-review", json=body, headers=_auth(STUDENT)).status_code == 200
    assert _db("select count(*) from reviews where student_user_id = :s and comment = :m", s=STUDENT, m=MARK)[0][0] == 1


def test_help_admit_only_by_the_session_teacher(client):
    c, _ = client
    session_id = _db("insert into help_sessions (teacher_user_id, created_by_user_id, zoom_link) values (:t, :t, :m)"
                     " returning session_id", t=TEACHER, m=MARK)[0][0]
    queue_id = str(_db("insert into help_queue (student_name, subject, assigned_session_id) values (:m, 'r1', :s)"
                       " returning queue_id", m=MARK, s=session_id)[0][0])
    unassigned = str(_db("insert into help_queue (student_name, subject) values (:m, 'r1') returning queue_id",
                         m=MARK)[0][0])

    def status(qid):
        return _db("select status from help_queue where queue_id = :q", q=qid)[0][0]

    assert c.post(f"/teacher/queue/{queue_id}/admit", headers=_auth(STRANGER)).status_code == 403
    assert c.post(f"/teacher/queue/{unassigned}/admit", headers=_auth(TEACHER)).status_code == 403
    assert status(queue_id) == status(unassigned) == "waiting"
    assert c.post(f"/teacher/queue/{queue_id}/admit", headers=_auth(TEACHER)).status_code == 200
    assert status(queue_id) == "admitted"


def test_students_without_teacher_refused_for_non_admin_teacher(client):
    c, _ = client
    assert not _db("select admin from teachers where user_id = :t", t=TEACHER)[0][0]  # seed: dev-teacher is no admin
    r = c.get("/get-student-without-teacher", headers=_auth(TEACHER))
    assert r.status_code == 403 and "students" not in (r.json or {})
