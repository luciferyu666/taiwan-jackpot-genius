"""initial persistence schema

Revision ID: 20260617_0001
Revises:
Create Date: 2026-06-17 00:00:00.000000
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = "20260617_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "lottery_games",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=128), nullable=False),
        sa.Column("main_number_type", sa.String(length=32), nullable=False),
        sa.Column("main_name", sa.String(length=64), nullable=False),
        sa.Column("main_min", sa.Integer(), nullable=False),
        sa.Column("main_max", sa.Integer(), nullable=False),
        sa.Column("main_pick_count", sa.Integer(), nullable=False),
        sa.Column("special_number_type", sa.String(length=32), nullable=True),
        sa.Column("special_name", sa.String(length=64), nullable=True),
        sa.Column("special_min", sa.Integer(), nullable=True),
        sa.Column("special_max", sa.Integer(), nullable=True),
        sa.Column("special_pick_count", sa.Integer(), nullable=True),
        sa.Column("special_is_player_selected", sa.Boolean(), nullable=True),
        sa.Column("special_allow_overlap_with_main", sa.Boolean(), nullable=True),
        sa.Column("jackpot_combinations", sa.Integer(), nullable=False),
        sa.Column("ticket_price", sa.Integer(), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.true(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("code"),
    )
    op.create_table(
        "lottery_draws",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("game_id", sa.Uuid(), nullable=False),
        sa.Column("draw_no", sa.String(length=64), nullable=False),
        sa.Column("draw_date", sa.Date(), nullable=False),
        sa.Column("sales_amount", sa.BigInteger(), nullable=True),
        sa.Column("sales_count", sa.BigInteger(), nullable=True),
        sa.Column("total_prize", sa.BigInteger(), nullable=True),
        sa.Column("source", sa.String(length=128), nullable=False),
        sa.Column(
            "imported_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["game_id"], ["lottery_games.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("game_id", "draw_no", name="uq_lottery_draws_game_draw_no"),
    )
    op.create_index(
        "ix_lottery_draws_game_date",
        "lottery_draws",
        ["game_id", "draw_date"],
    )
    op.create_table(
        "draw_numbers",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("draw_id", sa.Uuid(), nullable=False),
        sa.Column("number_type", sa.String(length=32), nullable=False),
        sa.Column("number_value", sa.Integer(), nullable=False),
        sa.Column("display_order", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["draw_id"], ["lottery_draws.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "draw_id",
            "number_type",
            "number_value",
            name="uq_draw_numbers_draw_type_value",
        ),
    )


def downgrade() -> None:
    op.drop_table("draw_numbers")
    op.drop_index("ix_lottery_draws_game_date", table_name="lottery_draws")
    op.drop_table("lottery_draws")
    op.drop_table("lottery_games")
