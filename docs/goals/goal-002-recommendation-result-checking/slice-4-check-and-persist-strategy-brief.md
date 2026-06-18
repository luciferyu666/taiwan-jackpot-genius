# Goal-002 Slice 4 Strategy Brief: Local Check-And-Persist Orchestration

Status: Active slice strategy
Last updated: 2026-06-18
Source: `C:\Users\vince\.codex\attachments\35e40e2d-fccc-4b63-952c-5358695ca23a\pasted-text.txt`

## Mission

Create a backend-local, testable check-and-persist orchestration service that composes the existing pure `ResultCheckingService` with `RecommendationResultsRepository`.

This slice is local/test orchestration only. It does not authorize production database writes, public or owner-scoped API endpoints, member UI, notifications, automation, external tool execution, authentication/RBAC changes, or recommendation-generation changes.

## Goal Prompt

Goal:

- Implement Goal-002 Slice 4 as a bounded backend service-layer increment that computes a result check and persists it through the existing local/test repository.

Non-goals:

- No Goal-003 Frontend Read-only Dashboard.
- No Goal-004 Quality Gate Expansion.
- No public API endpoint.
- No owner-scoped API.
- No member UI.
- No notifications.
- No ML Ranker.
- No batch checking.
- No remote official data download.
- No scheduled import.
- No Codex automation or unattended runner.
- No production database writes.
- No external tool execution.
- No recommendation generation changes.
- No direct persistence dependency inside `ResultCheckingService`.
- No authentication or RBAC logic.
- No frontend code.

Scope:

- Add a local orchestration service under `apps/api/src/tjg_api/services/`.
- Add service tests under `apps/api/tests/`.
- Keep existing result-checking and recommendation-result persistence tests passing.
- Update Goal-002 verification, Project State, WBS, and Memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal, privacy, or responsible-gaming policy edits: forbidden.
- External tool or skill install: forbidden.
- Public or owner-scoped HTTP route: forbidden.
- Frontend UI: forbidden.
- Batch jobs or schedulers: forbidden.
- New Alembic migration: forbidden unless this brief is revised and explicitly approved.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`
- `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`
- `docs/domain/result-checking-rules.md`
- `docs/domain/recommendation-results-schema-assessment.md`
- `docs/verification/goal-002-result-checking.md`
- `apps/api/src/tjg_api/domain/result_checking.py`
- `apps/api/src/tjg_api/persistence/recommendation_results.py`
- `apps/api/tests/test_result_checking.py`
- `apps/api/tests/test_recommendation_results_persistence.py`

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-api-tdd`
- `tjg-lottery-domain`
- `tjg-security-privacy-review`
- `tjg-rubric-judge`

Acceptance criteria:

- This strategy brief exists.
- Local orchestration service exists.
- The orchestration service calls `ResultCheckingService` to compute `ResultCheck`.
- The orchestration service calls `RecommendationResultsRepository` to persist the result.
- `ResultCheckingService` remains persistence-independent.
- No API route, member UI, notification, automation, production DB write, external tool, batch job, auth/RBAC, frontend, ML Ranker, or recommendation-generation change is added.
- Targeted and full checks pass or failures are explicitly recorded.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-4-check-and-persist-strategy-brief.md`
- `apps/api/src/tjg_api/services/__init__.py`
- `apps/api/src/tjg_api/services/recommendation_result_checking.py`
- `apps/api/tests/test_recommendation_result_checking_service.py`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/goals/README.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

## Forbidden Files

- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`
- `packages/shared/*`
- `apps/web/*`
- `apps/api/alembic/versions/*`
- `.env`
- production dumps, raw official source dumps, deployment config, CI secrets, or external tool configuration

## Orchestration Policy

- `ResultCheckingService` computes historical match results only.
- `RecommendationResultsRepository` persists result-checking output only.
- The new orchestration service coordinates both components and owns no lottery prize-tier rules.
- The service accepts explicit IDs, game code, recommendation numbers, draw result numbers, draw metadata, and result source.
- The service returns the persisted repository record.
- The service does not infer member ownership, authenticate callers, expose HTTP, run batch jobs, send notifications, or create database sessions from environment variables.

## Validation Commands

Targeted:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
```

Full:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

If full verification cannot run, stop and record the reason in `docs/verification/goal-002-result-checking.md`.

## Stop Conditions

- Stop if orchestration requires a public or owner-scoped API endpoint.
- Stop if orchestration requires authentication, RBAC, member ownership logic, member UI, notifications, batch checking, automation, external tools, remote download, scheduled import, or production DB access.
- Stop if a new migration becomes necessary.
- Stop if tests require changing recommendation generation logic.
- Stop if prize-tier behavior requires interpretation beyond documented MVP tiers.
- Stop if `ResultCheckingService` would need to depend on persistence.

## Human Approval Gates

Explicit approval is required before:

- Adding an HTTP/API endpoint.
- Adding owner-scoped member access checks.
- Applying migrations to production or staging databases.
- Running checks over real member recommendation records.
- Adding member UI, notifications, scheduled jobs, remote downloads, ML Ranker, or automation.
- Changing legal, privacy, responsible-gaming, or recommendation disclaimer text.
- Installing or executing external tools, skills, plugins, scripts, or MCP servers.

## Rollback Notes

- Revert the service file, service package file, tests, and documentation updates if orchestration must be removed.
- No database rollback is required because this slice adds no migration and writes no production data.
- Existing Slice 3 migration/repository should remain intact unless a separate rollback task explicitly targets them.

## Verification Evidence Plan

Update `docs/verification/goal-002-result-checking.md` with:

- Slice 4 changed files.
- Orchestration service status.
- Targeted pytest results.
- Full `codex-check` result.
- Coverage summary.
- Migration status: `No new migration added in Slice 4`.
- Residual risks.
- Rubric Judge verdict.
- Confirmation that API, member UI, notifications, automation, production DB writes, and external tools remain out of scope.

## Strategy Revision Gate

Revise this brief before continuing if:

- The orchestration service needs API, auth/RBAC, member UI, notifications, batch jobs, automation, external tools, or production data.
- Existing repository behavior cannot support local check-and-persist without schema changes.
- Verification fails for reasons outside this slice.
