"""Login checks before learners can log in (course plan, stream A): token kinds and the role/ownership checks.

Bare Flask apps with only the blueprint under test. Every DB helper the route calls is replaced by a stub, so nothing
here touches a database (conftest blanks the production settings first). Audit: docs/security/token-route-audit-2026-12-23.md.
"""

from __future__ import annotations

import io
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from flask import Flask

from server_routes import config
from server_routes import help as help_routes
from server_routes import order as order_routes
from server_routes import review as review_routes
from server_routes import student as student_routes
from server_routes import teacher_images_and_about_me as image_routes

TEST_SECRET = "route-auth-test-secret"


@pytest.fixture(autouse=True)
def _secret(monkeypatch):
    monkeypatch.setattr(config, "SECRET_KEY", TEST_SECRET)  # never mint test logins with a real key


def _auth(user_id, kind=None):
    return {"Authorization": f"Bearer {config.generate_token(user_id, kind=kind)}"}


def _client(*blueprints):
    app = Flask(__name__)
    for bp in blueprints:
        app.register_blueprint(bp)
    return app.test_client()


# --- token kinds ---------------------------------------------------------------------------------------------------


@pytest.fixture
def kinds_client():
    app = Flask(__name__)

    @app.get("/normal")
    @config.token_required
    def normal(user_id):
        return {"user_id": user_id}

    @app.get("/kurs")
    @config.learner_required
    def kurs(user_id):
        return {"user_id": user_id}

    return app.test_client()


def test_default_token_has_no_kind_claim():
    payload = jwt.decode(config.generate_token("u1"), TEST_SECRET, algorithms=["HS256"])
    assert "kind" not in payload and payload["user_id"] == "u1"


def test_normal_token_still_accepted_by_token_required(kinds_client):
    r = kinds_client.get("/normal", headers=_auth("parent-1"))
    assert r.status_code == 200 and r.json == {"user_id": "parent-1"}


def test_learner_token_rejected_by_token_required(kinds_client):
    assert kinds_client.get("/normal", headers=_auth("learner-1", kind="learner")).status_code == 403


def test_learner_token_accepted_by_learner_required(kinds_client):
    r = kinds_client.get("/kurs", headers=_auth("learner-1", kind="learner"))
    assert r.status_code == 200 and r.json == {"user_id": "learner-1"}


def test_normal_token_rejected_by_learner_required(kinds_client):
    assert kinds_client.get("/kurs", headers=_auth("parent-1")).status_code == 403


@pytest.mark.parametrize("path", ["/normal", "/kurs"])
def test_missing_or_bad_token_is_401(kinds_client, path):
    assert kinds_client.get(path).status_code == 401
    assert kinds_client.get(path, headers={"Authorization": "Bearer not-a-jwt"}).status_code == 401
    now = datetime.now(timezone.utc)
    expired = jwt.encode({"user_id": "u", "kind": "learner", "iat": now - timedelta(hours=2),
                          "exp": now - timedelta(hours=1)}, TEST_SECRET, algorithm="HS256")
    assert kinds_client.get(path, headers={"Authorization": f"Bearer {expired}"}).status_code == 401


# --- /upload-review: needs an accepted teacher_student link --------------------------------------------------------


@pytest.fixture
def review(monkeypatch):
    inserted = []
    links = {"parent-1": [{"user_id": "teacher-linked"}]}
    monkeypatch.setattr(review_routes, "get_teacher_for_student", lambda sid: links.get(sid, []))
    monkeypatch.setattr(review_routes, "delete_review", lambda **kw: None)
    monkeypatch.setattr(review_routes, "insert_review", lambda **kw: inserted.append(kw))
    return _client(review_routes.review_bp), inserted


def _review_body(teacher):
    return {"teacher_user_id": teacher, "rating": 5, "comment": "Bra", "name": "Kari"}


def test_upload_review_rejects_parent_without_link(review):
    client, inserted = review
    r = client.post("/upload-review", json=_review_body("teacher-other"), headers=_auth("parent-1"))
    assert r.status_code == 403 and inserted == []


def test_upload_review_rejects_learner_token(review):
    client, inserted = review
    r = client.post("/upload-review", json=_review_body("teacher-linked"), headers=_auth("parent-1", kind="learner"))
    assert r.status_code == 403 and inserted == []


def test_upload_review_accepts_linked_parent(review):
    client, inserted = review
    r = client.post("/upload-review", json=_review_body("teacher-linked"), headers=_auth("parent-1"))
    assert r.status_code == 200 and inserted[0]["teacher_user_id"] == "teacher-linked"


# --- /get-student-without-teacher: admin only ----------------------------------------------------------------------


@pytest.fixture
def unassigned(monkeypatch):
    monkeypatch.setattr(student_routes, "is_admin", lambda uid: uid == "admin-1")
    monkeypatch.setattr(student_routes, "get_students_without_teacher", lambda: [{"user_id": "family-1"}])
    return _client(student_routes.student_bp)


def test_students_without_teacher_forbidden_for_non_admin(unassigned):
    r = unassigned.get("/get-student-without-teacher", headers=_auth("parent-1"))
    assert r.status_code == 403 and "students" not in (r.json or {})


def test_students_without_teacher_ok_for_admin(unassigned):
    r = unassigned.get("/get-student-without-teacher", headers=_auth("admin-1"))
    assert r.status_code == 200 and r.json["students"] == [{"user_id": "family-1"}]


# --- order rows: only the owner may change them --------------------------------------------------------------------


@pytest.fixture
def orders(monkeypatch):
    import uuid

    own, foreign = uuid.uuid4(), uuid.uuid4()  # as_dict() gives UUID objects; the client sends strings
    calls = []
    monkeypatch.setattr(order_routes, "get_new_orders",
                        lambda sid: [{"order": {"row_id": own}}] if sid == "parent-1" else [])
    monkeypatch.setattr(order_routes, "get_new_orders_for_teacher",
                        lambda tid: [{"teacher_student": {"row_id": own}, "student": {"firstname_student": "Ola", "email_parent": "family@example.invalid"}}]
                        if tid == "teacher-1" else [])
    monkeypatch.setattr(order_routes, "cancel_new_order", lambda row_id: calls.append(("cancel", row_id)))
    monkeypatch.setattr(order_routes, "cloud_update_new_order", lambda *a: calls.append(("update", a[0])))
    monkeypatch.setattr(order_routes, "get_teacher_by_user_id", lambda uid: [{"firstname": "T", "lastname": "L"}])
    monkeypatch.setattr(order_routes, "enqueue_email_task", lambda *a: calls.append(("email", a[0], a[1])))
    monkeypatch.setattr(order_routes, "is_admin", lambda uid: uid == "admin-1")
    monkeypatch.setattr(order_routes, "insert_new_student", lambda ns: calls.append(("lead", ns["phone"])))
    return _client(order_routes.order_bp), str(own), str(foreign), calls


@pytest.mark.parametrize("path", ["/cansel-order", "/update-order"])
def test_parent_order_edits_need_own_row(orders, path):
    client, own, foreign, calls = orders
    assert client.post(path, json={"row_id": foreign}, headers=_auth("parent-1")).status_code == 403
    assert client.post(path, json={"row_id": own}, headers=_auth("parent-2")).status_code == 403
    assert calls == []
    assert client.post(path, json={"row_id": own}, headers=_auth("parent-1")).status_code == 200
    assert calls and calls[0][1] == own


def test_teacher_accepts_needs_own_row(orders):
    client, own, foreign, calls = orders
    body = {"student_user_id": "s", "firstname_student": "F", "mail_student": "f@example.invalid", "accept": True}
    assert client.post("/teacher-accepts", json={**body, "row_id": own}, headers=_auth("teacher-2")).status_code == 403
    assert client.post("/teacher-accepts", json={**body, "row_id": foreign}, headers=_auth("teacher-1")).status_code == 403
    assert calls == []
    assert client.post("/teacher-accepts", json={**body, "row_id": own}, headers=_auth("teacher-1")).status_code == 200
    email = next(c[2] for c in calls if c[0] == "email")
    # The body's mail_student/firstname_student are ignored: the email goes to the family on the order.
    assert email["student_email"] == "family@example.invalid" and email["student_name"] == "Ola"


def test_manual_lead_admin_only(orders):
    client, _, _, calls = orders
    body = {"phone": "12345678", "source": "meta"}
    assert client.post("/submit-new-student-manual", json=body, headers=_auth("teacher-1")).status_code == 403
    assert calls == []
    assert client.post("/submit-new-student-manual", json=body, headers=_auth("admin-1")).status_code == 200


def test_update_new_student_admin_only(orders):
    client, _, _, _ = orders
    assert client.post("/update-new-student", json={}, headers=_auth("teacher-1")).status_code == 403
    # admin gets past the check to the body validation
    assert client.post("/update-new-student", json={}, headers=_auth("admin-1")).status_code == 400


# --- help queue: only the session's teacher ------------------------------------------------------------------------


@pytest.mark.parametrize("action", ["admit", "complete", "no-show"])
def test_help_queue_actions_need_own_session(monkeypatch, action):
    changed = []
    monkeypatch.setattr(help_routes, "get_queue_position",
                        lambda qid: {"help_sessions": {"teacher_user_id": "teacher-1"}} if qid == "q1" else None)
    monkeypatch.setattr(help_routes, "update_queue_status", lambda qid, status: changed.append(qid))
    client = _client(help_routes.help_bp)
    assert client.post(f"/teacher/queue/q1/{action}", headers=_auth("teacher-2")).status_code == 403
    assert client.post(f"/teacher/queue/missing/{action}", headers=_auth("teacher-1")).status_code == 403
    assert changed == []
    assert client.post(f"/teacher/queue/q1/{action}", headers=_auth("teacher-1")).status_code == 200
    assert changed == ["q1"]


# --- teacher image: teachers only ----------------------------------------------------------------------------------


def test_upload_teacher_image_needs_teacher(monkeypatch):
    uploaded = []
    monkeypatch.setattr(image_routes, "get_teacher_by_user_id", lambda uid: [{"user_id": uid}] if uid == "teacher-1" else [])
    monkeypatch.setattr(image_routes, "upload_or_replace_image_in_bucket", lambda *a: uploaded.append(a) or "url")
    monkeypatch.setattr(image_routes, "upsert_about_me_text", lambda **kw: None)
    client = _client(image_routes.teacher_images_bp)

    def form():
        return {"file": (io.BytesIO(b"img"), "a.png", "image/png"), "about_me": "Hei", "firstname": "T", "lastname": "L"}

    assert client.post("/upload-teacher-image", data=form(), headers=_auth("parent-1")).status_code == 403
    assert uploaded == []
    assert client.post("/upload-teacher-image", data=form(), headers=_auth("teacher-1")).status_code == 200
