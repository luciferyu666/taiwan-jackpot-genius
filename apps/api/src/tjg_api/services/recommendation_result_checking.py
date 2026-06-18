from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from uuid import UUID

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.result_checking import ResultCheckingService
from tjg_api.persistence.recommendation_results import (
    RecommendationResultRecord,
    RecommendationResultsRepository,
)


class RecommendationResultCheckingService:
    """Coordinate local result checking and persistence without exposing API behavior."""

    def __init__(
        self,
        result_checker: ResultCheckingService | None = None,
    ) -> None:
        self._result_checker = result_checker or ResultCheckingService()

    def check_and_persist(
        self,
        *,
        repository: RecommendationResultsRepository,
        recommendation_id: UUID,
        draw_id: UUID,
        game_code: str,
        recommendation_main_numbers: Sequence[int],
        recommendation_special_numbers: Sequence[int] | None,
        draw_no: str,
        draw_date: date,
        draw_main_numbers: Sequence[int],
        draw_special_numbers: Sequence[int] | None,
        draw_source: str,
        result_source: str,
    ) -> RecommendationResultRecord:
        draw = LotteryDraw(
            game_code=game_code,
            draw_no=draw_no,
            draw_date=draw_date,
            main_numbers=tuple(draw_main_numbers),
            special_numbers=(
                None
                if draw_special_numbers is None
                else tuple(draw_special_numbers)
            ),
            source=draw_source,
        )
        result = self._result_checker.check(
            game_code=game_code,
            selected_main_numbers=recommendation_main_numbers,
            selected_special_numbers=recommendation_special_numbers,
            draw=draw,
        )
        return repository.create(
            recommendation_id=recommendation_id,
            draw_id=draw_id,
            result=result,
            result_source=result_source,
        )
