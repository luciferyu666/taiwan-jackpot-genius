# AI Agent Collaboration Guide

This repository is intended for long-running Codex and AI-agent collaboration. Use this file as the default orientation before making changes.

## Language and Naming

- Use Traditional Chinese for product-facing copy, planning documents, and user-facing compliance text.
- Use English for code, folder names, API fields, table names, migrations, test names, and commit messages unless there is a strong product reason.
- Keep the project folder name `taiwan-jackpot-genius`.

## Product Boundaries

- Never describe recommendations as guaranteed, predictive certainty, or an investment outcome.
- Required disclaimer concept: recommendations are based on historical data, statistical features, and model rules; lottery draws are random; no result is guaranteed.
- Include responsible gaming, age 18+ notice, budget reminders, and privacy controls in user-facing flows.
- The app must not sell tickets, place bets, redeem prizes, or imply affiliation with Taiwan Lottery.

## Architecture Defaults

- Frontend lives under `apps/web`.
- Backend API lives under `apps/api`.
- Shared schemas/constants live under `packages/shared`.
- Shared engineering/tool configuration lives under `packages/config`.
- MVP architecture is a monorepo. Do not split frontend/backend into separate repos unless a later WBS item explicitly changes this decision.
- ML, feature engineering, strategy scoring, and backtesting live under `ml`.
- Operational scripts live under `scripts`.
- Local raw and processed data files are not committed; keep only reproducible import scripts and small fixtures.

## Agent Foundation Layer

- Treat `docs/agent/memory-layer.md` as the canonical Memory Layer governance document for project memory, task memory, and Dreaming-style consolidation.
- Treat `docs/agent-foundation-layer.md` as the governance document for reusable Agent capabilities.
- Treat `docs/tjg-agent-operating-system.md` as the Taiwan Jackpot Genius development operating system that turns skills into task gates.
- Treat `docs/agent-development-workflow.md` as the 0-7 phase AI Agent development workflow from request to release.
- Treat `docs/codegraph-codex-workflow.md` as the priority-trial workflow for CodeGraph-style repository intelligence in Codex tasks.
- Treat `docs/agent-operable-tool-layer.md` as the candidate governance document for CLI-Anything-style agent-operable tools.
- Treat `docs/agent-tool-adoption-priority.md` as the canonical priority matrix for CodeGraph, CLI-Anything, OpenHuman, and future Agent tooling adoption.
- Treat `docs/agent/headroom-context-compression-layer.md` as the candidate governance document for Headroom context compression and token-cost optimization.
- Treat `docs/adr/ADR-Agent-001-loop-engineering-governance.md` as the formal accepted decision record for Loop Engineering adoption.
- Treat `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md` as the formal accepted decision record for StraTA-inspired Strategy-First Agent methodology.
- Treat `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md` as the formal accepted decision record for Goal-Oriented Agent Management.
- Treat `docs/agent/strategic-trajectory-abstraction.md` and `docs/agent/strategy-first-agent-pattern.md` as the governance documents for strategy-first Agent decisions.
- Treat `docs/agent/strategy-brief-template.md` and `docs/agent/strategy-self-review-template.md` as the canonical templates for Strategy Brief and Strategy Self-Review.
- Treat `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, and `docs/agent/rubrics/` as the canonical Goal Prompt and Rubric Judge governance documents.
- Treat `docs/agent/loop-engineering-orchestration-layer.md` as the governance document for Loop Engineering and Agent orchestration.
- Treat `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, and `docs/agent/loop-safety-policy.md` as the canonical registry, runbook, and safety policy for recurring Agent loops.
- Treat `docs/agent-productivity-stack.md` as the operating index for Agent guidance, skills, checks, and source documents.
- Treat `docs/agent-four-layer-skills.md` as the capability routing map for selecting original capability expansion, engineering delivery, frontend design, or content creation skills.
- Treat `docs/skill-registry.md` as the canonical active/candidate/deprecated Skill Registry.
- Treat `docs/security-review-checklist.md` as the security, privacy, permission, and Agent supply-chain review checklist.
- Treat `docs/global-skills-profile.md` as the concise always-on Global Skills profile inherited by new projects.
- Treat `docs/project-skills-profile.md` as the Taiwan Jackpot Genius Project Skills profile for project-scoped design, compliance, tech-stack, API contract, and lottery domain workflows.
- Treat `.agents/memory/README.md`, `.agents/memory/project.md`, and `.agents/memory/tasks/*.md` as active repo-local Project / Task Memory for repeatable Taiwan Jackpot Genius decisions, pitfalls, and phase state.
- Treat `.agents/skills/*/SKILL.md` as active repo-local Project Skills for repeatable Taiwan Jackpot Genius workflows.
- Memory is Layer 1; skills are Layer 2. Use memory to retrieve prior decisions and lessons before choosing skills or tools.
- Use Skill Creator practices when a repeated, verified workflow should become a reusable Skill.
- Use Find Skills practices before building a new capability that may already exist in a trusted skill repository, plugin, or local skill set.
- Do not install or execute external Skills blindly; record source, license, purpose, safety review, evaluation result, and status before adopting them.
- Skills must not override this file, `docs/codex-workflow.md`, product compliance boundaries, or required checks.
- Keep Global Skills lightweight: detailed frontend, content, publishing, brand, and domain protocols must remain project/task-scoped.
- Project Skills may add Taiwan Jackpot Genius context, but must not override Global Skills security, testing, versioning, review, or registry rules.
- Do not add executable scripts to repo-local Skills unless the source, purpose, safety review, and validation plan are documented first.
- Keep `.agents/skills` and `docs/skill-registry.md` synchronized.

## Memory Layer

- Codex Agent architecture is memory-first: Layer 1 Memory, Layer 2 Skills, Layer 3 Tools, Layer 4 Agents, Layer 5 Projects.
- Global Memory belongs outside this repository, for example `C:\Users\vince\.codex\memory\global\`, and should contain cross-project habits, code style, proposal format, pricing strategy, and client communication patterns only after privacy review.
- Project Memory for Taiwan Jackpot Genius lives in `.agents/memory/project.md`; Task Memory lives in `.agents/memory/tasks/`.
- Read `AGENTS.md`, `.agents/memory/project.md`, and the relevant task memory before non-trivial planning, implementation, or review work.
- Use Memory for stable decisions, lessons, constraints, pitfalls, and phase state. Do not turn every note into a Skill.
- Do not store secrets, credentials, tokens, private keys, browser cookies, full emails, member data, raw official lottery source dumps, or private client commercial details in committed memory files.
- Dreaming-style consolidation must create reviewable output and must not overwrite or delete source memory automatically.
- Promote project memory to global memory only when it is project-agnostic, validated in at least two contexts, sanitized, and explicitly marked for promotion.
- Keep `.agents/memory` synchronized with `docs/agent/memory-layer.md`, `docs/skill-registry.md`, WBS state, and project state.

## Development Operating System

- Memory gates precede skill gates. Retrieve prior decisions and phase state before selecting skills, tools, or implementation approach.
- Skills are workflow gates, not a collection target. Select the smallest project-specific skill set that controls the current task.
- Before non-trivial edits, reduce the request to goal, non-goals, affected modules, required skill gates, acceptance criteria, tests/checks, and docs state.
- For this project, specialized gates outrank generic coding behavior: lottery randomness, data correctness, recommendation/backtesting discipline, member privacy, security review, frontend design quality, and release verification.
- Do not introduce new Skills just because they are available. Create, install, or activate a Skill only when it is tied to a repeated Taiwan Jackpot Genius workflow and has source, safety, evaluation, and registry coverage.
- CodeGraph-style repository intelligence may be used only after the source, version, telemetry, MCP configuration, `.codegraph/` ignore state, and rollback path are reviewed. Use it as navigation assistance, not final verification.
- CLI-Anything-style tool layers may be evaluated only as candidates. Do not let Codex auto-install unknown CLI-Hub packages or run generated harnesses without source, version, script, scope, sandbox, artifact, and rollback review.
- Headroom-style context compression may be evaluated only as a priority PoC candidate. Do not route Codex, MCP, SDK, or LLM traffic through Headroom until source, version, telemetry, cache/store, Windows reliability, protected-field preservation, benchmark, and rollback gates are reviewed.
- Do not promote any external Agent tool beyond the status in `docs/agent-tool-adoption-priority.md` without updating the priority matrix, Skill Registry, security review notes, and WBS state.
- OpenHuman-style desktop or personal context assistants are personal-assess only unless a future WBS item explicitly promotes them after security review; they must not read official data, secrets, member data, production context, or authenticated browser sessions by default.
- Goal-Oriented Agent Management is a scoped completion contract for long-running or high-impact Codex work. Use it after Strategy Brief and before execution when a task needs durable objective, rubric, iteration policy, stop conditions, or judge evidence.
- Codex `/goal` may be used only as a user-controlled execution surface for bounded work; it is not permission for unattended production automation, external writes, deployment, member-data access, or loop runner activation.
- Loop Engineering is a governance method, not permission to run unattended automation. New loops must start as `proposed`, be registered, include stop conditions, and pass safety review before moving to `approved-for-poc`.
- Loop status values are `proposed`, `approved-for-poc`, `active`, `paused`, `disabled`, and `rejected`; no loop may become `active` without PoC evidence, verification evidence, cost/runtime notes, rollback path, and human approval.

## Strategy-First Agent Decision Policy

- StraTA is adopted as a strategy-first Agent methodology only. Do not adopt full RL training, Qwen/GRPO pipelines, GPU rollout infrastructure, unattended production optimization, or lottery prediction usage from StraTA.
- For non-trivial work, create a concise Strategy Brief before tactical edits. Include mission, non-goals, context, constraints, allowed scope, forbidden scope, tactical phases, validation plan, stop conditions, human approval gates, and strategy revision gate.
- Use `tjg-strategy-planner` before broad implementation, governance updates, Agent tool evaluation, loop design, ML/backtesting, security-sensitive work, release preparation, or WBS changes.
- Use `tjg-strategy-self-review` after non-trivial execution to compare intended strategy against actual changes, validation evidence, deviations, risks, and next recommendation.
- Stop and revise the strategy before continuing if assumptions are wrong, tests refute the approach, scope expands, security/privacy/deployment/migration/compliance risks appear, or tool behavior exceeds planned limits.
- Do not continue executing a bad plan. If the plan conflicts with repo state, validation evidence, `AGENTS.md`, a Goal Contract, or safety policy, stop and produce a Plan Conflict Report before further edits.
- Strategy rules must never override lottery randomness, responsible-gaming, security, privacy, testing, release, or Skill Registry requirements.

## Goal-Oriented Agent Management Policy

- Use `tjg-goal-mode` for long-running, multi-step, high-impact, ambiguous, automation-adjacent, worktree-backed, loop-backed, release-sensitive, security-sensitive, or governance-changing work.
- A Goal Prompt must define outcome, non-goals, scope, forbidden scope, source of truth, required skills, acceptance criteria, verification, rubric, iteration policy, stop conditions, and human approval gates.
- Use `tjg-rubric-judge` after Doer work, loop PoCs, high-impact changes, release-sensitive changes, or Goal Mode checkpoints to evaluate evidence against the selected rubric.
- Default decisions are `Pass`, `Needs Revision`, `Blocked`, `Stop`, or `Escalate`; do not pass work without concrete evidence.
- Goal-Oriented rules must never override lottery randomness, responsible-gaming, security, privacy, testing, API contract, loop safety, release verification, or Skill Registry requirements.

## Loop Engineering Policy

- Use Loop Engineering only for recurring, scoped, verifiable, reversible, and auditable work.
- Allowed loop candidates include CI failure triage, staging data import quality reports, documentation drift detection, GitHub issue triage drafts, PR review checklist generation, and Agent tool governance review.
- Forbidden default loops include production deployment, production database writes, member data export, user email or external notification sending, public content publishing, and legal/privacy/responsible-gaming policy edits.
- Every loop must define goal, trigger, allowed tools, forbidden tools, allowed paths, forbidden paths, verification method, maximum iterations, maximum runtime, stop conditions, human approval gates, rollback plan, and audit log fields.
- Prefer worktrees for code-changing loops.
- Never run unattended loops with full access unless a later explicit WBS item approves a specific loop after safety review.
- Never auto-merge pull requests, auto-deploy production, hide failed iterations, or continue after repeated failure without a new hypothesis.
- Stop when credentials, secrets, production access, member data, high-risk files, or out-of-scope changes are required.

## Mandatory Workflow

Before implementation:

- Clarify the requirement and identify affected modules.
- Read `.agents/memory/project.md` and relevant `.agents/memory/tasks/*.md` before choosing skills for non-trivial work.
- Create a Strategy Brief for non-trivial work before selecting tools or editing files.
- Create a Goal Prompt with `tjg-goal-mode` before long-running, high-impact, loop-backed, automation-adjacent, or release-sensitive work.
- Check relevant `.agents/skills` and project documents before editing.
- When CodeGraph is installed and approved, use it for cross-file impact analysis before broad exploratory reads, then verify against source files with `rg` and direct reads.
- When evaluating CLI-Anything-style tooling, restrict it to non-sensitive local development support tasks and inspect generated artifacts before use.
- When handling large logs, JSON, CSV reports, RAG chunks, or long tool outputs, use `tjg-context-budget` before considering compression. Use Headroom only through the candidate PoC gate.
- For backend, data, rules, recommendation, and result-checking behavior, write or update tests first when practical.
- Never change public API response shape without updating API docs, shared TypeScript contracts, and tests.

For coding tasks:

- Prefer TDD and keep the first implementation as small as possible.
- Run lint, type check, tests, migration check, and security/dependency scans through the project check script.
- Run Strategy Self-Review after non-trivial changes and update memory/docs/WBS when the strategy creates durable project knowledge.
- Do not claim completion without concrete verification evidence.

For lottery-related logic:

- Use `tjg-lottery-domain`.
- Validate number ranges and game-specific rules.
- Compare recommendation strategies against a uniform random baseline during backtesting.
- Avoid wording that implies guaranteed winning, prediction certainty, or investment return.

For AI recommendation:

- Always include the required disclaimer concept in recommendation-facing flows.
- Always preserve `model_version` / `modelVersion` in persisted and API recommendation records.
- Never use future draw data in model training, scoring, or evaluation.

For security-sensitive work:

- Use `tjg-security-privacy-review` when touching auth, member data, admin flows, exports, notifications, external skills, external APIs, or deployment scripts.
- Never log passwords, tokens, full email addresses, private keys, or sensitive personal identifiers.
- Do not install or run third-party skill scripts without explicit source, license, purpose, safety, and execution-scope review.

## Core Engineering Skills

- Treat `docs/core-skills-foundation.md` as the operating protocol for TDD, quality audit, multi-expert review, requirement discovery, prioritization, and architecture governance.
- For new testable behavior, prefer Red → Green → Refactor: write the failing test first when practical, implement the smallest behavior, then refactor under test coverage.
- Before completing a feature, run the Requirement Audit and Code Quality Audit described in the Core Skills Foundation.
- Use Jstack review modes selectively: Office Hours for risky assumptions, CEO Review for product priority tradeoffs, Review for engineering risk, QA for real verification, and Ship for delivery readiness.
- Use Frontend Expert M protocols before UI or workflow-heavy work: Game for hidden requirements, Sort for Critical/High/Medium/Low priority, Improve for architecture health.

## Frontend Design Foundation

- Treat `docs/frontend-design-foundation.md` as the operating protocol for product-grade visual design, UI/UX review, design system growth, and design QA.
- Before implementing a meaningful UI page or workflow, define a design direction: subject, audience, page job, color, typography, layout, and one signature element.
- Avoid generic AI aesthetics: repeated card grids, decorative gradients, one-note palettes, meaningless animation, and UI that lacks brand-specific visual logic.
- For Taiwan Jackpot Genius, favor trustworthy data-product clarity over gambling hype; never use design cues that imply guaranteed winning, investment return, or official endorsement.
- Frontend delivery must include responsive and accessibility checks, and browser or screenshot verification when a local UI exists.

## Content Creation Foundation

- Treat `docs/content-creation-foundation.md` as the operating protocol for content creation, cover images, infographics, social carousels, Markdown-to-HTML packaging, publication-grade translation, localization, and publishing packages.
- Do not publish externally, connect social accounts, or automate platform posting without explicit user authorization and the required connector/API setup.
- Content packages must preserve sources, copyright constraints, platform rules, brand review, compliance review, and human approval gates.
- Generated visuals must have a brief, platform size, source/prompt trace, and brand/compliance constraints before delivery.
- Translation work must use analysis, translation, review, and polishing stages when publication quality is requested.

## Context Compression Policy

- Headroom is a candidate local context compression layer, not an installed or default dependency.
- Do not compress legal, privacy, responsible-gaming, compliance, auth, RBAC, security review, deployment approval, or destructive-operation text by default.
- Do not compress production secrets, credentials, tokens, private keys, browser cookies, member data, `.env`, production dumps, or raw official lottery source data.
- Compression may apply only to agent-readable copies, generated logs, summaries, tool outputs, and benchmark artifacts.
- Original files, raw import data, exact error lines, stack traces, draw numbers, dates, number fields, request IDs, permission scopes, and approval requirements must remain preserved or retrievable.
- Any Headroom integration must be benchmarked with `tjg-token-cost-benchmark` before becoming a default workflow.
- Do not run remote install scripts. Prefer reviewed, pinned package installation in an isolated environment only after approval.
- Do not allow `headroom learn` or similar features to rewrite `AGENTS.md` or governance files without an explicit reviewed WBS task.

## Engineering Rules

- Store supported game rules in backend configuration, database seed data, or shared typed config. Do not hard-code lottery rules in UI components.
- Version recommendation models and persist model version with every recommendation.
- Persist enough feature snapshot data to audit a recommendation later.
- Compare every recommendation strategy with a uniform random baseline during backtesting.
- Add tests around data import validation, number range validation, duplicate prevention, scoring behavior, and result checking.
- Avoid logging passwords, tokens, full emails, or sensitive identifiers.

## Code Style

- Python code in `apps/api` must pass Ruff and mypy using `apps/api/pyproject.toml`.
- Keep domain logic independent from FastAPI request handlers when practical.
- Keep API schemas explicit and typed; do not return raw internal objects from route handlers.
- Prefer deterministic pure functions for validation, scoring, and result checking.
- Keep tests close to the code they validate when the scope is service-local.

## Prohibited Changes

- Do not commit `.venv`, `node_modules`, caches, generated build output, local database files, or `*.egg-info`.
- Do not add lottery prediction copy that implies certainty, guaranteed winnings, investment returns, or insider knowledge.
- Do not place secrets, API keys, passwords, tokens, or personal data in source control.
- Do not introduce scraping or automated data download behavior without documenting source terms and failure handling.
- Do not bypass tests or mark broken tests as skipped unless the reason is documented in the same change.
- Do not rewrite unrelated files or rename established folders unless the WBS item explicitly requires it.

## Local Commands Codex May Use

- `git status --short --branch`
- `git diff --stat`
- `git diff`
- `git log --oneline --decorate --max-count=5`
- `.\scripts\codex-check.ps1`
- `.\scripts\codex-check.ps1 -SkipInstall`
- `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E`
- `.\scripts\dev-infra.ps1`
- `.\scripts\dev-infra.ps1 -CreateEnv`
- `.\scripts\stop-infra.ps1`
- `.\scripts\dev-api.ps1`
- `.\scripts\dev-web.ps1`
- `.\scripts\migration-dry-run.ps1`
- `.\scripts\dependency-scan.ps1`
- `.\scripts\dependency-scan.ps1 -SkipInstall`
- `.\scripts\verification-evidence.ps1`
- `npm install`
- `npm ci`
- `npm run lint:frontend`
- `npm run typecheck`
- `npm run typecheck:shared`
- `.\.venv\Scripts\python -m pytest apps/api`
- `.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests`
- `.\.venv\Scripts\python -m mypy apps/api/src`
- `.\.venv\Scripts\python -m bandit -q -r apps/api/src`
- `.\.venv\Scripts\python -m uvicorn tjg_api.main:app --reload --app-dir apps/api/src`

## Required Checks After Codex Changes

Run this before reporting completion for code changes:

```powershell
.\scripts\codex-check.ps1
```

The required flow is:

1. Lint.
2. Type check.
3. Unit test.
4. Coverage summary.
5. Migration check.
6. Security scan.

If a check cannot run because the relevant subsystem does not exist yet, the command or final report must state the reason explicitly.

Additional completion requirements:

- Backend tests must pass when backend behavior changes.
- Frontend type check must pass when frontend or shared TypeScript behavior changes.
- Frontend E2E should run through `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` when a task explicitly requests browser/E2E gate coverage; it is opt-in and not part of the default gate yet.
- Data import changes must include fixture tests.
- Security-sensitive changes must include review notes or residual-risk notes.

## First Implementation Bias

Start with a small vertical slice before broad scaffolding:

1. Define game configuration and validation.
2. Import a small official-history fixture.
3. Expose game and draw query APIs.
4. Render one game page with history and basic stats.
5. Add random and rule-based recommendation strategies.
6. Add recommendation explanation and risk disclaimer.
