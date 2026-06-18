# Goal-002: Recommendation Result Checking Domain Service

Status: Immediate mainline
Last updated: 2026-06-18
Sources:

- `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`
- `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b`
- `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`

Current strategy brief:

- `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`

Current rule spec:

- `docs/domain/result-checking-rules.md`

Current Slice 2 strategy brief:

- `docs/goals/goal-002-recommendation-result-checking/slice-2-persistence-strategy-brief.md`

Current Slice 3 strategy brief:

- `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`

Current Slice 4 strategy brief:

- `docs/goals/goal-002-recommendation-result-checking/slice-4-check-and-persist-strategy-brief.md`

Current Slice 8 strategy brief:

- `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`

Current schema assessment:

- `docs/domain/recommendation-results-schema-assessment.md`

Current API contract and owner-boundary planning:

- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/security/recommendation-result-owner-boundary-test-plan.md`
- `docs/security/auth-rbac-readiness-for-result-checking.md`

Current repo baseline:

- The deterministic result-checking domain service already exists.
- Current implementation: `apps/api/src/tjg_api/domain/result_checking.py`
- Current tests: `apps/api/tests/test_result_checking.py`
- Current verification: `docs/verification/2026-06-17-result-checking-domain.md`
- Goal-002 should not recreate the pure domain baseline. The next implementation pass should advance only the approved Goal-002 increment, such as persistence/API owner boundary, after strategy/rule checks.
- Goal-002 domain-rule test expansion added the explicit `ResultCheckingService` wrapper, `validation_warnings`, 0-hit / 0-1-hit no-prize tests, order-invariance coverage, and out-of-range rejection coverage.
- Goal-002 Slice 1 is accepted as a pure domain result-checking service only. Slice 2 records schema assessment and validation hardening.
- Goal-002 Slice 3 adds local/test `recommendation_results` migration and repository persistence.
- Goal-002 Slice 4 adds local/test check-and-persist orchestration service.
- Goal-002 Slice 5 adds draft-only API contract, owner-boundary test plan, and Auth/RBAC readiness assessment.
- Goal-002 Slice 6 adds local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check`, owner-boundary API tests, Pydantic schemas, shared TypeScript API types, and HTTP/schema mapping.
- Goal-002 Slice 7 adds local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result`, read owner-boundary API tests, and duplicate 409 plus read-after-duplicate coverage. Goal-002 is not fully complete; member UI, notifications, batch checking, automation, auth/RBAC hardening, frontend code, production release, and production DB writes remain deferred.
- Goal-002 Slice 8 hardens local/test API error contract regression tests, adds shared FastAPI validation-error TypeScript contract coverage, updates API docs, and creates the Goal-003 readiness gate at `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`. Slice 8 does not start frontend work or authorize production release.

## Goal Prompt

Goal name:

- Goal-002 Recommendation Result Checking Domain Service.

Outcome:

- Turn the existing deterministic result-checking domain service into a persisted, owner-scoped API vertical slice that lets an authenticated member check a saved recommendation against an official draw while preserving lottery-rule correctness and member privacy.

Non-goals:

- Do not add prize redemption, tax calculation, payout guarantee, or official-affiliation claims.
- Do not add push/email/SMS notifications.
- Do not build the full frontend result-checking UI unless explicitly added.
- Do not change recommendation generation strategy.
- Do not backfill all historical member records unless explicitly approved.

Scope:

- Result-checking domain service and tests under `apps/api/src/tjg_api/domain` and `apps/api/tests`.
- Recommendation result persistence under `apps/api/src/tjg_api/db`, `apps/api/src/tjg_api/persistence`, and `apps/api/alembic`.
- Owner-scoped API endpoint, schema, and shared TypeScript contract if response shape changes.
- API contract docs, security review notes, verification evidence, WBS state, and task memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal / privacy / responsible-gaming policy edits: forbidden unless separately approved.
- External tool or skill install: forbidden.
- Any copy implying guaranteed winning or predictive certainty: forbidden.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `docs/domain-result-checking.md`
- `docs/security/auth-rbac-recommendation-records-review.md`
- `docs/04-api-contract.md`
- `docs/wbs-master-backlog.md`
- Existing recommendation, auth, and result-checking tests.

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-lottery-domain`
- `tjg-api-tdd`
- `tjg-security-privacy-review`

Acceptance criteria:

- Recommendation result records persist game code, recommendation id, draw reference, main hits, special/second-area hits, prize tier, checked timestamp, and model version/audit context where relevant.
- API enforces authenticated own-user boundaries and rejects cross-user access.
- API validates game mismatch, invalid draw references, and invalid recommendation selections.
- Prize-tier mapping remains deterministic for 大樂透, 威力彩, and 今彩 539.
- No response, log, or error leaks passwords, tokens, full emails, or unrelated user data.
- API docs, shared response contract, and tests are updated for any public response shape.

Verification plan:

- Failing tests first for owner boundary, no-prize, prize-tier, invalid game, and missing draw cases.
- `.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py apps/api/tests/test_auth_recommendations.py`
- `.\scripts\codex-check.ps1 -SkipInstall`
- Migration dry-run if schema changes.
- Security residual-risk notes if auth/session behavior is touched.

Rubric:

- Primary: `docs/agent/rubrics/backend-feature-rubric.md`
- Secondary: `docs/agent/rubrics/security-review-rubric.md`
- Domain guard: `docs/agent/rubrics/recommendation-rubric.md` when recommendation-facing behavior changes.
- Pass threshold: domain correctness, access control, tests, and verification score 4 or above; no dimension below 3.

Iteration policy:

- Max iterations: 3 focused implementation loops.
- Max runtime: one Codex work session unless the user enables a longer goal.
- Max diff: keep to result-checking persistence/API/tests/contracts/docs.
- Revise strategy if notification, frontend UI, batch job, or production auth hardening becomes necessary.

Stop conditions:

- Stop if prize rules require policy interpretation beyond documented MVP tiers.
- Stop if production member data or production database access is requested.
- Stop if API shape conflicts with existing frontend contracts without a migration plan.
- Stop if auth boundary assumptions are contradicted by tests.

Human approval gates:

- Adding notifications.
- Running batch checks over real member records.
- Expanding to payout/tax/redemption logic.
- Changing legal, privacy, or responsible-gaming policy text.

Progress checkpoints:

- Checkpoint 1: Red tests for persistence and own-user API boundary.
- Checkpoint 2: Green domain/API implementation with migration dry-run.
- Checkpoint 3: Full codex check, docs, memory, and verification evidence.

Completion evidence:

- Files changed.
- Tests/checks run.
- API contract diff.
- Migration IDs, if any.
- Residual risks and deferred work.

Judge decision:

- Pending until execution.
