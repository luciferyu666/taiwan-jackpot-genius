# Verification Evidence: Official Format Normalization

Date: 2026-06-17
Status: Local verification

## Scope

This verification covers the WBS-03.02 official draw source format and cleaning increment:

- `taiwan-lottery-official-draws-v1` runtime format definition
- official draw format documentation
- CSV delimiter-space handling
- UTF-8 BOM and whitespace cleanup
- Unicode NFKC cleanup for full-width digits and punctuation
- draw number wrapper cleanup
- ROC/Gregorian date normalization with `民國` prefix support
- accepted-but-ignored official sales/prize metadata
- rejected-row behavior remains explicit

## Traceability

| Field | Value |
| --- | --- |
| Source commit before this slice | `ee9f984` |
| Branch | `main` |
| CI run URL | Not available; local-only verification |
| Worktree status during verification | Dirty with WBS-03.02 official format normalization changes |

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
| `docs/data/official-draw-format-v1.md` | `7E9AE28AB1E74B06BA4CD99D56347B33327F0EC7359C0DBC09C75C7B5F10C1D3` |

## Commands Run

| Command | Result |
| --- | --- |
| `.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py -q` | Passed; 5 official import tests |
| `.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_backtesting.py -q` | Passed; 7 targeted import/backtesting tests |
| `.\scripts\import-official-draws.ps1 -Path apps\api\tests\fixtures\official-lottery-sample.csv` | Passed; 3 accepted rows, 1 rejected row, `persisted=false` |
| `.\scripts\run-backtest.ps1 -GameCode lotto649` | Passed; returned `uniform-random` baseline and `trainingDrawNos` |
| `.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests` | Passed |
| `.\.venv\Scripts\python -m mypy apps/api/src` | Passed |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; 68 backend tests, 86% total coverage, Alembic dry-run passed |

## Validation Notes

- Red phase initially failed because `OFFICIAL_DRAW_FORMAT` did not exist.
- After adding format definition, the full-width/metadata test exposed CSV parsing behavior where spaces after delimiters prevented quoted numeric fields from being parsed correctly.
- Green phase added `skipinitialspace=True` and Unicode NFKC cleanup.

## Security / Data Governance Notes

- No remote official download was added.
- No scheduled sync was added.
- No production database write path was added.
- No raw official source dump was committed.
- Sales and prize metadata are accepted but ignored by current draw-history import.

## Residual Risk

- XLSX parsing is not implemented.
- Import job persistence, row-level audit logs, and source checksums are not implemented.
- Missing-period, future-date, and yearly completeness quality reports remain pending.
- Source terms and remote download reliability still require a dedicated automation review before scheduled sync.
