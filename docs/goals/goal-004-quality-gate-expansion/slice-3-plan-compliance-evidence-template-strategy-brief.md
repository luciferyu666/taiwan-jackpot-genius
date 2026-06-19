# Goal-004 Slice 3 Strategy Brief: Plan Compliance Evidence Template

Status: Active strategy brief
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Create a reusable Plan Compliance Evidence Template and connect it to the
existing Plan Compliance Gate, Minimal Diff / Over-Engineering Gate, Bad Plan
Escalation Policy, Rubric Judge guidance, verification evidence, project state,
WBS, and project memory.

This is a docs / governance slice. It does not change runtime behavior, product
UI, backend routes, API schemas, migrations, dependencies, CI/default gates,
automation, external tools, external skills, or production workflow.

## Non-Goals

- Do not add product UI.
- Do not add frontend feature work.
- Do not add backend routes.
- Do not add migrations.
- Do not add dependencies.
- Do not enable automation, loop runners, external tools, or external skills.
- Do not change production workflow or deployment configuration.
- Do not change default `codex-check` behavior.
- Do not add CI integration.
- Do not implement automated Plan Compliance scoring.
- Do not add confirmation-only commits.

## Allowed Files

- `docs/goals/goal-004-quality-gate-expansion/slice-3-plan-compliance-evidence-template-strategy-brief.md`
- `docs/quality/plan-compliance-evidence-template.md`
- `docs/quality/agent-plan-compliance-gate.md`
- `docs/quality/minimal-diff-and-overengineering-gate.md`
- `docs/quality/bad-plan-escalation-policy.md`
- `docs/agent/rubrics/docs-quality-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/verification/goal-004-quality-gate-expansion.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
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
- `package.json`
- `package-lock.json`
- Python dependency files
- Alembic migrations
- production configuration
- `.env*` secrets or local environment files

## Evidence Template Policy

The Plan Compliance Evidence Template is a reusable Markdown template for
future Goal / Slice completion reports. It must capture identification, scope,
execution order, validation, impact, plan-compliance checks, Rubric Judge
result, bad-plan escalation, residual risks, and final status.

It is not a generated script and is not an automated scoring engine.

## Rubric Judge Integration Policy

Rubric Judge must review Plan Compliance Evidence for completed non-trivial
Goals / Slices. It must not pass work when evidence is missing for claimed
tests, forbidden scope was touched without approval, claims lack verification,
over-engineering occurred without justification, unrelated diffs obscure the
task, or residual risks are omitted.

## Verification Evidence Policy

Goal-004 verification evidence must record Slice 3 deliverables, validation
commands, residual risks, Rubric Judge verdict, and scope confirmation.

## Bad-Plan Escalation Policy

If evidence shows a missing Strategy Brief, missing required tests, missing
verification, forbidden-scope changes, plan/repo conflict, or over-engineering,
the task must become Needs Review, Blocked, Stop, or Escalate rather than Pass.

Confirmation-only recursion remains a stop condition.

## Minimal Diff / Over-Engineering Policy

The evidence template must record whether unrelated files were touched, new
dependencies were added, one-off abstractions were introduced, deferred Goal
work was started, or unrelated formatting/comment churn occurred.

## Validation Commands

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

If the full project check cannot run, record the reason in
`docs/verification/goal-004-quality-gate-expansion.md` and do not claim full
verification.

## Stop Conditions

Stop and produce a Plan Conflict Report if:

- docs-only work requires runtime changes,
- any forbidden file must be changed,
- an external tool, skill, script, connector, or automation is required,
- a dependency, CI/default gate, production config, migration, or product UI
  change becomes necessary,
- validation contradicts completion claims,
- or the plan causes over-engineering.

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

This slice is docs-only. Rollback is removing or reverting the Slice 3 strategy
brief, evidence template, documentation references, verification evidence, state,
WBS, and memory entries.

## Verification Evidence Plan

Record in `docs/verification/goal-004-quality-gate-expansion.md`:

- files created and updated,
- `git diff --check` result,
- `.\scripts\codex-check.ps1 -SkipInstall` result or documented skip reason,
- Rubric Judge verdict,
- residual risks,
- confirmation that no runtime/product/backend/migration/dependency/automation/
  production workflow/external tool behavior changed.
