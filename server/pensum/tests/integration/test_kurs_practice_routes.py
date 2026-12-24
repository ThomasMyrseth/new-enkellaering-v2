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



# --- lesson steps (POST /kurs/step) and the learner's own results in the lesson ---------------------------------------

RULE = f"{PILOT}/regel/abc-formelen"  # has a video in the KB
NO_VIDEO = f"{PILOT}/regel/produktregelen-for-null"


def _lesson(env, uid) -> dict:
    return env.client.get(f"/kurs/{PILOT}", headers=_auth(uid, "learner")).json


def test_step_auth_active_pending_signed_out(app_env):
    body = {"kind": "rule", "ref": RULE}
    uid, pending = _learner(app_env), _learner(app_env, status="pending_parent")
    r = _post(app_env, uid, "/kurs/step", body)
    assert r.status_code == 204 and r.get_data() == b"" and r.headers["Cache-Control"] == "no-store"
    r = _post(app_env, pending, "/kurs/step", body)
    assert (r.status_code, r.json) == (403, {"error": "pending_parent", "code": "pending_parent"})
    assert app_env.client.post("/kurs/step", json=body).status_code == 401
    assert _rows(pending) == []
    assert [(a.kind, a.ref, a.part, a.answer, a.result) for a in _rows(uid)] == [("rule", RULE, None, None, "done")]


@pytest.mark.parametrize("body, status", [
    (["rule", RULE], 400),
    ({"kind": "quiz", "ref": RULE}, 400),
    ({"kind": "rule"}, 400),
    ({"kind": "rule", "ref": 7}, 400),
    ({"kind": "rule", "ref": f"{PILOT}/flervalg/abc-formelen"}, 400),
    ({"kind": "rule", "ref": f"{RULE}\n"}, 400),  # \Z, not $: no trailing newline
    ({"kind": "rule", "ref": f"{RULE}/x"}, 400),
    ({"kind": "rule", "ref": "1t/regel/abc-formelen"}, 400),  # a chapter, not a topic
    ({"kind": "rule", "ref": f"{PILOT}/regel/finnes-ikke"}, 404),
    ({"kind": "rule", "ref": "1t/finnes/ikke/regel/abc-formelen"}, 404),
    ({"kind": "video", "ref": NO_VIDEO}, 404),  # the rule exists but has no video_url
])
def test_bad_step_writes_nothing(app_env, body, status):
    uid = _learner(app_env)
    r = _post(app_env, uid, "/kurs/step", body)
    assert r.status_code == status and "error" in r.json
    assert _rows(uid) == []


def test_step_is_idempotent(app_env):
    uid = _learner(app_env)
    for body in [{"kind": "video", "ref": RULE}, {"kind": "rule", "ref": RULE}, {"kind": "rule", "ref": NO_VIDEO}] * 3:
        assert _post(app_env, uid, "/kurs/step", body).status_code == 204
    assert sorted((a.kind, a.ref) for a in _rows(uid)) == sorted([("rule", NO_VIDEO), ("rule", RULE), ("video", RULE)])
    rules = {r["id"]: r for r in _lesson(app_env, uid)["rules"]}
    assert (rules["abc-formelen"]["video_seen"], rules["abc-formelen"]["rule_read"]) == (True, True)
    assert (rules["produktregelen-for-null"]["video_seen"], rules["produktregelen-for-null"]["rule_read"]) == (False, True)
    assert (rules["diskriminanten"]["video_seen"], rules["diskriminanten"]["rule_read"]) == (False, False)


def test_lone_step_moves_only_activity_and_continue(app_env):
    family, teacher = _family(app_env, first="Ola"), _teacher(app_env)
    _tutor_link(teacher, family)
    uid = _linked_learner(app_env, family)
    _set_child(uid, "Ola")
    with session_scope() as s:  # _linked_learner seeds answers; this test needs a learner with none
        s.query(KursAttempt).filter(KursAttempt.learner_id == uid).delete()
    h = _auth(uid, "learner")

    def views():
        return {
            "catalog": app_env.client.get("/kurs/catalog", headers=h).json,
            "course": app_env.client.get("/kurs/1t", headers=h).json,
            "progress": app_env.client.get("/kurs/progress", headers=h).json,
            "lesson": {k: v for k, v in _lesson(app_env, uid).items() if k not in ("now", "rules")},
            "child": app_env.client.get("/kurs/children", headers=_auth(family)).json["children"][0],
            "tutor": app_env.client.get(f"/kurs/learner/{uid}/progress", headers=_auth(teacher)).json,
        }

    before = views()
    assert before["catalog"]["continue"] is None and before["child"]["last_active_at"] is None
    assert before["child"]["sessions_7d"] == 0
    for kind in ("video", "rule"):
        assert _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": RULE}).status_code == 204
    after = views()

    want = {"ref": PILOT, "title": "Andregradslikninger", "item_label": "Regel: abc-formelen"}
    assert after["catalog"]["continue"] == after["course"]["continue"] == after["progress"]["continue"] == want
    for view in ("catalog", "course", "progress"):  # mastery, progress, topics_started, Repeter: unchanged
        assert {k: v for k, v in after[view].items() if k not in ("continue", "recent")} == \
               {k: v for k, v in before[view].items() if k not in ("continue", "recent")}, view
    assert after["lesson"] == before["lesson"] and after["lesson"]["mastery"] is None
    assert next(s for s in after["catalog"]["subjects"] if s["id"] == "1t")["topics_started"] == 0
    assert after["course"]["repeat"] == [] and after["course"]["topics"][PILOT]["mastery"] is None
    recent = after["progress"]["recent"]
    assert [(r["kind"], r["label"], r["result"]) for r in recent] == [
        ("rule", "Regel: abc-formelen", "Leste regelen"), ("video", "Video: abc-formelen", "Så videoen")]
    for who in ("child", "tutor"):  # parent/tutor activity counts steps (user decision 2026-12-24)
        assert after[who]["last_active_at"] is not None and after[who]["sessions_7d"] == 1, who
        assert after[who]["subjects"] == before[who]["subjects"] and after[who]["needs_review"] == []


def test_answer_rate_limit_ignores_steps(app_env):
    uid = _learner(app_env)
    with session_scope() as s:
        s.add_all([KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result="wrong") for _ in range(19)])
        s.add_all([KursAttempt(learner_id=uid, kind="rule", ref=f"{PILOT}/regel/r{i}", result="done") for i in range(30)])
    body = {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]}
    assert _post(app_env, uid, "/kurs/answer", body).status_code == 200  # 19 answer rows: under the cap of 20
    assert _post(app_env, uid, "/kurs/answer", body).status_code == 429
    assert _post(app_env, uid, "/kurs/step", {"kind": "video", "ref": RULE}).status_code == 204  # steps have no cap


def test_lesson_returns_the_learners_own_results(app_env):
    uid, other = _learner(app_env), _learner(app_env)
    fresh = _lesson(app_env, uid)
    q, q2 = fresh["mc"][0], fresh["mc"][1]
    assert datetime.fromisoformat(fresh["now"]).tzinfo is not None
    assert all(m["answers"] == [] and "correct_option" not in m and "explanation_md" not in m for m in fresh["mc"])
    for pick in ("0", "1", "2"):
        _post(app_env, uid, "/kurs/answer", {"ref": q["ref"], "part": None, "kind": "mc", "answer": pick})
    last = _post(app_env, uid, "/kurs/answer", {"ref": q["ref"], "part": None, "kind": "mc", "answer": "3"}).json
    two_part = f"{PILOT}/oppgave/oving-2"
    _post(app_env, uid, "/kurs/answer", {"ref": two_part, "part": "a)", "kind": "svar", "answer": ["1; 1"]})  # wrong
    _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["1; 1"]})
    _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 4"]})
    for rating in ("no", "partly"):
        _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": rating})
    _post(app_env, other, "/kurs/answer", {"ref": q2["ref"], "part": None, "kind": "mc", "answer": "0"})  # not mine

    lesson = _lesson(app_env, uid)
    mc = {m["id"]: m for m in lesson["mc"]}
    m = mc[q["id"]]
    assert [(a["status"], a["picked"]) for a in m["answers"]] == [(last["status"], 3), (m["answers"][1]["status"], 2)]
    assert m["answers"][0]["at"] > m["answers"][1]["at"]  # newest first, only 2
    assert m["correct_option"] == last["correct_option"] and m["explanation_md"] == last["explanation_md"]
    m2 = mc[q2["id"]]  # an MC question with no mc row of this learner: no answer key at all
    assert m2["answers"] == [] and "correct_option" not in m2 and "explanation_md" not in m2

    tasks = {k["ref"]: k for k in lesson["tasks"]}
    a = tasks[TASK]["parts"][0]
    assert [r["status"] for r in a["results"]] == ["wrong", "wrong"] and a["solution_md"]  # 2nd try: earned
    assert a["rating"]["value"] == "delvis" and datetime.fromisoformat(a["rating"]["at"]).tzinfo is not None
    a2, b2 = tasks[two_part]["parts"]
    assert [r["status"] for r in a2["results"]] == ["wrong"] and "solution_md" not in a2  # one wrong try: not earned
    assert (b2["results"], b2["rating"]) == ([], None) and "solution_md" not in b2
    untouched = [p for k in lesson["tasks"] if k["ref"] not in (TASK, two_part) for p in k["parts"]]
    assert untouched and all(p["results"] == [] and p["rating"] is None and "solution_md" not in p for p in untouched)


def test_lesson_solution_after_one_unchecked_or_correct_try(app_env):
    uid = _learner(app_env)
    two_part = f"{PILOT}/oppgave/oving-2"
    _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["hei"]})  # unchecked
    _post(app_env, uid, "/kurs/answer", {"ref": two_part, "part": "b)", "kind": "svar", "answer": ["0"]})  # correct
    tasks = {k["ref"]: k for k in _lesson(app_env, uid)["tasks"]}
    assert tasks[TASK]["parts"][0]["results"][0]["status"] == "unchecked" and tasks[TASK]["parts"][0]["solution_md"]
    assert tasks[two_part]["parts"][1]["results"][0]["status"] == "correct" and tasks[two_part]["parts"][1]["solution_md"]
    assert "solution_md" not in tasks[two_part]["parts"][0]
