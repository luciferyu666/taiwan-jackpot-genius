import type { Metadata } from "next";

import Link from "next/link";

import { DrawHistoryCards } from "@/src/components/draw-history/DrawHistoryCards";
import { DrawHistoryControls } from "@/src/components/draw-history/DrawHistoryControls";
import { DrawHistoryStatusPanel } from "@/src/components/draw-history/DrawHistoryStatusPanel";
import { DrawHistoryTable } from "@/src/components/draw-history/DrawHistoryTable";
import {
  type DrawHistorySearchParams,
  loadDrawHistoryPageData,
} from "@/src/lib/draw-history-data";

import { SiteHeader } from "../components/site-header";

export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "歷史開獎資料 | Taiwan Jackpot Genius",
  description:
    "Taiwan Jackpot Genius 歷史開獎資料查詢，提供台灣彩券近期公開資料、理性投注提醒與不保證中獎的風險提示。",
};

export default async function HistoryPage({
  searchParams,
}: {
  readonly searchParams?: Promise<DrawHistorySearchParams>;
}) {
  const query = searchParams ? await searchParams : {};
  const data = await loadDrawHistoryPageData(query);
  const rows = data.filteredRows;

  return (
    <main className="shell history-explorer-page">
      <SiteHeader />

      <section className="history-title-band" aria-labelledby="history-page-title">
        <div className="history-title-copy">
          <p className="eyebrow">公開歷史資料</p>
          <h1 id="history-page-title">歷史開獎紀錄</h1>
          <p>
            查詢三款支援遊戲的近期開獎資料。此頁只讀取公開歷史資料端點，
            篩選功能只作用於目前已載入的資料列，不代表完整歷史搜尋或未來開獎判斷。
          </p>
        </div>
        <DrawHistoryStatusPanel state={data.pageState} />
      </section>

      <DrawHistoryControls filter={data.filter} />

      <section
        className="history-results-section"
        aria-labelledby="history-results-title"
      >
        <div className="section-heading history-results-heading">
          <div>
            <p className="eyebrow">近期開獎資料</p>
            <h2 id="history-results-title">近期開獎資料</h2>
          </div>
          <p>
            {data.loadedCountLabel}，{data.filteredCountLabel}。{data.clientFilterLabel}
            ；若需要跨日期區間或指定期別的完整查詢，需等後續 API contract slice。
          </p>
        </div>

        <div className="history-result-summary" aria-label="歷史查詢摘要">
          <span>{data.filter.selectedGameName}</span>
          <span>{data.filter.limitLabel}</span>
          <span>{data.filter.viewModeLabel}</span>
          <span>{data.apiBoundaryLabel}</span>
        </div>

        {rows.length > 0 ? (
          data.filter.viewMode === "compact" ? (
            <DrawHistoryCards rows={rows} />
          ) : (
            <DrawHistoryTable rows={rows} />
          )
        ) : (
          <DrawHistoryStatusPanel state={data.resultState} />
        )}
      </section>

      <section className="api-boundary-panel" aria-label="歷史查詢資料邊界">
        <div>
          <p className="eyebrow">資料範圍</p>
          <h2>此頁只讀取公開歷史開獎資料</h2>
          <p>
            本頁不需要會員登入，也不讀取推薦紀錄、對獎結果、通知、匯入管理、
            管理員或任何寫入端點。關鍵字篩選只在已載入 rows 中進行。
          </p>
          <Link
            className="detail-link"
            href={`/trends?game=${data.filter.gameCode}`}
            aria-label={`開啟${data.filter.selectedGameName}歷史統計趨勢`}
          >
            查看歷史統計趨勢
          </Link>
        </div>
        <ul>
          <li>
            <span>遊戲</span>
            <p>只支援大樂透、威力彩與今彩539。</p>
          </li>
          <li>
            <span>期數</span>
            <p>只支援 10、20、50 筆近期開獎資料。</p>
          </li>
          <li>
            <span>篩選</span>
            <p>目前篩選的是已載入資料，不送出後端搜尋條件。</p>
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
          {data.disclaimer} 歷史開獎紀錄與近期開獎資料只描述已匯入資料；
          彩券開獎具有隨機性，不構成投資報酬承諾。本服務不販售彩券、不代購彩券，
          也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}
