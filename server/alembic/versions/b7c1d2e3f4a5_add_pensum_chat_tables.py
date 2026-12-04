"""add pensum chat tables

Revision ID: b7c1d2e3f4a5
Revises: e77c6f4aa012
Create Date: 2026-12-03 18:00:00.000000

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "b7c1d2e3f4a5"
down_revision: Union[str, None] = "e77c6f4aa012"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLES = ("pensum_chats", "pensum_chat_messages", "pensum_usage")


def upgrade() -> None:
    op.create_table(
        "pensum_chats",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("owner_user_id", sa.Text(), nullable=False),
        sa.Column("owner_role", sa.Text(), nullable=False),
        sa.Column("subject_id", sa.Text(), nullable=False),
        sa.Column("chapter_id", sa.Text(), nullable=False),
        sa.Column("title", sa.Text(), nullable=False),
        sa.Column("share_token", sa.Text(), nullable=True),
        sa.Column("shared_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("copied_from_chat_id", sa.Uuid(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("owner_role in ('teacher', 'student')", name=op.f("ck_pensum_chats_owner_role")),
        sa.ForeignKeyConstraint(
            ["copied_from_chat_id"],
            ["pensum_chats.id"],
            name=op.f("fk_pensum_chats_copied_from_chat_id_pensum_chats"),
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_pensum_chats")),
        sa.UniqueConstraint("share_token", name=op.f("uq_pensum_chats_share_token")),
    )
    op.create_index("ix_pensum_chats_owner_updated", "pensum_chats", ["owner_user_id", sa.text("updated_at desc")])

    op.create_table(
        "pensum_chat_messages",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("chat_id", sa.Uuid(), nullable=False),
        sa.Column("role", sa.Text(), nullable=False),
        sa.Column("content_md", sa.Text(), nullable=False),
        sa.Column("attachments", postgresql.JSONB(), server_default=sa.text("'[]'::jsonb"), nullable=False),
        sa.Column("input_tokens", sa.Integer(), nullable=True),
        sa.Column("output_tokens", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("role in ('user', 'assistant')", name=op.f("ck_pensum_chat_messages_role")),
        sa.ForeignKeyConstraint(
            ["chat_id"],
            ["pensum_chats.id"],
            name=op.f("fk_pensum_chat_messages_chat_id_pensum_chats"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_pensum_chat_messages")),
    )
    op.create_index("ix_pensum_chat_messages_chat_created", "pensum_chat_messages", ["chat_id", "created_at"])

    op.create_table(
        "pensum_usage",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("user_id", sa.Text(), nullable=False),
        sa.Column("input_tokens", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column("output_tokens", sa.Integer(), server_default=sa.text("0"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_pensum_usage")),
    )
    op.create_index("ix_pensum_usage_user_created", "pensum_usage", ["user_id", "created_at"])

    for table in TABLES:
        # CLAUDE.md: new tables need an explicit grant to service_role (and only to service_role).
        op.execute(f"grant select, insert, update, delete on public.{table} to service_role")
        # Never expose chats through the public Data API, even where new tables are auto-exposed.
        op.execute(f"revoke all on public.{table} from anon, authenticated")
        # Defence in depth: postgres and service_role bypass RLS; any other role sees nothing.
        op.execute(f"alter table public.{table} enable row level security")
    op.execute("grant usage, select on sequence public.pensum_usage_id_seq to service_role")


def downgrade() -> None:
    op.drop_index("ix_pensum_usage_user_created", table_name="pensum_usage")
    op.drop_table("pensum_usage")
    op.drop_index("ix_pensum_chat_messages_chat_created", table_name="pensum_chat_messages")
    op.drop_table("pensum_chat_messages")
    op.drop_index("ix_pensum_chats_owner_updated", table_name="pensum_chats")
    op.drop_table("pensum_chats")
