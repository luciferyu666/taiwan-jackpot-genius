from __future__ import annotations

from datetime import date
from pathlib import Path
from uuid import UUID

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.db.models import (
    Base,
    LotteryDrawModel,
    LotteryGameModel,
    RecommendationRecordModel,
    UserModel,
)
from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.result_checking import ResultCheck, ResultCheckingService
from tjg_api.persistence.draw_repository import persist_draw_history, seed_lottery_games
from tjg_api.persistence.recommendation_results import (
    RecommendationResultPersistenceError,
    RecommendationResultsRepository,
)


def test_create_and_retrieve_recommendation_result_persists_result_fields():
    session_factory = _session_factory()

    with session_factory() as session:
        recommendation_id, draw_id, result = _seed_lotto_recommendation_check(session)
        original_result = _result_snapshot(result)
        repository = RecommendationResultsRepository(session)

        stored = repository.create(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            result=result,
            result_source="manual",
        )
        session.commit()
        result_id = stored.id

        by_id = repository.get_by_id(result_id)
        by_recommendation = repository.list_by_recommendation_id(recommendation_id)
        by_pair = repository.get_by_recommendation_and_draw(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
        )

    assert by_id is not None
    assert by_pair is not None
    assert by_id.id == result_id
    assert by_recommendation == [by_id]
    assert by_pair.id == result_id
    assert by_id.recommendation_id == recommendation_id
    assert by_id.draw_id == draw_id
    assert by_id.game_code == "lotto649"
    assert by_id.main_hit_count == 5
    assert by_id.special_hit is True
    assert by_id.second_area_hit is False
    assert by_id.prize_tier == "lotto649-2"
    assert by_id.is_winning is True
    assert by_id.result_source == "manual"
    assert by_id.checked_at is not None
    assert by_id.created_at is not None
    assert _result_snapshot(result) == original_result


def test_create_super_lotto_result_persists_second_area_hit():
    session_factory = _session_factory()

    with session_factory() as session:
        recommendation_id, draw_id, result = _seed_super_lotto_recommendation_check(
            session
        )
        repository = RecommendationResultsRepository(session)

        stored = repository.create(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            result=result,
            result_source="manual",
        )
        session.commit()

        by_id = repository.get_by_id(stored.id)

    assert by_id is not None
    assert by_id.game_code == "super-lotto638"
    assert by_id.main_hit_count == 6
    assert by_id.special_hit is False
    assert by_id.second_area_hit is True
    assert by_id.prize_tier == "super-lotto638-1"
    assert by_id.is_winning is True


def test_duplicate_recommendation_draw_result_is_rejected():
    session_factory = _session_factory()

    with session_factory() as session:
        recommendation_id, draw_id, result = _seed_lotto_recommendation_check(session)
        repository = RecommendationResultsRepository(session)
        repository.create(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            result=result,
            result_source="manual",
        )
        session.commit()

        try:
            repository.create(
                recommendation_id=recommendation_id,
                draw_id=draw_id,
                result=result,
                result_source="manual",
            )
        except RecommendationResultPersistenceError as exc:
            assert "already exists" in str(exc)
        else:
            raise AssertionError("Duplicate recommendation/draw result was accepted.")


def test_repository_uses_provided_session_without_production_database_dependency(
    monkeypatch,
):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql+psycopg://forbidden:forbidden@production.invalid/tjg",
    )
    session_factory = _session_factory()

    with session_factory() as session:
        recommendation_id, draw_id, result = _seed_lotto_recommendation_check(session)
        repository = RecommendationResultsRepository(session)

        stored = repository.create(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            result=result,
            result_source="manual",
        )

    assert stored.recommendation_id == recommendation_id
    assert stored.draw_id == draw_id


def test_recommendation_results_migration_works_in_local_test_db(tmp_path, monkeypatch):
    database_path = tmp_path / "migration-test.sqlite"
    database_url = f"sqlite+pysqlite:///{database_path.as_posix()}"
    monkeypatch.setenv("DATABASE_URL", database_url)

    alembic_config = Config(str(Path("apps/api/alembic.ini").resolve()))
    command.upgrade(alembic_config, "head")

    engine = create_engine(database_url)
    inspector = inspect(engine)
    columns = {
        column["name"]
        for column in inspector.get_columns("recommendation_results")
    }
    indexes = {
        index["name"]
        for index in inspector.get_indexes("recommendation_results")
    }
    unique_constraints = {
        constraint["name"]
        for constraint in inspector.get_unique_constraints("recommendation_results")
    }

    assert "recommendation_results" in inspector.get_table_names()
    assert {
        "id",
        "recommendation_id",
        "draw_id",
        "game_code",
        "main_hit_count",
        "special_hit",
        "second_area_hit",
        "prize_tier",
        "is_winning",
        "result_source",
        "checked_at",
        "created_at",
    }.issubset(columns)
    assert "ix_recommendation_results_recommendation_id" in indexes
    assert "ix_recommendation_results_draw_id" in indexes
    assert "ix_recommendation_results_game_code" in indexes
    assert "uq_recommendation_results_recommendation_draw" in unique_constraints


def _seed_lotto_recommendation_check(
    session: Session,
) -> tuple[UUID, UUID, ResultCheck]:
    draw = LotteryDraw(
        game_code="lotto649",
        draw_no="113000901",
        draw_date=date(2026, 6, 18),
        main_numbers=(1, 2, 3, 4, 5, 6),
        special_numbers=(7,),
        source="test-fixture",
    )
    recommendation_id, draw_id = _seed_recommendation_and_draw(
        session,
        draw=draw,
        main_numbers=(1, 2, 3, 4, 5, 7),
        special_numbers=None,
    )
    result = ResultCheckingService().check(
        game_code="lotto649",
        selected_main_numbers=(1, 2, 3, 4, 5, 7),
        selected_special_numbers=None,
        draw=draw,
    )
    return recommendation_id, draw_id, result


def _seed_super_lotto_recommendation_check(
    session: Session,
) -> tuple[UUID, UUID, ResultCheck]:
    draw = LotteryDraw(
        game_code="super-lotto638",
        draw_no="113000902",
        draw_date=date(2026, 6, 18),
        main_numbers=(1, 2, 3, 4, 5, 6),
        special_numbers=(8,),
        source="test-fixture",
    )
    recommendation_id, draw_id = _seed_recommendation_and_draw(
        session,
        draw=draw,
        main_numbers=(1, 2, 3, 4, 5, 6),
        special_numbers=(8,),
    )
    result = ResultCheckingService().check(
        game_code="super-lotto638",
        selected_main_numbers=(1, 2, 3, 4, 5, 6),
        selected_special_numbers=(8,),
        draw=draw,
    )
    return recommendation_id, draw_id, result


def _seed_recommendation_and_draw(
    session: Session,
    *,
    draw: LotteryDraw,
    main_numbers: tuple[int, ...],
    special_numbers: tuple[int, ...] | None,
) -> tuple[UUID, UUID]:
    seed_lottery_games(session)
    user = UserModel(
        email=f"{draw.draw_no}@example.test",
        password_hash="test-only-password-hash",
        role="member",
    )
    session.add(user)
    persist_draw_history(session, [draw])
    game = session.scalar(
        select(LotteryGameModel).where(LotteryGameModel.code == draw.game_code)
    )
    draw_model = session.scalar(
        select(LotteryDrawModel)
        .join(LotteryDrawModel.game)
        .where(
            LotteryGameModel.code == draw.game_code,
            LotteryDrawModel.draw_no == draw.draw_no,
        )
    )
    assert game is not None
    assert draw_model is not None
    recommendation = RecommendationRecordModel(
        user=user,
        game=game,
        target_draw_no=draw.draw_no,
        strategy="balanced",
        model_version="rules-v0.1.0",
        numbers={
            "mainNumbers": list(main_numbers),
            "specialNumbers": (
                list(special_numbers) if special_numbers is not None else None
            ),
        },
        explanation=["test fixture recommendation"],
        score=0.5,
        feature_snapshot={"source": "test"},
        disclaimer="推薦號碼僅供娛樂與資料分析參考，不保證中獎。",
        disclaimer_accepted=True,
    )
    session.add(recommendation)
    session.flush()
    return recommendation.id, draw_model.id


def _result_snapshot(result: ResultCheck) -> tuple[object, ...]:
    return (
        result.game_code,
        result.draw_no,
        result.is_winning,
        result.main_hit_count,
        result.special_hit_count,
        result.matched_main_numbers,
        result.matched_special_numbers,
        result.prize_tier.code if result.prize_tier else None,
        result.disclaimer,
        result.validation_warnings,
    )


def _session_factory() -> sessionmaker[Session]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)
