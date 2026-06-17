# Official Import and Backtesting Security Review

Date: 2026-06-17

## Scope

Reviewed the first executable automation slice for:

- local official lottery CSV normalization
- optional local DB persistence through the existing draw repository
- walk-forward recommendation backtesting
- uniform-random baseline comparison
- local CLI wrappers

## Data Sources

- Taiwan Lottery official history result download page.
- Government open data dataset 72921 metadata.

The data.gov.tw CSV resource could not be directly fetched in this environment because the request was rejected. No remote downloader is enabled.

## Controls

- Local-file import only.
- No unattended remote scraping.
- No scheduled sync.
- No production database writes.
- Raw official dumps remain uncommitted.
- Small synthetic fixture only for tests.
- Row-level rejected-row reporting is required.
- Duplicate `gameCode + drawNo` rows are rejected instead of silently dropped.
- Lottery game rules validate all imported numbers.
- Backtesting uses walk-forward windows and records training draw numbers.
- Backtesting always includes a `uniform-random` baseline.
- Backtesting uses deterministic non-cryptographic randomness only for reproducible baseline metrics; it is not used for authentication, tokens, secrets, or security decisions.

## Residual Risks

- Official CSV/XLSX formats may vary by year or file type.
- Remote source access and rate limits are not yet reviewed.
- There is no import job table, checksum, row-level audit table, or admin approval UI yet.
- Backtesting output is a local baseline only, not a full model registry or production ML system.
- Current rule-based strategy must not be represented as predictive certainty or expected financial return.

## Required Follow-Up Before Production Automation

- Review source terms for automated access.
- Add source checksum and file provenance capture.
- Add import job schema and status lifecycle.
- Add full row-level audit log.
- Add retry, backoff, alerting, and rollback plan.
- Add admin review UI before persist.
- Add model version registry and persisted backtest runs.
