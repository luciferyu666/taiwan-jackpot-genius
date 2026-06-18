import type {
  DashboardStateViewModel,
  MissingPeriodViewModel,
} from "@/src/lib/dashboard-data";

import { HistoricalNumberBadge } from "./HistoricalNumberBadge";
import { StatWindowLabel } from "./StatWindowLabel";

export function GapObservationList({
  description,
  id,
  numbers,
  state,
  title,
  windowLabel,
}: {
  readonly description: string;
  readonly id: string;
  readonly numbers: readonly MissingPeriodViewModel[];
  readonly state: DashboardStateViewModel;
  readonly title: string;
  readonly windowLabel: string;
}) {
  return (
    <section
      className={`trend-visual-card state-${state.status}`}
      aria-labelledby={id}
    >
      <div className="trend-visual-card-heading">
        <div>
          <span className="trend-visual-kicker">遺漏期數</span>
          <h3 id={id}>{title}</h3>
        </div>
        <StatWindowLabel label={windowLabel} />
      </div>
      <p className="trend-visual-description">{description}</p>

      {numbers.length > 0 ? (
        <ol className="gap-observation-list" aria-label={`${title}列表`}>
          {numbers.map((item, index) => (
            <li key={item.number}>
              <div className="gap-observation-number">
                <span className="frequency-rank-index">第 {index + 1} 名</span>
                <HistoricalNumberBadge number={item.number} />
              </div>
              <p>
                <strong>{item.missingPeriods.toLocaleString("zh-TW")}</strong>
                <span>期未出現在此歷史視窗</span>
              </p>
            </li>
          ))}
        </ol>
      ) : (
        <p className={`trend-data-state state-${state.status}`}>{state.message}</p>
      )}
    </section>
  );
}
