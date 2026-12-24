"""add kurs tables (learners, kurs_attempts, kurs_tokens)

Revision ID: d1e2f3a4b5c6
Revises: c4d5e6f7a8b9
Create Date: 2026-12-23 12:00:00.000000

Deploy order: run this migration before deploying the backend that serves /kurs and the new /login.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "d1e2f3a4b5c6"
down_revision: Union[str, None] = "c4d5e6f7a8b9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLES = ("learners", "kurs_attempts", "kurs_tokens")


def upgrade() -> None:
    op.create_table(
        "learners",
        sa.Column("user_id", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("firstname_student", sa.Text(), nullable=False),
        sa.Column("lastname_student", sa.Text(), nullable=False),
        sa.Column("email_student", sa.Text(), nullable=False),
        sa.Column("phone_student", sa.Text(), nullable=True),
        sa.Column("birth_year", sa.Integer(), nullable=False),
        sa.Column("school_year", sa.Text(), nullable=False),
        sa.Column("subjects", postgresql.ARRAY(sa.Text()), server_default=sa.text("'{}'::text[]"), nullable=False),
        sa.Column("firstname_parent", sa.Text(), nullable=True),
        sa.Column("lastname_parent", sa.Text(), nullable=True),
        sa.Column("email_parent", sa.Text(), nullable=True),
        sa.Column("phone_parent", sa.Text(), nullable=True),
        sa.Column("tutored_child_name", sa.Text(), nullable=True),
        sa.Column("marketing_consent", sa.Boolean(), nullable=False),
        sa.Column("marketing_consent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("consent_text_version", sa.Text(), nullable=True),
        sa.Column("status", sa.Text(), nullable=False),
        sa.Column("linked_student_user_id", sa.Text(), nullable=True),
        sa.Column("link_confirmed_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("status in ('active', 'pending_parent')", name=op.f("ck_learners_status")),
        sa.ForeignKeyConstraint(
            ["linked_student_user_id"],
            ["students.user_id"],
            name=op.f("fk_learners_linked_student_user_id_students"),
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("user_id", name=op.f("pk_learners")),
    )
    op.create_index("ix_learners_linked_student_user_id", "learners", ["linked_student_user_id"])
    op.create_index(
        "ix_learners_pending_created",
        "learners",
        ["created_at"],
        postgresql_where=sa.text("status = 'pending_parent'"),
    )

    op.create_table(
        "kurs_attempts",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("learner_id", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("ref", sa.Text(), nullable=False),
        sa.Column("part", sa.Text(), nullable=True),
        sa.Column("answer", sa.Text(), nullable=True),
        sa.Column("result", sa.Text(), nullable=False),
        sa.CheckConstraint(
            "(kind in ('mc', 'svar') and result in ('correct', 'wrong', 'unchecked'))"
            " or (kind = 'self' and result in ('fikk-det-til', 'delvis', 'ikke'))",
            name=op.f("ck_kurs_attempts_kind_result"),
        ),
        sa.ForeignKeyConstraint(
            ["learner_id"], ["learners.user_id"], name=op.f("fk_kurs_attempts_learner_id_learners"), ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_kurs_attempts")),
    )
    op.create_index("ix_kurs_attempts_learner_created", "kurs_attempts", ["learner_id", "created_at"])

    op.create_table(
        "kurs_tokens",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("learner_id", sa.Text(), nullable=False),
        sa.Column("purpose", sa.Text(), nullable=False),
        sa.Column("token_hash", sa.Text(), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("used_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("requester_ip_hash", sa.Text(), nullable=True),
        sa.Column("link_student_user_id", sa.Text(), nullable=True),
        sa.CheckConstraint(
            "purpose in ('parent_consent', 'parent_link', 'parent_info')", name=op.f("ck_kurs_tokens_purpose")
        ),
        sa.ForeignKeyConstraint(
            ["learner_id"], ["learners.user_id"], name=op.f("fk_kurs_tokens_learner_id_learners"), ondelete="CASCADE"
        ),
        sa.ForeignKeyConstraint(
            ["link_student_user_id"],
            ["students.user_id"],
            name=op.f("fk_kurs_tokens_link_student_user_id_students"),
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_kurs_tokens")),
        sa.UniqueConstraint("token_hash", name=op.f("uq_kurs_tokens_token_hash")),
    )
    op.create_index("ix_kurs_tokens_learner_id", "kurs_tokens", ["learner_id"])
    op.create_index("ix_kurs_tokens_created", "kurs_tokens", ["created_at"])

    for table in TABLES:
        # CLAUDE.md: new tables need an explicit grant to service_role (and only to service_role).
        op.execute(f"grant select, insert, update, delete on public.{table} to service_role")
        # Minors' personal data: never expose it through the public Data API.
        op.execute(f"revoke all on public.{table} from anon, authenticated")
        op.execute(f"alter table public.{table} enable row level security")
    op.execute("grant usage, select on sequence public.kurs_attempts_id_seq to service_role")


def downgrade() -> None:
    op.drop_index("ix_kurs_tokens_created", table_name="kurs_tokens")
    op.drop_index("ix_kurs_tokens_learner_id", table_name="kurs_tokens")
    op.drop_table("kurs_tokens")
    op.drop_index("ix_kurs_attempts_learner_created", table_name="kurs_attempts")
    op.drop_table("kurs_attempts")
    op.drop_index("ix_learners_pending_created", table_name="learners")
    op.drop_index("ix_learners_linked_student_user_id", table_name="learners")
    op.drop_table("learners")
