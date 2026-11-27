"""add_dispatch_events_and_cycle_times

Revision ID: 6b840130bdc7
Revises: 54104b9e228f
Create Date: 2026-03-03 18:55:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '6b840130bdc7'
down_revision: Union[str, None] = '54104b9e228f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    # Add cycle times to dispatches
    op.add_column('dispatches', sa.Column('loaded_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('dispatches', sa.Column('departed_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('dispatches', sa.Column('arrived_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('dispatches', sa.Column('unloaded_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('dispatches', sa.Column('returned_at', sa.DateTime(timezone=True), nullable=True))

    # Create dispatch_events table
    op.create_table('dispatch_events',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('tenant_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('created_by', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('updated_by', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('row_version', sa.BigInteger(), nullable=False, default=1),
        sa.Column('dispatch_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('event_type', sa.String(length=50), nullable=False),
        sa.Column('latitude', sa.Float(), nullable=True),
        sa.Column('longitude', sa.Float(), nullable=True),
        sa.Column('timestamp', sa.DateTime(timezone=True), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(['dispatch_id'], ['dispatches.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_dispatch_events_event_type'), 'dispatch_events', ['event_type'], unique=False)
    op.create_index(op.f('ix_dispatch_events_tenant_id'), 'dispatch_events', ['tenant_id'], unique=False)
    op.create_index(op.f('ix_dispatch_events_timestamp'), 'dispatch_events', ['timestamp'], unique=False)

def downgrade() -> None:
    op.drop_index(op.f('ix_dispatch_events_timestamp'), table_name='dispatch_events')
    op.drop_index(op.f('ix_dispatch_events_tenant_id'), table_name='dispatch_events')
    op.drop_index(op.f('ix_dispatch_events_event_type'), table_name='dispatch_events')
    op.drop_table('dispatch_events')

    op.drop_column('dispatches', 'returned_at')
    op.drop_column('dispatches', 'unloaded_at')
    op.drop_column('dispatches', 'arrived_at')
    op.drop_column('dispatches', 'departed_at')
    op.drop_column('dispatches', 'loaded_at')
