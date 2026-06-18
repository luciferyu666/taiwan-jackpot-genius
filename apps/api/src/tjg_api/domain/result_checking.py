from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.game_rules import GameRuleValidationError, get_game_rule


class ResultCheckingValidationError(ValueError):
    """Raised when a result-checking request cannot be evaluated."""


RESULT_CHECKING_DISCLAIMER = (
    "對獎結果依已匯入的開獎資料與遊戲規則計算，僅供紀錄核對參考；"
    "實際中獎與兌獎仍以官方公告為準，推薦結果不保證中獎。"
)


@dataclass(frozen=True)
class PrizeTier:
    code: str
    name: str
    main_hit_count: int
    special_hit_count: int
    fixed_prize_amount: int | None
    payout_type: str


@dataclass(frozen=True)
class ResultCheck:
    game_code: str
    draw_no: str
    is_winning: bool
    main_hit_count: int
    special_hit_count: int
    matched_main_numbers: tuple[int, ...]
    matched_special_numbers: tuple[int, ...]
    prize_tier: PrizeTier | None
    disclaimer: str
    validation_warnings: tuple[str, ...] = ()


_PRIZE_TIERS: dict[str, tuple[PrizeTier, ...]] = {
    "lotto649": (
        PrizeTier("lotto649-1", "頭獎", 6, 0, None, "pool"),
        PrizeTier("lotto649-2", "貳獎", 5, 1, None, "pool"),
        PrizeTier("lotto649-3", "參獎", 5, 0, None, "pool"),
        PrizeTier("lotto649-4", "肆獎", 4, 1, None, "pool"),
        PrizeTier("lotto649-5", "伍獎", 4, 0, 2_000, "fixed"),
        PrizeTier("lotto649-6", "陸獎", 3, 1, 1_000, "fixed"),
        PrizeTier("lotto649-7", "柒獎", 2, 1, 400, "fixed"),
        PrizeTier("lotto649-general", "普獎", 3, 0, 400, "fixed"),
    ),
    "super-lotto638": (
        PrizeTier("super-lotto638-1", "頭獎", 6, 1, None, "pool"),
        PrizeTier("super-lotto638-2", "貳獎", 6, 0, None, "pool"),
        PrizeTier("super-lotto638-3", "參獎", 5, 1, 150_000, "fixed"),
        PrizeTier("super-lotto638-4", "肆獎", 5, 0, 20_000, "fixed"),
        PrizeTier("super-lotto638-5", "伍獎", 4, 1, 4_000, "fixed"),
        PrizeTier("super-lotto638-6", "陸獎", 4, 0, 800, "fixed"),
        PrizeTier("super-lotto638-7", "柒獎", 3, 1, 400, "fixed"),
        PrizeTier("super-lotto638-8", "捌獎", 2, 1, 200, "fixed"),
        PrizeTier("super-lotto638-9", "玖獎", 3, 0, 100, "fixed"),
        PrizeTier("super-lotto638-general", "普獎", 1, 1, 100, "fixed"),
    ),
    "daily-cash": (
        PrizeTier("daily-cash-1", "頭獎", 5, 0, 8_000_000, "fixed"),
        PrizeTier("daily-cash-2", "貳獎", 4, 0, 20_000, "fixed"),
        PrizeTier("daily-cash-3", "參獎", 3, 0, 300, "fixed"),
        PrizeTier("daily-cash-4", "肆獎", 2, 0, 50, "fixed"),
    ),
}


def list_prize_tiers(game_code: str) -> tuple[PrizeTier, ...]:
    game = get_game_rule(game_code)
    return _PRIZE_TIERS[game.code]


class ResultCheckingService:
    """Pure domain service for checking a selection against an imported draw."""

    def check(
        self,
        *,
        game_code: str,
        selected_main_numbers: Sequence[int],
        selected_special_numbers: Sequence[int] | None,
        draw: LotteryDraw,
    ) -> ResultCheck:
        return check_selection_against_draw(
            game_code=game_code,
            selected_main_numbers=selected_main_numbers,
            selected_special_numbers=selected_special_numbers,
            draw=draw,
        )


def check_selection_against_draw(
    *,
    game_code: str,
    selected_main_numbers: Sequence[int],
    selected_special_numbers: Sequence[int] | None,
    draw: LotteryDraw,
) -> ResultCheck:
    try:
        game = get_game_rule(game_code)
    except GameRuleValidationError as exc:
        raise ResultCheckingValidationError(str(exc)) from exc

    if draw.game_code != game.code:
        raise ResultCheckingValidationError(
            f"Request game {game.code} does not match draw game {draw.game_code}."
        )

    try:
        validated_selection = game.validate_player_selection(
            selected_main_numbers,
            selected_special_numbers,
        )
        validated_draw = game.validate_draw_result(
            draw.main_numbers,
            draw.special_numbers,
        )
    except GameRuleValidationError as exc:
        raise ResultCheckingValidationError(str(exc)) from exc

    matched_main_numbers = _matched_numbers(
        validated_selection.main_numbers,
        validated_draw.main_numbers,
    )
    matched_special_numbers = _matched_special_numbers(
        selected_main_numbers=validated_selection.main_numbers,
        selected_special_numbers=validated_selection.special_numbers,
        draw_special_numbers=validated_draw.special_numbers,
        special_is_player_selected=(
            game.special_pool.is_player_selected if game.special_pool is not None else False
        ),
    )
    prize_tier = _find_prize_tier(
        game.code,
        main_hit_count=len(matched_main_numbers),
        special_hit_count=len(matched_special_numbers),
    )

    return ResultCheck(
        game_code=game.code,
        draw_no=draw.draw_no,
        is_winning=prize_tier is not None,
        main_hit_count=len(matched_main_numbers),
        special_hit_count=len(matched_special_numbers),
        matched_main_numbers=matched_main_numbers,
        matched_special_numbers=matched_special_numbers,
        prize_tier=prize_tier,
        disclaimer=RESULT_CHECKING_DISCLAIMER,
    )


def _find_prize_tier(
    game_code: str,
    *,
    main_hit_count: int,
    special_hit_count: int,
) -> PrizeTier | None:
    for tier in _PRIZE_TIERS[game_code]:
        if (
            tier.main_hit_count == main_hit_count
            and tier.special_hit_count == special_hit_count
        ):
            return tier
    return None


def _matched_numbers(
    selected_numbers: Sequence[int],
    draw_numbers: Sequence[int],
) -> tuple[int, ...]:
    return tuple(sorted(set(selected_numbers).intersection(draw_numbers)))


def _matched_special_numbers(
    *,
    selected_main_numbers: Sequence[int],
    selected_special_numbers: Sequence[int] | None,
    draw_special_numbers: Sequence[int] | None,
    special_is_player_selected: bool,
) -> tuple[int, ...]:
    if not draw_special_numbers:
        return ()

    if special_is_player_selected:
        if not selected_special_numbers:
            return ()
        return _matched_numbers(selected_special_numbers, draw_special_numbers)

    return _matched_numbers(selected_main_numbers, draw_special_numbers)
