"""empty message

Revision ID: 8d5e37797135
Revises: b6ec35145890, e5d7764257ee
Create Date: 2025-12-27 11:18:52.496549

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8d5e37797135'
down_revision: Union[str, Sequence[str], None] = ('b6ec35145890', 'e5d7764257ee')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
