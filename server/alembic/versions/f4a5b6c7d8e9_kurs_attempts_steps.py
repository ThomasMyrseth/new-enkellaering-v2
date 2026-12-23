"""kurs_attempts: lesson steps (video seen, rule read)

Revision ID: f4a5b6c7d8e9
Revises: e2f3a4b5c6d7
Create Date: 2026-12-24 12:00:00.000000

Allows `kind in ('video', 'rule')` rows with `result = 'done'` (POST /kurs/step) and adds the partial unique index
that makes a step idempotent. No new table, so no grant. Deploy order: run this before the backend that serves
/kurs/step, and deploy the backend before the frontend.

Downgrade deletes every video/rule row first (the old constraint would reject them), so it loses the learners'
video-seen and rule-read state.
"""
from typing import Sequence, Union

from alembic import op

revision: str = "f4a5b6c7d8e9"
down_revision: Union[str, None] = "e2f3a4b5c6d7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

OLD = (
    "(kind in ('mc', 'svar') and result in ('correct', 'wrong', 'unchecked'))"
    " or (kind = 'self' and result in ('fikk-det-til', 'delvis', 'ikke'))"
)
NEW = OLD + " or (kind in ('video', 'rule') and result = 'done')"


def upgrade() -> None:
    op.drop_constraint(op.f("ck_kurs_attempts_kind_result"), "kurs_attempts", type_="check")
    op.create_check_constraint(op.f("ck_kurs_attempts_kind_result"), "kurs_attempts", NEW)
    op.create_index(
        "uq_kurs_attempts_step",
        "kurs_attempts",
        ["learner_id", "kind", "ref"],
        unique=True,
        postgresql_where="kind in ('video','rule')",
    )


def downgrade() -> None:
    op.execute("DELETE FROM kurs_attempts WHERE kind in ('video','rule')")
    op.drop_index("uq_kurs_attempts_step", table_name="kurs_attempts")
    op.drop_constraint(op.f("ck_kurs_attempts_kind_result"), "kurs_attempts", type_="check")
    op.create_check_constraint(op.f("ck_kurs_attempts_kind_result"), "kurs_attempts", OLD)
