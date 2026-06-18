"""recommendation result records

Revision ID: 20260618_0004
Revises: 20260618_0003
Create Date: 2026-06-18 00:00:00.000000
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = "20260618_0004"
down_revision: str | None = "20260618_0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "recommendation_results",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("recommendation_id", sa.Uuid(), nullable=False),
        sa.Column("draw_id", sa.Uuid(), nullable=False),
        sa.Column("game_code", sa.String(length=64), nullable=False),
        sa.Column(
            "main_hit_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),
        sa.Column(
            "special_hit_count",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),
        sa.Column(
            "special_hit",
            sa.Boolean(),
            server_default=sa.false(),
            nullable=False,
        ),
        sa.Column(
            "second_area_hit",
            sa.Boolean(),
            server_default=sa.false(),
            nullable=False,
        ),
        sa.Column("prize_tier", sa.String(length=64), nullable=True),
        sa.Column(
            "is_winning",
            sa.Boolean(),
            server_default=sa.false(),
            nullable=False,
        ),
        sa.Column("matched_main_numbers", sa.JSON(), nullable=False),
        sa.Column("matched_special_numbers", sa.JSON(), nullable=False),
        sa.Column("result_source", sa.String(length=64), nullable=False),
        sa.Column(
            "checked_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "main_hit_count >= 0",
            name="ck_recommendation_results_main_hit_count_nonnegative",
        ),
        sa.CheckConstraint(
            "special_hit_count >= 0",
            name="ck_recommendation_results_special_hit_count_nonnegative",
        ),
        sa.CheckConstraint(
            "game_code <> ''",
            name="ck_recommendation_results_game_code_not_empty",
        ),
        sa.CheckConstraint(
            "result_source <> ''",
            name="ck_recommendation_results_result_source_not_empty",
        ),
        sa.ForeignKeyConstraint(["draw_id"], ["lottery_draws.id"]),
        sa.ForeignKeyConstraint(["recommendation_id"], ["recommendations.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "recommendation_id",
            "draw_id",
            name="uq_recommendation_results_recommendation_draw",
        ),
    )
    op.create_index(
        "ix_recommendation_results_recommendation_id",
        "recommendation_results",
        ["recommendation_id"],
    )
    op.create_index(
        "ix_recommendation_results_draw_id",
        "recommendation_results",
        ["draw_id"],
    )
    op.create_index(
        "ix_recommendation_results_game_code",
        "recommendation_results",
        ["game_code"],
    )
    op.create_index(
        "ix_recommendation_results_is_winning_checked_at",
        "recommendation_results",
        ["is_winning", "checked_at"],
    )


def downgrade() -> None:
    op.drop_index(
        "ix_recommendation_results_is_winning_checked_at",
        table_name="recommendation_results",
    )
    op.drop_index(
        "ix_recommendation_results_game_code",
        table_name="recommendation_results",
    )
    op.drop_index(
        "ix_recommendation_results_draw_id",
        table_name="recommendation_results",
    )
    op.drop_index(
        "ix_recommendation_results_recommendation_id",
        table_name="recommendation_results",
    )
    op.drop_table("recommendation_results")
