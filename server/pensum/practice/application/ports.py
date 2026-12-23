"""Driven ports the practice use cases need. Implemented in pensum/infrastructure/sql_attempt_repository.py."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol, Sequence


@dataclass(frozen=True)
class Attempt:
    """One kurs_attempts row: an answer (mc, svar), a self-rating (self), or a lesson step (video, rule)."""

    kind: str  # mc | svar | self | video | rule
    # "<fag>/<kap>/<tema>/oppgave/<id>", "<fag>/<kap>/<tema>/flervalg/<id>", or "<fag>/<kap>/<tema>/regel/<id>" (steps)
    ref: str
    part: str | None  # task part label ("a)"); None for mc and steps
    result: str  # correct | wrong | unchecked, a self-rating, or done (steps)
    created_at: datetime
    answer: str | None = None  # mc: the shown option position; svar: the JSON list; None for self and steps


class AttemptRepository(Protocol):
    """Append-only log of a learner's answers, self-ratings and lesson steps (the kurs_attempts table)."""

    def add(self, learner_id: str, kind: str, ref: str, part: str | None, answer: str | None, result: str) -> None: ...

    def add_step(self, learner_id: str, kind: str, ref: str) -> None:
        """A video or rule step (result 'done'). Does nothing if the learner already has that kind on that ref."""
        ...

    def count_since(self, learner_id: str, since: datetime) -> int:
        """mc, svar and self rows since `since`: the answer rate limit. Steps don't count."""
        ...

    def count_on_item(self, learner_id: str, ref: str, part: str | None) -> int:
        """mc and svar rows on one question or task part."""
        ...

    def history(self, learner_id: str) -> Sequence[Attempt]:
        """The learner's mc, svar and self rows, newest first. Steps are left out, so mastery and stats ignore them."""
        ...

    def steps(self, learner_id: str) -> Sequence[Attempt]:
        """The learner's video and rule rows, newest first."""
        ...


class LearnerDirectory(Protocol):
    def status_of(self, learner_id: str) -> str | None:
        """'active', 'pending_parent', or None when there is no course account."""
        ...


class Clock(Protocol):
    def now(self) -> datetime: ...
