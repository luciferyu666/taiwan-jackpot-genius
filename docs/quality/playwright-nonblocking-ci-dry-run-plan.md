# Playwright Non-blocking CI Dry-run Plan

Status: Proposal only
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define a staged rollout for Playwright E2E in CI without prematurely turning it
into a required gate.

Current status: Stage 1 manual `workflow_dispatch` advisory implemented.
Recommended next status: keep Stage 1 until first GitHub Actions dry-run
evidence, repeated-pass evidence, artifact review, and flake policy exist.

Goal-004 Slice 8 status: first-run evidence is prepared but blocked / not run.
The local repository has no configured Git remote, so Codex cannot safely infer
the GitHub repository target. Stage 2 must remain deferred until a human
operator runs the workflow and records the run URL, result, browser provisioning
status, artifact behavior, and privacy review.

## Stage Summary

| Stage | Mode | Blocking behavior | Status |
| --- | --- | --- | --- |
| Stage 0 | Local explicit command only | Local opt-in blocking when `-IncludeE2E` is requested | Completed baseline |
| Stage 1 | Manual `workflow_dispatch` CI dry run | Non-blocking advisory | Current |
| Stage 2 | Pull request advisory | Allowed failure only if platform behavior is reviewed | Deferred |
| Stage 3 | Pull request blocking gate | Required PR gate | Deferred |
| Stage 4 | Full artifact retention and triage policy | Required gate with retention/owner process | Deferred |

## Stage 0: Local Explicit Command Only

Prerequisites:

- Playwright dependencies are installed locally.
- `npm run test:e2e -w @taiwan-jackpot-genius/web` passes locally.
- `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` remains available.

Risks:

- Local environment may differ from CI.
- Local passes do not prove browser provisioning in GitHub Actions.

Pass/fail behavior:

- Blocking only for the local task when explicitly requested.
- Not part of default `codex-check`.
- Not part of CI.

Rollback plan:

- No CI rollback needed.
- Revert local gate only if a future script change breaks it.

Required evidence:

- Command output.
- Playwright test count.
- Worktree status.

Owner approval:

- Already approved as local opt-in gate in Goal-004 Slice 1.

## Stage 1: Manual Workflow Dispatch Advisory

Prerequisites:

- Browser provisioning decision is reviewed; Slice 7 provisions Google Chrome
  because current Playwright config uses `channel: "chrome"`.
- Workflow permissions remain `contents: read`.
- No production secrets are required.
- Artifact upload is failure-only with 14-day retention.
- Job timeout and runtime budget are accepted.

Risks:

- Browser provisioning may fail independently of app code.
- Advisory job can be misread as release readiness.
- Artifacts can leak DOM text or browser state if upload is enabled without
  privacy review.

Pass/fail behavior:

- Manual only.
- Non-blocking advisory.
- Not required by branch protection.
- Failure creates triage evidence, not an automatic release block.
- The manual workflow may show a failed result if E2E fails; it remains
  advisory because it is not triggered by PR/push and is not required.

Rollback plan:

- Disable or remove the workflow if browser provisioning, runtime, or artifact
  privacy behavior is unacceptable.

Required evidence:

- Workflow run URL.
- Commit hash.
- Node/npm versions.
- Browser provisioning method.
- Playwright test count.
- Artifact upload status.
- Privacy review status.
- Confirmation that no secrets or production payloads were uploaded.

Current evidence status:

- Run URL: not available.
- Result: not run.
- Artifact validation: not run.
- Browser provisioning validation: not run.
- Evidence document:
  `docs/quality/playwright-manual-ci-run-evidence.md`.

Owner approval:

- Completed for Slice 7 as a manual-only workflow. Additional approval is
  required before any PR, push, schedule, deployment, or branch-protection
  change.

## Stage 2: Pull Request Advisory

Prerequisites:

- Stage 1 has repeated passing runs.
- Failure triage process is used at least once.
- Artifact retention and privacy review are accepted.
- Allowed-failure behavior is confirmed for the platform and branch protection.

Risks:

- Advisory failures may be ignored.
- CI runtime may slow pull-request feedback.
- Flakes may create noisy reviews.

Pass/fail behavior:

- Runs on pull requests.
- Advisory / allowed failure only if supported and reviewed.
- Not required by branch protection.

Rollback plan:

- Return trigger to manual-only.
- Disable artifact upload if privacy review fails.

Required evidence:

- Repeated pass history.
- Failure triage samples.
- Runtime budget.
- Flake notes.

Owner approval:

- Required before enabling `pull_request` trigger.

## Stage 3: Pull Request Blocking Gate

Prerequisites:

- Stage 2 is stable.
- Flake policy is approved.
- Runtime budget is accepted.
- Owner agrees to branch-protection impact.
- Security/privacy review confirms artifacts are safe.

Risks:

- Blocks unrelated backend/docs changes.
- Browser or API provisioning failures can block merges.
- Required status checks need operational ownership.

Pass/fail behavior:

- Failing Playwright run blocks pull requests.
- Disabling tests requires documented approval.

Rollback plan:

- Remove required status check.
- Return to Stage 2 advisory mode.

Required evidence:

- Repeated pass history.
- Mean/maximum runtime.
- Flake rate.
- Triage owner.
- Artifact retention confirmation.

Owner approval:

- Required from repo owner before branch-protection change.

## Stage 4: Full Artifact Retention And Triage Policy

Prerequisites:

- Stage 3 is stable.
- Artifact retention is implemented.
- Triage owner and SLA exist.
- Release evidence links CI runs and sanitized artifacts.

Risks:

- Artifact sprawl.
- Sensitive data exposure if authenticated/member flows are added later.
- Long retention can expand privacy and storage risk.

Pass/fail behavior:

- Blocking PR gate plus release evidence capture.
- Failure artifacts retained according to approved policy.

Rollback plan:

- Reduce artifact retention.
- Disable upload for risky artifact types.
- Return to Stage 3 or Stage 2.

Required evidence:

- Retention settings.
- Privacy review.
- Sample sanitized artifact.
- Triage report.

Owner approval:

- Required before retention changes or authenticated/member E2E artifacts.

## Recommendation

Keep the project at Stage 1 after this slice. The next implementation work is
to run the workflow manually in GitHub Actions and record the run URL, result,
artifact behavior, runtime, and any browser-provisioning issues before
considering Stage 2.
