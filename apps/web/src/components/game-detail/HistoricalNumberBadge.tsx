import type { NumberRankViewModel } from "@/src/lib/dashboard-data";

import { StatWindowLabel } from "./StatWindowLabel";

type HistoricalNumberBadgeVariant = "main" | "special" | "cold";

export function HistoricalNumberBadge({
  number,
  variant = "main",
}: {
  readonly number: number;
  readonly variant?: HistoricalNumberBadgeVariant;
}) {
  const formattedNumber = formatLotteryNumber(number);
  const classNames = [
    "historical-number-badge",
    variant === "special" ? "historical-number-badge-special" : "",
    variant === "cold" ? "historical-number-badge-cold" : "",
  ]
    .filter(Boolean)
    .join(" ");

  return (
    <span className={classNames} aria-label={`號碼 ${formattedNumber}`}>
      {formattedNumber}
    </span>
  );
}

export function HistoricalNumberBadgeList({
  description,
  id,
  rank,
  title,
  variant = "main",
  windowLabel,
}: {
  readonly description: string;
  readonly id: string;
  readonly rank: NumberRankViewModel;
  readonly title: string;
  readonly variant?: HistoricalNumberBadgeVariant;
  readonly windowLabel: string;
}) {
  return (
    <section
      className={`trend-visual-card state-${rank.status}`}
      aria-labelledby={id}
    >
      <div className="trend-visual-card-heading">
        <div>
          <span className="trend-visual-kicker">歷史排行</span>
          <h3 id={id}>{title}</h3>
        </div>
        <StatWindowLabel label={windowLabel} />
      </div>
      <p className="trend-visual-description">{description}</p>

      {rank.numbers.length > 0 ? (
        <ol className="historical-badge-list" aria-label={`${title}列表`}>
          {rank.numbers.map((number, index) => (
            <li key={number}>
              <span className="historical-number-rank-label">第 {index + 1} 名</span>
              <HistoricalNumberBadge number={number} variant={variant} />
            </li>
          ))}
        </ol>
      ) : (
        <p className={`trend-data-state state-${rank.status}`}>{rank.message}</p>
      )}
    </section>
  );
}

function formatLotteryNumber(number: number) {
  return number.toString().padStart(2, "0");
}
