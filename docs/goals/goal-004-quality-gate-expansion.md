# Goal-004: Quality Gate Expansion

Status: Ready for execution
Last updated: 2026-06-20
Source: `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`

## Goal Prompt

Goal name:

- Goal-004 Quality Gate Expansion.

Outcome:

- Expand the current quality gate from backend-centric checks into a more traceable MVP delivery gate that covers frontend verification, E2E or browser smoke checks, dependency advisory tracking, verification evidence completeness, and release-readiness residual-risk reporting.

Non-goals:

- Do not lower or remove existing lint, type, test, migration, or security checks.
- Do not auto-fix dependencies with breaking changes.
- Do not add CI secrets, deployment credentials, or production environments.
- Do not enable auto-merge, auto-deploy, or unattended loop runners.
- Do not introduce external SaaS tooling without security and registry review.

Scope:

- Check scripts under `scripts`.
- CI workflow under `.github/workflows` if the change can be verified locally and does not require secrets.
- Frontend test or browser smoke harness only if dependency impact is reviewed.
- Verification evidence docs under `docs/verification`.
- WBS, project state, release docs, and task memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal / privacy / responsible-gaming policy edits: forbidden unless separately approved.
- External tool or skill install: forbidden without source, license, version, telemetry, rollback, and registry review.
- Changing quality gates to ignore failures silently: forbidden.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `docs/verification/README.md`
- `scripts/codex-check.ps1`
- `scripts/verification-evidence.ps1`
- `.github/workflows/ci.yml`
- `docs/security-review-checklist.md`
- `docs/agent/rubrics/`

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-release-check`
- `tjg-security-privacy-review` when dependency, CI, secrets, or external-tool behavior changes.
- `tjg-frontend-design-system` if frontend browser verification is added.

Acceptance criteria:

- Quality gate clearly distinguishes required failures from advisory residual risks.
- Verification evidence captures commit, CI/local status, exact commands, Python/Node versions, dependency hashes, coverage, migration check, security scan, and dependency scan status.
- Frontend changes have an explicit lint/type/build/browser or E2E verification path.
- Dependency advisory policy documents why moderate npm advisories may remain residual risk and when they must block.
- CI and local scripts remain consistent enough that a future PR can reproduce the gate.
- No secret, token, or production credential is required to run the local gate.

Verification plan:

- `.\scripts\codex-check.ps1 -SkipInstall`
- `.\scripts\verification-evidence.ps1 -OutputPath docs\verification\YYYY-MM-DD-quality-gate-expansion.md`
- Focused tests for any modified scripts where practical.
- CI dry review if `.github/workflows/ci.yml` changes.
- Security review notes for dependency or external-tool changes.

Rubric:

- Primary: `docs/agent/rubrics/docs-quality-rubric.md`
- Secondary: `docs/agent/rubrics/security-review-rubric.md`
- Release gate: `tjg-release-check`
- Pass threshold: safety, traceability, and verification score 4 or above; no dimension below 3.

Iteration policy:

- Max iterations: 3 focused quality-gate loops.
- Max runtime: one Codex work session unless the user enables a longer goal.
- Max diff: keep to scripts, CI, verification docs, release docs, WBS, memory, and tests.
- Revise strategy if a new dependency, external service, secret, or CI credential is needed.

Stop conditions:

- Stop if the gate requires production credentials or external write access.
- Stop if dependency remediation requires a breaking change that has not been approved.
- Stop if CI behavior cannot be reproduced or explained locally.
- Stop if quality gate changes would hide, downgrade, or skip failures without documented approval.

Human approval gates:

- Adding new testing or browser automation dependencies.
- Changing CI permissions.
- Introducing secrets or external services.
- Changing dependency vulnerability block thresholds.
- Enabling auto-merge, auto-deploy, or unattended loop execution.

Progress checkpoints:

- Checkpoint 1: Current gate gaps documented.
- Checkpoint 2: Script/CI/evidence updates pass locally.
- Checkpoint 3: Full codex check and release-readiness notes recorded.

Completion evidence:

- Files changed.
- Commands and results.
- Dependency advisory status.
- CI/local parity notes.
- Residual risks and follow-up tasks.

Judge decision:

- Pending until execution.

## Slice Status

| Slice | Status | Scope |
| --- | --- | --- |
| Slice 1 - Frontend E2E gate readiness | Complete | Local opt-in Playwright gate via `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E`; default gate and CI unchanged. |
| Slice 2 - Agent plan compliance and execution deviation gate | Complete | Documentation-only governance extension defining the Slice 2 strategy brief, deviation classes, Plan Compliance Gate, bad-plan escalation, and no-claim-without-verification requirements. |
| Slice 3 - Plan Compliance Evidence Template and Rubric Judge integration | Complete | Documentation-only governance extension defining a reusable evidence template and wiring Plan Compliance, Minimal Diff / Over-Engineering, Bad Plan Escalation, and Rubric Judge guidance to evidence-based completion review. |
| Slice 4 - Plan Compliance Evidence Adoption Pilot | Complete | Documentation-only governance pilot applying the evidence template to Goal-003 Slice 9, Goal-004 Slice 1, and Goal-004 Slice 3; automated scoring, CI/default gate integration, and automation remain deferred. |
| Slice 5 - CI evidence capture and Playwright artifact policy | Complete | Documentation-only quality-governance slice defining CI evidence capture, Playwright artifact handling, current-config assessment, and CI readiness proposal; CI E2E, artifact upload implementation, default gate changes, automation, and production workflow changes remain deferred. |
| Slice 6 - CI Playwright workflow proposal and non-blocking dry-run plan | Complete | Documentation-only CI-readiness planning slice defining a concrete GitHub Actions proposal and staged non-blocking rollout plan; recommended status remains Stage 0 with Stage 1 manual `workflow_dispatch` advisory proposed only. |
| Slice 7 - Manual workflow_dispatch Playwright CI dry-run | Complete | Stage 1 manual GitHub Actions workflow at `.github/workflows/playwright-e2e-manual.yml`; no PR, push, deployment, branch-protection, production, or default local gate changes. |
| Slice 8 - First manual GitHub Actions run evidence | Blocked - pending human run | Strategy brief, manual run checklist, and pending evidence template prepared. First real GitHub Actions run was not executed because the local repository has no Git remote, so Codex cannot safely infer a workflow target. No run URL, CI artifact validation, or CI browser provisioning evidence exists yet. |

Slice 2, Slice 3, Slice 4, Slice 5, and Slice 6 did not change product runtime,
frontend/backend behavior, migrations, CI behavior, dependencies, external
tools, automation, production workflow, or member-data access.

Slice 7 adds only a manual advisory CI workflow. It does not change product
runtime, frontend/backend behavior, migrations, dependencies, production
workflow, branch protection, default `codex-check`, external tools, automation,
or member-data access.

Slice 8 is prepared but not complete. It does not change the workflow or product
behavior. It records that first-run GitHub Actions evidence remains blocked
pending a human-run `workflow_dispatch` execution in the correct repository.
