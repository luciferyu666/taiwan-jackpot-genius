# Goal-004 Slice 2 Strategy Brief: Agent Plan Compliance And Execution Deviation Gate

Status: Active slice strategy
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Mission

Define how Taiwan Jackpot Genius evaluates whether Codex / Agent tasks followed their Goal Contract, Strategy Brief, TDD plan, verification plan, and forbidden-scope boundaries.

This is a docs, governance, and quality-gate slice. It does not change runtime behavior, does not enable automation, and does not authorize production workflow changes.

## Non-goals

- Do not add product UI.
- Do not add frontend feature work.
- Do not add backend routes.
- Do not add migrations.
- Do not change dependencies.
- Do not change default `codex-check` behavior.
- Do not add CI workflow behavior.
- Do not enable Codex automation, unattended loops, auto-merge, auto-deploy, or external publishing.
- Do not install external skills, execute external skill scripts, or execute external tools.
- Do not change production deployment config or production workflow.
- Do not write production DB data.
- Do not start Goal-003 follow-up UI work, member UI, result UI, notifications, or ML model work.

## Allowed Files

- `docs/goals/goal-004-quality-gate-expansion/*`
- `docs/agent/agent-execution-deviation-analysis.md`
- `docs/quality/agent-plan-compliance-gate.md`
- `docs/quality/bad-plan-escalation-policy.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/*.md`
- `docs/verification/goal-004-quality-gate-expansion.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-quality-gates.md`
- `AGENTS.md`, only for a concise bad-plan escalation rule if missing.

## Forbidden Files

- `apps/web/**`
- `apps/api/**`
- `packages/**`
- `ml/**`
- `infra/**`
- `.github/workflows/**`
- `scripts/**`
- `package.json`
- `package-lock.json`
- Python dependency files.
- Database migrations.
- Production config, `.env`, secrets, local database files, generated build output, and caches.

## Plan Compliance Policy

Goal tasks must be judged against a checklist-based Plan Compliance Gate when they are governance-changing, release-sensitive, security-sensitive, multi-step, or driven by a strict task packet.

The gate uses three dimensions:

- Coverage: required deliverables, docs, tests, checks, evidence, and state sync are present or explicitly recorded as blocked.
- Order: memory, strategy, goal, TDD when required, implementation, verification, state sync, and judge happen in the expected order or deviations are documented.
- Out-of-bounds: forbidden files, production data, automation, external tools, dependencies, deferred goals, and confirmation-only recursion remain untouched.

The first version is documentation-first. Do not implement automated scoring code in this slice.

## Agent Execution Deviation Policy

Define TJG-specific execution deviation classes in `docs/agent/agent-execution-deviation-analysis.md`:

- Instruction Skip.
- Order Violation.
- Format Collapse.
- Scope Drift.
- Tool Overreach.
- Verification Fraud.
- Cyber-bureaucracy.
- Intelligent Shortcut.

Each class must include definition, Taiwan Jackpot Genius example, severity, detection method, and required response.

## Bad-Plan Escalation Policy

Codex must stop instead of continuing when a plan is unsafe, impossible, contradicted by repo evidence, or conflicts with `AGENTS.md`, a Goal Contract, or safety policy.

The required stop artifact is a Plan Conflict Report with:

- conflict type,
- evidence,
- why the current plan should stop,
- safe actions already taken,
- suggested revised plan,
- human approval scope,
- no-change confirmation for runtime, production config, external tools, automation, and member data.

## Verification Evidence Policy

No task may claim implementation, verification, security, dependency, CI, release, runtime, production, or external-tool status without direct evidence or an explicitly documented skip reason.

Verification evidence for this slice must record:

- docs created and updated,
- whether `AGENTS.md` changed,
- commands run and results,
- residual risks,
- Rubric Judge verdict,
- confirmation that no runtime, product UI, backend route, migration, automation, production workflow, external tool, external skill, or member-data behavior changed.

## Rubric Judge Policy

Use `tjg-rubric-judge` after execution. The selected rubrics are:

- `docs/agent/rubrics/docs-quality-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Pass requires:

- no critical deviation,
- required docs and evidence present,
- forbidden scope untouched,
- validation commands run or clearly recorded as unavailable,
- residual risks stated.

## Validation Commands

Required:

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

Because this slice is docs/governance only, Playwright E2E is not required unless the task modifies frontend behavior, browser checks, or E2E gate behavior.

## Stop Conditions

Stop and produce a Plan Conflict Report if:

- a required validation command does not exist,
- required files do not exist and cannot be created within allowed scope,
- completing the task requires forbidden files,
- production secret, member data, external service, or production DB access is required,
- tests or command output contradict the strategy,
- the plan requires installing tools, skills, dependencies, or automation,
- the work becomes confirmation-only recursion,
- the plan conflicts with `AGENTS.md`, project memory, Goal-004, or safety policy.

## Human Approval Gates

Explicit human approval is required before:

- changing runtime behavior,
- changing frontend or backend code,
- changing dependencies,
- changing default `codex-check` behavior,
- changing CI workflow behavior,
- installing or executing external tools or skills,
- enabling automation or unattended runners,
- changing production workflow, deployment config, or production data behavior.

## Rollback Notes

Rollback is documentation-only:

- revert the Slice 2 strategy brief,
- revert related governance docs if this slice is rejected,
- revert verification, project state, WBS, and memory references that point to the rejected docs.

No runtime rollback, migration rollback, dependency rollback, or production rollback should be required because this slice must not change those areas.

## Verification Evidence Plan

Record the final evidence in `docs/verification/goal-004-quality-gate-expansion.md`:

- changed files,
- command results,
- Rubric Judge decision,
- residual risks,
- scope confirmation,
- commit hash after commit is created.

## Strategy Self-Review

Expected result:

- Plan Compliance Gate exists as a reviewable checklist.
- Execution deviation classes exist and are TJG-specific.
- Bad Plan Escalation exists with Plan Conflict Report shape.
- `AGENTS.md`, Goal-Oriented Agent Management, rubrics, verification, state, WBS, and memory point to these governance rules where appropriate.
- No runtime, product UI, backend route, migration, automation, production workflow, dependency, external tool, external skill, or member-data behavior changes.
