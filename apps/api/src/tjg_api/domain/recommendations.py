from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.draw_stats import GameStats, NumberPoolStats, get_draw_stats
from tjg_api.domain.game_rules import GameRule, NumberPool, get_game_rule


class RecommendationValidationError(ValueError):
    """Raised when recommendation inputs cannot produce a safe deterministic result."""


@dataclass(frozen=True)
class Recommendation:
    main_numbers: tuple[int, ...]
    special_numbers: tuple[int, ...] | None
    score: float
    explanation: tuple[str, ...]


@dataclass(frozen=True)
class RecommendationBatch:
    game_code: str
    strategy: str
    model_version: str
    target_draw_no: str | None
    recommendations: tuple[Recommendation, ...]
    disclaimer: str


MODEL_VERSION = "rules-v0.1.0"
SUPPORTED_STRATEGY = "balanced"
RECOMMENDATION_DISCLAIMER = (
    "推薦號碼僅供娛樂與資料分析參考，不保證中獎。"
    "彩券開獎具有隨機性，請量力而為。"
)


def generate_recommendations(
    *,
    game_code: str,
    strategy: str,
    count: int,
    disclaimer_accepted: bool,
    target_draw_no: str | None = None,
    draw_history: Sequence[LotteryDraw] | None = None,
) -> RecommendationBatch:
    if not disclaimer_accepted:
        raise RecommendationValidationError("disclaimerAccepted must be true.")

    if count < 1 or count > 10:
        raise RecommendationValidationError("count must be between 1 and 10.")

    normalized_strategy = strategy.strip().lower()
    if normalized_strategy != SUPPORTED_STRATEGY:
        raise RecommendationValidationError(
            f"Unsupported recommendation strategy: {strategy}."
        )

    normalized_target_draw_no = _normalize_optional_text(target_draw_no, "targetDrawNo")
    game = get_game_rule(game_code)
    stats = get_draw_stats(
        game.code,
        top_count=_max_pool_width(game),
        draw_history=draw_history,
    )
    if stats.draw_count == 0:
        raise RecommendationValidationError(
            f"{game.name} requires at least one draw before generating recommendations."
        )

    recommendations = _build_balanced_recommendations(game, stats, count)
    return RecommendationBatch(
        game_code=game.code,
        strategy=normalized_strategy,
        model_version=MODEL_VERSION,
        target_draw_no=normalized_target_draw_no,
        recommendations=tuple(recommendations),
        disclaimer=RECOMMENDATION_DISCLAIMER,
    )


def _build_balanced_recommendations(
    game: GameRule,
    stats: GameStats,
    count: int,
) -> list[Recommendation]:
    main_pool_stats = _stats_for_pool(stats, game.main_pool)
    special_pool_stats = (
        _stats_for_pool(stats, game.special_pool)
        if game.special_pool and game.special_pool.is_player_selected
        else None
    )

    recommendations: list[Recommendation] = []
    seen: set[tuple[tuple[int, ...], tuple[int, ...] | None]] = set()
    offset = 0
    max_attempts = count + _pool_width(game.main_pool)

    while len(recommendations) < count and offset < max_attempts:
        main_numbers = _select_balanced_numbers(
            main_pool_stats,
            game.main_pool.pick_count,
            offset,
        )
        special_numbers = (
            _select_balanced_numbers(
                special_pool_stats,
                game.special_pool.pick_count,
                offset,
            )
            if special_pool_stats and game.special_pool
            else None
        )
        validated = game.validate_player_selection(main_numbers, special_numbers)
        key = (validated.main_numbers, validated.special_numbers)

        if key not in seen:
            seen.add(key)
            recommendations.append(
                Recommendation(
                    main_numbers=validated.main_numbers,
                    special_numbers=validated.special_numbers,
                    score=_score_selection(
                        stats,
                        validated.main_numbers,
                        validated.special_numbers,
                    ),
                    explanation=_build_explanation(game, stats),
                )
            )

        offset += 1

    if len(recommendations) != count:
        raise RecommendationValidationError(
            f"Could not build {count} unique recommendation(s) for {game.name}."
        )

    return recommendations


def _select_balanced_numbers(
    pool_stats: NumberPoolStats,
    pick_count: int,
    offset: int,
) -> tuple[int, ...]:
    ranked_numbers = _balanced_number_rank(pool_stats)
    if len(ranked_numbers) < pick_count:
        raise RecommendationValidationError(
            f"{pool_stats.name} does not have enough candidate numbers."
        )

    selected: list[int] = []
    attempts = 0
    start = offset % len(ranked_numbers)

    while len(selected) < pick_count and attempts < len(ranked_numbers) * 2:
        candidate = ranked_numbers[(start + attempts) % len(ranked_numbers)]
        if candidate not in selected:
            selected.append(candidate)
        attempts += 1

    if len(selected) != pick_count:
        raise RecommendationValidationError(
            f"Could not select {pick_count} unique number(s) for {pool_stats.name}."
        )

    return tuple(sorted(selected))


def _balanced_number_rank(pool_stats: NumberPoolStats) -> tuple[int, ...]:
    hot_rank = [
        item.number
        for item in sorted(
            pool_stats.frequencies,
            key=lambda item: (-item.hit_count, item.missing_periods, item.number),
        )
    ]
    cold_rank = [
        item.number
        for item in sorted(
            pool_stats.frequencies,
            key=lambda item: (item.hit_count, -item.missing_periods, item.number),
        )
    ]

    ranked_numbers: list[int] = []
    for index in range(len(pool_stats.frequencies)):
        _append_unique(ranked_numbers, hot_rank[index])
        _append_unique(ranked_numbers, cold_rank[index])

    return tuple(ranked_numbers)


def _score_selection(
    stats: GameStats,
    main_numbers: tuple[int, ...],
    special_numbers: tuple[int, ...] | None,
) -> float:
    scored_numbers = _frequencies_by_number(stats.pools[0], main_numbers)

    if special_numbers and len(stats.pools) > 1:
        scored_numbers.extend(_frequencies_by_number(stats.pools[1], special_numbers))

    if not scored_numbers:
        return 0.0

    return round(sum(scored_numbers) / len(scored_numbers), 4)


def _frequencies_by_number(pool_stats: NumberPoolStats, numbers: tuple[int, ...]) -> list[float]:
    frequency_by_number = {item.number: item.hit_rate for item in pool_stats.frequencies}
    return [frequency_by_number[number] for number in numbers]


def _build_explanation(game: GameRule, stats: GameStats) -> tuple[str, ...]:
    latest_draw_text = (
        f"最新參考期別為 {stats.latest_draw_no}，日期 {stats.latest_draw_date.isoformat()}。"
        if stats.latest_draw_no and stats.latest_draw_date
        else "目前沒有最新參考期別。"
    )
    return (
        f"balanced 策略混合近期高頻與低頻號碼，資料基礎為 {stats.draw_count} 期開獎。",
        latest_draw_text,
        f"號碼已依 {game.name} 遊戲規則驗證。",
    )


def _stats_for_pool(stats: GameStats, pool: NumberPool | None) -> NumberPoolStats:
    if pool is None:
        raise RecommendationValidationError("Number pool is required.")

    for pool_stats in stats.pools:
        if pool_stats.number_type == pool.number_type:
            return pool_stats

    raise RecommendationValidationError(f"Missing statistics for {pool.name}.")


def _normalize_optional_text(value: str | None, field_name: str) -> str | None:
    if value is None:
        return None

    normalized = value.strip()
    if not normalized:
        raise RecommendationValidationError(f"{field_name} cannot be empty.")

    return normalized


def _append_unique(values: list[int], candidate: int) -> None:
    if candidate not in values:
        values.append(candidate)


def _pool_width(pool: NumberPool) -> int:
    return pool.max_value - pool.min_value + 1


def _max_pool_width(game: GameRule) -> int:
    widths = [_pool_width(game.main_pool)]
    if game.special_pool is not None:
        widths.append(_pool_width(game.special_pool))
    return max(widths)
