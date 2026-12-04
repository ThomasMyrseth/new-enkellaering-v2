"""add pensum (what the lesson covered) to classes

Revision ID: c4d5e6f7a8b9
Revises: b7c1d2e3f4a5
Create Date: 2026-12-04 12:00:00.000000

Nullable with no default and no backfill: existing lessons stay NULL ("not recorded"), and code that never
selects the column keeps working. Run this before deploying the backend that maps the column.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "c4d5e6f7a8b9"
down_revision: Union[str, None] = "b7c1d2e3f4a5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "classes",
        sa.Column(
            "pensum",
            postgresql.JSONB(),
            nullable=True,
            comment="Rules the teacher ticked for this lesson: [{subject_id, chapter_id, topic_id, rule_id, subject, chapter, topic, rule}]",
        ),
    )


def downgrade() -> None:
    op.drop_column("classes", "pensum")
