from __future__ import annotations

from datetime import UTC, datetime
from typing import Literal

from sqlalchemy.orm import Session

from tjg_api.db.models import ImportJobModel, ImportJobRowModel
from tjg_api.domain.official_import import OfficialDrawImportReport

ImportJobMode = Literal["dry-run", "persist"]
ImportJobStatus = Literal["completed", "failed"]


def record_import_job(
    session: Session,
    report: OfficialDrawImportReport,
    *,
    mode: ImportJobMode,
    status: ImportJobStatus = "completed",
    started_at: datetime | None = None,
    finished_at: datetime | None = None,
) -> ImportJobModel:
    if mode not in {"dry-run", "persist"}:
        raise ValueError(f"Unsupported import job mode: {mode}.")
    if status not in {"completed", "failed"}:
        raise ValueError(f"Unsupported import job status: {status}.")

    completed_at = finished_at or datetime.now(UTC)
    job = ImportJobModel(
        source_id=report.source_id,
        format_version=report.format_version,
        mode=mode,
        source_checksum=report.source_checksum,
        status=status,
        total_rows=report.total_rows,
        accepted_rows=report.accepted_count,
        rejected_rows=report.rejected_count,
        started_at=started_at or completed_at,
        finished_at=completed_at,
        summary=_summary_from_report(report),
    )
    session.add(job)
    session.flush()

    job.rows.extend(
        ImportJobRowModel(
            row_number=row.row_number,
            status="accepted",
            game_code=row.draw.game_code,
            draw_no=row.draw.draw_no,
            reason=None,
        )
        for row in report.accepted_rows
    )
    job.rows.extend(
        ImportJobRowModel(
            row_number=row.row_number,
            status="rejected",
            game_code=row.game_code,
            draw_no=row.draw_no,
            reason=_truncate_reason(row.reason),
        )
        for row in report.rejected_rows
    )
    session.flush()
    return job


def _summary_from_report(report: OfficialDrawImportReport) -> dict[str, object]:
    return {
        "duplicateRows": report.quality_report.duplicate_rows,
        "deferredChecks": list(report.quality_report.deferred_checks),
    }


def _truncate_reason(reason: str) -> str:
    return reason[:512]
