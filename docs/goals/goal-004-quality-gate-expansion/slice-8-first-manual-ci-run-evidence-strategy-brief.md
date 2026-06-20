# Goal-004 Slice 8 Strategy Brief: First Manual GitHub Actions Run Evidence

Status: Prepared / blocked pending human manual run
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion
Related WBS: WBS-14.04, WBS-14.07, WBS-16.02

## Mission

Collect the first real GitHub Actions run evidence for the manual-only
Playwright E2E workflow added in Goal-004 Slice 7:

- `.github/workflows/playwright-e2e-manual.yml`
- workflow name: `Playwright E2E Manual Dry Run`
- trigger: `workflow_dispatch`

This slice validates whether the manual workflow can run in GitHub Actions,
whether Chrome provisioning works on `ubuntu-latest`, whether the Playwright
suite result is captured, and whether failure-only artifact upload behaves as
documented.

## Current Execution Boundary

The local repository has no configured Git remote. GitHub CLI is available and
authenticated, but there is no repository target that Codex can safely infer
from this workspace.

Therefore, Codex must not fabricate a run URL, result, actor, artifact list, or
browser-provisioning outcome. The first GitHub Actions manual run requires a
human operator to open the correct GitHub repository and run the workflow.

## Non-goals

- Do not change application runtime behavior.
- Do not modify frontend UI.
- Do not modify backend routes or API contracts.
- Do not modify migrations or persistence behavior.
- Do not change dependencies.
- Do not add PR, push, schedule, deployment, or production triggers.
- Do not change branch protection.
- Do not add secrets or production environments.
- Do not enable automation or unattended loop runners.
- Do not install external skills or run external skill scripts.
- Do not mark Slice 8 as passed without a real GitHub Actions run URL and
  recorded result.

## Allowed Scope

- Create a manual GitHub Actions run checklist.
- Create a first-run evidence document with explicit `Not run` status if the
  workflow cannot be executed from the local workspace.
- Update quality governance documents to point to the checklist and evidence.
- Update Goal-004 verification, project state, WBS, and memory with the blocked
  status.
- Run local validation commands to prove this docs-only slice did not regress
  local gates.

## Forbidden Scope

- Editing `.github/workflows/playwright-e2e-manual.yml` unless a local static
  defect is discovered.
- Running a GitHub Actions workflow against an inferred or guessed repository.
- Uploading local artifacts to GitHub manually.
- Connecting secrets, tokens, production DBs, production URLs, member data, or
  authenticated browser state.
- Promoting Playwright to PR/push/default CI or branch protection.

## Evidence Plan

Create:

- `docs/quality/playwright-manual-github-actions-run-checklist.md`
- `docs/quality/playwright-manual-ci-run-evidence.md`

If the workflow is not run:

- set workflow result to `Not run`
- set run URL to `Not available`
- explain the local blocker
- keep artifact validation and CI browser provisioning as `Not run`
- mark Slice 8 as blocked / pending human manual GitHub Actions run

If a human operator later runs the workflow, update the evidence document with:

- run URL
- run date/time
- branch and commit SHA
- actor
- result
- duration
- Node/npm versions visible in the job
- Chrome / Playwright browser provisioning result
- Playwright test count
- artifact upload status
- artifact privacy review result
- final verdict

## Validation Plan

Run locally:

```powershell
git diff --check
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

These commands validate the local repo state only. They do not replace the first
manual GitHub Actions run evidence.

## Stop Conditions

Stop and mark blocked if:

- the GitHub repository target cannot be determined from configured remotes
- the workflow cannot be started manually by the operator
- GitHub Actions requests secrets, production credentials, deployment approval,
  or production environment access
- artifacts appear to contain secrets, cookies, storage state, member data, raw
  official source dumps, or production payloads
- the workflow run uses a branch or commit that does not contain the Slice 7
  manual workflow

## Human Approval Gates

Human approval is required before:

- triggering the first workflow run in GitHub Actions
- changing workflow triggers
- changing branch protection
- changing artifact retention or passing-run artifact upload
- enabling authenticated/member E2E
- using production URLs, secrets, or deployment environments

## Strategy Self-Review Criteria

Slice 8 can be accepted as evidence-complete only when a real GitHub Actions run
URL and result are recorded. Until then, this slice is prepared but blocked,
and Stage 2 PR advisory planning must remain deferred.
