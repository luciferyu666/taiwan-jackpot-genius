import pytest

from tjg_api.domain.game_rules import (
    GAME_RULES,
    GameRuleValidationError,
    assert_unique_game_codes,
    get_game_rule,
    list_game_rules,
)


def test_mvp_game_rules_are_registered():
    assert set(GAME_RULES) == {"lotto649", "super-lotto638", "daily-cash"}
    assert_unique_game_codes(list_game_rules())


def test_jackpot_combination_counts_match_product_baseline():
    assert get_game_rule("lotto649").jackpot_combinations == 13_983_816
    assert get_game_rule("super-lotto638").jackpot_combinations == 22_085_448
    assert get_game_rule("daily-cash").jackpot_combinations == 575_757


def test_daily_cash_validates_main_number_count_range_and_sorting():
    game = get_game_rule("daily-cash")

    validated = game.validate_player_selection([39, 1, 12, 5, 20])

    assert validated.main_numbers == (1, 5, 12, 20, 39)
    assert validated.special_numbers is None


def test_daily_cash_rejects_duplicates():
    game = get_game_rule("daily-cash")

    with pytest.raises(GameRuleValidationError, match="cannot repeat"):
        game.validate_player_selection([1, 2, 3, 4, 4])


def test_lotto649_rejects_player_selected_special_number():
    game = get_game_rule("lotto649")

    with pytest.raises(GameRuleValidationError, match="does not accept"):
        game.validate_player_selection([1, 2, 3, 4, 5, 6], [7])


def test_lotto649_draw_special_cannot_overlap_main_number():
    game = get_game_rule("lotto649")

    with pytest.raises(GameRuleValidationError, match="cannot repeat main"):
        game.validate_draw_result([1, 2, 3, 4, 5, 6], [6])


def test_super_lotto_requires_second_area_player_selection():
    game = get_game_rule("super-lotto638")

    with pytest.raises(GameRuleValidationError, match="requires"):
        game.validate_player_selection([1, 2, 3, 4, 5, 6])


def test_super_lotto_accepts_second_area_overlap_with_main_value():
    game = get_game_rule("super-lotto638")

    validated = game.validate_player_selection([1, 2, 3, 4, 5, 6], [6])

    assert validated.main_numbers == (1, 2, 3, 4, 5, 6)
    assert validated.special_numbers == (6,)


def test_unknown_game_code_raises_validation_error():
    with pytest.raises(GameRuleValidationError, match="Unsupported game code"):
        get_game_rule("unknown")

