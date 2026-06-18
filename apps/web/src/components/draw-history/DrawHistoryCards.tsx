import type { DrawHistoryRowViewModel } from "@/src/lib/draw-history-data";

import { DrawHistoryNumberSet } from "./DrawHistoryNumberSet";

export function DrawHistoryCards({
  rows,
}: {
  readonly rows: readonly DrawHistoryRowViewModel[];
}) {
  return (
    <div className="history-card-grid" aria-label="歷史開獎紀錄精簡列表">
      {rows.map((draw) => (
        <article className="history-card" key={draw.drawNo}>
          <div className="history-compact-meta">
            <strong>{draw.drawNo}</strong>
            <span>{draw.drawDate}</span>
          </div>
          <div className="latest-number-block">
            <span>主號</span>
            <DrawHistoryNumberSet numbers={draw.mainNumbers} />
          </div>
          {draw.specialNumbers.length > 0 ? (
            <div className="latest-number-block">
              <span>附加號碼</span>
              <DrawHistoryNumberSet numbers={draw.specialNumbers} variant="special" />
            </div>
          ) : null}
          <span className="history-source-label">來源：{draw.source}</span>
        </article>
      ))}
    </div>
  );
}
