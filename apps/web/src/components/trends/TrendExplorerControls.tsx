import Link from "next/link";

import type { TrendExplorerFilterState } from "@/src/lib/trend-explorer-data";

import {
  buildTrendExplorerHref,
  trendViewModeLabel,
} from "@/src/lib/trend-explorer-data";

export function TrendExplorerControls({
  filter,
}: {
  readonly filter: TrendExplorerFilterState;
}) {
  return (
    <section className="history-explorer-controls trend-explorer-controls" aria-label="歷史統計查詢設定">
      <div className="history-control-group">
        <span id="trend-game-label">遊戲</span>
        <div className="history-control-options" aria-labelledby="trend-game-label">
          {filter.gameOptions.map((game) => (
            <Link
              aria-current={game.code === filter.gameCode ? "true" : undefined}
              className={`history-control-link ${
                game.code === filter.gameCode ? "is-active" : ""
              }`}
              href={buildTrendExplorerHref(filter, { gameCode: game.code })}
              key={game.code}
            >
              {game.name}
            </Link>
          ))}
        </div>
      </div>

      <div className="history-control-group">
        <span id="trend-limit-label">統計視窗</span>
        <div className="history-control-options" aria-labelledby="trend-limit-label">
          {filter.limitOptions.map((limit) => (
            <Link
              aria-current={limit === filter.limit ? "true" : undefined}
              className={`history-control-link ${
                limit === filter.limit ? "is-active" : ""
              }`}
              href={buildTrendExplorerHref(filter, { limit })}
              key={limit}
            >
              {limit} 期
            </Link>
          ))}
        </div>
      </div>

      <div className="history-control-group">
        <span id="trend-top-label">排行筆數</span>
        <div className="history-control-options" aria-labelledby="trend-top-label">
          {filter.topOptions.map((top) => (
            <Link
              aria-current={top === filter.top ? "true" : undefined}
              className={`history-control-link ${
                top === filter.top ? "is-active" : ""
              }`}
              href={buildTrendExplorerHref(filter, { top })}
              key={top}
            >
              Top {top}
            </Link>
          ))}
        </div>
      </div>

      <div className="history-control-group">
        <span id="trend-view-label">檢視模式</span>
        <div className="history-control-options" aria-labelledby="trend-view-label">
          {filter.viewModeOptions.map((mode) => (
            <Link
              aria-current={mode === filter.viewMode ? "true" : undefined}
              className={`history-control-link ${
                mode === filter.viewMode ? "is-active" : ""
              }`}
              href={buildTrendExplorerHref(filter, { viewMode: mode })}
              key={mode}
            >
              {trendViewModeLabel(mode)}
            </Link>
          ))}
        </div>
      </div>

      <p className="history-control-summary">
        目前檢視：{filter.selectedGameName} / {filter.limitLabel} /{" "}
        {filter.topLabel} / {filter.viewModeLabel}
      </p>
      <p className="history-filter-note">
        僅使用公開統計端點支援的 limit 與 top；日期區間與進階篩選保留到後續 API contract slice。
      </p>
    </section>
  );
}
