from datetime import date
from typing import Annotated, Protocol

from fastapi import FastAPI, HTTPException, Query, status

from tjg_api.domain.draw_history import (
    DrawHistoryValidationError,
    LotteryDraw,
    list_draws,
)
from tjg_api.domain.draw_stats import (
    DrawStatsValidationError,
    GameStats,
    NumberFrequency,
    NumberPoolStats,
    get_draw_stats,
)
from tjg_api.domain.game_rules import (
    GameRule,
    GameRuleValidationError,
    NumberPool,
    ValidatedNumbers,
    get_game_rule,
    list_game_rules,
)
from tjg_api.domain.recommendations import (
    Recommendation,
    RecommendationBatch,
    RecommendationValidationError,
    generate_recommendations,
)
from tjg_api.persistence.draw_repository import build_draw_history_repository_from_env
from tjg_api.schemas import (
    GameRuleSchema,
    GameStatsSchema,
    LotteryDrawSchema,
    NumberFrequencySchema,
    NumberPoolSchema,
    NumberPoolStatsSchema,
    RecommendationItemSchema,
    RecommendationRequest,
    RecommendationResponse,
    SelectionValidationRequest,
    SelectionValidationResponse,
)


class DrawHistoryRepository(Protocol):
    def list_draws(
        self,
        game_code: str,
        *,
        draw_no: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
    ) -> list[LotteryDraw]: ...


def create_app(draw_history_repository: DrawHistoryRepository | None = None) -> FastAPI:
    repository = draw_history_repository or build_draw_history_repository_from_env()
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
            if repository is not None:
                return [
                    _lottery_draw_to_schema(draw)
                    for draw in repository.list_draws(
                        code,
                        draw_no=draw_no,
                        date_from=date_from,
                        date_to=date_to,
                        limit=limit,
                    )
                ]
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

    @app.get("/api/games/{code}/stats", response_model=GameStatsSchema)
    def get_game_stats(
        code: str,
        date_from: Annotated[date | None, Query(alias="dateFrom")] = None,
        date_to: Annotated[date | None, Query(alias="dateTo")] = None,
        limit: Annotated[int, Query(ge=1, le=100)] = 100,
        top: Annotated[int, Query(ge=1, le=20)] = 10,
    ) -> GameStatsSchema:
        try:
            draw_history = (
                repository.list_draws(
                    code,
                    date_from=date_from,
                    date_to=date_to,
                    limit=limit,
                )
                if repository is not None
                else None
            )
            return _game_stats_to_schema(
                get_draw_stats(
                    code,
                    date_from=date_from,
                    date_to=date_to,
                    limit=limit,
                    top_count=top,
                    draw_history=draw_history,
                )
            )
        except GameRuleValidationError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        except (DrawHistoryValidationError, DrawStatsValidationError) as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc

    @app.post("/api/recommendations", response_model=RecommendationResponse)
    def create_recommendations(
        payload: RecommendationRequest,
    ) -> RecommendationResponse:
        try:
            return _recommendation_batch_to_schema(
                generate_recommendations(
                    game_code=payload.game_code,
                    strategy=payload.strategy,
                    count=payload.count,
                    target_draw_no=payload.target_draw_no,
                    disclaimer_accepted=payload.disclaimer_accepted,
                )
            )
        except GameRuleValidationError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        except RecommendationValidationError as exc:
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


def _game_stats_to_schema(stats: GameStats) -> GameStatsSchema:
    return GameStatsSchema(
        gameCode=stats.game_code,
        drawCount=stats.draw_count,
        dateFrom=stats.date_from.isoformat() if stats.date_from else None,
        dateTo=stats.date_to.isoformat() if stats.date_to else None,
        latestDrawNo=stats.latest_draw_no,
        latestDrawDate=stats.latest_draw_date.isoformat() if stats.latest_draw_date else None,
        pools=[_number_pool_stats_to_schema(pool) for pool in stats.pools],
        disclaimer=stats.disclaimer,
    )


def _number_pool_stats_to_schema(stats: NumberPoolStats) -> NumberPoolStatsSchema:
    return NumberPoolStatsSchema(
        numberType=stats.number_type,
        name=stats.name,
        minValue=stats.min_value,
        maxValue=stats.max_value,
        hotNumbers=[_number_frequency_to_schema(item) for item in stats.hot_numbers],
        coldNumbers=[_number_frequency_to_schema(item) for item in stats.cold_numbers],
        frequencies=[_number_frequency_to_schema(item) for item in stats.frequencies],
    )


def _number_frequency_to_schema(frequency: NumberFrequency) -> NumberFrequencySchema:
    return NumberFrequencySchema(
        number=frequency.number,
        hitCount=frequency.hit_count,
        hitRate=frequency.hit_rate,
        missingPeriods=frequency.missing_periods,
    )


def _recommendation_batch_to_schema(batch: RecommendationBatch) -> RecommendationResponse:
    return RecommendationResponse(
        gameCode=batch.game_code,
        strategy=batch.strategy,
        modelVersion=batch.model_version,
        targetDrawNo=batch.target_draw_no,
        recommendations=[
            _recommendation_to_schema(recommendation)
            for recommendation in batch.recommendations
        ],
        disclaimer=batch.disclaimer,
    )


def _recommendation_to_schema(recommendation: Recommendation) -> RecommendationItemSchema:
    return RecommendationItemSchema(
        mainNumbers=list(recommendation.main_numbers),
        specialNumbers=(
            list(recommendation.special_numbers)
            if recommendation.special_numbers is not None
            else None
        ),
        score=recommendation.score,
        explanation=list(recommendation.explanation),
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
