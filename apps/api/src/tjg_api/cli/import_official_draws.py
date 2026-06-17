from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from tjg_api.db.session import create_session_factory
from tjg_api.domain.official_import import OfficialDrawImportReport, import_official_draw_csv_text
from tjg_api.persistence.draw_repository import persist_draw_history


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Dry-run or persist a reviewed local official lottery CSV export."
    )
    parser.add_argument("--path", required=True, type=Path)
    parser.add_argument("--source-id", default="taiwanlottery-result-download")
    parser.add_argument("--persist", action="store_true")
    parser.add_argument("--database-url")
    args = parser.parse_args(argv)

    report = import_official_draw_csv_text(
        args.path.read_text(encoding="utf-8-sig"),
        source_id=args.source_id,
    )
    persisted = False

    if args.persist:
        session_factory = create_session_factory(args.database_url)
        with session_factory() as session:
            persist_draw_history(session, report.accepted_draws)
            session.commit()
        persisted = True

    _print_json(_report_to_dict(report, persisted=persisted))
    return 0


def _report_to_dict(report: OfficialDrawImportReport, *, persisted: bool) -> dict[str, object]:
    return {
        "sourceId": report.source_id,
        "acceptedCount": report.accepted_count,
        "rejectedCount": report.rejected_count,
        "persisted": persisted,
        "acceptedDraws": [
            {
                "gameCode": draw.game_code,
                "drawNo": draw.draw_no,
                "drawDate": draw.draw_date.isoformat(),
                "mainNumbers": list(draw.main_numbers),
                "specialNumbers": (
                    None if draw.special_numbers is None else list(draw.special_numbers)
                ),
                "source": draw.source,
            }
            for draw in report.accepted_draws
        ],
        "rejectedRows": [
            {
                "rowNumber": row.row_number,
                "gameCode": row.game_code,
                "drawNo": row.draw_no,
                "reason": row.reason,
            }
            for row in report.rejected_rows
        ],
    }


def _print_json(payload: dict[str, object]) -> None:
    output = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    buffer = getattr(sys.stdout, "buffer", None)
    if buffer is not None:
        buffer.write(output.encode("utf-8"))
        return
    sys.stdout.write(output)


if __name__ == "__main__":
    raise SystemExit(main())
