"""change the barcode field int to str

Revision ID: 322980b7c794
Revises: 0cee74c6811e
Create Date: 2026-12-09 16:11:37.474667

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '322980b7c794'
down_revision: Union[str, Sequence[str], None] = '0cee74c6811e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
