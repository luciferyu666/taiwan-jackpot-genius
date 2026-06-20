import type {
  DashboardSectionStates,
  DashboardState,
  DashboardStateViewModel,
  HomeDashboardViewModel,
  LatestDrawSummaryViewModel,
  NumberRankViewModel,
  SupportedGameCardViewModel,
} from "@/src/lib/dashboard-data";
import type { Metadata } from "next";

import Link from "next/link";

import { loadHomeDashboardData } from "@/src/lib/dashboard-data";

import { SiteHeader } from "./components/site-header";

export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "台灣彩券歷史資料分析 | Taiwan Jackpot Genius",
  description:
    "Taiwan Jackpot Genius 提供台灣彩券歷史資料分析、統計趨勢、歷史開獎資料與理性投注提醒；統計僅供參考，不保證中獎。",
};

const dashboardPlanItems = [
  {
    label: "最新開獎",
    anchor: "#latest-draws",
    detail: "優先讀取公開歷史開獎端點；不可用時只顯示明確狀態，不補造號碼。",
  },
  {
    label: "統計摘要",
    anchor: "#supported-games",
    detail: "以統計端點呈現期數、熱門號、冷門號、頻率與遺漏期數。",
  },
  {
    label: "資料狀態",
    anchor: "#read-only-overview",
    detail: "各區塊以 ready、partial、empty、error 或 fallback 呈現目前狀態。",
  },
  {
    label: "遊戲詳情",
    anchor: "#supported-games",
    detail: "每款支援遊戲可進入唯讀詳情頁，查看規則、近期開獎與統計摘要。",
  },
  {
    label: "趨勢探索",
    anchor: "/trends",
    detail: "進入公開歷史統計探索頁，比較頻率、遺漏期數與高低頻排行。",
  },
  {
    label: "今日推薦",
    anchor: "/recommendations/today",
    detail: "查看標記為展示資料的 Demo Rules v0.1 推薦概念，不登入也不寫入紀錄。",
  },
  {
    label: "方案展示",
    anchor: "/pricing",
    detail: "比較 Free、Premium 與未來 VIP 規劃；目前不提供付款或訂閱建立。",
  },
] as const;

const readOnlyScopeItems = [
  {
    label: "支援遊戲",
    detail: "顯示目前開放查詢的遊戲規則與號碼範圍。",
  },
  {
    label: "最新開獎",
    detail: "顯示公開歷史端點可提供的最新開獎摘要。",
  },
  {
    label: "統計摘要",
    detail: "整理熱門號、冷門號、頻率與遺漏期數。",
  },
  {
    label: "趨勢探索",
    detail: "使用公開統計端點檢視歷史頻率、遺漏期數與高低頻排行。",
  },
  {
    label: "遊戲詳情專頁",
    detail: "從遊戲卡片進入近期開獎與統計摘要頁面。",
  },
  {
    label: "今日推薦展示",
    detail: "以清楚標示的展示資料說明統計推薦概念，不呼叫會員或對獎 API。",
  },
  {
    label: "方案展示",
    detail: "呈現商業規劃方向，不包含付款、結帳或訂閱流程。",
  },
] as const;

const demoNavigationItems = [
  {
    label: "大樂透詳情",
    href: "/games/lotto649",
    detail: "規則、近期開獎與歷史統計摘要。",
  },
  {
    label: "威力彩詳情",
    href: "/games/super-lotto638",
    detail: "第一區、第二區與近期歷史資料。",
  },
  {
    label: "今彩 539 詳情",
    href: "/games/daily-cash",
    detail: "主號規則、近期開獎與統計摘要。",
  },
  {
    label: "歷史開獎查詢",
    href: "/history",
    detail: "依遊戲、期數與顯示模式檢視已載入資料。",
  },
  {
    label: "趨勢分析",
    href: "/trends",
    detail: "檢視熱門號、冷門號、頻率與遺漏期數。",
  },
  {
    label: "今日推薦",
    href: "/recommendations/today",
    detail: "展示 AI 輔助號碼推薦概念與免責提醒。",
  },
  {
    label: "方案展示",
    href: "/pricing",
    detail: "查看 Free / Premium / Future 規劃。",
  },
] as const;

export default async function Home() {
  const dashboardData = await loadHomeDashboardData();

  return (
    <main className="shell">
      <SiteHeader />

      <section className="hero-band data-hero" aria-labelledby="home-title">
        <div className="hero-copy">
          <p className="eyebrow">Web App MVP Demo</p>
          <h1 id="home-title">
            <span>台灣彩券</span>
            <span>歷史資料分析</span>
            <span>與統計推薦平台</span>
          </h1>
          <p>
            Taiwan Jackpot Genius 將歷史開獎查詢、熱門 / 冷門號碼分析、趨勢統計、
            AI 輔助號碼推薦概念與對獎結果追蹤概念整理成可展示的資料產品入口。
            所有統計只代表歷史資料特徵，不代表未來開獎預測。
          </p>
          <div className="hero-action-row" aria-label="MVP Demo 快速入口">
            <Link className="primary-action solid-action" href="/recommendations/today">
              查看今日推薦展示
            </Link>
            <Link className="secondary-action" href="/pricing">
              查看方案展示
            </Link>
          </div>
        </div>
        <ApiStatusPanel data={dashboardData} />
      </section>

      <section className="demo-navigation-section" aria-labelledby="demo-nav-title">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Demo Navigation</p>
            <h2 id="demo-nav-title">MVP 展示路徑</h2>
          </div>
          <p>
            這組入口串起公開首頁、三款遊戲詳情、歷史開獎查詢、趨勢分析、今日推薦展示
            與方案展示。所有新增 demo route 都是公開讀取或靜態展示，不連接付款或會員專屬 API。
          </p>
        </div>
        <div className="demo-route-grid" aria-label="MVP Demo 導覽">
          {demoNavigationItems.map((item) => (
            <Link className="demo-route-card" href={item.href} key={item.href}>
              <span>{item.label}</span>
              <p>{item.detail}</p>
            </Link>
          ))}
        </div>
      </section>

      <DashboardOverview data={dashboardData} />

      <LatestDrawsSection
        latestDraws={dashboardData.latestDraws}
        state={dashboardData.sections.latestDraws}
      />

      <section
        className="live-section"
        id="supported-games"
        aria-labelledby="supported-games-title"
      >
        <div className="section-heading">
          <div>
            <p className="eyebrow">支援遊戲</p>
            <h2 id="supported-games-title">公開資料卡片</h2>
          </div>
          <p>
            每張卡片只讀取公開遊戲規則與統計資料。單一遊戲資料失敗時，該卡片會顯示
            對應狀態，不讓整個首頁失效。
          </p>
        </div>

        {dashboardData.games.length > 0 ? (
          <div className="game-grid api-game-grid" aria-label="資料服務支援遊戲">
            {dashboardData.games.map((item) => (
              <GameStatsCard item={item} key={item.game.code} />
            ))}
          </div>
        ) : (
          <DashboardStatePanel state={dashboardData.sections.supportedGames} />
        )}
      </section>

      <section className="workflow-band" id="api-plan" aria-label="讀取型儀表板規劃">
        <div>
          <p className="eyebrow">儀表板資料流</p>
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

      <section className="api-boundary-panel" aria-label="資料讀取邊界">
        <div>
          <p className="eyebrow">資料範圍</p>
          <h2>目前只讀取公開資料端點</h2>
          <p>
            本頁僅消費遊戲規則、歷史開獎與統計資料。今日推薦與方案展示為 demo-only
            公開頁面；會員推薦紀錄、對獎結果、通知、匯入管理、付款與任何寫入或會員專屬
            操作均不屬於本階段。
          </p>
          <Link className="detail-link" href="/history" aria-label="開啟歷史開獎查詢">
            開啟歷史開獎查詢
          </Link>
          <Link className="detail-link" href="/trends" aria-label="開啟歷史統計趨勢探索">
            開啟歷史統計趨勢
          </Link>
          <Link
            className="detail-link"
            href="/recommendations/today"
            aria-label="開啟今日推薦展示"
          >
            開啟今日推薦展示
          </Link>
          <Link className="detail-link" href="/pricing" aria-label="開啟方案展示">
            開啟方案展示
          </Link>
        </div>
        <ul>
          {readOnlyScopeItems.map((item) => (
            <li key={item.label}>
              <span>{item.label}</span>
              <p>{item.detail}</p>
            </li>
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

function ApiStatusPanel({ data }: { readonly data: HomeDashboardViewModel }) {
  return (
    <div className="status-panel api-status-panel" aria-label="本機資料服務狀態">
      <div>
        <span
          className={`status-dot ${
            data.api.connected ? "" : "status-dot-warning"
          }`}
          aria-hidden="true"
        />
        <span>{data.api.label}</span>
      </div>
      <dl>
        <div>
          <dt>資料來源</dt>
          <dd>本機資料服務</dd>
        </div>
        <div>
          <dt>遊戲數</dt>
          <dd>{data.api.gameCount > 0 ? `${data.api.gameCount} 款` : "等待 API"}</dd>
        </div>
        <div>
          <dt>最新資料日</dt>
          <dd>{data.api.latestDataDate ?? "尚無統計資料"}</dd>
        </div>
      </dl>
      {data.api.message ? <p className="api-error-text">{data.api.message}</p> : null}
    </div>
  );
}

function DashboardOverview({ data }: { readonly data: HomeDashboardViewModel }) {
  return (
    <section
      className="dashboard-overview"
      id="read-only-overview"
      aria-labelledby="dashboard-overview-title"
    >
      <div className="section-heading">
        <div>
          <p className="eyebrow">資料更新狀態</p>
          <h2 id="dashboard-overview-title">首頁資料狀態</h2>
        </div>
        <p>
          此頁採 server-side 讀取公開資料，路由載入時使用骨架畫面；資料回應後，
          每個區塊會顯示目前狀態，避免以舊資料或假資料填補。
        </p>
      </div>

      <div className="overview-stat-grid" aria-label="儀表板統計狀態">
        {data.overviewStats.map((stat) => (
          <article className={`overview-stat state-${stat.status}`} key={stat.label}>
            <span>{stat.label}</span>
            <strong>{stat.value}</strong>
            <p>{stat.detail}</p>
          </article>
        ))}
      </div>

      <DashboardStateGrid states={data.sections} />
    </section>
  );
}

function DashboardStateGrid({ states }: { readonly states: DashboardSectionStates }) {
  const items = [
    states.supportedGames,
    states.latestDraws,
    states.basicStats,
    states.numberRanks,
    states.missingPeriods,
  ];

  return (
    <div className="dashboard-state-grid" aria-label="各區塊資料狀態">
      {items.map((state) => (
        <DashboardStatePanel state={state} key={state.label} />
      ))}
    </div>
  );
}

function LatestDrawsSection({
  latestDraws,
  state,
}: {
  readonly latestDraws: readonly LatestDrawSummaryViewModel[];
  readonly state: DashboardStateViewModel;
}) {
  return (
    <section
      className="latest-draws-section"
      id="latest-draws"
      aria-labelledby="latest-draws-title"
    >
      <div className="section-heading">
        <div>
          <p className="eyebrow">最新開獎</p>
          <h2 id="latest-draws-title">最新開獎摘要</h2>
        </div>
        <p>
          優先讀取公開歷史開獎端點。若端點暫不可用，僅顯示已確認的期別、日期或狀態，
          不補造號碼。
        </p>
      </div>

      {latestDraws.length > 0 ? (
        <div className="latest-draw-grid" aria-label={state.label}>
          {latestDraws.map((draw) => (
            <LatestDrawCard draw={draw} key={draw.gameCode} />
          ))}
        </div>
      ) : (
        <DashboardStatePanel state={state} />
      )}
    </section>
  );
}

function LatestDrawCard({ draw }: { readonly draw: LatestDrawSummaryViewModel }) {
  return (
    <article className={`latest-draw-card state-${draw.status}`}>
      <div className="latest-draw-heading">
        <div>
          <p className="eyebrow">{draw.gameCode}</p>
          <h3>{draw.gameName}</h3>
        </div>
        <StatePill status={draw.status} />
      </div>
      <dl className="latest-draw-meta">
        <div>
          <dt>期別</dt>
          <dd>{draw.drawNo ?? "等待資料"}</dd>
        </div>
        <div>
          <dt>日期</dt>
          <dd>{draw.drawDate ?? "等待資料"}</dd>
        </div>
        <div>
          <dt>來源</dt>
          <dd>{draw.sourceLabel}</dd>
        </div>
      </dl>
      {draw.mainNumbers.length > 0 ? (
        <div className="latest-number-block">
          <span>主號</span>
          <NumberSet numbers={draw.mainNumbers} />
        </div>
      ) : (
        <InlineDataState message={draw.message} status={draw.status} />
      )}
      {draw.specialNumbers.length > 0 ? (
        <div className="latest-number-block">
          <span>特別號</span>
          <NumberSet numbers={draw.specialNumbers} variant="special" />
        </div>
      ) : null}
    </article>
  );
}

function GameStatsCard({ item }: { readonly item: SupportedGameCardViewModel }) {
  return (
    <article
      className={`game-card api-game-card accent-${item.accent} state-${item.statsState.status}`}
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
          <dd>{item.drawCountLabel}</dd>
        </div>
        <div>
          <dt>最新期別</dt>
          <dd>{item.latestDrawLabel}</dd>
        </div>
        <div>
          <dt>主號範圍</dt>
          <dd>
            {item.game.mainPool.minValue}-{item.game.mainPool.maxValue} / 選{" "}
            {item.game.mainPool.pickCount}
          </dd>
        </div>
      </dl>

      {item.statsState.status === "ready" ? (
        <div className="pool-visuals">
          <NumberRank title="熱門號" rank={item.hotNumbers} />
          <NumberRank title="冷門號" rank={item.coldNumbers} />
          <MissingPeriodsRank
            numbers={item.missingPeriods}
            state={item.missingPeriodsState}
          />
          <FrequencyBars items={item.frequencyBars} state={item.frequencyState} />
        </div>
      ) : (
        <DashboardStatePanel state={item.statsState} />
      )}

      {item.secondaryPoolName && item.secondaryHotNumbers.length > 0 ? (
        <div className="secondary-pool">
          <span>{item.secondaryPoolName}</span>
          <NumberSet numbers={item.secondaryHotNumbers} variant="special" />
        </div>
      ) : null}

      <div className="readonly-note">
        <strong>讀取型入口</strong>
        <span>查看此遊戲的規則、近期開獎與歷史統計摘要。</span>
        <Link className="detail-link" href={`/games/${item.game.code}`}>
          查看遊戲詳情
        </Link>
        <Link
          className="detail-link"
          href={`/trends?game=${item.game.code}`}
          aria-label={`開啟${item.game.name}歷史統計趨勢`}
        >
          查看統計趨勢
        </Link>
      </div>
    </article>
  );
}

function DashboardStatePanel({ state }: { readonly state: DashboardStateViewModel }) {
  return (
    <div className={`dashboard-state-panel state-${state.status}`}>
      <div>
        <StatePill status={state.status} />
        <strong>{state.label}</strong>
      </div>
      <p>{state.message}</p>
    </div>
  );
}

function StatePill({ status }: { readonly status: DashboardState }) {
  const labelByStatus: Record<DashboardState, string> = {
    empty: "EMPTY",
    error: "ERROR",
    fallback: "FALLBACK",
    partial: "PARTIAL",
    ready: "READY",
  };

  return <span className={`state-pill state-${status}`}>{labelByStatus[status]}</span>;
}

function NumberRank({
  title,
  rank,
}: {
  readonly title: string;
  readonly rank: NumberRankViewModel;
}) {
  return (
    <div className="number-rank">
      <span>{title}</span>
      {rank.numbers.length > 0 ? (
        <NumberSet numbers={rank.numbers} />
      ) : (
        <InlineDataState message={rank.message} status={rank.status} />
      )}
    </div>
  );
}

function MissingPeriodsRank({
  numbers,
  state,
}: {
  readonly numbers: readonly { readonly number: number; readonly missingPeriods: number }[];
  readonly state: DashboardStateViewModel;
}) {
  return (
    <div className="missing-periods" aria-label="遺漏期數排行">
      <span>遺漏期數</span>
      {numbers.length > 0 ? (
        <div>
          {numbers.map((item) => (
            <p key={item.number}>
              <strong>{item.number.toString().padStart(2, "0")}</strong>
              <span>{item.missingPeriods} 期</span>
            </p>
          ))}
        </div>
      ) : (
        <InlineDataState message={state.message} status={state.status} />
      )}
    </div>
  );
}

function FrequencyBars({
  items,
  state,
}: {
  readonly items: readonly {
    readonly number: number;
    readonly hitRatePercent: number;
    readonly hitCount: number;
    readonly widthPercent: number;
  }[];
  readonly state: DashboardStateViewModel;
}) {
  return (
    <div className="frequency-bars" aria-label="頻率排行">
      {items.length > 0 ? (
        items.map((item) => (
          <div className="frequency-row" key={item.number}>
            <span>{item.number.toString().padStart(2, "0")}</span>
            <div className="frequency-track">
              <span style={{ width: `${item.widthPercent}%` }} />
            </div>
            <strong>{item.hitRatePercent}%</strong>
          </div>
        ))
      ) : (
        <InlineDataState message={state.message} status={state.status} />
      )}
    </div>
  );
}

function InlineDataState({
  message,
  status,
}: {
  readonly message: string;
  readonly status: DashboardState;
}) {
  return <p className={`inline-data-state state-${status}`}>{message}</p>;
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
