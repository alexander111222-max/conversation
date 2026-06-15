"""fix role enum values to lowercase

Revision ID: c329c3e960f4
Revises: eecec895ccdb
Create Date: 2026-06-14 11:58:31.834820

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'c329c3e960f4'
down_revision: Union[str, Sequence[str], None] = 'eecec895ccdb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("ALTER TYPE role RENAME TO role_old")
    op.execute("CREATE TYPE role AS ENUM ('admin', 'employee')")
    op.execute("""
        ALTER TABLE users 
        ALTER COLUMN role TYPE role 
        USING (
            CASE role::text
                WHEN 'ADMIN' THEN 'admin'
                WHEN 'EMPLOYEE' THEN 'employee'
                ELSE 'employee'
            END
        )::role
    """)
    op.execute("DROP TYPE role_old")


def downgrade() -> None:
    op.execute("ALTER TYPE role RENAME TO role_old")
    op.execute("CREATE TYPE role AS ENUM ('ADMIN', 'EMPLOYEE')")
    op.execute("""
        ALTER TABLE users 
        ALTER COLUMN role TYPE role 
        USING (
            CASE role::text
                WHEN 'admin' THEN 'ADMIN'
                WHEN 'employee' THEN 'EMPLOYEE'
                ELSE 'EMPLOYEE'
            END
        )::role
    """)
    op.execute("DROP TYPE role_old")