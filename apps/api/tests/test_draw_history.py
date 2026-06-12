from datetime import date

import pytest

from tjg_api.domain.draw_history import (
    DRAW_HISTORY,
    DrawHistoryValidationError,
    import_draw_history,
    list_draws,
)


def test_default_draw_history_fixture_loads_and_sorts_by_latest_draw():
    assert len(DRAW_HISTORY) == 6

    lotto_draws = list_draws("lotto649")

    assert [draw.draw_no for draw in lotto_draws] == ["113000002", "113000001"]
    assert lotto_draws[0].draw_date == date(2024, 1, 5)
    assert lotto_draws[0].main_numbers == (1, 6, 18, 29, 33, 47)
    assert lotto_draws[0].special_numbers == (12,)


def test_list_draws_filters_by_draw_no_date_range_and_limit():
    draws = list_draws(
        "lotto649",
        draw_no="113000001",
        date_from=date(2024, 1, 1),
        date_to=date(2024, 1, 3),
        limit=1,
    )

    assert len(draws) == 1
    assert draws[0].draw_no == "113000001"


def test_list_draws_rejects_invalid_date_range():
    with pytest.raises(DrawHistoryValidationError, match="dateFrom"):
        list_draws("lotto649", date_from=date(2024, 1, 6), date_to=date(2024, 1, 1))


def test_import_draw_history_rejects_duplicate_game_draw_number():
    raw_data = [
        _daily_cash_draw(draw_no="112000001"),
        _daily_cash_draw(draw_no="112000001", main_numbers=[2, 8, 14, 25, 37]),
    ]

    with pytest.raises(DrawHistoryValidationError, match="duplicate game/drawNo"):
        import_draw_history(raw_data)


def test_import_draw_history_rejects_numbers_that_break_game_rules():
    raw_data = [_daily_cash_draw(main_numbers=[1, 2, 3, 4, 40])]

    with pytest.raises(DrawHistoryValidationError, match="outside 1-39"):
        import_draw_history(raw_data)


def _daily_cash_draw(
    *,
    draw_no: str = "112000001",
    main_numbers: list[int] | None = None,
) -> dict[str, object]:
    return {
        "gameCode": "daily-cash",
        "drawNo": draw_no,
        "drawDate": "2024-01-01",
        "mainNumbers": main_numbers or [1, 5, 12, 20, 39],
        "specialNumbers": None,
        "source": "test-fixture",
    }
