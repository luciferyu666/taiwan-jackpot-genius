from __future__ import annotations

import random
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.game_rules import GameRule, get_game_rule
from tjg_api.domain.recommendations import MODEL_VERSION, generate_recommendations


class BacktestingValidationError(ValueError):
    """Raised when a backtest request cannot be evaluated safely."""


BACKTESTING_DISCLAIMER = (
    "回測結果僅用於檢查策略在歷史資料上的行為，不保證未來中獎，"
    "也不代表任何投資或獲利承諾。"
)


@dataclass(frozen=True)
class BacktestStep:
    target_draw_no: str
    target_draw_date: date
    training_draw_count: int
    training_draw_nos: tuple[str, ...]
    strategy_main_numbers: tuple[int, ...]
    strategy_special_numbers: tuple[int, ...] | None
    baseline_main_numbers: tuple[int, ...]
    baseline_special_numbers: tuple[int, ...] | None
    actual_main_numbers: tuple[int, ...]
    actual_special_numbers: tuple[int, ...] | None
    strategy_main_hits: int
    strategy_special_hits: int | None
    baseline_main_hits: int
    baseline_special_hits: int | None


@dataclass(frozen=True)
class BacktestReport:
    game_code: str
    strategy: str
    model_version: str
    baseline_strategy: str
    evaluation_draw_count: int
    min_training_draws: int
    strategy_average_main_hits: float
    baseline_average_main_hits: float
    strategy_average_special_hits: float | None
    baseline_average_special_hits: float | None
    steps: tuple[BacktestStep, ...]
    disclaimer: str


def run_walk_forward_backtest(
    *,
    game_code: str,
    draws: Sequence[LotteryDraw],
    strategy: str,
    min_training_draws: int = 1,
    baseline_seed: int = 0,
) -> BacktestReport:
    if min_training_draws < 1:
        raise BacktestingValidationError("min_training_draws must be at least 1.")

    game = get_game_rule(game_code)
    game_draws = _chronological_draws(game.code, draws)
    if len(game_draws) <= min_training_draws:
        raise BacktestingValidationError(
            f"{game.name} requires more than {min_training_draws} draw(s) for backtesting."
        )

    steps = [
        _evaluate_step(
            game=game,
            strategy=strategy,
            training_draws=game_draws[:index],
            target_draw=game_draws[index],
            baseline_seed=baseline_seed,
        )
        for index in range(min_training_draws, len(game_draws))
    ]

    return BacktestReport(
        game_code=game.code,
        strategy=strategy,
        model_version=MODEL_VERSION,
        baseline_strategy="uniform-random",
        evaluation_draw_count=len(steps),
        min_training_draws=min_training_draws,
        strategy_average_main_hits=_average([step.strategy_main_hits for step in steps]),
        baseline_average_main_hits=_average([step.baseline_main_hits for step in steps]),
        strategy_average_special_hits=_average_optional(
            [step.strategy_special_hits for step in steps]
        ),
        baseline_average_special_hits=_average_optional(
            [step.baseline_special_hits for step in steps]
        ),
        steps=tuple(steps),
        disclaimer=BACKTESTING_DISCLAIMER,
    )


def _evaluate_step(
    *,
    game: GameRule,
    strategy: str,
    training_draws: Sequence[LotteryDraw],
    target_draw: LotteryDraw,
    baseline_seed: int,
) -> BacktestStep:
    training_history = tuple(
        sorted(training_draws, key=lambda draw: (draw.draw_date, draw.draw_no), reverse=True)
    )
    batch = generate_recommendations(
        game_code=game.code,
        strategy=strategy,
        count=1,
        disclaimer_accepted=True,
        target_draw_no=target_draw.draw_no,
        draw_history=training_history,
    )
    strategy_pick = batch.recommendations[0]
    baseline_main, baseline_special = _uniform_random_selection(
        game=game,
        draw_no=target_draw.draw_no,
        baseline_seed=baseline_seed,
    )

    return BacktestStep(
        target_draw_no=target_draw.draw_no,
        target_draw_date=target_draw.draw_date,
        training_draw_count=len(training_draws),
        training_draw_nos=tuple(draw.draw_no for draw in training_draws),
        strategy_main_numbers=strategy_pick.main_numbers,
        strategy_special_numbers=strategy_pick.special_numbers,
        baseline_main_numbers=baseline_main,
        baseline_special_numbers=baseline_special,
        actual_main_numbers=target_draw.main_numbers,
        actual_special_numbers=target_draw.special_numbers,
        strategy_main_hits=_hit_count(strategy_pick.main_numbers, target_draw.main_numbers),
        strategy_special_hits=_optional_hit_count(
            strategy_pick.special_numbers,
            target_draw.special_numbers,
        ),
        baseline_main_hits=_hit_count(baseline_main, target_draw.main_numbers),
        baseline_special_hits=_optional_hit_count(
            baseline_special,
            target_draw.special_numbers,
        ),
    )


def _chronological_draws(
    game_code: str,
    draws: Sequence[LotteryDraw],
) -> tuple[LotteryDraw, ...]:
    return tuple(
        sorted(
            [draw for draw in draws if draw.game_code == game_code],
            key=lambda draw: (draw.draw_date, draw.draw_no),
        )
    )


def _uniform_random_selection(
    *,
    game: GameRule,
    draw_no: str,
    baseline_seed: int,
) -> tuple[tuple[int, ...], tuple[int, ...] | None]:
    # Deterministic non-security RNG for reproducible uniform-random baseline metrics.
    generator = random.Random(f"{baseline_seed}:{game.code}:{draw_no}")  # nosec B311
    main_numbers = tuple(
        sorted(
            generator.sample(
                range(game.main_pool.min_value, game.main_pool.max_value + 1),
                game.main_pool.pick_count,
            )
        )
    )
    special_numbers = None
    if game.special_pool is not None and game.special_pool.is_player_selected:
        special_numbers = tuple(
            sorted(
                generator.sample(
                    range(game.special_pool.min_value, game.special_pool.max_value + 1),
                    game.special_pool.pick_count,
                )
            )
        )

    validated = game.validate_player_selection(main_numbers, special_numbers)
    return validated.main_numbers, validated.special_numbers


def _hit_count(selected_numbers: Sequence[int], actual_numbers: Sequence[int]) -> int:
    return len(set(selected_numbers).intersection(actual_numbers))


def _optional_hit_count(
    selected_numbers: Sequence[int] | None,
    actual_numbers: Sequence[int] | None,
) -> int | None:
    if selected_numbers is None or actual_numbers is None:
        return None
    return _hit_count(selected_numbers, actual_numbers)


def _average(values: Sequence[int]) -> float:
    if not values:
        return 0.0
    return round(sum(values) / len(values), 4)


def _average_optional(values: Sequence[int | None]) -> float | None:
    present_values = [value for value in values if value is not None]
    if not present_values:
        return None
    return _average(present_values)
