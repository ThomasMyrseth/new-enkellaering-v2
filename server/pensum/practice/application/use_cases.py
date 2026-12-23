"""Practice use cases for the course (/kurs): catalog, course, lesson, answer checking, self-rating, lesson steps
(video seen, rule read), progress.

They return JSON-ready dicts. The lesson serializer below is the only place that turns KB objects into learner JSON.
It never includes a Svar value or an option's correct mark. It adds the learner's own results per item, and with
them `correct_option` and the picked option's explanation (MC, once the learner has an mc row) and `solution_md`
(a part, once /kurs/answer would return it): never anything the learner has not earned.

Step rows (kind video/rule) are kept out of `history()`, so mastery, stats and Repeter ignore them; only «Fortsett»,
`recent` and the lesson's `video_seen`/`rule_read` read them, via `steps()`.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta

from pensum.curriculum.model import Answer, KbRef, McQuestion, Subject, Task, Topic
from pensum.curriculum.queries import CurriculumQueries
from pensum.practice.application.ports import Attempt, AttemptRepository, Clock, LearnerDirectory
from pensum.practice.domain.answer_check import CORRECT, AnswerSpec, parse_number
from pensum.practice.domain.grading import MASTERY_WINDOW, grade_part, mastery, needs_repeat

ANSWERS_PER_MINUTE = 20  # answers and self-ratings; lesson steps don't count
SOLUTION_AFTER_ATTEMPTS = 2
MAX_ANSWER_CHARS = 500
MAX_ANSWER_LINES = 20
RECENT = 10
MC_WRONG = "Ikke riktig."
# The UI may send its own words for the three ratings; stored as the DB values (db/models/learner.py SELF_RATINGS).
RATINGS = {"fikk-det-til": "fikk-det-til", "delvis": "delvis", "ikke": "ikke", "ok": "fikk-det-til", "partly": "delvis", "no": "ikke"}

_MC_REF = re.compile(r"^(.+)/flervalg/([a-z0-9]+(?:-[a-z0-9]+)*)\Z")
_RULE_REF = re.compile(r"^(.+)/regel/([a-z0-9]+(?:-[a-z0-9]+)*)\Z")
STEP_KINDS = ("video", "rule")
STEP_WORDS = {"video": ("Video", "Så videoen"), "rule": ("Regel", "Leste regelen")}  # (label prefix, recent result)
ITEM_RESULTS = 2  # answer rows per item in the lesson
# shortcut: the KB has no «needs a digital tool» marker, so read it from the prompt; add a task key if this misfires.
_DIGITAL = re.compile(r"\b(?:geogebra|cas|regneark|python|digitalt verktøy|digitale verktøy|digitale hjelpemidler)\b", re.IGNORECASE)
_EMPTY_SET = re.compile(r"^\s*(?:ingen.*|∅|\{\s*\})\s*\Z", re.IGNORECASE)
RESULT_WORDS = {
    "correct": "Riktig",
    "wrong": "Feil",
    "unchecked": "Kunne ikke sjekkes",
    "fikk-det-til": "Fikk det til",
    "delvis": "Delvis",
    "ikke": "Ikke",
}
_VIDEO = re.compile(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})(?:[?&]t=(\d+)s?)?")


class PracticeError(Exception):
    status = 400

    def __init__(self, message: str, code: str | None = None):
        super().__init__(message)
        self.message, self.code = message, code


class BadRequest(PracticeError):
    status = 400


class NotFound(PracticeError):
    status = 404


class PendingParent(PracticeError):
    status = 403


class RateLimited(PracticeError):
    status = 429


# --- stats over the attempt log ------------------------------------------------------------------------------------


def topic_ref(ref: str) -> str:
    return "/".join(ref.split("/")[:3])


@dataclass
class _TopicStats:
    attempts: int = 0  # mc + svar
    correct: int = 0
    checked: int = 0  # correct + wrong
    results: list[str] = field(default_factory=list)  # mc + svar, newest first
    last_at: datetime | None = None  # any kind, self-ratings too

    @property
    def mastery(self) -> int | None:
        return mastery(self.results)

    def window(self) -> tuple[int, int]:
        checked = [r for r in self.results if r in ("correct", "wrong")][:MASTERY_WINDOW]
        return checked.count("correct"), len(checked)


def _stats(history: list[Attempt]) -> dict[str, _TopicStats]:
    out: dict[str, _TopicStats] = {}
    for a in history:  # newest first
        s = out.setdefault(topic_ref(a.ref), _TopicStats())
        s.last_at = s.last_at or a.created_at
        if a.kind in ("mc", "svar"):
            s.attempts += 1
            s.results.append(a.result)
            s.correct += a.result == "correct"
            s.checked += a.result in ("correct", "wrong")
    return out


def _iso(value: datetime | None) -> str | None:
    return value.isoformat() if value else None


def _share(correct: int, checked: int) -> float | None:
    return round(correct / checked, 2) if checked else None


# --- learner JSON for KB objects (no answers) ------------------------------------------------------------------------


def to_spec(answer: Answer) -> AnswerSpec:
    tol = parse_number(answer.tolerance) if answer.tolerance else None
    if answer.tolerance and tol is None:
        raise ValueError(f"Ugyldig toleranse i KB: {answer.tolerance!r}")
    return AnswerSpec(answer.kind, answer.value, abs(tol) if tol is not None else None, answer.form)  # type: ignore[arg-type]


def _video(url: str | None) -> tuple[str, int] | None:
    m = _VIDEO.search(url or "")
    return (m[1], int(m[2] or 0)) if m else None


def _solution_count(value: str) -> int:
    """Boxes for a `løsninger` line. At least 1, so an empty set («ingen løsning») is not given away by 0 boxes."""
    if _EMPTY_SET.match(value):
        return 1
    return sum(2 if x.strip().startswith("±") else 1 for x in value.split(";") if x.strip())


def _answer_json(a: Answer) -> dict:
    """One Svar line without its value or tolerance: kind, plus count (løsninger), form and label when set."""
    out: dict = {"kind": a.kind}
    if a.kind == "løsninger":
        out["count"] = _solution_count(a.value)
    if a.form:
        out["form"] = a.form
    if a.label:
        out["label"] = a.label
    return out


def _part_json(p) -> dict:
    kinds = [a.kind for a in p.answers]
    return {
        "label": p.label,
        "prompt_md": p.prompt_md,
        "hint_md": p.hint_md,
        "answers": [_answer_json(a) for a in p.answers],
        "checkable": any(k != "tekst" for k in kinds),
        "answer_kind": next((k for k in kinds if k != "tekst"), "tekst"),
        "answer_count": len(p.answers),
        "digital_tool": bool(_DIGITAL.search(p.prompt_md)),
    }


def _task_json(t_ref: str, k: Task) -> dict:
    ref = f"{t_ref}/oppgave/{k.id}"
    return {
        "id": k.id,
        "ref": ref,
        "title": k.title,
        "kind": k.kind,
        "level": k.level,
        "source": asdict(k.source) if k.source else None,
        "rule_ids": list(k.rule_ids),
        "parts": [_part_json(p) for p in k.parts],
    }


def _shown_order(q: McQuestion) -> list[int]:
    """KB option indices in the order a learner sees them. The KB often lists the right option first, so a fixed
    hash of each option scatters it; the same question always shows the same order, so a posted index maps back."""
    return sorted(range(len(q.options)), key=lambda i: hashlib.sha256(f"{q.id}\0{q.options[i].text_md}".encode()).digest())


def _mc_json(t_ref: str, q: McQuestion) -> dict:
    return {
        "id": q.id,
        "ref": f"{t_ref}/flervalg/{q.id}",
        "rule_ids": list(q.rule_ids),
        "stem_md": q.stem_md,
        "options": [{"text_md": q.options[i].text_md} for i in _shown_order(q)],  # no `correct`, no explanation
    }


def _mc_results(q: McQuestion, rows: list[Attempt]) -> dict:
    """The learner's newest mc rows on the question. correct_option and the explanation only once there is one,
    as /kurs/answer returns them."""
    answers = []
    for a in rows[:ITEM_RESULTS]:
        row = {"status": a.result, "at": _iso(a.created_at)}
        if a.answer and a.answer.isdigit():
            row["picked"] = int(a.answer)
        answers.append(row)
    out: dict = {"answers": answers}
    if rows:
        order = _shown_order(q)
        out["correct_option"] = next(pos for pos, i in enumerate(order) if q.options[i].correct)
        picked = answers[0].get("picked")
        if picked is not None and picked < len(order):  # a KB edit may have removed the picked option
            out["explanation_md"] = q.options[order[picked]].explanation_md
    return out


def _svar_lines(raw: str | None) -> list[str] | None:
    """The learner's own stored answer lines (a JSON list), so the input can show what they tried; None if unreadable."""
    try:
        v = json.loads(raw) if raw else None
    except ValueError:
        return None
    return v if isinstance(v, list) and all(isinstance(x, str) for x in v) else None


def _task_with_results(t_ref: str, k: Task, rows: dict[tuple[str, str, str | None], list[Attempt]]) -> dict:
    """_task_json plus, per part, the newest svar rows, the newest self-rating, and solution_md when /kurs/answer
    would return it (a svar row that isn't wrong, or SOLUTION_AFTER_ATTEMPTS rows)."""
    out = _task_json(t_ref, k)
    for pj, p in zip(out["parts"], k.parts):
        svar, rated = rows.get(("svar", out["ref"], p.label), []), rows.get(("self", out["ref"], p.label), [])
        pj["results"] = [{"status": a.result, "at": _iso(a.created_at), "answer": _svar_lines(a.answer)} for a in svar[:ITEM_RESULTS]]
        pj["rating"] = {"value": rated[0].result, "at": _iso(rated[0].created_at)} if rated else None
        if len(svar) >= SOLUTION_AFTER_ATTEMPTS or any(a.result != "wrong" for a in svar):
            pj["solution_md"] = p.solution_md
    return out


def _topic_brief(t_ref: str, t: Topic, s: _TopicStats | None) -> dict:
    return {
        "id": t.id,
        "ref": t_ref,
        "title": t.title,
        "mastery": s.mastery if s else None,
        "attempts": s.attempts if s else 0,
        "correct_share": _share(s.correct, s.checked) if s else None,
        "last_practised_at": _iso(s.last_at) if s else None,
        "video_count": sum(1 for r in t.rules if _video(r.video_url)),
        "mc_count": len(t.mc_questions),
        "task_count": len(t.tasks),
    }


# --- the service -----------------------------------------------------------------------------------------------------


class PracticeService:
    def __init__(
        self,
        curriculum: CurriculumQueries,
        attempts: AttemptRepository,
        learners: LearnerDirectory,
        clock: Clock,
        answers_per_minute: int = ANSWERS_PER_MINUTE,
    ):
        self._kb, self._attempts, self._learners, self._clock = curriculum, attempts, learners, clock
        self._per_minute = answers_per_minute

    # -- guards

    def _require(self, learner_id: str, *, active: bool = False) -> None:
        status = self._learners.status_of(learner_id)
        if status is None:
            raise NotFound("Fant ikke kurskontoen.")
        if active and status != "active":
            raise PendingParent("pending_parent", "pending_parent")  # the frontend matches this exact string

    def _rate_limit(self, learner_id: str) -> None:
        # shortcut: count-then-insert, so parallel requests can pass the cap by a few; lock per learner if abused.
        if self._attempts.count_since(learner_id, self._clock.now() - timedelta(minutes=1)) >= self._per_minute:
            raise RateLimited("Du har sjekket mange svar på kort tid. Vent et minutt og prøv igjen.", "rate_limited")

    # -- shared views

    def _subject_summary(self, s: Subject, stats: dict[str, _TopicStats]) -> dict:
        refs = [f"{s.id}/{c.id}/{t.id}" for c in s.chapters for t in c.topics]
        mine = [stats[r] for r in refs if r in stats]
        last = max((x.last_at for x in mine if x.last_at), default=None)
        return {
            "id": s.id,
            "name": s.name,
            "stage": s.stage,
            # mean mastery over every topic; a topic not practised counts as 0
            "progress": round(sum(x.mastery or 0 for x in mine) / len(refs)) if refs else 0,
            "topics_started": len(mine),
            "topics_total": len(refs),
            "attempts": sum(x.attempts for x in mine),
            "correct_share": _share(sum(x.correct for x in mine), sum(x.checked for x in mine)),
            "last_practised_at": _iso(last),
        }

    @staticmethod
    def _item_label(t: Topic, a: Attempt) -> str:
        """«Flervalg», «Oppgave 2», «Oppgave 2a» (task order in the topic), or «Video: <rule>» / «Regel: <rule>»."""
        if a.kind == "mc":
            return "Flervalg"
        if a.kind in STEP_WORDS:
            rule_id = a.ref.rsplit("/", 1)[-1]
            label = next((r.label_md for r in t.rules if r.id == rule_id), rule_id)
            return f"{STEP_WORDS[a.kind][0]}: {label}"
        task_id = a.ref.rsplit("/", 1)[-1]
        i, k = next(((i, k) for i, k in enumerate(t.tasks) if k.id == task_id), (None, None))
        if k is None:
            return "Oppgave"
        return f"Oppgave {i + 1}" + (a.part.removesuffix(")") if len(k.parts) > 1 and a.part else "")

    def _titles(self) -> dict[str, tuple[str, Topic]]:
        return {f"{s.id}/{c.id}/{t.id}": (s.id, t) for s in self._kb.catalog() for c in s.chapters for t in c.topics}

    def _timeline(self, learner_id: str, history: list[Attempt]) -> list[Attempt]:
        """Answers, self-ratings and steps together, newest first: what «Fortsett» and `recent` read."""
        return sorted([*history, *self._attempts.steps(learner_id)], key=lambda a: a.created_at, reverse=True)

    def _continue(self, timeline: list[Attempt], subject_id: str | None = None) -> dict | None:
        titles = self._titles()
        for a in timeline:
            found = titles.get(topic_ref(a.ref))
            if found and (subject_id is None or found[0] == subject_id):
                return {"ref": topic_ref(a.ref), "title": found[1].title, "item_label": self._item_label(found[1], a)}
        return None

    def _repeat(self, stats: dict[str, _TopicStats], subject_id: str | None = None) -> list[dict]:
        now, titles, out = self._clock.now(), self._titles(), []
        for ref, s in stats.items():
            found = titles.get(ref)
            # Only topics with a checked answer: «0 av 0 riktige» would tell the learner nothing.
            if not found or s.mastery is None or (subject_id and found[0] != subject_id) or not needs_repeat(s.mastery, s.last_at, now):
                continue
            correct, checked = s.window()
            out.append({
                "ref": ref,
                "subject_id": found[0],
                "title": found[1].title,
                "mastery": s.mastery,
                "last_practised_at": _iso(s.last_at),
                "correct_last": correct,
                "checked_last": checked,
            })
        return sorted(out, key=lambda r: (r["mastery"] if r["mastery"] is not None else 101, r["last_practised_at"]))

    # -- use cases

    def catalog(self, learner_id: str) -> dict:
        self._require(learner_id)
        history = list(self._attempts.history(learner_id))
        stats = _stats(history)
        return {
            "subjects": [self._subject_summary(s, stats) for s in self._kb.catalog()],
            "continue": self._continue(self._timeline(learner_id, history)),
        }

    def course(self, learner_id: str, subject_id: str) -> dict:
        self._require(learner_id)
        s = self._kb.subject(subject_id)
        if s is None:
            raise NotFound("Fant ikke faget.")
        history = list(self._attempts.history(learner_id))
        stats = _stats(history)
        chapters = [
            {
                "id": c.id,
                "title": c.title,
                "topics": [_topic_brief(f"{s.id}/{c.id}/{t.id}", t, stats.get(f"{s.id}/{c.id}/{t.id}")) for t in c.topics],
            }
            for c in s.chapters
        ]
        return {
            **self._subject_summary(s, stats),
            "subject_id": s.id,
            "continue": self._continue(self._timeline(learner_id, history), s.id),
            "chapters": chapters,
            "topics": {t["ref"]: {"mastery": t["mastery"], "last_practised_at": t["last_practised_at"]} for c in chapters for t in c["topics"]},
            "repeat": self._repeat(stats, s.id),
        }

    def lesson(self, learner_id: str, subject_id: str, chapter_id: str, topic_id: str) -> dict:
        self._require(learner_id)  # pending_parent learners may read
        found = self._kb.topic(subject_id, chapter_id, topic_id)
        if found is None:
            raise NotFound("Fant ikke temaet.")
        s, c, t = found
        ref = f"{s.id}/{c.id}/{t.id}"
        mine = [a for a in self._attempts.history(learner_id) if topic_ref(a.ref) == ref]
        stats = _stats(mine).get(ref)
        rows: dict[tuple[str, str, str | None], list[Attempt]] = {}
        for a in mine:  # newest first, per item
            rows.setdefault((a.kind, a.ref, a.part), []).append(a)
        done = {(a.kind, a.ref) for a in self._attempts.steps(learner_id)}
        rules, videos = [], []
        for r in t.rules:
            v = _video(r.video_url)
            rules.append({
                "id": r.id, "label": r.label_md, "video_url": r.video_url,
                "youtube_id": v and v[0], "start_s": v and v[1],
                "video_seen": ("video", f"{ref}/regel/{r.id}") in done,
                "rule_read": ("rule", f"{ref}/regel/{r.id}") in done,
            })
            if v:
                videos.append({"rule_id": r.id, "label": r.label_md, "url": r.video_url, "youtube_id": v[0], "start_s": v[1]})
        return {
            "topic_ref": ref,
            "subject_id": s.id,
            "subject_name": s.name,
            "chapter_id": c.id,
            "chapter_title": c.title,
            "topic_id": t.id,
            "title": t.title,
            "intro_md": t.intro_md,
            "rules_md": t.rules_md,
            "key_points_md": t.key_points_md,
            "mastery": stats.mastery if stats else None,
            "last_practised_at": _iso(stats.last_at) if stats else None,
            "rules": rules,
            "videos": videos,
            "now": _iso(self._clock.now()),
            "mc": [
                {**_mc_json(ref, q), **_mc_results(q, rows.get(("mc", f"{ref}/flervalg/{q.id}", None), []))}
                for q in t.mc_questions
            ],
            "tasks": [_task_with_results(ref, k, rows) for k in t.tasks],
        }

    def answer(self, learner_id: str, body: object) -> dict:
        self._require(learner_id, active=True)
        if not isinstance(body, dict) or body.get("kind") not in ("mc", "svar") or not isinstance(body.get("ref"), str):
            raise BadRequest("Send ref, kind ('mc' eller 'svar') og answer.")
        self._rate_limit(learner_id)
        return self._answer_mc(learner_id, body) if body["kind"] == "mc" else self._answer_svar(learner_id, body)

    def _answer_mc(self, learner_id: str, body: dict) -> dict:
        ref, part = body["ref"].strip().strip("/"), body.get("part")
        m = _MC_REF.match(ref)
        if m:
            t_ref, qid = m[1], m[2]
        elif isinstance(part, str) and part:  # also accepted: ref = topic ref, part = question id
            t_ref, qid = ref, part
        else:
            raise BadRequest("Ukjent flervalgsoppgave.")
        tr = KbRef.parse(t_ref)
        found = self._kb.topic(tr.subject_id, tr.chapter_id, tr.topic_id) if tr and tr.kind == "topic" else None
        q = next((x for x in found[2].mc_questions if x.id == qid), None) if found else None
        if q is None:
            raise NotFound("Fant ikke spørsmålet.")
        choice = body.get("answer")
        try:
            index = int(choice) if isinstance(choice, (int, str)) and not isinstance(choice, bool) else -1
        except ValueError:
            index = -1
        if not 0 <= index < len(q.options):
            raise BadRequest("Velg ett av alternativene.")
        order = _shown_order(q)
        option = q.options[order[index]]  # `index` is the position the learner saw
        status = "correct" if option.correct else "wrong"
        key = f"{t_ref}/flervalg/{q.id}"
        self._attempts.add(learner_id, "mc", key, None, str(index), status)
        tries = self._attempts.count_on_item(learner_id, key, None)
        return {
            "status": status,
            "feedback": CORRECT if option.correct else MC_WRONG,
            "explanation_md": option.explanation_md,  # only for the option picked
            "correct_option": next(pos for pos, i in enumerate(order) if q.options[i].correct),
            "attempts": tries,
        }

    def _answer_svar(self, learner_id: str, body: dict) -> dict:
        tr = KbRef.parse(body["ref"])
        found = self._kb.task(tr.subject_id, tr.chapter_id, tr.topic_id, tr.task_id) if tr and tr.kind == "task" else None
        part = next((p for p in found[3].parts if p.label == body.get("part")), None) if found else None
        if part is None:
            raise NotFound("Fant ikke oppgaven.")
        raw = body.get("answer")
        answers = [raw] if isinstance(raw, str) else raw
        if not part.answers and answers in (None, [""]):
            answers = []
        if (
            not isinstance(answers, list)
            or len(answers) > MAX_ANSWER_LINES
            or not all(isinstance(a, str) and len(a) <= MAX_ANSWER_CHARS for a in answers)
            or len(answers) != len(part.answers)
        ):
            raise BadRequest(f"Send ett svar per svarfelt ({len(part.answers)}).", "answer_count")
        grade = grade_part(answers, [to_spec(a) for a in part.answers], any(a.label for a in part.answers), part.prompt_md)
        key = str(tr)
        self._attempts.add(learner_id, "svar", key, part.label, json.dumps(answers, ensure_ascii=False), grade.status)
        tries = self._attempts.count_on_item(learner_id, key, part.label)
        out = {
            "status": grade.status,
            "feedback": grade.feedback,
            "lines": [{"status": r.status, "feedback": r.feedback} for r in grade.lines],
            "attempts": tries,
        }
        if grade.status != "wrong" or tries >= SOLUTION_AFTER_ATTEMPTS:
            out["solution_md"] = part.solution_md
        return out

    def rate_self(self, learner_id: str, body: object) -> None:
        self._require(learner_id, active=True)
        if not isinstance(body, dict) or body.get("rating") not in RATINGS or not isinstance(body.get("ref"), str):
            raise BadRequest("Send ref, part og rating ('fikk-det-til', 'delvis' eller 'ikke').")
        tr = KbRef.parse(body["ref"])
        found = self._kb.task(tr.subject_id, tr.chapter_id, tr.topic_id, tr.task_id) if tr and tr.kind == "task" else None
        if found is None or not any(p.label == body.get("part") for p in found[3].parts):
            raise NotFound("Fant ikke oppgaven.")
        self._rate_limit(learner_id)
        self._attempts.add(learner_id, "self", str(tr), body["part"], None, RATINGS[body["rating"]])

    def record_step(self, learner_id: str, body: object) -> None:
        """A rule's video seen or the rule read. Idempotent; no rate limit (at most one row per rule and kind)."""
        self._require(learner_id, active=True)
        if not isinstance(body, dict) or body.get("kind") not in STEP_KINDS or not isinstance(body.get("ref"), str):
            raise BadRequest("Send kind ('video' eller 'rule') og ref.")
        m = _RULE_REF.match(body["ref"])
        tr = KbRef.parse(m[1]) if m else None
        if tr is None or tr.kind != "topic":
            raise BadRequest("Ukjent regel.")
        found = self._kb.topic(tr.subject_id, tr.chapter_id, tr.topic_id)
        rule = next((r for r in found[2].rules if r.id == m[2]), None) if found else None
        if rule is None:
            raise NotFound("Fant ikke regelen.")
        if body["kind"] == "video" and _video(rule.video_url) is None:
            raise NotFound("Regelen har ingen video.")
        self._attempts.add_step(learner_id, body["kind"], f"{tr}/regel/{rule.id}")

    def progress(self, learner_id: str) -> dict:
        self._require(learner_id)
        history = list(self._attempts.history(learner_id))
        stats, titles = _stats(history), self._titles()
        subjects = []
        for s in self._kb.catalog():
            summary = self._subject_summary(s, stats)
            summary["topics"] = [
                _topic_brief(ref, titles[ref][1], st) for ref, st in stats.items() if ref in titles and titles[ref][0] == s.id
            ]
            subjects.append(summary)
        recent, timeline = [], self._timeline(learner_id, history)
        for a in timeline:
            found = titles.get(topic_ref(a.ref))
            if found:
                recent.append({
                    "at": _iso(a.created_at),
                    "kind": a.kind,
                    "ref": a.ref,
                    "topic_ref": topic_ref(a.ref),
                    "title": found[1].title,
                    "label": self._item_label(found[1], a),
                    "result": STEP_WORDS[a.kind][1] if a.kind in STEP_WORDS else RESULT_WORDS.get(a.result, a.result),
                })
            if len(recent) == RECENT:
                break
        return {"subjects": subjects, "repeat": self._repeat(stats), "recent": recent, "continue": self._continue(timeline)}
