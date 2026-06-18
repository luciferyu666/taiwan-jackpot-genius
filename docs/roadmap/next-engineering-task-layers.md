# Next Engineering Task Layers

Status: Active planning guide
Last updated: 2026-06-18
Sources:

- `https://app.notion.com/p/383baa9ca5ec800fa726ca5ee65c803f`
- `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b`

## Purpose

This document turns the latest Notion next-step recommendation into a repo-local engineering task routing guide.

Current premise:

- Goal-001 Official Data Import Pipeline is accepted for a local auditable vertical slice.
- Goal-001 is not accepted as production official sync.
- Implementation commit: `cd266c9 feat(data): add official import job audit pipeline`.
- Acceptance-state commit: `71deee4 docs(state): record goal 001 acceptance status`.
- The only immediate implementation mainline is Goal-002 Recommendation Result Checking Domain Service.
- Do not start Goal-003, Goal-004, member UI, notifications, ML ranker, remote download, scheduled import, automation, or production deployment while Goal-002 remains active.

## Layer 1: Execute Immediately

Only immediate mainline:

- Goal-002 Recommendation Result Checking Domain Service.

Current repo note:

- The pure result-checking domain baseline already exists in `apps/api/src/tjg_api/domain/result_checking.py`.
- Domain tests already exist in `apps/api/tests/test_result_checking.py`.
- Goal-002 should not recreate this baseline. The next work is to formalize strategy/rules and then advance only the approved Goal-002 vertical slice.

Created planning files:

- `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`
- `docs/domain/result-checking-rules.md`

Goal-002 mission:

- Advance recommendation result checking from the existing deterministic domain baseline toward a verified, owner-scoped result-checking vertical slice.

Goal-002 non-goals:

- Do not build member UI.
- Do not build notification flows.
- Do not write to production databases.
- Do not modify the recommendation generator.
- Do not introduce an ML ranker.
- Do not enable unattended automation.
- Do not start remote official data download.

Goal-002 acceptance criteria:

- 大樂透, 威力彩, and 今彩539 can calculate match results.
- Main hit count is calculated.
- Lotto 6/49 special-number hit status is calculated.
- Super Lotto 6/38 second-area hit status is calculated.
- Prize tier is returned according to project-documented rules.
- Illegal recommendation numbers are rejected.
- Duplicate recommendation numbers are rejected.
- Number order does not change the result.
- The behavior is covered by local pytest tests.

Goal-002 suggested issue split:

1. Goal-002 Strategy Brief: maintain `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`.
2. Prize Tier Rule Spec: maintain `docs/domain/result-checking-rules.md` and mark any unconfirmed rule as out of scope or needs confirmation.
3. Result Checking Domain Tests: extend `apps/api/tests/test_result_checking.py` only for uncovered gaps.
4. Result Checking Service: refine the pure domain service only if tests or rule spec expose gaps.
5. Result Checking Persistence Planning: review whether the planned `recommendation_results` schema is enough before adding migration work.
6. Owner-scoped API Planning: open API/member persistence only when the active Goal-002 scope confirms it.
7. Verification Evidence: record targeted pytest, full check status, coverage, migration status, residual risk, WBS update, and memory update.

## Layer 2: Parallel Hardening

These tasks can be prepared in parallel, but should not interrupt Goal-002 unless they are prerequisites.

### Goal-001 Production-Hardening Backlog

- Add or update `docs/data/official-data-import-spec.md`.
- Add or update `docs/data/canonical-draw-schema.md`.
- Document raw source file, staging rows, canonical draw records, and import job audit metadata.
- Design missing-period, future-date, yearly completeness, and suspicious-gap checks.
- Keep these checks in quality reports; do not auto-correct official data.
- Plan `OfficialDrawParser`, `CsvOfficialDrawParser`, and `XlsxOfficialDrawParser` interfaces.
- Keep remote official download and scheduled import as deferred work.

Possible future Goal splits:

- Goal-001A Data Quality Checks.
- Goal-001B Remote Official Download PoC.
- Goal-001C Scheduled Import Review Flow.

### Database And Migration Quality

- Review `import_jobs` and `import_job_rows` indexes.
- Preserve the no-raw-row-payload design with tests.
- Keep row-level reason useful for debugging without storing unnecessary raw source data.
- Split import job tests, draw persistence tests, and audit trail tests when the file grows.
- Add migration upgrade/downgrade dry-run policy before production migration planning.

### Security And Agent Boundary

- Keep Goal-001 and Goal-002 free of external automation.
- Do not enable production DB writes, remote official download, schedules, or external action providers.
- Add a result-checking security checklist covering oversized payloads, invalid game codes, duplicate numbers, cross-game checking, future data leakage, and repeated result overwrites.
- Update `tjg-lottery-domain` later with result-checking and prize-tier guidance if the workflow repeats.

### Quality Gate Preparation

- Consider adding Goal-001 import tests and CLI smoke to a future Quality Gate Expansion.
- Reserve a future Goal-002 gate for `apps/api/tests/test_result_checking.py`, prize-tier tests, cross-game validation tests, and invalid-number rejection tests.
- Keep existing npm moderate Next/PostCSS advisories on the pre-production review list.

## Layer 3: Start Later

These tasks should wait until Goal-002 is stable or a separate Goal Contract is approved.

- Goal-003 Frontend Read-only Dashboard.
- Goal-004 Quality Gate Expansion.
- Remote official download.
- Monthly scheduled official import.
- Member result-checking UI.
- Notifications.
- ML ranker.
- Unattended automations.
- Production deployment or production database writes.

## Do Not Do In The Current Cycle

- Do not create more confirmation-only commits for Goal Contracts unless there is new implementation or governance state to record.
- Do not expand Goal-001 into production sync.
- Do not start remote official download.
- Do not start member-system expansion before result-checking domain behavior is stable.
- Do not introduce ML ranker work before import, result checking, and backtesting are stable.
- Do not enable unattended automation without a separate safety-reviewed Goal Contract.

## Shortest Executable Path

1. Create Goal-002 Strategy Brief.
2. Maintain the result-checking rule spec.
3. Extend failing result-checking tests only for confirmed gaps.
4. Implement the approved Goal-002 increment.
5. Run targeted pytest.
6. Run `.\scripts\codex-check.ps1 -SkipInstall`.
7. Record verification evidence, Rubric Judge result, Project State update, and memory update.

Target MVP progression:

```text
Goal-001 data import
-> Goal-002 result checking
-> Goal-003 read-only frontend display
-> Goal-004 quality gate expansion
```
