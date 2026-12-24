"""POST /kurs/step and the lesson's own-results fields: the cases test_kurs_practice_routes.py leaves out.

Against the LOCAL Supabase (the `env` fixture of test_kurs_routes.py guards the host and deletes the test rows).
Covers: other learners' rows, self-ratings never earning a solution, hostile refs, a rule from another topic,
concurrent duplicate posts under the partial unique index, large bodies, step rows next to real answers in every
reader («Fortsett», Repeter, recent), account deletion, and the answer rate limit counting self-ratings.
"""

from __future__ import annotations

import threading
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

import pytest

from db.models import KursAttempt
from db.session import session_scope
from pensum.infrastructure import sql_attempt_repository
from pensum.tests.integration.test_kurs_practice_routes import (  # noqa: F401  (app_env is a fixture)
    PILOT,
    TASK,
    _learner,
    _lesson,
    _post,
    _rows,
    app_env,
)
from pensum.tests.integration.test_kurs_routes import _auth, env  # noqa: F401  (env is a fixture)

RULE = f"{PILOT}/regel/abc-formelen"
OTHER_TOPIC = "1t/funksjoner/andregradsfunksjoner"
OTHER_RULE = "toppunktform"  # a real rule with a video, in OTHER_TOPIC and not in PILOT


def _no_own_results(lesson: dict) -> list[str]:
    """Every own-results field of a lesson that is not empty. [] for a learner with no rows."""
    bad = [f"rule {r['id']}" for r in lesson["rules"] if r["video_seen"] or r["rule_read"]]
    for m in lesson["mc"]:
        if m["answers"] or "correct_option" in m or "explanation_md" in m:
            bad.append(m["ref"])
    for k in lesson["tasks"]:
        for p in k["parts"]:
            if p["results"] or p["rating"] is not None or "solution_md" in p:
                bad.append(f"{k['ref']} {p['label']}")
    return bad


# --- leaks -----------------------------------------------------------------------------------------------------------


def test_another_learners_rows_never_show_in_my_lesson(app_env):
    a, b = _learner(app_env), _learner(app_env)
    lesson = _lesson(app_env, a)
    for q in lesson["mc"]:
        for pick in ("0", "1"):
            _post(app_env, a, "/kurs/answer", {"ref": q["ref"], "part": None, "kind": "mc", "answer": pick})
    for _ in range(2):
        _post(app_env, a, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["1; 1"]})
    _post(app_env, a, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"})
    for r in lesson["rules"]:
        _post(app_env, a, "/kurs/step", {"kind": "rule", "ref": f"{PILOT}/regel/{r['id']}"})
    assert _no_own_results(_lesson(app_env, a))  # a's own lesson does show them, so the check below can bite
    assert _no_own_results(_lesson(app_env, b)) == []


def test_self_ratings_alone_never_earn_a_solution(app_env):
    uid = _learner(app_env)
    for rating in ("no", "partly", "ok"):
        assert _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": rating}).status_code == 204
    part = next(k for k in _lesson(app_env, uid)["tasks"] if k["ref"] == TASK)["parts"][0]
    assert part["rating"]["value"] == "fikk-det-til" and part["results"] == [] and "solution_md" not in part


def test_one_wrong_try_plus_steps_and_ratings_is_still_no_solution(app_env):
    uid = _learner(app_env)
    _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["1; 1"]})
    _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"})
    for kind in ("video", "rule"):
        _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": RULE})
    part = next(k for k in _lesson(app_env, uid)["tasks"] if k["ref"] == TASK)["parts"][0]
    assert [r["status"] for r in part["results"]] == ["wrong"] and "solution_md" not in part


def test_mc_rows_on_one_question_dont_reveal_another(app_env):
    uid = _learner(app_env)
    q0, q1 = _lesson(app_env, uid)["mc"][:2]
    _post(app_env, uid, "/kurs/answer", {"ref": q0["ref"], "part": None, "kind": "mc", "answer": "0"})
    mc = {m["ref"]: m for m in _lesson(app_env, uid)["mc"]}
    assert "correct_option" in mc[q0["ref"]]
    assert mc[q1["ref"]]["answers"] == [] and "correct_option" not in mc[q1["ref"]] and "explanation_md" not in mc[q1["ref"]]


# --- the step route --------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("ref, status", [
    (f"{PILOT}/regel/{OTHER_RULE}", 404),  # a real rule, but of another topic
    ("1t/likninger-og-ulikheter/../andregradslikninger/regel/abc-formelen", 400),
    ("1t/likninger-og-ulikheter/andregradslikninger/../../funksjoner/andregradsfunksjoner/regel/toppunktform", 400),
    ("1t%2Flikninger-og-ulikheter%2Fandregradslikninger/regel/abc-formelen", 400),
    (f"{PILOT}%2Fregel%2Fabc-formelen", 400),
    (f"{PILOT}/regel/аbc-formelen", 400),  # Cyrillic а
    ("1ｔ/likninger-og-ulikheter/andregradslikninger/regel/abc-formelen", 400),  # fullwidth t
    (f"{PILOT.upper()}/regel/abc-formelen", 400),
    (f"{PILOT}/regel/ABC-FORMELEN", 400),
    (f"{PILOT}/regel/abc-formelen/", 400),
    (f"{PILOT}/regel/abc-formelen\x00", 400),
    (f"{PILOT}\x00/regel/abc-formelen", 400),
    (f"{PILOT}/regel/abc-formelen/regel/abc-formelen", 400),
    (f"{TASK}/regel/abc-formelen", 400),  # a task ref, not a topic ref
    ("1t/likninger-og-ulikheter/andregradslikninger/figur/regel/abc-formelen", 400),
    ("/etc/passwd/regel/abc-formelen", 400),  # two slugs: a chapter ref, not a topic
    ("/etc/ssh/passwd/regel/abc-formelen", 404),  # three slugs: a topic ref that doesn't exist
    ("", 400),
])
def test_hostile_step_refs_write_nothing(app_env, ref, status):
    uid = _learner(app_env)
    for kind in ("video", "rule"):
        r = _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": ref})
        assert r.status_code == status and "error" in r.json, (kind, r.status_code)
    assert _rows(uid) == []


def test_rule_of_another_topic_is_stored_under_its_own_topic(app_env):
    uid = _learner(app_env)
    ref = f"{OTHER_TOPIC}/regel/{OTHER_RULE}"
    assert _post(app_env, uid, "/kurs/step", {"kind": "video", "ref": ref}).status_code == 204
    assert [(a.kind, a.ref) for a in _rows(uid)] == [("video", ref)]
    assert _no_own_results(_lesson(app_env, uid)) == []  # PILOT's lesson is untouched
    other = app_env.client.get(f"/kurs/{OTHER_TOPIC}", headers=_auth(uid, "learner")).json
    assert [r["id"] for r in other["rules"] if r["video_seen"]] == [OTHER_RULE]


def test_step_ref_is_stored_canonical(app_env):
    uid = _learner(app_env)
    for ref in (f"kb:{RULE}", f"  /{RULE}", RULE):  # KbRef.parse trims these; all name the same rule
        assert _post(app_env, uid, "/kurs/step", {"kind": "rule", "ref": ref}).status_code == 204
    assert [(a.kind, a.ref) for a in _rows(uid)] == [("rule", RULE)]


def test_step_without_a_course_account_is_404(app_env):
    uid = app_env.new_id()  # a valid learner token, but no learners row
    r = _post(app_env, uid, "/kurs/step", {"kind": "rule", "ref": RULE})
    assert r.status_code == 404 and _rows(uid) == []


@pytest.mark.parametrize("body", [
    {"kind": "rule", "ref": RULE, "pad": "x" * 2_000_000},  # extra keys are ignored, even large ones
    {"kind": "rule", "ref": "a-" * 1_000_000 + "/regel/a"},
    {"kind": "rule", "ref": "/regel/a" * 250_000},
    {"kind": ["rule"] * 100_000, "ref": RULE},
])
def test_large_step_bodies_are_quick_and_write_at_most_the_one_row(app_env, body):
    uid = _learner(app_env)
    t = time.perf_counter()
    r = _post(app_env, uid, "/kurs/step", body)
    assert time.perf_counter() - t < 3
    if body.get("ref") == RULE and body["kind"] == "rule":
        assert r.status_code == 204 and [(a.kind, a.ref) for a in _rows(uid)] == [("rule", RULE)]
    else:
        assert r.status_code == 400 and _rows(uid) == []


def test_concurrent_duplicate_steps_store_one_row(app_env, monkeypatch):
    """8 posts at once. Each insert's transaction stays open 0.3 s, so they really overlap at the unique index."""
    uid = _learner(app_env)
    real = sql_attempt_repository.session_scope

    @contextmanager
    def slow_scope():
        with real() as s:
            yield s
            s.flush()
            time.sleep(0.3)  # the row is inserted but not committed: the others block on the index, then do nothing

    monkeypatch.setattr(sql_attempt_repository, "session_scope", slow_scope)
    app = app_env.client.application
    bodies = [{"kind": "video", "ref": RULE}] * 6 + [{"kind": "rule", "ref": RULE}] * 2
    barrier, out = threading.Barrier(len(bodies)), []

    def hit(body):
        client = app.test_client()
        barrier.wait()
        out.append(client.post("/kurs/step", json=body, headers=_auth(uid, "learner")).status_code)

    threads = [threading.Thread(target=hit, args=(b,)) for b in bodies]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    assert out == [204] * len(bodies)
    assert sorted((a.kind, a.ref) for a in _rows(uid)) == [("rule", RULE), ("video", RULE)]


# --- readers with step rows next to real answers ---------------------------------------------------------------------


def _at(uid: str, kind: str, ref: str, minutes_ago: float, part=None, result=None) -> None:
    result = result or ("done" if kind in ("video", "rule") else "wrong")
    with session_scope() as s:
        s.add(KursAttempt(learner_id=uid, kind=kind, ref=ref, part=part, result=result,
                          created_at=datetime.now(timezone.utc) - timedelta(minutes=minutes_ago)))


def test_continue_follows_the_newest_of_answers_and_steps(app_env):
    uid = _learner(app_env)
    h = _auth(uid, "learner")
    _at(uid, "svar", f"{OTHER_TOPIC}/oppgave/x", 30, part="a)")
    _at(uid, "video", RULE, 20)
    cont = app_env.client.get("/kurs/catalog", headers=h).json["continue"]
    assert cont == {"ref": PILOT, "title": "Andregradslikninger", "item_label": "Video: abc-formelen"}
    _at(uid, "svar", f"{OTHER_TOPIC}/oppgave/x", 10, part="a)")
    assert app_env.client.get("/kurs/catalog", headers=h).json["continue"]["ref"] == OTHER_TOPIC
    assert app_env.client.get("/kurs/progress", headers=h).json["continue"]["ref"] == OTHER_TOPIC
    _at(uid, "rule", RULE, 1)
    assert app_env.client.get("/kurs/1t", headers=h).json["continue"]["item_label"] == "Regel: abc-formelen"
    assert app_env.client.get("/kurs/1p", headers=h).json["continue"] is None  # a 1T step is not 1P's «Fortsett»


def test_a_new_step_in_an_old_topic_keeps_it_in_repeter(app_env):
    uid = _learner(app_env)
    h = _auth(uid, "learner")
    _at(uid, "svar", TASK, 60 * 24 * 9, part="a)", result="correct")  # practised 9 days ago: due for Repeter
    before = app_env.client.get("/kurs/1t", headers=h).json
    assert [r["ref"] for r in before["repeat"]] == [PILOT]
    for kind in ("video", "rule"):
        assert _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": RULE}).status_code == 204
    after = app_env.client.get("/kurs/1t", headers=h).json
    assert after["repeat"] == before["repeat"] and after["topics"] == before["topics"]
    assert after["progress"] == before["progress"] and after["chapters"] == before["chapters"]
    lesson = _lesson(app_env, uid)
    assert lesson["last_practised_at"] == before["repeat"][0]["last_practised_at"]


def test_recent_mixes_steps_and_answers_newest_first_and_caps_at_ten(app_env):
    uid = _learner(app_env)
    rules = [r["id"] for r in _lesson(app_env, uid)["rules"]]
    for i, rule in enumerate(rules):  # steps at 50, 48, 46, 44 minutes ago
        _at(uid, "rule", f"{PILOT}/regel/{rule}", 50 - 2 * i)
    for i in range(8):  # answers at 49, 47, …, 35 minutes ago
        _at(uid, "svar", TASK, 49 - 2 * i, part="a)")
    recent = app_env.client.get("/kurs/progress", headers=_auth(uid, "learner")).json["recent"]
    assert len(recent) == 10
    assert [r["at"] for r in recent] == sorted((r["at"] for r in recent), reverse=True)
    assert [r["kind"] for r in recent] == ["svar"] * 5 + ["rule", "svar", "rule", "svar", "rule"]
    assert {r["result"] for r in recent if r["kind"] == "rule"} == {"Leste regelen"}
    assert all(r["label"].startswith("Regel: ") for r in recent if r["kind"] == "rule")


def test_deleting_the_account_deletes_step_rows(app_env):
    uid = _learner(app_env)
    for kind in ("video", "rule"):
        assert _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": RULE}).status_code == 204
    assert len(_rows(uid)) == 2
    assert app_env.client.delete("/kurs/me", headers=_auth(uid, "learner")).status_code == 200
    assert _rows(uid) == []


# --- the answer rate limit -------------------------------------------------------------------------------------------


def test_answer_rate_limit_counts_self_ratings(app_env):
    uid = _learner(app_env)
    with session_scope() as s:
        s.add_all([KursAttempt(learner_id=uid, kind="self", ref=TASK, part="a)", result="delvis") for _ in range(20)])
    answer = {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]}
    assert _post(app_env, uid, "/kurs/answer", answer).status_code == 429
    assert _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"}).status_code == 429
    assert _post(app_env, uid, "/kurs/step", {"kind": "rule", "ref": RULE}).status_code == 204


def test_steps_dont_fill_the_answer_bucket(app_env):
    uid = _learner(app_env)
    rules = [r["id"] for r in _lesson(app_env, uid)["rules"]]
    for rule in rules:
        for kind in ("video", "rule"):
            _post(app_env, uid, "/kurs/step", {"kind": kind, "ref": f"{PILOT}/regel/{rule}"})
    for _ in range(5):  # repeats write nothing
        _post(app_env, uid, "/kurs/step", {"kind": "rule", "ref": RULE})
    with session_scope() as s:
        s.add_all([KursAttempt(learner_id=uid, kind="self", ref=TASK, part="a)", result="delvis") for _ in range(19)])
    assert _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"}).status_code == 204
    assert _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"}).status_code == 429
