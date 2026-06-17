# AI Agent Development Workflow

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的 AI Agent 開發工作流。它把 Notion「建議的 AI Agent 開發工作流」落地為 repo 內可執行的 8 階段流程，串接 `AGENTS.md`、`.agents/memory`、`.agents/skills`、WBS、產品文件、架構文件、測試與交付檢查。

本文件回答：「一個需求從提出到交付，Agent 應該走哪幾個階段、使用哪些 skills、產出哪些 artifact。」

## 2. Phase Map

| Phase | 名稱 | 主要 Skills / Protocol | 主要產出 |
| --- | --- | --- | --- |
| 0 | 專案啟動 | Memory Layer, Strategy-First Agent pattern, Goal-Oriented Agent Management, Global Skills, Project Skills, Skill Creator, Find Skills, Agent tool priority, CodeGraph trial gate, Headroom PoC gate, Loop Engineering gate | `AGENTS.md`, `.agents/memory`, `.agents/skills`, workflow docs, registry, security checklist, Strategy Brief / Self-Review templates, Goal Prompt templates, rubrics |
| 1 | 需求階段 | `tjg-project-planner`, Office Hours, CEO Review | PRD, WBS, Epic, acceptance criteria, non-goals, risk list |
| 2 | 架構階段 | `tjg-project-planner`, `tjg-security-privacy-review`, engineering review | architecture, data model, API contract, ML pipeline, security notes |
| 3 | 開發階段 | Strategy Brief, Goal Prompt when durable, Superpowers-style TDD, `tjg-api-tdd`, `tjg-data-import-pipeline`, `tjg-lottery-domain`, `tjg-context-budget` | tests, minimum implementation, refactor, API docs, migrations, fixtures, context budget notes, rubric judge report when needed |
| 4 | 前端階段 | `tjg-frontend-design-system`, Frontend Design, UIUX Pro Max | design system, page components, chart components, responsive UI, accessibility, screenshot QA |
| 5 | AI / ML 階段 | `tjg-ml-backtesting`, `tjg-lottery-domain`, `tjg-token-cost-benchmark` | baseline strategy, rule-based strategy, ML ranker, backtest report, model version, explanation, token/cost evidence when compression is evaluated |
| 6 | QA 階段 | QA role, `tjg-release-check`, `tjg-security-privacy-review` | E2E tests, API tests, permission tests, security checks, mobile checks, release readiness |
| 7 | 內容與發布階段 | `tjg-content-writer`, content/infographic/cover image skills | homepage copy, game explanations, AI recommendation copy, responsible gaming page, release notes, technical drafts |

## 3. Phase 0：專案啟動

目的：建立 Agent 可長期協作的基礎能力與治理文件。

Required artifacts:

- `AGENTS.md`
- `docs/agent/memory-layer.md`
- `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- `docs/agent/strategic-trajectory-abstraction.md`
- `docs/agent/strategy-first-agent-pattern.md`
- `docs/agent/strategy-brief-template.md`
- `docs/agent/strategy-self-review-template.md`
- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/`
- `.agents/memory/README.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/`
- `.agents/skills`
- `docs/agent-productivity-stack.md`
- `docs/codex-workflow.md`
- `docs/skill-registry.md`
- `docs/security-review-checklist.md`
- `docs/tech-radar/` when external Agent infrastructure, tools, or methods influence project workflow
- `docs/agent-tool-adoption-priority.md` before any external Agent tool is promoted, installed, or trialed
- `docs/agent/headroom-context-compression-layer.md` when Headroom or context compression is evaluated
- `docs/adr/ADR-Agent-001-loop-engineering-governance.md` when Loop Engineering adoption or loop status promotion is evaluated
- `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, and `docs/agent/loop-safety-policy.md` when recurring Agent loops or heartbeat-style automations are evaluated
- `docs/engineering/token-cost-benchmark.md` when token savings, compression ratio, latency, or context-cost claims are made
- `docs/codegraph-codex-workflow.md` when repo intelligence is used to accelerate Codex exploration
- `docs/agent-operable-tool-layer.md` when CLI-Anything-style tooling may let agents operate GUI, desktop, document, creative, browser, or SaaS tools

Done criteria:

- Repo-local Project Skills 已建立或登錄。
- Global / Project / Task Memory scope 已清楚區分。
- Repo-local Project / Task Memory 已建立，且不含 secrets、個資、raw official data 或未審核商業資訊。
- Dreaming-style consolidation 有 reviewable output、不自動覆寫 source memory 的規則。
- Global / Project / Task Skill scope 已清楚區分。
- Skill Registry 已記錄 active skills、來源、狀態與安全邊界。
- Required checks 有單一入口。
- Tech radar items are documented as assessment inputs before they become dependencies, scripts, tools, or skills.
- Agent tool adoption priority is documented before a tool moves from methodology input to trial or active tooling.
- Context compression has no-compression zones, protected fields, benchmark requirements, cache/store policy, and rollback gates before use.
- CodeGraph or any repo indexing tool has source, license, version, telemetry, local-only, ignore, evaluation, and rollback gates before use.
- Agent-operable tools have source, license, version, script review, sandbox, filesystem/network scope, artifact review, and rollback gates before use.
- Agent loops have registry, stop conditions, safety limits, verification, human approval gates, audit log, disable path, and explicit `proposed` / `approved-for-poc` / `active` status before use.
- Strategy-first methodology is documented as governance only: no StraTA RL training, no runtime dependency, no lottery prediction usage, and no unattended strategy optimizer.
- Goal-Oriented Agent Management is documented as completion contract only: `/goal` is optional and bounded, not unattended production automation permission.

Memory gate:

- Before moving from Phase 0 to implementation, read `.agents/memory/project.md` and relevant task memory.
- When a phase completes, update task memory only with reusable decisions, pitfalls, state, and next-step handoff.
- Promote memory to Global Memory only after sanitization and cross-project validation.

Strategy gate:

- Before non-trivial work, use `tjg-strategy-planner` and produce a Strategy Brief.
- After non-trivial execution, use `tjg-strategy-self-review`.
- Revise strategy before continuing when assumptions, tests, risk, or scope change.

Goal gate:

- Before long-running, high-impact, worktree-backed, loop-backed, automation-adjacent, security-sensitive, release-sensitive, or governance-changing work, use `tjg-goal-mode`.
- Define outcome, non-goals, scope, forbidden scope, verification, rubric, iteration policy, stop conditions, and human approval gates before execution.
- Use `tjg-rubric-judge` before closing Goal Mode checkpoints or final handoff.

## 4. Phase 1：需求階段

Use:

- `tjg-project-planner`
- GStack / Jstack Office Hours
- CEO Review

Required outputs:

- PRD or PRD delta.
- Master WBS item from `docs/wbs-master-backlog.md` and `docs/wbs-numbering-policy.md`, plus an implementation slice description. Do not reuse legacy `docs/10-wbs.md` Backend API `WBS-02.x` IDs for new work.
- Epic / issue breakdown when needed.
- Acceptance criteria.
- Non-goals.
- Risk list.

Gate:

- 不清楚的 auth、RBAC、資料保存、個資、管理後台、外部 API、發布流程，不能直接進入 coding。
- 不得建立暗示保證中獎、投資報酬或官方授權的需求。

## 5. Phase 2：架構階段

Use:

- `tjg-project-planner`
- `tjg-security-privacy-review`
- Engineering Review

Required outputs:

| Notion artifact | Repo artifact |
| --- | --- |
| `docs/architecture.md` | `docs/02-architecture.md` |
| `docs/database-schema.md` | `docs/03-data-model.md` |
| `docs/api-spec.md` | `docs/04-api-contract.md` |
| `docs/ml-pipeline.md` | Future `docs/ml-pipeline.md` when ML runtime starts |
| `docs/security.md` | `docs/security-review-checklist.md` plus security notes in task docs |

Gate:

- Public API shape must be documented before completion.
- Schema and migration decisions must include rollback or current-stage migration status.
- Security-sensitive designs must include review notes or residual risk.

## 6. Phase 3：開發階段

Use:

- `tjg-strategy-planner` for non-trivial implementation strategy.
- Superpowers-style TDD.
- CodeGraph-style repository intelligence after trial approval.
- `tjg-context-budget` for large logs, JSON, CSV reports, MCP outputs, or long command output.
- `tjg-api-tdd`
- `tjg-data-import-pipeline`
- `tjg-lottery-domain`

Required outputs:

- Failing test first when practical.
- Strategy Brief for non-trivial implementation.
- Goal Prompt for durable, high-impact, loop-backed, or release-sensitive implementation.
- Minimum implementation.
- Refactor under passing tests.
- API docs updates.
- Migration or migration dry-run note.
- Data fixtures for import/rules behavior.
- Cross-file impact map when the task spans API routes, shared schemas, domain services, frontend components, or ML pipeline.

Gate:

- Backend behavior changes require Python tests.
- API response changes require Pydantic schema, shared TypeScript schema, API contract docs, and tests.
- Data import changes require fixture tests and invalid-data coverage.
- CodeGraph output must be verified against source files before editing and must not replace tests or release checks.
- Headroom or other context compression output must not replace original source files, exact test failure lines, API contracts, security findings, legal/compliance text, or raw lottery data.
- Code-changing Agent loops must use `tjg-loop-engineering`, stay within registered scope, prefer worktrees, and stop on repeated failure or limit breach.
- Goal Mode execution must stay within the Goal Prompt and use rubric judging before completion.
- Strategy Revision Gate must stop work before auth, RBAC, privacy, deployment, migration, compliance, external write, or official raw-data scope is added unexpectedly.

## 7. Phase 4：前端階段

Use:

- `tjg-frontend-design-system`
- Frontend Design Foundation.
- UIUX Pro Max review.

Required outputs:

- Design system decisions.
- Page components.
- Chart components.
- Responsive UI.
- Accessibility improvements.
- Screenshot or browser QA when local frontend exists.

Gate:

- UI must avoid generic AI template aesthetics.
- Recommendation and trend views must preserve disclaimer placement.
- Mobile layout must not overflow or hide critical actions.

## 8. Phase 5：AI / ML 階段

Use:

- `tjg-ml-backtesting`
- `tjg-lottery-domain`
- `tjg-token-cost-benchmark` when evaluating context compression for backtest reports or model logs.

Required outputs:

- Random baseline strategy.
- Rule-based strategy.
- ML ranker only after baseline and data boundaries are defined.
- Backtest report.
- Model version.
- Recommendation explanation.

Gate:

- Never use future draw data in training, scoring, or evaluation.
- Every strategy must compare against random baseline.
- Backtest output must state that historical performance does not guarantee future results.
- Compression of model/backtest logs must preserve split definitions, random baseline, leakage check, model version, and final metrics.

## 9. Phase 6：QA 階段

Use:

- GStack / Jstack QA.
- `tjg-release-check`
- `tjg-security-privacy-review`

Required outputs:

- Memory update or explicit no-update note when the task changes durable project knowledge.
- Strategy Self-Review or explicit trivial-task no-review note.
- E2E tests where available.
- API tests.
- Permission tests.
- Security checks.
- Mobile checks.
- Release readiness report or final verification summary.

Gate:

- `.\scripts\codex-check.ps1 -SkipInstall` must pass before completion.
- Production-impacting changes need rollback notes.
- Security-sensitive changes need review notes or residual-risk notes.
- Dreaming-style memory consolidation must be reviewable and must not auto-overwrite project or global memory.
- Headroom or context compression trials need source, version, telemetry/cache, protected-field, no-compression-zone, benchmark, and rollback notes.
- Loop Engineering PoCs need registry status, safety review, run report, stop reason, verification evidence, and rollback/disable notes.
- Strategy-first work needs Strategy Self-Review evidence before release handoff when changes were non-trivial.

## 10. Phase 7：內容與發布階段

Use:

- `tjg-content-writer`
- Content Creation Foundation.
- Infographic / cover image skills when the task requires visuals.
- `docs/agent-operable-tool-layer.md` for candidate CLI-driven document, report, screenshot, or demo-asset generation.

Required outputs:

- Homepage copy.
- Game explanations.
- AI recommendation explanations.
- Backtesting center copy.
- Responsible gaming content.
- Release notes.
- Technical article drafts.

Gate:

- Default to draft-only mode for external publishing.
- Do not publish externally without explicit user authorization, connector/API setup, compliance review, and human approval.
- Recommendation copy must not imply guaranteed winning or investment return.
- CLI-Anything / CLI-Hub tooling cannot publish, upload, install unknown packages, or operate authenticated production tools without explicit authorization and review.

## 11. Source

- Notion source：建議的 AI Agent 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- User request：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15。
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- Fetched through Notion connector on 2026-06-14 and 2026-06-17 Asia/Taipei.
