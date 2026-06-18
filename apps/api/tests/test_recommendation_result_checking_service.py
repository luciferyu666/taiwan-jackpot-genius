from __future__ import annotations

import inspect
from datetime import date
from uuid import UUID

from sqlalchemy import create_engine, select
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
from tjg_api.domain.result_checking import (
    ResultCheckingService,
    ResultCheckingValidationError,
)
from tjg_api.persistence.draw_repository import persist_draw_history, seed_lottery_games
from tjg_api.persistence.recommendation_results import (
    RecommendationResultPersistenceError,
    RecommendationResultsRepository,
)
from tjg_api.services.recommendation_result_checking import (
    RecommendationResultCheckingService,
)


def test_check_and_persist_losing_result():
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="daily-cash",
            draw_no="113001001",
            draw_date=date(2026, 6, 18),
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
            source="test-fixture",
        )
        recommendation_id, draw_id = _seed_recommendation_and_draw(
            session,
            draw=draw,
            main_numbers=(6, 7, 8, 9, 10),
            special_numbers=None,
        )
        service = RecommendationResultCheckingService()

        stored = service.check_and_persist(
            repository=RecommendationResultsRepository(session),
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code="daily-cash",
            recommendation_main_numbers=(6, 7, 8, 9, 10),
            recommendation_special_numbers=None,
            draw_no=draw.draw_no,
            draw_date=draw.draw_date,
            draw_main_numbers=draw.main_numbers,
            draw_special_numbers=draw.special_numbers,
            draw_source=draw.source,
            result_source="manual",
        )

    assert stored.game_code == "daily-cash"
    assert stored.main_hit_count == 0
    assert stored.special_hit is False
    assert stored.second_area_hit is False
    assert stored.prize_tier is None
    assert stored.is_winning is False
    assert stored.result_source == "manual"


def test_check_and_persist_winning_lotto_result_preserves_special_hit():
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="lotto649",
            draw_no="113001002",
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

        stored = RecommendationResultCheckingService().check_and_persist(
            repository=RecommendationResultsRepository(session),
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code="lotto649",
            recommendation_main_numbers=(1, 2, 3, 4, 5, 7),
            recommendation_special_numbers=None,
            draw_no=draw.draw_no,
            draw_date=draw.draw_date,
            draw_main_numbers=draw.main_numbers,
            draw_special_numbers=draw.special_numbers,
            draw_source=draw.source,
            result_source="manual",
        )

    assert stored.main_hit_count == 5
    assert stored.special_hit is True
    assert stored.second_area_hit is False
    assert stored.prize_tier == "lotto649-2"
    assert stored.is_winning is True


def test_check_and_persist_super_lotto_result_preserves_second_area_hit():
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="super-lotto638",
            draw_no="113001003",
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

        stored = RecommendationResultCheckingService().check_and_persist(
            repository=RecommendationResultsRepository(session),
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code="super-lotto638",
            recommendation_main_numbers=(1, 2, 3, 4, 5, 6),
            recommendation_special_numbers=(8,),
            draw_no=draw.draw_no,
            draw_date=draw.draw_date,
            draw_main_numbers=draw.main_numbers,
            draw_special_numbers=draw.special_numbers,
            draw_source=draw.source,
            result_source="manual-check",
        )

    assert stored.main_hit_count == 6
    assert stored.special_hit is False
    assert stored.second_area_hit is True
    assert stored.prize_tier == "super-lotto638-1"
    assert stored.result_source == "manual-check"


def test_check_and_persist_rejects_unsupported_game_code():
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="daily-cash",
            draw_no="113001004",
            draw_date=date(2026, 6, 18),
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
            source="test-fixture",
        )
        recommendation_id, draw_id = _seed_recommendation_and_draw(
            session,
            draw=draw,
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
        )

        try:
            RecommendationResultCheckingService().check_and_persist(
                repository=RecommendationResultsRepository(session),
                recommendation_id=recommendation_id,
                draw_id=draw_id,
                game_code="unsupported-game",
                recommendation_main_numbers=(1, 2, 3, 4, 5),
                recommendation_special_numbers=None,
                draw_no=draw.draw_no,
                draw_date=draw.draw_date,
                draw_main_numbers=draw.main_numbers,
                draw_special_numbers=draw.special_numbers,
                draw_source=draw.source,
                result_source="manual",
            )
        except ResultCheckingValidationError as exc:
            assert "Unsupported game code" in str(exc)
        else:
            raise AssertionError("Unsupported game code was accepted.")


def test_check_and_persist_rejects_duplicate_recommendation_draw_pair():
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="daily-cash",
            draw_no="113001005",
            draw_date=date(2026, 6, 18),
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
            source="test-fixture",
        )
        recommendation_id, draw_id = _seed_recommendation_and_draw(
            session,
            draw=draw,
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
        )
        service = RecommendationResultCheckingService()
        repository = RecommendationResultsRepository(session)

        service.check_and_persist(
            repository=repository,
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code="daily-cash",
            recommendation_main_numbers=(1, 2, 3, 4, 5),
            recommendation_special_numbers=None,
            draw_no=draw.draw_no,
            draw_date=draw.draw_date,
            draw_main_numbers=draw.main_numbers,
            draw_special_numbers=draw.special_numbers,
            draw_source=draw.source,
            result_source="manual",
        )

        try:
            service.check_and_persist(
                repository=repository,
                recommendation_id=recommendation_id,
                draw_id=draw_id,
                game_code="daily-cash",
                recommendation_main_numbers=(1, 2, 3, 4, 5),
                recommendation_special_numbers=None,
                draw_no=draw.draw_no,
                draw_date=draw.draw_date,
                draw_main_numbers=draw.main_numbers,
                draw_special_numbers=draw.special_numbers,
                draw_source=draw.source,
                result_source="manual",
            )
        except RecommendationResultPersistenceError as exc:
            assert "already exists" in str(exc)
        else:
            raise AssertionError("Duplicate check-and-persist was accepted.")


def test_service_uses_provided_repository_without_production_database_dependency(
    monkeypatch,
):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql+psycopg://forbidden:forbidden@production.invalid/tjg",
    )
    session_factory = _session_factory()

    with session_factory() as session:
        draw = LotteryDraw(
            game_code="daily-cash",
            draw_no="113001006",
            draw_date=date(2026, 6, 18),
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
            source="test-fixture",
        )
        recommendation_id, draw_id = _seed_recommendation_and_draw(
            session,
            draw=draw,
            main_numbers=(1, 2, 3, 4, 5),
            special_numbers=None,
        )

        stored = RecommendationResultCheckingService().check_and_persist(
            repository=RecommendationResultsRepository(session),
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code="daily-cash",
            recommendation_main_numbers=(1, 2, 3, 4, 5),
            recommendation_special_numbers=None,
            draw_no=draw.draw_no,
            draw_date=draw.draw_date,
            draw_main_numbers=draw.main_numbers,
            draw_special_numbers=draw.special_numbers,
            draw_source=draw.source,
            result_source="local-test",
        )

    assert stored.recommendation_id == recommendation_id
    assert stored.result_source == "local-test"


def test_result_checking_service_remains_persistence_independent():
    source = inspect.getsource(ResultCheckingService)

    assert "RecommendationResultsRepository" not in source
    assert "RecommendationResultModel" not in source
    assert "Session" not in source


def test_orchestration_service_does_not_require_api_or_member_ownership_inputs():
    source = inspect.getsource(RecommendationResultCheckingService)
    signature = inspect.signature(RecommendationResultCheckingService.check_and_persist)

    assert "FastAPI" not in source
    assert "APIRouter" not in source
    assert "Depends" not in source
    assert "user_id" not in signature.parameters
    assert "owner_id" not in signature.parameters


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


def _session_factory() -> sessionmaker[Session]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)
