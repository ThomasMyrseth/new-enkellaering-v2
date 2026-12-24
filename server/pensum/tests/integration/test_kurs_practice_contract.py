"""Stream E (course practice) against the LOCAL Supabase: no answer leak in any 1T lesson, auth on every practice
route, solution gating per learner and part, the rate limit, and the JSON shapes the frontend reads.

The shapes in SCHEMAS mirror enkellaering_ui/types/kurs.ts (and ExamSource in types/pensum.ts). When a type there
changes, change it here in the same change. Extra keys in the JSON are allowed (the contract says the frontend
ignores them); missing keys, wrong types, wrong nesting and enum values outside the TS union are not.
"""

from __future__ import annotations

import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from flask import Flask
from sqlalchemy import select

from db import session as db_session
from db.models import KursAttempt, Learner
from db.session import session_scope
from pensum import container
from pensum.tests.integration.test_kurs_practice_routes import PILOT, TASK, _learner, _post, _rows, app_env  # noqa: F401
from pensum.tests.integration.test_kurs_routes import (  # noqa: F401  (env is a fixture)
    _auth,
    _email,
    _family,
    _linked_learner,
    _signup,
    _teacher,
    env,
)
from server_routes import config, kurs
from server_routes.kurs_practice import kurs_practice_bp

KB = container.curriculum()
TOPICS_1T = [f"1t/{c.id}/{t.id}" for c in KB.subject("1t").chapters for t in c.topics]
TWO_PART = f"{PILOT}/oppgave/oving-2"  # a) løsninger 1/2; -2, b) tall 0


def _strings(obj) -> list[str]:
    """Every string in a parsed JSON value. Compare secrets with these, not with the raw body: jsonify escapes
    non-ASCII and backslashes, so «±», «ø» or «\\frac» in a secret would never match the raw text."""
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        return [s for k, v in obj.items() for s in [k, *_strings(v)]]
    if isinstance(obj, list):
        return [s for v in obj for s in _strings(v)]
    return []


# --- 1. no answer leak, every 1T topic ------------------------------------------------------------------------------

LESSON_KEYS = {"topic_ref", "subject_id", "subject_name", "chapter_id", "chapter_title", "topic_id", "title", "intro_md",
               "rules_md", "key_points_md", "mastery", "last_practised_at", "rules", "videos", "mc", "tasks", "now"}
RULE_KEYS = {"id", "label", "video_url", "youtube_id", "start_s", "video_seen", "rule_read"}
VIDEO_KEYS = {"rule_id", "label", "url", "youtube_id", "start_s"}
# A fresh learner: no correct_option / explanation_md (MC) or solution_md (part); those need the learner's own rows.
MC_KEYS = {"id", "ref", "rule_ids", "stem_md", "options", "answers"}
TASK_KEYS = {"id", "ref", "title", "kind", "level", "source", "rule_ids", "parts"}
PART_KEYS = {"label", "prompt_md", "hint_md", "answers", "checkable", "answer_kind", "answer_count", "digital_tool",
             "results", "rating"}
ANSWER_KEYS = {"kind", "count", "form", "label"}


def test_1t_has_24_topics_all_with_svar_and_flervalg():
    assert len(TOPICS_1T) == 24
    for ref in TOPICS_1T:
        _, _, t = KB.topic(*ref.split("/"))
        assert t.mc_questions, ref
        assert any(p.answers for k in t.tasks for p in k.parts), ref


@pytest.mark.parametrize("ref", TOPICS_1T)
def test_lesson_never_leaks_answers(app_env, ref):
    uid = _learner(app_env)
    r = app_env.client.get(f"/kurs/{ref}", headers=_auth(uid, "learner"))
    assert r.status_code == 200
    lesson = r.json
    # A whitelist per object: a new key (correct, value, tolerance, solution_md, explanation_md…) fails here.
    assert set(lesson) == LESSON_KEYS
    assert all(set(x) == RULE_KEYS for x in lesson["rules"]) and all(set(x) == VIDEO_KEYS for x in lesson["videos"])
    for q in lesson["mc"]:
        assert set(q) == MC_KEYS and len(q["options"]) == 4
        assert all(set(o) == {"text_md"} for o in q["options"])
    for k in lesson["tasks"]:
        assert set(k) == TASK_KEYS
        for p in k["parts"]:
            assert set(p) == PART_KEYS and all(set(a) <= ANSWER_KEYS for a in p["answers"])

    _, _, t = KB.topic(*ref.split("/"))
    public = "\n".join(
        [t.title, t.intro_md, t.rules_md, t.key_points_md]
        + [x for k in t.tasks for p in k.parts for x in (p.prompt_md, p.hint_md)]
        + [x for q in t.mc_questions for x in (q.stem_md, *(o.text_md for o in q.options))]
    )
    secret_values = (
        [p.solution_md for k in t.tasks for p in k.parts]
        + [o.explanation_md for q in t.mc_questions for o in q.options]
        + [a.value for k in t.tasks for p in k.parts for a in p.answers if len(a.value) > 2]
        + [a.tolerance for k in t.tasks for p in k.parts for a in p.answers if a.tolerance and len(a.tolerance) > 2]
    )
    sent = "\n".join(_strings(lesson))
    # A secret may appear only where the KB itself shows it publicly (a prompt that says «vis at x = 3»).
    leaked = [s for s in secret_values if s.strip() and s in sent and s not in public]
    assert leaked == []
    for marker in ("[x]", "[ ]", "##### Svar", "## Flervalg", "##### Løsning"):
        assert marker not in sent


def test_correct_option_is_not_always_in_the_same_place(app_env):
    """The lesson sends options in KB order and the UI shows them in that order, so the position must not give the
    answer away. In the 1T KB every one of the 150 correct options is written first."""
    uid = _learner(app_env)
    positions = []
    for ref in TOPICS_1T:
        lesson = app_env.client.get(f"/kurs/{ref}", headers=_auth(uid, "learner")).json
        _, _, t = KB.topic(*ref.split("/"))
        right = {q.id: next(o.text_md for o in q.options if o.correct) for q in t.mc_questions}
        positions += [[o["text_md"] for o in q["options"]].index(right[q["id"]]) for q in lesson["mc"]]
    assert len(positions) >= 100
    most_common = max(positions.count(i) for i in range(4))
    assert most_common <= 0.5 * len(positions), f"{most_common} of {len(positions)} correct options at one index"


# --- solution gating: this learner, this part ------------------------------------------------------------------------


def test_solution_unlock_counts_only_this_learners_tries_on_this_part(app_env):
    a, b = _learner(app_env), _learner(app_env)
    wrong = {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 4"]}
    for _ in range(3):
        _post(app_env, a, "/kurs/answer", wrong)
    assert _post(app_env, a, "/kurs/answer", wrong).json["solution_md"]

    _post(app_env, b, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "no"})  # not a try
    _post(app_env, b, "/kurs/answer", {"ref": TWO_PART, "part": "b)", "kind": "svar", "answer": ["7"]})  # other task
    _post(app_env, b, "/kurs/answer", {"ref": f"{PILOT}/flervalg/{KB.topic(*PILOT.split('/'))[2].mc_questions[0].id}",
                                       "part": None, "kind": "mc", "answer": "1"})  # mc, another ref
    r = _post(app_env, b, "/kurs/answer", wrong)
    assert r.json["status"] == "wrong" and r.json["attempts"] == 1 and "solution_md" not in r.json
    r = _post(app_env, b, "/kurs/answer", wrong)
    assert r.json["attempts"] == 2 and r.json["solution_md"]


def test_wrong_tries_on_one_part_do_not_unlock_another(app_env):
    uid = _learner(app_env)
    for _ in range(2):
        _post(app_env, uid, "/kurs/answer", {"ref": TWO_PART, "part": "a)", "kind": "svar", "answer": ["1; 1"]})
    r = _post(app_env, uid, "/kurs/answer", {"ref": TWO_PART, "part": "b)", "kind": "svar", "answer": ["7"]})
    assert r.json["status"] == "wrong" and r.json["attempts"] == 1 and "solution_md" not in r.json


def test_unchecked_first_try_counts_toward_the_second_try(app_env):
    uid = _learner(app_env)
    r = _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["hei"]})
    assert r.json["status"] == "unchecked" and r.json["solution_md"]
    r = _post(app_env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 4"]})
    assert r.json["status"] == "wrong" and r.json["attempts"] == 2 and r.json["solution_md"]


# --- 2. authorization ------------------------------------------------------------------------------------------------

ROUTES = [
    ("get", "/kurs/catalog", None),
    ("get", "/kurs/1t", None),
    ("get", f"/kurs/{PILOT}", None),
    ("get", "/kurs/progress", None),
    ("post", "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]}),
    ("post", "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "ok"}),
    ("post", "/kurs/step", {"kind": "rule", "ref": f"{PILOT}/regel/abc-formelen"}),
]


def _jwt(payload: dict, key: str) -> dict:
    return {"Authorization": f"Bearer {jwt.encode(payload, key, algorithm='HS256')}"}


def _bad_headers(env, uid: str) -> dict[str, tuple[dict, int]]:
    now = datetime.now(timezone.utc)
    claims = {"user_id": uid, "kind": "learner", "iat": now, "exp": now + timedelta(hours=1)}
    family, teacher = _family(env), _teacher(env)
    return {
        "no token": ({}, 401),
        "not bearer": ({"Authorization": f"Token {config.generate_token(uid, kind='learner')}"}, 401),
        "forged key": (_jwt(claims, key="not-the-secret"), 401),
        "alg none": ({"Authorization": f"Bearer {jwt.encode(claims, None, algorithm='none')}"}, 401),
        "expired": (_jwt({**claims, "exp": now - timedelta(seconds=5)}, key=config.SECRET_KEY), 401),
        "parent token": (_auth(family), 403),
        "teacher token": (_auth(teacher), 403),
        "learner uid, no kind": (_auth(uid), 403),
    }


@pytest.mark.parametrize("method, path, body", ROUTES, ids=[f"{m} {p.split('/')[-1]}" for m, p, _ in ROUTES])
def test_every_practice_route_refuses_non_learner_tokens(app_env, method, path, body):
    uid = _learner(app_env)
    for name, (headers, status) in _bad_headers(app_env, uid).items():
        r = getattr(app_env.client, method)(path, json=body, headers=headers)
        assert r.status_code == status, name
        assert set(r.json) == {"error"}, name  # no practice data in the refusal
    assert _rows(uid) == []
    ok = getattr(app_env.client, method)(path, json=body, headers=_auth(uid, "learner"))
    assert ok.status_code in (200, 204)


@pytest.mark.parametrize("method, path, body", ROUTES, ids=[f"{m} {p.split('/')[-1]}" for m, p, _ in ROUTES])
def test_learner_token_without_course_account_is_404(app_env, method, path, body):
    uid = app_env.new_id()  # a valid learner token, but no learners row (deleted account)
    r = getattr(app_env.client, method)(path, json=body, headers=_auth(uid, "learner"))
    assert r.status_code == 404


def test_pending_parent_reads_everything_but_cannot_post(app_env):
    uid = _learner(app_env, status="pending_parent")
    h = _auth(uid, "learner")
    for method, path, body in ROUTES:
        r = getattr(app_env.client, method)(path, json=body, headers=h)
        if method == "get":
            assert r.status_code == 200, path
        else:
            assert (r.status_code, r.json) == (403, {"error": "pending_parent", "code": "pending_parent"}), path
    q = KB.topic(*PILOT.split("/"))[2].mc_questions[0]
    r = _post(app_env, uid, "/kurs/answer", {"ref": f"{PILOT}/flervalg/{q.id}", "part": None, "kind": "mc", "answer": "0"})
    assert r.status_code == 403 and r.json["error"] == "pending_parent"
    assert _rows(uid) == []


@pytest.mark.parametrize("practice_first", [False, True])
def test_static_kurs_routes_beat_the_practice_converters(env, practice_first):
    """/kurs/me, /kurs/token/<t>, /kurs/children and /kurs/learner/<id>/progress (3 segments, like a lesson) must reach
    kurs.py whatever the blueprint order."""
    app = Flask(__name__)
    db_session.init_app(app)
    for bp in ([kurs_practice_bp, kurs.kurs_bp] if practice_first else [kurs.kurs_bp, kurs_practice_bp]):
        app.register_blueprint(bp)
    client = app.test_client()
    learner = _learner(env)
    family, teacher = _family(env), _teacher(env)
    me = client.get("/kurs/me", headers=_auth(learner, "learner"))
    assert me.status_code == 200 and me.json["user_id"] == learner
    t = client.get(f"/kurs/token/{secrets.token_urlsafe(32)}")  # no auth: a practice route would say 401
    assert (t.status_code, t.json) == (404, {"valid": False})
    assert client.get("/kurs/children", headers=_auth(family)).json == {"children": []}
    # The lesson route would answer a teacher token with 403 Forbidden; kurs.py's tutor route says 404 «Fant ikke eleven».
    r = client.get(f"/kurs/learner/{learner}/progress", headers=_auth(teacher))
    assert (r.status_code, r.json) == (404, {"error": "Fant ikke eleven."})
    # …and a learner token with 403 (token_required), where the lesson route would say 404 «Fant ikke temaet».
    r = client.get(f"/kurs/learner/{learner}/progress", headers=_auth(learner, "learner"))
    assert (r.status_code, r.json) == (403, {"error": "Forbidden"})


# --- 3. rate limit -------------------------------------------------------------------------------------------------


def _recent_rows(uid: str) -> int:
    since = datetime.now(timezone.utc) - timedelta(seconds=55)
    with session_scope() as s:
        return len(list(s.scalars(select(KursAttempt.id).where(KursAttempt.learner_id == uid, KursAttempt.created_at >= since))))


def test_rate_limit_20_sequential_rows_then_429_and_nothing_written(app_env):
    uid, other = _learner(app_env), _learner(app_env)
    old = datetime.now(timezone.utc) - timedelta(seconds=90)
    with session_scope() as s:  # another learner's rows and my rows older than a minute don't count
        s.add_all([KursAttempt(learner_id=other, kind="svar", ref=TASK, part="a)", result="wrong") for _ in range(25)])
        s.add_all([KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result="wrong", created_at=old) for _ in range(25)])
    answer = {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 4"]}
    rating = {"ref": TASK, "part": "a)", "rating": "ok"}
    for i in range(20):  # answers and self-ratings share the cap
        r = _post(app_env, uid, "/kurs/answer", answer) if i % 2 else _post(app_env, uid, "/kurs/self-rating", rating)
        assert r.status_code in (200, 204), (i, r.status_code)
    q = KB.topic(*PILOT.split("/"))[2].mc_questions[0]
    refused = [
        _post(app_env, uid, "/kurs/answer", answer),
        _post(app_env, uid, "/kurs/self-rating", rating),
        _post(app_env, uid, "/kurs/answer", {"ref": f"{PILOT}/flervalg/{q.id}", "part": None, "kind": "mc", "answer": "0"}),
    ]
    want = {"error": "Du har sjekket mange svar på kort tid. Vent et minutt og prøv igjen.", "code": "rate_limited"}
    assert [(r.status_code, r.json) for r in refused] == [(429, want)] * 3
    assert _recent_rows(uid) == 20 and len(_rows(uid)) == 45


# --- 4./5. grading through the route: mastery from SQL order, self-ratings ---------------------------------------


def test_mastery_uses_the_newest_ten_checked_rows_from_sql(app_env):
    uid = _learner(app_env)
    base = datetime.now(timezone.utc) - timedelta(hours=1)
    rows = (["wrong"] * 5 + ["correct"] * 10)  # oldest first; newest 10 checked are all correct
    with session_scope() as s:
        for i, result in enumerate(rows):
            s.add(KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result=result, created_at=base + timedelta(seconds=i)))
        for i in range(3):  # newest: unchecked and self-ratings stay out of mastery
            s.add(KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result="unchecked", created_at=base + timedelta(minutes=5, seconds=i)))
            s.add(KursAttempt(learner_id=uid, kind="self", ref=TASK, part="a)", result="ikke", created_at=base + timedelta(minutes=6, seconds=i)))
    h = _auth(uid, "learner")
    assert app_env.client.get(f"/kurs/{PILOT}", headers=h).json["mastery"] == 100  # oldest-first order would give 50
    course = app_env.client.get("/kurs/1t", headers=h).json
    topic = course["topics"][PILOT]
    assert topic["mastery"] == 100
    assert datetime.fromisoformat(topic["last_practised_at"]) == base + timedelta(minutes=6, seconds=2)  # a self-rating
    brief = next(t for c in course["chapters"] for t in c["topics"] if t["ref"] == PILOT)
    assert brief["attempts"] == 18 and brief["correct_share"] == round(10 / 15, 2)


def test_repeter_old_or_weak_topics(app_env):
    uid = _learner(app_env)
    now = datetime.now(timezone.utc)
    other = "1t/likninger-og-ulikheter/likningssystemer"
    with session_scope() as s:
        s.add(KursAttempt(learner_id=uid, kind="svar", ref=TASK, part="a)", result="correct", created_at=now - timedelta(days=8)))
        s.add(KursAttempt(learner_id=uid, kind="mc", ref=f"{other}/flervalg/x", result="correct", created_at=now - timedelta(days=6)))
    repeat = app_env.client.get("/kurs/1t", headers=_auth(uid, "learner")).json["repeat"]
    assert [r["ref"] for r in repeat] == [PILOT]  # 8 days at 100 %: old; 6 days at 100 %: not


@pytest.mark.parametrize("rating, stored", [("ok", "fikk-det-til"), ("partly", "delvis"), ("no", "ikke")])
def test_self_rating_route_maps_ratings(app_env, rating, stored):
    uid = _learner(app_env)
    r = _post(app_env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": rating})
    assert r.status_code == 204 and r.get_data() == b""
    assert [(a.kind, a.part, a.result, a.answer) for a in _rows(uid)] == [("self", "a)", stored, None)]


@pytest.mark.parametrize("body, status", [
    ({"ref": TASK, "part": "a)", "rating": "super"}, 400),
    ({"ref": TASK, "part": "a)", "rating": "OK"}, 400),
    ({"ref": TASK, "part": "a)"}, 400),
    ({"part": "a)", "rating": "ok"}, 400),
    (["ok"], 400),
    ({"ref": TASK, "part": "q)", "rating": "ok"}, 404),
    ({"ref": f"{PILOT}/oppgave/finnes-ikke", "part": "a)", "rating": "ok"}, 404),
])
def test_bad_self_rating_writes_nothing(app_env, body, status):
    uid = _learner(app_env)
    r = _post(app_env, uid, "/kurs/self-rating", body)
    assert r.status_code == status and "error" in r.json
    assert _rows(uid) == []


# --- 6. contract: real JSON vs enkellaering_ui/types/kurs.ts ---------------------------------------------------------

NUM, STR, BOOL, NULL = "number", "string", "boolean", "null"


class Opt:
    """An optional key (`key?:` in TS)."""

    def __init__(self, t):
        self.t = t


def Lit(*values):  # a TS string-literal union
    return frozenset(values)


def Rec(t):  # Record<string, T>
    return ("record", t)


EXAM_SOURCE = {"exam": STR, "date": STR, "part": STR, "task": STR, "points": (STR, NULL), "pdf_url": STR,
               "pdf_page": NUM, "solution_url": STR}  # types/pensum.ts ExamSource
CONTINUE = {"ref": STR, "title": STR, "item_label": (STR, NULL)}
REPEAT = {"ref": STR, "title": STR, "mastery": NUM, "last_practised_at": STR, "correct_last": NUM, "checked_last": NUM}
SUBJECT = {"id": STR, "progress": NUM, "topics_started": NUM, "topics_total": NUM}
ACCOUNT_KIND = Lit("learner", "student_parent", "teacher")
SCHEMAS = {
    "KursCatalog": {"subjects": [SUBJECT], "continue": (CONTINUE, NULL)},
    "KursCourse": {"subject_id": STR, "progress": NUM, "continue": (CONTINUE, NULL),
                   "topics": Rec({"mastery": (NUM, NULL), "last_practised_at": (STR, NULL)}), "repeat": [REPEAT]},
    "KursLesson": {
        "topic_ref": STR, "mastery": (NUM, NULL), "now": STR,
        "rules": [{"id": STR, "label": STR, "video_seen": BOOL, "rule_read": BOOL}],
        "videos": [{"rule_id": STR, "label": STR, "youtube_id": STR, "start_s": NUM}],
        "mc": [{"id": STR, "ref": STR, "rule_ids": [STR], "stem_md": STR, "options": [{"text_md": STR}],
                "answers": [{"status": Lit("correct", "wrong"), "at": STR, "picked": Opt(NUM)}],
                "correct_option": Opt(NUM), "explanation_md": Opt(STR)}],
        "tasks": [{
            "id": STR, "ref": STR, "title": STR, "kind": Lit("eksamen", "oving"),
            "level": (Lit("lett", "middels", "vanskelig"), NULL), "source": (EXAM_SOURCE, NULL), "rule_ids": [STR],
            "parts": [{"label": STR, "prompt_md": STR, "hint_md": STR, "digital_tool": Opt(BOOL), "answers": [{
                "kind": Lit("tall", "uttrykk", "løsninger", "tekst"), "count": Opt(NUM),
                "form": Opt(Lit("faktorisert")), "label": Opt((STR, NULL))}],
                "results": [{"status": Lit("correct", "wrong", "unchecked"), "at": STR, "answer": [STR]}],
                "rating": ({"value": Lit("fikk-det-til", "delvis", "ikke"), "at": STR}, NULL), "solution_md": Opt(STR)}],
        }],
    },
    "AnswerResult": {"status": Lit("correct", "wrong", "unchecked"), "feedback": STR, "explanation_md": Opt(STR),
                     "correct_option": Opt(NUM), "solution_md": Opt(STR)},
    "KursProgress": {"subjects": [SUBJECT], "repeat": [REPEAT], "continue": (CONTINUE, NULL), "recent": [{
        "at": STR, "kind": Lit("mc", "svar", "self", "video", "rule"), "ref": STR, "title": STR, "label": STR, "result": STR}]},
    "LoginResponse": {"message": Opt(STR), "user_id": STR, "token": Opt(STR), "kinds": Opt([ACCOUNT_KIND]),
                      "kurs_token": Opt(STR)},
    "SignupResponse": {"user_id": STR, "token": STR, "status": Lit("active", "pending_parent"), "kinds": [ACCOUNT_KIND]},
    "LearnerProfile": {
        "user_id": STR, "created_at": STR, "firstname_student": STR, "lastname_student": STR, "email_student": STR,
        "phone_student": (STR, NULL), "birth_year": NUM, "school_year": STR, "subjects": [STR], "self_managed": BOOL,
        "firstname_parent": (STR, NULL), "lastname_parent": (STR, NULL), "email_parent": (STR, NULL),
        "phone_parent": (STR, NULL), "status": Lit("active", "pending_parent"), "linked": BOOL,
        "marketing_consent_at": (STR, NULL)},
    "TokenInfo": {"purpose": Lit("parent_consent", "parent_link", "parent_info"), "first_name": (STR, NULL), "valid": BOOL},
    "ChildrenResponse": {"children": [{"learner_id": STR, "firstname_student": STR, "last_active_at": (STR, NULL),
                                       "sessions_7d": NUM, "subjects": [{"id": STR, "progress": NUM}],
                                       "needs_review": [REPEAT]}]},
}


def mismatches(value, t, path="$") -> list[str]:
    if isinstance(t, Opt):
        t = t.t
    if isinstance(t, tuple) and t and t[0] == "record":
        if not isinstance(value, dict):
            return [f"{path}: want object, got {type(value).__name__}"]
        return [m for k, v in value.items() for m in mismatches(v, t[1], f"{path}[{k!r}]")]
    if isinstance(t, tuple):  # union
        options = [mismatches(value, x, path) for x in t]
        return [] if any(not o for o in options) else min(options, key=len)
    if t == NULL:
        return [] if value is None else [f"{path}: want null, got {value!r}"[:200]]
    if t == STR:
        return [] if isinstance(value, str) else [f"{path}: want string, got {value!r}"[:200]]
    if t == NUM:
        return [] if isinstance(value, (int, float)) and not isinstance(value, bool) else [f"{path}: want number, got {value!r}"[:200]]
    if t == BOOL:
        return [] if isinstance(value, bool) else [f"{path}: want boolean, got {value!r}"[:200]]
    if isinstance(t, frozenset):
        return [] if value in t else [f"{path}: {value!r} not in {sorted(t)}"]
    if isinstance(t, list):
        if not isinstance(value, list):
            return [f"{path}: want array, got {type(value).__name__}"]
        return [m for i, v in enumerate(value) for m in mismatches(v, t[0], f"{path}[{i}]")]
    if isinstance(t, dict):
        if not isinstance(value, dict):
            return [f"{path}: want object, got {type(value).__name__}"]
        out = []
        for k, sub in t.items():
            if k not in value:
                if not isinstance(sub, Opt):
                    out.append(f"{path}.{k}: missing")
            else:
                out += mismatches(value[k], sub, f"{path}.{k}")
        return out
    raise AssertionError(f"bad schema {t!r}")


def test_validator_catches_each_kind_of_mismatch():
    s = {"a": STR, "b": (NUM, NULL), "c": Lit("x"), "d": [{"e": BOOL}], "f": Opt(NUM), "g": Rec(NUM)}
    assert mismatches({"a": "", "b": None, "c": "x", "d": [{"e": True}], "g": {"k": 1}}, s) == []
    bad = mismatches({"b": "1", "c": "y", "d": {"e": True}, "f": True, "g": {"k": "1"}}, s)
    assert len(bad) == 6 and any(".a: missing" in m for m in bad)


def _seed_practice(env, uid: str) -> None:
    """One of each kind (steps too), so continue, repeat, recent, mastery and the answer results are all non-empty."""
    q = KB.topic(*PILOT.split("/"))[2].mc_questions[0]
    for answer in ("0", "1"):
        _post(env, uid, "/kurs/answer", {"ref": f"{PILOT}/flervalg/{q.id}", "part": None, "kind": "mc", "answer": answer})
    for answer in (["2; 4"], ["2; 4"], ["hei"]):
        _post(env, uid, "/kurs/answer", {"ref": TASK, "part": "a)", "kind": "svar", "answer": answer})
    _post(env, uid, "/kurs/self-rating", {"ref": TASK, "part": "a)", "rating": "partly"})
    for kind in ("video", "rule"):
        _post(env, uid, "/kurs/step", {"kind": kind, "ref": f"{PILOT}/regel/abc-formelen"})
    with session_scope() as s:  # an old topic with only an unchecked try: Repeter, with no mastery yet
        s.add(KursAttempt(learner_id=uid, kind="svar", ref="1t/algebra/bevis/oppgave/x", part="a)", result="unchecked",
                          created_at=datetime.now(timezone.utc) - timedelta(days=9)))


def _practice_bodies(env, uid: str) -> list[tuple[str, str, object]]:
    h = _auth(uid, "learner")
    q = KB.topic(*PILOT.split("/"))[2].mc_questions[0]
    out = [("KursCatalog", "GET /kurs/catalog", env.client.get("/kurs/catalog", headers=h).json),
           ("KursCourse", "GET /kurs/1t", env.client.get("/kurs/1t", headers=h).json),
           ("KursProgress", "GET /kurs/progress", env.client.get("/kurs/progress", headers=h).json)]
    out += [("KursLesson", f"GET /kurs/{ref}", env.client.get(f"/kurs/{ref}", headers=h).json) for ref in TOPICS_1T]
    for label, body in [
        ("mc", {"ref": f"{PILOT}/flervalg/{q.id}", "part": None, "kind": "mc", "answer": "2"}),
        ("svar wrong", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["1; 1"]}),
        ("svar correct", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["2; 3"]}),
        ("svar unchecked", {"ref": TASK, "part": "a)", "kind": "svar", "answer": ["?"]}),
    ]:
        out.append(("AnswerResult", f"POST /kurs/answer ({label})", _post(env, uid, "/kurs/answer", body).json))
    return out


def test_practice_json_matches_the_frontend_types(app_env):
    uid = _learner(app_env)
    _seed_practice(app_env, uid)
    problems = [f"{route}: {m}" for name, route, body in _practice_bodies(app_env, uid) for m in mismatches(body, SCHEMAS[name])]
    assert problems == []


def test_account_json_matches_the_frontend_types(env):
    out = []
    uid = env.new_id()
    r = _signup(env, uid, 16)
    assert r.status_code == 201
    out.append(("SignupResponse", "POST /kurs/signup", r.json))
    out.append(("LoginResponse", "POST /login (learner)", env.client.post("/login", json={"id_token": f"{uid}|{_email(uid)}"}).json))
    out.append(("LearnerProfile", "GET /kurs/me", env.client.get("/kurs/me", headers=_auth(uid, "learner")).json))
    out.append(("LearnerProfile", "PATCH /kurs/me", env.client.patch("/kurs/me", json={"school_year": "Vg2"}, headers=_auth(uid, "learner")).json))
    out.append(("TokenInfo", "GET /kurs/token/<t>", env.client.get(f"/kurs/token/{env.sent[-1]['raw']}").json))
    family = _family(env)
    out.append(("LoginResponse", "POST /login (parent)", env.client.post("/login", json={"id_token": f"x-{uid}|{_email(family)}|verified"}).json))
    _linked_learner(env, family)
    out.append(("ChildrenResponse", "GET /kurs/children", env.client.get("/kurs/children", headers=_auth(family)).json))
    problems = [f"{route}: {m}" for name, route, body in out for m in mismatches(body, SCHEMAS[name])]
    assert problems == []


def test_login_kinds_and_kurs_token(env):
    family = _family(env)
    uid = env.new_id()
    with session_scope() as s:  # the parent's own Firebase uid also has a course account
        s.add(Learner(user_id=uid, firstname_student="Kari", lastname_student="Test", email_student=_email(family),
                      birth_year=1980, school_year="Vg3", subjects=["1t"], marketing_consent=True, status="active"))
    body = env.client.post("/login", json={"id_token": f"{uid}|{_email(family)}|verified"}).json
    assert body["kinds"] == ["student_parent", "learner"]
    assert jwt.decode(body["kurs_token"], config.SECRET_KEY, algorithms=["HS256"])["kind"] == "learner"
    assert "kind" not in jwt.decode(body["token"], config.SECRET_KEY, algorithms=["HS256"])


@pytest.mark.parametrize("school_year", ["7. trinn", "10. trinn", "Vg1", "Ferdig med vgs / privatist"])
def test_every_frontend_school_year_is_accepted(env, school_year):
    """SCHOOL_YEARS in enkellaering_ui/lib/kurs.ts: the signup form offers exactly these."""
    uid = env.new_id()
    r = _signup(env, uid, 16, school_year=school_year)
    assert r.status_code == 201, r.json
    r = env.client.patch("/kurs/me", json={"school_year": school_year}, headers=_auth(uid, "learner"))
    assert r.status_code == 200 and r.json["school_year"] == school_year


def test_signup_body_fields_are_read(env):
    """contact_consent must be true; consent_text_version is stored (max 40)."""
    uid = env.new_id()
    r = _signup(env, uid, 16, contact_consent=False)
    assert r.status_code == 400 and r.json["field"] == "contact_consent"
    r = _signup(env, uid, 16, consent_text_version="x" * 41)
    assert r.status_code == 400 and r.json["field"] == "consent_text_version"
    assert _signup(env, uid, 16, consent_text_version="2026-12-23").status_code == 201
    with session_scope() as s:
        assert s.get(Learner, uid).consent_text_version == "2026-12-23"
