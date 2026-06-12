from datetime import date

import pytest

from tjg_api.domain.draw_stats import DrawStatsValidationError, get_draw_stats


def test_draw_stats_builds_frequency_hot_cold_and_missing_periods():
    stats = get_draw_stats("lotto649", top_count=3)

    assert stats.game_code == "lotto649"
    assert stats.draw_count == 2
    assert stats.date_from == date(2024, 1, 2)
    assert stats.date_to == date(2024, 1, 5)
    assert stats.latest_draw_no == "113000002"
    assert len(stats.pools) == 2

    main_pool = stats.pools[0]
    assert main_pool.number_type == "main"
    assert [item.number for item in main_pool.hot_numbers] == [1, 6, 18]
    assert [item.number for item in main_pool.cold_numbers] == [2, 4, 5]

    number_one = main_pool.frequencies[0]
    assert number_one.number == 1
    assert number_one.hit_count == 1
    assert number_one.hit_rate == 0.5
    assert number_one.missing_periods == 0

    number_two = main_pool.frequencies[1]
    assert number_two.number == 2
    assert number_two.hit_count == 0
    assert number_two.hit_rate == 0.0
    assert number_two.missing_periods == 2


def test_draw_stats_includes_special_pool_when_game_has_special_numbers():
    stats = get_draw_stats("super-lotto638", top_count=2)

    assert [pool.number_type for pool in stats.pools] == ["main", "second_area"]
    second_area_pool = stats.pools[1]
    assert [item.number for item in second_area_pool.hot_numbers] == [8, 6]
    assert second_area_pool.frequencies[7].number == 8
    assert second_area_pool.frequencies[7].hit_count == 1
    assert second_area_pool.frequencies[7].missing_periods == 0


def test_draw_stats_omits_special_pool_when_game_has_no_special_numbers():
    stats = get_draw_stats("daily-cash")

    assert [pool.number_type for pool in stats.pools] == ["main"]


def test_draw_stats_respects_date_filter():
    stats = get_draw_stats("lotto649", date_to=date(2024, 1, 3), top_count=2)

    assert stats.draw_count == 1
    assert stats.latest_draw_no == "113000001"
    assert [item.number for item in stats.pools[0].hot_numbers] == [3, 12]
    assert stats.pools[0].frequencies[0].number == 1
    assert stats.pools[0].frequencies[0].missing_periods == 1


def test_draw_stats_returns_empty_hot_and_cold_numbers_when_no_draws_match():
    stats = get_draw_stats(
        "lotto649",
        date_from=date(2030, 1, 1),
        date_to=date(2030, 1, 2),
    )

    assert stats.draw_count == 0
    assert stats.latest_draw_no is None
    assert stats.pools[0].hot_numbers == ()
    assert stats.pools[0].cold_numbers == ()
    assert stats.pools[0].frequencies[0].hit_count == 0
    assert stats.pools[0].frequencies[0].missing_periods == 0


def test_draw_stats_rejects_invalid_top_count():
    with pytest.raises(DrawStatsValidationError, match="top"):
        get_draw_stats("lotto649", top_count=0)
