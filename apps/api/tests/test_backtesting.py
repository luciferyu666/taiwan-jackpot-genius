from datetime import date

from tjg_api.domain.backtesting import run_walk_forward_backtest
from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.recommendations import MODEL_VERSION


def test_walk_forward_backtest_includes_uniform_random_baseline_without_future_data():
    draws = (
        LotteryDraw(
            game_code="lotto649",
            draw_no="113000001",
            draw_date=date(2024, 1, 1),
            main_numbers=(1, 2, 3, 4, 5, 6),
            special_numbers=(7,),
            source="test",
        ),
        LotteryDraw(
            game_code="lotto649",
            draw_no="113000002",
            draw_date=date(2024, 1, 5),
            main_numbers=(1, 8, 9, 10, 11, 12),
            special_numbers=(13,),
            source="test",
        ),
        LotteryDraw(
            game_code="lotto649",
            draw_no="113000003",
            draw_date=date(2024, 1, 9),
            main_numbers=(2, 8, 14, 22, 31, 44),
            special_numbers=(15,),
            source="test",
        ),
    )

    report = run_walk_forward_backtest(
        game_code="lotto649",
        draws=draws,
        strategy="balanced",
        min_training_draws=1,
        baseline_seed=20260617,
    )

    assert report.game_code == "lotto649"
    assert report.strategy == "balanced"
    assert report.model_version == MODEL_VERSION
    assert report.baseline_strategy == "uniform-random"
    assert report.evaluation_draw_count == 2
    assert "不保證" in report.disclaimer
    assert [step.target_draw_no for step in report.steps] == ["113000002", "113000003"]
    assert report.steps[0].training_draw_nos == ("113000001",)
    assert report.steps[1].training_draw_nos == ("113000001", "113000002")
    assert all(step.training_draw_count < 3 for step in report.steps)
    assert report.strategy_average_main_hits >= 0
    assert report.baseline_average_main_hits >= 0


def test_walk_forward_backtest_handles_player_selected_second_area():
    draws = (
        LotteryDraw(
            game_code="super-lotto638",
            draw_no="113000001",
            draw_date=date(2024, 1, 1),
            main_numbers=(1, 2, 3, 4, 5, 6),
            special_numbers=(1,),
            source="test",
        ),
        LotteryDraw(
            game_code="super-lotto638",
            draw_no="113000002",
            draw_date=date(2024, 1, 4),
            main_numbers=(2, 4, 8, 16, 25, 37),
            special_numbers=(6,),
            source="test",
        ),
    )

    report = run_walk_forward_backtest(
        game_code="super-lotto638",
        draws=draws,
        strategy="balanced",
        min_training_draws=1,
        baseline_seed=20260617,
    )

    step = report.steps[0]
    assert step.strategy_special_numbers is not None
    assert step.baseline_special_numbers is not None
    assert step.strategy_special_hits in (0, 1)
    assert step.baseline_special_hits in (0, 1)
