from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from tjg_api.domain.backtesting import BacktestReport, run_walk_forward_backtest
from tjg_api.domain.draw_history import DRAW_HISTORY, LotteryDraw, load_draw_history
from tjg_api.domain.official_import import import_official_draw_csv_text


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run a walk-forward recommendation backtest with a uniform-random baseline."
    )
    parser.add_argument("--game-code", required=True)
    parser.add_argument("--strategy", default="balanced")
    parser.add_argument("--min-training-draws", type=int, default=1)
    parser.add_argument("--baseline-seed", type=int, default=20260617)
    parser.add_argument("--draw-history-json", type=Path)
    parser.add_argument("--official-csv-path", type=Path)
    parser.add_argument("--source-id", default="taiwanlottery-result-download")
    args = parser.parse_args(argv)

    draws = _load_draws(
        draw_history_json=args.draw_history_json,
        official_csv_path=args.official_csv_path,
        source_id=args.source_id,
    )
    report = run_walk_forward_backtest(
        game_code=args.game_code,
        draws=draws,
        strategy=args.strategy,
        min_training_draws=args.min_training_draws,
        baseline_seed=args.baseline_seed,
    )

    _print_json(_report_to_dict(report))
    return 0


def _load_draws(
    *,
    draw_history_json: Path | None,
    official_csv_path: Path | None,
    source_id: str,
) -> tuple[LotteryDraw, ...]:
    if draw_history_json is not None and official_csv_path is not None:
        raise ValueError("Use either --draw-history-json or --official-csv-path, not both.")
    if official_csv_path is not None:
        report = import_official_draw_csv_text(
            official_csv_path.read_text(encoding="utf-8-sig"),
            source_id=source_id,
        )
        return report.accepted_draws
    if draw_history_json is not None:
        return load_draw_history(draw_history_json)
    return DRAW_HISTORY


def _report_to_dict(report: BacktestReport) -> dict[str, object]:
    return {
        "gameCode": report.game_code,
        "strategy": report.strategy,
        "modelVersion": report.model_version,
        "baselineStrategy": report.baseline_strategy,
        "evaluationDrawCount": report.evaluation_draw_count,
        "minTrainingDraws": report.min_training_draws,
        "strategyAverageMainHits": report.strategy_average_main_hits,
        "baselineAverageMainHits": report.baseline_average_main_hits,
        "strategyAverageSpecialHits": report.strategy_average_special_hits,
        "baselineAverageSpecialHits": report.baseline_average_special_hits,
        "disclaimer": report.disclaimer,
        "steps": [
            {
                "targetDrawNo": step.target_draw_no,
                "targetDrawDate": step.target_draw_date.isoformat(),
                "trainingDrawCount": step.training_draw_count,
                "trainingDrawNos": list(step.training_draw_nos),
                "strategyMainNumbers": list(step.strategy_main_numbers),
                "strategySpecialNumbers": (
                    None
                    if step.strategy_special_numbers is None
                    else list(step.strategy_special_numbers)
                ),
                "baselineMainNumbers": list(step.baseline_main_numbers),
                "baselineSpecialNumbers": (
                    None
                    if step.baseline_special_numbers is None
                    else list(step.baseline_special_numbers)
                ),
                "actualMainNumbers": list(step.actual_main_numbers),
                "actualSpecialNumbers": (
                    None
                    if step.actual_special_numbers is None
                    else list(step.actual_special_numbers)
                ),
                "strategyMainHits": step.strategy_main_hits,
                "strategySpecialHits": step.strategy_special_hits,
                "baselineMainHits": step.baseline_main_hits,
                "baselineSpecialHits": step.baseline_special_hits,
            }
            for step in report.steps
        ],
    }


def _print_json(payload: dict[str, object]) -> None:
    output = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    buffer = getattr(sys.stdout, "buffer", None)
    if buffer is not None:
        buffer.write(output.encode("utf-8"))
        return
    sys.stdout.write(output)


if __name__ == "__main__":
    raise SystemExit(main())
