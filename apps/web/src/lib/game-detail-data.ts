import type {
  GameRuleResponse,
  GameStatsResponse,
  LotteryDrawResponse,
  LotteryGameCode,
  LotteryGameConfig,
  LotteryNumberType,
  NumberFrequencyResponse,
} from "@taiwan-jackpot-genius/shared";

import type {
  DashboardState,
  DashboardStateViewModel,
  FrequencyBarViewModel,
  MissingPeriodViewModel,
  NumberRankViewModel,
} from "./dashboard-data";

import lotteryGamesJson from "../../../../packages/shared/config/lottery-games.json";

import { ApiClientError } from "./api-client";
import {
  getReadOnlyGame,
  getReadOnlyGameDraws,
  getReadOnlyGameStats,
} from "./read-only-api";

export interface GameRuleSummaryViewModel {
  readonly mainPoolLabel: string;
  readonly specialPoolLabel: string | null;
  readonly jackpotCombinationsLabel: string;
  readonly ticketPriceLabel: string;
  readonly playerSelectedTypesLabel: string;
}

export interface GameDetailLatestDrawViewModel {
  readonly status: DashboardState;
  readonly drawNo: string | null;
  readonly drawDate: string | null;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[];
  readonly sourceLabel: string;
  readonly message: string;
}

export interface RecentDrawViewModel {
  readonly drawNo: string;
  readonly drawDate: string;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[];
  readonly source: string;
}

export interface RecentDrawHistoryViewModel {
  readonly state: DashboardStateViewModel;
  readonly rows: readonly RecentDrawViewModel[];
}

export interface GameTrendViewModel {
  readonly state: DashboardStateViewModel;
  readonly drawCountLabel: string;
  readonly latestDrawLabel: string;
  readonly dateRangeLabel: string;
  readonly disclaimer: string | null;
  readonly hotNumbers: NumberRankViewModel;
  readonly coldNumbers: NumberRankViewModel;
  readonly missingPeriods: readonly MissingPeriodViewModel[];
  readonly missingPeriodsState: DashboardStateViewModel;
  readonly frequencyBars: readonly FrequencyBarViewModel[];
  readonly frequencyState: DashboardStateViewModel;
  readonly secondaryHotNumbers: readonly number[];
  readonly secondaryPoolName: string | null;
}

export interface GameDetailViewModel {
  readonly game: GameRuleResponse;
  readonly accent: "green" | "blue" | "amber";
  readonly cadence: string;
  readonly ruleState: DashboardStateViewModel;
  readonly ruleSummary: GameRuleSummaryViewModel;
  readonly latestDraw: GameDetailLatestDrawViewModel;
  readonly recentDrawHistory: RecentDrawHistoryViewModel;
  readonly trend: GameTrendViewModel;
  readonly pageState: DashboardStateViewModel;
}

interface ApiReadSuccess<T> {
  readonly ok: true;
  readonly data: T;
}

interface ApiReadFailure {
  readonly ok: false;
  readonly error: GameDetailApiError;
}

interface GameDetailApiError {
  readonly message: string;
  readonly status: number | null;
}

type ApiReadResult<T> = ApiReadSuccess<T> | ApiReadFailure;

const FALLBACK_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];
const FALLBACK_GAME_BY_CODE = new Map<LotteryGameCode, LotteryGameConfig>(
  FALLBACK_GAMES.map((game) => [game.code, game]),
);

const GAME_META: Readonly<
  Record<LotteryGameCode, { readonly accent: "green" | "blue" | "amber"; readonly cadence: string }>
> = {
  "daily-cash": {
    accent: "amber",
    cadence: "週一至週六",
  },
  lotto649: {
    accent: "green",
    cadence: "每週二、五",
  },
  "super-lotto638": {
    accent: "blue",
    cadence: "每週一、四",
  },
};

export const GAME_DETAIL_ROUTE_CODES = FALLBACK_GAMES.map((game) => game.code);

export function isLotteryGameCode(code: string): code is LotteryGameCode {
  return FALLBACK_GAME_BY_CODE.has(code as LotteryGameCode);
}

export async function loadGameDetailData(
  code: LotteryGameCode,
): Promise<GameDetailViewModel> {
  const fallbackGame = fallbackGameResponseFor(code);
  const [gameResult, drawsResult, statsResult] = await Promise.all([
    readApi(() => getReadOnlyGame(code, { cache: "no-store" })),
    readApi(() =>
      getReadOnlyGameDraws(
        code,
        {
          limit: 20,
        },
        { cache: "no-store" },
      ),
    ),
    readApi(() =>
      getReadOnlyGameStats(
        code,
        {
          limit: 60,
          top: 8,
        },
        { cache: "no-store" },
      ),
    ),
  ]);

  const game = gameResult.ok ? gameResult.data : fallbackGame;
  const ruleState = buildRuleState(gameResult);
  const recentDrawHistory = buildRecentDrawHistory(drawsResult);
  const stats = statsResult.ok ? statsResult.data : null;
  const latestDraw = buildLatestDraw(
    stats,
    drawsResult,
    recentDrawHistory.rows.at(0) ?? null,
  );
  const trend = buildTrendViewModel(statsResult, stats);

  return {
    game,
    ...GAME_META[code],
    ruleState,
    ruleSummary: buildRuleSummary(game),
    latestDraw,
    recentDrawHistory,
    trend,
    pageState: summarizePageState([
      ruleState,
      stateFromLatestDraw(latestDraw),
      recentDrawHistory.state,
      trend.state,
    ]),
  };
}

function fallbackGameResponseFor(code: LotteryGameCode): GameRuleResponse {
  const game = FALLBACK_GAME_BY_CODE.get(code);

  if (game === undefined) {
    throw new Error(`Unsupported game code: ${code}`);
  }

  return {
    code: game.code,
    name: game.name,
    mainPool: game.mainPool,
    specialPool: game.specialPool,
    jackpotCombinations: game.jackpotCombinations,
    ticketPrice: game.ticketPrice,
    playerSelectedNumberTypes: playerSelectedNumberTypesFor(game),
  };
}

function buildRuleState(
  gameResult: ApiReadResult<GameRuleResponse>,
): DashboardStateViewModel {
  if (gameResult.ok) {
    return {
      status: "ready",
      label: "遊戲規則已載入",
      message: "遊戲規則來自公開資料服務。",
    };
  }

  return {
    status: "fallback",
    label: "使用本機遊戲設定",
    message: `公開遊戲規則端點暫不可用，先顯示已版本化的共用遊戲設定。${gameResult.error.message}`,
  };
}

function buildRuleSummary(game: GameRuleResponse): GameRuleSummaryViewModel {
  const mainPool = game.mainPool;
  const specialPool = game.specialPool;

  return {
    mainPoolLabel: `${mainPool.name} ${mainPool.minValue}-${mainPool.maxValue}，選 ${mainPool.pickCount} 個`,
    specialPoolLabel:
      specialPool === null
        ? null
        : `${specialPool.name} ${specialPool.minValue}-${specialPool.maxValue}，選 ${specialPool.pickCount} 個${
            specialPool.isPlayerSelected ? "（玩家選號）" : "（開獎產生）"
          }`,
    jackpotCombinationsLabel: game.jackpotCombinations.toLocaleString("zh-TW"),
    ticketPriceLabel: game.ticketPrice === null ? "依官方公告" : `${game.ticketPrice} 元`,
    playerSelectedTypesLabel:
      game.playerSelectedNumberTypes.length > 0
        ? game.playerSelectedNumberTypes.map(numberTypeLabel).join("、")
        : "無玩家選號池",
  };
}

function buildRecentDrawHistory(
  drawsResult: ApiReadResult<LotteryDrawResponse[]>,
): RecentDrawHistoryViewModel {
  if (!drawsResult.ok) {
    return {
      rows: [],
      state: {
        status: "error",
        label: "近期開獎讀取失敗",
        message: drawsResult.error.message,
      },
    };
  }

  if (drawsResult.data.length === 0) {
    return {
      rows: [],
      state: {
        status: "empty",
        label: "尚無近期開獎",
        message: "目前沒有已匯入的開獎資料可供顯示。",
      },
    };
  }

  return {
    rows: drawsResult.data.map((draw) => ({
      drawNo: draw.drawNo,
      drawDate: draw.drawDate,
      mainNumbers: draw.mainNumbers,
      specialNumbers: draw.specialNumbers ?? [],
      source: draw.source,
    })),
    state: {
      status: "ready",
      label: "近期開獎已載入",
      message: "近期開獎資料來自公開歷史開獎端點。",
    },
  };
}

function buildLatestDraw(
  stats: GameStatsResponse | null,
  drawsResult: ApiReadResult<LotteryDrawResponse[]>,
  latestRow: RecentDrawViewModel | null,
): GameDetailLatestDrawViewModel {
  if (latestRow !== null) {
    return {
      status: "ready",
      drawNo: latestRow.drawNo,
      drawDate: latestRow.drawDate,
      mainNumbers: latestRow.mainNumbers,
      specialNumbers: latestRow.specialNumbers,
      sourceLabel: "歷史開獎端點",
      message: "最新開獎摘要已由公開歷史開獎端點載入。",
    };
  }

  if (stats?.latestDrawNo && stats.latestDrawDate) {
    return {
      status: "partial",
      drawNo: stats.latestDrawNo,
      drawDate: stats.latestDrawDate,
      mainNumbers: [],
      specialNumbers: [],
      sourceLabel: "統計端點摘要",
      message: drawsResult.ok
        ? "歷史開獎端點目前沒有號碼清單，先顯示統計端點提供的期別與日期。"
        : "歷史開獎端點暫不可用，先顯示統計端點提供的期別與日期。",
    };
  }

  if (drawsResult.ok) {
    return {
      status: "empty",
      drawNo: null,
      drawDate: null,
      mainNumbers: [],
      specialNumbers: [],
      sourceLabel: "歷史開獎端點",
      message: "目前沒有可顯示的最新開獎資料。",
    };
  }

  return {
    status: "error",
    drawNo: null,
    drawDate: null,
    mainNumbers: [],
    specialNumbers: [],
    sourceLabel: "歷史開獎端點",
    message: drawsResult.error.message,
  };
}

function buildTrendViewModel(
  statsResult: ApiReadResult<GameStatsResponse>,
  stats: GameStatsResponse | null,
): GameTrendViewModel {
  const unavailable = {
    drawCountLabel: "--",
    latestDrawLabel: "等待資料",
    dateRangeLabel: "等待資料",
    disclaimer: null,
    hotNumbers: {
      status: "empty" as const,
      numbers: [],
      message: "熱門號目前沒有可顯示資料。",
    },
    coldNumbers: {
      status: "empty" as const,
      numbers: [],
      message: "冷門號目前沒有可顯示資料。",
    },
    missingPeriods: [],
    frequencyBars: [],
    secondaryHotNumbers: [],
    secondaryPoolName: null,
  };

  if (!statsResult.ok) {
    const state: DashboardStateViewModel = {
      status: "error",
      label: "統計讀取失敗",
      message: statsResult.error.message,
    };

    return {
      ...unavailable,
      state,
      missingPeriodsState: state,
      frequencyState: state,
    };
  }

  if (stats === null || stats.drawCount === 0) {
    const state: DashboardStateViewModel = {
      status: "empty",
      label: "尚無統計資料",
      message: "目前沒有足夠的已匯入開獎資料可供統計。",
    };

    return {
      ...unavailable,
      state,
      missingPeriodsState: state,
      frequencyState: state,
    };
  }

  const mainPool = stats.pools.find((pool) => pool.numberType === "main") ?? null;
  const secondaryPool = stats.pools.find((pool) => pool.numberType !== "main") ?? null;
  const state: DashboardStateViewModel =
    mainPool === null
      ? {
          status: "partial",
          label: "統計摘要部分可用",
          message: "統計端點已回應，但主號統計池目前不可用。",
        }
      : {
          status: "ready",
          label: "統計摘要已載入",
          message: "統計摘要只描述已匯入的歷史資料，不代表未來開獎走勢。",
        };
  const missingPeriods = buildMissingPeriodViewModels(mainPool?.frequencies ?? []);
  const frequencyBars = buildFrequencyBarViewModels(mainPool?.frequencies ?? []);

  return {
    state,
    drawCountLabel: stats.drawCount.toLocaleString("zh-TW"),
    latestDrawLabel:
      stats.latestDrawNo && stats.latestDrawDate
        ? `${stats.latestDrawNo} / ${stats.latestDrawDate}`
        : "等待資料",
    dateRangeLabel:
      stats.dateFrom && stats.dateTo ? `${stats.dateFrom} 至 ${stats.dateTo}` : "等待資料",
    disclaimer: stats.disclaimer,
    hotNumbers: buildNumberRankViewModel(mainPool?.hotNumbers ?? [], "熱門號"),
    coldNumbers: buildNumberRankViewModel(mainPool?.coldNumbers ?? [], "冷門號"),
    missingPeriods,
    missingPeriodsState:
      missingPeriods.length > 0
        ? {
            status: "ready",
            label: "遺漏期數已載入",
            message: "依目前匯入的歷史資料排序。",
          }
        : {
            status: state.status,
            label: "等待遺漏期數",
            message: state.status === "error" ? state.message : "目前沒有可顯示的遺漏期數資料。",
          },
    frequencyBars,
    frequencyState:
      frequencyBars.length > 0
        ? {
            status: "ready",
            label: "頻率已載入",
            message: "依目前匯入的歷史資料計算。",
          }
        : {
            status: state.status,
            label: "等待頻率資料",
            message: state.status === "error" ? state.message : "目前沒有可顯示的頻率資料。",
          },
    secondaryHotNumbers: secondaryPool?.hotNumbers.slice(0, 6).map((item) => item.number) ?? [],
    secondaryPoolName: secondaryPool?.name ?? null,
  };
}

function buildNumberRankViewModel(
  numbers: readonly NumberFrequencyResponse[],
  title: string,
): NumberRankViewModel {
  if (numbers.length === 0) {
    return {
      status: "empty",
      numbers: [],
      message: `${title}目前沒有可顯示資料。`,
    };
  }

  return {
    status: "ready",
    numbers: numbers.slice(0, 8).map((item) => item.number),
    message: `${title}已載入。`,
  };
}

function buildMissingPeriodViewModels(
  numbers: readonly NumberFrequencyResponse[],
): readonly MissingPeriodViewModel[] {
  return [...numbers]
    .sort(
      (left, right) =>
        right.missingPeriods - left.missingPeriods || left.number - right.number,
    )
    .slice(0, 8)
    .map((item) => ({
      number: item.number,
      missingPeriods: item.missingPeriods,
    }));
}

function buildFrequencyBarViewModels(
  numbers: readonly NumberFrequencyResponse[],
): readonly FrequencyBarViewModel[] {
  const ranked = [...numbers]
    .sort((left, right) => right.hitCount - left.hitCount || left.number - right.number)
    .slice(0, 8);
  const maxHitCount = Math.max(...ranked.map((item) => item.hitCount), 1);

  return ranked.map((item) => ({
    number: item.number,
    hitRatePercent: Math.round(item.hitRate * 100),
    hitCount: item.hitCount,
    widthPercent: (item.hitCount / maxHitCount) * 100,
  }));
}

function stateFromLatestDraw(
  latestDraw: GameDetailLatestDrawViewModel,
): DashboardStateViewModel {
  return {
    status: latestDraw.status,
    label: latestDraw.drawNo === null ? "最新開獎暫不可用" : "最新開獎摘要",
    message: latestDraw.message,
  };
}

function summarizePageState(
  states: readonly DashboardStateViewModel[],
): DashboardStateViewModel {
  const readyCount = states.filter((state) => state.status === "ready").length;
  const usableCount = states.filter(
    (state) =>
      state.status === "ready" ||
      state.status === "partial" ||
      state.status === "fallback",
  ).length;

  if (readyCount === states.length) {
    return {
      status: "ready",
      label: "遊戲詳情已載入",
      message: "規則、近期開獎與統計摘要皆已由公開資料端點載入。",
    };
  }

  if (usableCount > 0) {
    return {
      status: "partial",
      label: "遊戲詳情部分可用",
      message: "部分資料使用公開端點或本機設定呈現，其餘區塊以明確狀態標示。",
    };
  }

  if (states.some((state) => state.status === "empty")) {
    return {
      status: "empty",
      label: "尚無遊戲詳情資料",
      message: "目前沒有足夠資料可顯示完整遊戲詳情。",
    };
  }

  return {
    status: "error",
    label: "遊戲詳情讀取失敗",
    message: "此遊戲詳情頁所需資料目前無法讀取。",
  };
}

async function readApi<T>(request: () => Promise<T>): Promise<ApiReadResult<T>> {
  try {
    return {
      ok: true,
      data: await request(),
    };
  } catch (error) {
    return {
      ok: false,
      error: normalizeApiError(error),
    };
  }
}

function normalizeApiError(error: unknown): GameDetailApiError {
  if (error instanceof ApiClientError) {
    return {
      message: error.message,
      status: error.status,
    };
  }

  if (error instanceof TypeError) {
    return {
      message: "本機資料服務目前無法連線。",
      status: null,
    };
  }

  if (error instanceof Error) {
    return {
      message: error.message,
      status: null,
    };
  }

  return {
    message: "資料讀取失敗。",
    status: null,
  };
}

function playerSelectedNumberTypesFor(
  game: (typeof FALLBACK_GAMES)[number],
): readonly LotteryNumberType[] {
  const numberTypes: LotteryNumberType[] = [game.mainPool.numberType];
  if (game.specialPool?.isPlayerSelected) {
    numberTypes.push(game.specialPool.numberType);
  }
  return numberTypes;
}

function numberTypeLabel(numberType: LotteryNumberType): string {
  const labels: Record<LotteryNumberType, string> = {
    main: "主號",
    second_area: "第二區",
    special: "特別號",
  };

  return labels[numberType];
}
