"""Practice routes (/kurs catalog, lessons, answers, progress) and the tutor sibling rule, against the LOCAL Supabase.

Reuses the `env` fixture of test_kurs_routes.py (Firebase and email stubbed, test rows cleaned up) and adds the
practice blueprint to its app. Content comes from the real 1T pilot topic.
"""

from __future__ import annotations

import json
from datetime import datetime

import pytest
from sqlalchemy import select

from db.models import KursAttempt, Learner
from db.session import session_scope
from pensum.tests.integration.test_kurs_routes import (  # noqa: F401  (env is a fixture)
    _auth,
    _family,
    _linked_learner,
    _teacher,
    _tutor_link,
    env,
)
from server_routes.kurs_practice import kurs_practice_bp

PILOT = "1t/likninger-og-ulikheter/andregradslikninger"
TASK = f"{PILOT}/oppgave/oving-1"


@pytest.fixture
def app_env(env):
    env.client.application.register_blueprint(kurs_practice_bp)
    return env


def _learner(env, status="active") -> str:
    uid = env.new_id()
    with session_scope() as s:
        s.add(Learner(user_id=uid, firstname_student="Ola", lastname_student="Test", email_student=f"{uid}@example.test",
                      birth_year=2009, school_year="Vg1", subjects=["1t"], marketing_consent=True, status=status))
    return uid


def _rows(uid: str) -> list[KursAttempt]:
    with session_scope() as s:
        return list(s.scalars(select(KursAttempt).where(KursAttempt.learner_id == uid).order_by(KursAttempt.id)))


def _post(env, uid, path, body):
    return env.client.post(path, json=body, headers=_auth(uid, "learner"))


def test_lesson_needs_learner_token_and_never_leaks(app_env):
    uid = _learner(app_env)
    assert app_env.client.get(f"/kurs/{PILOT}").status_code == 401
    assert app_env.client.get(f"/kurs/{PILOT}", headers=_auth(uid)).status_code == 403  # a non-learner token
    r = app_env.client.get(f"/kurs/{PILOT}", headers=_auth(uid, "learner"))
    assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store"
    text = r.get_data(as_text=True)
    for leak in ('"solution_md"', '"explanation_md"', '"correct"', '"value"', "Svar", "-5; 3", "1/2; -2"):
        assert leak not in text
    assert r.json["tasks"] and r.json["mc"]
    assert app_env.client.get("/kurs/1t/finnes/ikke", headers=_auth(uid, "learner")).status_code == 404


def test_static_kurs_routes_still_win(app_env):
    uid = _learner(app_env)
    assert app_env.client.get("/kurs/me", headers=_auth(uid, "learner")).status_code == 200  # not course("me"): 404


def test_answer_flow_records_attempts_and_gates_solution(app_env):
    uid = _learner(app_env)
    body = {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 4"]}
    r1 = _post(app_env, uid, "/kurs/answer", body)
    assert r1.status_code == 200 and r1.json["status"] == "wrong" and "solution_md" not in r1.json
    assert r1.headers["Cache-Control"] == "no-store"
    r2 = _post(app_env, uid, "/kurs/answer", body)
    assert r2.json["status"] == "wrong" and r2.json["solution_md"]
    r3 = _post(app_env, uid, "/kurs/answer", {**body, "answer": ["x = 3 og x = 2"]})
    assert r3.json["status"] == "correct" and r3.json["solution_md"]
    rows = _rows(uid)
    assert [(a.kind, a.ref, a.part, a.result) for a in rows] == [("svar", TASK, "a)", "wrong")] * 2 + [("svar", TASK, "a)", "correct")]
    assert json.loads(rows[0].answer) == ["2; 4"]


def test_mc_answer_keyed_by_question_ref(app_env):
    uid = _learner(app_env)
    lesson = app_env.client.get(f"/kurs/{PILOT}", headers=_auth(uid, "learner")).json
    q = lesson["mc"][0]
    r = _post(app_env, uid, "/kurs/answer", {"ref": q["ref"], "part": None, "kind": "mc", "answer": "0"})
    assert r.status_code == 200 and r.json["explanation_md"] and isinstance(r.json["correct_option"], int)
    (row,) = _rows(uid)
    assert (row.kind, row.ref, row.part, row.answer) == ("mc", f"{PILOT}/flervalg/{q['id']}", None, "0")
    assert _post(app_env, uid, "/kurs/answer", {"ref": q["ref"], "kind": "mc", "answer": "9"}).status_code == 400


def test_pending_parent_can_read_not_answer(app_env):
    uid = _learner(app_env, status="pending_parent")
    assert app_env.client.get(f"/kurs/{PILOT}", headers=_auth(uid, "learner")).status_code == 200
    r = _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]})
    assert r.status_code == 403 and r.json["error"] == "pending_parent"
    r = _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"})
    assert r.status_code == 403 and r.json["error"] == "pending_parent"
    assert _rows(uid) == []


def test_rate_limit_counts_kurs_attempts(app_env):
    uid = _learner(app_env)
    with session_scope() as s:
        s.add_all([KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result="wrong") for _ in range(20)])
    r = _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]})
    assert r.status_code == 429 and "Vent" in r.json["error"] and len(_rows(uid)) == 20


def test_self_rating_204_and_stored_as_db_value(app_env):
    uid = _learner(app_env)
    r = _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "partly"})
    assert r.status_code == 204
    (row,) = _rows(uid)
    assert (row.kind, row.result, row.answer) == ("self", "delvis", None)


def test_course_catalog_progress_show_mastery(app_env):
    uid = _learner(app_env)
    for answer in (["1; 1"], ["2; 3"], ["hei"]):  # wrong, correct, unchecked
        _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": answer})
    h = _auth(uid, "learner")
    course = app_env.client.get("/kurs/1t", headers=h).json
    assert course["topics"][PILOT]["mastery"] == 50 and course["repeat"][0]["ref"] == PILOT
    assert course["continue"]["ref"] == PILOT
    cat = app_env.client.get("/kurs/catalog", headers=h).json
    assert next(s for s in cat["subjects"] if s["id"] == "1t")["topics_started"] == 1
    prog = app_env.client.get("/kurs/progress", headers=h).json
    assert [r["result"] for r in prog["recent"]] == ["Kunne ikke sjekkes", "Riktig", "Feil"]
    assert datetime.fromisoformat(prog["recent"][0]["at"]).tzinfo is not None
    assert app_env.client.get("/kurs/finnes-ikke", headers=h).status_code == 404


# --- sibling rule: a tutor sees only the child the family row is about ---------------------------------------------


def _set_child(uid: str, name: str | None) -> None:
    with session_scope() as s:
        s.get(Learner, uid).tutored_child_name = name


@pytest.mark.parametrize("child_name, visible", [
    ("Ola", True),
    ("  oLA ", True),  # trimmed, case-insensitive
    ("Per", False),  # a sibling
    ("", False),
    (None, False),
])
def test_tutor_sibling_rule(app_env, child_name, visible):
    family, teacher = _family(app_env, first="Ola"), _teacher(app_env)
    _tutor_link(teacher, family)
    learner = _linked_learner(app_env, family)
    _set_child(learner, child_name)
    r = app_env.client.get(f"/kurs/learner/{learner}/progress", headers=_auth(teacher))
    assert r.status_code == (200 if visible else 404)


def test_sibling_rule_uses_the_family_first_name(app_env):
    family, teacher = _family(app_env, first=" Per "), _teacher(app_env)
    _tutor_link(teacher, family)
    learner = _linked_learner(app_env, family)
    _set_child(learner, "per")
    assert app_env.client.get(f"/kurs/learner/{learner}/progress", headers=_auth(teacher)).status_code == 200
    _set_child(learner, "Ola")
    assert app_env.client.get(f"/kurs/learner/{learner}/progress", headers=_auth(teacher)).status_code == 404

