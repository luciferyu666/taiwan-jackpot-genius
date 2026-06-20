# Playwright Manual GitHub Actions Run Checklist

Status: Active checklist
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion
Related workflow: `.github/workflows/playwright-e2e-manual.yml`

Use this checklist for the first real GitHub Actions run of the manual
Playwright E2E workflow.

## Preconditions

- Confirm the target GitHub repository is the official Taiwan Jackpot Genius
  repository.
- Confirm the target branch contains `.github/workflows/playwright-e2e-manual.yml`.
- Confirm the workflow name is `Playwright E2E Manual Dry Run`.
- Confirm the trigger is manual `workflow_dispatch`.
- Confirm there are no `pull_request`, `push`, `schedule`, deployment, or
  production triggers involved.
- Confirm the workflow does not require secrets.
- Confirm no branch-protection or required-check setting is changed.
- Confirm the run is advisory and non-blocking.

## Manual Run Steps

1. Open the target repository on GitHub.
2. Open the `Actions` tab.
3. Select `Playwright E2E Manual Dry Run`.
4. Choose the intended branch.
5. Start `Run workflow`.
6. Wait for the job to finish or fail.
7. Copy the run URL.

If the workflow is not visible, confirm that the branch contains the workflow
file and that GitHub Actions is enabled for the repository.

## Evidence To Record

Record in `docs/quality/playwright-manual-ci-run-evidence.md`:

- workflow name
- workflow file
- trigger type
- run URL
- run date/time
- branch
- commit SHA
- actor
- job result
- duration
- Node/npm setup result
- browser provisioning command and result
- Playwright command and result
- Playwright test count
- artifact upload status
- artifact retention setting
- artifact names, if any
- artifact privacy review result
- final verdict

## Artifact Review

For a failed run, inspect artifact names and contents before sharing links
outside the repo owner context.

Allowed failure artifacts:

- `apps/web/test-results/`
- `apps/web/playwright-report/`

Do not upload or retain artifacts containing:

- `.env` files
- secrets, tokens, credentials, private keys, or API keys
- cookies
- local storage or session storage
- storage state
- full member emails, passwords, or PII
- raw official lottery source dumps
- production payloads
- production database dumps

## Expected Stage 1 Constraints

- Manual only.
- Advisory only.
- Failure-only artifacts.
- 14-day retention for failure artifacts.
- No production access.
- No secrets.
- No deployment.
- No branch-protection impact.
- No PR or push trigger.

## If Codex Cannot Trigger The Run

If the local workspace has no Git remote or no trusted repository target, Codex
must not run `gh workflow run` against an inferred repository. Mark the evidence
status as `Not run` and keep Slice 8 blocked pending human manual run.
