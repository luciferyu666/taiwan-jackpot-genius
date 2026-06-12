import lotteryGamesJson from "../config/lottery-games.json" with { type: "json" };

export type LotteryGameCode = "daily-cash" | "lotto649" | "super-lotto638";

export type LotteryNumberType = "main" | "second_area" | "special";

export interface NumberPoolConfig {
  readonly numberType: LotteryNumberType;
  readonly name: string;
  readonly minValue: number;
  readonly maxValue: number;
  readonly pickCount: number;
  readonly isPlayerSelected: boolean;
  readonly allowOverlapWithMain: boolean;
}

export interface LotteryGameConfig {
  readonly code: LotteryGameCode;
  readonly name: string;
  readonly mainPool: NumberPoolConfig;
  readonly specialPool: NumberPoolConfig | null;
  readonly jackpotCombinations: number;
  readonly ticketPrice: number;
}

export const LOTTERY_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];

export const LOTTERY_GAME_BY_CODE = Object.fromEntries(
  LOTTERY_GAMES.map((game) => [game.code, game]),
) as Readonly<Record<LotteryGameCode, LotteryGameConfig>>;

export function getLotteryGameConfig(code: LotteryGameCode): LotteryGameConfig {
  return LOTTERY_GAME_BY_CODE[code];
}
