from __future__ import annotations

from datetime import UTC, date, datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    BigInteger,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    true,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.types import Uuid


def _utc_now() -> datetime:
    return datetime.now(UTC)


class Base(DeclarativeBase):
    pass


class LotteryGameModel(Base):
    __tablename__ = "lottery_games"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    code: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    main_number_type: Mapped[str] = mapped_column(String(32), nullable=False)
    main_name: Mapped[str] = mapped_column(String(64), nullable=False)
    main_min: Mapped[int] = mapped_column(Integer, nullable=False)
    main_max: Mapped[int] = mapped_column(Integer, nullable=False)
    main_pick_count: Mapped[int] = mapped_column(Integer, nullable=False)
    special_number_type: Mapped[str | None] = mapped_column(String(32))
    special_name: Mapped[str | None] = mapped_column(String(64))
    special_min: Mapped[int | None] = mapped_column(Integer)
    special_max: Mapped[int | None] = mapped_column(Integer)
    special_pick_count: Mapped[int | None] = mapped_column(Integer)
    special_is_player_selected: Mapped[bool | None] = mapped_column(Boolean)
    special_allow_overlap_with_main: Mapped[bool | None] = mapped_column(Boolean)
    jackpot_combinations: Mapped[int] = mapped_column(Integer, nullable=False)
    ticket_price: Mapped[int | None] = mapped_column(Integer)
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=true(),
    )

    draws: Mapped[list[LotteryDrawModel]] = relationship(
        back_populates="game",
        cascade="all, delete-orphan",
    )


class LotteryDrawModel(Base):
    __tablename__ = "lottery_draws"
    __table_args__ = (
        UniqueConstraint("game_id", "draw_no", name="uq_lottery_draws_game_draw_no"),
        Index("ix_lottery_draws_game_date", "game_id", "draw_date"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    game_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("lottery_games.id"),
        nullable=False,
    )
    draw_no: Mapped[str] = mapped_column(String(64), nullable=False)
    draw_date: Mapped[date] = mapped_column(Date, nullable=False)
    sales_amount: Mapped[int | None] = mapped_column(BigInteger)
    sales_count: Mapped[int | None] = mapped_column(BigInteger)
    total_prize: Mapped[int | None] = mapped_column(BigInteger)
    source: Mapped[str] = mapped_column(String(128), nullable=False)
    imported_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )

    game: Mapped[LotteryGameModel] = relationship(back_populates="draws")
    numbers: Mapped[list[DrawNumberModel]] = relationship(
        back_populates="draw",
        cascade="all, delete-orphan",
        order_by="DrawNumberModel.display_order",
    )


class DrawNumberModel(Base):
    __tablename__ = "draw_numbers"
    __table_args__ = (
        UniqueConstraint(
            "draw_id",
            "number_type",
            "number_value",
            name="uq_draw_numbers_draw_type_value",
        ),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    draw_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("lottery_draws.id"),
        nullable=False,
    )
    number_type: Mapped[str] = mapped_column(String(32), nullable=False)
    number_value: Mapped[int] = mapped_column(Integer, nullable=False)
    display_order: Mapped[int] = mapped_column(Integer, nullable=False)

    draw: Mapped[LotteryDrawModel] = relationship(back_populates="numbers")
