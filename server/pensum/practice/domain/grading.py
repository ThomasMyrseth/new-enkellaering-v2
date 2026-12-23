"""Grades a whole task part (one or more «Svar» lines) and computes mastery. Pure Python, no I/O.

Per line it uses answer_check.check_answer, after a small clean-up of the learner's input (see `normalize`).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from itertools import permutations
from typing import Sequence

from pensum.practice.domain.answer_check import (
    CORRECT,
    NOT_CHECKABLE,
    AnswerSpec,
    CheckResult,
    Status,
    check_answer,
    parse_number,
)

EXACT_WANTED = "Riktig, men oppgaven ber om eksakt svar."
DECIMAL_OK = "Riktig! Det eksakte svaret står i løsningen."
DECIMAL_REL_TOL = 0.005  # a decimal for an exact `uttrykk` constant (8,66 for 5sqrt(3))
MAX_PERMUTED_LINES = 6  # 720 orders at most; more lines are compared in order

MASTERY_WINDOW = 10  # the last 10 checked answers in a topic
REPEAT_BELOW = 60  # percent
REPEAT_AFTER = timedelta(days=7)

# shortcut: the KB Svar format has no unit field, so strip a few common trailing units from `tall` answers; add a
# `enhet:` field to the format if a topic needs others (m², km/h).
_TRAILING_UNIT = re.compile(r"\s*(?:kr|%|cm|m|°)\s*\Z")


@dataclass(frozen=True)
class PartGrade:
    status: Status
    feedback: str
    lines: tuple[CheckResult, ...]  # one per answer the learner typed, in the learner's order


def normalize(answer: str, kind: str) -> str:
    """Lowercase `tall` and `uttrykk` input (phone keyboards capitalise «X^2»), and strip a trailing unit from `tall`.
    `løsninger` is left as typed: its reader already ignores case, and «L = {…}» needs the capital L."""
    if kind not in ("tall", "uttrykk"):
        return answer
    answer = answer.strip().lower()
    return _TRAILING_UNIT.sub("", answer) if kind == "tall" else answer


def grade_line(answer: str, spec: AnswerSpec, prompt_md: str = "") -> CheckResult:
    result = check_answer(normalize(answer, spec.kind), spec)
    if spec.kind != "uttrykk" or result.status == "correct":
        return result
    want, got = parse_number(spec.value), parse_number(normalize(answer, spec.kind))
    if want is None or got is None or want == 0 or abs(got - want) > DECIMAL_REL_TOL * abs(want):
        return result
    # The KB has no «exact» flag; a prompt that says «eksakt» is the only signal we have.
    if "eksakt" in prompt_md.lower():
        return CheckResult("wrong", EXACT_WANTED)
    return CheckResult("correct", DECIMAL_OK)


def grade_part(
    answers: Sequence[str], specs: Sequence[AnswerSpec], labelled: bool = False, prompt_md: str = ""
) -> PartGrade:
    """`answers[i]` is the learner's input for line i (ignored for `tekst`). Raises ValueError if the counts differ.

    Labelled parts and parts with mixed kinds are compared line by line. Two or more unlabelled lines of one kind
    (two legs of a triangle) are matched in whichever order gives the most correct lines."""
    if len(answers) != len(specs):
        raise ValueError("one answer per Svar line")
    checkable = [i for i, s in enumerate(specs) if s.kind != "tekst"]
    if not checkable:
        return PartGrade("unchecked", NOT_CHECKABLE, ())
    kinds = {specs[i].kind for i in checkable}
    if labelled or len(checkable) < 2 or len(kinds) > 1 or len(checkable) > MAX_PERMUTED_LINES:
        lines = tuple(grade_line(answers[i], specs[i], prompt_md) for i in checkable)
    else:
        grid = [[grade_line(answers[a], specs[s], prompt_md) for s in checkable] for a in checkable]
        n = len(checkable)
        best = max(  # identity first, so ties keep the learner's order
            permutations(range(n)), key=lambda p: sum(grid[a][p[a]].status == "correct" for a in range(n))
        )
        lines = tuple(grid[a][best[a]] for a in range(n))
    return PartGrade(*_combine(lines), lines)


def _combine(lines: tuple[CheckResult, ...]) -> tuple[Status, str]:
    statuses = [r.status for r in lines]
    status: Status = "correct" if all(s == "correct" for s in statuses) else "wrong" if "wrong" in statuses else "unchecked"
    if len(lines) == 1:
        return status, lines[0].feedback
    if status == "correct":
        return status, CORRECT
    first = next(r for r in lines if r.status != "correct")
    return status, f"{statuses.count('correct')} av {len(lines)} svar er riktige. {first.feedback}"


# --- mastery -------------------------------------------------------------------------------------------------------


def mastery(results_newest_first: Sequence[str]) -> int | None:
    """Percent correct of the last MASTERY_WINDOW checked (correct or wrong) answers, or None before the first."""
    checked = [r for r in results_newest_first if r in ("correct", "wrong")][:MASTERY_WINDOW]
    return round(100 * checked.count("correct") / len(checked)) if checked else None


def needs_repeat(mastery_pct: int | None, last_practised: datetime | None, now: datetime) -> bool:
    """«Repeter»: a practised topic last seen over a week ago, or with mastery under 60 %."""
    if last_practised is None:
        return False
    return now - last_practised > REPEAT_AFTER or (mastery_pct is not None and mastery_pct < REPEAT_BELOW)
