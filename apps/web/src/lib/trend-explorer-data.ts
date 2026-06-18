import type {
  GameStatsResponse,
  LotteryGameCode,
  LotteryGameConfig,
  NumberFrequencyResponse,
} from "@taiwan-jackpot-genius/shared";

import type {
  DashboardStateViewModel,
  FrequencyBarViewModel,
  MissingPeriodViewModel,
  NumberRankViewModel,
} from "./dashboard-data";

import lotteryGamesJson from "../../../../packages/shared/config/lottery-games.json";

import { ApiClientError } from "./api-client";
import { getReadOnlyGameStats } from "./read-only-api";

export type TrendExplorerSearchParams = Record<string, string | string[] | undefined>;

export interface TrendExplorerGameOption {
  readonly code: LotteryGameCode;
  readonly name: string;
}

export interface TrendExplorerFilterState {
  readonly gameCode: LotteryGameCode;
  readonly gameOptions: readonly TrendExplorerGameOption[];
  readonly selectedGameName: string;
  readonly limit: TrendWindowLimit;
  readonly limitLabel: string;
  readonly limitOptions: readonly TrendWindowLimit[];
  readonly top: TrendTopCount;
  readonly topLabel: string;
  readonly topOptions: readonly TrendTopCount[];
  readonly viewMode: TrendViewMode;
  readonly viewModeLabel: string;
  readonly viewModeOptions: readonly TrendViewMode[];
  readonly invalidParams: readonly string[];
}

export interface TrendDetailedRowViewModel {
  readonly number: number;
  readonly hitCountLabel: string;
  readonly hitRateLabel: string;
  readonly missingPeriodsLabel: string;
}

export interface TrendExplorerStatusViewModel extends DashboardStateViewModel {
  readonly detail?: string;
}

export interface TrendExplorerStatsViewModel {
  readonly state: TrendExplorerStatusViewModel;
  readonly dataWindowLabel: string;
  readonly topCountLabel: string;
  readonly drawCountLabel: string;
  readonly latestDrawLabel: string;
  readonly dateRangeLabel: string;
  readonly disclaimer: string | null;
  readonly hotNumbers: NumberRankViewModel;
  readonly coldNumbers: NumberRankViewModel;
  readonly missingPeriods: readonly MissingPeriodViewModel[];
  readonly missingPeriodsState: TrendExplorerStatusViewModel;
  readonly frequencyBars: readonly FrequencyBarViewModel[];
  readonly frequencyState: TrendExplorerStatusViewModel;
  readonly detailedRows: readonly TrendDetailedRowViewModel[];
  readonly detailedRowsState: TrendExplorerStatusViewModel;
  readonly secondaryHotNumbers: readonly number[];
  readonly secondaryPoolName: string | null;
}

export interface TrendExplorerPageViewModel {
  readonly filter: TrendExplorerFilterState;
  readonly trend: TrendExplorerStatsViewModel;
  readonly pageState: TrendExplorerStatusViewModel;
  readonly apiBoundaryLabel: string;
  readonly historicalOnlyLabel: string;
  readonly disclaimer: string;
}

interface ApiReadSuccess<T> {
  readonly ok: true;
  readonly data: T;
}

interface ApiReadFailure {
  readonly ok: false;
  readonly error: TrendExplorerApiError;
}

interface TrendExplorerApiError {
  readonly message: string;
  readonly status: number | null;
}

type ApiReadResult<T> = ApiReadSuccess<T> | ApiReadFailure;

export const TREND_WINDOW_LIMIT_OPTIONS = [30, 60, 100] as const;
export type TrendWindowLimit = (typeof TREND_WINDOW_LIMIT_OPTIONS)[number];

export const TREND_TOP_COUNT_OPTIONS = [6, 8, 10] as const;
export type TrendTopCount = (typeof TREND_TOP_COUNT_OPTIONS)[number];

export const TREND_VIEW_MODE_OPTIONS = ["summary", "detailed"] as const;
export type TrendViewMode = (typeof TREND_VIEW_MODE_OPTIONS)[number];

export const DEFAULT_TREND_EXPLORER_GAME: LotteryGameCode = "lotto649";
export const DEFAULT_TREND_WINDOW_LIMIT: TrendWindowLimit = 60;
export const DEFAULT_TREND_TOP_COUNT: TrendTopCount = 8;
export const DEFAULT_TREND_VIEW_MODE: TrendViewMode = "summary";

const TREND_GAME_ORDER = [
  "lotto649",
  "super-lotto638",
  "daily-cash",
] as const satisfies readonly LotteryGameCode[];
const FALLBACK_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];
const FALLBACK_GAME_BY_CODE = new Map<LotteryGameCode, LotteryGameConfig>(
  FALLBACK_GAMES.map((game) => [game.code, game]),
);
const TREND_GAME_OPTIONS: readonly TrendExplorerGameOption[] = TREND_GAME_ORDER.map(
  (code) => ({
    code,
    name: gameNameFor(code),
  }),
);

export async function loadTrendExplorerPageData(
  searchParams: TrendExplorerSearchParams = {},
): Promise<TrendExplorerPageViewModel> {
  const filter = parseTrendExplorerFilterState(searchParams);
  const statsResult = await readApi(() =>
    getReadOnlyGameStats(
      filter.gameCode,
      {
        limit: filter.limit,
        top: filter.top,
      },
      { cache: "no-store" },
    ),
  );

  return buildTrendExplorerPageViewModel(filter, statsResult);
}

export function buildTrendExplorerHref(
  current: TrendExplorerFilterState,
  updates: {
    readonly gameCode?: LotteryGameCode;
    readonly limit?: TrendWindowLimit;
    readonly top?: TrendTopCount;
    readonly viewMode?: TrendViewMode;
  },
): string {
  const params = new URLSearchParams({
    game: updates.gameCode ?? current.gameCode,
    limit: (updates.limit ?? current.limit).toString(),
    top: (updates.top ?? current.top).toString(),
    view: updates.viewMode ?? current.viewMode,
  });

  return `/trends?${params.toString()}`;
}

export function trendViewModeLabel(viewMode: TrendViewMode): string {
  return viewMode === "detailed" ? "詳細模式" : "摘要模式";
}

function parseTrendExplorerFilterState(
  searchParams: TrendExplorerSearchParams,
): TrendExplorerFilterState {
  const invalidParams: string[] = [];
  const rawGame = firstQueryValue(searchParams.game);
  const gameCode = isTrendGameCode(rawGame)
    ? rawGame
    : DEFAULT_TREND_EXPLORER_GAME;

  if (rawGame !== undefined && !isTrendGameCode(rawGame)) {
    invalidParams.push("game");
  }

  const rawLimit = firstQueryValue(searchParams.limit);
  const parsedLimit = rawLimit === undefined ? NaN : Number.parseInt(rawLimit, 10);
  const limit = isTrendWindowLimit(parsedLimit)
    ? parsedLimit
    : DEFAULT_TREND_WINDOW_LIMIT;

  if (rawLimit !== undefined && !isTrendWindowLimit(parsedLimit)) {
    invalidParams.push("limit");
  }

  const rawTop = firstQueryValue(searchParams.top);
  const parsedTop = rawTop === undefined ? NaN : Number.parseInt(rawTop, 10);
  const top = isTrendTopCount(parsedTop) ? parsedTop : DEFAULT_TREND_TOP_COUNT;

  if (rawTop !== undefined && !isTrendTopCount(parsedTop)) {
    invalidParams.push("top");
  }

  const rawViewMode = firstQueryValue(searchParams.view);
  const viewMode = isTrendViewMode(rawViewMode)
    ? rawViewMode
    : DEFAULT_TREND_VIEW_MODE;

  if (rawViewMode !== undefined && !isTrendViewMode(rawViewMode)) {
    invalidParams.push("view");
  }

  return {
    gameCode,
    gameOptions: TREND_GAME_OPTIONS,
    selectedGameName: gameNameFor(gameCode),
    limit,
    limitLabel: `最近 ${limit} 期`,
    limitOptions: TREND_WINDOW_LIMIT_OPTIONS,
    top,
    topLabel: `Top ${top}`,
    topOptions: TREND_TOP_COUNT_OPTIONS,
    viewMode,
    viewModeLabel: trendViewModeLabel(viewMode),
    viewModeOptions: TREND_VIEW_MODE_OPTIONS,
    invalidParams,
  };
}

function buildTrendExplorerPageViewModel(
  filter: TrendExplorerFilterState,
  statsResult: ApiReadResult<GameStatsResponse>,
): TrendExplorerPageViewModel {
  const stats = statsResult.ok ? statsResult.data : null;
  const trend = buildTrendStatsViewModel(filter, statsResult, stats);
  const pageState = withQueryFallbackState(filter, trend.state);

  return {
    filter,
    trend: {
      ...trend,
      state: pageState,
    },
    pageState,
    apiBoundaryLabel: "只讀取公開統計端點",
    historicalOnlyLabel: "統計只描述已匯入的歷史資料",
    disclaimer: "推薦與統計僅供資料分析與娛樂參考，不保證中獎。",
  };
}

function buildTrendStatsViewModel(
  filter: TrendExplorerFilterState,
  statsResult: ApiReadResult<GameStatsResponse>,
  stats: GameStatsResponse | null,
): TrendExplorerStatsViewModel {
  const unavailable = {
    dataWindowLabel: filter.limitLabel,
    topCountLabel: filter.topLabel,
    drawCountLabel: "--",
    latestDrawLabel: "等待資料",
    dateRangeLabel: "等待資料",
    disclaimer: null,
    hotNumbers: {
      status: "empty" as const,
      numbers: [],
      message: "歷史高頻號目前沒有可顯示資料。",
    },
    coldNumbers: {
      status: "empty" as const,
      numbers: [],
      message: "歷史低頻號目前沒有可顯示資料。",
    },
    missingPeriods: [],
    frequencyBars: [],
    detailedRows: [],
    secondaryHotNumbers: [],
    secondaryPoolName: null,
  };

  if (!statsResult.ok) {
    const state: TrendExplorerStatusViewModel = {
      status: "error",
      label: "統計讀取失敗",
      message: statsResult.error.message,
    };

    return {
      ...unavailable,
      state,
      missingPeriodsState: state,
      frequencyState: state,
      detailedRowsState: state,
    };
  }

  if (stats === null || stats.drawCount === 0) {
    const state: TrendExplorerStatusViewModel = {
      status: "empty",
      label: "尚無統計資料",
      message: `目前沒有足夠的 ${filter.selectedGameName} 已匯入開獎資料可供統計。`,
    };

    return {
      ...unavailable,
      state,
      missingPeriodsState: state,
      frequencyState: state,
      detailedRowsState: state,
    };
  }

  const mainPool = stats.pools.find((pool) => pool.numberType === "main") ?? null;
  const secondaryPool = stats.pools.find((pool) => pool.numberType !== "main") ?? null;
  const state: TrendExplorerStatusViewModel =
    mainPool === null
      ? {
          status: "partial",
          label: "統計摘要部分可用",
          message: "統計端點已回應，但主號統計池目前不可用。",
        }
      : {
          status: "ready",
          label: "統計摘要已載入",
          message: `${filter.selectedGameName} ${filter.limitLabel}統計摘要只描述已匯入的歷史資料，不代表未來開獎走勢。`,
        };
  const mainFrequencies = mainPool?.frequencies ?? [];
  const missingPeriods = buildMissingPeriodViewModels(mainFrequencies, filter.top);
  const frequencyBars = buildFrequencyBarViewModels(mainFrequencies, filter.top);
  const detailedRows = buildDetailedRows(mainFrequencies, filter.top);

  return {
    state,
    dataWindowLabel: filter.limitLabel,
    topCountLabel: filter.topLabel,
    drawCountLabel: stats.drawCount.toLocaleString("zh-TW"),
    latestDrawLabel:
      stats.latestDrawNo && stats.latestDrawDate
        ? `${stats.latestDrawNo} / ${stats.latestDrawDate}`
        : "等待資料",
    dateRangeLabel:
      stats.dateFrom && stats.dateTo ? `${stats.dateFrom} 至 ${stats.dateTo}` : "等待資料",
    disclaimer: stats.disclaimer,
    hotNumbers: buildNumberRankViewModel(mainPool?.hotNumbers ?? [], "歷史高頻號"),
    coldNumbers: buildNumberRankViewModel(mainPool?.coldNumbers ?? [], "歷史低頻號"),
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
    detailedRows,
    detailedRowsState:
      detailedRows.length > 0
        ? {
            status: "ready",
            label: "統計明細已載入",
            message: "統計明細依出現次數排序，僅供歷史資料檢視。",
          }
        : {
            status: state.status,
            label: "等待統計明細",
            message: state.status === "error" ? state.message : "目前沒有可顯示的統計明細。",
          },
    secondaryHotNumbers:
      secondaryPool?.hotNumbers.slice(0, filter.top).map((item) => item.number) ?? [],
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
    numbers: numbers.map((item) => item.number),
    message: `${title}已載入。`,
  };
}

function buildMissingPeriodViewModels(
  numbers: readonly NumberFrequencyResponse[],
  top: TrendTopCount,
): readonly MissingPeriodViewModel[] {
  return [...numbers]
    .sort(
      (left, right) =>
        right.missingPeriods - left.missingPeriods || left.number - right.number,
    )
    .slice(0, top)
    .map((item) => ({
      number: item.number,
      missingPeriods: item.missingPeriods,
    }));
}

function buildFrequencyBarViewModels(
  numbers: readonly NumberFrequencyResponse[],
  top: TrendTopCount,
): readonly FrequencyBarViewModel[] {
  const ranked = [...numbers]
    .sort((left, right) => right.hitCount - left.hitCount || left.number - right.number)
    .slice(0, top);
  const maxHitCount = Math.max(...ranked.map((item) => item.hitCount), 1);

  return ranked.map((item) => ({
    number: item.number,
    hitRatePercent: Math.round(item.hitRate * 100),
    hitCount: item.hitCount,
    widthPercent: (item.hitCount / maxHitCount) * 100,
  }));
}

function buildDetailedRows(
  numbers: readonly NumberFrequencyResponse[],
  top: TrendTopCount,
): readonly TrendDetailedRowViewModel[] {
  return [...numbers]
    .sort((left, right) => right.hitCount - left.hitCount || left.number - right.number)
    .slice(0, top)
    .map((item) => ({
      number: item.number,
      hitCountLabel: `${item.hitCount.toLocaleString("zh-TW")} 次`,
      hitRateLabel: `${Math.round(item.hitRate * 100)}%`,
      missingPeriodsLabel: `${item.missingPeriods.toLocaleString("zh-TW")} 期`,
    }));
}

function withQueryFallbackState(
  filter: TrendExplorerFilterState,
  state: TrendExplorerStatusViewModel,
): TrendExplorerStatusViewModel {
  if (filter.invalidParams.length === 0) {
    return state;
  }

  return {
    ...state,
    status: state.status === "error" ? "error" : "fallback",
    label: state.status === "error" ? state.label : "已套用安全預設值",
    message: `部分網址參數無效（${filter.invalidParams.join(
      ", ",
    )}），已套用安全預設值。 ${state.message}`,
  };
}

function gameNameFor(code: LotteryGameCode): string {
  return FALLBACK_GAME_BY_CODE.get(code)?.name ?? code;
}

function firstQueryValue(
  value: string | readonly string[] | undefined,
): string | undefined {
  if (typeof value === "string" || value === undefined) {
    return value;
  }

  return value[0];
}

function isTrendGameCode(value: string | undefined): value is LotteryGameCode {
  return (
    value !== undefined && TREND_GAME_ORDER.some((gameCode) => gameCode === value)
  );
}

function isTrendWindowLimit(value: number): value is TrendWindowLimit {
  return TREND_WINDOW_LIMIT_OPTIONS.some((limit) => limit === value);
}

function isTrendTopCount(value: number): value is TrendTopCount {
  return TREND_TOP_COUNT_OPTIONS.some((top) => top === value);
}

function isTrendViewMode(value: string | undefined): value is TrendViewMode {
  return (
    value !== undefined &&
    TREND_VIEW_MODE_OPTIONS.some((viewMode) => viewMode === value)
  );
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

function normalizeApiError(error: unknown): TrendExplorerApiError {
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
