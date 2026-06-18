from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path

from tjg_api.db.session import create_session_factory
from tjg_api.domain.official_import import OfficialDrawImportReport, import_official_draw_csv_text
from tjg_api.persistence.draw_repository import persist_draw_history
from tjg_api.persistence.import_job_repository import record_import_job


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Dry-run or persist a reviewed local official lottery CSV export."
    )
    parser.add_argument("--path", required=True, type=Path)
    parser.add_argument("--source-id", default="taiwanlottery-result-download")
    parser.add_argument("--persist", action="store_true")
    parser.add_argument("--database-url")
    args = parser.parse_args(argv)

    started_at = datetime.now(UTC)
    source_bytes = args.path.read_bytes()
    report = import_official_draw_csv_text(
        source_bytes.decode("utf-8-sig"),
        source_id=args.source_id,
        source_checksum=hashlib.sha256(source_bytes).hexdigest(),
    )
    persisted = False
    import_job_id: str | None = None

    if args.persist or args.database_url:
        session_factory = create_session_factory(args.database_url)
        with session_factory() as session:
            if args.persist:
                persist_draw_history(session, report.accepted_draws)
                persisted = True
            import_job = record_import_job(
                session,
                report,
                mode=("persist" if args.persist else "dry-run"),
                started_at=started_at,
            )
            import_job_id = str(import_job.id)
            session.commit()

    _print_json(_report_to_dict(report, persisted=persisted, import_job_id=import_job_id))
    return 0


def _report_to_dict(
    report: OfficialDrawImportReport,
    *,
    persisted: bool,
    import_job_id: str | None,
) -> dict[str, object]:
    return {
        "sourceId": report.source_id,
        "formatVersion": report.format_version,
        "sourceChecksum": report.source_checksum,
        "totalRows": report.total_rows,
        "acceptedCount": report.accepted_count,
        "rejectedCount": report.rejected_count,
        "persisted": persisted,
        "importJobRecorded": import_job_id is not None,
        "importJobId": import_job_id,
        "qualityReport": {
            "totalRows": report.quality_report.total_rows,
            "acceptedRows": report.quality_report.accepted_rows,
            "rejectedRows": report.quality_report.rejected_rows,
            "duplicateRows": report.quality_report.duplicate_rows,
            "deferredChecks": list(report.quality_report.deferred_checks),
        },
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
