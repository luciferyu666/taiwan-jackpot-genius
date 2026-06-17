# Task Memory: Official Format Normalization

Date: 2026-06-17
Status: Active

## Scope

This memory covers the WBS-03.02 official draw source format and cleaning increment.

## Implemented

- Added official draw format version `taiwan-lottery-official-draws-v1`.
- Added runtime format definition through `OFFICIAL_DRAW_FORMAT`.
- Documented the format in `docs/data/official-draw-format-v1.md`.
- Updated official source registry with the active format version.
- Strengthened CSV parsing with delimiter-space handling through `skipinitialspace=True`.
- Normalized cells with Unicode NFKC to support full-width digits and punctuation.
- Normalized headers by removing whitespace after NFKC.
- Added support for draw numbers wrapped with `第...期`.
- Added support for dates prefixed with `民國`.
- Kept official sales/prize metadata accepted but ignored for draw-history import.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `official-format-001` | CSV files with spaces after delimiters can break quoted numeric fields unless `csv.DictReader(..., skipinitialspace=True)` is used. | `apps/api/tests/test_official_import.py` |
| `official-format-002` | NFKC normalization is enough for full-width digits and punctuation in headers, draw numbers, dates, and numeric cells without adding custom digit tables. | `apps/api/src/tjg_api/domain/official_import.py` |
| `official-format-003` | Keep sales/prize metadata out of the current draw-history model; accept and ignore it until a later analytics or audit WBS explicitly needs those fields. | `docs/data/official-draw-format-v1.md` |

## Boundaries

- Remote official download is still not enabled.
- Scheduled sync is still not enabled.
- No import job table or row-level audit table exists yet.
- No source checksum capture exists yet.
- No XLSX parser exists yet.
- No missing-period, future-date, or yearly completeness report exists yet.

## Next Useful Work

- WBS-03.03: import job persistence, source checksum capture, and row-level audit rows.
- WBS-03.05 / WBS-03.06: future-date, missing-period, and yearly completeness quality reports.
- WBS-12.02: admin dry-run/review/persist UI.
