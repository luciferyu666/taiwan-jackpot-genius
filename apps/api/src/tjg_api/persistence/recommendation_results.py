from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from tjg_api.db.models import (
    LotteryDrawModel,
    RecommendationRecordModel,
    RecommendationResultModel,
)
from tjg_api.domain.game_rules import GameRuleValidationError, get_game_rule
from tjg_api.domain.result_checking import ResultCheck


class RecommendationResultPersistenceError(ValueError):
    """Raised when recommendation result persistence cannot be completed safely."""


@dataclass(frozen=True)
class RecommendationResultRecord:
    id: UUID
    recommendation_id: UUID
    draw_id: UUID
    game_code: str
    main_hit_count: int
    special_hit_count: int
    special_hit: bool
    second_area_hit: bool
    prize_tier: str | None
    is_winning: bool
    matched_main_numbers: tuple[int, ...]
    matched_special_numbers: tuple[int, ...]
    result_source: str
    checked_at: datetime
    created_at: datetime


class RecommendationResultsRepository:
    """Persist result-checking outputs without coupling domain logic to storage."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def create(
        self,
        *,
        recommendation_id: UUID,
        draw_id: UUID,
        result: ResultCheck,
        result_source: str,
    ) -> RecommendationResultRecord:
        normalized_source = _normalize_result_source(result_source)
        self._ensure_recommendation_exists(recommendation_id)
        self._ensure_draw_matches_result(draw_id, result)

        if (
            self.get_by_recommendation_and_draw(
                recommendation_id=recommendation_id,
                draw_id=draw_id,
            )
            is not None
        ):
            raise RecommendationResultPersistenceError(
                "Recommendation result already exists for this recommendation/draw."
            )

        special_hit, second_area_hit = _hit_flags(result)
        model = RecommendationResultModel(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            game_code=result.game_code,
            main_hit_count=result.main_hit_count,
            special_hit_count=result.special_hit_count,
            special_hit=special_hit,
            second_area_hit=second_area_hit,
            prize_tier=result.prize_tier.code if result.prize_tier is not None else None,
            is_winning=result.is_winning,
            matched_main_numbers=list(result.matched_main_numbers),
            matched_special_numbers=list(result.matched_special_numbers),
            result_source=normalized_source,
        )
        self._session.add(model)
        self._session.flush()
        return _record_from_model(model)

    def get_by_id(self, result_id: UUID) -> RecommendationResultRecord | None:
        model = self._session.get(RecommendationResultModel, result_id)
        if model is None:
            return None
        return _record_from_model(model)

    def list_by_recommendation_id(
        self,
        recommendation_id: UUID,
    ) -> list[RecommendationResultRecord]:
        statement = (
            select(RecommendationResultModel)
            .where(RecommendationResultModel.recommendation_id == recommendation_id)
            .order_by(
                RecommendationResultModel.checked_at.desc(),
                RecommendationResultModel.id.desc(),
            )
        )
        return [_record_from_model(model) for model in self._session.scalars(statement)]

    def get_by_recommendation_and_draw(
        self,
        *,
        recommendation_id: UUID,
        draw_id: UUID,
    ) -> RecommendationResultRecord | None:
        statement = select(RecommendationResultModel).where(
            RecommendationResultModel.recommendation_id == recommendation_id,
            RecommendationResultModel.draw_id == draw_id,
        )
        model = self._session.scalar(statement)
        if model is None:
            return None
        return _record_from_model(model)

    def _ensure_recommendation_exists(self, recommendation_id: UUID) -> None:
        if self._session.get(RecommendationRecordModel, recommendation_id) is None:
            raise RecommendationResultPersistenceError(
                f"Recommendation not found: {recommendation_id}."
            )

    def _ensure_draw_matches_result(self, draw_id: UUID, result: ResultCheck) -> None:
        statement = (
            select(LotteryDrawModel)
            .where(LotteryDrawModel.id == draw_id)
            .options(selectinload(LotteryDrawModel.game))
        )
        draw = self._session.scalar(statement)
        if draw is None:
            raise RecommendationResultPersistenceError(f"Draw not found: {draw_id}.")
        if draw.game.code != result.game_code:
            raise RecommendationResultPersistenceError(
                "Recommendation result game does not match draw game."
            )
        if draw.draw_no != result.draw_no:
            raise RecommendationResultPersistenceError(
                "Recommendation result draw number does not match draw record."
            )


def _normalize_result_source(value: str) -> str:
    normalized = value.strip()
    if not normalized:
        raise RecommendationResultPersistenceError("result_source cannot be empty.")
    if len(normalized) > 64:
        raise RecommendationResultPersistenceError(
            "result_source cannot exceed 64 characters."
        )
    return normalized


def _hit_flags(result: ResultCheck) -> tuple[bool, bool]:
    try:
        game = get_game_rule(result.game_code)
    except GameRuleValidationError as exc:
        raise RecommendationResultPersistenceError(str(exc)) from exc

    if game.special_pool is None or result.special_hit_count == 0:
        return False, False

    if game.special_pool.number_type == "second_area":
        return False, True

    return True, False


def _record_from_model(model: RecommendationResultModel) -> RecommendationResultRecord:
    return RecommendationResultRecord(
        id=model.id,
        recommendation_id=model.recommendation_id,
        draw_id=model.draw_id,
        game_code=model.game_code,
        main_hit_count=model.main_hit_count,
        special_hit_count=model.special_hit_count,
        special_hit=model.special_hit,
        second_area_hit=model.second_area_hit,
        prize_tier=model.prize_tier,
        is_winning=model.is_winning,
        matched_main_numbers=tuple(int(value) for value in model.matched_main_numbers),
        matched_special_numbers=(
            tuple(int(value) for value in model.matched_special_numbers)
        ),
        result_source=model.result_source,
        checked_at=model.checked_at,
        created_at=model.created_at,
    )
