"""Course account privacy and security rules, against the LOCAL Supabase only (fixtures from test_kurs_routes).

Races, GET purity, identical signup answers, the IP cap, account deletion and the course email sender.
"""

from __future__ import annotations

import logging
import threading
import time
import uuid

import jwt
import pytest
from sqlalchemy import select, text

from db.models import KursToken
from db.session import session_scope
from pensum.tests.integration.test_kurs_routes import (  # noqa: F401  (env is a fixture)
    SECRET,
    _auth,
    _email,
    _family,
    _learner,
    _own_signup,
    _signup,
    _teacher,
    env,
)
from server_routes import email as email_module
from server_routes import kurs


def _raw(env, purpose_index: int = 0) -> str:
    return env.sent[purpose_index]["raw"]


def _snapshot(uid: str) -> tuple:
    """The learner row and its token rows exactly as stored."""
    with session_scope() as s:
        learner = s.execute(text("select to_jsonb(l) from learners l where user_id = :u"), {"u": uid}).scalar()
        tokens = s.execute(
            text("select to_jsonb(t) from kurs_tokens t where learner_id = :u order by id"), {"u": uid}
        ).scalars().all()
    return learner, tokens


# --- one-time tokens under concurrency ------------------------------------------------------------------------------


def _race(env, monkeypatch, url: str, bodies: list[dict]) -> list[tuple[int, dict | None]]:
    """n POSTs at once. The first DB read after the claim sleeps, so the claiming transaction stays open while
    the other requests try the same token."""
    real = kurs.get_session

    class Slow:
        def __init__(self, inner):
            self._inner = inner

        def __getattr__(self, name):
            return getattr(self._inner, name)

        def get(self, *a, **k):
            time.sleep(0.3)
            return self._inner.get(*a, **k)

    monkeypatch.setattr(kurs, "get_session", lambda: Slow(real()))
    app = env.client.application
    barrier = threading.Barrier(len(bodies))
    out: list[tuple[int, dict | None]] = []

    def hit(body):
        client = app.test_client()
        barrier.wait()
        r = client.post(url, json=body)
        out.append((r.status_code, r.get_json()))

    threads = [threading.Thread(target=hit, args=(b,)) for b in bodies]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)
    return out


@pytest.mark.parametrize("age,email_parent", [(12, None), (15, "family"), (15, None)])
def test_parallel_posts_on_one_token_act_once(env, monkeypatch, age, email_parent):
    """consent (12), link (family email) and info (15): exactly one of six simultaneous clicks acts."""
    over = {}
    if email_parent == "family":
        with session_scope() as s:
            from db.models import Student

            over["email_parent"] = s.get(Student, _family(env)).email_parent
    uid = env.new_id()
    assert _signup(env, uid, age, **over).status_code == 201
    out = _race(env, monkeypatch, f"/kurs/token/{_raw(env)}", [{"action": "confirm"}] * 6)
    assert sorted(c for c, _ in out) == [200] + [410] * 5, out
    with session_scope() as s:
        assert s.scalar(select(KursToken.used_at).where(KursToken.learner_id == uid)) is not None


def test_parallel_confirm_and_decline_exactly_one_wins(env, monkeypatch):
    """A parent double-clicks both buttons on a consent email: one acts, and the account ends in that one's state."""
    uid = env.new_id()
    _signup(env, uid, 12)
    out = _race(env, monkeypatch, f"/kurs/token/{_raw(env)}", [{"action": "confirm"}, {"action": "decline"}] * 3)
    wins = [body for code, body in out if code == 200]
    assert len(wins) == 1, out
    learner = _learner(uid)
    if wins[0]["result"] == "deleted":  # the token cascaded away with the account, so the others find nothing
        assert learner is None and sorted(c for c, _ in out) == [200] + [404] * 5, out
    else:
        assert sorted(c for c, _ in out) == [200] + [410] * 5, out
        assert wins[0]["result"] == "confirmed" and learner.status == "active"


# --- GET never changes state -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("age,family", [(12, False), (15, True), (15, False)])
def test_get_token_changes_nothing_for_any_purpose(env, age, family):
    over = {}
    if family:
        with session_scope() as s:
            from db.models import Student

            over["email_parent"] = s.get(Student, _family(env)).email_parent
    uid = env.new_id()
    _signup(env, uid, age, **over)
    before = _snapshot(uid)
    for _ in range(3):
        r = env.client.get(f"/kurs/token/{_raw(env)}")
        assert r.status_code == 200 and r.json["valid"] is True
    assert _snapshot(uid) == before


@pytest.mark.parametrize("age,family", [(12, False), (15, True), (15, False)])
def test_mail_scanner_requests_change_nothing(env, age, family):
    """Link scanners GET, HEAD, or POST without a choice. None of that may consent, link, delete or use the token."""
    over = {}
    if family:
        with session_scope() as s:
            from db.models import Student

            over["email_parent"] = s.get(Student, _family(env)).email_parent
    uid = env.new_id()
    _signup(env, uid, age, **over)
    url = f"/kurs/token/{_raw(env)}"
    before = _snapshot(uid)
    assert env.client.get(url).status_code == 200
    assert env.client.head(url).status_code == 200
    for kwargs in ({}, {"json": {}}, {"json": {"action": "yes"}}, {"json": {"action": ["confirm"]}},
                   {"data": {"action": "confirm"}}, {"json": "confirm"}):
        assert env.client.post(url, **kwargs).status_code == 400, kwargs
    assert _snapshot(uid) == before
    assert env.client.post(url, json={"action": "confirm"}).status_code == 200  # the token was never used


def test_bad_child_name_leaves_link_token_usable(env):
    with session_scope() as s:
        from db.models import Student

        family_email = s.get(Student, _family(env)).email_parent
    uid = env.new_id()
    _signup(env, uid, 15, email_parent=family_email)
    url = f"/kurs/token/{_raw(env)}"
    assert env.client.post(url, json={"action": "confirm", "tutored_child_name": 123}).status_code == 400
    assert _learner(uid).link_confirmed_at is None
    assert env.client.post(url, json={"action": "confirm", "tutored_child_name": "Ola"}).status_code == 200
    assert _learner(uid).link_confirmed_at is not None


# --- signup answers the same whether or not the parent is a tutoring family ------------------------------------------


@pytest.mark.parametrize("age", [12, 15])
def test_signup_response_identical_for_matched_and_unmatched_parent(env, age):
    with session_scope() as s:
        from db.models import Student

        family_email = s.get(Student, _family(env)).email_parent
    a, b = env.new_id(), env.new_id()
    ra, rb = _signup(env, a, age, email_parent=family_email), _signup(env, b, age)
    assert ra.status_code == rb.status_code == 201
    assert {**ra.json, "user_id": None, "token": None} == {**rb.json, "user_id": None, "token": None}
    ca, cb = (jwt.decode(r.json["token"], SECRET, algorithms=["HS256"]) for r in (ra, rb))
    assert set(ca) == set(cb) and ca["kind"] == cb["kind"] == "learner"
    drop = {"Content-Length"}
    assert {k: v for k, v in ra.headers if k not in drop} == {k: v for k, v in rb.headers if k not in drop}
    assert len(env.sent) == 2  # one email each: the matched family gets a link email, the other a consent/info one


def test_self_managed_signup_under_ip_cap_does_not_reveal_a_family_email(env, monkeypatch):
    """With the IP's email cap used up, an unverified login email that belongs to a tutoring family must get the
    same answer as one that doesn't. Else 201 vs 429 tells a prober which addresses are customers."""
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_IP_HOURLY", 1)
    ip = f"198.51.100.{uuid.uuid4().int % 250}"
    assert _signup(env, env.new_id(), 15, ip=ip).status_code == 201  # uses up the cap
    family = _family(env)
    hdr = {"X-Forwarded-For": ip}
    probe_family = env.client.post("/kurs/signup", headers=hdr, json={
        **_own_payload(env.new_id(), _email(family))})
    probe_other = env.client.post("/kurs/signup", headers=hdr, json={
        **_own_payload(env.new_id(), f"nobody-{uuid.uuid4()}@example.test")})
    assert probe_family.status_code == probe_other.status_code, (probe_family.status_code, probe_other.status_code)


def _own_payload(uid: str, login_email: str) -> dict:
    from pensum.tests.integration.test_kurs_routes import _payload

    return _payload(uid, 30, self_managed=True, id_token=f"{uid}|{login_email}")


def test_ip_cap_uses_the_last_forwarded_hop(env, monkeypatch):
    """A client can prepend anything to X-Forwarded-For; only the hop Cloud Run adds counts."""
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_IP_HOURLY", 2)
    ip = f"203.0.113.{uuid.uuid4().int % 250}"
    for i in range(2):
        assert _signup(env, env.new_id(), 15, ip=f"10.0.0.{i}, {ip}").status_code == 201
    assert _signup(env, env.new_id(), 15, ip=f"10.9.9.9, {ip}").status_code == 429


# --- deleting the account --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("same_uid", [True, False])
def test_delete_keeps_firebase_user_of_a_teacher(env, same_uid):
    teacher = _teacher(env)
    uid = teacher if same_uid else env.new_id()
    if not same_uid:
        env.ids.append(uid)
    r = env.client.post("/kurs/signup", json=_own_payload(uid, _email(teacher)))
    assert r.status_code == 201
    assert env.client.delete("/kurs/me", headers=_auth(uid, "learner")).status_code == 200
    assert _learner(uid) is None and env.deleted == []


def test_delete_succeeds_and_logs_no_email_when_firebase_fails(env, monkeypatch, caplog):
    uid = env.new_id()
    _signup(env, uid, 15)

    def boom(_uid):
        raise RuntimeError("firebase down")

    monkeypatch.setattr(kurs.auth, "delete_user", boom)
    with caplog.at_level(logging.INFO):
        assert env.client.delete("/kurs/me", headers=_auth(uid, "learner")).status_code == 200
    assert _learner(uid) is None
    assert _email(uid) not in caplog.text and f"parent-{uid}" not in caplog.text


def test_signup_logs_no_email_or_name(env, caplog):
    uid = env.new_id()
    with caplog.at_level(logging.DEBUG):
        assert _signup(env, uid, 12, firstname_student="Unikfornavn").status_code == 201
    for pii in (_email(uid), f"parent-{uid}@example.test", "Unikfornavn", _raw(env)):
        assert pii not in caplog.text, pii


# --- /login and /login-teacher for existing accounts -----------------------------------------------------------------


def test_login_parent_who_is_also_teacher_gets_todays_parent_token(env):
    """Today /login gives such an account the parent token (first students row by email). It still must."""
    teacher = _teacher(env)
    family = _family(env, email=_email(teacher))
    r = env.client.post("/login", json={"id_token": f"{teacher}|{_email(teacher)}|verified"})
    assert r.status_code == 200 and r.json["user_id"] == family and r.json["kinds"] == ["teacher", "student_parent"]
    assert set(r.json) == {"message", "user_id", "token", "kinds"}
    assert "kind" not in jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])


def test_login_teacher_route_unchanged(env):
    teacher = _teacher(env)
    r = env.client.post("/login-teacher", json={"id_token": f"{teacher}|{_email(teacher)}"})
    assert r.status_code == 200 and set(r.json) == {"message", "user_id", "token"} and r.json["user_id"] == teacher
    assert "kind" not in jwt.decode(r.json["token"], SECRET, algorithms=["HS256"])


def test_learner_token_rejected_on_parent_routes_and_parent_token_on_learner_routes(env):
    family = _family(env)
    uid = env.new_id()
    _signup(env, uid, 15)
    assert env.client.get("/kurs/children", headers=_auth(uid, "learner")).status_code == 403
    assert env.client.get("/kurs/me", headers=_auth(family)).status_code == 403
    forged = jwt.encode({"user_id": uid, "kind": "learner", "exp": int(time.time()) + 60}, "wrong-key", algorithm="HS256")
    assert env.client.get("/kurs/me", headers={"Authorization": f"Bearer {forged}"}).status_code == 401


# --- the course email sender -----------------------------------------------------------------------------------------


def test_send_kurs_email_on_cloud_run_without_key_logs_no_address_or_link(monkeypatch, caplog):
    monkeypatch.setenv("RESEND_API_KEY", "")
    monkeypatch.setenv("K_SERVICE", "enkellaering-service")
    sent = []
    monkeypatch.setattr(email_module.resend.Emails, "send", lambda p: sent.append(p))
    link = "https://enkellaering.no/kurs/bekreft/" + "t" * 43
    with caplog.at_level(logging.DEBUG):
        email_module.send_kurs_email("kari@example.test", "Samtykke til kurskontoen til Ola", "<p>x</p>", link)
    assert sent == [] and "kari@example.test" not in caplog.text and link not in caplog.text and "Ola" not in caplog.text


def test_send_kurs_email_with_key_sends_exactly_the_message(monkeypatch, caplog):
    monkeypatch.setenv("RESEND_API_KEY", "re_test_dummy")
    sent = []
    monkeypatch.setattr(email_module.resend.Emails, "send", lambda p: sent.append(p))
    link = "https://enkellaering.no/kurs/bekreft/" + "t" * 43
    with caplog.at_level(logging.DEBUG):
        email_module.send_kurs_email("kari@example.test", "Emne", "<p>body</p>", link)
    assert sent == [{"from": email_module.FROM_EMAIL, "to": ["kari@example.test"], "subject": "Emne", "html": "<p>body</p>"}]
    assert link not in caplog.text and "kari@example.test" not in caplog.text


def test_own_address_link_emails_are_capped_per_inbox_silently(env, monkeypatch):
    """Throwaway Firebase logins with a family's address must not flood that family with link emails. Over the
    cap the email is dropped, but the answer is the same 201."""
    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_RECIPIENT_DAILY", 2)
    family_email = _email(_family(env))
    codes = [env.client.post("/kurs/signup", json=_own_payload(env.new_id(), family_email),
                             headers={"X-Forwarded-For": f"203.0.113.{i}"}).status_code for i in range(3)]
    assert codes == [201, 201, 201]
    assert len([m for m in env.sent if m["to"] == family_email]) == 2


@pytest.mark.parametrize("bad", ["Kari <kari@example.test>", "a@example.test,b@example.test", '"a"@example.test',
                                 "a b@example.test", "a@example", "a@example..test"])
def test_parent_email_must_be_a_bare_address(env, bad):
    from pensum.tests.integration.test_kurs_routes import _signup

    r = _signup(env, env.new_id(), 15, email_parent=bad)
    assert r.status_code == 400 and r.json["field"] == "email_parent" and env.sent == []


def test_plus_tags_share_the_per_recipient_cap(env, monkeypatch):
    from pensum.tests.integration.test_kurs_routes import _signup

    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_RECIPIENT_DAILY", 1)
    base = f"inbox-{uuid.uuid4().hex[:8]}"
    assert _signup(env, env.new_id(), 15, email_parent=f"{base}@example.test").status_code == 201
    assert _signup(env, env.new_id(), 15, email_parent=f"{base}+2@example.test").status_code == 429


def test_parallel_signups_respect_the_ip_cap(env, monkeypatch):
    """The advisory lock serialises count-then-insert, so 6 parallel signups from one IP send at most the cap."""
    from pensum.tests.integration.test_kurs_routes import _payload

    monkeypatch.setattr(kurs, "SIGNUP_EMAILS_PER_IP_HOURLY", 2)
    ip = f"192.0.2.{uuid.uuid4().int % 250}"
    ids, codes = [env.new_id() for _ in range(6)], []
    app = env.client.application

    def go(uid):
        with app.test_client() as c:
            codes.append(c.post("/kurs/signup", json=_payload(uid, 15), headers={"X-Forwarded-For": ip}).status_code)

    threads = [threading.Thread(target=go, args=(uid,)) for uid in ids]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(codes) == [201, 201, 429, 429, 429, 429], codes


def test_recipient_hash_folds_gmail_variants():
    same = ["kari.nordmann@gmail.com", "KariNordmann+kurs@gmail.com", "k.a.r.i.nordmann@googlemail.com"]
    assert len({kurs._recipient_hash(e) for e in same}) == 1
    assert kurs._recipient_hash("kari.nordmann@example.no") != kurs._recipient_hash("karinordmann@example.no")
