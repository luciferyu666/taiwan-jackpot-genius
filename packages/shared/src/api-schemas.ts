import type {
  LotteryGameCode,
  LotteryNumberType,
  NumberPoolConfig,
} from "./lottery-games.js";

export interface HealthResponse {
  readonly status: "ok";
}

export interface ApiErrorResponse {
  readonly detail: string;
}

export interface ApiValidationErrorDetail {
  readonly type: string;
  readonly loc: readonly (string | number)[];
  readonly msg: string;
  readonly input?: unknown;
  readonly ctx?: Readonly<Record<string, unknown>>;
}

export interface ApiValidationErrorResponse {
  readonly detail: readonly ApiValidationErrorDetail[];
}

export type ApiResponse<T> = T | ApiErrorResponse | ApiValidationErrorResponse;

export type UserRole = "member" | "admin" | "operator" | "content_reviewer";

export interface UserProfileResponse {
  readonly id: string;
  readonly email: string;
  readonly displayName: string | null;
  readonly role: UserRole;
  readonly isEmailVerified: boolean;
  readonly createdAt: string;
}

export interface AuthRegisterRequest {
  readonly email: string;
  readonly password: string;
  readonly displayName?: string | null;
  readonly ageConfirmed: boolean;
  readonly termsAccepted: boolean;
}

export interface AuthLoginRequest {
  readonly email: string;
  readonly password: string;
}

export interface AuthTokenResponse {
  readonly accessToken: string;
  readonly tokenType: "bearer";
  readonly expiresIn: number;
  readonly user: UserProfileResponse;
}

export interface NumberPoolSchema
  extends Pick<
    NumberPoolConfig,
    "name" | "minValue" | "maxValue" | "pickCount" | "isPlayerSelected"
  > {
  readonly numberType: LotteryNumberType;
}

export interface GameRuleResponse {
  readonly code: LotteryGameCode;
  readonly name: string;
  readonly mainPool: NumberPoolSchema;
  readonly specialPool: NumberPoolSchema | null;
  readonly jackpotCombinations: number;
  readonly ticketPrice: number | null;
  readonly playerSelectedNumberTypes: readonly LotteryNumberType[];
}

export interface DrawHistoryQuery {
  readonly drawNo?: string;
  readonly dateFrom?: string;
  readonly dateTo?: string;
  readonly limit?: number;
}

export interface LotteryDrawResponse {
  readonly gameCode: LotteryGameCode;
  readonly drawNo: string;
  readonly drawDate: string;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[] | null;
  readonly source: string;
}

export interface DrawStatsQuery {
  readonly dateFrom?: string;
  readonly dateTo?: string;
  readonly limit?: number;
  readonly top?: number;
}

export interface NumberFrequencyResponse {
  readonly number: number;
  readonly hitCount: number;
  readonly hitRate: number;
  readonly missingPeriods: number;
}

export interface NumberPoolStatsResponse {
  readonly numberType: LotteryNumberType;
  readonly name: string;
  readonly minValue: number;
  readonly maxValue: number;
  readonly hotNumbers: readonly NumberFrequencyResponse[];
  readonly coldNumbers: readonly NumberFrequencyResponse[];
  readonly frequencies: readonly NumberFrequencyResponse[];
}

export interface GameStatsResponse {
  readonly gameCode: LotteryGameCode;
  readonly drawCount: number;
  readonly dateFrom: string | null;
  readonly dateTo: string | null;
  readonly latestDrawNo: string | null;
  readonly latestDrawDate: string | null;
  readonly pools: readonly NumberPoolStatsResponse[];
  readonly disclaimer: string;
}

export type RecommendationStrategy = "balanced";

export interface RecommendationRequest {
  readonly gameCode: LotteryGameCode;
  readonly strategy?: RecommendationStrategy;
  readonly count: number;
  readonly targetDrawNo?: string | null;
  readonly disclaimerAccepted: boolean;
}

export interface RecommendationItemResponse {
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[] | null;
  readonly score: number;
  readonly explanation: readonly string[];
}

export interface RecommendationResponse {
  readonly gameCode: LotteryGameCode;
  readonly strategy: RecommendationStrategy;
  readonly modelVersion: string;
  readonly targetDrawNo: string | null;
  readonly recommendations: readonly RecommendationItemResponse[];
  readonly disclaimer: string;
}

export interface RecommendationRecordResponse {
  readonly id: string;
  readonly gameCode: LotteryGameCode;
  readonly strategy: RecommendationStrategy;
  readonly modelVersion: string;
  readonly targetDrawNo: string | null;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[] | null;
  readonly score: number;
  readonly explanation: readonly string[];
  readonly disclaimer: string;
  readonly disclaimerAccepted: boolean;
  readonly createdAt: string;
}

export interface RecommendationResultCheckRequest {
  readonly drawId?: string | null;
  readonly drawNo?: string | null;
  readonly gameCode?: LotteryGameCode | null;
}

export interface RecommendationResultCheckResponse {
  readonly id: string;
  readonly recommendationId: string;
  readonly drawId: string;
  readonly gameCode: LotteryGameCode;
  readonly mainHitCount: number;
  readonly specialHitCount: number;
  readonly specialHit: boolean;
  readonly secondAreaHit: boolean;
  readonly prizeTier: string | null;
  readonly isWinning: boolean;
  readonly matchedMainNumbers: readonly number[];
  readonly matchedSpecialNumbers: readonly number[];
  readonly resultSource: string;
  readonly modelVersion: string;
  readonly checkedAt: string;
  readonly createdAt: string;
  readonly validationWarnings: readonly string[];
}

export interface SelectionValidationRequest {
  readonly mainNumbers: readonly number[];
  readonly specialNumbers?: readonly number[] | null;
}

export interface SelectionValidationResponse {
  readonly valid: true;
  readonly gameCode: LotteryGameCode;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[] | null;
}
