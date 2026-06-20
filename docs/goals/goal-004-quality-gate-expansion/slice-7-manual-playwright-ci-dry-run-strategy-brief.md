# Goal-004 Slice 7 Strategy Brief: Manual Playwright CI Dry-run

Status: Active strategy brief
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Add a manual-only GitHub Actions workflow for Playwright E2E dry runs. The
workflow is advisory and must not run on pull requests, pushes, deployments, or
production events by default.

This slice adds Stage 1 manual `workflow_dispatch` CI dry-run capability. It
does not enable PR blocking, push-triggered E2E, production deployment,
production secrets, product runtime changes, backend routes, frontend features,
migrations, or dependencies.

## Goal Prompt

Goal:

- Implement a manual `workflow_dispatch` Playwright E2E dry-run workflow and
  record the governance, artifact, and verification evidence for Stage 1.

Non-goals:

- Do not add product UI, frontend features, backend routes, migrations, runtime
  dependencies, production automation, unattended Codex automation, production
  deployment config, production DB writes, external tools, external skills,
  external skill scripts, or breaking dependency fixes.
- Do not change default `.\scripts\codex-check.ps1 -SkipInstall` behavior.
- Do not add `pull_request`, `push`, or `deployment_status` triggers.
- Do not make Playwright a required PR gate.
- Do not upload secrets, cookies, local storage, session storage, `.env`,
  member data, raw official lottery files, production payloads, or tokens.

Scope:

- Slice 7 strategy brief.
- `.github/workflows/playwright-e2e-manual.yml`.
- Existing Goal-004 quality docs and artifact policy docs.
- Plan Compliance Evidence Template fields, if needed.
- Verification evidence, project state, WBS, and memory synchronization.

Forbidden scope:

- Existing `.github/workflows/ci.yml` changes.
- Any `pull_request`, `push`, deployment, scheduled, or production trigger.
- Branch protection configuration.
- `apps/web/**` runtime, Playwright config, E2E spec, or UI changes.
- `apps/api/**`.
- `packages/**`.
- `scripts/**`.
- `package.json`, `package-lock.json`, or dependency changes.
- `.env*` or production configuration.
- External tool, external skill, or external script execution.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/quality/playwright-github-actions-proposal.md`
- `docs/quality/playwright-nonblocking-ci-dry-run-plan.md`
- `docs/quality/ci-evidence-capture-policy.md`
- `docs/quality/playwright-artifact-policy.md`
- `docs/quality/playwright-current-config-assessment.md`
- `apps/web/playwright.config.ts`
- `.github/workflows/ci.yml`

Required skills:

- `tjg-goal-mode`
- `tjg-release-check`
- `tjg-security-privacy-review`
- `tjg-rubric-judge`

Acceptance criteria:

- Slice 7 strategy brief exists.
- Manual workflow exists at `.github/workflows/playwright-e2e-manual.yml`.
- Workflow trigger is only `workflow_dispatch`.
- Workflow uses `permissions: contents: read`.
- Workflow runs `npm run test:e2e -w @taiwan-jackpot-genius/web`.
- Workflow provisions Chrome for the current `channel: "chrome"` Playwright
  config.
- Workflow uploads only failure artifacts with 14-day retention.
- Workflow does not deploy, use secrets, require production env vars, or touch
  production systems.
- Docs, verification, WBS, project state, and memory record Stage 1 status and
  deferred work.
- Local validation commands pass or failures are documented.

Verification:

```powershell
git diff --check
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

Static workflow validation:

- Review YAML by inspection against the task constraints.
- Do not install external GitHub Actions linters.
- If no repo-local workflow linter exists, record that no static workflow
  linter was available.

Rubric:

- Primary: `docs/agent/rubrics/docs-quality-rubric.md`
- Secondary: `docs/agent/rubrics/security-review-rubric.md`
- Decision: Pass only if workflow triggers, permissions, artifact paths,
  retention, and no-secrets/no-production boundaries are explicit.

Iteration policy:

- Keep changes tightly scoped to CI dry-run workflow and documentation.
- Do not solve browser flakiness, dependency advisory remediation, or PR
  required-gate promotion in this slice.
- Stop and revise if any production secret, production endpoint, dependency, or
  branch-protection change becomes necessary.

## Manual `workflow_dispatch` Policy

The workflow must define only:

```yaml
on:
  workflow_dispatch:
```

It must not define `pull_request`, `push`, `schedule`, `deployment_status`, or
other automatic triggers.

## Advisory-only CI Policy

This workflow is advisory because:

- it is started manually
- it is not part of `.github/workflows/ci.yml`
- it is not required by branch protection
- it is not attached to pull requests by default

The job should still report real failures. A red manual dry-run is useful
triage evidence, but it is not a required PR gate.

## Artifact Upload Policy

Upload only failure artifacts:

- `apps/web/test-results/`
- `apps/web/playwright-report/` if a future reporter creates it

Use retention `14` days. Use `if-no-files-found: ignore`.

Do not upload:

- `.env`
- secrets or tokens
- browser cookies
- local storage, session storage, or storage state
- member PII
- raw official lottery source dumps
- production payloads
- production database dumps

## Browser Provisioning Policy

The current Playwright config uses `channel: "chrome"`. The manual workflow
must provision Google Chrome for that channel instead of assuming bundled
Chromium is enough.

Use the workspace Playwright dependency through npm workspace execution rather
than downloading an unpinned global Playwright package.

## Worker / Stability Policy

The workflow relies on existing Playwright config:

- `workers: 1`
- `fullyParallel: false`
- `trace: "retain-on-failure"`
- `screenshot: "only-on-failure"`

Do not add retries in this slice.

## Secret-safety Policy

The workflow must not reference `${{ secrets.* }}` or production environment
variables. It uses local CI environment values only:

- `CI=true`
- `E2E_PORT=13001`
- `NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:18080`

## Stop Conditions

Stop if:

- a PR, push, deployment, schedule, or production trigger is required
- a production secret or production endpoint is required
- a dependency change is required
- artifact upload would include sensitive browser state or member data
- Playwright config or application runtime would need changes
- branch protection changes are needed

## Human Approval Gates

Human approval is required before:

- adding PR, push, schedule, or deployment triggers
- making Playwright required by branch protection
- changing artifact retention
- uploading passing-run artifacts
- enabling video
- testing authenticated member flows in CI
- adding secrets or production endpoints
- changing browser strategy from Chrome channel to bundled Chromium

## Rollback Notes

Rollback is removing `.github/workflows/playwright-e2e-manual.yml` and reverting
the related docs/state/memory updates. No runtime rollback, database rollback,
dependency rollback, or production workflow rollback should be required.

## Verification Evidence Plan

Update `docs/verification/goal-004-quality-gate-expansion.md` with:

- workflow path
- trigger policy
- artifact upload policy
- retention days
- whether GitHub Actions was actually run
- local validation commands and results
- static workflow validation status
- residual risks
- Rubric Judge verdict
- confirmation that no runtime, product UI, backend route, migration,
  dependency, production workflow, external tool, or external skill behavior
  changed
