"""add content column posts

Revision ID: 971b1e71bdc6
Revises: e3145ea5a676
Create Date: 2025-10-10 17:38:25.762376

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '971b1e71bdc6'
down_revision: Union[str, Sequence[str], None] = 'e3145ea5a676'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
    pass
