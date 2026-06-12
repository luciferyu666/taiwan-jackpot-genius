from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from tjg_api.domain.draw_history import LotteryDraw, list_draws
from tjg_api.domain.game_rules import NumberPool, get_game_rule


class DrawStatsValidationError(ValueError):
    """Raised when draw-statistics inputs are invalid."""


@dataclass(frozen=True)
class NumberFrequency:
    number: int
    hit_count: int
    hit_rate: float
    missing_periods: int


@dataclass(frozen=True)
class NumberPoolStats:
    number_type: str
    name: str
    min_value: int
    max_value: int
    hot_numbers: tuple[NumberFrequency, ...]
    cold_numbers: tuple[NumberFrequency, ...]
    frequencies: tuple[NumberFrequency, ...]


@dataclass(frozen=True)
class GameStats:
    game_code: str
    draw_count: int
    date_from: date | None
    date_to: date | None
    latest_draw_no: str | None
    latest_draw_date: date | None
    pools: tuple[NumberPoolStats, ...]
    disclaimer: str


STATS_DISCLAIMER = (
    "Historical frequency and missing-period statistics are for data analysis only. "
    "They do not predict or guarantee future draw results."
)


def get_draw_stats(
    game_code: str,
    *,
    date_from: date | None = None,
    date_to: date | None = None,
    limit: int = 100,
    top_count: int = 10,
    draw_history: Sequence[LotteryDraw] | None = None,
) -> GameStats:
    if top_count < 1:
        raise DrawStatsValidationError("top must be at least 1.")

    game = get_game_rule(game_code)
    draws = list_draws(
        game_code,
        date_from=date_from,
        date_to=date_to,
        limit=limit,
        draw_history=draw_history,
    )

    pools = [_build_pool_stats(game.main_pool, draws, "main", top_count)]
    if game.special_pool is not None:
        pools.append(_build_pool_stats(game.special_pool, draws, "special", top_count))

    return GameStats(
        game_code=game.code,
        draw_count=len(draws),
        date_from=min((draw.draw_date for draw in draws), default=None),
        date_to=max((draw.draw_date for draw in draws), default=None),
        latest_draw_no=draws[0].draw_no if draws else None,
        latest_draw_date=draws[0].draw_date if draws else None,
        pools=tuple(pools),
        disclaimer=STATS_DISCLAIMER,
    )


def _build_pool_stats(
    pool: NumberPool,
    draws: Sequence[LotteryDraw],
    pool_kind: str,
    top_count: int,
) -> NumberPoolStats:
    frequencies = _calculate_number_frequencies(pool, draws, pool_kind)

    if draws:
        hot_numbers = tuple(sorted(frequencies, key=_hot_sort_key)[:top_count])
        cold_numbers = tuple(sorted(frequencies, key=_cold_sort_key)[:top_count])
    else:
        hot_numbers = ()
        cold_numbers = ()

    return NumberPoolStats(
        number_type=pool.number_type,
        name=pool.name,
        min_value=pool.min_value,
        max_value=pool.max_value,
        hot_numbers=hot_numbers,
        cold_numbers=cold_numbers,
        frequencies=frequencies,
    )


def _calculate_number_frequencies(
    pool: NumberPool,
    draws: Sequence[LotteryDraw],
    pool_kind: str,
) -> tuple[NumberFrequency, ...]:
    draw_count = len(draws)
    hit_counts = {number: 0 for number in range(pool.min_value, pool.max_value + 1)}
    latest_seen_offsets: dict[int, int] = {}

    for draw_offset, draw in enumerate(draws):
        for number in _numbers_for_pool(draw, pool_kind):
            hit_counts[number] += 1
            latest_seen_offsets.setdefault(number, draw_offset)

    frequencies = [
        NumberFrequency(
            number=number,
            hit_count=hit_count,
            hit_rate=(hit_count / draw_count if draw_count else 0.0),
            missing_periods=latest_seen_offsets.get(number, draw_count),
        )
        for number, hit_count in hit_counts.items()
    ]

    return tuple(sorted(frequencies, key=lambda item: item.number))


def _numbers_for_pool(draw: LotteryDraw, pool_kind: str) -> tuple[int, ...]:
    if pool_kind == "main":
        return draw.main_numbers
    return draw.special_numbers or ()


def _hot_sort_key(frequency: NumberFrequency) -> tuple[int, int, int]:
    return (-frequency.hit_count, frequency.missing_periods, frequency.number)


def _cold_sort_key(frequency: NumberFrequency) -> tuple[int, int, int]:
    return (frequency.hit_count, -frequency.missing_periods, frequency.number)
