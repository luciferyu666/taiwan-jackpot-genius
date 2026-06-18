import type { DrawHistoryRowViewModel } from "@/src/lib/draw-history-data";

import { DrawHistoryNumberSet } from "./DrawHistoryNumberSet";

export function DrawHistoryTable({
  rows,
}: {
  readonly rows: readonly DrawHistoryRowViewModel[];
}) {
  return (
    <div className="history-table-wrap" aria-label="歷史開獎紀錄詳細表格">
      <table className="draw-history-table">
        <thead>
          <tr>
            <th scope="col">期別</th>
            <th scope="col">日期</th>
            <th scope="col">主號</th>
            <th scope="col">附加號碼</th>
            <th scope="col">來源</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((draw) => (
            <tr key={draw.drawNo}>
              <th scope="row">{draw.drawNo}</th>
              <td>{draw.drawDate}</td>
              <td>
                <DrawHistoryNumberSet numbers={draw.mainNumbers} />
              </td>
              <td>
                {draw.specialNumbers.length > 0 ? (
                  <DrawHistoryNumberSet
                    numbers={draw.specialNumbers}
                    variant="special"
                  />
                ) : (
                  <span className="muted-table-text">無</span>
                )}
              </td>
              <td>{draw.source}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
