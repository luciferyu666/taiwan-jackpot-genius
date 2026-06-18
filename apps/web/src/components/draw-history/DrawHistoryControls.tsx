import Link from "next/link";

import type { DrawHistoryFilterState } from "@/src/lib/draw-history-data";

import {
  buildDrawHistoryExplorerHref,
  viewModeLabel,
} from "@/src/lib/draw-history-data";

export function DrawHistoryControls({
  filter,
}: {
  readonly filter: DrawHistoryFilterState;
}) {
  return (
    <section className="history-explorer-controls" aria-label="歷史開獎查詢設定">
      <div className="history-control-group history-game-control">
        <span id="history-game-label">遊戲</span>
        <div className="history-control-options" aria-labelledby="history-game-label">
          {filter.gameOptions.map((game) => (
            <Link
              aria-current={game.code === filter.gameCode ? "true" : undefined}
              className={`history-control-link ${
                game.code === filter.gameCode ? "is-active" : ""
              }`}
              href={buildDrawHistoryExplorerHref(filter, { gameCode: game.code })}
              key={game.code}
            >
              {game.name}
            </Link>
          ))}
        </div>
      </div>

      <div className="history-control-group">
        <span id="history-limit-label">顯示期數</span>
        <div className="history-control-options" aria-labelledby="history-limit-label">
          {filter.limitOptions.map((limit) => (
            <Link
              aria-current={limit === filter.limit ? "true" : undefined}
              className={`history-control-link ${
                limit === filter.limit ? "is-active" : ""
              }`}
              href={buildDrawHistoryExplorerHref(filter, { limit })}
              key={limit}
            >
              {limit} 期
            </Link>
          ))}
        </div>
      </div>

      <div className="history-control-group">
        <span id="history-view-label">檢視模式</span>
        <div className="history-control-options" aria-labelledby="history-view-label">
          {filter.viewModeOptions.map((mode) => (
            <Link
              aria-current={mode === filter.viewMode ? "true" : undefined}
              className={`history-control-link ${
                mode === filter.viewMode ? "is-active" : ""
              }`}
              href={buildDrawHistoryExplorerHref(filter, { viewMode: mode })}
              key={mode}
            >
              {viewModeLabel(mode)}
            </Link>
          ))}
        </div>
      </div>

      <form className="history-filter-form" method="get">
        <input name="game" type="hidden" value={filter.gameCode} />
        <input name="limit" type="hidden" value={filter.limit} />
        <input name="view" type="hidden" value={filter.viewMode} />
        <label htmlFor="history-query">篩選已載入資料</label>
        <div className="history-filter-row">
          <input
            autoComplete="off"
            defaultValue={filter.query}
            id="history-query"
            maxLength={60}
            name="q"
            placeholder="期別、日期或號碼"
            type="search"
          />
          <button className="secondary-action" type="submit">
            套用
          </button>
          {filter.hasQuery ? (
            <Link
              className="history-control-link"
              href={buildDrawHistoryExplorerHref(filter, { query: null })}
            >
              清除
            </Link>
          ) : null}
        </div>
      </form>

      <p className="history-control-summary">
        目前檢視：{filter.selectedGameName} / {filter.limitLabel} /{" "}
        {filter.viewModeLabel}
      </p>
      <p className="history-filter-note">目前篩選的是已載入資料</p>
    </section>
  );
}
