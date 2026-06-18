# Task Memory: Official Import and Backtesting Baseline

Date: 2026-06-17

## Implemented

- Added local official CSV importer for Taiwan Lottery-style draw history files.
- Added ROC date conversion and game mapping for 大樂透, 威力彩, 今彩 539.
- Added official draw format v1 and Unicode/full-width cleanup in `phase-1-official-format-normalization.md`.
- Added rejected-row reporting for invalid rows and duplicate `gameCode + drawNo`.
- Added optional local persistence through the existing draw repository.
- Added Goal-001 local import job persistence, source checksum capture, row-level accepted/rejected audit rows, and CLI quality summary.
- Added walk-forward backtesting domain with a `uniform-random` baseline.
- Added import and backtest CLI wrappers.
- Added source registry, import pipeline docs, backtesting discipline docs, security review, and verification evidence.

## Boundaries

- Remote official download is not enabled.
- Scheduled sync is not enabled.
- No production DB automation is enabled.
- No model registry or admin import UI exists yet.
- Missing-period, future-date, and yearly completeness checks are still deferred; the current quality report only lists them in `deferredChecks`.
- Backtesting output must not be used as winning-probability or investment-return copy.

## Next Useful Work

- Add official XLSX parser.
- Add missing-period, future-date, and yearly completeness reports.
- Add admin data import dry-run/review/persist UI.
- Persist backtest runs and model versions.
- Add multi-seed and multi-game backtest summaries.
