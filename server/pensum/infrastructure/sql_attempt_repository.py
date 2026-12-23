"""SQLAlchemy adapters for the practice ports (kurs_attempts, learners). Each call is its own short transaction."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from db.models import KursAttempt, Learner
from db.session import session_scope
from pensum.practice.application.ports import Attempt

ANSWER_KINDS = ("mc", "svar")
PRACTICE_KINDS = ("mc", "svar", "self")  # answers and self-ratings; not steps
STEP_KINDS = ("video", "rule")


class SqlAttemptRepository:
    """Implements pensum.practice.application.ports.AttemptRepository."""

    def add(self, learner_id: str, kind: str, ref: str, part: str | None, answer: str | None, result: str) -> None:
        with session_scope() as s:
            s.add(KursAttempt(learner_id=learner_id, kind=kind, ref=ref, part=part, answer=answer, result=result))

    def add_step(self, learner_id: str, kind: str, ref: str) -> None:
        with session_scope() as s:  # the partial unique index uq_kurs_attempts_step makes a repeat a no-op
            row = insert(KursAttempt).values(learner_id=learner_id, kind=kind, ref=ref, result="done")
            s.execute(row.on_conflict_do_nothing())

    def count_since(self, learner_id: str, since: datetime) -> int:
        with session_scope() as s:
            return s.scalar(
                select(func.count()).where(
                    KursAttempt.learner_id == learner_id,
                    KursAttempt.kind.in_(PRACTICE_KINDS),
                    KursAttempt.created_at >= since,
                )
            )

    def count_on_item(self, learner_id: str, ref: str, part: str | None) -> int:
        with session_scope() as s:
            return s.scalar(
                select(func.count()).where(
                    KursAttempt.learner_id == learner_id,
                    KursAttempt.kind.in_(ANSWER_KINDS),
                    KursAttempt.ref == ref,
                    KursAttempt.part.is_(None) if part is None else KursAttempt.part == part,
                )
            )

    def history(self, learner_id: str) -> list[Attempt]:
        # shortcut: loads every row of the learner; aggregate in SQL once learners reach ~10 000 attempts.
        return self._rows(learner_id, PRACTICE_KINDS)

    def steps(self, learner_id: str) -> list[Attempt]:
        return self._rows(learner_id, STEP_KINDS)

    @staticmethod
    def _rows(learner_id: str, kinds: tuple[str, ...]) -> list[Attempt]:
        with session_scope() as s:
            rows = s.execute(
                select(
                    KursAttempt.kind, KursAttempt.ref, KursAttempt.part, KursAttempt.result, KursAttempt.created_at,
                    KursAttempt.answer,
                )
                .where(KursAttempt.learner_id == learner_id, KursAttempt.kind.in_(kinds))
                .order_by(KursAttempt.created_at.desc(), KursAttempt.id.desc())
            ).all()
        return [Attempt(*r) for r in rows]


class SqlLearnerDirectory:
    """Implements pensum.practice.application.ports.LearnerDirectory."""

    def status_of(self, learner_id: str) -> str | None:
        with session_scope() as s:
            return s.scalar(select(Learner.status).where(Learner.user_id == learner_id))
