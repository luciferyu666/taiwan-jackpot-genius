# Goal-004 Slice 6 Strategy Brief: CI Playwright Workflow Proposal

Status: Active strategy brief
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Create a concrete, reviewable GitHub Actions proposal and non-blocking dry-run
plan for Playwright E2E without enabling Playwright as a default or required CI
gate.

This slice is CI-readiness planning. It does not enable production deployment,
unattended automation, product runtime behavior, backend routes, frontend
features, migrations, dependencies, or production workflow changes. It does not
make Playwright a default blocking CI gate.

## Goal Prompt

Goal:

- Define a future Playwright GitHub Actions workflow proposal and staged
  non-blocking rollout plan that can be reviewed before implementation.

Non-goals:

- Do not add product UI, frontend feature work, backend routes, migrations,
  dependencies, production automation, unattended Codex automation, production
  deployment configuration, production DB writes, external tools, external
  skills, external skill scripts, or breaking dependency fixes.
- Do not change default `.\scripts\codex-check.ps1 -SkipInstall` behavior.
- Do not add a real `.github/workflows` Playwright workflow in this slice.
- Do not enable CI E2E as a required blocking gate.
- Do not upload artifacts that contain secrets, cookies, storage state, tokens,
  member data, raw official lottery files, or production payloads.

Scope:

- Goal-004 Slice 6 strategy brief.
- Playwright GitHub Actions proposal document.
- Non-blocking CI dry-run rollout plan.
- Minimal artifact policy alignment.
- Plan Compliance Evidence Template fields, if needed.
- Verification evidence.
- Project state, WBS, and memory synchronization.

Forbidden scope:

- `.github/workflows/*` changes.
- `apps/web/**` runtime, Playwright config, or E2E spec changes.
- `apps/api/**`.
- `packages/**`.
- `scripts/**`.
- `package.json`, `package-lock.json`, or dependency files.
- `.env*` or production configuration.
- Production deployment, production DB writes, active automation, and external
  tool or skill execution.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/quality/ci-evidence-capture-policy.md`
- `docs/quality/playwright-artifact-policy.md`
- `docs/quality/playwright-current-config-assessment.md`
- `docs/quality/playwright-ci-readiness-proposal.md`
- `.github/workflows/ci.yml`
- `apps/web/playwright.config.ts`

Required skills:

- `tjg-goal-mode`
- `tjg-release-check`
- `tjg-rubric-judge`

Acceptance criteria:

- Slice 6 strategy brief exists.
- Playwright GitHub Actions proposal exists as documentation only.
- Non-blocking CI dry-run plan exists with staged rollout and rollback notes.
- Artifact policies remain consistent with failure-only trace/screenshot and
  short retention.
- Plan Compliance Evidence Template captures CI stage and artifact retention
  fields.
- Verification evidence records status, commands, residual risks, and Rubric
  Judge verdict.
- State, WBS, and memory record that CI E2E remains deferred.
- No runtime, product UI, backend, migration, dependency, workflow,
  automation, production, external tool, or external skill behavior changes.

Verification:

```powershell
git diff --check
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

Rubric:

- Primary: `docs/agent/rubrics/docs-quality-rubric.md`
- Secondary: `docs/agent/rubrics/security-review-rubric.md`
- Decision: Pass only if documentation is traceable, non-misleading, and does
  not claim CI E2E implementation.

Iteration policy:

- Keep changes documentation-only and tightly scoped.
- Do not start CI implementation in this slice.
- Revise the plan if the proposal requires secrets, production services,
  dependency changes, or workflow permissions.

Stop conditions:

- Stop if a real `.github/workflows/*` change becomes necessary.
- Stop if browser provisioning requires new dependencies or production
  credentials.
- Stop if artifact upload would include cookies, storage state, tokens, member
  data, raw official lottery dumps, `.env`, or production payloads.
- Stop if default `codex-check`, runtime behavior, Playwright config, or
  product behavior would change.
- Stop if dependency remediation requires `npm audit fix --force`.

Human approval gates:

- Adding or modifying GitHub Actions workflows.
- Making Playwright required for pull requests.
- Enabling artifact upload.
- Setting artifact retention in CI.
- Changing browser provisioning strategy.
- Changing default local gates.
- Adding dependencies or external tools.
- Uploading any browser-stateful artifact.

## CI Workflow Proposal Policy

This slice may document a future workflow outline, including sample YAML, but
must not add or modify `.github/workflows/*`.

The recommended future starting point is Stage 1: manual `workflow_dispatch`,
non-blocking advisory, no branch-protection requirement, and failure-only
artifact upload only after a separate approval.

## Non-blocking Dry-run Policy

Recommended rollout:

- Current status: Stage 0, local explicit command only.
- Next proposal: Stage 1, manual `workflow_dispatch` advisory dry-run.
- Do not move to pull-request advisory or blocking mode without repeated-pass
  evidence, browser provisioning, artifact privacy review, and owner approval.

## Artifact Upload Policy

Artifacts remain local and ignored in this slice. Future CI upload should be
failure-only by default and should use:

- Playwright report: failure-only unless release-candidate evidence is approved.
- Trace: retain/upload only on failure.
- Screenshot: retain/upload only on failure.
- Video: disabled/deferred.
- Retention: 14 days for failure artifacts, 30 days for approved release
  candidate evidence.

## Browser Provisioning Policy

The current config uses `channel: "chrome"`. A future workflow must choose one
of two reviewed options:

1. Install/provision Chrome in CI and keep the current channel.
2. Switch to Playwright bundled Chromium in a separate config change with local
   and CI evidence.

This slice does not choose or implement either option.

## Worker / Stability Policy

Future CI should start with:

- `workers=1`
- `fullyParallel: false`
- no retries until a flake policy is approved, or at most one retry with
  explicit flake labeling
- timeout budget documented at job and test levels
- repeated-pass evidence before required-gate promotion

## Privacy / Secret-Safety Policy

Do not upload or store:

- `.env` or `.env.*`
- secrets, tokens, private keys, credentials, or API keys
- browser cookies, local storage, session storage, or storage state
- production database URLs or dumps
- member PII
- raw official lottery source dumps
- authenticated production browser sessions

## Rollback Notes

This slice is documentation-only. Rollback is reverting the docs/state/memory
changes. No runtime rollback, CI workflow rollback, dependency rollback, or
database rollback should be required.

## Verification Evidence Plan

Update `docs/verification/goal-004-quality-gate-expansion.md` with:

- files changed
- workflow proposal status
- non-blocking dry-run plan status
- `.github/workflows` status
- recommended rollout stage
- artifact retention proposal
- commands run and results
- residual risks
- Rubric Judge verdict
- confirmation that no runtime, product UI, backend route, migration,
  dependency, automation, production workflow, external tool, or external skill
  behavior changed
