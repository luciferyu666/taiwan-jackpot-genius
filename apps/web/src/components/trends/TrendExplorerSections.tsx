import type {
  TrendExplorerStatsViewModel,
  TrendViewMode,
} from "@/src/lib/trend-explorer-data";

import { FrequencyRanking } from "@/src/components/game-detail/FrequencyRanking";
import { GapObservationList } from "@/src/components/game-detail/GapObservationList";
import {
  HistoricalNumberBadge,
  HistoricalNumberBadgeList,
} from "@/src/components/game-detail/HistoricalNumberBadge";
import { TrendSummaryCards } from "@/src/components/game-detail/TrendSummaryCards";

import { TrendExplorerStatusPanel } from "./TrendExplorerStatusPanel";

export function TrendExplorerSections({
  trend,
  viewMode,
}: {
  readonly trend: TrendExplorerStatsViewModel;
  readonly viewMode: TrendViewMode;
}) {
  return (
    <div className="trend-layout trend-explorer-layout">
      <article className="detail-panel trend-summary-panel">
        <div className="detail-panel-heading">
          <div>
            <p className="eyebrow">資料摘要</p>
            <h3>歷史資料摘要</h3>
          </div>
          <span className={`state-pill state-${trend.state.status}`}>
            {trend.state.status.toUpperCase()}
          </span>
        </div>
        <TrendSummaryCards
          dateRangeLabel={trend.dateRangeLabel}
          drawCountLabel={trend.drawCountLabel}
          latestDrawLabel={trend.latestDrawLabel}
          state={trend.state}
          windowLabel={trend.dataWindowLabel}
        />
        <TrendExplorerStatusPanel state={trend.state} />
        {trend.disclaimer ? <p className="trend-disclaimer">{trend.disclaimer}</p> : null}
      </article>

      <div className="trend-visual-grid" aria-label="趨勢探索主號歷史統計視覺化">
        <HistoricalNumberBadgeList
          description={`依 ${trend.dataWindowLabel} 內主號出現次數排序，只描述已匯入資料。`}
          id="trend-hot-number-ranking"
          rank={trend.hotNumbers}
          title="歷史高頻號"
          windowLabel={trend.dataWindowLabel}
        />
        <HistoricalNumberBadgeList
          description="依此歷史視窗內主號較少出現的號碼排序，不代表後續開獎方向。"
          id="trend-cold-number-ranking"
          rank={trend.coldNumbers}
          title="歷史低頻號"
          variant="cold"
          windowLabel={trend.dataWindowLabel}
        />
        <GapObservationList
          description="依目前已匯入資料計算各號碼距離上次出現的期數。"
          id="trend-gap-observation-ranking"
          numbers={trend.missingPeriods}
          state={trend.missingPeriodsState}
          title="遺漏期數觀察"
          windowLabel={trend.dataWindowLabel}
        />
        <FrequencyRanking
          description={`以 ${trend.topCountLabel} 顯示此歷史視窗內出現次數排序，並同步顯示出現率。`}
          id="trend-frequency-ranking"
          items={trend.frequencyBars}
          state={trend.frequencyState}
          title="歷史頻率統計"
          windowLabel={trend.dataWindowLabel}
        />
      </div>

      {trend.secondaryPoolName && trend.secondaryHotNumbers.length > 0 ? (
        <div className="secondary-pool detail-secondary-pool trend-secondary-pool">
          <span>{trend.secondaryPoolName} 歷史高頻號</span>
          <ol className="historical-badge-list historical-badge-list-inline">
            {trend.secondaryHotNumbers.map((number, index) => (
              <li key={number}>
                <span className="historical-number-rank-label">第 {index + 1} 名</span>
                <HistoricalNumberBadge number={number} variant="special" />
              </li>
            ))}
          </ol>
        </div>
      ) : null}

      {viewMode === "detailed" ? (
        <section className="trend-detailed-section" aria-labelledby="trend-detail-title">
          <div className="section-heading">
            <div>
              <p className="eyebrow">詳細模式</p>
              <h2 id="trend-detail-title">主號統計明細</h2>
            </div>
            <p>
              明細依出現次數排序，顯示目前 {trend.topCountLabel} 的出現次數、
              出現率與遺漏期數。此表只描述歷史資料。
            </p>
          </div>

          {trend.detailedRows.length > 0 ? (
            <div className="history-table-wrap" aria-label="主號統計明細表">
              <table className="draw-history-table trend-detail-table">
                <thead>
                  <tr>
                    <th scope="col">號碼</th>
                    <th scope="col">出現次數</th>
                    <th scope="col">出現率</th>
                    <th scope="col">遺漏期數</th>
                  </tr>
                </thead>
                <tbody>
                  {trend.detailedRows.map((row) => (
                    <tr key={row.number}>
                      <th scope="row">
                        <HistoricalNumberBadge number={row.number} />
                      </th>
                      <td>{row.hitCountLabel}</td>
                      <td>{row.hitRateLabel}</td>
                      <td>{row.missingPeriodsLabel}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <TrendExplorerStatusPanel state={trend.detailedRowsState} />
          )}
        </section>
      ) : null}
    </div>
  );
}
