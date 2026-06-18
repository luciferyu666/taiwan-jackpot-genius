# Goal-002 Slice 3 Strategy Brief: Recommendation Results Persistence Vertical Slice

Status: Active slice strategy
Last updated: 2026-06-18
Source: `C:\Users\vince\.codex\attachments\d1911089-c6fa-472d-ad1f-96b4463e1cc1\pasted-text.txt`

## Mission

Create a local, testable `recommendation_results` persistence vertical slice that can store output derived from the existing pure-domain result-checking service.

This slice is local/test persistence only. It does not authorize production database writes, public API endpoints, member UI, notifications, automation, external tool execution, or recommendation-generation changes.

## Goal Prompt

Goal:

- Implement Goal-002 Slice 3 as a bounded backend persistence increment for `recommendation_results`.

Non-goals:

- No Goal-003 Frontend Read-only Dashboard.
- No Goal-004 Quality Gate Expansion.
- No member UI.
- No notifications.
- No ML Ranker.
- No remote official data download.
- No scheduled import.
- No Codex automation or unattended runner.
- No production database writes.
- No external tool execution.
- No owner-scoped public API.
- No batch result checking.
- No recommendation generation changes.
- No direct coupling from `ResultCheckingService` to persistence.
- No hard-coded unconfirmed prize-tier rules.

Scope:

- Add a local/test Alembic migration if `docs/domain/recommendation-results-schema-assessment.md` supports it.
- Add an ORM model for `recommendation_results`.
- Add a repository that persists result-checking output without mutating domain objects.
- Add persistence tests under `apps/api/tests/test_recommendation_results_persistence.py`.
- Keep existing domain tests in `apps/api/tests/test_result_checking.py` passing.
- Update Goal-002 verification, Project State, WBS, and Memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal, privacy, or responsible-gaming policy edits: forbidden.
- External tool or skill install: forbidden.
- Public API endpoint: forbidden.
- Frontend UI: forbidden.
- Batch jobs or schedulers: forbidden.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`
- `docs/domain/recommendation-results-schema-assessment.md`
- `docs/domain/result-checking-rules.md`
- `docs/verification/goal-002-result-checking.md`
- `apps/api/src/tjg_api/domain/result_checking.py`
- `apps/api/tests/test_result_checking.py`

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-api-tdd`
- `tjg-lottery-domain`
- `tjg-security-privacy-review`
- `tjg-rubric-judge`

Acceptance criteria:

- This strategy brief exists.
- Migration status is explicit.
- `recommendation_results` persistence path is implemented or explicitly deferred with reason.
- Repository tests pass.
- Existing result-checking tests pass.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passes or the failure is recorded.
- Verification evidence is updated.
- Project State, WBS, and Memory are updated.
- Forbidden scopes remain untouched.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `apps/api/alembic/versions/*`
- `apps/api/src/tjg_api/db/models.py`
- `apps/api/src/tjg_api/persistence/recommendation_results.py`
- `apps/api/src/tjg_api/persistence/__init__.py`
- `apps/api/tests/test_recommendation_results_persistence.py`
- `apps/api/tests/test_result_checking.py`

## Forbidden Files

- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`
- `packages/shared/*`
- `apps/web/*`
- `.env`
- production dumps, raw official source dumps, deployment config, CI secrets, or external tool configuration

## Migration Policy

- The schema assessment supports a local/test migration for `recommendation_results`.
- This slice may add an Alembic revision and ORM model.
- This slice must not apply migrations to production or connect to a production database.
- Migration verification may run against local test SQLite or project migration dry-run tooling only.
- The migration must not add seed data.
- If an existing `recommendation_results` schema is found, do not duplicate it; reuse or adjust with documentation.

## Validation Commands

Targeted:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
```

Full:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

If full verification cannot run, stop and record the reason in `docs/verification/goal-002-result-checking.md`.

## Stop Conditions

- Stop if repository work requires a public API endpoint.
- Stop if owner-scoped auth behavior is required to complete local persistence.
- Stop if real member records, production database access, external notifications, automation, remote official download, scheduled import, or external tool execution is required.
- Stop if prize-tier behavior requires interpretation beyond documented MVP tiers.
- Stop if migration design conflicts with existing migrations and cannot be resolved without broad schema changes.
- Stop if tests indicate `ResultCheckingService` must depend on persistence.

## Human Approval Gates

Explicit approval is required before:

- Applying migrations to production or staging databases.
- Opening a public or owner-scoped result-checking API endpoint.
- Running checks over real member recommendation records.
- Adding member UI, notifications, scheduled jobs, remote downloads, ML Ranker, or automation.
- Changing legal, privacy, responsible-gaming, or recommendation disclaimer text.
- Installing or executing external tools, skills, plugins, scripts, or MCP servers.

## Rollback Notes

- Revert the Alembic revision, ORM model additions, repository file, and tests if persistence must be removed.
- No production data rollback is required because this slice does not write production data.
- If migration verification fails, keep the strategy brief and evidence update, but defer the migration with the failure reason.

## Verification Evidence Plan

Update `docs/verification/goal-002-result-checking.md` with:

- Slice 3 changed files.
- Migration status.
- Repository status.
- Targeted pytest results.
- Full `codex-check` result.
- Coverage summary.
- Residual risks.
- Rubric Judge verdict.
- Schema gaps resolved or deferred.
- Confirmation that API, member UI, notifications, automation, production DB writes, and external tools remain out of scope.

## Strategy Revision Gate

Revise this brief before continuing if:

- The schema assessment proves insufficient for a local/test migration.
- Existing migrations already contain a conflicting `recommendation_results` schema.
- Repository tests require API, member UI, notifications, batch checking, automation, external tools, or production data.
- Verification fails for reasons outside this slice.
