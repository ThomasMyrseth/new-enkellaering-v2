"""add kurs_email_log (signup email caps that survive account deletion)

Revision ID: e2f3a4b5c6d7
Revises: d1e2f3a4b5c6
Create Date: 2026-12-23 13:00:00.000000

The signup email caps used to count kurs_tokens, which cascade away when a learner deletes the account, so
sign up, send, delete, repeat got around them. This append-only log has no foreign key.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "e2f3a4b5c6d7"
down_revision: Union[str, None] = "d1e2f3a4b5c6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "kurs_email_log",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("ip_hash", sa.Text(), nullable=True),
        sa.Column("recipient_hash", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_kurs_email_log")),
    )
    op.create_index("ix_kurs_email_log_created", "kurs_email_log", ["created_at"])
    op.create_index("ix_kurs_email_log_recipient", "kurs_email_log", ["recipient_hash", "created_at"])
    # CLAUDE.md: new tables need an explicit grant to service_role (and only to service_role).
    op.execute("grant select, insert, update, delete on public.kurs_email_log to service_role")
    op.execute("revoke all on public.kurs_email_log from anon, authenticated")
    op.execute("alter table public.kurs_email_log enable row level security")


def downgrade() -> None:
    op.drop_index("ix_kurs_email_log_recipient", table_name="kurs_email_log")
    op.drop_index("ix_kurs_email_log_created", table_name="kurs_email_log")
    op.drop_table("kurs_email_log")
