from datetime import date

from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from tjg_api.db.models import Base, DrawNumberModel, LotteryDrawModel, LotteryGameModel
from tjg_api.domain.draw_history import DRAW_HISTORY
from tjg_api.persistence.draw_repository import (
    DatabaseDrawHistoryRepository,
    list_persisted_draws,
    persist_draw_history,
    seed_lottery_games,
)


def test_seed_lottery_games_is_idempotent_and_preserves_rule_metadata():
    session_factory = _session_factory()

    with session_factory() as session:
        seed_lottery_games(session)
        seed_lottery_games(session)
        session.commit()

        games = session.scalars(select(LotteryGameModel).order_by(LotteryGameModel.code)).all()

    assert [game.code for game in games] == ["daily-cash", "lotto649", "super-lotto638"]
    assert games[0].main_max == 39
    assert games[1].special_number_type == "special"
    assert games[2].special_number_type == "second_area"


def test_persist_draw_history_is_idempotent_and_queryable():
    session_factory = _session_factory()

    with session_factory() as session:
        seed_lottery_games(session)
        persist_draw_history(session, DRAW_HISTORY)
        persist_draw_history(session, DRAW_HISTORY)
        session.commit()

        draw_count = session.scalar(select(func.count()).select_from(LotteryDrawModel))
        number_count = session.scalar(select(func.count()).select_from(DrawNumberModel))
        lotto_draws = list_persisted_draws(session, "lotto649")

    assert draw_count == 6
    assert number_count == 38
    assert [draw.draw_no for draw in lotto_draws] == ["113000002", "113000001"]
    assert lotto_draws[0].draw_date == date(2024, 1, 5)
    assert lotto_draws[0].main_numbers == (1, 6, 18, 29, 33, 47)
    assert lotto_draws[0].special_numbers == (12,)
    assert lotto_draws[0].source == "development-fixture"


def test_list_persisted_draws_filters_by_draw_no_date_range_and_limit():
    session_factory = _seeded_session_factory()

    with session_factory() as session:
        draws = list_persisted_draws(
            session,
            "lotto649",
            draw_no="113000001",
            date_from=date(2024, 1, 1),
            date_to=date(2024, 1, 3),
            limit=1,
        )

    assert len(draws) == 1
    assert draws[0].draw_no == "113000001"


def test_database_repository_reads_with_fresh_sessions():
    session_factory = _seeded_session_factory()
    repository = DatabaseDrawHistoryRepository(session_factory)

    draws = repository.list_draws("super-lotto638")

    assert [draw.draw_no for draw in draws] == ["113000002", "113000001"]
    assert draws[0].special_numbers == (8,)


def _seeded_session_factory() -> sessionmaker[Session]:
    session_factory = _session_factory()
    with session_factory() as session:
        seed_lottery_games(session)
        persist_draw_history(session, DRAW_HISTORY)
        session.commit()
    return session_factory


def _session_factory() -> sessionmaker[Session]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)
