# Goal-002 Slice 2 Strategy Brief: Result Checking Persistence Assessment

Status: Active slice strategy
Last updated: 2026-06-18
Source: `C:\Users\vince\.codex\attachments\8c1c99f1-a19a-475d-a929-72d6b0309d41\pasted-text.txt`

## Mission

Continue Goal-002 after the accepted pure-domain result-checking slice by tightening domain validation coverage, recording slice 1 acceptance, and producing a migration-ready assessment for `recommendation_results`.

This slice does not apply a migration. It creates a migration plan only, unless a later explicit approval changes the scope.

## Goal Prompt

Goal:

- Complete Goal-002 Slice 2 as a backend/domain-focused and docs-backed increment.

Non-goals:

- No API endpoint.
- No member integration.
- No notification.
- No production database write.
- No automation or unattended runner.
- No Goal-003 or Goal-004.
- No ML Ranker.
- No remote official download.
- No scheduled import.
- No recommendation generation change.
- No hard-coded unconfirmed prize-tier rule.

Scope:

- `apps/api/tests/test_result_checking.py`
- `apps/api/src/tjg_api/domain/result_checking.py`
- `docs/domain/recommendation-results-schema-assessment.md`
- `docs/goals/goal-002-recommendation-result-checking/`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `.agents/skills/tjg-lottery-domain/SKILL.md`
- `docs/skill-registry.md`

Forbidden scope:

- Production deploys.
- Production database writes.
- Alembic migration application or new migration file.
- Public result-checking API route.
- Shared TypeScript API contract change.
- Member data export.
- External notifications.
- Public publishing.
- Legal, privacy, or responsible-gaming policy edits.
- External tool, skill, plugin, MCP, connector, or script installation.
- Frontend UI work.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `docs/domain/result-checking-rules.md`
- `docs/domain-result-checking.md`
- `docs/03-data-model.md`
- `docs/verification/goal-002-result-checking.md`
- `apps/api/tests/test_result_checking.py`
- `apps/api/src/tjg_api/domain/result_checking.py`

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-lottery-domain`
- `tjg-api-tdd`
- `tjg-security-privacy-review`

Acceptance criteria:

- Slice 1 is recorded as accepted for pure-domain result checking only.
- `docs/domain/recommendation-results-schema-assessment.md` exists and states current schema status, required fields, missing fields, migration need, and proposed migration plan.
- The assessment explicitly states `migration plan only; migration not applied`.
- Result-checking tests cover unsupported game code, duplicate recommendation numbers, duplicate draw numbers, invalid special number, invalid second-area number, cross-game mismatch, order-insensitive matching, and out-of-range rejection.
- `ResultCheckingService` remains pure domain logic with no persistence coupling.
- No public API, frontend, member, notification, automation, remote download, scheduled import, ML Ranker, production write, or external tool behavior is added.

## Allowed Files

- `apps/api/tests/test_result_checking.py`
- `apps/api/src/tjg_api/domain/result_checking.py`
- `docs/domain/recommendation-results-schema-assessment.md`
- `docs/domain/result-checking-rules.md`
- `docs/domain-result-checking.md`
- `docs/goals/goal-002-recommendation-result-checking/`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `.agents/skills/tjg-lottery-domain/SKILL.md`
- `docs/skill-registry.md`

## Forbidden Files

- `apps/api/alembic/versions/*`
- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/db/*`
- `apps/api/src/tjg_api/persistence/*`
- `packages/shared/*`
- `apps/web/*`
- `.env`
- production dumps, raw official source dumps, deployment config, CI secrets, or external tool configuration

## Migration Policy

- This slice may define a proposed schema and migration plan.
- This slice must not add an Alembic revision.
- This slice must not run migrations against any production database.
- If a future implementation applies the migration, it must start from failing persistence tests, include migration dry-run evidence, and re-check owner boundaries before opening an API endpoint.

## Validation Commands

Targeted:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
```

Full:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

If the full check cannot run, stop and record the reason in `docs/verification/goal-002-result-checking.md`.

## Stop Conditions

- Stop if a new Alembic migration becomes necessary to pass the pure domain tests.
- Stop if API, shared TypeScript contract, member persistence, frontend UI, notifications, automation, remote download, scheduled import, production DB access, or external tool execution is required.
- Stop if prize-tier behavior requires interpretation beyond documented MVP tiers.
- Stop if validation hardening would change public API response shape.
- Stop if security/privacy assumptions require member data or production data access.

## Human Approval Gates

- Applying a migration.
- Opening `POST /api/recommendations/{id}/check`.
- Adding repository or DB models for `recommendation_results`.
- Running checks over real member recommendation records.
- Adding notifications, frontend result-checking UI, scheduled jobs, remote downloads, or production writes.
- Changing legal, privacy, responsible-gaming, or recommendation disclaimer text.

## Verification Evidence Plan

Update `docs/verification/goal-002-result-checking.md` with:

- Slice 2 changed files.
- Targeted pytest result.
- Full `codex-check` result.
- Coverage summary.
- Migration status: `migration plan only; migration not applied`.
- Schema gaps resolved or deferred.
- Residual risks.
- Rubric Judge verdict.
- Confirmation that forbidden scopes remained untouched.

## Strategy Revision Gate

Revise this brief before continuing if:

- Edge-case tests require persistence or API changes.
- Existing game-rule validation does not support the documented MVP result-checking rules.
- The schema assessment reveals a need to change recommendation generation, member records, or draw import behavior.
- Verification fails for reasons outside this slice.
