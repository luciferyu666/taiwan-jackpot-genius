import type { Metadata } from "next";

import Link from "next/link";

import { TrendExplorerControls } from "@/src/components/trends/TrendExplorerControls";
import { TrendExplorerSections } from "@/src/components/trends/TrendExplorerSections";
import { TrendExplorerStatusPanel } from "@/src/components/trends/TrendExplorerStatusPanel";
import {
  type TrendExplorerSearchParams,
  loadTrendExplorerPageData,
} from "@/src/lib/trend-explorer-data";

import { SiteHeader } from "../components/site-header";

export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: "統計趨勢 | Taiwan Jackpot Genius",
  description:
    "Taiwan Jackpot Genius 統計趨勢頁，整理台灣彩券歷史資料的頻率、遺漏期數與高低頻觀察；統計僅供參考，不保證中獎。",
};

export default async function TrendsPage({
  searchParams,
}: {
  readonly searchParams?: Promise<TrendExplorerSearchParams>;
}) {
  const query = searchParams ? await searchParams : {};
  const data = await loadTrendExplorerPageData(query);

  return (
    <main className="shell trend-explorer-page">
      <SiteHeader />

      <section className="history-title-band trend-title-band" aria-labelledby="trend-page-title">
        <div className="history-title-copy">
          <p className="eyebrow">公開歷史統計</p>
          <h1 id="trend-page-title">歷史統計趨勢</h1>
          <p>
            比較三款支援遊戲的歷史頻率統計、遺漏期數觀察、歷史高頻號與歷史低頻號。
            本頁只讀取公開統計端點，所有內容只描述已匯入歷史資料，不代表未來開獎判斷。
          </p>
        </div>
        <TrendExplorerStatusPanel state={data.pageState} />
      </section>

      <TrendExplorerControls filter={data.filter} />

      <section
        className="history-results-section trend-results-section"
        aria-labelledby="trend-results-title"
      >
        <div className="section-heading history-results-heading">
          <div>
            <p className="eyebrow">歷史統計資料</p>
            <h2 id="trend-results-title">歷史頻率統計與遺漏期數觀察</h2>
          </div>
          <p>
            目前使用 {data.filter.limitLabel}、{data.filter.topLabel} 的公開統計資料。
            統計視窗、排行筆數與檢視模式皆由 allowlist URL 參數控制。
          </p>
        </div>

        <div className="trend-result-summary" aria-label="趨勢查詢摘要">
          <span>{data.filter.selectedGameName}</span>
          <span>{data.filter.limitLabel}</span>
          <span>{data.filter.topLabel}</span>
          <span>{data.filter.viewModeLabel}</span>
          <span>{data.apiBoundaryLabel}</span>
        </div>

        <TrendExplorerSections
          trend={data.trend}
          viewMode={data.filter.viewMode}
        />
      </section>

      <section className="api-boundary-panel" aria-label="歷史統計資料邊界">
        <div>
          <p className="eyebrow">資料範圍</p>
          <h2>此頁只讀取公開統計資料</h2>
          <p>
            本頁不需要會員登入，也不讀取推薦紀錄、對獎結果、通知、匯入管理、
            管理員或任何寫入端點。日期區間、跨遊戲合併分析與圖表資料 API 保留到後續 slice。
          </p>
          <Link
            className="detail-link"
            href={`/history?game=${data.filter.gameCode}`}
            aria-label={`開啟${data.filter.selectedGameName}歷史開獎查詢`}
          >
            查看歷史開獎
          </Link>
        </div>
        <ul>
          <li>
            <span>遊戲</span>
            <p>只支援大樂透、威力彩與今彩539。</p>
          </li>
          <li>
            <span>統計視窗</span>
            <p>只支援 30、60、100 期，並傳給公開 stats endpoint 的 limit。</p>
          </li>
          <li>
            <span>排行筆數</span>
            <p>只支援 Top 6、Top 8、Top 10，並傳給公開 stats endpoint 的 top。</p>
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
          {data.disclaimer} 歷史頻率統計、遺漏期數觀察、歷史高頻號與歷史低頻號
          只描述已匯入資料；彩券開獎具有隨機性，不構成投資報酬承諾。本服務不販售彩券、
          不代購彩券，也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}
