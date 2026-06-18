import Link from "next/link";
import { notFound } from "next/navigation";

import type {
  DashboardState,
  DashboardStateViewModel,
  FrequencyBarViewModel,
  MissingPeriodViewModel,
  NumberRankViewModel,
} from "@/src/lib/dashboard-data";
import type {
  GameDetailLatestDrawViewModel,
  GameDetailViewModel,
  RecentDrawViewModel,
} from "@/src/lib/game-detail-data";

import {
  GAME_DETAIL_ROUTE_CODES,
  isLotteryGameCode,
  loadGameDetailData,
} from "@/src/lib/game-detail-data";

import { SiteHeader } from "../../components/site-header";

export const dynamic = "force-dynamic";

export function generateStaticParams() {
  return GAME_DETAIL_ROUTE_CODES.map((code) => ({ code }));
}

export default async function GameDetailPage({
  params,
}: {
  readonly params: Promise<{ readonly code: string }>;
}) {
  const { code } = await params;

  if (!isLotteryGameCode(code)) {
    notFound();
  }

  const data = await loadGameDetailData(code);

  return (
    <main className="shell game-detail-page">
      <SiteHeader />

      <section
        className={`detail-hero accent-${data.accent}`}
        aria-labelledby="game-detail-title"
      >
        <div className="detail-hero-copy">
          <Link className="text-link" href="/#supported-games">
            返回遊戲總覽
          </Link>
          <p className="eyebrow">{data.game.code}</p>
          <h1 id="game-detail-title">{data.game.name}</h1>
          <p>
            本頁以公開讀取端點呈現遊戲規則、近期開獎與歷史統計摘要。統計只描述已匯入資料，
            不代表未來開獎走勢。
          </p>
        </div>
        <div className="detail-state-panel">
          <StatePill status={data.pageState.status} />
          <strong>{data.pageState.label}</strong>
          <p>{data.pageState.message}</p>
        </div>
      </section>

      <section className="detail-grid" aria-label={`${data.game.name} 詳情摘要`}>
        <GameRulePanel data={data} />
        <LatestDrawPanel latestDraw={data.latestDraw} />
      </section>

      <RecentDrawHistoryPanel
        gameName={data.game.name}
        history={data.recentDrawHistory.rows}
        state={data.recentDrawHistory.state}
      />

      <GameTrendPanel data={data} />

      <section className="api-boundary-panel" aria-label="遊戲詳情資料邊界">
        <div>
          <p className="eyebrow">資料範圍</p>
          <h2>此頁只讀取公開資料端點</h2>
          <p>
            此詳情頁只消費遊戲規則、歷史開獎與統計資料。會員推薦紀錄、對獎結果、
            通知、匯入管理與任何寫入或會員專屬操作均不屬於本階段。
          </p>
        </div>
        <ul>
          <li>
            <span>遊戲規則</span>
            <p>讀取公開遊戲設定；端點不可用時只回退到共用規則設定。</p>
          </li>
          <li>
            <span>近期開獎</span>
            <p>最多顯示 20 筆公開歷史開獎，不補造缺漏資料。</p>
          </li>
          <li>
            <span>統計摘要</span>
            <p>顯示熱門號、冷門號、頻率與遺漏期數，僅描述歷史資料。</p>
          </li>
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

function GameRulePanel({ data }: { readonly data: GameDetailViewModel }) {
  return (
    <article className="detail-panel rule-panel">
      <div className="detail-panel-heading">
        <div>
          <p className="eyebrow">遊戲規則</p>
          <h2>選號與票價摘要</h2>
        </div>
        <StatePill status={data.ruleState.status} />
      </div>

      <dl className="rule-summary-list">
        <div>
          <dt>主號規則</dt>
          <dd>{data.ruleSummary.mainPoolLabel}</dd>
        </div>
        <div>
          <dt>附加號碼</dt>
          <dd>{data.ruleSummary.specialPoolLabel ?? "無附加號碼池"}</dd>
        </div>
        <div>
          <dt>玩家選號池</dt>
          <dd>{data.ruleSummary.playerSelectedTypesLabel}</dd>
        </div>
        <div>
          <dt>頭獎組合數</dt>
          <dd>{data.ruleSummary.jackpotCombinationsLabel}</dd>
        </div>
        <div>
          <dt>每注金額</dt>
          <dd>{data.ruleSummary.ticketPriceLabel}</dd>
        </div>
        <div>
          <dt>開獎頻率</dt>
          <dd>{data.cadence}</dd>
        </div>
      </dl>
      <InlineDataState message={data.ruleState.message} status={data.ruleState.status} />
    </article>
  );
}

function LatestDrawPanel({
  latestDraw,
}: {
  readonly latestDraw: GameDetailLatestDrawViewModel;
}) {
  return (
    <article className={`detail-panel latest-detail-panel state-${latestDraw.status}`}>
      <div className="detail-panel-heading">
        <div>
          <p className="eyebrow">最新開獎</p>
          <h2>最新一期摘要</h2>
        </div>
        <StatePill status={latestDraw.status} />
      </div>

      <dl className="latest-draw-meta detail-latest-meta">
        <div>
          <dt>期別</dt>
          <dd>{latestDraw.drawNo ?? "等待資料"}</dd>
        </div>
        <div>
          <dt>日期</dt>
          <dd>{latestDraw.drawDate ?? "等待資料"}</dd>
        </div>
        <div>
          <dt>來源</dt>
          <dd>{latestDraw.sourceLabel}</dd>
        </div>
      </dl>

      {latestDraw.mainNumbers.length > 0 ? (
        <div className="latest-number-block">
          <span>主號</span>
          <NumberSet numbers={latestDraw.mainNumbers} />
        </div>
      ) : (
        <InlineDataState message={latestDraw.message} status={latestDraw.status} />
      )}

      {latestDraw.specialNumbers.length > 0 ? (
        <div className="latest-number-block">
          <span>附加號碼</span>
          <NumberSet numbers={latestDraw.specialNumbers} variant="special" />
        </div>
      ) : null}
    </article>
  );
}

function RecentDrawHistoryPanel({
  gameName,
  history,
  state,
}: {
  readonly gameName: string;
  readonly history: readonly RecentDrawViewModel[];
  readonly state: DashboardStateViewModel;
}) {
  return (
    <section
      className="draw-history-section"
      aria-labelledby="draw-history-title"
      id="recent-draws"
    >
      <div className="section-heading">
        <div>
          <p className="eyebrow">近期開獎</p>
          <h2 id="draw-history-title">近期開獎紀錄</h2>
        </div>
        <p>
          顯示 {gameName} 已匯入的最近公開開獎資料。若資料尚未匯入或端點失敗，
          本區塊只呈現明確狀態，不補造歷史紀錄。
        </p>
      </div>

      {history.length > 0 ? (
        <div className="history-table-wrap" aria-label={state.label}>
          <table className="draw-history-table">
            <thead>
              <tr>
                <th scope="col">期別</th>
                <th scope="col">日期</th>
                <th scope="col">主號</th>
                <th scope="col">附加號碼</th>
                <th scope="col">來源</th>
              </tr>
            </thead>
            <tbody>
              {history.map((draw) => (
                <tr key={draw.drawNo}>
                  <th scope="row">{draw.drawNo}</th>
                  <td>{draw.drawDate}</td>
                  <td>
                    <NumberSet numbers={draw.mainNumbers} />
                  </td>
                  <td>
                    {draw.specialNumbers.length > 0 ? (
                      <NumberSet numbers={draw.specialNumbers} variant="special" />
                    ) : (
                      <span className="muted-table-text">無</span>
                    )}
                  </td>
                  <td>{draw.source}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <DashboardStatePanel state={state} />
      )}
    </section>
  );
}

function GameTrendPanel({ data }: { readonly data: GameDetailViewModel }) {
  const trend = data.trend;

  return (
    <section
      className="trend-section"
      aria-labelledby="trend-section-title"
      id="game-trends"
    >
      <div className="section-heading">
        <div>
          <p className="eyebrow">統計摘要</p>
          <h2 id="trend-section-title">熱門、冷門、頻率與遺漏期數</h2>
        </div>
        <p>
          統計區塊使用公開 stats 端點，僅整理已匯入的歷史開獎資料；它不是未來開獎判斷。
        </p>
      </div>

      <div className="trend-grid">
        <article className="detail-panel trend-summary-panel">
          <div className="detail-panel-heading">
            <div>
              <p className="eyebrow">資料摘要</p>
              <h3>{trend.state.label}</h3>
            </div>
            <StatePill status={trend.state.status} />
          </div>
          <dl className="trend-stat-strip">
            <div>
              <dt>統計期數</dt>
              <dd>{trend.drawCountLabel}</dd>
            </div>
            <div>
              <dt>最新期別</dt>
              <dd>{trend.latestDrawLabel}</dd>
            </div>
            <div>
              <dt>日期範圍</dt>
              <dd>{trend.dateRangeLabel}</dd>
            </div>
          </dl>
          <InlineDataState message={trend.state.message} status={trend.state.status} />
          {trend.disclaimer ? <p className="trend-disclaimer">{trend.disclaimer}</p> : null}
        </article>

        <article className="detail-panel trend-rank-panel">
          <div className="detail-panel-heading">
            <div>
              <p className="eyebrow">號碼排行</p>
              <h3>主號統計</h3>
            </div>
          </div>
          <div className="pool-visuals">
            <NumberRank title="熱門號" rank={trend.hotNumbers} />
            <NumberRank title="冷門號" rank={trend.coldNumbers} />
            <MissingPeriodsRank
              numbers={trend.missingPeriods}
              state={trend.missingPeriodsState}
            />
            <FrequencyBars items={trend.frequencyBars} state={trend.frequencyState} />
          </div>
        </article>
      </div>

      {trend.secondaryPoolName && trend.secondaryHotNumbers.length > 0 ? (
        <div className="secondary-pool detail-secondary-pool">
          <span>{trend.secondaryPoolName} 熱門號</span>
          <NumberSet numbers={trend.secondaryHotNumbers} variant="special" />
        </div>
      ) : null}
    </section>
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
  readonly numbers: readonly MissingPeriodViewModel[];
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
  readonly items: readonly FrequencyBarViewModel[];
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
