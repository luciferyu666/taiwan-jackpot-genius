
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


class NumberFrequencySchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    number: int
    hit_count: int = Field(alias="hitCount")
    hit_rate: float = Field(alias="hitRate")
    missing_periods: int = Field(alias="missingPeriods")


class NumberPoolStatsSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    number_type: str = Field(alias="numberType")
    name: str
    min_value: int = Field(alias="minValue")
    max_value: int = Field(alias="maxValue")
    hot_numbers: list[NumberFrequencySchema] = Field(alias="hotNumbers")
    cold_numbers: list[NumberFrequencySchema] = Field(alias="coldNumbers")
    frequencies: list[NumberFrequencySchema]


class GameStatsSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    game_code: str = Field(alias="gameCode")
    draw_count: int = Field(alias="drawCount")
    date_from: str | None = Field(default=None, alias="dateFrom")
    date_to: str | None = Field(default=None, alias="dateTo")
    latest_draw_no: str | None = Field(default=None, alias="latestDrawNo")
    latest_draw_date: str | None = Field(default=None, alias="latestDrawDate")
    pools: list[NumberPoolStatsSchema]
    disclaimer: str


class RecommendationRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    game_code: str = Field(alias="gameCode")
    strategy: str = "balanced"
    count: int = Field(ge=1, le=10)
    target_draw_no: str | None = Field(default=None, alias="targetDrawNo")
    disclaimer_accepted: bool = Field(alias="disclaimerAccepted")


class RecommendationItemSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    main_numbers: list[int] = Field(alias="mainNumbers")
    special_numbers: list[int] | None = Field(default=None, alias="specialNumbers")
    score: float
    explanation: list[str]


class RecommendationResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    game_code: str = Field(alias="gameCode")
    strategy: str
    model_version: str = Field(alias="modelVersion")
    target_draw_no: str | None = Field(default=None, alias="targetDrawNo")
    recommendations: list[RecommendationItemSchema]
    disclaimer: str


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
