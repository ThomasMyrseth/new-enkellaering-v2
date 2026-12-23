"""Driven ports the practice use cases need. Implemented in pensum/infrastructure/sql_attempt_repository.py."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol, Sequence


@dataclass(frozen=True)
class Attempt:
    kind: str  # mc | svar | self
    ref: str  # "<fag>/<kap>/<tema>/oppgave/<id>" or "<fag>/<kap>/<tema>/flervalg/<id>"
    part: str | None  # task part label ("a)"); None for mc
    result: str  # correct | wrong | unchecked, or a self-rating
    created_at: datetime


class AttemptRepository(Protocol):
    """Append-only log of a learner's answers and self-ratings (the kurs_attempts table)."""

    def add(self, learner_id: str, kind: str, ref: str, part: str | None, answer: str | None, result: str) -> None: ...

    def count_since(self, learner_id: str, since: datetime) -> int:
        """Rows of every kind since `since`: the rate limit."""
        ...

    def count_on_item(self, learner_id: str, ref: str, part: str | None) -> int:
        """mc and svar rows on one question or task part."""
        ...

    def history(self, learner_id: str) -> Sequence[Attempt]:
        """Every row of the learner, newest first."""
        ...


class LearnerDirectory(Protocol):
    def status_of(self, learner_id: str) -> str | None:
        """'active', 'pending_parent', or None when there is no course account."""
        ...


class Clock(Protocol):
    def now(self) -> datetime: ...
