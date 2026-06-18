from datetime import date

import pytest

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.result_checking import (
    ResultCheckingService,
    ResultCheckingValidationError,
    check_selection_against_draw,
)


def test_lotto649_result_checking_handles_special_number_prize_tiers():
    draw = _draw(
        "lotto649",
        main_numbers=(1, 2, 3, 4, 5, 6),
        special_numbers=(7,),
    )

    cases = [
        ((1, 2, 3, 4, 5, 6), "lotto649-1", "頭獎", 6, 0),
        ((1, 2, 3, 4, 5, 7), "lotto649-2", "貳獎", 5, 1),
        ((1, 2, 3, 4, 5, 8), "lotto649-3", "參獎", 5, 0),
        ((1, 2, 3, 4, 7, 8), "lotto649-4", "肆獎", 4, 1),
        ((1, 2, 3, 4, 8, 9), "lotto649-5", "伍獎", 4, 0),
        ((1, 2, 3, 7, 8, 9), "lotto649-6", "陸獎", 3, 1),
        ((1, 2, 7, 8, 9, 10), "lotto649-7", "柒獎", 2, 1),
        ((1, 2, 3, 8, 9, 10), "lotto649-general", "普獎", 3, 0),
    ]

    for main_numbers, tier_code, tier_name, main_hits, special_hits in cases:
        result = check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=main_numbers,
            selected_special_numbers=None,
            draw=draw,
        )

        assert result.is_winning is True
        assert result.prize_tier is not None
        assert result.prize_tier.code == tier_code
        assert result.prize_tier.name == tier_name
        assert result.main_hit_count == main_hits
        assert result.special_hit_count == special_hits
        assert "不保證" in result.disclaimer


def test_lotto649_no_prize_when_hits_do_not_match_any_prize_tier():
    result = check_selection_against_draw(
        game_code="lotto649",
        selected_main_numbers=(1, 2, 8, 9, 10, 11),
        selected_special_numbers=None,
        draw=_draw("lotto649", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(7,)),
    )

    assert result.is_winning is False
    assert result.prize_tier is None
    assert result.main_hit_count == 2
    assert result.special_hit_count == 0
    assert result.matched_main_numbers == (1, 2)
    assert result.matched_special_numbers == ()


def test_lotto649_zero_hits_returns_no_prize_without_warnings():
    service = ResultCheckingService()

    result = service.check(
        game_code="lotto649",
        selected_main_numbers=(8, 9, 10, 11, 12, 13),
        selected_special_numbers=None,
        draw=_draw("lotto649", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(7,)),
    )

    assert result.is_winning is False
    assert result.prize_tier is None
    assert result.main_hit_count == 0
    assert result.special_hit_count == 0
    assert result.matched_main_numbers == ()
    assert result.matched_special_numbers == ()
    assert result.validation_warnings == ()


def test_lotto649_number_order_does_not_affect_result_checking():
    ordered_result = check_selection_against_draw(
        game_code="lotto649",
        selected_main_numbers=(1, 2, 3, 4, 5, 6),
        selected_special_numbers=None,
        draw=_draw("lotto649", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(7,)),
    )
    reversed_result = check_selection_against_draw(
        game_code="lotto649",
        selected_main_numbers=(6, 5, 4, 3, 2, 1),
        selected_special_numbers=None,
        draw=_draw("lotto649", main_numbers=(6, 5, 4, 3, 2, 1), special_numbers=(7,)),
    )

    assert reversed_result.main_hit_count == ordered_result.main_hit_count
    assert reversed_result.special_hit_count == ordered_result.special_hit_count
    assert reversed_result.matched_main_numbers == ordered_result.matched_main_numbers
    assert reversed_result.matched_special_numbers == ordered_result.matched_special_numbers
    assert reversed_result.prize_tier == ordered_result.prize_tier


def test_super_lotto638_result_checking_handles_second_area_tiers():
    draw = _draw(
        "super-lotto638",
        main_numbers=(1, 2, 3, 4, 5, 6),
        special_numbers=(8,),
    )

    cases = [
        ((1, 2, 3, 4, 5, 6), (8,), "super-lotto638-1", "頭獎", 6, 1),
        ((1, 2, 3, 4, 5, 6), (7,), "super-lotto638-2", "貳獎", 6, 0),
        ((1, 2, 3, 4, 5, 9), (8,), "super-lotto638-3", "參獎", 5, 1),
        ((1, 2, 3, 4, 5, 9), (7,), "super-lotto638-4", "肆獎", 5, 0),
        ((1, 2, 3, 4, 9, 10), (8,), "super-lotto638-5", "伍獎", 4, 1),
        ((1, 2, 3, 4, 9, 10), (7,), "super-lotto638-6", "陸獎", 4, 0),
        ((1, 2, 3, 9, 10, 11), (8,), "super-lotto638-7", "柒獎", 3, 1),
        ((1, 2, 9, 10, 11, 12), (8,), "super-lotto638-8", "捌獎", 2, 1),
        ((1, 2, 3, 9, 10, 11), (7,), "super-lotto638-9", "玖獎", 3, 0),
        ((1, 9, 10, 11, 12, 13), (8,), "super-lotto638-general", "普獎", 1, 1),
    ]

    for main_numbers, special_numbers, tier_code, tier_name, main_hits, special_hits in cases:
        result = check_selection_against_draw(
            game_code="super-lotto638",
            selected_main_numbers=main_numbers,
            selected_special_numbers=special_numbers,
            draw=draw,
        )

        assert result.is_winning is True
        assert result.prize_tier is not None
        assert result.prize_tier.code == tier_code
        assert result.prize_tier.name == tier_name
        assert result.main_hit_count == main_hits
        assert result.special_hit_count == special_hits


def test_daily_cash_result_checking_handles_fixed_prize_tiers():
    draw = _draw("daily-cash", main_numbers=(1, 2, 3, 4, 5), special_numbers=None)

    cases = [
        ((1, 2, 3, 4, 5), "daily-cash-1", "頭獎", 8_000_000),
        ((1, 2, 3, 4, 6), "daily-cash-2", "貳獎", 20_000),
        ((1, 2, 3, 6, 7), "daily-cash-3", "參獎", 300),
        ((1, 2, 6, 7, 8), "daily-cash-4", "肆獎", 50),
    ]

    for main_numbers, tier_code, tier_name, fixed_prize_amount in cases:
        result = check_selection_against_draw(
            game_code="daily-cash",
            selected_main_numbers=main_numbers,
            selected_special_numbers=None,
            draw=draw,
        )

        assert result.prize_tier is not None
        assert result.prize_tier.code == tier_code
        assert result.prize_tier.name == tier_name
        assert result.prize_tier.fixed_prize_amount == fixed_prize_amount


def test_daily_cash_zero_or_one_hit_returns_no_prize():
    draw = _draw("daily-cash", main_numbers=(1, 2, 3, 4, 5), special_numbers=None)

    for main_numbers, expected_hits in [
        ((6, 7, 8, 9, 10), 0),
        ((1, 6, 7, 8, 9), 1),
    ]:
        result = check_selection_against_draw(
            game_code="daily-cash",
            selected_main_numbers=main_numbers,
            selected_special_numbers=None,
            draw=draw,
        )

        assert result.is_winning is False
        assert result.prize_tier is None
        assert result.main_hit_count == expected_hits
        assert result.special_hit_count == 0


def test_result_checking_rejects_game_mismatch_and_invalid_selection():
    draw = _draw("daily-cash", main_numbers=(1, 2, 3, 4, 5), special_numbers=None)

    with pytest.raises(ResultCheckingValidationError, match="does not match draw game"):
        check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=None,
            draw=draw,
        )

    with pytest.raises(ResultCheckingValidationError, match="cannot repeat"):
        check_selection_against_draw(
            game_code="daily-cash",
            selected_main_numbers=(1, 1, 2, 3, 4),
            selected_special_numbers=None,
            draw=draw,
        )

    with pytest.raises(ResultCheckingValidationError, match="outside 1-49"):
        check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=(1, 2, 3, 4, 5, 50),
            selected_special_numbers=None,
            draw=_draw(
                "lotto649",
                main_numbers=(1, 2, 3, 4, 5, 6),
                special_numbers=(7,),
            ),
        )


def test_result_checking_rejects_unsupported_game_code():
    with pytest.raises(ResultCheckingValidationError, match="Unsupported game code"):
        check_selection_against_draw(
            game_code="unsupported-game",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=None,
            draw=_draw("lotto649", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(7,)),
        )


def test_result_checking_rejects_duplicate_draw_numbers():
    with pytest.raises(ResultCheckingValidationError, match="cannot repeat"):
        check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=None,
            draw=_draw(
                "lotto649",
                main_numbers=(1, 1, 2, 3, 4, 5),
                special_numbers=(6,),
            ),
        )


def test_lotto649_rejects_invalid_special_number_inputs():
    draw = _draw("lotto649", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(7,))

    with pytest.raises(
        ResultCheckingValidationError,
        match="does not accept a player-selected special number",
    ):
        check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=(7,),
            draw=draw,
        )

    with pytest.raises(ResultCheckingValidationError, match="outside 1-49"):
        check_selection_against_draw(
            game_code="lotto649",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=None,
            draw=_draw(
                "lotto649",
                main_numbers=(1, 2, 3, 4, 5, 6),
                special_numbers=(50,),
            ),
        )


def test_super_lotto638_rejects_invalid_second_area_numbers():
    with pytest.raises(ResultCheckingValidationError, match="outside 1-8"):
        check_selection_against_draw(
            game_code="super-lotto638",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=(9,),
            draw=_draw("super-lotto638", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(8,)),
        )

    with pytest.raises(ResultCheckingValidationError, match="outside 1-8"):
        check_selection_against_draw(
            game_code="super-lotto638",
            selected_main_numbers=(1, 2, 3, 4, 5, 6),
            selected_special_numbers=(8,),
            draw=_draw("super-lotto638", main_numbers=(1, 2, 3, 4, 5, 6), special_numbers=(9,)),
        )


def _draw(
    game_code: str,
    *,
    main_numbers: tuple[int, ...],
    special_numbers: tuple[int, ...] | None,
) -> LotteryDraw:
    return LotteryDraw(
        game_code=game_code,
        draw_no="115000001",
        draw_date=date(2026, 1, 1),
        main_numbers=main_numbers,
        special_numbers=special_numbers,
        source="test",
    )
