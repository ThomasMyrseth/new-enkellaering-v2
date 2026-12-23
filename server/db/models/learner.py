"""Free course (/kurs) accounts. Not tutoring customers: those are `students`. Routes: server_routes/kurs.py."""

import datetime
import uuid

from sqlalchemy import BigInteger, Boolean, CheckConstraint, DateTime, ForeignKey, Index, Integer, Text, Uuid, text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from db.models.base import Base

SELF_RATINGS = ("fikk-det-til", "delvis", "ikke")


class Learner(Base):
    __tablename__ = "learners"
    __table_args__ = (
        CheckConstraint("status in ('active', 'pending_parent')", name="status"),
        Index("ix_learners_linked_student_user_id", "linked_student_user_id"),
        # cleanup of unconsented accounts after 14 days
        Index("ix_learners_pending_created", "created_at", postgresql_where=text("status = 'pending_parent'")),
    )

    user_id: Mapped[str] = mapped_column(Text, primary_key=True)  # Firebase uid
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    firstname_student: Mapped[str] = mapped_column(Text, nullable=False)
    lastname_student: Mapped[str] = mapped_column(Text, nullable=False)
    email_student: Mapped[str] = mapped_column(Text, nullable=False)
    phone_student: Mapped[str | None] = mapped_column(Text)
    birth_year: Mapped[int] = mapped_column(Integer, nullable=False)
    school_year: Mapped[str] = mapped_column(Text, nullable=False)
    subjects: Mapped[list[str]] = mapped_column(ARRAY(Text), nullable=False, server_default=text("'{}'::text[]"))
    # Parent fields are null after the parent clicks «ikke meg / slett» in the information email.
    firstname_parent: Mapped[str | None] = mapped_column(Text)
    lastname_parent: Mapped[str | None] = mapped_column(Text)
    email_parent: Mapped[str | None] = mapped_column(Text)
    phone_parent: Mapped[str | None] = mapped_column(Text)
    tutored_child_name: Mapped[str | None] = mapped_column(Text)
    marketing_consent: Mapped[bool] = mapped_column(Boolean, nullable=False)
    marketing_consent_at: Mapped[datetime.datetime | None] = mapped_column(DateTime(timezone=True))
    consent_text_version: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text, nullable=False)
    linked_student_user_id: Mapped[str | None] = mapped_column(
        Text, ForeignKey("students.user_id", ondelete="SET NULL")
    )
    link_confirmed_at: Mapped[datetime.datetime | None] = mapped_column(DateTime(timezone=True))


class KursAttempt(Base):
    """Append-only: one row per answer or self-rating, and one per lesson step (video seen, rule read). Progress is
    computed from the answer and self-rating rows; step rows only feed «Fortsett», recent and activity."""

    __tablename__ = "kurs_attempts"
    __table_args__ = (
        CheckConstraint(
            "(kind in ('mc', 'svar') and result in ('correct', 'wrong', 'unchecked'))"
            f" or (kind = 'self' and result in {SELF_RATINGS!r})"
            " or (kind in ('video', 'rule') and result = 'done')",
            name="kind_result",
        ),
        Index("ix_kurs_attempts_learner_created", "learner_id", "created_at"),
        # a lesson step (POST /kurs/step) is stored once per learner, kind and rule ref
        Index(
            "uq_kurs_attempts_step", "learner_id", "kind", "ref", unique=True,
            postgresql_where=text("kind in ('video','rule')"),
        ),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    learner_id: Mapped[str] = mapped_column(
        Text, ForeignKey("learners.user_id", ondelete="CASCADE"), nullable=False
    )
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    ref: Mapped[str] = mapped_column(Text, nullable=False)  # task or question id, starts with the subject id
    part: Mapped[str | None] = mapped_column(Text)
    answer: Mapped[str | None] = mapped_column(Text)
    result: Mapped[str] = mapped_column(Text, nullable=False)


class KursToken(Base):
    """One-time email links. Only the sha256 of the token is stored."""

    __tablename__ = "kurs_tokens"
    __table_args__ = (
        CheckConstraint("purpose in ('parent_consent', 'parent_link', 'parent_info')", name="purpose"),
        Index("ix_kurs_tokens_learner_id", "learner_id"),
        Index("ix_kurs_tokens_created", "created_at"),  # hourly email caps
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    learner_id: Mapped[str] = mapped_column(
        Text, ForeignKey("learners.user_id", ondelete="CASCADE"), nullable=False
    )
    purpose: Mapped[str] = mapped_column(Text, nullable=False)
    token_hash: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    expires_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[datetime.datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    requester_ip_hash: Mapped[str | None] = mapped_column(Text)  # keyed hash of the signup IP, for the per-IP cap
    # parent_link only: the tutoring family the learner is linked to when the link is confirmed
    link_student_user_id: Mapped[str | None] = mapped_column(
        Text, ForeignKey("students.user_id", ondelete="SET NULL")
    )


class KursEmailLog(Base):
    """One row per signup email sent. Append-only, no foreign key: deleting an account must not reset the caps."""

    __tablename__ = "kurs_email_log"
    __table_args__ = (
        Index("ix_kurs_email_log_created", "created_at"),
        Index("ix_kurs_email_log_recipient", "recipient_hash", "created_at"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    ip_hash: Mapped[str | None] = mapped_column(Text)  # None for own-address emails, which never count toward caps
    recipient_hash: Mapped[str] = mapped_column(Text, nullable=False)
