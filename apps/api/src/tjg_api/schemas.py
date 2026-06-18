
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class UserProfileSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    email: str
    display_name: str | None = Field(default=None, alias="displayName")
    role: str
    is_email_verified: bool = Field(alias="isEmailVerified")
    created_at: str = Field(alias="createdAt")


class AuthRegisterRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    email: str
    password: str = Field(min_length=8)
    display_name: str | None = Field(default=None, alias="displayName")
    age_confirmed: bool = Field(alias="ageConfirmed")
    terms_accepted: bool = Field(alias="termsAccepted")


class AuthLoginRequest(BaseModel):
    email: str
    password: str = Field(min_length=1)


class AuthTokenResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    access_token: str = Field(alias="accessToken")
    token_type: str = Field(alias="tokenType")
    expires_in: int = Field(alias="expiresIn")
    user: UserProfileSchema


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


class RecommendationRecordSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    game_code: str = Field(alias="gameCode")
    strategy: str
    model_version: str = Field(alias="modelVersion")
    target_draw_no: str | None = Field(default=None, alias="targetDrawNo")
    main_numbers: list[int] = Field(alias="mainNumbers")
    special_numbers: list[int] | None = Field(default=None, alias="specialNumbers")
    score: float
    explanation: list[str]
    disclaimer: str
    disclaimer_accepted: bool = Field(alias="disclaimerAccepted")
    created_at: str = Field(alias="createdAt")


class RecommendationResultCheckRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="allow")

    draw_id: UUID | None = Field(default=None, alias="drawId")
    draw_no: str | None = Field(default=None, alias="drawNo", min_length=1)
    game_code: str | None = Field(default=None, alias="gameCode", min_length=1)


class RecommendationResultCheckResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    recommendation_id: str = Field(alias="recommendationId")
    draw_id: str = Field(alias="drawId")
    game_code: str = Field(alias="gameCode")
    main_hit_count: int = Field(alias="mainHitCount")
    special_hit_count: int = Field(alias="specialHitCount")
    special_hit: bool = Field(alias="specialHit")
    second_area_hit: bool = Field(alias="secondAreaHit")
    prize_tier: str | None = Field(default=None, alias="prizeTier")
    is_winning: bool = Field(alias="isWinning")
    matched_main_numbers: list[int] = Field(alias="matchedMainNumbers")
    matched_special_numbers: list[int] = Field(alias="matchedSpecialNumbers")
    result_source: str = Field(alias="resultSource")
    model_version: str = Field(alias="modelVersion")
    checked_at: str = Field(alias="checkedAt")
    created_at: str = Field(alias="createdAt")
    validation_warnings: list[str] = Field(alias="validationWarnings")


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
