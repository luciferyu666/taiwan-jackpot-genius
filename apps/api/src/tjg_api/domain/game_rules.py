from __future__ import annotations

import json
import os
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast


class GameRuleValidationError(ValueError):
    """Raised when lottery numbers do not satisfy a game's rule set."""


@dataclass(frozen=True)
class NumberPool:
    number_type: str
    name: str
    min_value: int
    max_value: int
    pick_count: int
    is_player_selected: bool
    allow_overlap_with_main: bool = True

    def validate_numbers(self, numbers: Sequence[int]) -> tuple[int, ...]:
        values = tuple(numbers)

        if len(values) != self.pick_count:
            raise GameRuleValidationError(
                f"{self.name} requires exactly {self.pick_count} number(s)."
            )

        for value in values:
            if isinstance(value, bool) or not isinstance(value, int):
                raise GameRuleValidationError(f"{self.name} numbers must be integers.")
            if value < self.min_value or value > self.max_value:
                raise GameRuleValidationError(
                    f"{self.name} number {value} is outside "
                    f"{self.min_value}-{self.max_value}."
                )

        if len(set(values)) != len(values):
            raise GameRuleValidationError(f"{self.name} numbers cannot repeat.")

        return tuple(sorted(values))


@dataclass(frozen=True)
class ValidatedNumbers:
    game_code: str
    main_numbers: tuple[int, ...]
    special_numbers: tuple[int, ...] | None


@dataclass(frozen=True)
class GameRule:
    code: str
    name: str
    main_pool: NumberPool
    jackpot_combinations: int
    special_pool: NumberPool | None = None
    ticket_price: int | None = None

    @property
    def player_selected_number_types(self) -> tuple[str, ...]:
        number_types = ["main"]
        if self.special_pool and self.special_pool.is_player_selected:
            number_types.append(self.special_pool.number_type)
        return tuple(number_types)

    def validate_player_selection(
        self,
        main_numbers: Sequence[int],
        special_numbers: Sequence[int] | None = None,
    ) -> ValidatedNumbers:
        main_values = self.main_pool.validate_numbers(main_numbers)

        if self.special_pool is None or not self.special_pool.is_player_selected:
            if special_numbers:
                raise GameRuleValidationError(
                    f"{self.name} does not accept a player-selected special number."
                )
            return ValidatedNumbers(self.code, main_values, None)

        if special_numbers is None:
            raise GameRuleValidationError(
                f"{self.name} requires {self.special_pool.name} selection."
            )

        special_values = self.special_pool.validate_numbers(special_numbers)
        self._validate_special_overlap(main_values, special_values)
        return ValidatedNumbers(self.code, main_values, special_values)

    def validate_draw_result(
        self,
        main_numbers: Sequence[int],
        special_numbers: Sequence[int] | None = None,
    ) -> ValidatedNumbers:
        main_values = self.main_pool.validate_numbers(main_numbers)

        if self.special_pool is None:
            if special_numbers:
                raise GameRuleValidationError(f"{self.name} does not have special numbers.")
            return ValidatedNumbers(self.code, main_values, None)

        if special_numbers is None:
            raise GameRuleValidationError(f"{self.name} requires {self.special_pool.name}.")

        special_values = self.special_pool.validate_numbers(special_numbers)
        self._validate_special_overlap(main_values, special_values)
        return ValidatedNumbers(self.code, main_values, special_values)

    def _validate_special_overlap(
        self,
        main_numbers: Sequence[int],
        special_numbers: Sequence[int],
    ) -> None:
        if not self.special_pool or self.special_pool.allow_overlap_with_main:
            return

        overlap = set(main_numbers).intersection(special_numbers)
        if overlap:
            raise GameRuleValidationError(
                f"{self.special_pool.name} cannot repeat main number(s): "
                f"{', '.join(str(value) for value in sorted(overlap))}."
            )


GAME_RULES: dict[str, GameRule] = {}


def list_game_rules() -> list[GameRule]:
    return [GAME_RULES[code] for code in sorted(GAME_RULES)]


def get_game_rule(code: str) -> GameRule:
    try:
        return GAME_RULES[code]
    except KeyError as exc:
        raise GameRuleValidationError(f"Unsupported game code: {code}.") from exc


def assert_unique_game_codes(game_rules: Iterable[GameRule]) -> None:
    codes = [game.code for game in game_rules]
    if len(codes) != len(set(codes)):
        raise GameRuleValidationError("Game rule codes must be unique.")


def _shared_game_config_path() -> Path:
    env_path = os.environ.get("TJG_GAME_CONFIG_PATH")
    if env_path:
        return Path(env_path)

    current_file = Path(__file__).resolve()
    for parent in current_file.parents:
        candidate = parent / "packages" / "shared" / "config" / "lottery-games.json"
        if candidate.exists():
            return candidate

    raise GameRuleValidationError("Shared lottery game config file was not found.")


def _load_game_rules() -> dict[str, GameRule]:
    config_path = _shared_game_config_path()
    with config_path.open("r", encoding="utf-8") as file:
        raw_data = json.load(file)

    if not isinstance(raw_data, list):
        raise GameRuleValidationError("Shared lottery game config must be a list.")

    game_rules = [
        _game_rule_from_config(cast(Mapping[str, Any], item)) for item in raw_data
    ]
    assert_unique_game_codes(game_rules)
    return {game.code: game for game in game_rules}


def _game_rule_from_config(data: Mapping[str, Any]) -> GameRule:
    special_pool_data = data.get("specialPool")
    special_pool = (
        _number_pool_from_config(cast(Mapping[str, Any], special_pool_data))
        if special_pool_data is not None
        else None
    )

    return GameRule(
        code=str(data["code"]),
        name=str(data["name"]),
        main_pool=_number_pool_from_config(cast(Mapping[str, Any], data["mainPool"])),
        special_pool=special_pool,
        jackpot_combinations=int(data["jackpotCombinations"]),
        ticket_price=int(data["ticketPrice"]),
    )


def _number_pool_from_config(data: Mapping[str, Any]) -> NumberPool:
    return NumberPool(
        number_type=str(data["numberType"]),
        name=str(data["name"]),
        min_value=int(data["minValue"]),
        max_value=int(data["maxValue"]),
        pick_count=int(data["pickCount"]),
        is_player_selected=bool(data["isPlayerSelected"]),
        allow_overlap_with_main=bool(data["allowOverlapWithMain"]),
    )


GAME_RULES = _load_game_rules()
