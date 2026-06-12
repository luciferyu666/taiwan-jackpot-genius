import pytest

from tjg_api.domain.recommendations import (
    MODEL_VERSION,
    RecommendationValidationError,
    generate_recommendations,
)


def test_generate_balanced_recommendations_uses_stats_and_validates_game_rules():
    batch = generate_recommendations(
        game_code="lotto649",
        strategy="balanced",
        count=2,
        target_draw_no="113000003",
        disclaimer_accepted=True,
    )

    assert batch.game_code == "lotto649"
    assert batch.strategy == "balanced"
    assert batch.model_version == MODEL_VERSION
    assert batch.target_draw_no == "113000003"
    assert "不保證中獎" in batch.disclaimer
    assert len(batch.recommendations) == 2

    first = batch.recommendations[0]
    assert first.main_numbers == (1, 2, 4, 5, 6, 18)
    assert first.special_numbers is None
    assert first.score == 0.25
    assert first.explanation[-1] == "號碼已依 大樂透 遊戲規則驗證。"


def test_generate_balanced_recommendations_handles_player_selected_second_area():
    batch = generate_recommendations(
        game_code="super-lotto638",
        strategy="balanced",
        count=1,
        disclaimer_accepted=True,
    )

    recommendation = batch.recommendations[0]
    assert recommendation.main_numbers == (1, 3, 4, 5, 8, 13)
    assert recommendation.special_numbers == (8,)


def test_generate_recommendations_rejects_missing_disclaimer_acceptance():
    with pytest.raises(RecommendationValidationError, match="disclaimerAccepted"):
        generate_recommendations(
            game_code="lotto649",
            strategy="balanced",
            count=1,
            disclaimer_accepted=False,
        )


def test_generate_recommendations_rejects_unsupported_strategy():
    with pytest.raises(RecommendationValidationError, match="Unsupported"):
        generate_recommendations(
            game_code="lotto649",
            strategy="hot-only",
            count=1,
            disclaimer_accepted=True,
        )


def test_generate_recommendations_rejects_blank_target_draw_no():
    with pytest.raises(RecommendationValidationError, match="targetDrawNo"):
        generate_recommendations(
            game_code="lotto649",
            strategy="balanced",
            count=1,
            target_draw_no=" ",
            disclaimer_accepted=True,
        )
