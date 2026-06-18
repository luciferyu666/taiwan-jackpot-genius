import type {
  LotteryDrawResponse,
  LotteryGameCode,
  LotteryGameConfig,
} from "@taiwan-jackpot-genius/shared";

import type { DashboardStateViewModel } from "./dashboard-data";

import lotteryGamesJson from "../../../../packages/shared/config/lottery-games.json";

import { ApiClientError } from "./api-client";
import { getReadOnlyGameDraws } from "./read-only-api";

export type DrawHistorySearchParams = Record<string, string | string[] | undefined>;

export interface DrawHistoryGameOption {
  readonly code: LotteryGameCode;
  readonly name: string;
}

export interface DrawHistoryFilterState {
  readonly gameCode: LotteryGameCode;
  readonly gameOptions: readonly DrawHistoryGameOption[];
  readonly selectedGameName: string;
  readonly limit: DrawHistoryLimit;
  readonly limitLabel: string;
  readonly limitOptions: readonly DrawHistoryLimit[];
  readonly viewMode: DrawHistoryViewMode;
  readonly viewModeLabel: string;
  readonly viewModeOptions: readonly DrawHistoryViewMode[];
  readonly query: string;
  readonly hasQuery: boolean;
  readonly invalidParams: readonly string[];
  readonly queryWasTrimmed: boolean;
}

export interface DrawHistoryRowViewModel {
  readonly gameCode: LotteryGameCode;
  readonly drawNo: string;
  readonly drawDate: string;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[];
  readonly mainNumbersLabel: string;
  readonly specialNumbersLabel: string;
  readonly source: string;
  readonly searchableText: string;
}

export interface DrawHistoryStatusViewModel extends DashboardStateViewModel {
  readonly detail?: string;
}

export interface DrawHistoryPageViewModel {
  readonly filter: DrawHistoryFilterState;
  readonly rows: readonly DrawHistoryRowViewModel[];
  readonly filteredRows: readonly DrawHistoryRowViewModel[];
  readonly pageState: DrawHistoryStatusViewModel;
  readonly resultState: DrawHistoryStatusViewModel;
  readonly loadedCountLabel: string;
  readonly filteredCountLabel: string;
  readonly apiBoundaryLabel: string;
  readonly clientFilterLabel: string;
  readonly disclaimer: string;
}

interface ApiReadSuccess<T> {
  readonly ok: true;
  readonly data: T;
}

interface ApiReadFailure {
  readonly ok: false;
  readonly error: DrawHistoryApiError;
}

interface DrawHistoryApiError {
  readonly message: string;
  readonly status: number | null;
}

type ApiReadResult<T> = ApiReadSuccess<T> | ApiReadFailure;

export const DRAW_HISTORY_LIMIT_OPTIONS = [10, 20, 50] as const;
export type DrawHistoryLimit = (typeof DRAW_HISTORY_LIMIT_OPTIONS)[number];

export const DRAW_HISTORY_VIEW_MODE_OPTIONS = ["detailed", "compact"] as const;
export type DrawHistoryViewMode = (typeof DRAW_HISTORY_VIEW_MODE_OPTIONS)[number];

export const DEFAULT_DRAW_HISTORY_EXPLORER_GAME: LotteryGameCode = "lotto649";
export const DEFAULT_DRAW_HISTORY_EXPLORER_LIMIT: DrawHistoryLimit = 20;
export const DEFAULT_DRAW_HISTORY_EXPLORER_VIEW_MODE: DrawHistoryViewMode =
  "detailed";

const HISTORY_GAME_ORDER = [
  "lotto649",
  "super-lotto638",
  "daily-cash",
] as const satisfies readonly LotteryGameCode[];
const FALLBACK_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];
const FALLBACK_GAME_BY_CODE = new Map<LotteryGameCode, LotteryGameConfig>(
  FALLBACK_GAMES.map((game) => [game.code, game]),
);
const DRAW_HISTORY_GAME_OPTIONS: readonly DrawHistoryGameOption[] =
  HISTORY_GAME_ORDER.map((code) => ({
    code,
    name: gameNameFor(code),
  }));
const MAX_QUERY_LENGTH = 60;

export async function loadDrawHistoryPageData(
  searchParams: DrawHistorySearchParams = {},
): Promise<DrawHistoryPageViewModel> {
  const filter = parseDrawHistoryFilterState(searchParams);
  const drawsResult = await readApi(() =>
    getReadOnlyGameDraws(
      filter.gameCode,
      {
        limit: filter.limit,
      },
      { cache: "no-store" },
    ),
  );

  return buildDrawHistoryPageViewModel(filter, drawsResult);
}

export function buildDrawHistoryExplorerHref(
  current: DrawHistoryFilterState,
  updates: {
    readonly gameCode?: LotteryGameCode;
    readonly limit?: DrawHistoryLimit;
    readonly query?: string | null;
    readonly viewMode?: DrawHistoryViewMode;
  },
): string {
  const params = new URLSearchParams({
    game: updates.gameCode ?? current.gameCode,
    limit: (updates.limit ?? current.limit).toString(),
    view: updates.viewMode ?? current.viewMode,
  });
  const query = updates.query === undefined ? current.query : updates.query;
  const sanitizedQuery = sanitizeQuery(query ?? "");

  if (sanitizedQuery.length > 0) {
    params.set("q", sanitizedQuery);
  }

  return `/history?${params.toString()}`;
}

export function viewModeLabel(viewMode: DrawHistoryViewMode): string {
  return viewMode === "compact" ? "精簡模式" : "詳細模式";
}

function parseDrawHistoryFilterState(
  searchParams: DrawHistorySearchParams,
): DrawHistoryFilterState {
  const invalidParams: string[] = [];
  const rawGame = firstQueryValue(searchParams.game);
  const gameCode = isDrawHistoryGameCode(rawGame)
    ? rawGame
    : DEFAULT_DRAW_HISTORY_EXPLORER_GAME;

  if (rawGame !== undefined && !isDrawHistoryGameCode(rawGame)) {
    invalidParams.push("game");
  }

  const rawLimit = firstQueryValue(searchParams.limit);
  const parsedLimit = rawLimit === undefined ? NaN : Number.parseInt(rawLimit, 10);
  const limit = isDrawHistoryLimit(parsedLimit)
    ? parsedLimit
    : DEFAULT_DRAW_HISTORY_EXPLORER_LIMIT;

  if (rawLimit !== undefined && !isDrawHistoryLimit(parsedLimit)) {
    invalidParams.push("limit");
  }

  const rawViewMode = firstQueryValue(searchParams.view);
  const viewMode = isDrawHistoryViewMode(rawViewMode)
    ? rawViewMode
    : DEFAULT_DRAW_HISTORY_EXPLORER_VIEW_MODE;

  if (rawViewMode !== undefined && !isDrawHistoryViewMode(rawViewMode)) {
    invalidParams.push("view");
  }

  const rawQuery = firstQueryValue(searchParams.q) ?? "";
  const query = sanitizeQuery(rawQuery);

  return {
    gameCode,
    gameOptions: DRAW_HISTORY_GAME_OPTIONS,
    selectedGameName: gameNameFor(gameCode),
    limit,
    limitLabel: `最近 ${limit} 期`,
    limitOptions: DRAW_HISTORY_LIMIT_OPTIONS,
    viewMode,
    viewModeLabel: viewModeLabel(viewMode),
    viewModeOptions: DRAW_HISTORY_VIEW_MODE_OPTIONS,
    query,
    hasQuery: query.length > 0,
    invalidParams,
    queryWasTrimmed: sanitizeQueryWithoutLengthCap(rawQuery).length > query.length,
  };
}

function buildDrawHistoryPageViewModel(
  filter: DrawHistoryFilterState,
  drawsResult: ApiReadResult<LotteryDrawResponse[]>,
): DrawHistoryPageViewModel {
  if (!drawsResult.ok) {
    const pageState = withQueryFallbackState(filter, {
      status: "error",
      label: "近期開獎讀取失敗",
      message: drawsResult.error.message,
    });

    return {
      filter,
      rows: [],
      filteredRows: [],
      pageState,
      resultState: pageState,
      loadedCountLabel: "已載入 0 筆",
      filteredCountLabel: "符合 0 筆",
      apiBoundaryLabel: "只讀取公開歷史開獎端點",
      clientFilterLabel: "目前篩選的是已載入資料",
      disclaimer: "推薦與統計僅供資料分析與娛樂參考，不保證中獎。",
    };
  }

  const rows = drawsResult.data.map(buildDrawHistoryRowViewModel);
  const filteredRows = filterRows(rows, filter.query);
  const basePageState = buildRowsState(rows, filter);
  const pageState = withQueryFallbackState(filter, basePageState);
  const resultState = buildResultState(filter, pageState, filteredRows);

  return {
    filter,
    rows,
    filteredRows,
    pageState,
    resultState,
    loadedCountLabel: `已載入 ${rows.length.toLocaleString("zh-TW")} 筆`,
    filteredCountLabel: `符合 ${filteredRows.length.toLocaleString("zh-TW")} 筆`,
    apiBoundaryLabel: "只讀取公開歷史開獎端點",
    clientFilterLabel: "目前篩選的是已載入資料",
    disclaimer: "推薦與統計僅供資料分析與娛樂參考，不保證中獎。",
  };
}

function buildDrawHistoryRowViewModel(
  draw: LotteryDrawResponse,
): DrawHistoryRowViewModel {
  const mainNumbersLabel = formatNumbers(draw.mainNumbers);
  const specialNumbers = draw.specialNumbers ?? [];
  const specialNumbersLabel =
    specialNumbers.length > 0 ? formatNumbers(specialNumbers) : "無";
  const searchableText = [
    draw.drawNo,
    draw.drawDate,
    mainNumbersLabel,
    draw.mainNumbers.join(" "),
    specialNumbersLabel,
    specialNumbers.join(" "),
    draw.source,
  ]
    .join(" ")
    .toLowerCase();

  return {
    gameCode: draw.gameCode,
    drawNo: draw.drawNo,
    drawDate: draw.drawDate,
    mainNumbers: draw.mainNumbers,
    specialNumbers,
    mainNumbersLabel,
    specialNumbersLabel,
    source: draw.source,
    searchableText,
  };
}

function buildRowsState(
  rows: readonly DrawHistoryRowViewModel[],
  filter: DrawHistoryFilterState,
): DrawHistoryStatusViewModel {
  if (rows.length === 0) {
    return {
      status: "empty",
      label: "尚無近期開獎資料",
      message: `目前沒有可顯示的 ${filter.selectedGameName} 歷史開獎紀錄。`,
    };
  }

  if (rows.some((row) => row.mainNumbers.length === 0)) {
    return {
      status: "partial",
      label: "近期開獎資料部分可用",
      message: `${filter.selectedGameName} ${filter.limitLabel}資料已載入，但部分列缺少完整號碼欄位。`,
    };
  }

  return {
    status: "ready",
    label: "近期開獎資料已載入",
    message: `${filter.selectedGameName} ${filter.limitLabel}歷史開獎紀錄已由公開端點載入。`,
  };
}

function buildResultState(
  filter: DrawHistoryFilterState,
  pageState: DrawHistoryStatusViewModel,
  filteredRows: readonly DrawHistoryRowViewModel[],
): DrawHistoryStatusViewModel {
  if (!filter.hasQuery || filteredRows.length > 0 || pageState.status === "error") {
    return pageState;
  }

  return {
    status: "empty",
    label: "沒有符合篩選的已載入資料",
    message: "目前篩選的是已載入資料；請調整關鍵字，或切換遊戲與顯示期數。",
  };
}

function withQueryFallbackState(
  filter: DrawHistoryFilterState,
  state: DrawHistoryStatusViewModel,
): DrawHistoryStatusViewModel {
  const notes = [
    filter.invalidParams.length > 0
      ? `部分網址參數無效（${filter.invalidParams.join(", ")}），已套用安全預設值。`
      : null,
    filter.queryWasTrimmed ? "篩選字串過長，已截短後套用。" : null,
  ].filter((note): note is string => note !== null);

  if (notes.length === 0) {
    return state;
  }

  return {
    ...state,
    status: state.status === "error" ? "error" : "fallback",
    label: state.status === "error" ? state.label : "已套用安全預設值",
    message: `${notes.join(" ")} ${state.message}`,
  };
}

function filterRows(
  rows: readonly DrawHistoryRowViewModel[],
  query: string,
): readonly DrawHistoryRowViewModel[] {
  if (query.length === 0) {
    return rows;
  }

  const normalizedQuery = query.toLowerCase();
  return rows.filter((row) => row.searchableText.includes(normalizedQuery));
}

function formatNumbers(numbers: readonly number[]): string {
  return numbers.map(formatNumber).join(" ");
}

function formatNumber(value: number): string {
  return value.toString().padStart(2, "0");
}

function gameNameFor(code: LotteryGameCode): string {
  return FALLBACK_GAME_BY_CODE.get(code)?.name ?? code;
}

function sanitizeQuery(value: string): string {
  return sanitizeQueryWithoutLengthCap(value).slice(0, MAX_QUERY_LENGTH);
}

function sanitizeQueryWithoutLengthCap(value: string): string {
  return value
    .replace(/[\u0000-\u001f\u007f]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

function firstQueryValue(
  value: string | readonly string[] | undefined,
): string | undefined {
  if (typeof value === "string" || value === undefined) {
    return value;
  }

  return value[0];
}

function isDrawHistoryGameCode(
  value: string | undefined,
): value is LotteryGameCode {
  return (
    value !== undefined &&
    HISTORY_GAME_ORDER.some((gameCode) => gameCode === value)
  );
}

function isDrawHistoryLimit(value: number): value is DrawHistoryLimit {
  return DRAW_HISTORY_LIMIT_OPTIONS.some((limit) => limit === value);
}

function isDrawHistoryViewMode(
  value: string | undefined,
): value is DrawHistoryViewMode {
  return (
    value !== undefined &&
    DRAW_HISTORY_VIEW_MODE_OPTIONS.some((viewMode) => viewMode === value)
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

function normalizeApiError(error: unknown): DrawHistoryApiError {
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
