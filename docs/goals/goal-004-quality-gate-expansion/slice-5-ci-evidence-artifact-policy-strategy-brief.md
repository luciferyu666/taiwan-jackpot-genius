# Goal-004 Slice 5 Strategy Brief: CI Evidence And Playwright Artifact Policy

Status: Active strategy brief
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Define the CI evidence capture policy and Playwright artifact policy that Taiwan
Jackpot Genius must follow before enabling Playwright E2E in GitHub Actions.

This slice is CI and quality-evidence planning. It does not enable production
deployment, unattended automation, product runtime behavior, backend routes,
frontend features, migrations, dependencies, or external tools.

## Goal Prompt

Goal:

- Establish documented evidence and artifact rules for future CI runs,
  especially Playwright traces, screenshots, HTML reports, logs, and artifact
  retention.

Non-goals:

- Do not add product UI, frontend feature work, backend routes, migrations,
  dependencies, production automation, unattended Codex automation, production
  workflow changes, external tools, external skills, or breaking dependency
  fixes.
- Do not enable E2E in CI in this slice.
- Do not change default `.\scripts\codex-check.ps1 -SkipInstall` behavior.

Scope:

- Goal-004 strategy docs.
- Quality policy docs.
- Playwright current-config assessment.
- Plan Compliance Evidence Template fields.
- Verification evidence.
- Project state, WBS, and memory synchronization.
- `.gitignore` only if generated Playwright artifact directories are not
  already ignored.

Forbidden scope:

- `.github/workflows/*` changes.
- `apps/web/playwright.config.ts` behavior changes unless a low-risk correction
  is explicitly required by the assessment.
- Product runtime code.
- Frontend UI or API consumption changes.
- Backend API, schema, service, repository, or migration changes.
- Dependency changes.
- Production deployment or production configuration.
- External tool or skill installation/execution.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/quality/playwright-gate-readiness-plan.md`
- `apps/web/playwright.config.ts`
- `.github/workflows/ci.yml`
- `.gitignore`

Required skills:

- `tjg-goal-mode`
- `tjg-release-check`

Acceptance criteria:

- CI evidence capture policy exists.
- Playwright artifact policy exists.
- Current Playwright config assessment exists.
- CI readiness proposal exists or is explicitly deferred.
- Plan Compliance Evidence Template includes concise artifact/evidence fields.
- Verification evidence records Slice 5 scope, validation, and residual risks.
- Project state, WBS, and memory reflect that CI E2E remains deferred.
- No runtime/product/backend/migration/dependency/automation/production workflow
  changes are made.

## Allowed Files

- `docs/goals/goal-004-quality-gate-expansion/slice-5-ci-evidence-artifact-policy-strategy-brief.md`
- `docs/quality/ci-evidence-capture-policy.md`
- `docs/quality/playwright-artifact-policy.md`
- `docs/quality/playwright-current-config-assessment.md`
- `docs/quality/playwright-ci-readiness-proposal.md`
- `docs/quality/plan-compliance-evidence-template.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/verification/goal-004-quality-gate-expansion.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`
- `.gitignore` only for generated Playwright artifact directories if needed.

## Forbidden Files

- `.github/workflows/*`
- `apps/web/app/**`
- `apps/web/src/**`
- `apps/api/**`
- `packages/shared/**`
- `apps/api/alembic/**`
- `package.json`
- `package-lock.json`
- `.env*`
- production configuration files

## CI Evidence Policy

Future CI runs should capture enough evidence to reproduce and audit quality
decisions without exposing secrets or personal data.

Required evidence classes are:

- `git diff --check` output
- test logs
- pytest summary
- coverage summary
- Alembic dry-run logs
- Bandit output
- Python dependency scan output
- npm audit summary
- frontend lint, typecheck, and build logs
- shared TypeScript typecheck logs
- dependency scan output
- security scan output
- `codex-check` summary

Future Playwright CI evidence, when explicitly enabled, may include:

- Playwright report
- trace on failure only
- screenshot on failure only
- video only if a later slice approves it

Evidence must not include secrets, member data, raw official lottery data dumps,
`.env`, browser cookies, session storage, production tokens, or authenticated
production sessions.

## Playwright Artifact Policy

Current local policy:

- local E2E artifacts are generated artifacts and must remain ignored by git.
- screenshots are generated only on failure.
- traces are retained only on failure.
- video is currently disabled / deferred.
- HTML report upload is deferred until CI E2E is enabled explicitly.

Future CI policy:

- Upload Playwright artifacts only after CI E2E is explicitly approved.
- Upload failure artifacts only by default.
- Keep artifact retention short for routine CI failures.
- Require privacy review before uploading any browser stateful artifact.

## Artifact Retention Policy

Recommended retention:

- passing routine logs: 7 days
- failure logs and failure Playwright artifacts: 14 days
- release-candidate evidence: 30 days
- security or incident evidence: decide case by case, with sanitized storage

Retention must be implemented in CI only after the CI E2E job is approved.

## Privacy / Secret-Safety Policy

Artifacts must not contain:

- secrets, tokens, credentials, private keys, or `.env` content
- full member emails or PII
- browser cookies
- browser session storage or local storage
- production API tokens
- production database data
- raw official lottery source dumps

If a failure artifact could contain sensitive data, do not upload it. Record the
reason in verification evidence and preserve a local sanitized summary instead.

## codex-check Relationship

Current state remains unchanged:

- `.\scripts\codex-check.ps1 -SkipInstall` is the default local gate.
- `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` is the local opt-in
  blocking Playwright gate.
- Slice 5 does not change either behavior.

## CI Readiness Policy

CI E2E must remain deferred until a future slice explicitly approves:

- browser provisioning strategy
- artifact upload implementation
- artifact retention values
- failure triage workflow
- runtime budget
- repeated-pass / flake policy
- privacy review for uploaded browser artifacts

## Validation Commands

Run:

```powershell
git diff --check
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

If a command cannot run, record the reason in verification evidence.

## Stop Conditions

Stop and revise the plan if:

- CI E2E requires a dependency, browser install, secret, or production
  configuration change in this slice.
- a generated artifact contains secrets, cookies, session storage, member data,
  raw official lottery data, or production tokens.
- Playwright config changes would alter local runtime behavior.
- default `codex-check` behavior would change.
- `.github/workflows/*` changes become necessary.
- any production deployment, automation, or external tool execution is required.

## Human Approval Gates

Human approval is required before:

- enabling Playwright in CI
- uploading CI artifacts
- changing CI permissions
- changing artifact retention in GitHub Actions
- changing default local quality gates
- adding dependencies
- adding external tools or skills
- storing or uploading browser stateful artifacts

## Rollback Notes

This slice is documentation-first. Rollback is limited to reverting the added or
updated documentation and memory/state references. No runtime rollback, database
rollback, dependency rollback, or CI workflow rollback should be required because
none are changed in this slice.

## Verification Evidence Plan

Update `docs/verification/goal-004-quality-gate-expansion.md` with:

- files changed
- Playwright current-config assessment result
- `.gitignore` status
- CI E2E status
- commands run and results
- residual risks
- Rubric Judge verdict
- confirmation that no runtime/product/backend/migration/dependency/automation
  or production workflow changed
