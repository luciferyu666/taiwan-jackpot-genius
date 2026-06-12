from __future__ import annotations

from dataclasses import dataclass
from math import comb
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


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

    def validate_numbers(self, numbers: Sequence[int]) -> Tuple[int, ...]:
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
    main_numbers: Tuple[int, ...]
    special_numbers: Optional[Tuple[int, ...]]


@dataclass(frozen=True)
class GameRule:
    code: str
    name: str
    main_pool: NumberPool
    jackpot_combinations: int
    special_pool: Optional[NumberPool] = None
    ticket_price: Optional[int] = None

    @property
    def player_selected_number_types(self) -> Tuple[str, ...]:
        number_types = ["main"]
        if self.special_pool and self.special_pool.is_player_selected:
            number_types.append(self.special_pool.number_type)
        return tuple(number_types)

    def validate_player_selection(
        self,
        main_numbers: Sequence[int],
        special_numbers: Optional[Sequence[int]] = None,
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
        special_numbers: Optional[Sequence[int]] = None,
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


GAME_RULES: Dict[str, GameRule] = {
    "lotto649": GameRule(
        code="lotto649",
        name="大樂透",
        main_pool=NumberPool(
            number_type="main",
            name="主號",
            min_value=1,
            max_value=49,
            pick_count=6,
            is_player_selected=True,
        ),
        special_pool=NumberPool(
            number_type="special",
            name="特別號",
            min_value=1,
            max_value=49,
            pick_count=1,
            is_player_selected=False,
            allow_overlap_with_main=False,
        ),
        jackpot_combinations=comb(49, 6),
        ticket_price=50,
    ),
    "super-lotto638": GameRule(
        code="super-lotto638",
        name="威力彩",
        main_pool=NumberPool(
            number_type="main",
            name="第一區",
            min_value=1,
            max_value=38,
            pick_count=6,
            is_player_selected=True,
        ),
        special_pool=NumberPool(
            number_type="second_area",
            name="第二區",
            min_value=1,
            max_value=8,
            pick_count=1,
            is_player_selected=True,
        ),
        jackpot_combinations=comb(38, 6) * 8,
        ticket_price=100,
    ),
    "daily-cash": GameRule(
        code="daily-cash",
        name="今彩 539",
        main_pool=NumberPool(
            number_type="main",
            name="主號",
            min_value=1,
            max_value=39,
            pick_count=5,
            is_player_selected=True,
        ),
        jackpot_combinations=comb(39, 5),
        ticket_price=50,
    ),
}


def list_game_rules() -> List[GameRule]:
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

