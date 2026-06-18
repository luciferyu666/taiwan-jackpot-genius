import type {
  GameRuleResponse,
  GameStatsResponse,
  LotteryDrawResponse,
  LotteryGameCode,
  LotteryGameConfig,
  LotteryNumberType,
  NumberFrequencyResponse,
} from "@taiwan-jackpot-genius/shared";

import lotteryGamesJson from "../../../../packages/shared/config/lottery-games.json";

import { ApiClientError } from "./api-client";
import {
  getReadOnlyGameDraws,
  getReadOnlyGames,
  getReadOnlyGameStats,
} from "./read-only-api";

export type DashboardState = "ready" | "partial" | "empty" | "error" | "fallback";

export interface DashboardStateViewModel {
  readonly status: DashboardState;
  readonly label: string;
  readonly message: string;
}

export interface DashboardStatViewModel {
  readonly label: string;
  readonly value: string;
  readonly detail: string;
  readonly status: DashboardState;
}

export interface LatestDrawSummaryViewModel {
  readonly gameCode: LotteryGameCode;
  readonly gameName: string;
  readonly status: DashboardState;
  readonly drawNo: string | null;
  readonly drawDate: string | null;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[];
  readonly sourceLabel: string;
  readonly message: string;
}

export interface NumberRankViewModel {
  readonly status: DashboardState;
  readonly numbers: readonly number[];
  readonly message: string;
}

export interface MissingPeriodViewModel {
  readonly number: number;
  readonly missingPeriods: number;
}

export interface FrequencyBarViewModel {
  readonly number: number;
  readonly hitRatePercent: number;
  readonly hitCount: number;
  readonly widthPercent: number;
}

export interface SupportedGameCardViewModel {
  readonly game: GameRuleResponse;
  readonly accent: "green" | "blue" | "amber";
  readonly cadence: string;
  readonly statsState: DashboardStateViewModel;
  readonly latestDraw: LatestDrawSummaryViewModel;
  readonly drawCountLabel: string;
  readonly latestDrawLabel: string;
  readonly hotNumbers: NumberRankViewModel;
  readonly coldNumbers: NumberRankViewModel;
  readonly missingPeriods: readonly MissingPeriodViewModel[];
  readonly missingPeriodsState: DashboardStateViewModel;
  readonly frequencyBars: readonly FrequencyBarViewModel[];
  readonly frequencyState: DashboardStateViewModel;
  readonly secondaryHotNumbers: readonly number[];
  readonly secondaryPoolName: string | null;
}

export interface DashboardSectionStates {
  readonly supportedGames: DashboardStateViewModel;
  readonly latestDraws: DashboardStateViewModel;
  readonly basicStats: DashboardStateViewModel;
  readonly numberRanks: DashboardStateViewModel;
  readonly missingPeriods: DashboardStateViewModel;
}

export interface DashboardApiStatusViewModel {
  readonly connected: boolean;
  readonly status: DashboardState;
  readonly label: string;
  readonly message: string | null;
  readonly latestDataDate: string | null;
  readonly gameCount: number;
}

export interface HomeDashboardViewModel {
  readonly api: DashboardApiStatusViewModel;
  readonly games: readonly SupportedGameCardViewModel[];
  readonly latestDraws: readonly LatestDrawSummaryViewModel[];
  readonly overviewStats: readonly DashboardStatViewModel[];
  readonly sections: DashboardSectionStates;
}

interface ApiReadSuccess<T> {
  readonly ok: true;
  readonly data: T;
}

interface ApiReadFailure {
  readonly ok: false;
  readonly error: DashboardApiError;
}

interface DashboardApiError {
  readonly message: string;
  readonly status: number | null;
}

type ApiReadResult<T> = ApiReadSuccess<T> | ApiReadFailure;

const FALLBACK_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];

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

export async function loadHomeDashboardData(): Promise<HomeDashboardViewModel> {
  const gamesResult = await readApi(() => getReadOnlyGames({ cache: "no-store" }));

  if (!gamesResult.ok) {
    const games = FALLBACK_GAMES.map((game) =>
      buildFallbackGameViewModel(game, gamesResult.error.message),
    );

    return buildDashboardViewModel({
      games,
      connected: false,
      apiStatus: "fallback",
      apiMessage: gamesResult.error.message,
      supportedGamesState: {
        status: "fallback",
        label: "使用本機遊戲設定",
        message: "本機資料服務尚未回應，首頁只顯示支援遊戲規則，不顯示統計排行。",
      },
    });
  }

  if (gamesResult.data.length === 0) {
    return buildDashboardViewModel({
      games: [],
      connected: true,
      apiStatus: "empty",
      apiMessage: "資料服務已回應，但目前沒有支援遊戲資料。",
      supportedGamesState: {
        status: "empty",
        label: "尚無支援遊戲",
        message: "資料服務目前沒有回傳公開遊戲清單，首頁不補造遊戲資料。",
      },
    });
  }

  const games = await Promise.all(gamesResult.data.map(loadGameViewModel));

  return buildDashboardViewModel({
    games,
    connected: true,
    apiStatus: "ready",
    apiMessage: null,
    supportedGamesState: {
      status: "ready",
      label: "支援遊戲已載入",
      message: "公開遊戲清單來自本機資料服務，且不需要會員登入。",
    },
  });
}

async function loadGameViewModel(
  game: GameRuleResponse,
): Promise<SupportedGameCardViewModel> {
  const [statsResult, drawsResult] = await Promise.all([
    readApi(() =>
      getReadOnlyGameStats(
        game.code,
        {
          limit: 30,
          top: 6,
        },
        { cache: "no-store" },
      ),
    ),
    readApi(() =>
      getReadOnlyGameDraws(
        game.code,
        {
          limit: 1,
        },
        { cache: "no-store" },
      ),
    ),
  ]);

  const stats = statsResult.ok ? statsResult.data : null;
  const mainPool = stats?.pools.find((pool) => pool.numberType === "main") ?? null;
  const secondaryPool = stats?.pools.find((pool) => pool.numberType !== "main") ?? null;
  const latestDraw = buildLatestDrawViewModel(game, stats, drawsResult);
  const statsState = buildStatsState(statsResult, stats);
  const hotNumbers = buildNumberRankViewModel(mainPool?.hotNumbers ?? [], "熱門號");
  const coldNumbers = buildNumberRankViewModel(mainPool?.coldNumbers ?? [], "冷門號");
  const missingPeriods = buildMissingPeriodViewModels(mainPool?.frequencies ?? []);
  const frequencyBars = buildFrequencyBarViewModels(mainPool?.frequencies ?? []);

  return {
    game,
    ...GAME_META[game.code],
    statsState,
    latestDraw,
    drawCountLabel: stats ? stats.drawCount.toString() : "--",
    latestDrawLabel:
      stats?.latestDrawNo && stats.latestDrawDate
        ? `${stats.latestDrawNo} / ${stats.latestDrawDate}`
        : "等待資料",
    hotNumbers,
    coldNumbers,
    missingPeriods,
    missingPeriodsState:
      missingPeriods.length > 0
        ? {
            status: "ready",
            label: "遺漏期數已載入",
            message: "依目前匯入的歷史資料排序。",
          }
        : stateFromStats(statsState, "等待遺漏期數", "目前沒有可顯示的遺漏期數資料。"),
    frequencyBars,
    frequencyState:
      frequencyBars.length > 0
        ? {
            status: "ready",
            label: "頻率已載入",
            message: "依目前匯入的歷史資料計算。",
          }
        : stateFromStats(statsState, "等待頻率資料", "目前沒有可顯示的頻率資料。"),
    secondaryHotNumbers: secondaryPool?.hotNumbers.slice(0, 4).map((item) => item.number) ?? [],
    secondaryPoolName: secondaryPool?.name ?? null,
  };
}

function buildDashboardViewModel({
  games,
  connected,
  apiStatus,
  apiMessage,
  supportedGamesState,
}: {
  readonly games: readonly SupportedGameCardViewModel[];
  readonly connected: boolean;
  readonly apiStatus: DashboardState;
  readonly apiMessage: string | null;
  readonly supportedGamesState: DashboardStateViewModel;
}): HomeDashboardViewModel {
  const latestDraws = games.map((game) => game.latestDraw);
  const latestDataDate = latestDraws
    .map((draw) => draw.drawDate)
    .filter((value): value is string => value !== null)
    .sort()
    .at(-1) ?? null;
  const totalDrawCount = games.reduce((sum, game) => {
    const drawCount = Number.parseInt(game.drawCountLabel, 10);
    return Number.isFinite(drawCount) ? sum + drawCount : sum;
  }, 0);
  const gamesWithStats = games.filter((game) => game.statsState.status === "ready").length;

  return {
    api: {
      connected,
      status: apiStatus,
      label: connected ? "資料服務已連線" : "資料服務未連線",
      message: apiMessage,
      latestDataDate,
      gameCount: games.length,
    },
    games,
    latestDraws,
    overviewStats: [
      {
        label: "支援遊戲",
        value: games.length > 0 ? `${games.length} 款` : "0 款",
        detail: supportedGamesState.message,
        status: supportedGamesState.status,
      },
      {
        label: "已載入期數",
        value: totalDrawCount > 0 ? `${totalDrawCount} 期` : "等待資料",
        detail:
          totalDrawCount > 0
            ? "彙整目前首頁讀取到的各遊戲統計期數。"
            : "統計端點尚未提供可用期數。",
        status: totalDrawCount > 0 ? "ready" : apiStatus,
      },
      {
        label: "最新資料日",
        value: latestDataDate ?? "等待資料",
        detail: "以最新開獎或統計端點回傳日期為準。",
        status: latestDataDate ? "ready" : apiStatus,
      },
      {
        label: "統計覆蓋",
        value: games.length > 0 ? `${gamesWithStats}/${games.length}` : "0/0",
        detail: "代表已成功讀取統計端點的遊戲數。",
        status: gamesWithStats === games.length && games.length > 0 ? "ready" : "partial",
      },
    ],
    sections: {
      supportedGames: supportedGamesState,
      latestDraws: summarizeLatestDraws(latestDraws),
      basicStats: summarizeGameStates(
        games.map((game) => game.statsState),
        "統計摘要已載入",
        "統計摘要部分可用",
        "尚無統計摘要",
        "統計摘要讀取失敗",
      ),
      numberRanks: summarizeGameStates(
        games.map((game) => mergeRankStates(game.hotNumbers, game.coldNumbers)),
        "熱門與冷門號已載入",
        "熱門與冷門號部分可用",
        "尚無熱門與冷門號資料",
        "熱門與冷門號讀取失敗",
      ),
      missingPeriods: summarizeGameStates(
        games.map((game) => game.missingPeriodsState),
        "遺漏期數已載入",
        "遺漏期數部分可用",
        "尚無遺漏期數資料",
        "遺漏期數讀取失敗",
      ),
    },
  };
}

function buildFallbackGameViewModel(
  game: LotteryGameConfig,
  message: string,
): SupportedGameCardViewModel {
  const gameResponse: GameRuleResponse = {
    code: game.code,
    name: game.name,
    mainPool: game.mainPool,
    specialPool: game.specialPool,
    jackpotCombinations: game.jackpotCombinations,
    ticketPrice: game.ticketPrice,
    playerSelectedNumberTypes: playerSelectedNumberTypesFor(game),
  };
  const unavailableState: DashboardStateViewModel = {
    status: "fallback",
    label: "統計暫不可用",
    message,
  };

  return {
    game: gameResponse,
    ...GAME_META[game.code],
    statsState: unavailableState,
    latestDraw: {
      gameCode: game.code,
      gameName: game.name,
      status: "fallback",
      drawNo: null,
      drawDate: null,
      mainNumbers: [],
      specialNumbers: [],
      sourceLabel: "本機遊戲設定",
      message: "資料服務尚未回應，最新開獎摘要暫不顯示。",
    },
    drawCountLabel: "--",
    latestDrawLabel: "等待資料",
    hotNumbers: {
      status: "fallback",
      numbers: [],
      message: "資料服務尚未回應，熱門號暫不顯示。",
    },
    coldNumbers: {
      status: "fallback",
      numbers: [],
      message: "資料服務尚未回應，冷門號暫不顯示。",
    },
    missingPeriods: [],
    missingPeriodsState: unavailableState,
    frequencyBars: [],
    frequencyState: unavailableState,
    secondaryHotNumbers: [],
    secondaryPoolName: game.specialPool?.name ?? null,
  };
}

function buildLatestDrawViewModel(
  game: GameRuleResponse,
  stats: GameStatsResponse | null,
  drawsResult: ApiReadResult<LotteryDrawResponse[]>,
): LatestDrawSummaryViewModel {
  if (drawsResult.ok && drawsResult.data.length > 0) {
    const [draw] = drawsResult.data;

    if (draw === undefined) {
      return {
        gameCode: game.code,
        gameName: game.name,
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
      gameCode: game.code,
      gameName: game.name,
      status: "ready",
      drawNo: draw.drawNo,
      drawDate: draw.drawDate,
      mainNumbers: draw.mainNumbers,
      specialNumbers: draw.specialNumbers ?? [],
      sourceLabel: "歷史開獎端點",
      message: "最新開獎摘要已由公開讀取端點載入。",
    };
  }

  if (stats?.latestDrawNo && stats.latestDrawDate) {
    return {
      gameCode: game.code,
      gameName: game.name,
      status: "partial",
      drawNo: stats.latestDrawNo,
      drawDate: stats.latestDrawDate,
      mainNumbers: [],
      specialNumbers: [],
      sourceLabel: "統計端點摘要",
      message: drawsResult.ok
        ? "歷史開獎端點目前沒有最新號碼清單，先顯示統計端點提供的期別與日期。"
        : "歷史開獎端點暫不可用，先顯示統計端點提供的期別與日期。",
    };
  }

  if (drawsResult.ok) {
    return {
      gameCode: game.code,
      gameName: game.name,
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
    gameCode: game.code,
    gameName: game.name,
    status: "error",
    drawNo: null,
    drawDate: null,
    mainNumbers: [],
    specialNumbers: [],
    sourceLabel: "歷史開獎端點",
    message: drawsResult.error.message,
  };
}

function buildStatsState(
  statsResult: ApiReadResult<GameStatsResponse>,
  stats: GameStatsResponse | null,
): DashboardStateViewModel {
  if (!statsResult.ok) {
    return {
      status: "error",
      label: "統計讀取失敗",
      message: statsResult.error.message,
    };
  }

  if (stats === null || stats.drawCount === 0) {
    return {
      status: "empty",
      label: "尚無統計資料",
      message: "目前沒有已匯入的開獎資料可供統計。",
    };
  }

  return {
    status: "ready",
    label: "統計已載入",
    message: "統計來自公開讀取端點，僅描述已匯入的歷史資料。",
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
    numbers: numbers.slice(0, 6).map((item) => item.number),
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
    .slice(0, 5)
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
    .slice(0, 5);
  const maxHitCount = Math.max(...ranked.map((item) => item.hitCount), 1);

  return ranked.map((item) => ({
    number: item.number,
    hitRatePercent: Math.round(item.hitRate * 100),
    hitCount: item.hitCount,
    widthPercent: (item.hitCount / maxHitCount) * 100,
  }));
}

function summarizeLatestDraws(
  latestDraws: readonly LatestDrawSummaryViewModel[],
): DashboardStateViewModel {
  if (latestDraws.length === 0) {
    return {
      status: "empty",
      label: "尚無最新開獎摘要",
      message: "目前沒有遊戲可供讀取最新開獎摘要。",
    };
  }

  const readyCount = latestDraws.filter((draw) => draw.status === "ready").length;
  const usableCount = latestDraws.filter(
    (draw) => draw.status === "ready" || draw.status === "partial",
  ).length;

  if (readyCount === latestDraws.length) {
    return {
      status: "ready",
      label: "最新開獎已載入",
      message: "最新開獎摘要來自公開歷史開獎端點。",
    };
  }

  if (usableCount > 0) {
    return {
      status: "partial",
      label: "最新開獎部分可用",
      message: "部分遊戲以統計端點摘要或 fallback 狀態呈現，不補造開獎號碼。",
    };
  }

  return {
    status: "error",
    label: "最新開獎暫不可用",
    message: "最新開獎端點目前無法提供可用資料。",
  };
}

function summarizeGameStates(
  states: readonly DashboardStateViewModel[],
  readyLabel: string,
  partialLabel: string,
  emptyLabel: string,
  errorLabel: string,
): DashboardStateViewModel {
  if (states.length === 0) {
    return {
      status: "empty",
      label: emptyLabel,
      message: "目前沒有遊戲資料可建立此區塊。",
    };
  }

  const readyCount = states.filter((state) => state.status === "ready").length;
  const usableCount = states.filter(
    (state) => state.status === "ready" || state.status === "partial",
  ).length;

  if (readyCount === states.length) {
    return {
      status: "ready",
      label: readyLabel,
      message: "此區塊已使用公開讀取資料建立。",
    };
  }

  if (usableCount > 0) {
    return {
      status: "partial",
      label: partialLabel,
      message: "部分遊戲資料可用，其餘區塊顯示明確的等待或錯誤狀態。",
    };
  }

  if (states.some((state) => state.status === "empty")) {
    return {
      status: "empty",
      label: emptyLabel,
      message: "目前沒有足夠的歷史資料可顯示此區塊。",
    };
  }

  if (states.some((state) => state.status === "fallback")) {
    return {
      status: "fallback",
      label: partialLabel,
      message: "資料服務尚未完整回應，此區塊目前只顯示 fallback 狀態。",
    };
  }

  return {
    status: "error",
    label: errorLabel,
    message: "此區塊所需資料目前無法讀取。",
  };
}

function mergeRankStates(
  hotNumbers: NumberRankViewModel,
  coldNumbers: NumberRankViewModel,
): DashboardStateViewModel {
  if (hotNumbers.status === "ready" && coldNumbers.status === "ready") {
    return {
      status: "ready",
      label: "號碼排行已載入",
      message: "熱門與冷門號皆已載入。",
    };
  }

  if (hotNumbers.status === "ready" || coldNumbers.status === "ready") {
    return {
      status: "partial",
      label: "號碼排行部分可用",
      message: "部分號碼排行已載入。",
    };
  }

  return {
    status: hotNumbers.status,
    label: "號碼排行暫不可用",
    message: hotNumbers.message,
  };
}

function stateFromStats(
  statsState: DashboardStateViewModel,
  label: string,
  message: string,
): DashboardStateViewModel {
  return {
    status: statsState.status,
    label,
    message: statsState.status === "error" ? statsState.message : message,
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

function normalizeApiError(error: unknown): DashboardApiError {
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
