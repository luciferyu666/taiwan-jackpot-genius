from __future__ import annotations

import json
import os
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, cast

from tjg_api.domain.game_rules import GameRuleValidationError, get_game_rule


class DrawHistoryValidationError(ValueError):
    """Raised when draw-history fixture data is invalid or cannot be queried."""


@dataclass(frozen=True)
class LotteryDraw:
    game_code: str
    draw_no: str
    draw_date: date
    main_numbers: tuple[int, ...]
    special_numbers: tuple[int, ...] | None
    source: str


def list_draws(
    game_code: str,
    *,
    draw_no: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
    limit: int = 20,
    draw_history: Sequence[LotteryDraw] | None = None,
) -> list[LotteryDraw]:
    get_game_rule(game_code)

    if limit < 1:
        raise DrawHistoryValidationError("Draw history limit must be at least 1.")

    if date_from and date_to and date_from > date_to:
        raise DrawHistoryValidationError("dateFrom must be before or equal to dateTo.")

    source = DRAW_HISTORY if draw_history is None else draw_history
    draws = [draw for draw in source if draw.game_code == game_code]

    if draw_no is not None:
        draws = [draw for draw in draws if draw.draw_no == draw_no]
    if date_from is not None:
        draws = [draw for draw in draws if draw.draw_date >= date_from]
    if date_to is not None:
        draws = [draw for draw in draws if draw.draw_date <= date_to]

    return draws[:limit]


def load_draw_history(path: Path | None = None) -> tuple[LotteryDraw, ...]:
    fixture_path = path if path is not None else _draw_history_fixture_path()
    with fixture_path.open("r", encoding="utf-8") as file:
        raw_data = json.load(file)

    return import_draw_history(raw_data)


def import_draw_history(raw_data: object) -> tuple[LotteryDraw, ...]:
    if not isinstance(raw_data, list):
        raise DrawHistoryValidationError("Draw history fixture must be a list.")

    draws: list[LotteryDraw] = []
    for index, item in enumerate(raw_data, start=1):
        if not isinstance(item, Mapping):
            raise DrawHistoryValidationError(f"Draw fixture row {index} must be an object.")

        try:
            draws.append(_draw_from_mapping(cast(Mapping[str, Any], item)))
        except (KeyError, TypeError, ValueError, GameRuleValidationError) as exc:
            raise DrawHistoryValidationError(
                f"Draw fixture row {index} is invalid: {exc}"
            ) from exc

    _assert_unique_draws(draws)
    return tuple(sorted(draws, key=lambda draw: (draw.draw_date, draw.draw_no), reverse=True))


def _draw_from_mapping(data: Mapping[str, Any]) -> LotteryDraw:
    game_code = _required_string(data, "gameCode")
    draw_no = _required_string(data, "drawNo")
    draw_date = date.fromisoformat(_required_string(data, "drawDate"))
    main_numbers = _numbers_from_data(data["mainNumbers"], "mainNumbers")
    special_numbers = (
        None
        if data.get("specialNumbers") is None
        else _numbers_from_data(data["specialNumbers"], "specialNumbers")
    )
    source = _required_string(data, "source")

    validated = get_game_rule(game_code).validate_draw_result(
        main_numbers=main_numbers,
        special_numbers=special_numbers,
    )

    return LotteryDraw(
        game_code=game_code,
        draw_no=draw_no,
        draw_date=draw_date,
        main_numbers=validated.main_numbers,
        special_numbers=validated.special_numbers,
        source=source,
    )


def _numbers_from_data(raw_value: object, field_name: str) -> tuple[int, ...]:
    if not isinstance(raw_value, list):
        raise DrawHistoryValidationError(f"{field_name} must be a list.")

    values: list[int] = []
    for value in raw_value:
        if isinstance(value, bool) or not isinstance(value, int):
            raise DrawHistoryValidationError(f"{field_name} values must be integers.")
        values.append(value)

    return tuple(values)


def _required_string(data: Mapping[str, Any], field_name: str) -> str:
    value = data[field_name]
    if not isinstance(value, str):
        raise DrawHistoryValidationError(f"{field_name} must be a string.")

    normalized = value.strip()
    if not normalized:
        raise DrawHistoryValidationError(f"{field_name} cannot be empty.")

    return normalized


def _assert_unique_draws(draws: Sequence[LotteryDraw]) -> None:
    keys = [(draw.game_code, draw.draw_no) for draw in draws]
    if len(keys) != len(set(keys)):
        raise DrawHistoryValidationError("Draw history fixture contains duplicate game/drawNo.")


def _draw_history_fixture_path() -> Path:
    env_path = os.environ.get("TJG_DRAW_HISTORY_PATH")
    if env_path:
        return Path(env_path)

    return Path(__file__).resolve().parents[1] / "fixtures" / "draw-history.json"


DRAW_HISTORY = load_draw_history()
