from __future__ import annotations

from datetime import UTC, date, datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    JSON,
    BigInteger,
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    false,
    text,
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
    recommendations: Mapped[list[RecommendationRecordModel]] = relationship(
        back_populates="game",
        cascade="all, delete-orphan",
    )


class UserModel(Base):
    __tablename__ = "users"
    __table_args__ = (
        Index("ix_users_role", "role"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(320), nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(String(512), nullable=False)
    display_name: Mapped[str | None] = mapped_column(String(128))
    role: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="member",
        server_default=text("'member'"),
    )
    is_email_verified: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default=false(),
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=true(),
    )
    age_confirmed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )
    terms_accepted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
        onupdate=_utc_now,
    )

    recommendations: Mapped[list[RecommendationRecordModel]] = relationship(
        back_populates="user",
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
    recommendation_results: Mapped[list[RecommendationResultModel]] = relationship(
        back_populates="draw",
        cascade="all, delete-orphan",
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


class RecommendationRecordModel(Base):
    __tablename__ = "recommendations"
    __table_args__ = (
        Index("ix_recommendations_user_created_at", "user_id", "created_at"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )
    game_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("lottery_games.id"),
        nullable=False,
    )
    target_draw_no: Mapped[str | None] = mapped_column(String(64))
    strategy: Mapped[str] = mapped_column(String(64), nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    numbers: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False)
    explanation: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    score: Mapped[float] = mapped_column(Float, nullable=False)
    feature_snapshot: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False)
    disclaimer: Mapped[str] = mapped_column(String(512), nullable=False)
    disclaimer_accepted: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=true(),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )

    user: Mapped[UserModel] = relationship(back_populates="recommendations")
    game: Mapped[LotteryGameModel] = relationship(back_populates="recommendations")
    results: Mapped[list[RecommendationResultModel]] = relationship(
        back_populates="recommendation",
        cascade="all, delete-orphan",
    )


class RecommendationResultModel(Base):
    __tablename__ = "recommendation_results"
    __table_args__ = (
        UniqueConstraint(
            "recommendation_id",
            "draw_id",
            name="uq_recommendation_results_recommendation_draw",
        ),
        CheckConstraint(
            "main_hit_count >= 0",
            name="ck_recommendation_results_main_hit_count_nonnegative",
        ),
        CheckConstraint(
            "special_hit_count >= 0",
            name="ck_recommendation_results_special_hit_count_nonnegative",
        ),
        CheckConstraint(
            "game_code <> ''",
            name="ck_recommendation_results_game_code_not_empty",
        ),
        CheckConstraint(
            "result_source <> ''",
            name="ck_recommendation_results_result_source_not_empty",
        ),
        Index(
            "ix_recommendation_results_recommendation_id",
            "recommendation_id",
        ),
        Index("ix_recommendation_results_draw_id", "draw_id"),
        Index("ix_recommendation_results_game_code", "game_code"),
        Index(
            "ix_recommendation_results_is_winning_checked_at",
            "is_winning",
            "checked_at",
        ),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    recommendation_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("recommendations.id"),
        nullable=False,
    )
    draw_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("lottery_draws.id"),
        nullable=False,
    )
    game_code: Mapped[str] = mapped_column(String(64), nullable=False)
    main_hit_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
    )
    special_hit_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
    )
    special_hit: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default=false(),
    )
    second_area_hit: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default=false(),
    )
    prize_tier: Mapped[str | None] = mapped_column(String(64))
    is_winning: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default=false(),
    )
    matched_main_numbers: Mapped[list[int]] = mapped_column(JSON, nullable=False)
    matched_special_numbers: Mapped[list[int]] = mapped_column(JSON, nullable=False)
    result_source: Mapped[str] = mapped_column(String(64), nullable=False)
    checked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )

    recommendation: Mapped[RecommendationRecordModel] = relationship(
        back_populates="results"
    )
    draw: Mapped[LotteryDrawModel] = relationship(back_populates="recommendation_results")


class ImportJobModel(Base):
    __tablename__ = "import_jobs"
    __table_args__ = (
        Index("ix_import_jobs_source_started_at", "source_id", "started_at"),
        Index("ix_import_jobs_status", "status"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    source_id: Mapped[str] = mapped_column(String(128), nullable=False)
    format_version: Mapped[str] = mapped_column(String(128), nullable=False)
    mode: Mapped[str] = mapped_column(String(32), nullable=False)
    source_checksum: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    total_rows: Mapped[int] = mapped_column(Integer, nullable=False)
    accepted_rows: Mapped[int] = mapped_column(Integer, nullable=False)
    rejected_rows: Mapped[int] = mapped_column(Integer, nullable=False)
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=_utc_now,
    )
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    summary: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False)

    rows: Mapped[list[ImportJobRowModel]] = relationship(
        back_populates="job",
        cascade="all, delete-orphan",
        order_by="ImportJobRowModel.row_number",
    )


class ImportJobRowModel(Base):
    __tablename__ = "import_job_rows"
    __table_args__ = (
        Index("ix_import_job_rows_job_status", "import_job_id", "status"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    import_job_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("import_jobs.id"),
        nullable=False,
    )
    row_number: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    game_code: Mapped[str | None] = mapped_column(String(64))
    draw_no: Mapped[str | None] = mapped_column(String(64))
    reason: Mapped[str | None] = mapped_column(String(512))

    job: Mapped[ImportJobModel] = relationship(back_populates="rows")
