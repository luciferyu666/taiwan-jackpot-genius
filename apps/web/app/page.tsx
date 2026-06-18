import type {
  GameRuleResponse,
  GameStatsResponse,
  LotteryGameCode,
  LotteryGameConfig,
  LotteryNumberType,
  NumberFrequencyResponse,
  NumberPoolStatsResponse,
} from "@taiwan-jackpot-genius/shared";

import { apiBaseUrl } from "@/src/lib/env";
import { getReadOnlyGames, getReadOnlyGameStats } from "@/src/lib/read-only-api";
import lotteryGamesJson from "../../../packages/shared/config/lottery-games.json";

import { SiteHeader } from "./components/site-header";

export const dynamic = "force-dynamic";

interface GameDashboardItem {
  readonly game: GameRuleResponse;
  readonly stats: GameStatsResponse | null;
  readonly statsError: string | null;
  readonly accent: "green" | "blue" | "amber";
  readonly cadence: string;
}

interface HomeDashboardData {
  readonly games: readonly GameDashboardItem[];
  readonly apiConnected: boolean;
  readonly apiError: string | null;
}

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

const FALLBACK_GAMES = lotteryGamesJson as readonly LotteryGameConfig[];

const dashboardPlanItems = [
  {
    label: "最新開獎",
    anchor: "#supported-games",
    detail: "以各遊戲最新期別與資料日作為首頁入口，不補造未匯入資料。",
  },
  {
    label: "統計摘要",
    anchor: "#supported-games",
    detail: "先呈現期數、熱門號、冷門號與命中頻率，後續再拆成專頁。",
  },
  {
    label: "遺漏期數",
    anchor: "#supported-games",
    detail: "顯示目前資料中的 missing periods，僅作歷史分布參考。",
  },
  {
    label: "後續專頁",
    anchor: "#api-plan",
    detail: "遊戲詳情、歷史查詢與趨勢頁面需在後續 slice 逐步實作。",
  },
] as const;

const readOnlyApiItems = [
  "GET /api/games",
  "GET /api/games/{code}/stats",
  "Future: GET /api/games/{code}/draws",
] as const;

export default async function Home() {
  const dashboardData = await loadHomeDashboardData();

  return (
    <main className="shell">
      <SiteHeader />

      <section className="hero-band data-hero" aria-labelledby="home-title">
        <div className="hero-copy">
          <p className="eyebrow">Read-only dashboard</p>
          <h1 id="home-title">
            <span>三款遊戲</span>
            <span>歷史資料</span>
            <span>讀取總覽</span>
          </h1>
          <p>
            以本機 API 與 shared game config 建立公開讀取型入口，先呈現支援遊戲、
            最新期別、熱門號、冷門號、頻率與遺漏期數。所有統計只代表歷史資料特徵，
            不代表未來開獎預測。
          </p>
        </div>
        <ApiStatusPanel
          apiConnected={dashboardData.apiConnected}
          apiError={dashboardData.apiError}
          games={dashboardData.games}
        />
      </section>

      <section
        className="live-section"
        id="read-only-overview"
        aria-labelledby="live-stats-title"
      >
        <div className="section-heading">
          <div>
            <p className="eyebrow">資料更新狀態</p>
            <h2 id="live-stats-title">讀取型首頁骨架</h2>
          </div>
          <p>
            資料暫時不可用時，頁面會保留狀態訊息並避免顯示過期統計。此頁不登入、
            不保存推薦、不呼叫 owner-scoped 對獎 API。
          </p>
        </div>

        <div
          className="game-grid api-game-grid"
          id="supported-games"
          aria-label="API-backed 支援遊戲"
        >
          {dashboardData.games.map((item) => (
            <GameStatsCard item={item} key={item.game.code} />
          ))}
        </div>
      </section>

      <section className="workflow-band" id="api-plan" aria-label="讀取型儀表板規劃">
        <div>
          <p className="eyebrow">Slice 1 scope</p>
          <h2>公開儀表板只讀基礎</h2>
        </div>
        <div className="workflow-list">
          {dashboardPlanItems.map((item) => (
            <a className="workflow-item" href={item.anchor} key={item.label}>
              <span>{item.label}</span>
              <p>{item.detail}</p>
            </a>
          ))}
        </div>
      </section>

      <section className="api-boundary-panel" aria-label="API 消費邊界">
        <div>
          <p className="eyebrow">API consumption</p>
          <h2>目前只讀取公開資料端點</h2>
          <p>
            本頁僅消費遊戲規則與統計資料。會員推薦紀錄、對獎結果、通知、匯入管理與
            任何 mutation API 均不屬於本 slice。
          </p>
        </div>
        <ul>
          {readOnlyApiItems.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </section>

      <section
        className="disclaimer-banner"
        id="responsible-gaming"
        aria-label="重要提醒"
      >
        <strong>重要提醒</strong>
        <p>
          推薦與統計僅供資料分析與娛樂參考，不保證中獎。熱門號、冷門號、頻率與
          遺漏期數只描述已匯入的歷史資料；彩券開獎具有隨機性，不構成投資報酬承諾。
          本服務不販售彩券、不代購彩券，也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}

async function loadHomeDashboardData(): Promise<HomeDashboardData> {
  try {
    const games = await getReadOnlyGames({
      cache: "no-store",
    });
    const statsResults = await Promise.all(
      games.map(async (game) => {
        try {
          return {
            game,
            stats: await getReadOnlyGameStats(
              game.code,
              {
                limit: 30,
                top: 6,
              },
              { cache: "no-store" },
            ),
            statsError: null,
          };
        } catch (error) {
          return {
            game,
            stats: null,
            statsError: error instanceof Error ? error.message : "統計讀取失敗。",
          };
        }
      }),
    );

    return {
      games: statsResults.map(({ game, stats, statsError }) => ({
        game,
        stats,
        statsError,
        ...GAME_META[game.code],
      })),
      apiConnected: true,
      apiError: null,
    };
  } catch (error) {
    return {
      games: FALLBACK_GAMES.map((game) => ({
        game: {
          code: game.code,
          name: game.name,
          mainPool: game.mainPool,
          specialPool: game.specialPool,
          jackpotCombinations: game.jackpotCombinations,
          ticketPrice: game.ticketPrice,
          playerSelectedNumberTypes: playerSelectedNumberTypesFor(game),
        },
        stats: null,
        statsError: "本機 API 尚未回應，暫以 shared game config 顯示遊戲規則。",
        ...GAME_META[game.code],
      })),
      apiConnected: false,
      apiError: error instanceof Error ? error.message : "遊戲清單讀取失敗。",
    };
  }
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

function ApiStatusPanel({
  apiConnected,
  apiError,
  games,
}: {
  readonly apiConnected: boolean;
  readonly apiError: string | null;
  readonly games: readonly GameDashboardItem[];
}) {
  const latestDates = games
    .map((item) => item.stats?.latestDrawDate)
    .filter((value): value is string => value !== null && value !== undefined);
  const latestDate = latestDates.sort().at(-1) ?? null;

  return (
    <div className="status-panel api-status-panel" aria-label="本機 API 狀態">
      <div>
        <span
          className={`status-dot ${apiConnected ? "" : "status-dot-warning"}`}
          aria-hidden="true"
        />
        <span>{apiConnected ? "API 已連線" : "API 未連線"}</span>
      </div>
      <dl>
        <div>
          <dt>API Base URL</dt>
          <dd>
            <code>{apiBaseUrl}</code>
          </dd>
        </div>
        <div>
          <dt>遊戲數</dt>
          <dd>{games.length > 0 ? `${games.length} 款` : "等待 API"}</dd>
        </div>
        <div>
          <dt>最新資料日</dt>
          <dd>{latestDate ?? "尚無統計資料"}</dd>
        </div>
      </dl>
      {apiError ? <p className="api-error-text">{apiError}</p> : null}
    </div>
  );
}

function GameStatsCard({ item }: { readonly item: GameDashboardItem }) {
  const mainPool = item.stats?.pools.find((pool) => pool.numberType === "main") ?? null;
  const secondaryPool =
    item.stats?.pools.find((pool) => pool.numberType !== "main") ?? null;
  const latestDrawLabel =
    item.stats?.latestDrawNo && item.stats.latestDrawDate
      ? `${item.stats.latestDrawNo} / ${item.stats.latestDrawDate}`
      : "等待資料";

  return (
    <article
      className={`game-card api-game-card accent-${item.accent}`}
      id={`game-${item.game.code}`}
    >
      <div className="game-card-header">
        <div>
          <p className="eyebrow">{item.game.code}</p>
          <h3>{item.game.name}</h3>
        </div>
        <span>{item.cadence}</span>
      </div>

      <dl className="stat-strip" aria-label={`${item.game.name} 統計摘要`}>
        <div>
          <dt>資料期數</dt>
          <dd>{item.stats ? item.stats.drawCount : "--"}</dd>
        </div>
        <div>
          <dt>最新期別</dt>
          <dd>{latestDrawLabel}</dd>
        </div>
        <div>
          <dt>主號範圍</dt>
          <dd>
            {item.game.mainPool.minValue}-{item.game.mainPool.maxValue} / 選{" "}
            {item.game.mainPool.pickCount}
          </dd>
        </div>
      </dl>

      {mainPool ? (
        <div className="pool-visuals">
          <NumberRank title="熱門號" numbers={mainPool.hotNumbers.slice(0, 6)} />
          <NumberRank title="冷門號" numbers={mainPool.coldNumbers.slice(0, 6)} />
          <MissingPeriodsRank numbers={mainPool.frequencies} />
          <FrequencyBars pool={mainPool} />
        </div>
      ) : (
        <div className="api-empty-state">
          <strong>{item.statsError ? "統計讀取失敗" : "等待統計資料"}</strong>
          <p>{item.statsError ?? "請確認本機 API 已啟動，並已匯入開獎資料。"}</p>
        </div>
      )}

      {secondaryPool ? (
        <div className="secondary-pool">
          <span>{secondaryPool.name}</span>
          <NumberSet
            numbers={secondaryPool.hotNumbers.slice(0, 4).map((number) => number.number)}
            variant="special"
          />
        </div>
      ) : null}

      <div className="readonly-note">
        <strong>讀取型入口</strong>
        <span>遊戲詳情與歷史查詢將在後續 slice 拆成專頁。</span>
      </div>
    </article>
  );
}

function NumberRank({
  title,
  numbers,
}: {
  readonly title: string;
  readonly numbers: readonly NumberFrequencyResponse[];
}) {
  return (
    <div className="number-rank">
      <span>{title}</span>
      <NumberSet numbers={numbers.map((number) => number.number)} />
    </div>
  );
}

function MissingPeriodsRank({
  numbers,
}: {
  readonly numbers: readonly NumberFrequencyResponse[];
}) {
  const ranked = [...numbers]
    .sort(
      (left, right) =>
        right.missingPeriods - left.missingPeriods || left.number - right.number,
    )
    .slice(0, 5);

  return (
    <div className="missing-periods" aria-label="遺漏期數排行">
      <span>遺漏期數</span>
      <div>
        {ranked.map((item) => (
          <p key={item.number}>
            <strong>{item.number.toString().padStart(2, "0")}</strong>
            <span>{item.missingPeriods} 期</span>
          </p>
        ))}
      </div>
    </div>
  );
}

function FrequencyBars({ pool }: { readonly pool: NumberPoolStatsResponse }) {
  const ranked = [...pool.frequencies]
    .sort((left, right) => right.hitCount - left.hitCount || left.number - right.number)
    .slice(0, 5);
  const maxHitCount = Math.max(...ranked.map((item) => item.hitCount), 1);

  return (
    <div className="frequency-bars" aria-label={`${pool.name} 頻率排行`}>
      {ranked.map((item) => (
        <div className="frequency-row" key={item.number}>
          <span>{item.number.toString().padStart(2, "0")}</span>
          <div className="frequency-track">
            <span style={{ width: `${(item.hitCount / maxHitCount) * 100}%` }} />
          </div>
          <strong>{Math.round(item.hitRate * 100)}%</strong>
        </div>
      ))}
    </div>
  );
}

function NumberSet({
  numbers,
  variant = "main",
}: {
  readonly numbers: readonly number[];
  readonly variant?: "main" | "special";
}) {
  return (
    <div className="number-set compact-number-set" aria-label="號碼">
      {numbers.map((number) => (
        <span
          className={`number-ball ${variant === "special" ? "number-ball-special" : ""}`}
          key={number}
        >
          {number.toString().padStart(2, "0")}
        </span>
      ))}
    </div>
  );
}
