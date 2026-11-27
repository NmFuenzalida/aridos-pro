"""create initial empresas table

Revision ID: 0001_init_empresas
Revises:
Create Date: 2026-02-10 20:10:00
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0001_init_empresas"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "empresas",
        sa.Column("razon_social", sa.String(length=180), nullable=False),
        sa.Column("rut", sa.String(length=12), nullable=False),
        sa.Column("estado", sa.String(length=20), nullable=False),
        sa.Column("plan", sa.String(length=30), nullable=False),
        sa.Column("timezone", sa.String(length=50), nullable=False),
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("tenant_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("updated_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_empresas")),
    )
    op.create_index(op.f("ix_empresas_tenant_id"), "empresas", ["tenant_id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_empresas_tenant_id"), table_name="empresas")
    op.drop_table("empresas")
