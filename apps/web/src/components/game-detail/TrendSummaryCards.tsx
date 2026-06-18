import type { DashboardStateViewModel } from "@/src/lib/dashboard-data";

import { StatWindowLabel } from "./StatWindowLabel";

export function TrendSummaryCards({
  dateRangeLabel,
  drawCountLabel,
  latestDrawLabel,
  state,
  windowLabel,
}: {
  readonly dateRangeLabel: string;
  readonly drawCountLabel: string;
  readonly latestDrawLabel: string;
  readonly state: DashboardStateViewModel;
  readonly windowLabel: string;
}) {
  const cards = [
    {
      detail: "公開統計端點使用的歷史視窗。",
      label: "資料視窗",
      value: <StatWindowLabel label={windowLabel} />,
    },
    {
      detail: "目前已匯入且納入統計的期數。",
      label: "統計期數",
      value: drawCountLabel,
    },
    {
      detail: "統計端點回傳的最新歷史期別與日期。",
      label: "最新期別",
      value: latestDrawLabel,
    },
    {
      detail: "此統計視窗涵蓋的歷史日期範圍。",
      label: "日期範圍",
      value: dateRangeLabel,
    },
  ] as const;

  return (
    <dl
      className={`trend-summary-card-grid state-${state.status}`}
      aria-label="歷史統計資料摘要"
    >
      {cards.map((card) => (
        <div className="trend-summary-card" key={card.label}>
          <dt>{card.label}</dt>
          <dd className="trend-summary-value">{card.value}</dd>
          <dd className="trend-summary-detail">{card.detail}</dd>
        </div>
      ))}
    </dl>
  );
}
