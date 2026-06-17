from datetime import date
from typing import Annotated, Protocol

from fastapi import FastAPI, Header, HTTPException, Query, status
from sqlalchemy.orm import Session, sessionmaker

from tjg_api.db.session import create_session_factory
from tjg_api.domain.auth import (
    DEFAULT_TOKEN_TTL_SECONDS,
    AuthError,
    create_access_token,
    verify_access_token,
)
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
from tjg_api.persistence.member_repository import (
    AuthenticatedUser,
    MemberPersistenceError,
    SavedRecommendationRecord,
    authenticate_member,
    get_user_by_id,
    list_recommendation_records,
    register_member,
    save_recommendation_batch,
    user_has_role,
)
from tjg_api.schemas import (
    AuthLoginRequest,
    AuthRegisterRequest,
    AuthTokenResponse,
    GameRuleSchema,
    GameStatsSchema,
    LotteryDrawSchema,
    NumberFrequencySchema,
    NumberPoolSchema,
    NumberPoolStatsSchema,
    RecommendationItemSchema,
    RecommendationRecordSchema,
    RecommendationRequest,
    RecommendationResponse,
    SelectionValidationRequest,
    SelectionValidationResponse,
    UserProfileSchema,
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


def create_app(
    draw_history_repository: DrawHistoryRepository | None = None,
    session_factory: sessionmaker[Session] | None = None,
    auth_token_secret: str | None = None,
    auth_token_ttl_seconds: int | None = None,
) -> FastAPI:
    repository = draw_history_repository or build_draw_history_repository_from_env()
    auth_session_factory = session_factory or create_session_factory()
    token_secret = auth_token_secret or _auth_token_secret_from_env()
    token_ttl_seconds = auth_token_ttl_seconds or _auth_token_ttl_seconds_from_env()
    app = FastAPI(
        title="Taiwan Jackpot Genius API",
        version="0.1.0",
        description="Backend API for Taiwan lottery data analysis and recommendations.",
    )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post(
        "/api/auth/register",
        response_model=AuthTokenResponse,
        status_code=status.HTTP_201_CREATED,
    )
    def register(payload: AuthRegisterRequest) -> AuthTokenResponse:
        try:
            with auth_session_factory() as session:
                user = register_member(
                    session,
                    email=payload.email,
                    password=payload.password,
                    display_name=payload.display_name,
                    age_confirmed=payload.age_confirmed,
                    terms_accepted=payload.terms_accepted,
                )
                session.commit()
            return _auth_token_response(
                user,
                secret=token_secret,
                ttl_seconds=token_ttl_seconds,
            )
        except MemberPersistenceError as exc:
            detail = str(exc)
            if "already exists" in detail:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=detail,
                ) from exc
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=detail,
            ) from exc
        except AuthError as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc

    @app.post("/api/auth/login", response_model=AuthTokenResponse)
    def login(payload: AuthLoginRequest) -> AuthTokenResponse:
        try:
            with auth_session_factory() as session:
                user = authenticate_member(
                    session,
                    email=payload.email,
                    password=payload.password,
                )
            return _auth_token_response(
                user,
                secret=token_secret,
                ttl_seconds=token_ttl_seconds,
            )
        except AuthError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=str(exc),
            ) from exc

    @app.get("/api/me", response_model=UserProfileSchema)
    def get_me(
        authorization: Annotated[str | None, Header(alias="Authorization")] = None,
    ) -> UserProfileSchema:
        try:
            return _user_to_schema(_require_user(authorization))
        except AuthError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=str(exc),
            ) from exc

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
        authorization: Annotated[str | None, Header(alias="Authorization")] = None,
    ) -> RecommendationResponse:
        try:
            current_user = _optional_user(authorization)
            batch = generate_recommendations(
                game_code=payload.game_code,
                strategy=payload.strategy,
                count=payload.count,
                target_draw_no=payload.target_draw_no,
                disclaimer_accepted=payload.disclaimer_accepted,
            )
            if current_user is not None:
                _save_member_recommendations(
                    current_user,
                    batch,
                    disclaimer_accepted=payload.disclaimer_accepted,
                )
            return _recommendation_batch_to_schema(batch)
        except GameRuleValidationError as exc:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
        except (RecommendationValidationError, MemberPersistenceError) as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc
        except AuthError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=str(exc),
            ) from exc

    @app.get(
        "/api/recommendations/me",
        response_model=list[RecommendationRecordSchema],
    )
    def get_my_recommendations(
        authorization: Annotated[str | None, Header(alias="Authorization")] = None,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
    ) -> list[RecommendationRecordSchema]:
        try:
            user = _require_user(authorization)
            if not user_has_role(user, ("member", "admin")):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Current role cannot access member recommendation records.",
                )
            with auth_session_factory() as session:
                return [
                    _recommendation_record_to_schema(record)
                    for record in list_recommendation_records(
                        session,
                        user_id=user.id,
                        limit=limit,
                    )
                ]
        except MemberPersistenceError as exc:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(exc),
            ) from exc
        except AuthError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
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

    def _optional_user(authorization: str | None) -> AuthenticatedUser | None:
        if authorization is None:
            return None
        return _require_user(authorization)

    def _require_user(authorization: str | None) -> AuthenticatedUser:
        token = _bearer_token_from_header(authorization)
        claims = verify_access_token(token, secret=token_secret)
        with auth_session_factory() as session:
            return get_user_by_id(session, claims.user_id)

    def _save_member_recommendations(
        user: AuthenticatedUser,
        batch: RecommendationBatch,
        *,
        disclaimer_accepted: bool,
    ) -> None:
        if not user_has_role(user, ("member", "admin")):
            raise AuthError("Current role cannot save member recommendation records.")
        with auth_session_factory() as session:
            save_recommendation_batch(
                session,
                user_id=user.id,
                batch=batch,
                disclaimer_accepted=disclaimer_accepted,
            )
            session.commit()

    return app


def _auth_token_secret_from_env() -> str:
    import os

    return os.environ.get("JWT_SECRET", "replace-with-local-development-secret")


def _auth_token_ttl_seconds_from_env() -> int:
    import os

    raw_value = os.environ.get("TJG_AUTH_TOKEN_TTL_SECONDS")
    if raw_value is None:
        return DEFAULT_TOKEN_TTL_SECONDS
    try:
        ttl_seconds = int(raw_value)
    except ValueError as exc:
        raise AuthError("TJG_AUTH_TOKEN_TTL_SECONDS must be an integer.") from exc
    if ttl_seconds < 60:
        raise AuthError("TJG_AUTH_TOKEN_TTL_SECONDS must be at least 60.")
    return ttl_seconds


def _bearer_token_from_header(authorization: str | None) -> str:
    if authorization is None:
        raise AuthError("Authorization bearer token is required.")

    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token.strip():
        raise AuthError("Authorization bearer token is required.")
    return token.strip()


def _auth_token_response(
    user: AuthenticatedUser,
    *,
    secret: str,
    ttl_seconds: int,
) -> AuthTokenResponse:
    return AuthTokenResponse(
        accessToken=create_access_token(
            user_id=user.id,
            role=user.role,
            secret=secret,
            ttl_seconds=ttl_seconds,
        ),
        tokenType="bearer",
        expiresIn=ttl_seconds,
        user=_user_to_schema(user),
    )


def _user_to_schema(user: AuthenticatedUser) -> UserProfileSchema:
    return UserProfileSchema(
        id=str(user.id),
        email=user.email,
        displayName=user.display_name,
        role=user.role,
        isEmailVerified=user.is_email_verified,
        createdAt=user.created_at.isoformat(),
    )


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


def _recommendation_record_to_schema(
    record: SavedRecommendationRecord,
) -> RecommendationRecordSchema:
    return RecommendationRecordSchema(
        id=str(record.id),
        gameCode=record.game_code,
        strategy=record.strategy,
        modelVersion=record.model_version,
        targetDrawNo=record.target_draw_no,
        mainNumbers=list(record.main_numbers),
        specialNumbers=(
            list(record.special_numbers)
            if record.special_numbers is not None
            else None
        ),
        score=record.score,
        explanation=list(record.explanation),
        disclaimer=record.disclaimer,
        disclaimerAccepted=record.disclaimer_accepted,
        createdAt=record.created_at.isoformat(),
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
