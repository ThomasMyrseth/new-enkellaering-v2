"""Chat routes on a bare Flask app with only pensum_bp, and a ChatService built from in-memory fakes.

server_routes.config builds a Firestore client at import, which needs GCP credentials. If it isn't imported yet,
we import it with google.cloud.firestore.Client stubbed, then restore the real class. The pensum routes never use Firestore.
"""

from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from flask import Flask

if "server_routes.config" not in sys.modules:
    from google.cloud import firestore

    _real_client = firestore.Client
    firestore.Client = lambda *a, **k: object()
    try:
        import server_routes.config  # noqa: F401
    finally:
        firestore.Client = _real_client

from pensum import container
from pensum.tests.tutoring_fakes import golden_curriculum, make_service
from pensum.tutoring.domain.chat import AssistantUnavailable, Role
from server_routes import config
from server_routes.pensum import pensum_bp

TEACHER, STUDENT, STRANGER = "route-teacher", "route-student", "route-nobody"
TEST_SECRET = "pensum-route-test-secret"


@pytest.fixture
def env(monkeypatch):
    service, repo, usage, users, model, clock = make_service(
        {TEACHER: Role.TEACHER, STUDENT: Role.STUDENT, "route-teacher-2": Role.TEACHER}, golden_curriculum(), hourly=2
    )
    monkeypatch.setattr(container, "chats", lambda: service)
    monkeypatch.setattr(config, "SECRET_KEY", TEST_SECRET)  # never mint test logins with a real key
    app = Flask(__name__)
    app.register_blueprint(pensum_bp)
    return app.test_client(), repo, model


def _auth(user_id, secret=TEST_SECRET, minutes=10):
    now = datetime.now(timezone.utc)
    token = jwt.encode({"user_id": user_id, "iat": now, "exp": now + timedelta(minutes=minutes)}, secret, algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}


def _start(client, user=TEACHER):
    r = client.post("/pensum/chats", json={"subject_id": "s2", "chapter_id": "integrasjon"}, headers=_auth(user))
    assert r.status_code == 201, r.get_data(as_text=True)
    return r.get_json()["chat"]


def _error(r, status):
    assert r.status_code == status, r.get_data(as_text=True)[:300]
    body = r.get_json()
    assert set(body) == {"error"} and body["error"]
    return body["error"]


# --- auth ----------------------------------------------------------------------------------


CHAT = "00000000-0000-4000-8000-000000000000"
PROTECTED = [
    ("get", "/pensum/chats"),
    ("post", "/pensum/chats"),
    ("get", f"/pensum/chats/{CHAT}"),
    ("delete", f"/pensum/chats/{CHAT}"),
    ("post", f"/pensum/chats/{CHAT}/messages"),
    ("post", f"/pensum/chats/{CHAT}/share"),
    ("delete", f"/pensum/chats/{CHAT}/share"),
    ("post", "/pensum/shared/AAAAAAAAAAAAAAAAAAAAAA/copy"),
]


@pytest.mark.parametrize("method, path", PROTECTED)
def test_chat_routes_need_a_valid_token(env, method, path):
    client, repo, model = env
    assert getattr(client, method)(path).status_code == 401
    assert getattr(client, method)(path, headers=_auth(TEACHER, secret="wrong-secret")).status_code == 401
    assert getattr(client, method)(path, headers=_auth(TEACHER, minutes=-1)).status_code == 401
    assert getattr(client, method)(path, headers={"Authorization": "Token abc"}).status_code == 401
    assert repo.rows == {} and model.calls == []


def test_user_without_a_role_gets_403(env):
    client, repo, _ = env
    r = client.post("/pensum/chats", json={"subject_id": "s2", "chapter_id": "integrasjon"}, headers=_auth(STRANGER))
    _error(r, 403)
    # listing your own chats needs no active role (an inactive owner must still find and delete them);
    # a user without a role simply has none
    listed = client.get("/pensum/chats", headers=_auth(STRANGER))
    assert listed.status_code == 200 and listed.get_json() == {"chats": []}
    assert repo.rows == {}


# --- start, get, list, delete ------------------------------------------------------------------


def test_start_chat_201(env):
    client, repo, _ = env
    r = client.post("/pensum/chats", json={"subject_id": "s2", "chapter_id": "integrasjon"}, headers=_auth(TEACHER))
    assert r.status_code == 201
    assert r.headers["Cache-Control"] == "no-store"
    chat = r.get_json()["chat"]
    assert set(chat) == {"id", "title", "subject_id", "chapter_id", "updated_at", "shared", "created_at", "copied_from_chat_id", "share_path", "messages"}
    assert (chat["subject_id"], chat["chapter_id"], chat["shared"], chat["share_path"], chat["messages"]) == ("s2", "integrasjon", False, None, [])
    assert chat["id"] in repo.rows


@pytest.mark.parametrize(
    "kwargs",
    [
        {"json": {"subject_id": "s2"}},
        {"json": {"chapter_id": "integrasjon"}},
        {"json": {"subject_id": "", "chapter_id": "integrasjon"}},
        {"json": ["s2", "integrasjon"]},
        {"data": "ikke json", "content_type": "text/plain"},
        {},
    ],
)
def test_start_chat_400_without_subject_and_chapter(env, kwargs):
    client, repo, _ = env
    _error(client.post("/pensum/chats", headers=_auth(TEACHER), **kwargs), 400)
    assert repo.rows == {}


@pytest.mark.parametrize("subject, chapter", [("s2", "finnes-ikke"), ("finnes-ikke", "integrasjon")])
def test_start_chat_404_for_unknown_chapter(env, subject, chapter):
    client, repo, _ = env
    _error(client.post("/pensum/chats", json={"subject_id": subject, "chapter_id": chapter}, headers=_auth(TEACHER)), 404)
    assert repo.rows == {}


def test_get_and_list_own_chat(env):
    client, _, _ = env
    chat = _start(client)
    r = client.get(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER))
    assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store"
    assert r.get_json()["chat"]["id"] == chat["id"]
    r = client.get("/pensum/chats", headers=_auth(TEACHER))
    assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store"
    assert [c["id"] for c in r.get_json()["chats"]] == [chat["id"]]
    assert set(r.get_json()["chats"][0]) == {"id", "title", "subject_id", "chapter_id", "updated_at", "shared"}
    assert client.get("/pensum/chats?subject=r2", headers=_auth(TEACHER)).get_json()["chats"] == []
    assert len(client.get("/pensum/chats?subject=s2&chapter=integrasjon", headers=_auth(TEACHER)).get_json()["chats"]) == 1


def test_other_users_chat_is_404_for_every_route(env):
    client, repo, model = env
    chat = _start(client, TEACHER)
    other = _auth("route-teacher-2")
    base = f"/pensum/chats/{chat['id']}"
    for r in (
        client.get(base, headers=other),
        client.delete(base, headers=other),
        client.post(f"{base}/messages", json={"content": "Hei"}, headers=other),
        client.post(f"{base}/share", headers=other),
        client.delete(f"{base}/share", headers=other),
    ):
        assert _error(r, 404) == "Chatten finnes ikke."
    assert chat["id"] in repo.rows and model.calls == []
    assert client.get("/pensum/chats", headers=other).get_json()["chats"] == []


@pytest.mark.parametrize("bad", ["ikke-en-uuid", "123", "00000000-0000-0000-0000-00000000000g"])
def test_invalid_uuid_is_404(env, bad):
    client, _, _ = env
    assert client.get(f"/pensum/chats/{bad}", headers=_auth(TEACHER)).status_code == 404
    assert client.post(f"/pensum/chats/{bad}/messages", json={"content": "x"}, headers=_auth(TEACHER)).status_code == 404


def test_unknown_uuid_is_404(env):
    client, _, _ = env
    _error(client.get(f"/pensum/chats/{CHAT}", headers=_auth(TEACHER)), 404)


def test_delete_204_then_404(env):
    client, repo, _ = env
    chat = _start(client)
    r = client.delete(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER))
    assert r.status_code == 204 and r.get_data() == b""
    assert repo.rows == {}
    _error(client.get(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER)), 404)


# --- messages ------------------------------------------------------------------------------------


def test_send_message_201(env):
    client, repo, model = env
    chat = _start(client)
    model.reply = model.reply.__class__(
        "Se [oppgaven](kb:s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2) og [x](kb:s2/finnes-ikke).", 3, 4
    )
    r = client.post(f"/pensum/chats/{chat['id']}/messages", json={"content": "Hva er et integral?"}, headers=_auth(TEACHER))
    assert r.status_code == 201 and r.headers["Cache-Control"] == "no-store"
    msg = r.get_json()["message"]
    assert set(msg) == {"id", "role", "content_md", "created_at", "attachments"}
    assert msg["role"] == "assistant"
    assert msg["attachments"] == [
        {
            "ref": "s2/integrasjon/bestemt-integral-og-areal/oppgave/eksamen-2",
            "kind": "task",
            "title": "Finn f ut fra f′ og et areal",
        }
    ]
    stored = client.get(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER)).get_json()["chat"]
    assert [m["role"] for m in stored["messages"]] == ["user", "assistant"]
    assert stored["title"] == "Hva er et integral?"
    assert "input_tokens" not in r.get_data(as_text=True)  # token counts stay internal


@pytest.mark.parametrize("payload", [{"content": ""}, {"content": "   "}, {"content": 42}, {}, {"content": "x" * 2001}])
def test_send_message_400_for_invalid_content(env, payload):
    client, repo, model = env
    chat = _start(client)
    error = _error(client.post(f"/pensum/chats/{chat['id']}/messages", json=payload, headers=_auth(TEACHER)), 400)
    assert error.startswith("Meldingen er")
    assert model.calls == [] and repo.rows[chat["id"]].messages == []


def test_send_message_429_when_quota_is_used(env):
    client, _, model = env  # hourly cap is 2
    chat = _start(client)
    url, headers = f"/pensum/chats/{chat['id']}/messages", _auth(TEACHER)
    for _ in range(2):
        assert client.post(url, json={"content": "Hei"}, headers=headers).status_code == 201
    assert "denne timen" in _error(client.post(url, json={"content": "Hei"}, headers=headers), 429)
    assert len(model.calls) == 2


def test_send_message_503_when_the_model_is_down(env):
    client, repo, model = env
    chat = _start(client)
    model.error = AssistantUnavailable("Pensumhjelp kunne ikke svare akkurat nå. Prøv igjen om litt.")
    error = _error(client.post(f"/pensum/chats/{chat['id']}/messages", json={"content": "Hei"}, headers=_auth(TEACHER)), 503)
    assert "kunne ikke svare" in error
    assert repo.rows[chat["id"]].messages == []


# --- share, shared view, copy ----------------------------------------------------------------------


def _share(client, chat_id, user=TEACHER):
    r = client.post(f"/pensum/chats/{chat_id}/share", headers=_auth(user))
    assert r.status_code == 200, r.get_data(as_text=True)
    assert r.headers["Cache-Control"] == "no-store"
    path = r.get_json()["share_path"]
    assert path.startswith("/pensum/delt/")
    return path.rsplit("/", 1)[1]


def test_teacher_shares_200_and_student_gets_403(env):
    client, repo, _ = env
    chat = _start(client, TEACHER)
    token = _share(client, chat["id"])
    assert _share(client, chat["id"]) == token  # sharing twice keeps the link
    assert client.get(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER)).get_json()["chat"]["share_path"] == f"/pensum/delt/{token}"

    student_chat = _start(client, STUDENT)
    assert _error(client.post(f"/pensum/chats/{student_chat['id']}/share", headers=_auth(STUDENT)), 403) == "Bare lærere kan dele chatter."
    assert repo.rows[student_chat["id"]].share_token is None


def test_shared_view_is_public_uncached_unindexed_and_has_no_owner_id(env):
    client, _, _ = env
    chat = _start(client, TEACHER)
    client.post(f"/pensum/chats/{chat['id']}/messages", json={"content": "Hva er et integral?"}, headers=_auth(TEACHER))
    token = _share(client, chat["id"])

    r = client.get(f"/pensum/shared/{token}")  # no Authorization header
    assert r.status_code == 200
    assert r.headers["Cache-Control"] == "no-store"
    assert r.headers["X-Robots-Tag"] == "noindex"
    body = r.get_json()
    assert set(body["chat"]) == {"title", "subject_id", "chapter_id", "shared_by_role", "messages"}
    assert body["chat"]["shared_by_role"] == "teacher"
    assert [m["content_md"] for m in body["chat"]["messages"]] == ["Hva er et integral?", "Svar"]
    raw = r.get_data(as_text=True)
    assert TEACHER not in raw and chat["id"] not in raw


@pytest.mark.parametrize("bad", ["kort", "A" * 65, "AAAAAAAAAAAAAAAA.AAAA", "AAAAAAAAAAAAAAAA%20AA", "AAAAAAAAAAAAAAAA%0A"])
def test_bad_share_token_format_is_404(env, bad):
    client, _, _ = env
    assert _error(client.get(f"/pensum/shared/{bad}"), 404) == "Chatten finnes ikke."
    _error(client.post(f"/pensum/shared/{bad}/copy", headers=_auth(STUDENT)), 404)


def test_unknown_share_token_is_404(env):
    client, _, _ = env
    _error(client.get("/pensum/shared/AAAAAAAAAAAAAAAAAAAAAA"), 404)


def test_copy_201_creates_a_chat_for_the_copier(env):
    client, repo, _ = env
    chat = _start(client, TEACHER)
    client.post(f"/pensum/chats/{chat['id']}/messages", json={"content": "Hei"}, headers=_auth(TEACHER))
    token = _share(client, chat["id"])

    r = client.post(f"/pensum/shared/{token}/copy", headers=_auth(STUDENT))
    assert r.status_code == 201 and r.headers["Cache-Control"] == "no-store"
    copy = r.get_json()["chat"]
    assert copy["id"] != chat["id"] and copy["copied_from_chat_id"] == chat["id"]
    assert copy["share_path"] is None and [m["role"] for m in copy["messages"]] == ["user", "assistant"]
    assert repo.rows[copy["id"]].owner.user_id == STUDENT
    assert client.get(f"/pensum/chats/{copy['id']}", headers=_auth(STUDENT)).status_code == 200
    assert client.get(f"/pensum/chats/{copy['id']}", headers=_auth(TEACHER)).status_code == 404
    assert len(repo.rows[chat["id"]].messages) == 2


def test_unshare_204_then_shared_404(env):
    client, _, _ = env
    chat = _start(client, TEACHER)
    token = _share(client, chat["id"])
    assert client.get(f"/pensum/shared/{token}").status_code == 200
    r = client.delete(f"/pensum/chats/{chat['id']}/share", headers=_auth(TEACHER))
    assert r.status_code == 204
    _error(client.get(f"/pensum/shared/{token}"), 404)
    _error(client.post(f"/pensum/shared/{token}/copy", headers=_auth(STUDENT)), 404)
    assert client.get(f"/pensum/chats/{chat['id']}", headers=_auth(TEACHER)).get_json()["chat"]["share_path"] is None
