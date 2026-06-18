import type {
  DashboardStateViewModel,
  FrequencyBarViewModel,
} from "@/src/lib/dashboard-data";

import { HistoricalNumberBadge } from "./HistoricalNumberBadge";
import { StatWindowLabel } from "./StatWindowLabel";

export function FrequencyRanking({
  description,
  id,
  items,
  state,
  title,
  windowLabel,
}: {
  readonly description: string;
  readonly id: string;
  readonly items: readonly FrequencyBarViewModel[];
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
          <span className="trend-visual-kicker">出現次數與出現率</span>
          <h3 id={id}>{title}</h3>
        </div>
        <StatWindowLabel label={windowLabel} />
      </div>
      <p className="trend-visual-description">{description}</p>

      {items.length > 0 ? (
        <ol className="frequency-ranking-list" aria-label={`${title}列表`}>
          {items.map((item, index) => (
            <li key={item.number}>
              <div className="frequency-ranking-number">
                <span className="frequency-rank-index">第 {index + 1} 名</span>
                <HistoricalNumberBadge number={item.number} />
              </div>
              <div className="frequency-ranking-meter" aria-hidden="true">
                <span style={{ width: `${boundedPercent(item.widthPercent)}%` }} />
              </div>
              <dl className="frequency-ranking-metrics">
                <div>
                  <dt>出現次數</dt>
                  <dd>{item.hitCount.toLocaleString("zh-TW")} 次</dd>
                </div>
                <div>
                  <dt>出現率</dt>
                  <dd>{item.hitRatePercent}%</dd>
                </div>
              </dl>
            </li>
          ))}
        </ol>
      ) : (
        <p className={`trend-data-state state-${state.status}`}>{state.message}</p>
      )}
    </section>
  );
}

function boundedPercent(value: number) {
  return Math.min(Math.max(value, 0), 100);
}
