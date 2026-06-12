
from datetime import date
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status

from tjg_api.domain.draw_history import (
    DrawHistoryValidationError,
    LotteryDraw,
    list_draws,
)
from tjg_api.domain.game_rules import (
    GameRule,
    GameRuleValidationError,
    NumberPool,
    ValidatedNumbers,
    get_game_rule,
    list_game_rules,
)
from tjg_api.schemas import (
    GameRuleSchema,
    LotteryDrawSchema,
    NumberPoolSchema,
    SelectionValidationRequest,
    SelectionValidationResponse,
)


def create_app() -> FastAPI:
    app = FastAPI(
        title="Taiwan Jackpot Genius API",
        version="0.1.0",
        description="Backend API for Taiwan lottery data analysis and recommendations.",
    )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/games", response_model=list[GameRuleSchema])
    def get_games() -> list[GameRuleSchema]:
        return [_game_rule_to_schema(game) for game in list_game_rules()]

    @app.get("/api/games/{code}", response_model=GameRuleSchema)
    def get_game(code: str) -> GameRuleSchema:
        try:
            return _game_rule_to_schema(get_game_rule(code))
        except GameRuleValidationError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    @app.get("/api/games/{code}/draws", response_model=list[LotteryDrawSchema])
    def get_game_draws(
        code: str,
        draw_no: Annotated[str | None, Query(alias="drawNo", min_length=1)] = None,
        date_from: Annotated[date | None, Query(alias="dateFrom")] = None,
        date_to: Annotated[date | None, Query(alias="dateTo")] = None,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
    ) -> list[LotteryDrawSchema]:
        try:
            return [
                _lottery_draw_to_schema(draw)
                for draw in list_draws(
                    code,
                    draw_no=draw_no,
                    date_from=date_from,
                    date_to=date_to,
                    limit=limit,
                )
            ]
        except GameRuleValidationError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        except DrawHistoryValidationError as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc

    @app.post(
        "/api/games/{code}/validate-selection",
        response_model=SelectionValidationResponse,
    )
    def validate_selection(
        code: str,
        payload: SelectionValidationRequest,
    ) -> SelectionValidationResponse:
        try:
            game = get_game_rule(code)
            validated = game.validate_player_selection(
                main_numbers=payload.main_numbers,
                special_numbers=payload.special_numbers,
            )
            return _validated_numbers_to_schema(validated)
        except GameRuleValidationError as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc

    return app


def _number_pool_to_schema(pool: NumberPool) -> NumberPoolSchema:
    return NumberPoolSchema(
        numberType=pool.number_type,
        name=pool.name,
        minValue=pool.min_value,
        maxValue=pool.max_value,
        pickCount=pool.pick_count,
        isPlayerSelected=pool.is_player_selected,
    )


def _game_rule_to_schema(game: GameRule) -> GameRuleSchema:
    return GameRuleSchema(
        code=game.code,
        name=game.name,
        mainPool=_number_pool_to_schema(game.main_pool),
        specialPool=(
            _number_pool_to_schema(game.special_pool) if game.special_pool else None
        ),
        jackpotCombinations=game.jackpot_combinations,
        ticketPrice=game.ticket_price,
        playerSelectedNumberTypes=list(game.player_selected_number_types),
    )


def _lottery_draw_to_schema(draw: LotteryDraw) -> LotteryDrawSchema:
    return LotteryDrawSchema(
        gameCode=draw.game_code,
        drawNo=draw.draw_no,
        drawDate=draw.draw_date.isoformat(),
        mainNumbers=list(draw.main_numbers),
        specialNumbers=(list(draw.special_numbers) if draw.special_numbers is not None else None),
        source=draw.source,
    )


def _validated_numbers_to_schema(
    validated: ValidatedNumbers,
) -> SelectionValidationResponse:
    return SelectionValidationResponse(
        valid=True,
        gameCode=validated.game_code,
        mainNumbers=list(validated.main_numbers),
        specialNumbers=(
            list(validated.special_numbers)
            if validated.special_numbers is not None
            else None
        ),
    )


app = create_app()
