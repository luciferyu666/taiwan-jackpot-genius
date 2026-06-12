from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class NumberPoolSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    number_type: str = Field(alias="numberType")
    name: str
    min_value: int = Field(alias="minValue")
    max_value: int = Field(alias="maxValue")
    pick_count: int = Field(alias="pickCount")
    is_player_selected: bool = Field(alias="isPlayerSelected")


class GameRuleSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    code: str
    name: str
    main_pool: NumberPoolSchema = Field(alias="mainPool")
    special_pool: Optional[NumberPoolSchema] = Field(default=None, alias="specialPool")
    jackpot_combinations: int = Field(alias="jackpotCombinations")
    ticket_price: Optional[int] = Field(default=None, alias="ticketPrice")
    player_selected_number_types: List[str] = Field(alias="playerSelectedNumberTypes")


class SelectionValidationRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    main_numbers: List[int] = Field(alias="mainNumbers")
    special_numbers: Optional[List[int]] = Field(default=None, alias="specialNumbers")


class SelectionValidationResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    valid: bool
    game_code: str = Field(alias="gameCode")
    main_numbers: List[int] = Field(alias="mainNumbers")
    special_numbers: Optional[List[int]] = Field(default=None, alias="specialNumbers")


class ErrorResponse(BaseModel):
    detail: str

