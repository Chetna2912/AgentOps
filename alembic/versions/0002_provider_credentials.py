"""encrypted provider credentials

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-19
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy import inspect
from sqlalchemy.dialects import postgresql

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not inspect(op.get_bind()).has_table("provider_credentials"):
        op.create_table(
            "provider_credentials",
            sa.Column("provider", sa.Text(), primary_key=True),
            sa.Column("ciphertext", sa.Text(), nullable=False),
            sa.Column("hint", sa.Text(), nullable=False),
            sa.Column("updated_by", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="SET NULL")),
            sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        )


def downgrade() -> None:
    op.drop_table("provider_credentials")
