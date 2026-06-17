from __future__ import annotations

import csv
import io
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date

from tjg_api.domain.draw_history import LotteryDraw
from tjg_api.domain.game_rules import GameRuleValidationError, get_game_rule


class OfficialDrawImportValidationError(ValueError):
    """Raised when an official draw file cannot be interpreted safely."""


@dataclass(frozen=True)
class RejectedDrawRow:
    row_number: int
    game_code: str | None
    draw_no: str | None
    reason: str


@dataclass(frozen=True)
class OfficialDrawImportReport:
    source_id: str
    accepted_draws: tuple[LotteryDraw, ...]
    rejected_rows: tuple[RejectedDrawRow, ...]

    @property
    def accepted_count(self) -> int:
        return len(self.accepted_draws)

    @property
    def rejected_count(self) -> int:
        return len(self.rejected_rows)


_GAME_ALIASES = {
    "大樂透": "lotto649",
    "大樂透649": "lotto649",
    "lotto649": "lotto649",
    "威力彩": "super-lotto638",
    "superlotto638": "super-lotto638",
    "super-lotto638": "super-lotto638",
    "今彩539": "daily-cash",
    "dailycash": "daily-cash",
    "daily-cash": "daily-cash",
}

_GAME_NAME_ALIASES = ("遊戲名稱", "彩券名稱", "遊戲", "game", "gameName")
_DRAW_NO_ALIASES = ("期別", "期號", "期數", "drawNo", "draw_no")
_DRAW_DATE_ALIASES = ("開獎日期", "日期", "drawDate", "draw_date")
_SPECIAL_ALIASES = ("特別號", "特別號碼", "special", "specialNumber", "special_number")
_SECOND_AREA_ALIASES = ("第二區", "第二區號碼", "第二區獎號", "secondArea", "second_area")


def import_official_draw_csv_text(
    csv_text: str,
    *,
    source_id: str,
) -> OfficialDrawImportReport:
    normalized_source_id = _normalize_required_text(source_id, "source_id")
    reader = csv.DictReader(io.StringIO(csv_text))
    if reader.fieldnames is None:
        raise OfficialDrawImportValidationError("Official draw CSV must include a header row.")

    accepted_draws: list[LotteryDraw] = []
    rejected_rows: list[RejectedDrawRow] = []
    seen_keys: set[tuple[str, str]] = set()

    for row in reader:
        row_number = reader.line_num
        normalized_row = _normalize_row(row)
        game_code: str | None = None
        draw_no: str | None = None

        try:
            game_code = _game_code_from_row(normalized_row)
            draw_no = _draw_no_from_row(normalized_row)
            draw = _draw_from_row(
                normalized_row,
                game_code=game_code,
                draw_no=draw_no,
                source_id=normalized_source_id,
            )
            key = (draw.game_code, draw.draw_no)
            if key in seen_keys:
                raise OfficialDrawImportValidationError(
                    f"duplicate game/drawNo: {draw.game_code}/{draw.draw_no}"
                )

            seen_keys.add(key)
            accepted_draws.append(draw)
        except (KeyError, TypeError, ValueError, GameRuleValidationError) as exc:
            rejected_rows.append(
                RejectedDrawRow(
                    row_number=row_number,
                    game_code=game_code,
                    draw_no=draw_no,
                    reason=str(exc),
                )
            )

    return OfficialDrawImportReport(
        source_id=normalized_source_id,
        accepted_draws=tuple(
            sorted(accepted_draws, key=lambda draw: (draw.draw_date, draw.draw_no), reverse=True)
        ),
        rejected_rows=tuple(rejected_rows),
    )


def _draw_from_row(
    row: Mapping[str, str],
    *,
    game_code: str,
    draw_no: str,
    source_id: str,
) -> LotteryDraw:
    game = get_game_rule(game_code)
    draw_date = _draw_date_from_row(row)
    main_numbers = _main_numbers_from_row(row, game.main_pool.pick_count)
    special_numbers = (
        _special_numbers_from_row(row, game.special_pool.number_type)
        if game.special_pool is not None
        else None
    )

    validated = game.validate_draw_result(
        main_numbers=main_numbers,
        special_numbers=special_numbers,
    )

    return LotteryDraw(
        game_code=game.code,
        draw_no=draw_no,
        draw_date=draw_date,
        main_numbers=validated.main_numbers,
        special_numbers=validated.special_numbers,
        source=source_id,
    )


def _normalize_row(row: Mapping[str, str | None]) -> dict[str, str]:
    normalized: dict[str, str] = {}
    for key, value in row.items():
        if key is None:
            continue
        normalized[_normalize_header(key)] = "" if value is None else value.strip()
    return normalized


def _game_code_from_row(row: Mapping[str, str]) -> str:
    raw_game_name = _cell(row, _GAME_NAME_ALIASES)
    normalized_game_name = _normalize_game_name(raw_game_name)
    try:
        return _GAME_ALIASES[normalized_game_name]
    except KeyError as exc:
        raise OfficialDrawImportValidationError(
            f"Unsupported official game name: {raw_game_name}."
        ) from exc


def _draw_no_from_row(row: Mapping[str, str]) -> str:
    raw_draw_no = _cell(row, _DRAW_NO_ALIASES)
    draw_no = raw_draw_no.replace("第", "").replace("期", "").replace(" ", "").strip()
    if not draw_no:
        raise OfficialDrawImportValidationError("drawNo cannot be empty.")
    return draw_no


def _draw_date_from_row(row: Mapping[str, str]) -> date:
    raw_value = _cell(row, _DRAW_DATE_ALIASES)
    normalized = raw_value.strip()

    if re.fullmatch(r"\d{4}-\d{1,2}-\d{1,2}", normalized):
        return date.fromisoformat(normalized)

    match = re.fullmatch(
        r"(?P<year>\d{2,4})[./年/-](?P<month>\d{1,2})[./月/-](?P<day>\d{1,2})日?",
        normalized,
    )
    if match is None:
        raise OfficialDrawImportValidationError(f"Unsupported draw date format: {raw_value}.")

    year = int(match.group("year"))
    if year < 1911:
        year += 1911

    return date(year, int(match.group("month")), int(match.group("day")))


def _main_numbers_from_row(row: Mapping[str, str], pick_count: int) -> tuple[int, ...]:
    return tuple(_int_cell(row, _main_number_aliases(index)) for index in range(1, pick_count + 1))


def _special_numbers_from_row(row: Mapping[str, str], number_type: str) -> tuple[int, ...]:
    aliases = (
        (*_SECOND_AREA_ALIASES, *_SPECIAL_ALIASES)
        if number_type == "second_area"
        else (*_SPECIAL_ALIASES, *_SECOND_AREA_ALIASES)
    )
    return (_int_cell(row, aliases),)


def _main_number_aliases(index: int) -> tuple[str, ...]:
    return (
        f"獎號{index}",
        f"獎號 {index}",
        f"號碼{index}",
        f"中獎號碼{index}",
        f"主號{index}",
        f"主號號碼{index}",
        f"第一區{index}",
        f"第一區號碼{index}",
        f"第一區獎號{index}",
        f"number{index}",
        f"mainNumber{index}",
        f"main_number_{index}",
    )


def _int_cell(row: Mapping[str, str], aliases: Sequence[str]) -> int:
    raw_value = _cell(row, aliases)
    normalized = raw_value.replace(",", "").strip()
    if not re.fullmatch(r"\d+", normalized):
        raise OfficialDrawImportValidationError(f"Expected integer value, got: {raw_value}.")
    return int(normalized)


def _cell(row: Mapping[str, str], aliases: Sequence[str]) -> str:
    for alias in aliases:
        value = row.get(_normalize_header(alias))
        if value is not None and value.strip():
            return value.strip()

    raise OfficialDrawImportValidationError(f"Missing required column: {aliases[0]}.")


def _normalize_header(value: str) -> str:
    return value.strip().replace("\ufeff", "").replace(" ", "").lower()


def _normalize_game_name(value: str) -> str:
    return value.strip().replace(" ", "").lower()


def _normalize_required_text(value: str, field_name: str) -> str:
    normalized = value.strip()
    if not normalized:
        raise OfficialDrawImportValidationError(f"{field_name} cannot be empty.")
    return normalized
