# Codex Workflow

This document defines how Codex should work inside the Taiwan Jackpot Genius repository.

## Default Operating Rules

- Start every task by checking `git status --short --branch`.
- Read the smallest relevant set of files before editing.
- Read `.agents/memory/project.md` and relevant `.agents/memory/tasks/*.md` before non-trivial planning, implementation, or review.
- Keep changes scoped to the requested WBS item or bug.
- Prefer existing project structure and naming.
- Update docs when behavior, workflow, architecture, commands, or WBS status changes.
- Clarify requirements and identify affected modules before implementation.
- Use `docs/agent-development-workflow.md` to identify the current 0-7 development phase.
- Use `docs/agent/memory-layer.md` as the Layer 1 Memory governance document before selecting skills or tools.
- Use `docs/agent/strategy-first-agent-pattern.md`, `tjg-strategy-planner`, and `tjg-strategy-self-review` for non-trivial work.
- Use `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, `docs/agent/rubrics/`, `tjg-goal-mode`, and `tjg-rubric-judge` for long-running, high-impact, loop-backed, automation-adjacent, release-sensitive, or governance-changing work.
- Use `docs/agent-productivity-stack.md` as the operating index when selecting guidance, skills, source docs, and checks.
- Use `docs/agent-four-layer-skills.md` to select the relevant capability layer before loading detailed skill context.
- Use `docs/agent-tool-adoption-priority.md` before promoting, installing, or trialing external Agent tools.
- Use `docs/agent/headroom-context-compression-layer.md` and `tjg-context-budget` before evaluating context compression, large output handling, or token-cost optimization.
- Use `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, `docs/agent/loop-safety-policy.md`, and `tjg-loop-engineering` before designing or evaluating recurring Agent loops, heartbeat-style checks, or looped automations.
- Use `docs/adr/ADR-Agent-001-loop-engineering-governance.md` as the accepted decision record for Loop Engineering adoption.
- Use `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md` as the accepted decision record for StraTA-inspired Strategy-First Agent methodology.
- Use `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md` as the accepted decision record for Goal-Oriented Agent Management.
- Apply `docs/global-skills-profile.md` as the concise always-on Global Skills profile.
- Apply `docs/project-skills-profile.md` for Taiwan Jackpot Genius project-specific design, compliance, tech-stack, API contract, and domain workflows.
- Load the matching `.agents/skills/*/SKILL.md` when a repo-local Project Skill directly matches the task.
- Check `docs/agent-foundation-layer.md` before creating, installing, or relying on reusable Agent Skills.
- Keep `docs/skill-registry.md` synchronized when skills are created, changed, adopted, deprecated, or blocked.
- Use `docs/security-review-checklist.md` for security-sensitive work.
- Apply `docs/core-skills-foundation.md` for TDD, audits, multi-expert review, prioritization, and architecture governance.
- Apply `docs/frontend-design-foundation.md` before meaningful frontend UI, visual design, design system, or UX workflow work.
- Apply `docs/content-creation-foundation.md` before content creation, visual packaging, translation, localization, or publishing package work.
- Never change public API response shape without updating API docs, shared TypeScript contracts, and tests.
- Do not claim completion without concrete verification evidence.
- Run the required check flow before completion.
- Commit only coherent changes with a concise English commit message.

## Traceable Verification Evidence

For release notes, WBS closure, governance review, or milestone handoff, do not record only a natural-language summary such as `43 passed`.

Use `docs/verification/README.md` and include:

- Commit hash.
- CI run URL, or `Not available / local verification only`.
- Test command.
- Python version.
- Node and npm version.
- Dependency lockfile or manifest hash.
- Coverage summary.
- Lint, type check, unit test, migration, security, and dependency scan result.
- Residual risk or advisory notes.

Generate a local evidence skeleton with:

```powershell
.\scripts\verification-evidence.ps1 -OutputPath docs\verification\YYYY-MM-DD-local.md
```

## Agent Memory and Skill Foundation

The project treats Memory as Layer 1 and Skill Creator / Find Skills as the governed foundation for Codex AI Agent capability growth:

- `docs/agent/memory-layer.md` defines Global / Project / Task Memory, Dreaming-style consolidation, and promotion rules.
- `.agents/memory/project.md` stores sanitized Taiwan Jackpot Genius project memory.
- `.agents/memory/tasks/` stores phase and vertical-slice handoff memory.
- `docs/agent-four-layer-skills.md` maps Agent capability routing across original capability expansion, engineering delivery, frontend design, and content creation.
- `docs/global-skills-profile.md` defines the Global Skills inherited by all new projects.
- `docs/project-skills-profile.md` defines the Project Skills configured specifically for Taiwan Jackpot Genius.
- `.agents/skills` contains active repo-local Project Skill implementations checked into this repository.
- `docs/skill-registry.md` is the canonical registry for active, candidate, deprecated, and blocked skills.
- Skill Creator converts repeated, verified workflows into reusable skills with versioning and evaluation.
- Find Skills searches trusted local, plugin, repository, or marketplace sources before custom capability work begins.
- External skills must be reviewed before adoption; do not execute unreviewed scripts or install unclear third-party capabilities.
- Adopted skills must be recorded in the project Skill Library registry described in `docs/agent-foundation-layer.md`.
- External Agent tools must also follow `docs/agent-tool-adoption-priority.md`: CodeGraph and Headroom are A-level priority PoC/trial candidates, CLI-Anything is B-level sandbox candidate, and OpenHuman is personal-assess only unless a future WBS item changes that status after review.
- External managed memory stores, Dreaming-style tools, Headroom, and context compression workflows must preserve privacy boundaries, no-compression zones, protected fields, original retrieval, benchmark evidence, cache/store boundaries, and rollback plans before promotion.
- Loop Engineering workflows must preserve registry status, stop conditions, iteration/runtime/diff limits, human approval gates, audit logs, and disable/rollback paths before any `approved-for-poc` or active loop.
- Strategy-first workflows must preserve mission, non-goals, allowed scope, forbidden scope, validation plan, stop conditions, human approval gates, strategy revision gate, and post-task self-review for non-trivial work.
- Goal-oriented workflows must preserve outcome, non-goals, scope, forbidden scope, source of truth, verification, rubric, iteration policy, stop conditions, human approval gates, and evidence-based judge decision before durable work is closed.

Global Memory is outside this repo. Project Memory and Task Memory stay sanitized and repo-local. Global Skills stay concise and always-on. Project Skills provide this product's context. Task Skills are loaded only when the current task needs their detail.

## Strategy-First Workflow

Use the StraTA-inspired Strategy-First pattern for non-trivial work:

1. Retrieve memory and current project state.
2. Create a Strategy Brief with mission, non-goals, context, constraints, allowed scope, forbidden scope, tactical phases, validation, stop conditions, human approval gates, and strategy revision gate.
3. Select the smallest relevant project skills and tools after the strategy is clear.
4. Execute inside the allowed scope.
5. Stop and revise the strategy before continuing if assumptions, tests, scope, risk, or approvals change.
6. Run validation.
7. Produce Strategy Self-Review before final handoff.

StraTA is methodology only. Do not use it as lottery prediction, runtime dependency, RL training, unattended optimization, or evidence of improved winning odds.

## Goal-Oriented Workflow

Use Goal-Oriented Agent Management for durable or high-impact work:

1. Start from memory and Strategy Brief.
2. Create a Goal Prompt with outcome, non-goals, scope, forbidden scope, source of truth, required skills, acceptance criteria, verification, rubric, iteration policy, stop conditions, and human approval gates.
3. Execute inside the Goal Prompt.
4. Stop and revise when scope, risk, tests, source, approval, or tool behavior changes.
5. Use `tjg-rubric-judge` to evaluate evidence before closing the checkpoint or final handoff.

Codex `/goal` is optional and bounded. It is not permission for unattended production automation, active loop runners, auto-merge, auto-deploy, production DB writes, member-data export, external notifications, public publishing, or compliance policy edits.

## Core Skills Workflow

Use the Core Skills Foundation as follows:

1. Superpowers TDD: for new testable behavior, write a failing test first when practical, implement the minimum behavior, then refactor.
2. Requirement Audit: verify the implementation matches the request, PRD, user flows, API contract, and acceptance criteria.
3. Code Quality Audit: review readability, maintainability, security, performance, scalability, and test coverage.
4. Jstack: activate the relevant expert lens when risk is present:
   - Office Hours for assumptions and high-risk decisions.
   - CEO Review for product priority and ROI tradeoffs.
   - Review for architecture, code, CI/CD, and technical debt.
   - QA for real execution, UI flow validation, and boundary tests.
   - Ship for release readiness.
5. Frontend Expert M:
   - Game for unclear requirements.
   - Sort for Critical / High / Medium / Low priority.
   - Improve for recurring technical debt and architecture health.

## Frontend Design Workflow

Use the Frontend Design Foundation for product UI work:

1. Define the subject, audience, page job, and business intent.
2. Create a compact design direction: palette, typography, layout, interaction rules, and signature element.
3. Run UIUX Pro Max review for industry fit, information hierarchy, design system consistency, accessibility, and conversion or task-flow quality.
4. Check anti-patterns: generic card grids, decorative gradients, unclear hierarchy, inconsistent components, poor mobile behavior, and unhelpful animation.
5. Verify the implemented UI with browser or screenshot checks when the frontend exists.
6. Record design system or UX implications in docs when the implementation changes reusable patterns.

## Content Creation Workflow

Use the Content Creation Foundation for content-to-publishing work:

1. Define the brief: audience, platform, goal, tone, format, sources, and compliance constraints.
2. Draft or transform content while preserving citations, context, and product boundaries.
3. Select the packaging path: cover image, infographic, social carousel, HTML article, translation, or publish package.
4. Run review gates: factual review, brand review, copyright/source review, platform fit, and compliance review.
5. For publication-grade translation, use analysis, translation, review, and polishing stages.
6. For external publishing, stop at a publish package unless the user explicitly authorizes platform posting and required tooling is available.
7. Record reusable workflow candidates for future Skill Creator extraction after repeated successful use.

## Required Check Flow

Run from the repository root:

```powershell
.\scripts\codex-check.ps1
```

The script currently performs:

1. Install API dev dependencies unless `-SkipInstall` is provided.
2. Lint: Ruff.
3. Type check: mypy.
4. Unit test: pytest.
5. Migration check: verifies that no migration directory exists until migration tooling is configured.
6. Security scan: Bandit against API source.
7. Dependency vulnerability scan: npm audit and pip-audit.

Completion rules:

- Backend behavior changes require passing backend tests.
- Frontend or shared TypeScript changes require TypeScript type check.
- Data import changes require fixture tests.
- Security-sensitive changes require review notes or residual-risk notes.

Fast repeat run:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

## Local Command Allowlist

Codex may use these commands for ordinary development:

```powershell
git status --short --branch
git diff --stat
git diff
git log --oneline --decorate --max-count=5
.\scripts\codex-check.ps1
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\dev-infra.ps1
.\scripts\dev-infra.ps1 -CreateEnv
.\scripts\stop-infra.ps1
.\scripts\dev-api.ps1
.\scripts\dev-web.ps1
.\scripts\migration-dry-run.ps1
.\scripts\dependency-scan.ps1
.\scripts\dependency-scan.ps1 -SkipInstall
.\scripts\verification-evidence.ps1
npm install
npm ci
npm run lint:frontend
npm run typecheck
npm run typecheck:shared
.\.venv\Scripts\python -m pytest apps/api
.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests
.\.venv\Scripts\python -m mypy apps/api/src
.\.venv\Scripts\python -m bandit -q -r apps/api/src
.\.venv\Scripts\python -m uvicorn tjg_api.main:app --reload --app-dir apps/api/src
```

Commands that delete, reset, rewrite history, drop databases, or remove generated state must be treated as destructive and require explicit user instruction.

## Task Templates

### Feature Task

Use this template for new user-visible or API behavior.

```text
Task type: feature
WBS id:
Goal:
Strategy brief:
Goal prompt:
Rubric:
User-visible behavior:
Design direction or UIUX impact:
Files likely affected:
Data model or migration impact:
API contract impact:
Tests required:
Core skills gates:
Required checks:
Rollback notes:
```

Feature completion criteria:

- Behavior is implemented end to end for the agreed slice.
- API or UI contract is documented when changed.
- Unit tests cover success and failure paths.
- Required checks pass.

### Bugfix Task

Use this template for incorrect behavior.

```text
Task type: bugfix
WBS id:
Observed behavior:
Expected behavior:
Reproduction steps:
Root cause:
Fix approach:
Regression tests:
Core skills gates:
Required checks:
```

Bugfix completion criteria:

- Root cause is identified before changing code.
- Regression test fails before the fix when practical.
- Fix is scoped to the defect.
- Required checks pass.

### Refactor Task

Use this template for structure changes that should preserve behavior.

```text
Task type: refactor
WBS id:
Current problem:
Preserved behavior:
Refactor boundary:
Files likely affected:
Tests proving behavior is unchanged:
Core skills gates:
Required checks:
```

Refactor completion criteria:

- No product or API behavior changes unless explicitly stated.
- Existing tests pass.
- New tests are added when the refactor exposes previously untested behavior.
- Required checks pass.

### Security Review Task

Use this template for security-focused review or hardening.

```text
Task type: security review
WBS id:
Scope:
Assets or data involved:
Threats considered:
Findings:
Fixes or recommendations:
Tests or scans:
Core skills gates:
Residual risk:
```

Security review completion criteria:

- Findings are ordered by severity.
- Sensitive data handling is checked.
- Bandit or a relevant static scan is run when code is involved.
- Remaining risk is documented.

### Test Generation Task

Use this template when adding tests for existing behavior.

```text
Task type: test generation
WBS id:
Behavior under test:
Existing coverage:
New test cases:
Fixtures or mocks:
Known exclusions:
Core skills gates:
Required checks:
```

Test generation completion criteria:

- Tests assert behavior, not implementation details.
- Edge cases and failure paths are included when relevant.
- Required checks pass.

### Content Creation Task

Use this template for content creation, content adaptation, translation, visual packaging, or publishing package work.

```text
Task type: content creation
WBS id:
Goal:
Audience:
Platform:
Input sources:
Output format:
Visual or translation requirements:
Copyright/source constraints:
Human approval required:
Content foundation gates:
Required checks:
```

Content creation completion criteria:

- Sources, references, and platform constraints are preserved.
- Visual output has a clear brief and size/platform target.
- Translation output includes analysis/review/polishing when publication quality is requested.
- External publishing is not performed without explicit authorization and available tooling.
- Required checks pass when repository files are changed.

### Memory Consolidation Task

Use this template when converting session history, phase outcomes, or repeated project lessons into durable memory.

```text
Task type: memory consolidation
WBS id:
Goal:
Memory scope:
Input sources:
Facts to preserve:
Pitfalls / decisions:
Do-not-store fields:
Promotion candidate:
Review owner:
Security review notes:
Required checks:
```

Memory consolidation completion criteria:

- Output is reviewable before replacing or promoting memory.
- Project and task memory contain only sanitized, reusable decisions, lessons, pitfalls, phase state, and retrieval notes.
- Secrets, tokens, full emails, member data, raw official lottery data, production data, and private client commercial details are excluded.
- Global Memory promotion is explicitly marked and requires cross-project validation.
- Required checks pass when repository files are changed.

### Context Compression / Benchmark Task

Use this template when evaluating Headroom, token cost, context compression, large logs, or large tool outputs.

```text
Task type: context compression / benchmark
WBS id:
Goal:
Input type:
No-compression zones:
Protected fields:
Candidate tool or workflow:
Sandbox / cache / telemetry scope:
Benchmark metrics:
Retrieval requirements:
Security review notes:
Rollback notes:
Required checks:
```

Context compression completion criteria:

- Source, license, version, cache/store, telemetry, and rollback are documented when external tooling is involved.
- Legal, privacy, security, raw lottery data, secrets, member data, and production data are not compressed by default.
- Protected fields are preserved or retrievable.
- Benchmark records include savings, latency, quality, retrieval, and false omission evidence.
- Required checks pass when repository files are changed.

### Loop Engineering Task

Use this template when designing, reviewing, or proposing a recurring Agent loop.

```text
Task type: loop engineering
WBS id:
Loop key:
Goal:
Non-goals:
Strategy brief:
Goal prompt:
Trigger / cadence:
Inputs:
Allowed tools:
Forbidden tools:
Allowed paths:
Forbidden paths:
Max iterations:
Max runtime:
Max diff:
Verification:
Rubric:
Stop conditions:
Strategy revision gate:
Human approval gates:
Audit log fields:
Strategy self-review:
Rubric judge report:
Rollback / disable plan:
Registry status:
Security review notes:
Required checks:
```

Loop engineering completion criteria:

- The loop is registered in `docs/agent/loop-registry.md`.
- Safety limits and stop conditions are explicit.
- Forbidden paths, tools, production data, member data, secrets, public publishing, and deployment boundaries are documented.
- No loop is marked `active` without PoC evidence, verification, cost/runtime notes, human approval, and disable path.
- Required checks pass when repository files are changed.

## Commit Guidance

Use short English commit messages:

- `feat(api): add draw fixture endpoint`
- `fix(api): reject duplicate draw numbers`
- `test(api): cover super lotto validation`
- `docs: add codex workflow`
- `chore: update project checks`

Avoid mixing unrelated docs, tooling, frontend, backend, and ML changes in one commit unless the WBS item requires it.
