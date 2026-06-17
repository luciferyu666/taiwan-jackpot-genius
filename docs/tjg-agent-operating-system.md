# Taiwan Jackpot Genius Agent Operating System

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件將 Notion「AI Agent 頂級生產力：四大核心技能組合深度解析簡報」轉成 Taiwan Jackpot Genius 的日常開發作業系統。

核心原則：

```text
Skills are not collected for quantity. Skills are project workflow gates.
```

對 Taiwan Jackpot Genius 來說，最有價值的 skills 不是泛用「寫程式」能力，而是能強制 Codex 遵守：

- 彩券開獎隨機性。
- 資料來源與資料正確性。
- 推薦與回測紀律。
- 會員隱私與資料最小化。
- 安全審查與 Agent supply-chain 治理。
- 不誇大推薦效果。
- 可測試、可部署、可維護的交付品質。

## 2. Operating System Layers

| Layer | Role | Canonical Artifacts |
| --- | --- | --- |
| Memory Layer | 跨任務決策、教訓、phase state 與 Dreaming-style consolidation | `docs/agent/memory-layer.md`, `.agents/memory/` |
| Strategic Trajectory Control | 非 trivial 任務先定義 strategy，再執行 tactical phases 與 self-review | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, `tjg-strategy-planner`, `tjg-strategy-self-review` |
| Goal-Oriented Management | 將 durable work 轉成 outcome、rubric、iteration policy、stop conditions 與 evidence 的 completion contract | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`, `docs/agent/goal-oriented-agent-management-layer.md`, `tjg-goal-mode`, `tjg-rubric-judge` |
| Operating Rules | 每次任務的最高層行為規則 | `AGENTS.md` |
| Project Skills | 專案特有 workflow gates | `.agents/skills`, `docs/project-skills-profile.md` |
| TDD Workflow | Red -> Green -> Refactor 與 contract sync | `tjg-api-tdd`, `docs/core-skills-foundation.md` |
| Multi-role Review | Office Hours、CEO Review、Review、QA、Ship | `docs/core-skills-foundation.md` |
| Frontend Design System | 產品級 UI/UX 與設計系統 | `tjg-frontend-design-system`, `docs/frontend-design-foundation.md` |
| ML Backtesting Discipline | random baseline、walk-forward、leakage check | `tjg-ml-backtesting` |
| Security / Privacy Review | auth、RBAC、PII、external skills、deployment | `tjg-security-privacy-review`, `docs/security-review-checklist.md` |
| Release Verification | lint、type、tests、migration、security、docs state | `tjg-release-check`, `scripts/codex-check.ps1` |
| Tech Radar Intake | 外部 Agent 工具、方法論與風險的評估入口 | `docs/tech-radar/` |
| Tool Adoption Priority | Agent 工具 A/B/Personal Assess 導入優先級與 promotion gate | `docs/agent-tool-adoption-priority.md` |
| Context Compression & Cost Optimization | 大型上下文、logs、tool outputs、token 成本與 Headroom PoC gate | `tjg-context-budget`, `tjg-headroom-evaluation`, `tjg-token-cost-benchmark`, `docs/agent/headroom-context-compression-layer.md` |
| Loop Engineering & Orchestration | recurring Agent loops、heartbeat、worktree、stop conditions、audit、human approval gates | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `tjg-loop-engineering`, `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md` |
| Agent Operable Tool Layer | GUI / desktop / document / creative tools 的可審查 CLI 操作層 | `docs/agent-operable-tool-layer.md` |

### 2.1 Memory-first Routing

Memory Layer is above Skills Layer.

Default read order:

1. `AGENTS.md`.
2. `.agents/memory/project.md`.
3. Relevant `.agents/memory/tasks/*.md`.
4. Current WBS, PRD, architecture, or API contract source.
5. Smallest relevant `.agents/skills/*/SKILL.md`.

Use memory for stable decisions, pitfalls, and phase state. Use skills only for repeatable execution protocols that should gate future work.

## 3. Default Task Packet

Every non-trivial Codex task should be reduced to a task packet before editing:

| Field | Required Meaning |
| --- | --- |
| Goal | User-visible or engineering outcome. |
| Non-goals | Scope limits and product boundaries. |
| Affected modules | API, frontend, data, ML, security, docs, infra. |
| Memory state | Relevant project memory, task memory, or promotion candidate. |
| Required skills | Minimal repo-local skills needed for this task. |
| Acceptance criteria | Observable done conditions. |
| Tests / checks | Local tests and required full check command. |
| Docs state | WBS, API contract, README, project state updates if behavior changes. |

The packet can be implicit for small tasks, but the same checks still apply.

## 4. Skill Selection Rule

Select the smallest useful set of skills:

| Task Signal | Required Skill Gate |
| --- | --- |
| WBS, PRD, scope, risk, acceptance criteria | `tjg-project-planner` |
| Non-trivial implementation, governance, loop, tool, release, or risk-bearing work | `tjg-strategy-planner` |
| Post-task review for non-trivial work | `tjg-strategy-self-review` |
| Long-running, high-impact, worktree-backed, loop-backed, automation-adjacent, release-sensitive, or governance-changing work | `tjg-goal-mode` |
| Goal Mode checkpoint, loop PoC, high-impact task, release-sensitive task, or evidence-based completion review | `tjg-rubric-judge` |
| Lottery rules, draw numbers, result checking, recommendation copy | `tjg-lottery-domain` |
| Official history, CSV/Excel, ROC dates, data quality | `tjg-data-import-pipeline` |
| FastAPI endpoint, Pydantic schema, TypeScript API contract | `tjg-api-tdd` |
| Recommendation strategy, model version, backtest, performance report | `tjg-ml-backtesting` |
| Frontend route, component, dashboard, chart, design system | `tjg-frontend-design-system` |
| Auth, member data, admin, external skill/API, export, deployment | `tjg-security-privacy-review` |
| Large logs, JSON, CSV reports, MCP outputs, token pressure | `tjg-context-budget` |
| Headroom proxy, SDK, MCP, wrap, memory, or compression PoC | `tjg-headroom-evaluation` |
| Token savings, compression ratio, context cost, benchmark evidence | `tjg-token-cost-benchmark` |
| recurring automation, heartbeat, loop design, loop registry, stop-condition review | `tjg-loop-engineering` |
| Merge, release, deploy, final handoff | `tjg-release-check` |
| Product copy, responsible gaming content, release notes | `tjg-content-writer` |

Do not load unrelated skills just because they sound useful. A skill is a gate, not background decoration. If the task only needs a remembered decision or pitfall, update Memory instead of adding a Skill.

### 4.1 Strategy-First Rule

StraTA is adopted as strategy-first Agent methodology, not as runtime tooling, RL training, or lottery prediction.

For non-trivial work:

1. Retrieve memory.
2. Produce a Strategy Brief.
3. Select the smallest useful skill gates.
4. Execute tactical phases inside the allowed scope.
5. Stop and revise the strategy when the Strategy Revision Gate triggers.
6. Run validation.
7. Perform Strategy Self-Review before final handoff.

The Strategy Brief must not override lottery randomness, privacy, security, compliance, TDD, API contract, loop safety, or release verification gates.

### 4.2 Goal-Oriented Management Rule

Goal-Oriented Agent Management is adopted as a scoped completion contract, not as unattended automation permission.

For durable or high-impact work:

1. Start from Memory and Strategy Brief.
2. Use `tjg-goal-mode`.
3. Define outcome, non-goals, scope, forbidden scope, source of truth, required skills, acceptance criteria, verification, rubric, iteration policy, stop conditions, and human approval gates.
4. Execute inside the Goal Prompt.
5. Use `tjg-rubric-judge` at checkpoints or before final handoff.
6. Stop or escalate when forbidden scope, missing approvals, repeated test failure, production data, member data, deploys, external writes, or legal/privacy/responsible-gaming edits appear.

Codex `/goal` may be used only as a controlled execution surface for bounded work. It must not override `AGENTS.md`, product boundaries, security/privacy review, loop safety, Skill Registry, or release verification.

### 4.3 Loop Engineering Rule

Loop Engineering is allowed only for recurring, scoped, verifiable, reversible, and auditable work. New loops start as `proposed` in `docs/agent/loop-registry.md`.

Formal adoption is recorded in `docs/adr/ADR-Agent-001-loop-engineering-governance.md`. Loop status values are `proposed`, `approved-for-poc`, `active`, `paused`, `disabled`, and `rejected`.

Forbidden default loops:

- production deployment,
- production database writes,
- member data export,
- user notification or external email sending,
- public content publishing,
- legal/privacy/responsible-gaming policy edits,
- auto-merge or auto-approval.

Code-changing loop PoCs should use a separate worktree and must stop when verification fails repeatedly, credentials are required, diff/runtime/iteration limits are exceeded, or scope expands.

## 5. Non-negotiable Project Gates

### 5.1 Lottery Randomness Gate

Any recommendation, trend, model, chart, or copy must preserve:

- Lottery draws are random.
- Historical statistics do not predict or guarantee future draws.
- No `必中`, `破解`, `保證`, `穩賺`, `投資報酬`, or similar claims.
- Recommendation outputs are entertainment and data-analysis references only.

### 5.2 Data Correctness Gate

Any draw-history or import work must preserve:

- Source, license/terms, and import timestamp when moving beyond fixtures.
- Draw number uniqueness per game.
- Date normalization, including ROC/Gregorian conversion when applicable.
- Number range, count, duplicate, special number, and second-area validation.
- Rejected-row reporting; do not silently drop malformed data.

### 5.3 TDD and Contract Gate

Any API or domain behavior change should follow:

1. Write or update a failing test when practical.
2. Implement the smallest passing behavior.
3. Refactor only under passing tests.
4. Sync FastAPI route, Pydantic schema, shared TypeScript schema, API contract, and tests.
5. Run `.\scripts\codex-check.ps1 -SkipInstall`.

### 5.4 ML Backtesting Gate

Any model, recommendation strategy, or performance claim must include:

- Uniform random baseline.
- Time-ordered evaluation or walk-forward validation when evaluating over history.
- Leakage check proving future draw data is not used.
- Model version and feature snapshot requirements.
- Disclaimer that backtesting does not guarantee future outcomes.

### 5.5 Member Privacy Gate

Any member, recommendation-record, notification, export, admin, or profile flow must include:

- User boundary.
- Authorization / RBAC check.
- Data minimization.
- No passwords, tokens, full emails, private keys, or sensitive identifiers in logs.
- Retention, deletion, and export considerations when user data is persisted.

### 5.6 Frontend Design Gate

Any meaningful UI must include:

- A product-specific design direction, not generic AI card walls.
- Trustworthy data-product styling, not gambling hype.
- Clear information hierarchy for numbers, charts, explanations, and risk statements.
- Responsive and accessibility checks.
- Browser or screenshot verification when a local frontend exists.

### 5.7 Release Verification Gate

Before final handoff:

- Required checks pass or skipped subsystem is explicitly explained.
- WBS / project state / API contract / README are updated when behavior or workflow changes.
- No secrets are committed.
- No exaggerated lottery recommendation copy is introduced.
- Commit scope is coherent.

## 6. Multi-role Review Routing

Use role review only when it adds control:

| Role | Use When | Output |
| --- | --- | --- |
| Office Hours | Assumptions are risky or unclear. | Assumptions, risks, smallest testable slice. |
| CEO Review | Scope or priority tradeoff exists. | MVP/v1.0 priority decision. |
| Review | Code, architecture, API, CI, or data contract changed. | Findings or explicit no-issue note. |
| QA | Flow is executable or user-visible. | Real test/browser/API evidence. |
| Ship | Final handoff, PR, release, deployment. | Verification, docs state, rollback notes if needed. |

## 7. Project-specific Skill Bias

This project should prefer specialized skills over generic ones:

- Prefer `tjg-lottery-domain` over generic product copy advice for recommendation wording.
- Prefer `tjg-data-import-pipeline` over generic ETL advice for official draw history.
- Prefer `tjg-api-tdd` over generic FastAPI coding for endpoints.
- Prefer `tjg-ml-backtesting` over generic ML advice for strategy evaluation.
- Prefer `tjg-security-privacy-review` over generic security reminders for member/admin/external-skill work.

Only create or install new skills when an existing workflow is repeated, stable, and valuable enough to govern future work.

## 8. Source

- Notion source：AI Agent 頂級生產力：四大核心技能組合深度解析簡報，`https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- Related project docs：`AGENTS.md`, `docs/project-skills-profile.md`, `docs/core-skills-foundation.md`, `docs/agent-productivity-stack.md`
- Fetched through Notion connector on 2026-06-14 Asia/Taipei.

## 9. Tech Radar Intake

External Agent infrastructure ideas should enter the project through `docs/tech-radar/` before becoming tools, skills, scripts, or dependencies.

Current radar notes:

- `docs/tech-radar/2026-week115-agent-infra.md`
- `docs/tech-radar/2026-loop-engineering-agent-methodology.md`
- `docs/tech-radar/2026-strata-strategic-trajectory-abstraction.md`

Rules:

- Treat radar items as methodology input, not automatic adoption.
- Promote an item only after source, license, security, privacy, local evaluation, and maintenance review.
- Browser anti-detection, scraping, desktop memory, repo indexing, GUI automation, and executable skill tools require `tjg-security-privacy-review`.
- Productivity claims must be validated against Taiwan Jackpot Genius tasks before changing default workflow.

## 10. Agent Operable Tool Layer

CLI-Anything-style tooling may be evaluated as a candidate layer for turning GUI or desktop software into structured CLI workflows.

Current candidate:

- `docs/agent-operable-tool-layer.md`

Rules:

- Treat CLI-Anything and CLI-Hub as candidate tooling, not active project dependencies.
- Do not allow autonomous CLI-Hub install by default.
- Generated harnesses and desktop automation require source, version, script, sandbox, file/network scope, artifact, and rollback review.
- Priority use cases are local development support: report export, chart screenshots, release note formatting, and demo assets.
- Core product, member data, admin, production, browser-authenticated, and external publishing flows remain blocked without dedicated authorization and audit controls.

## 11. Agent Tool Adoption Priority

External Agent tools must follow `docs/agent-tool-adoption-priority.md` before installation, trial, or promotion.

Current priorities:

| Priority | Tool | Operating Decision |
| --- | --- | --- |
| A | CodeGraph | Priority trial after Milestone 1 Project Foundation; concrete tooling remains gated by version, telemetry, MCP, security review, and local POC. |
| B | CLI-Anything | Small sandbox trial after v1.0 or stable frontend/report workflows; local development-support only. |
| A | Headroom | Priority PoC candidate for local context compression and cost optimization; not installed or default until source, version, telemetry/cache, Windows reliability, benchmark, and rollback gates pass. |
| Methodology | Goal Mode / `/goal` | Active as Goal-Oriented Agent Management governance; optional Codex execution surface only, not unattended production automation. |
| Hold | Loop Runner / Heartbeat Automation | Methodology adopted through Loop Engineering governance; no unattended runner is active until manual PoC evidence exists. |
| Personal Assess | OpenHuman | Personal knowledge/context evaluation only; not a team standard and not connected to official data, secrets, member data, production context, or authenticated sessions. |

Promotion rule:

- Do not move any external Agent tool to a higher status without updating the priority matrix, Skill Registry, security review notes, WBS, and project state.

## 12. Context Compression & Cost Optimization

Headroom may be evaluated as a local context compression layer, but only through the project PoC gate.

Current artifacts:

- `docs/agent/headroom-context-compression-layer.md`
- `docs/engineering/token-cost-benchmark.md`
- `tjg-context-budget`
- `tjg-headroom-evaluation`
- `tjg-token-cost-benchmark`

Rules:

- Treat Headroom as candidate tooling, not an active project dependency.
- Use context budgeting before compression: targeted reads, filtering, chunking, and deterministic summaries remain preferred first steps.
- Never compress legal, privacy, responsible-gaming, security, auth, RBAC, permission, deployment approval, raw lottery data, secrets, member data, or production data by default.
- Benchmark Headroom on Taiwan Jackpot Genius tasks before trusting savings claims.
- Preserve or retrieve protected fields such as draw numbers, dates, number fields, model versions, request IDs, file paths, line numbers, permission scopes, and approval requirements.
- Do not allow Headroom learning features to rewrite `AGENTS.md` or governance files without a separate reviewed WBS task.
- Do not enable production runtime compression until local PoC, benchmark, security review, and rollback evidence are complete.

## 13. Loop Engineering & Agent Orchestration

Loop Engineering may be used to design recurring Agent work, but only through registry and safety gates.

Current artifacts:

- `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/agent/loop-registry.md`
- `docs/agent/loop-runbook.md`
- `docs/agent/loop-safety-policy.md`
- `tjg-loop-engineering`

Rules:

- Treat every new loop as `proposed` until a reviewed PoC exists.
- Prefer manual or worktree-based PoC before active automation.
- Require stop conditions, maximum iterations, maximum runtime, maximum diff, allowed paths, forbidden paths, verification, human approval gates, rollback, and audit log fields.
- Do not allow unattended loops to touch production, member data, secrets, deployment, public publishing, external notifications, or compliance policy text.
- Record loop status changes in `docs/agent/loop-registry.md`, WBS, project state, and memory when the decision affects future work.

## 14. Goal-Oriented Agent Management

Goal-Oriented Agent Management may be used to structure durable Codex work, but only as a scoped completion contract.

Current artifacts:

- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/`
- `tjg-goal-mode`
- `tjg-rubric-judge`

Rules:

- Use Goal Prompt after Strategy Brief for long-running or high-impact tasks.
- Select one relevant rubric and define pass threshold before execution.
- Use evidence-based judging before final handoff.
- Keep `/goal` user-controlled and bounded.
- Do not use Goal Mode to approve unattended loops, production deploys, external writes, member-data exports, public publishing, or compliance policy edits.
