from __future__ import annotations

import csv
import hashlib
import io
import re
import unicodedata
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
class AcceptedDrawRow:
    row_number: int
    draw: LotteryDraw


@dataclass(frozen=True)
class OfficialDrawImportQualityReport:
    total_rows: int
    accepted_rows: int
    rejected_rows: int
    duplicate_rows: int
    deferred_checks: tuple[str, ...]


@dataclass(frozen=True)
class OfficialDrawImportReport:
    source_id: str
    format_version: str
    source_checksum: str
    total_rows: int
    accepted_rows: tuple[AcceptedDrawRow, ...]
    rejected_rows: tuple[RejectedDrawRow, ...]
    quality_report: OfficialDrawImportQualityReport

    @property
    def accepted_draws(self) -> tuple[LotteryDraw, ...]:
        return tuple(row.draw for row in self.accepted_rows)

    @property
    def accepted_count(self) -> int:
        return len(self.accepted_rows)

    @property
    def rejected_count(self) -> int:
        return len(self.rejected_rows)


@dataclass(frozen=True)
class OfficialColumnDefinition:
    canonical_name: str
    aliases: tuple[str, ...]
    required: bool
    description: str
    required_for_game_codes: tuple[str, ...] = ()


@dataclass(frozen=True)
class OfficialDrawFormatDefinition:
    format_version: str
    source_ids: tuple[str, ...]
    encoding: str
    delimiter: str
    columns: tuple[OfficialColumnDefinition, ...]
    cleaning_rules: tuple[str, ...]


_GAME_ALIASES = {
    "大樂透": "lotto649",
    "大樂透649": "lotto649",
    "lotto6/49": "lotto649",
    "lotto649": "lotto649",
    "威力彩": "super-lotto638",
    "威力彩638": "super-lotto638",
    "superlotto6/38": "super-lotto638",
    "superlotto638": "super-lotto638",
    "super-lotto638": "super-lotto638",
    "今彩539": "daily-cash",
    "今彩5/39": "daily-cash",
    "dailycash": "daily-cash",
    "daily-cash": "daily-cash",
}

_GAME_NAME_ALIASES = ("遊戲名稱", "彩券名稱", "遊戲", "game", "gameName")
_DRAW_NO_ALIASES = ("期別", "第期別", "期號", "第期號", "期數", "drawNo", "draw_no")
_DRAW_DATE_ALIASES = ("開獎日期", "日期", "drawDate", "draw_date")
_SPECIAL_ALIASES = ("特別號", "特別號碼", "special", "specialNumber", "special_number")
_SECOND_AREA_ALIASES = ("第二區", "第二區號碼", "第二區獎號", "secondArea", "second_area")
_IGNORED_OFFICIAL_METADATA_ALIASES = (
    ("ignored_sales_amount", ("銷售總額", "銷售金額", "salesAmount", "sales_amount")),
    ("ignored_sales_count", ("銷售注數", "salesCount", "sales_count")),
    ("ignored_total_prize", ("總獎金", "獎金總額", "totalPrize", "total_prize")),
)


def import_official_draw_csv_text(
    csv_text: str,
    *,
    source_id: str,
    source_checksum: str | None = None,
) -> OfficialDrawImportReport:
    normalized_source_id = _normalize_required_text(source_id, "source_id")
    normalized_source_checksum = _source_checksum(csv_text, source_checksum)
    reader = csv.DictReader(io.StringIO(csv_text), skipinitialspace=True)
    if reader.fieldnames is None:
        raise OfficialDrawImportValidationError("Official draw CSV must include a header row.")

    accepted_rows: list[AcceptedDrawRow] = []
    rejected_rows: list[RejectedDrawRow] = []
    seen_keys: set[tuple[str, str]] = set()
    total_rows = 0

    for row in reader:
        total_rows += 1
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
            accepted_rows.append(AcceptedDrawRow(row_number=row_number, draw=draw))
        except (KeyError, TypeError, ValueError, GameRuleValidationError) as exc:
            rejected_rows.append(
                RejectedDrawRow(
                    row_number=row_number,
                    game_code=game_code,
                    draw_no=draw_no,
                    reason=str(exc),
                )
            )

    sorted_accepted_rows = tuple(
        sorted(
            accepted_rows,
            key=lambda accepted_row: (
                accepted_row.draw.draw_date,
                accepted_row.draw.draw_no,
            ),
            reverse=True,
        )
    )
    rejected_row_tuple = tuple(rejected_rows)
    return OfficialDrawImportReport(
        source_id=normalized_source_id,
        format_version=OFFICIAL_DRAW_FORMAT.format_version,
        source_checksum=normalized_source_checksum,
        total_rows=total_rows,
        accepted_rows=sorted_accepted_rows,
        rejected_rows=rejected_row_tuple,
        quality_report=OfficialDrawImportQualityReport(
            total_rows=total_rows,
            accepted_rows=len(sorted_accepted_rows),
            rejected_rows=len(rejected_row_tuple),
            duplicate_rows=sum(
                1
                for rejected_row in rejected_row_tuple
                if "duplicate game/drawNo" in rejected_row.reason
            ),
            deferred_checks=(
                "future-date policy",
                "missing-period continuity",
                "yearly completeness",
            ),
        ),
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
        normalized[_normalize_header(key)] = "" if value is None else _normalize_cell(value)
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
    draw_no = re.sub(r"\s+", "", raw_draw_no.replace("第", "").replace("期", ""))
    if not draw_no:
        raise OfficialDrawImportValidationError("drawNo cannot be empty.")
    return draw_no


def _draw_date_from_row(row: Mapping[str, str]) -> date:
    raw_value = _cell(row, _DRAW_DATE_ALIASES)
    normalized = (
        raw_value.strip()
        .replace("中華民國", "")
        .replace("民國", "")
        .replace("西元", "")
        .strip()
    )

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


OFFICIAL_DRAW_FORMAT = OfficialDrawFormatDefinition(
    format_version="taiwan-lottery-official-draws-v1",
    source_ids=("taiwanlottery-result-download", "data-gov-tw-dataset-72921"),
    encoding="utf-8-sig",
    delimiter=",",
    columns=(
        OfficialColumnDefinition(
            canonical_name="game_name",
            aliases=_GAME_NAME_ALIASES,
            required=True,
            description="Official lottery game name mapped to the project game code.",
        ),
        OfficialColumnDefinition(
            canonical_name="draw_no",
            aliases=_DRAW_NO_ALIASES,
            required=True,
            description="Draw period number normalized without 第/期 wrappers.",
        ),
        OfficialColumnDefinition(
            canonical_name="draw_date",
            aliases=_DRAW_DATE_ALIASES,
            required=True,
            description="Draw date normalized to Gregorian ISO date.",
        ),
        *(
            OfficialColumnDefinition(
                canonical_name=f"main_number_{index}",
                aliases=_main_number_aliases(index),
                required=index <= 5,
                required_for_game_codes=(
                    ("lotto649", "super-lotto638") if index == 6 else ()
                ),
                description=f"Main draw number {index}.",
            )
            for index in range(1, 7)
        ),
        OfficialColumnDefinition(
            canonical_name="special_number",
            aliases=_SPECIAL_ALIASES,
            required=False,
            required_for_game_codes=("lotto649",),
            description="Lotto 6/49 special number.",
        ),
        OfficialColumnDefinition(
            canonical_name="second_area_number",
            aliases=_SECOND_AREA_ALIASES,
            required=False,
            required_for_game_codes=("super-lotto638",),
            description="Super Lotto 6/38 second-area number.",
        ),
        *(
            OfficialColumnDefinition(
                canonical_name=canonical_name,
                aliases=aliases,
                required=False,
                description="Official metadata accepted but ignored by draw-history import.",
            )
            for canonical_name, aliases in _IGNORED_OFFICIAL_METADATA_ALIASES
        ),
    ),
    cleaning_rules=(
        "Strip UTF-8 BOM, leading/trailing whitespace, and repeated inner whitespace.",
        "Normalize Unicode with NFKC so full-width digits and punctuation become ASCII.",
        "Normalize draw numbers by removing 第 and 期 wrappers.",
        "Normalize ROC dates by converting year + 1911 and storing Gregorian dates.",
        "Validate all draw numbers through game-specific lottery rules before accepting rows.",
    ),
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
    normalized = _normalize_cell(value).replace("\ufeff", "")
    return re.sub(r"\s+", "", normalized).lower()


def _normalize_game_name(value: str) -> str:
    normalized = _normalize_cell(value)
    return re.sub(r"\s+", "", normalized).lower()


def _normalize_required_text(value: str, field_name: str) -> str:
    normalized = _normalize_cell(value)
    if not normalized:
        raise OfficialDrawImportValidationError(f"{field_name} cannot be empty.")
    return normalized


def _source_checksum(csv_text: str, source_checksum: str | None) -> str:
    if source_checksum is None:
        return hashlib.sha256(csv_text.encode("utf-8")).hexdigest()

    normalized = _normalize_required_text(source_checksum, "source_checksum").lower()
    if not re.fullmatch(r"[0-9a-f]{64}", normalized):
        raise OfficialDrawImportValidationError("source_checksum must be a SHA-256 hex digest.")
    return normalized


def _normalize_cell(value: str) -> str:
    normalized = unicodedata.normalize("NFKC", value).replace("\ufeff", "")
    return re.sub(r"\s+", " ", normalized).strip()
