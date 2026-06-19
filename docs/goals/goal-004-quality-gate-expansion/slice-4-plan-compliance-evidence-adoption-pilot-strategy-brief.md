# Goal-004 Slice 4 Strategy Brief: Plan Compliance Evidence Adoption Pilot

Status: Active strategy brief
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Run a small Plan Compliance Evidence Adoption Pilot against recent completed
slices to validate that the new evidence template is usable, complete, and not
overly bureaucratic.

This is a docs / governance pilot. It does not change runtime behavior, product
UI, backend routes, API schemas, migrations, dependencies, `codex-check`
default behavior, CI/default gates, automation, external tools, external skills,
or production workflow.

## Non-Goals

- Do not add product UI.
- Do not add frontend feature work.
- Do not add backend routes.
- Do not add migrations.
- Do not add dependencies.
- Do not enable automation or unattended runners.
- Do not execute external tools or external skill scripts.
- Do not modify production workflow or deployment configuration.
- Do not write production databases.
- Do not change default `codex-check` behavior.
- Do not add CI integration.
- Do not implement automated Plan Compliance scoring.
- Do not add confirmation-only commits.

## Allowed Files

- `docs/goals/goal-004-quality-gate-expansion/slice-4-plan-compliance-evidence-adoption-pilot-strategy-brief.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/quality/plan-compliance-pilot/README.md`
- `docs/quality/plan-compliance-pilot/goal-003-slice-9.md`
- `docs/quality/plan-compliance-pilot/goal-004-slice-1.md`
- `docs/quality/plan-compliance-pilot/goal-004-slice-3.md`
- `docs/quality/plan-compliance-pilot/findings.md`
- `docs/quality/agent-plan-compliance-gate.md`
- `docs/verification/goal-004-quality-gate-expansion.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`

## Forbidden Files

- `apps/**`
- `packages/**`
- `ml/**`
- `data/**`
- `infra/**`
- `scripts/**`
- `.github/**`
- dependency manifests or lockfiles
- Alembic migrations
- production configuration
- `.env*` secrets or local environment files

## Evidence Pilot Policy

Apply `docs/quality/plan-compliance-evidence-template.md` manually to selected
recent slices. Use only documented evidence from verification files, project
state, memory, and Git history. Missing evidence must be marked as missing or
`Needs Review`; do not invent test results or claim undocumented verification.

## Scope Selection Policy

Pilot the template against three recent completed slices with different shapes:

- Goal-003 Slice 9: frontend SEO / metadata / sitemap / accessibility readiness.
- Goal-004 Slice 1: local opt-in Playwright / E2E quality gate readiness.
- Goal-004 Slice 3: docs-only Plan Compliance Evidence Template / Rubric Judge
  integration.

This gives coverage over frontend route readiness, quality-gate script
readiness, and docs-only governance.

## Rubric Judge Pilot Policy

Use the pilot files to check whether Rubric Judge can review:

- claimed tests and checks,
- forbidden-scope status,
- claim-without-verification risk,
- over-engineering and unrelated diffs,
- residual risks and deferred work.

The pilot verdict is advisory governance evidence, not automated scoring.

## Bad-Plan Escalation Pilot Policy

If pilot evidence reveals missing Strategy Brief, missing required tests,
missing verification, forbidden scope, or plan/repo conflict, mark the slice as
`Needs Review`, `Blocked`, or `Escalate` rather than `Pass`.

## Minimal Diff / Over-Engineering Review Policy

For each selected slice, record whether unrelated files, dependencies,
one-off abstractions, deferred goals, or formatting/comment churn appear in the
evidence. Do not implement automated diff scoring.

## Validation Commands

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

If the full project check cannot run, record the reason in
`docs/verification/goal-004-quality-gate-expansion.md`.

## Stop Conditions

Stop and produce a Plan Conflict Report if:

- the pilot needs runtime, frontend, backend, migration, dependency, CI,
  production, automation, or external tool changes,
- source evidence for selected slices is unavailable,
- validation contradicts a completion claim,
- or the pilot becomes confirmation-only bureaucracy without findings.

## Human Approval Gates

Explicit human approval is required before:

- changing runtime code,
- changing product UI,
- changing backend API or database schema,
- changing CI/default gate behavior,
- adding dependencies,
- enabling automation or loop runners,
- installing or executing external tools or skills,
- touching production workflow, production config, production DB, secrets, or
  member data.

## Rollback Notes

This slice is docs-only. Rollback is removing or reverting the Slice 4 strategy
brief, pilot folder, findings, Plan Compliance Gate adoption note,
verification evidence, state, WBS, and memory entries.

## Verification Evidence Plan

Record in `docs/verification/goal-004-quality-gate-expansion.md`:

- pilot files created,
- selected slices and verdicts,
- findings summary,
- `git diff --check` result,
- `.\scripts\codex-check.ps1 -SkipInstall` result or documented skip reason,
- Rubric Judge verdict,
- residual risks,
- confirmation that no runtime/product/backend/migration/dependency/automation/
  production workflow/external tool behavior changed.
