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

export type ApiResponse<T> = T | ApiErrorResponse;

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
