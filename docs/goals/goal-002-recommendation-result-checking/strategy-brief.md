# Goal-002 Strategy Brief: Recommendation Result Checking

Status: Active immediate mainline
Last updated: 2026-06-18
Sources:

- `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b`
- `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`

## Mission

Make Goal-002 the only immediate engineering mainline and advance it from the existing result-checking domain baseline toward a verified, owner-scoped recommendation result-checking vertical slice.

The current repo already has:

- deterministic result-checking domain service;
- prize-tier matching for 大樂透, 威力彩, and 今彩 539;
- main hit and special/second-area hit counting;
- validation for game mismatch and invalid selections;
- targeted result-checking tests.

Therefore the next implementation work must not recreate the baseline. It should use the existing domain service as the starting point and proceed through documented rules, TDD gaps, persistence/API assessment, and owner-boundary validation.

## Non-Goals

- Do not start Goal-003.
- Do not start Goal-004.
- Do not build member result-checking UI.
- Do not add notifications.
- Do not write to production databases.
- Do not enable remote official download or scheduled import.
- Do not enable Codex automation, unattended runners, or external action providers.
- Do not modify recommendation generation strategy.
- Do not introduce an ML ranker.
- Do not add payout guarantee, redemption, tax, legal-policy, or official-affiliation behavior.

## Context

- Goal-001 is accepted only as a local auditable vertical slice, not production official sync.
- Current task routing says Goal-002 is the immediate line; Goal-001 hardening is parallel backlog, and frontend / member / ML / automation work starts later.
- Existing Goal-002 contract: `docs/goals/goal-002-recommendation-result-checking-domain-service.md`.
- Existing domain doc: `docs/domain-result-checking.md`.
- Existing tests: `apps/api/tests/test_result_checking.py`.
- Existing implementation: `apps/api/src/tjg_api/domain/result_checking.py`.
- Goal-002 confirmation page (1) narrows the current engineering action to
  domain-rule coverage, pure domain service shape, schema assessment, verification
  evidence, and state/memory sync. It still excludes API, member UI,
  notifications, automation, remote official download, scheduled import, and
  production database writes.

## Constraints

- Use existing game rules and validation; do not hard-code new UI-only lottery rules.
- Preserve the non-guarantee boundary: result checking is historical matching, not prediction.
- Keep user/member privacy boundaries intact.
- Public API changes require API docs, shared contract updates when relevant, and tests.
- Schema changes require Alembic migration, migration dry-run, and rollback/deferred-risk notes.

## Allowed Files

Planning and rules:

- `docs/goals/goal-002-recommendation-result-checking/`
- `docs/domain/result-checking-rules.md`
- `docs/domain-result-checking.md`
- `docs/04-api-contract.md`
- `docs/03-data-model.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

Implementation, when the Goal-002 implementation pass starts:

- `apps/api/src/tjg_api/domain/result_checking.py`
- `apps/api/src/tjg_api/db/`
- `apps/api/src/tjg_api/persistence/`
- `apps/api/src/tjg_api/main.py`
- `apps/api/alembic/versions/`
- `apps/api/tests/test_result_checking.py`
- `apps/api/tests/test_auth_recommendations.py`
- `packages/shared/` if public response contract changes.

## Forbidden Files And Scope

- No production `.env` or secrets.
- No raw official source dumps.
- No production database access.
- No deployment, CI secret, or external integration changes.
- No frontend member UI unless a later Goal Contract explicitly adds it.
- No notification, email, SMS, or external write behavior.
- No automation setup or scheduler.

## Tactical Phases

1. Confirm rules and scope:
   - Maintain `docs/domain/result-checking-rules.md`.
   - Mark unconfirmed official or promotional rules as out of scope or needs confirmation.
2. Strengthen tests if gaps exist:
   - invalid range;
   - duplicate numbers;
   - cross-game rejection;
   - number-order invariance;
   - no-prize cases.
3. Assess persistence:
   - check whether planned `recommendation_results` can store game code, recommendation id, draw id, main hits, special/second-area hit, prize tier, checked timestamp, source, and audit context.
4. Implement only the approved next vertical slice:
   - pure domain refinements if needed;
   - or owner-scoped persistence/API if the active Goal Contract confirms that scope.
5. Verify and record:
   - targeted pytest;
   - full `codex-check`;
   - migration status;
   - verification evidence;
   - Project State / Memory / WBS updates.

## Validation Commands

Targeted:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py
```

When API, auth, or persistence changes:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py apps/api/tests/test_auth_recommendations.py
```

Full check:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

If migration changes:

```powershell
.\scripts\migration-dry-run.ps1
```

## Stop Conditions

- Stop if prize-tier rules require interpretation beyond the documented MVP tiers.
- Stop if production member data or production database access is requested.
- Stop if API response shape conflicts with existing frontend/shared contracts without a migration plan.
- Stop if result-checking work requires notifications, member UI, batch jobs, or automation outside the Goal Contract.
- Stop if any copy implies guaranteed winning, predictive certainty, official affiliation, or investment return.

## Human Approval Gates

- Adding notifications.
- Running batch checks over real member records.
- Adding member-facing UI.
- Adding migration beyond recommendation result storage.
- Changing legal, privacy, or responsible-gaming wording.
- Enabling external tools, automation, remote official download, or production writes.

## Strategy Revision Gate

Revise this brief before implementation continues if:

- existing domain behavior differs from the documented rules;
- official source confirmation changes prize-tier assumptions;
- persistence requires a broader schema than planned;
- owner-scoped API tests expose auth or member-data risks;
- the task starts drifting into Goal-003, Goal-004, notifications, ML, automation, or production sync.
