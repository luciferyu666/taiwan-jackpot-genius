from __future__ import annotations

import os
from collections.abc import Sequence
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload, sessionmaker

from tjg_api.db.models import DrawNumberModel, LotteryDrawModel, LotteryGameModel
from tjg_api.db.session import create_session_factory
from tjg_api.domain.draw_history import DrawHistoryValidationError, LotteryDraw
from tjg_api.domain.game_rules import GameRule, get_game_rule, list_game_rules


class DatabaseDrawHistoryRepository:
    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def list_draws(
        self,
        game_code: str,
        *,
        draw_no: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
    ) -> list[LotteryDraw]:
        with self._session_factory() as session:
            return list_persisted_draws(
                session,
                game_code,
                draw_no=draw_no,
                date_from=date_from,
                date_to=date_to,
                limit=limit,
            )


def build_draw_history_repository_from_env() -> DatabaseDrawHistoryRepository | None:
    backend = os.environ.get("TJG_DRAW_HISTORY_BACKEND", "fixture").strip().lower()
    if backend in {"", "fixture"}:
        return None
    if backend != "database":
        raise DrawHistoryValidationError(f"Unsupported draw history backend: {backend}.")

    return DatabaseDrawHistoryRepository(create_session_factory())


def seed_lottery_games(
    session: Session,
    game_rules: Sequence[GameRule] | None = None,
) -> dict[str, LotteryGameModel]:
    rules = list(game_rules) if game_rules is not None else list_game_rules()
    game_by_code = {
        game.code: game for game in session.scalars(select(LotteryGameModel)).all()
    }

    for rule in rules:
        model = game_by_code.get(rule.code)
        if model is None:
            model = LotteryGameModel(code=rule.code, name=rule.name)
            session.add(model)
            game_by_code[rule.code] = model

        _apply_game_rule(model, rule)

    session.flush()
    return {rule.code: game_by_code[rule.code] for rule in rules}


def persist_draw_history(session: Session, draws: Sequence[LotteryDraw]) -> None:
    if not draws:
        return

    seed_lottery_games(session)
    game_by_code = {
        game.code: game for game in session.scalars(select(LotteryGameModel)).all()
    }

    for draw in draws:
        rule = get_game_rule(draw.game_code)
        validated = rule.validate_draw_result(
            main_numbers=draw.main_numbers,
            special_numbers=draw.special_numbers,
        )
        game = game_by_code[draw.game_code]
        model = session.scalar(
            select(LotteryDrawModel)
            .where(
                LotteryDrawModel.game_id == game.id,
                LotteryDrawModel.draw_no == draw.draw_no,
            )
            .options(selectinload(LotteryDrawModel.numbers))
        )

        if model is None:
            model = LotteryDrawModel(game=game, draw_no=draw.draw_no)
            session.add(model)

        model.draw_date = draw.draw_date
        model.source = draw.source
        model.sales_amount = None
        model.sales_count = None
        model.total_prize = None

        model.numbers.clear()
        session.flush()

        model.numbers.extend(
            _draw_numbers_for("main", validated.main_numbers)
        )
        if validated.special_numbers is not None and rule.special_pool is not None:
            model.numbers.extend(
                _draw_numbers_for(rule.special_pool.number_type, validated.special_numbers)
            )

    session.flush()


def list_persisted_draws(
    session: Session,
    game_code: str,
    *,
    draw_no: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
    limit: int = 20,
) -> list[LotteryDraw]:
    get_game_rule(game_code)
    if limit < 1:
        raise DrawHistoryValidationError("Draw history limit must be at least 1.")
    if date_from and date_to and date_from > date_to:
        raise DrawHistoryValidationError("dateFrom must be before or equal to dateTo.")

    statement = (
        select(LotteryDrawModel)
        .join(LotteryDrawModel.game)
        .where(LotteryGameModel.code == game_code)
        .options(
            selectinload(LotteryDrawModel.game),
            selectinload(LotteryDrawModel.numbers),
        )
        .order_by(LotteryDrawModel.draw_date.desc(), LotteryDrawModel.draw_no.desc())
        .limit(limit)
    )
    if draw_no is not None:
        statement = statement.where(LotteryDrawModel.draw_no == draw_no)
    if date_from is not None:
        statement = statement.where(LotteryDrawModel.draw_date >= date_from)
    if date_to is not None:
        statement = statement.where(LotteryDrawModel.draw_date <= date_to)

    return [_draw_from_model(model) for model in session.scalars(statement).all()]


def _apply_game_rule(model: LotteryGameModel, rule: GameRule) -> None:
    model.name = rule.name
    model.main_number_type = rule.main_pool.number_type
    model.main_name = rule.main_pool.name
    model.main_min = rule.main_pool.min_value
    model.main_max = rule.main_pool.max_value
    model.main_pick_count = rule.main_pool.pick_count
    model.jackpot_combinations = rule.jackpot_combinations
    model.ticket_price = rule.ticket_price
    model.is_active = True

    if rule.special_pool is None:
        model.special_number_type = None
        model.special_name = None
        model.special_min = None
        model.special_max = None
        model.special_pick_count = None
        model.special_is_player_selected = None
        model.special_allow_overlap_with_main = None
        return

    model.special_number_type = rule.special_pool.number_type
    model.special_name = rule.special_pool.name
    model.special_min = rule.special_pool.min_value
    model.special_max = rule.special_pool.max_value
    model.special_pick_count = rule.special_pool.pick_count
    model.special_is_player_selected = rule.special_pool.is_player_selected
    model.special_allow_overlap_with_main = rule.special_pool.allow_overlap_with_main


def _draw_numbers_for(number_type: str, values: Sequence[int]) -> list[DrawNumberModel]:
    return [
        DrawNumberModel(
            number_type=number_type,
            number_value=value,
            display_order=index,
        )
        for index, value in enumerate(values, start=1)
    ]


def _draw_from_model(model: LotteryDrawModel) -> LotteryDraw:
    main_numbers = tuple(
        number.number_value for number in model.numbers if number.number_type == "main"
    )
    special_numbers = tuple(
        number.number_value for number in model.numbers if number.number_type != "main"
    )
    return LotteryDraw(
        game_code=model.game.code,
        draw_no=model.draw_no,
        draw_date=model.draw_date,
        main_numbers=main_numbers,
        special_numbers=(special_numbers or None),
        source=model.source,
    )
