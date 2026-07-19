"""An initial commit

Revision ID: 9541158050e8
Revises: 
Create Date: 2026-07-19 09:27:40.756944

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '9541158050e8'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('demotable',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    pass


def downgrade():
    op.drop_table('demotable')
    pass
