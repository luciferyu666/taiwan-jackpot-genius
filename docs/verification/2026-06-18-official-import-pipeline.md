# Verification Evidence: Goal-001 Official Data Import Pipeline

Date: 2026-06-18
Status: Local verification

## Scope

This verification covers the Goal-001 local official data import pipeline slice:

- import report format version, source checksum, row counts, accepted row numbers, and quality summary
- raw-file SHA-256 checksum capture through the CLI
- `import_jobs` and `import_job_rows` persistence
- local dry-run and persist mode metadata
- CLI JSON summary for local official CSV dry-runs
- Alembic revision `20260618_0003_import_jobs`

## Traceability

| Field | Value |
| --- | --- |
| Source commit before this slice | `49f7042` |
| Branch | `main` |
| CI run URL | Not available; local-only verification |
| Worktree status during verification | Dirty with Goal-001 implementation changes |

## Runtime Versions

| Runtime | Version |
| --- | --- |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |

## Dependency / Format Hashes

| File | SHA-256 |
| --- | --- |
| `package-lock.json` | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |
| `docs/data/official-draw-format-v1.md` | `196651704DAA39F22E6CDC66A7EB106A1DC15FB679B41E2AB6626ADE95CF6249` |

## Commands Run

| Command | Result |
| --- | --- |
| `.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_persistence.py` | Passed; 12 targeted import/persistence tests |
| `.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests` | Passed |
| `.\.venv\Scripts\python -m mypy apps/api/src` | Passed; 22 source files |
| `.\scripts\import-official-draws.ps1 -Path apps\api\tests\fixtures\official-lottery-sample.csv` | Passed; 3 accepted rows, 1 rejected row, `persisted=false`, `importJobRecorded=false` |
| `.\scripts\import-official-draws.ps1 -Path apps\api\tests\fixtures\official-lottery-sample.csv -DatabaseUrl <local sqlite smoke url>` | Passed; 3 accepted rows, 1 rejected row, `importJobRecorded=true`, import job id returned |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; lint, frontend lint, mypy, TypeScript type check, 71 Python tests, 88% total coverage, Alembic dry-run through `20260618_0003_import_jobs`, Bandit, pip-audit, and node audit gate |

## Validation Notes

- Red phase first failed because `ImportJobModel` and `ImportJobRowModel` did not exist.
- The existing `accepted_draws` API was preserved as a property after adding accepted-row audit metadata.
- The first ad hoc sqlite smoke command used the wrong environment-variable order and created no schema for the CLI URL; the corrected command passed.

## Security / Data Governance Notes

- No remote official download was added.
- No scheduled sync was added.
- No production database write path was added.
- No raw official source dump was committed.
- `import_job_rows` stores row number, status, game code, draw number, and reason only; it does not store raw row payloads.
- Quality report explicitly lists future-date policy, missing-period continuity, and yearly completeness as deferred checks.

## Residual Risk

- XLSX parsing is not implemented.
- Missing-period, future-date, and yearly completeness checks are not implemented.
- Admin import review UI is not implemented.
- Remote official download and scheduled sync require source terms, rate limit, retry, checksum, rollback, and failure-notification review.
- npm audit still reports 2 moderate Next/PostCSS advisories; the current project dependency gate does not fail on these advisories, but they remain a pre-production review item.
