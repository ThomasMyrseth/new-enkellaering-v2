"""Course accounts (/kurs and the /login change) against the LOCAL Supabase Postgres only (migration d1e2f3a4b5c6).

A bare Flask app with only auth_bp and kurs_bp. Firebase (`verify_id_token`, `delete_user`) and the email sender are
stubbed, so nothing reaches Firebase or Resend. Every row belongs to a `test-<uuid>` id and is deleted afterwards.
"""

from __future__ import annotations

import hashlib
import os
import uuid
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from flask import Flask
from sqlalchemy import func, select, text
from sqlalchemy.engine import make_url

LOCAL_HOSTS = {"127.0.0.1", "localhost"}
if make_url(os.environ["POSTGRES_URL"]).host not in LOCAL_HOSTS:  # conftest checks too; fail loudly, never skip
    raise RuntimeError("REFUSING to run DB integration tests: POSTGRES_URL is not local.")

from firebase_admin import auth  # noqa: E402

from db import session as db_session  # noqa: E402
from db.models import KursAttempt, KursEmailLog, KursToken, Learner, Student, Teacher, TeacherStudent  # noqa: E402
from db.session import session_scope  # noqa: E402
from server_routes import config, kurs  # noqa: E402
from server_routes.authentication import auth_bp  # noqa: E402

if db_session._get_engine().url.host not in LOCAL_HOSTS:
    raise RuntimeError("REFUSING to run DB integration tests: the engine is not local.")

SECRET = "kurs-test-secret"
YEAR = kurs._this_year()


@pytest.fixture
def env(monkeypatch):
    """Client plus helpers. Records sent emails and deleted Firebase users; cleans up every test row."""
    monkeypatch.setattr(config, "SECRET_KEY", SECRET)
    started = datetime.now(timezone.utc)
    sent: list[dict] = []
    deleted: list[str] = []
    monkeypatch.setattr(kurs, "send_kurs_email", lambda to, subject, body, link: sent.append(
        {"to": to, "subject": subject, "body": body, "link": link, "raw": link.rsplit("/", 1)[1]}))

    def verify(id_token):
        if not id_token or "|" not in id_token:
            raise auth.InvalidIdTokenError("bad token")
        uid, email, *verified = id_token.split("|")  # "uid|email" or "uid|email|verified"
        return {"uid": uid, "email": email, "email_verified": verified == ["verified"]}

    monkeypatch.setattr(auth, "verify_id_token", verify)
    monkeypatch.setattr(auth, "delete_user", lambda uid: deleted.append(uid))

    app = Flask(__name__)
    db_session.init_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(kurs.kurs_bp)
    ids: list[str] = []

    class Env:
        client = app.test_client()

        @staticmethod
        def new_id() -> str:
            ids.append(f"test-{uuid.uuid4()}")
            return ids[-1]

    Env.sent, Env.deleted, Env.ids = sent, deleted, ids
    yield Env
    assert all(i.startswith("test-") for i in ids)
    with session_scope() as s:
        p = {"ids": ids}
        s.execute(text("delete from learners where user_id = any(:ids)"), p)  # attempts and tokens cascade
        s.execute(text("delete from teacher_student where teacher_user_id = any(:ids) or student_user_id = any(:ids)"), p)
        s.execute(text("delete from students where user_id = any(:ids)"), p)
        s.execute(text("delete from teachers where user_id = any(:ids)"), p)
        # The email log has no FK to learners (on purpose); drop this test's rows so reruns stay under the hourly cap.
        s.execute(text("delete from kurs_email_log where created_at >= :t"), {"t": started})


def _email(uid: str) -> str:
    return f"{uid}@example.test"


def _payload(uid: str, age: int, **over) -> dict:
    body = {
        "id_token": f"{uid}|{_email(uid)}",
        "firstname_student": "Ola",
        "lastname_student": "Test",
        "birth_year": YEAR - age,
        "school_year": "vg1",
        "subjects": ["1t"],
        "firstname_parent": "Kari",
        "lastname_parent": "Test",
        "email_parent": f"parent-{uid}@example.test",
        "contact_consent": True,
        "consent_text_version": "2026-12-23",
    }
    body.update(over)
    return body


def _signup(env, uid: str, age: int, ip: str | None = None, **over):
    ip = ip or f"10.{uuid.uuid4().int % 250}.{uuid.uuid4().int % 250}.{uuid.uuid4().int % 250}"
    return env.client.post("/kurs/signup", json=_payload(uid, age, **over), headers={"X-Forwarded-For": ip})


def _auth(user_id: str, kind=None) -> dict:
    return {"Authorization": f"Bearer {config.generate_token(user_id, kind=kind)}"}


def _learner(uid: str) -> Learner | None:
    with session_scope() as s:
        return s.get(Learner, uid)


def _family(env, email: str | None = None, first: str = "Ola") -> str:
    uid = env.new_id()
    with session_scope() as s:
        s.add(Student(user_id=uid, email_parent=email or _email(uid), firstname_parent="Kari", firstname_student=first,
                      created_at=datetime.now(timezone.utc)))
    return uid


def _teacher(env, admin=False) -> str:
    uid = env.new_id()
    with session_scope() as s:
        s.add(Teacher(user_id=uid, email=_email(uid), firstname="Lærer", admin=admin))
    return uid


def _tutor_link(teacher_id: str, family_id: str, accepted=True, hidden=False) -> None:
    with session_scope() as s:
        s.add(TeacherStudent(row_id=uuid.uuid4(), teacher_user_id=teacher_id, student_user_id=family_id,
                             teacher_accepted_student=accepted, hidden=hidden))


# --- signup: age rules ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("age,status,purpose", [
    (12, "pending_parent", "parent_consent"),
    (13, "pending_parent", "parent_consent"),
    (14, "active", "parent_info"),
    (17, "active", "parent_info"),
    (18, "active", "parent_info"),
])
def test_age_decides_status_and_parent_email(env, age, status, purpose):
    uid = env.new_id()
    r = _signup(env, uid, age)
    assert r.status_code == 201 and r.json["status"] == status
    assert _learner(uid).status == status
    assert len(env.sent) == 1 and env.sent[0]["to"] == f"parent-{uid}@example.test"
    with session_scope() as s:
        assert s.scalar(select(KursToken.purpose).where(KursToken.learner_id == uid)) == purpose


def test_self_managed_at_18_copies_student_into_parent_and_sends_nothing(env):
    uid = env.new_id()
    r = _signup(env, uid, 18, self_managed=True, firstname_parent=None, email_parent=None, phone_student="99999999")
    assert r.status_code == 201 and r.json["status"] == "active"
    lr = _learner(uid)
    assert (lr.firstname_parent, lr.email_parent, lr.phone_parent) == ("Ola", _email(uid), "99999999")
    assert env.sent == []


def test_self_managed_under_18_rejected(env):
    uid = env.new_id()
    r = _signup(env, uid, 17, self_managed=True)
    assert r.status_code == 400 and r.json["field"] == "self_managed"
    assert _learner(uid) is None and env.sent == []


@pytest.mark.parametrize("consent", [False, None, "true", 1])
def test_contact_consent_must_be_true(env, consent):
    uid = env.new_id()
    r = _signup(env, uid, 15, contact_consent=consent)
    assert r.status_code == 400 and r.json["field"] == "contact_consent"
    assert _learner(uid) is None


def test_consent_text_version_and_time_stored(env):
    uid = env.new_id()
    assert _signup(env, uid, 15).status_code == 201
    lr = _learner(uid)
    assert lr.marketing_consent is True and lr.consent_text_version == "2026-12-23" and lr.marketing_consent_at


def test_parent_email_cannot_be_the_students_own(env):
    uid = env.new_id()
    r = _signup(env, uid, 12, email_parent=_email(uid))
    assert r.status_code == 400 and r.json["field"] == "email_parent"


@pytest.mark.parametrize("field,value", [("birth_year", "2010"), ("birth_year", YEAR), ("subjects", []),
                                         ("subjects", ["../x"]), ("firstname_student", ""), ("email_parent", "nope")])
def test_invalid_fields_rejected(env, field, value):
    uid = env.new_id()
    r = _signup(env, uid, 15, **{field: value})
    assert r.status_code == 400 and r.json["field"] == field and _learner(uid) is None


def test_invalid_firebase_token_401(env):
    r = env.client.post("/kurs/signup", json={**_payload("x", 15), "id_token": "garbage"})
    assert r.status_code == 401


def test_second_signup_conflicts(env):
    uid = env.new_id()
    assert _signup(env, uid, 15).status_code == 201
    assert _signup(env, uid, 15).status_code == 409


def test_response_identical_for_matched_and_unmatched_parent_email(env):
    family_email = f"fam-{uuid.uuid4()}@example.test"
    _family(env, email=family_email)
    a, b = env.new_id(), env.new_id()
    ra = _signup(env, a, 15, email_parent=family_email.upper())  # case-insensitive match
    rb = _signup(env, b, 15)
    strip = lambda r: {k: v for k, v in r.json.items() if k not in ("user_id", "token")}  # noqa: E731
    assert ra.status_code == rb.status_code == 201
    assert strip(ra) == strip(rb) and set(ra.json) == set(rb.json)
    with session_scope() as s:
        purposes = dict(s.execute(select(KursToken.learner_id, KursToken.purpose)
                                  .where(KursToken.learner_id.in_([a, b]))).all())
    assert purposes == {a: "parent_link", b: "parent_info"}


def _own_signup(env, uid: str, family: str, verified: bool, age: int = 30, **over):
    """Signup with the same Firebase email as the family's parent login (a self-managed parent)."""
    token = f"{uid}|{_email(family)}" + ("|verified" if verified else "")
    return env.client.post("/kurs/signup", json=_payload(uid, age, self_managed=True, id_token=token, **over))


def test_verified_own_tutoring_account_links_immediately(env):
    family = _family(env)
    uid = env.new_id()
    assert _own_signup(env, uid, family, verified=True).status_code == 201
    lr = _learner(uid)
    assert lr.linked_student_user_id == family and lr.link_confirmed_at and env.sent == []


def test_unverified_own_email_gets_link_email_not_a_link(env):
    family = _family(env)
    uid = env.new_id()
    assert _own_signup(env, uid, family, verified=False).status_code == 201
    lr = _learner(uid)
    assert lr.linked_student_user_id is None and lr.link_confirmed_at is None
    assert [m["to"] for m in env.sent] == [_email(family)]
    with session_scope() as s:
        tok = s.execute(select(KursToken.purpose, KursToken.link_student_user_id)
                        .where(KursToken.learner_id == uid)).one()
    assert tuple(tok) == ("parent_link", family)
    assert env.client.post(f"/kurs/token/{env.sent[0]['raw']}", json={"action": "confirm"}).status_code == 200  # the address owner confirms
    lr = _learner(uid)
    assert lr.linked_student_user_id == family and lr.link_confirmed_at is not None


def test_verified_and_unverified_own_email_give_identical_response(env):
    fa, fb = _family(env), _family(env)
    a, b = env.new_id(), env.new_id()
    ra, rb = _own_signup(env, a, fa, verified=True), _own_signup(env, b, fb, verified=False)
    strip = lambda r: {k: v for k, v in r.json.items() if k not in ("user_id", "token")}  # noqa: E731
    assert ra.status_code == rb.status_code == 201 and strip(ra) == strip(rb) and set(ra.json) == set(rb.json)


def test_own_link_email_is_not_parental_consent(env):
    """An under-14 with an unverified login email that matches a family: confirming the own-address link must not
    activate the account; only the parent's consent email does."""
    family = _family(env)
    uid = env.new_id()
    token = f"{uid}|{_email(family)}"
    r = env.client.post("/kurs/signup", json=_payload(uid, 12, id_token=token))
    assert r.status_code == 201 and r.json["status"] == "pending_parent"
    own, parent = sorted(env.sent, key=lambda m: m["to"] != _email(family))
    assert env.client.post(f"/kurs/token/{own['raw']}", json={"action": "confirm"}).status_code == 200
    lr = _learner(uid)
    assert lr.linked_student_user_id == family and lr.status == "pending_parent"
    assert parent["to"] == f"parent-{uid}@example.test"
    assert env.client.post(f"/kurs/token/{parent['raw']}", json={"action": "confirm"}).status_code == 200
    assert _learner(uid).status == "active"


def test_signup_sends_no_store(env):
    r = _signup(env, env.new_id(), 15)
    assert r.headers["Cache-Control"] == "no-store"


# --- email caps ----------------------------------------------------------------------------------------------------


def test_per_ip_email_cap(env, monkeypatch):
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_IP_HOURLY", 2)
    ip = f"192.0.2.{uuid.uuid4().int % 250}"
    assert _signup(env, env.new_id(), 15, ip=ip).status_code == 201
    assert _signup(env, env.new_id(), 15, ip=ip).status_code == 201
    blocked = env.new_id()
    assert _signup(env, blocked, 15, ip=ip).status_code == 429
    assert _learner(blocked) is None and len(env.sent) == 2
    assert _signup(env, env.new_id(), 15).status_code == 201  # another IP still works


def test_site_wide_email_cap(env, monkeypatch):
    since = datetime.now(timezone.utc) - timedelta(hours=1)
    with session_scope() as s:
        existing = s.scalar(select(func.count()).select_from(KursEmailLog).where(
            KursEmailLog.created_at >= since, KursEmailLog.ip_hash.is_not(None)))
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_HOURLY_CAP", existing + 1)
    assert _signup(env, env.new_id(), 15).status_code == 201
    assert _signup(env, env.new_id(), 15).status_code == 429


def test_deleting_the_account_does_not_reset_the_ip_cap(env, monkeypatch):
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_IP_HOURLY", 1)
    ip = f"198.51.100.{uuid.uuid4().int % 250}"
    first = env.new_id()
    assert _signup(env, first, 15, ip=ip).status_code == 201
    assert env.client.delete("/kurs/me", headers=_auth(first, "learner")).status_code == 200
    assert _signup(env, env.new_id(), 15, ip=ip).status_code == 429  # the sent email still counts


def test_per_recipient_email_cap(env, monkeypatch):
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_RECIPIENT_DAILY", 2)
    target = f"target-{uuid.uuid4()}@example.test"
    assert _signup(env, env.new_id(), 15, email_parent=target).status_code == 201
    assert _signup(env, env.new_id(), 15, email_parent=target.upper()).status_code == 201  # case doesn't dodge it
    assert _signup(env, env.new_id(), 15, email_parent=target).status_code == 429
    assert len([m for m in env.sent if m["to"].lower() == target]) == 2
    assert _signup(env, env.new_id(), 15).status_code == 201  # other parents unaffected


def test_cap_ignores_self_managed_signups(env, monkeypatch):
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_HOURLY_CAP", 0)  # self-managed sends no email, so no cap applies
    assert _signup(env, env.new_id(), 20, self_managed=True).status_code == 201


# --- email tokens --------------------------------------------------------------------------------------------------


def test_token_is_stored_hashed(env):
    uid = env.new_id()
    _signup(env, uid, 12)
    raw = env.sent[0]["raw"]
    with session_scope() as s:
        stored = s.scalar(select(KursToken.token_hash).where(KursToken.learner_id == uid))
    assert stored == hashlib.sha256(raw.encode()).hexdigest() and raw not in stored


def test_get_does_not_change_state(env):
    uid = env.new_id()
    _signup(env, uid, 12)
    raw = env.sent[0]["raw"]
    for _ in range(2):
        r = env.client.get(f"/kurs/token/{raw}")
        assert r.status_code == 200 and r.json == {"purpose": "parent_consent", "first_name": "Ola", "valid": True}
    assert _learner(uid).status == "pending_parent"
    with session_scope() as s:
        assert s.scalar(select(KursToken.used_at).where(KursToken.learner_id == uid)) is None


def test_consent_token_activates_and_is_single_use(env):
    uid = env.new_id()
    _signup(env, uid, 12)
    raw = env.sent[0]["raw"]
    r = env.client.post(f"/kurs/token/{raw}", json={"action": "confirm"})
    assert r.status_code == 200 and r.json == {"done": True, "purpose": "parent_consent", "result": "confirmed"}
    assert _learner(uid).status == "active"
    assert env.client.post(f"/kurs/token/{raw}", json={"action": "confirm"}).status_code == 410
    assert env.client.get(f"/kurs/token/{raw}").json == {"purpose": "parent_consent", "first_name": None, "valid": False}


def test_expired_token_does_nothing(env):
    uid = env.new_id()
    _signup(env, uid, 12)
    raw = env.sent[0]["raw"]
    with session_scope() as s:
        s.execute(text("update kurs_tokens set expires_at = now() - interval '1 minute' where learner_id = :u"), {"u": uid})
    assert env.client.get(f"/kurs/token/{raw}").json["valid"] is False
    assert env.client.post(f"/kurs/token/{raw}", json={"action": "confirm"}).status_code == 410
    assert _learner(uid).status == "pending_parent"


def test_unknown_token_404(env):
    assert env.client.get("/kurs/token/" + "a" * 43).status_code == 404
    assert env.client.post("/kurs/token/" + "a" * 43, json={"action": "confirm"}).status_code == 404
    assert env.client.post("/kurs/token/short").status_code == 404


def test_link_token_links_and_counts_as_consent(env):
    family_email = f"fam-{uuid.uuid4()}@example.test"
    family = _family(env, email=family_email)
    uid = env.new_id()
    _signup(env, uid, 12, email_parent=family_email)
    assert env.sent[0]["subject"].startswith("Bekreft kobling")
    lr = _learner(uid)
    assert lr.status == "pending_parent" and lr.linked_student_user_id is None  # nothing before the parent confirms
    assert env.client.post(f"/kurs/token/{env.sent[0]['raw']}", json={"action": "confirm", "tutored_child_name": "Ola"}).status_code == 200
    lr = _learner(uid)
    assert (lr.linked_student_user_id, lr.status, lr.tutored_child_name) == (family, "active", "Ola")
    assert lr.link_confirmed_at is not None


def test_info_token_deletes_parent_data(env):
    uid = env.new_id()
    _signup(env, uid, 15, phone_parent="12345678")
    assert env.client.post(f"/kurs/token/{env.sent[0]['raw']}", json={"action": "decline"}).status_code == 200
    lr = _learner(uid)
    assert lr is not None and lr.status == "active"
    assert (lr.firstname_parent, lr.lastname_parent, lr.email_parent, lr.phone_parent) == (None,) * 4


def test_email_escapes_names(env):
    uid = env.new_id()
    _signup(env, uid, 15, firstname_student="<b>Ola</b>")
    assert "<b>Ola</b>" not in env.sent[0]["body"] and "&lt;b&gt;Ola&lt;/b&gt;" in env.sent[0]["body"]


# --- /login --------------------------------------------------------------------------------------------------------


def test_login_existing_parent_unchanged_plus_kinds(env):
    family = _family(env)
    r = env.client.post("/login", json={"id_token": f"{family}|{_email(family)}"})
    assert r.status_code == 200
    assert set(r.json) == {"message", "user_id", "token", "kinds"}
    assert r.json["message"] == "Login successful" and r.json["user_id"] == family and r.json["kinds"] == ["student_parent"]
    assert "kurs_token" not in r.json  # a parent without a course account gets exactly today's fields plus kinds
    claims = jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])
    assert claims["user_id"] == family and "kind" not in claims


def test_login_by_email_alone_needs_a_verified_email(env):
    """Someone who registers a family's or teacher's address in Firebase first (unverified) must not get their account."""
    family, teacher = _family(env), _teacher(env)
    for email in (_email(family), _email(teacher)):
        assert env.client.post("/login", json={"id_token": f"attacker|{email}"}).status_code == 401
    assert env.client.post("/login-teacher", json={"id_token": f"attacker|{_email(teacher)}"}).status_code == 401
    r = env.client.post("/login", json={"id_token": f"other-device|{_email(family)}|verified"})
    assert r.status_code == 200 and r.json["user_id"] == family  # a verified address may still log in
    r = env.client.post("/login-teacher", json={"id_token": f"{teacher}|{_email(teacher)}"})
    assert r.status_code == 200 and r.json["user_id"] == teacher  # the row's own uid needs no verification


def test_signup_takes_the_email_from_the_login_not_the_body(env):
    uid = env.new_id()
    with session_scope() as s:
        before = s.scalar(select(func.count()).select_from(Teacher).where(Teacher.user_id == uid))
    r = env.client.post("/signup-teacher", json={"id_token": f"{uid}|{_email(uid)}", "firstname": "A", "lastname": "B",
                                                "email": "victim@example.test", "phone": "1"})
    with session_scope() as s:
        email = s.scalar(select(Teacher.email).where(Teacher.user_id == uid))
    assert before == 0 and r.status_code == 200 and email == _email(uid)


def test_login_unknown_user_401(env):
    uid = env.new_id()
    assert env.client.post("/login", json={"id_token": f"{uid}|{_email(uid)}"}).status_code == 401


def test_login_learner_only_gets_learner_token(env):
    uid = env.new_id()
    _signup(env, uid, 15)
    r = env.client.post("/login", json={"id_token": f"{uid}|{_email(uid)}"})
    assert r.status_code == 200 and r.json["kinds"] == ["learner"] and r.json["user_id"] == uid
    assert jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])["kind"] == "learner"
    assert "kurs_token" not in r.json  # the main token already is the learner token


def test_login_parent_and_learner_gets_parent_token_unless_asked(env):
    family = _family(env)
    uid = env.new_id()
    _own_signup(env, uid, family, verified=True)
    r = env.client.post("/login", json={"id_token": f"{uid}|{_email(family)}|verified"})  # verified: may use the family row
    assert r.json["kinds"] == ["student_parent", "learner"] and r.json["user_id"] == family
    assert "kind" not in jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])
    kurs_token = jwt.decode(r.json["kurs_token"], SECRET, algorithms=["HS256"])  # learner token alongside
    assert kurs_token["kind"] == "learner" and kurs_token["user_id"] == uid
    r = env.client.post("/login", json={"id_token": f"{uid}|{_email(family)}|verified", "as": "learner"})
    assert r.json["user_id"] == uid and jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])["kind"] == "learner"


def test_login_as_learner_without_course_account_401(env):
    family = _family(env)
    r = env.client.post("/login", json={"id_token": f"x|{_email(family)}", "as": "learner"})
    assert r.status_code == 401


def test_login_teacher_listed_first(env):
    teacher = _teacher(env)
    r = env.client.post("/login", json={"id_token": f"{teacher}|{_email(teacher)}"})
    assert r.status_code == 200 and r.json["kinds"] == ["teacher"] and r.json["user_id"] == teacher
    assert "kind" not in jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])


# --- /kurs/me ------------------------------------------------------------------------------------------------------


def test_me_needs_learner_token(env):
    uid = env.new_id()
    _signup(env, uid, 15)
    assert env.client.get("/kurs/me", headers=_auth(uid)).status_code == 403  # a normal token is not a learner token
    r = env.client.get("/kurs/me", headers=_auth(uid, "learner"))
    assert r.status_code == 200 and r.json["birth_year"] == YEAR - 15 and r.json["linked"] is False
    assert r.headers["Cache-Control"] == "no-store"


@pytest.mark.parametrize("field,value", [("birth_year", 2000), ("status", "active"), ("email_parent", "x@y.no"),
                                         ("linked_student_user_id", "someone")])
def test_patch_cannot_change_locked_fields(env, field, value):
    uid = env.new_id()
    _signup(env, uid, 12)
    r = env.client.patch("/kurs/me", json={field: value, "school_year": "8"}, headers=_auth(uid, "learner"))
    assert r.status_code == 400 and r.json["fields"] == [field]
    lr = _learner(uid)
    assert (lr.birth_year, lr.status, lr.school_year) == (YEAR - 12, "pending_parent", "vg1")


def test_patch_allowed_fields(env):
    uid = env.new_id()
    _signup(env, uid, 15)
    r = env.client.patch("/kurs/me", json={"firstname_student": "Per", "subjects": ["1t", "r1"], "phone_student": ""},
                         headers=_auth(uid, "learner"))
    assert r.status_code == 200 and r.json["firstname_student"] == "Per" and r.json["subjects"] == ["1t", "r1"]
    assert _learner(uid).phone_student is None


def test_delete_removes_rows_and_firebase_user(env):
    uid = env.new_id()
    _signup(env, uid, 15)
    with session_scope() as s:
        s.add(KursAttempt(learner_id=uid, kind="mc", ref="1t/x/y/flervalg/1", result="correct"))
    assert env.client.delete("/kurs/me", headers=_auth(uid, "learner")).status_code == 200
    assert _learner(uid) is None and env.deleted == [uid]
    with session_scope() as s:
        assert s.scalar(select(func.count()).select_from(KursAttempt).where(KursAttempt.learner_id == uid)) == 0
        assert s.scalar(select(func.count()).select_from(KursToken).where(KursToken.learner_id == uid)) == 0


def test_delete_keeps_firebase_user_with_students_row(env):
    family = _family(env)
    uid = env.new_id()
    _own_signup(env, uid, family, verified=True)
    assert env.client.delete("/kurs/me", headers=_auth(uid, "learner")).status_code == 200
    assert _learner(uid) is None and env.deleted == []
    with session_scope() as s:
        assert s.get(Student, family) is not None


def test_info_token_deletes_pending_account(env):
    uid = env.new_id()
    with session_scope() as s:  # an info token on a pending account (defensive path)
        s.add(Learner(user_id=uid, firstname_student="Ola", lastname_student="T", email_student=_email(uid),
                      birth_year=YEAR - 12, school_year="7", subjects=["7"], marketing_consent=True,
                      status="pending_parent"))
        s.flush()
        raw, row = kurs._new_token(uid, "parent_info", None)
        s.add(row)
    assert env.client.post(f"/kurs/token/{raw}", json={"action": "decline"}).status_code == 200
    assert _learner(uid) is None and env.deleted == [uid]


# --- parents and tutors --------------------------------------------------------------------------------------------


def _linked_learner(env, family: str) -> str:
    with session_scope() as s:
        family_email = s.get(Student, family).email_parent
    uid = env.new_id()
    _signup(env, uid, 15, email_parent=family_email)
    env.client.post(f"/kurs/token/{env.sent[-1]['raw']}", json={"action": "confirm"})
    with session_scope() as s:
        s.add_all([
            KursAttempt(learner_id=uid, kind="mc", ref="1t/a/b/flervalg/1", result="correct"),
            KursAttempt(learner_id=uid, kind="svar", ref="1t/a/b/oppgave/2", part="a", answer="2", result="wrong"),
            KursAttempt(learner_id=uid, kind="svar", ref="1t/a/b/oppgave/3", part="a", answer="?", result="unchecked"),
            KursAttempt(learner_id=uid, kind="self", ref="1t/a/b/oppgave/2", part="a", result="delvis"),
        ])
    return uid


def test_children_for_parent(env):
    family = _family(env)
    child = _linked_learner(env, family)
    r = env.client.get("/kurs/children", headers=_auth(family))
    assert r.status_code == 200 and [c["learner_id"] for c in r.json["children"]] == [child]
    c = r.json["children"][0]
    assert c["sessions_7d"] == 1 and c["last_active_at"] is not None  # all four attempts are from today
    assert all(isinstance(sub, dict) and {"id", "progress"} <= sub.keys() for sub in c["subjects"])
    assert c["needs_review"] == []  # practised today
    assert env.client.get("/kurs/children", headers=_auth(env.new_id())).json == {"children": []}
    assert env.client.get("/kurs/children", headers=_auth(child, "learner")).status_code == 403


def test_tutor_sees_linked_learner(env):
    family, teacher = _family(env), _teacher(env)
    _tutor_link(teacher, family)
    child = _linked_learner(env, family)
    r = env.client.get(f"/kurs/learner/{child}/progress", headers=_auth(teacher))
    assert r.status_code == 200 and r.json["learner_id"] == child and r.json["sessions_7d"] == 1


@pytest.mark.parametrize("accepted,hidden", [(True, True), (False, False), (None, False)])
def test_tutor_without_live_link_gets_404(env, accepted, hidden):
    family, teacher = _family(env), _teacher(env)
    _tutor_link(teacher, family, accepted=accepted, hidden=hidden)
    child = _linked_learner(env, family)
    assert env.client.get(f"/kurs/learner/{child}/progress", headers=_auth(teacher)).status_code == 404


def test_other_teacher_and_unknown_learner_get_same_404(env):
    family, teacher, other = _family(env), _teacher(env), _teacher(env)
    _tutor_link(teacher, family)
    child = _linked_learner(env, family)
    r1 = env.client.get(f"/kurs/learner/{child}/progress", headers=_auth(other))
    r2 = env.client.get(f"/kurs/learner/test-{uuid.uuid4()}/progress", headers=_auth(teacher))
    assert r1.status_code == r2.status_code == 404 and r1.json == r2.json


def test_tutor_cannot_see_unconfirmed_link(env):
    family, teacher = _family(env), _teacher(env)
    _tutor_link(teacher, family)
    with session_scope() as s:
        family_email = s.get(Student, family).email_parent
    uid = env.new_id()
    _signup(env, uid, 15, email_parent=family_email)  # link email sent, never clicked
    assert env.client.get(f"/kurs/learner/{uid}/progress", headers=_auth(teacher)).status_code == 404


# --- cleanup -------------------------------------------------------------------------------------------------------


def test_cleanup_deletes_only_old_pending(env):
    old_pending, new_pending, old_active = env.new_id(), env.new_id(), env.new_id()
    _signup(env, old_pending, 12)
    _signup(env, new_pending, 12)
    _signup(env, old_active, 15)
    with session_scope() as s:
        s.execute(text("update learners set created_at = now() - interval '15 days' where user_id = any(:u)"),
                  {"u": [old_pending, old_active]})
    admin = _teacher(env, admin=True)
    assert env.client.post("/kurs/admin/cleanup-pending", headers=_auth(_teacher(env))).status_code == 403
    r = env.client.post("/kurs/admin/cleanup-pending", headers=_auth(admin))
    assert r.status_code == 200 and r.json["deleted"] >= 1
    assert _learner(old_pending) is None and _learner(new_pending) and _learner(old_active)
    assert old_pending in env.deleted


def test_token_post_needs_an_explicit_action(env):
    uid = env.new_id()
    with session_scope() as s:
        s.add(Learner(user_id=uid, firstname_student="Ola", lastname_student="T", email_student=_email(uid),
                      birth_year=YEAR - 12, school_year="7", subjects=["7"], marketing_consent=True,
                      status="pending_parent"))
        s.flush()
        raw, row = kurs._new_token(uid, "parent_consent", None)
        s.add(row)
    assert env.client.post(f"/kurs/token/{raw}").status_code == 400  # bare POST: no consent
    assert env.client.post(f"/kurs/token/{raw}", json={"action": "yes"}).status_code == 400
    assert _learner(uid).status == "pending_parent"
    assert env.client.get(f"/kurs/token/{raw}").json["valid"] is True  # token not used up


def test_declining_consent_deletes_and_never_activates(env):
    uid = env.new_id()
    with session_scope() as s:
        s.add(Learner(user_id=uid, firstname_student="Ola", lastname_student="T", email_student=_email(uid),
                      birth_year=YEAR - 12, school_year="7", subjects=["7"], marketing_consent=True,
                      status="pending_parent"))
        s.flush()
        raw, row = kurs._new_token(uid, "parent_consent", None)
        s.add(row)
    r = env.client.post(f"/kurs/token/{raw}", json={"action": "decline"})
    assert r.status_code == 200 and r.json["result"] == "deleted"
    assert _learner(uid) is None


def test_declining_a_link_never_links(env):
    family = _family(env)
    with session_scope() as s:
        family_email = s.get(Student, family).email_parent
    uid = env.new_id()
    _signup(env, uid, 15, email_parent=family_email)
    r = env.client.post(f"/kurs/token/{env.sent[-1]['raw']}", json={"action": "decline"})
    assert r.status_code == 200 and r.json["result"] == "declined"
    learner = _learner(uid)
    assert learner.linked_student_user_id is None and learner.link_confirmed_at is None
