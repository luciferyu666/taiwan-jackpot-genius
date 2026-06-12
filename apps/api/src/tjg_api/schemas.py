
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
    special_pool: NumberPoolSchema | None = Field(default=None, alias="specialPool")
    jackpot_combinations: int = Field(alias="jackpotCombinations")
    ticket_price: int | None = Field(default=None, alias="ticketPrice")
    player_selected_number_types: list[str] = Field(alias="playerSelectedNumberTypes")


class LotteryDrawSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    game_code: str = Field(alias="gameCode")
    draw_no: str = Field(alias="drawNo")
    draw_date: str = Field(alias="drawDate")
    main_numbers: list[int] = Field(alias="mainNumbers")
    special_numbers: list[int] | None = Field(default=None, alias="specialNumbers")
    source: str


class SelectionValidationRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    main_numbers: list[int] = Field(alias="mainNumbers")
    special_numbers: list[int] | None = Field(default=None, alias="specialNumbers")


class SelectionValidationResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    valid: bool
    game_code: str = Field(alias="gameCode")
    main_numbers: list[int] = Field(alias="mainNumbers")
    special_numbers: list[int] | None = Field(default=None, alias="specialNumbers")


class ErrorResponse(BaseModel):
    detail: str
