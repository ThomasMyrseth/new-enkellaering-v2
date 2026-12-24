"""The routes that leaked data or ran jobs without a login (TODO.md, 2026-12-23 audit) now check who is calling.

Bare Flask apps with only the blueprint under test; every DB helper is stubbed, so nothing touches a database
and no email is sent.
"""

from __future__ import annotations

import pytest
from flask import Flask

import db.gets
from server_routes import classes as classes_routes
from server_routes import config
from server_routes import email as email_routes
from server_routes import order as order_routes
from server_routes import teacher as teacher_routes

TEST_SECRET = "public-route-leak-test-secret"
ADMIN, TEACHER, OTHER = "admin-uid", "teacher-uid", "other-teacher-uid"


@pytest.fixture(autouse=True)
def _stubs(monkeypatch):
    monkeypatch.setattr(config, "SECRET_KEY", TEST_SECRET)
    admin = lambda uid: uid == ADMIN  # noqa: E731
    monkeypatch.setattr(db.gets, "is_admin", admin)  # admin_or_scheduler imports it at call time
    monkeypatch.setattr(order_routes, "is_admin", admin)
    monkeypatch.setattr(teacher_routes, "is_admin", admin)


def _auth(user_id, kind=None):
    return {"Authorization": f"Bearer {config.generate_token(user_id, kind=kind)}"}


def _client(bp):
    app = Flask(__name__)
    app.register_blueprint(bp)
    return app.test_client()


FULL_TEACHER = {
    "user_id": TEACHER, "firstname": "Kari", "lastname": "Lærer", "email": "kari@x.no", "phone": "1",
    "address": "Gate 1", "postal_code": "0001", "hourly_pay": "300", "notes": "admin-notat", "admin": False,
    "location": "Oslo", "digital_tutouring": True, "physical_tutouring": False, "status": "active",
}


# --- /get-teacher-student ------------------------------------------------------------------------------------------


@pytest.fixture
def ts_client(monkeypatch):
    rows = [
        {"relation": {"teacher_user_id": TEACHER, "student_user_id": "s1"}, "teacher": dict(FULL_TEACHER),
         "student": {"user_id": "s1", "email_parent": "p1@x.no", "notes": "admin-notat"}},
        {"relation": {"teacher_user_id": OTHER, "student_user_id": "s2"}, "teacher": {"user_id": OTHER},
         "student": {"user_id": "s2", "email_parent": "p2@x.no", "notes": "n"}},
    ]
    monkeypatch.setattr(order_routes, "get_teacher_student", lambda: [dict(r) for r in rows])
    return _client(order_routes.order_bp)


def test_teacher_student_needs_a_login(ts_client):
    assert ts_client.get("/get-teacher-student").status_code == 401


def test_teacher_student_refuses_learner_tokens(ts_client):
    assert ts_client.get("/get-teacher-student", headers=_auth("kid", kind=config.LEARNER_KIND)).status_code == 403


def test_admin_gets_every_link(ts_client):
    body = ts_client.get("/get-teacher-student", headers=_auth(ADMIN)).get_json()
    assert len(body["teacher_student"]) == 2


def test_teacher_gets_only_own_families_without_admin_notes(ts_client):
    links = ts_client.get("/get-teacher-student", headers=_auth(TEACHER)).get_json()["teacher_student"]
    assert [link["student"]["user_id"] for link in links] == ["s1"]
    assert "notes" not in links[0]["student"] and "notes" not in links[0]["teacher"]
    assert links[0]["teacher"]["hourly_pay"] == "300"  # their own pay; Min side computes earnings from it


def test_someone_with_no_links_gets_nothing(ts_client):
    assert ts_client.get("/get-teacher-student", headers=_auth("parent-uid")).get_json() == {"teacher_student": []}


# --- /get-all-teachers and /get-all-teachers-join-students --------------------------------------------------------


@pytest.fixture
def teacher_client(monkeypatch):
    monkeypatch.setattr(teacher_routes, "get_all_teachers", lambda: [dict(FULL_TEACHER)])
    monkeypatch.setattr(teacher_routes, "get_all_teachers_inc_resigned", lambda: [dict(FULL_TEACHER), {"user_id": "gone"}])
    monkeypatch.setattr(teacher_routes, "get_all_teachers_join_students", lambda: [{"student": {"email_parent": "p@x.no"}}])
    return _client(teacher_routes.teacher_bp)


@pytest.mark.parametrize("headers", [{}, None])
def test_public_teacher_list_has_no_private_fields(teacher_client, headers):
    headers = headers if headers is not None else _auth(TEACHER)  # logged-in non-admins get the public list too
    teachers = teacher_client.get("/get-all-teachers?resigned=true", headers=headers).get_json()["teachers"]
    assert teachers == [{
        "user_id": TEACHER, "firstname": "Kari", "lastname": "Lærer", "location": "Oslo",
        "digital_tutouring": True, "physical_tutouring": False, "status": "active",
    }]


def test_admin_gets_full_teacher_rows_and_resigned(teacher_client):
    teachers = teacher_client.get("/get-all-teachers?resigned=true", headers=_auth(ADMIN)).get_json()["teachers"]
    assert len(teachers) == 2 and teachers[0]["hourly_pay"] == "300"


def test_teachers_join_students_is_admin_only(teacher_client):
    assert teacher_client.get("/get-all-teachers-join-students").status_code == 401
    assert teacher_client.get("/get-all-teachers-join-students", headers=_auth(TEACHER)).status_code == 403
    assert teacher_client.get("/get-all-teachers-join-students", headers=_auth(ADMIN)).status_code == 200


# --- job routes: admin token or scheduler OIDC ---------------------------------------------------------------------

JOB_ROUTES = [
    (order_routes.order_bp, "/hide-old-orders"),
    (teacher_routes.teacher_bp, "/send-email-to-teachers-without-about-me"),
    (teacher_routes.teacher_bp, "/send-email-to-teachers-without-quizes"),
    (classes_routes.classes_bp, "/send-email-to-teachers-and-students-with-few-classes"),
    (email_routes.mail_bp, "/send-hello-email"),
    (email_routes.mail_bp, "/send-email-about-inactive-students-to-admin"),
]


@pytest.mark.parametrize("bp,path", JOB_ROUTES)
def test_job_routes_refuse_anonymous_and_non_admins(bp, path):
    client = _client(bp)
    assert client.get(path).status_code == 401  # no token: falls through to the OIDC check, which refuses
    assert client.get(path, headers={"Authorization": "Bearer not-a-google-token"}).status_code == 401
    assert client.get(path, headers=_auth(TEACHER)).status_code == 403
    assert client.get(path, headers=_auth("kid", kind=config.LEARNER_KIND)).status_code == 401


def test_admin_or_scheduler_lets_an_admin_through():
    app = Flask(__name__)

    @app.get("/job")
    @config.admin_or_scheduler
    def job():
        return {"ran": True}

    client = app.test_client()
    assert client.get("/job", headers=_auth(ADMIN)).get_json() == {"ran": True}
    assert client.get("/job", headers=_auth(TEACHER)).status_code == 403
