# Roadmap

Status: Active summary
Canonical baseline: `docs/roadmap/tjg-engineering-development-blueprint.md`
Owning ADR: `docs/adr/ADR-Plan-001-tjg-engineering-development-blueprint.md`

This file is the concise roadmap summary. The accepted Engineering Roadmap / WBS schedule baseline is `TJG Engineering Development Blueprint v0.1`.

## Phase 0: Product and Data Validation

- Confirm supported games: 威力彩, 大樂透, 今彩 539.
- Define database schema and migration plan.
- Import official historical data into an initial database.
- Build data validation rules and import test report.
- Draft terms, privacy policy, age notice, and responsible gaming disclaimer.

## Phase 1: Core Query and Charts

- `/history` historical draw search.
- `/games/:code` game detail pages.
- Frequency analysis for hot and cold numbers.
- Gap analysis chart.
- Combination distribution analysis for odd/even, high/low, and sum ranges.

## Phase 2: Recommendation Engine

- Uniform random baseline.
- Rule-based scoring v0.
- Multi-strategy recommendation: trend, balanced, high coverage.
- Explanation JSON for every recommended combination.
- Saved recommendation records in member dashboard.

## Phase 3: Member and Security

- Email and OAuth-ready authentication.
- Recommendation record CRUD.
- User data export and account deletion.
- Rate limiting and abuse prevention.
- Audit log for admin operations.

## Phase 4: Backtesting and Model Versioning

- Walk-forward backtest.
- Model version management.
- Random baseline versus AI strategy comparison.
- Statistical significance report.
- Strategy ranking dashboard.

## Phase 5: v1.0 Launch

- Mobile UX polish.
- SEO-ready game intro and analysis pages.
- Error and uptime monitoring.
- Privacy and security checklist.
- Beta testing and user feedback.

## MVP Acceptance Criteria

| Area | Acceptance condition |
| --- | --- |
| Data | Historical data import accuracy is at least 99.9%. |
| Query | Search works by game, draw number, and date. |
| Charts | At least five statistical charts are usable. |
| Recommendation | Each game can generate 1-10 combinations. |
| Explanation | Every recommendation has human-readable reasoning. |
| Member | Users can save and view recommendation records. |
| Result checking | System can calculate main-number and special-number hits. |
| Backtesting | Random, hot-number, balanced, and AI composite strategies are supported. |
| Security | Password hashing, rate limiting, and basic OWASP checks exist. |
| Compliance | Privacy policy, terms, age notice, and responsible gaming reminders exist. |
| UX | Mobile recommendation flow can be completed within three main steps. |
