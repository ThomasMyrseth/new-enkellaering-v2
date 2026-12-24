"""Practice context (/kurs): grading, mastery and the use cases, with in-memory fakes for the ports.

The pilot topic (1T andregradslikninger) is read from the real KB; label, video and multi-line cases use a small
KB built in tmp_path, so content edits elsewhere can't change them.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from dataclasses import replace as dataclass_replace
from datetime import datetime, timedelta, timezone

import pytest

from pensum.container import KB_ROOT
from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.practice.application.ports import Attempt
from pensum.practice.application.use_cases import (
    BadRequest,
    NotFound,
    PendingParent,
    PracticeService,
    RateLimited,
)
from pensum.practice.domain.answer_check import AnswerSpec
from pensum.practice.domain.grading import (
    DECIMAL_OK,
    EXACT_WANTED,
    grade_line,
    grade_part,
    mastery,
    needs_repeat,
    normalize,
)
from pensum.tests.kb_builder import valid_files, write

NOW = datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)
PILOT = "1t/likninger-og-ulikheter/andregradslikninger"
LEARNER = "learner-1"
PRACTICE = ("mc", "svar", "self")


# --- fakes -----------------------------------------------------------------------------------------------------------


@dataclass
class FakeClock:
    t: datetime = NOW

    def now(self) -> datetime:
        return self.t


@dataclass
class FakeAttempts:
    clock: FakeClock
    rows: list[tuple[str, Attempt, str | None]] = field(default_factory=list)  # (learner, attempt, answer)

    def add(self, learner_id, kind, ref, part, answer, result):
        self.rows.append((learner_id, Attempt(kind, ref, part, result, self.clock.now(), answer), answer))

    def add_step(self, learner_id, kind, ref):  # like ON CONFLICT DO NOTHING on uq_kurs_attempts_step
        if not any(lid == learner_id and a.kind == kind and a.ref == ref for lid, a, _ in self.rows):
            self.add(learner_id, kind, ref, None, None, "done")

    def count_since(self, learner_id, since):
        return sum(1 for lid, a, _ in self.rows if lid == learner_id and a.kind in PRACTICE and a.created_at >= since)

    def count_on_item(self, learner_id, ref, part):
        return sum(
            1 for lid, a, _ in self.rows if lid == learner_id and a.kind in ("mc", "svar") and a.ref == ref and a.part == part
        )

    def _rows(self, learner_id, kinds):
        mine = [(i, a) for i, (lid, a, _) in enumerate(self.rows) if lid == learner_id and a.kind in kinds]
        return [a for _, a in sorted(mine, key=lambda x: (x[1].created_at, x[0]), reverse=True)]

    def history(self, learner_id):
        return self._rows(learner_id, PRACTICE)

    def steps(self, learner_id):
        return self._rows(learner_id, ("video", "rule"))


@dataclass
class FakeLearners:
    statuses: dict[str, str]

    def status_of(self, learner_id):
        return self.statuses.get(learner_id)


@pytest.fixture(scope="module")
def pilot_kb() -> CurriculumQueries:
    return CurriculumQueries(FileKnowledgeBase(KB_ROOT))


def _service(kb: CurriculumQueries, status: str = "active", per_minute: int = 20):
    clock = FakeClock()
    attempts = FakeAttempts(clock)
    svc = PracticeService(kb, attempts, FakeLearners({LEARNER: status}), clock, answers_per_minute=per_minute)
    return svc, attempts, clock


@pytest.fixture
def pilot(pilot_kb):
    return _service(pilot_kb)


# A small KB: oving-1 a) gets the Svar lines under test, plus a video with a start second.
VIDEO = "https://www.youtube.com/watch?v=AbC_-fGhIjK&t=79s"
LOSNING = "##### Løsning\n$x^2 + C$\n"


def _built_kb(tmp_path, svar: str, prompt: str | None = None) -> CurriculumQueries:
    files = valid_files()
    t = "fag/integrasjon/bestemt-integral.md"
    files[t] = files[t].replace("rekkefølge: 1\n", f"rekkefølge: 1\nvideo-regel: {VIDEO}\n", 1)
    files[t] = files[t].replace(LOSNING, LOSNING + "\n##### Svar\n" + svar + "\n", 1)
    if prompt:
        files[t] = files[t].replace("Finn $\\int 2x\\,dx$.", prompt, 1)
    return CurriculumQueries(FileKnowledgeBase(write(tmp_path, files)))


BUILT_TASK = "fag/integrasjon/bestemt-integral/oppgave/oving-1"


# --- domain: normalize, grade_line, grade_part, mastery -------------------------------------------------------------


@pytest.mark.parametrize(
    "raw, kind, want",
    [
        ("250 kr", "tall", "250"),
        ("12 %", "tall", "12"),
        ("2,5 cm", "tall", "2,5"),
        ("3m", "tall", "3"),
        ("55°", "tall", "55"),
        ("X^2", "uttrykk", "x^2"),
        ("2 m", "uttrykk", "2 m"),  # units are stripped from tall only
        ("L = {-2, 4}", "løsninger", "L = {-2, 4}"),  # løsninger keeps its capital L
    ],
)
def test_normalize(raw, kind, want):
    assert normalize(raw, kind) == want


def test_unit_and_capitals_now_check():
    assert grade_line("250 kr", AnswerSpec("tall", "250")).status == "correct"
    assert grade_line("55,0°", AnswerSpec("tall", "55", tolerance=0.1)).status == "correct"
    assert grade_line("12 %", AnswerSpec("tall", "12")).status == "correct"
    assert grade_line("X^2 - 1", AnswerSpec("uttrykk", "(x-1)(x+1)")).status == "correct"


def test_decimal_for_exact_constant():
    spec = AnswerSpec("uttrykk", "5sqrt(3)")
    assert grade_line("5sqrt(3)", spec).status == "correct"
    r = grade_line("8,66", spec, "Regn ut lengden.")
    assert (r.status, r.feedback) == ("correct", DECIMAL_OK)
    r = grade_line("8,66", spec, "Finn den eksakte lengden.")
    assert (r.status, r.feedback) == ("wrong", EXACT_WANTED)
    assert grade_line("8,7", spec).status == "correct"  # 0,46 % off, inside 0,5 %
    assert grade_line("8,71", spec).status == "wrong"  # 0,58 % off
    assert grade_line("9", spec).status == "wrong"
    assert grade_line("1,41", AnswerSpec("uttrykk", "sqrt(2)x")).status != "correct"  # not a constant


def test_unlabelled_same_kind_lines_match_in_any_order():
    specs = [AnswerSpec("tall", "3"), AnswerSpec("tall", "4")]
    assert grade_part(["4", "3"], specs).status == "correct"
    g = grade_part(["4", "5"], specs)
    assert g.status == "wrong" and g.feedback.startswith("1 av 2 svar er riktige.")
    assert [r.status for r in g.lines] == ["correct", "wrong"]  # in the learner's order


def test_labelled_lines_compare_in_order():
    specs = [AnswerSpec("tall", "-2"), AnswerSpec("tall", "-9")]
    assert grade_part(["-2", "-9"], specs, labelled=True).status == "correct"
    assert grade_part(["-9", "-2"], specs, labelled=True).status == "wrong"


def test_mixed_kinds_compare_in_order():
    specs = [AnswerSpec("tall", "3"), AnswerSpec("uttrykk", "3")]
    assert grade_part(["3", "3"], specs).status == "correct"
    assert grade_part(["x", "3"], specs).status == "unchecked"  # «x» is not a number: unchecked, never wrong


def test_tekst_only_is_unchecked_and_counts_must_match():
    assert grade_part([""], [AnswerSpec("tekst")]).status == "unchecked"
    with pytest.raises(ValueError):
        grade_part(["1", "2"], [AnswerSpec("tall", "1")])


def test_mastery_is_last_ten_checked():
    assert mastery([]) is None and mastery(["unchecked"]) is None
    assert mastery(["correct", "unchecked", "wrong"]) == 50
    assert mastery(["correct"] * 10 + ["wrong"] * 5) == 100  # older answers fall out of the window
    assert mastery(["wrong"] * 3 + ["correct"] * 7 + ["correct"] * 5) == 70


def test_needs_repeat():
    assert not needs_repeat(None, None, NOW)
    assert needs_repeat(90, NOW - timedelta(days=8), NOW)
    assert not needs_repeat(90, NOW - timedelta(days=6), NOW)
    assert needs_repeat(59, NOW, NOW) and not needs_repeat(60, NOW, NOW)


# --- lesson: nothing secret leaks ---------------------------------------------------------------------------------


def _secrets(kb: CurriculumQueries, ref: str) -> list[str]:
    s, c, t = kb.topic(*ref.split("/"))
    out = [p.solution_md for k in t.tasks for p in k.parts]
    out += [a.value for k in t.tasks for p in k.parts for a in p.answers if len(a.value) > 2]
    out += [o.explanation_md for q in t.mc_questions for o in q.options]
    return [x for x in out if x.strip()]


def _string_values(obj) -> list[str]:
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        return [s for v in obj.values() for s in _string_values(v)]
    return [s for v in obj for s in _string_values(v)] if isinstance(obj, list) else []


def test_lesson_never_leaks_answers(pilot, pilot_kb):
    svc, _, _ = pilot
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    text = json.dumps(lesson, ensure_ascii=False)
    # Search the string values, not `text`: JSON doubles every backslash, so a LaTeX secret would never match there.
    values = "\n".join(_string_values(lesson))
    for secret in _secrets(pilot_kb, PILOT):
        assert secret not in values
    for key in ("solution_md", "explanation_md", "correct", "value", "tolerance"):
        assert f'"{key}"' not in text
    assert "Svar" not in text and "[x]" not in text
    assert all(set(o) == {"text_md"} for q in lesson["mc"] for o in q["options"])
    assert lesson["mc"] and lesson["tasks"]


def test_lesson_shapes_parts_for_the_ui(pilot):
    svc, _, _ = pilot
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    tasks = {k["id"]: k for k in lesson["tasks"]}
    exam = tasks["eksamen-1"]
    assert exam["ref"] == f"{PILOT}/oppgave/eksamen-1" and exam["source"]["exam"] == "1T vår 2023"
    a = exam["parts"][0]
    assert a["answers"] == [{"kind": "løsninger", "count": 2}] and a["checkable"] and a["answer_kind"] == "løsninger"
    assert a["digital_tool"] is False
    assert tasks["oving-2"]["parts"][1]["answers"] == [{"kind": "tall"}]
    assert lesson["mc"][0]["ref"] == f"{PILOT}/flervalg/{lesson['mc'][0]['id']}"


def test_lesson_labels_videos_and_digital_tool(tmp_path):
    kb = _built_kb(tmp_path, "[x] tall: -2\n[y] tall: -9", prompt="Bruk GeoGebra og finn punktet.")
    svc, _, _ = _service(kb)
    lesson = svc.lesson(LEARNER, "fag", "integrasjon", "bestemt-integral")
    (task,) = [k for k in lesson["tasks"] if k["id"] == "oving-1"]
    part = task["parts"][0]
    assert part["answers"] == [{"kind": "tall", "label": "x"}, {"kind": "tall", "label": "y"}]
    assert part["digital_tool"] is True
    assert lesson["videos"] == [{"rule_id": "regel", "label": "Regel", "url": VIDEO, "youtube_id": "AbC_-fGhIjK", "start_s": 79}]
    assert '"-9"' not in json.dumps(lesson)


def test_empty_solution_set_shows_one_box(tmp_path):
    kb = _built_kb(tmp_path, "løsninger: ingen løsning")
    svc, _, _ = _service(kb)
    lesson = svc.lesson(LEARNER, "fag", "integrasjon", "bestemt-integral")
    (task,) = [k for k in lesson["tasks"] if k["id"] == "oving-1"]
    assert task["parts"][0]["answers"] == [{"kind": "løsninger", "count": 1}]


def test_unknown_topic_and_missing_learner_404(pilot):
    svc, _, _ = pilot
    with pytest.raises(NotFound):
        svc.lesson(LEARNER, "1t", "nope", "nope")
    with pytest.raises(NotFound):
        svc.lesson("someone-else", *PILOT.split("/"))


# --- answers ---------------------------------------------------------------------------------------------------------


def _svar(svc, part, answer, task="oving-1", learner=LEARNER):
    return svc.answer(learner, {"ref": f"{PILOT}/oppgave/{task}", "part": part, "kind": "svar", "answer": answer})


def test_solution_gating(pilot):
    svc, attempts, _ = pilot
    r = _svar(svc, "a)", ["2; 4"])
    assert r["status"] == "wrong" and "solution_md" not in r and r["attempts"] == 1
    r = _svar(svc, "a)", ["2; 5"])
    assert r["status"] == "wrong" and r["solution_md"] and r["attempts"] == 2  # 2nd try
    r = _svar(svc, "a)", ["x = 3 og x = 2"], task="oving-1")
    assert r["status"] == "correct" and r["solution_md"]
    assert [a.result for _, a, _ in attempts.rows] == ["wrong", "wrong", "correct"]
    assert json.loads(attempts.rows[-1][2]) == ["x = 3 og x = 2"]


def test_correct_first_time_gets_solution(pilot):
    svc, _, _ = pilot
    r = _svar(svc, "a)", "3; 2")  # a bare string is accepted for a one-line part
    assert r["status"] == "correct" and r["solution_md"]


def test_unchecked_gets_solution(pilot):
    svc, _, _ = pilot
    r = _svar(svc, "a)", ["hei"])
    assert r["status"] == "unchecked" and r["solution_md"]


def test_answer_count_must_match(pilot):
    svc, attempts, _ = pilot
    with pytest.raises(BadRequest):
        _svar(svc, "a)", ["2", "3"])
    with pytest.raises(NotFound):
        _svar(svc, "z)", ["2"])
    assert attempts.rows == []


def test_mc_explanation_only_in_the_answer(pilot, pilot_kb):
    svc, attempts, _ = pilot
    q = pilot_kb.topic(*PILOT.split("/"))[2].mc_questions[0]
    shown = [o["text_md"] for o in svc.lesson(LEARNER, *PILOT.split("/"))["mc"][0]["options"]]
    by_text = {o.text_md: o for o in q.options}
    right = next(pos for pos, t in enumerate(shown) if by_text[t].correct)  # positions as the learner sees them
    wrong = (right + 1) % 4
    ref = f"{PILOT}/flervalg/{q.id}"
    r = svc.answer(LEARNER, {"ref": ref, "part": None, "kind": "mc", "answer": str(wrong)})
    assert r["status"] == "wrong" and r["explanation_md"] == by_text[shown[wrong]].explanation_md
    assert r["correct_option"] == right
    r = svc.answer(LEARNER, {"ref": PILOT, "part": q.id, "kind": "mc", "answer": right})  # topic ref + id works too
    assert r["status"] == "correct" and r["explanation_md"] == by_text[shown[right]].explanation_md
    assert [(a.ref, a.part, a.result) for _, a, _ in attempts.rows] == [(ref, None, "wrong"), (ref, None, "correct")]
    with pytest.raises(BadRequest):
        svc.answer(LEARNER, {"ref": ref, "part": None, "kind": "mc", "answer": "4"})
    with pytest.raises(NotFound):
        svc.answer(LEARNER, {"ref": f"{PILOT}/flervalg/finnes-ikke", "part": None, "kind": "mc", "answer": "0"})


def test_pending_parent_reads_but_cannot_answer(pilot_kb):
    svc, attempts, _ = _service(pilot_kb, status="pending_parent")
    assert svc.lesson(LEARNER, *PILOT.split("/"))["tasks"]
    with pytest.raises(PendingParent) as e:
        _svar(svc, "a)", ["2; 3"])
    assert e.value.message == "pending_parent" and e.value.status == 403
    with pytest.raises(PendingParent):
        svc.rate_self(LEARNER, {"ref": f"{PILOT}/oppgave/oving-1", "part": "a)", "rating": "ok"})
    assert attempts.rows == []


def test_rate_limit(pilot_kb):
    svc, attempts, clock = _service(pilot_kb, per_minute=3)
    for _ in range(3):
        _svar(svc, "a)", ["2; 3"])
    with pytest.raises(RateLimited) as e:
        _svar(svc, "a)", ["2; 3"])
    assert e.value.status == 429 and "Vent" in e.value.message
    assert len(attempts.rows) == 3  # the refused call writes nothing
    clock.t += timedelta(seconds=61)
    assert _svar(svc, "a)", ["2; 3"])["status"] == "correct"


def test_labelled_answer_order_matters(tmp_path):
    svc, _, _ = _service(_built_kb(tmp_path, "[x] tall: -2\n[y] tall: -9"))
    ask = lambda a: svc.answer(LEARNER, {"ref": BUILT_TASK, "part": "a)", "kind": "svar", "answer": a})  # noqa: E731
    assert ask(["-9", "-2"])["status"] == "wrong"
    r = ask(["-2", "-9"])
    assert r["status"] == "correct" and [x["status"] for x in r["lines"]] == ["correct", "correct"]


def test_unlabelled_answers_any_order(tmp_path):
    svc, _, _ = _service(_built_kb(tmp_path, "tall: 3\ntall: 4"))
    r = svc.answer(LEARNER, {"ref": BUILT_TASK, "part": "a)", "kind": "svar", "answer": ["4", "3 cm"]})
    assert r["status"] == "correct"


# --- self-rating, mastery and progress ---------------------------------------------------------------------------------


def test_self_rating_maps_contract_values(pilot):
    svc, attempts, _ = pilot
    ref = f"{PILOT}/oppgave/oving-1"
    for rating, stored in [("ok", "fikk-det-til"), ("partly", "delvis"), ("no", "ikke"), ("delvis", "delvis")]:
        svc.rate_self(LEARNER, {"ref": ref, "part": "a)", "rating": rating})
        assert attempts.rows[-1][1].kind == "self" and attempts.rows[-1][1].result == stored
    with pytest.raises(BadRequest):
        svc.rate_self(LEARNER, {"ref": ref, "part": "a)", "rating": "super"})
    with pytest.raises(NotFound):
        svc.rate_self(LEARNER, {"ref": ref, "part": "q)", "rating": "ok"})


def test_mastery_and_progress(pilot):
    svc, attempts, clock = pilot
    _svar(svc, "a)", ["1; 1"])  # wrong
    _svar(svc, "a)", ["2; 3"])  # correct
    _svar(svc, "a)", ["hei"])  # unchecked: not in mastery
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    assert lesson["mastery"] == 50
    course = svc.course(LEARNER, "1t")
    assert course["topics"][PILOT]["mastery"] == 50
    assert course["continue"] == {"ref": PILOT, "title": "Andregradslikninger", "item_label": f"Oppgave {_task_no(lesson, 'oving-1')}"}
    assert course["repeat"][0]["ref"] == PILOT and course["repeat"][0]["correct_last"] == 1  # 50 % < 60 %
    cat = svc.catalog(LEARNER)
    t1 = next(s for s in cat["subjects"] if s["id"] == "1t")
    assert t1["topics_started"] == 1 and t1["progress"] == round(50 / t1["topics_total"])
    prog = svc.progress(LEARNER)
    p1 = next(s for s in prog["subjects"] if s["id"] == "1t")
    assert p1["attempts"] == 3 and p1["correct_share"] == 0.5
    assert [t["ref"] for t in p1["topics"]] == [PILOT]
    assert [r["result"] for r in prog["recent"]] == ["Kunne ikke sjekkes", "Riktig", "Feil"]
    # a week later at 100 %: still in Repeter because it is old
    _svar(svc, "a)", ["2; 3"])
    attempts.rows = [r for r in attempts.rows if r[1].result == "correct"]
    clock.t += timedelta(days=8)
    assert svc.lesson(LEARNER, *PILOT.split("/"))["mastery"] == 100
    assert [r["ref"] for r in svc.progress(LEARNER)["repeat"]] == [PILOT]


def _task_no(lesson, task_id) -> int:
    return next(i for i, k in enumerate(lesson["tasks"]) if k["id"] == task_id) + 1


def test_continue_label_for_multi_part_task(pilot):
    svc, _, _ = pilot
    _svar(svc, "b)", ["0"], task="oving-2")
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    assert svc.catalog(LEARNER)["continue"]["item_label"] == f"Oppgave {_task_no(lesson, 'oving-2')}b"
    assert re.fullmatch(r"Oppgave \d+b", svc.progress(LEARNER)["recent"][0]["label"])


# --- lesson steps (video seen, rule read) -----------------------------------------------------------------------------


def test_record_step_video_needs_a_video_and_ref_is_stored_canonical(tmp_path):
    svc, attempts, clock = _service(_built_kb(tmp_path, "tall: 2"))
    rule = "fag/integrasjon/bestemt-integral/regel/regel"
    svc.record_step(LEARNER, {"kind": "video", "ref": f" /{rule}"})  # KbRef.parse trims; the stored ref is canonical
    clock.t += timedelta(seconds=1)
    svc.record_step(LEARNER, {"kind": "video", "ref": rule})  # a repeat writes nothing
    assert [(a.kind, a.ref, a.result) for _, a, _ in attempts.rows] == [("video", rule, "done")]
    lesson = svc.lesson(LEARNER, "fag", "integrasjon", "bestemt-integral")
    assert [(r["video_seen"], r["rule_read"]) for r in lesson["rules"]] == [(True, False)]
    assert lesson["mastery"] is None and lesson["now"] == clock.t.isoformat()
    assert svc.catalog(LEARNER)["continue"]["item_label"] == "Video: Regel"
    assert svc.progress(LEARNER)["recent"][0]["result"] == "Så videoen"

    plain = _service(CurriculumQueries(FileKnowledgeBase(write(tmp_path / "plain", valid_files()))))[0]
    with pytest.raises(NotFound):  # same rule, no video-<id> in this KB
        plain.record_step(LEARNER, {"kind": "video", "ref": rule})
    plain.record_step(LEARNER, {"kind": "rule", "ref": rule})


def test_pending_learner_cannot_record_a_step(pilot_kb):
    svc, attempts, _ = _service(pilot_kb, status="pending_parent")
    with pytest.raises(PendingParent):
        svc.record_step(LEARNER, {"kind": "rule", "ref": f"{PILOT}/regel/abc-formelen"})
    with pytest.raises(PendingParent):  # checked before the body, like /kurs/answer
        svc.record_step(LEARNER, {"kind": "nope"})
    assert attempts.rows == []


def test_lesson_mc_pick_that_no_longer_exists(pilot):
    svc, attempts, _ = pilot
    q = svc.lesson(LEARNER, *PILOT.split("/"))["mc"][0]
    attempts.add(LEARNER, "mc", q["ref"], None, "9", "wrong")  # stored before a KB edit removed options
    m = svc.lesson(LEARNER, *PILOT.split("/"))["mc"][0]
    assert m["answers"][0]["picked"] == 9 and isinstance(m["correct_option"], int) and "explanation_md" not in m


class _KbWithVideo:
    """The pilot KB, but every pilot rule's video_url replaced. The KB parser rejects non-YouTube URLs, so only a
    fake can reach the «video_url set but unparseable» branch of record_step."""

    def __init__(self, kb, url):
        self._kb, self._url = kb, url

    def __getattr__(self, name):
        return getattr(self._kb, name)

    def topic(self, *ids):
        found = self._kb.topic(*ids)
        if found is None:
            return None
        s, c, t = found
        return s, c, dataclass_replace(t, rules=tuple(dataclass_replace(r, video_url=self._url) for r in t.rules))


@pytest.mark.parametrize("url", ["https://vimeo.com/123456", "https://www.youtube.com/watch?v=short", "", "   "])
def test_video_step_for_an_unparseable_video_url_is_404(pilot_kb, url):
    svc, attempts, _ = _service(_KbWithVideo(pilot_kb, url))
    rule = f"{PILOT}/regel/abc-formelen"
    with pytest.raises(NotFound):
        svc.record_step(LEARNER, {"kind": "video", "ref": rule})
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    assert lesson["videos"] == [] and all(r["youtube_id"] is None for r in lesson["rules"])
    svc.record_step(LEARNER, {"kind": "rule", "ref": rule})  # reading the rule needs no video
    assert [(a.kind, a.ref) for _, a, _ in attempts.rows] == [("rule", rule)]


def test_step_label_for_a_rule_the_kb_no_longer_has(pilot):
    svc, attempts, _ = pilot
    attempts.add_step(LEARNER, "video", f"{PILOT}/regel/fjernet-regel")  # stored before a KB edit removed the rule
    assert svc.catalog(LEARNER)["continue"]["item_label"] == "Video: fjernet-regel"
    recent = svc.progress(LEARNER)["recent"]
    assert [(r["kind"], r["label"], r["result"]) for r in recent] == [("video", "Video: fjernet-regel", "Så videoen")]
    assert svc.progress(LEARNER)["subjects"] == _service(svc._kb)[0].progress(LEARNER)["subjects"]  # no stats moved


# --- edge cases of the grading rules in docs/kurs-api-contract.md -----------------------------------------------------


def test_unit_is_stripped_once_only():
    assert normalize("250 kr kr", "tall") == "250 kr"
    assert grade_line("250 kr kr", AnswerSpec("tall", "250")).status == "unchecked"  # never «correct», never «wrong»
    assert grade_line("250kr", AnswerSpec("tall", "250")).status == "correct"
    assert grade_line("12%", AnswerSpec("tall", "12")).status == "correct"


def test_decimal_comma_and_point():
    for typed in ("2,5", "2.5", " 2,50 "):
        assert grade_line(typed, AnswerSpec("tall", "2,5")).status == "correct", typed
    assert grade_line("2,6", AnswerSpec("tall", "2,5")).status == "wrong"


def test_losninger_ignores_case_and_order():
    spec = AnswerSpec("løsninger", "2; 3")
    for typed in ("L = {3, 2}", "X = 3 OG X = 2", "3; 2"):
        assert grade_line(typed, spec).status == "correct", typed


def test_eksakt_only_rejects_decimals_for_uttrykk_constants():
    assert grade_line("8,66", AnswerSpec("uttrykk", "5sqrt(3)"), "Gi EKSAKT svar.").status == "wrong"
    assert grade_line("5sqrt(3)", AnswerSpec("uttrykk", "5sqrt(3)"), "Gi eksakt svar.").status == "correct"
    assert grade_line("8,66", AnswerSpec("tall", "8,66"), "Gi eksakt svar.").status == "correct"  # tall: no exact rule


def test_six_unlabelled_lines_any_order_seven_in_order():
    six = [AnswerSpec("tall", str(i)) for i in range(1, 7)]
    assert grade_part([str(i) for i in range(6, 0, -1)], six).status == "correct"
    seven = [AnswerSpec("tall", str(i)) for i in range(1, 8)]
    assert grade_part([str(i) for i in range(7, 0, -1)], seven).status == "wrong"  # over MAX_PERMUTED_LINES: in order
    assert grade_part([str(i) for i in range(1, 8)], seven).status == "correct"


@pytest.mark.parametrize("value, count", [("±2", 2), ("-2; 4", 2), ("0", 1), ("∅", 1), ("{ }", 1), ("Ingen løsning", 1),
                                          ("1; ±3", 3)])
def test_losninger_box_count(tmp_path, value, count):
    svc, _, _ = _service(_built_kb(tmp_path, f"løsninger: {value}"))
    lesson = svc.lesson(LEARNER, "fag", "integrasjon", "bestemt-integral")
    (task,) = [k for k in lesson["tasks"] if k["id"] == "oving-1"]
    assert task["parts"][0]["answers"] == [{"kind": "løsninger", "count": count}]


def test_self_ratings_stay_out_of_mastery_but_count_as_practised(pilot):
    svc, _, clock = pilot
    _svar(svc, "a)", ["2; 3"])  # correct
    for _ in range(12):
        clock.t += timedelta(seconds=1)
        svc.rate_self(LEARNER, {"ref": f"{PILOT}/oppgave/oving-1", "part": "a)", "rating": "no"})
    lesson = svc.lesson(LEARNER, *PILOT.split("/"))
    assert lesson["mastery"] == 100 and lesson["last_practised_at"] == clock.t.isoformat()
    brief = next(t for c in svc.course(LEARNER, "1t")["chapters"] for t in c["topics"] if t["ref"] == PILOT)
    assert brief["attempts"] == 1


def test_repeat_boundary_is_strictly_over_seven_days():
    assert not needs_repeat(100, NOW - timedelta(days=7), NOW)
    assert needs_repeat(100, NOW - timedelta(days=7, seconds=1), NOW)
