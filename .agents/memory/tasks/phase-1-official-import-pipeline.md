# Task Memory: Goal-001 Official Data Import Pipeline

Date: 2026-06-18
Status: Active local slice

## Scope

This memory covers the first executable Goal-001 implementation for WBS-03.03 / WBS-03.06 / WBS-02.03.

## Implemented

- Extended `OfficialDrawImportReport` with:
  - `format_version`
  - SHA-256 `source_checksum`
  - `total_rows`
  - `accepted_rows` with source row numbers
  - `quality_report`
- Preserved the existing `accepted_draws` property for backward compatibility.
- Added `import_jobs` and `import_job_rows` SQLAlchemy models and Alembic revision `20260618_0003_import_jobs`.
- Added `record_import_job` to persist local dry-run or persist import job metadata.
- Added row-level accepted/rejected audit rows without raw source row payload storage.
- Updated the import CLI so `--database-url` records a dry-run job and `--persist` records a persist job.
- Updated data docs, WBS, project state, and verification evidence.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `official-import-001` | Keep raw official row payloads out of `import_job_rows`; row number, game code, draw number, status, and reason are enough for current audit needs. | `apps/api/src/tjg_api/persistence/import_job_repository.py` |
| `official-import-002` | Preserve `accepted_draws` as a property when adding accepted-row audit metadata so existing draw persistence and API tests do not need broad rewrites. | `apps/api/src/tjg_api/domain/official_import.py` |
| `official-import-003` | Treat future-date, missing-period, and yearly completeness checks as explicit deferred checks until testable official-data policy exists. | `docs/data/official-import-pipeline.md` |

## Boundaries

- Remote official download is still not enabled.
- Scheduled sync is still not enabled.
- Production DB writes are still forbidden.
- XLSX parsing is not implemented.
- Admin import review UI is not implemented.
- Future-date, missing-period, and yearly completeness checks are not implemented; they are listed in `qualityReport.deferredChecks`.

## Next Useful Work

- WBS-03.05 / WBS-03.06: implement missing-period, future-date, and yearly completeness checks with fixtures.
- WBS-12.02: build admin dry-run/review/persist UI using import job records.
- WBS-03.07: evaluate remote official download only after source terms, rate limits, retry, checksum, rollback, and notification review.
