# AI Agent Productivity Stack

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的 AI Agent productivity stack。它不是新流程，而是把 Agent 長期協作所需的記憶、指令、skills、文件、檢查、registry 與交付門檻整理成一個操作索引。

## 2. Stack Layers

| Layer | Artifact | Purpose |
| --- | --- | --- |
| Memory layer | `docs/agent/memory-layer.md`, `.agents/memory/` | Layer 1 project / task memory governance, Dreaming-style consolidation, and reusable lessons before skill selection。 |
| Operating rules | `AGENTS.md` | Agent 每次工作前的最高層 repo guidance。 |
| Strategy-first decisions | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, `docs/agent/strategy-brief-template.md`, `docs/agent/strategy-self-review-template.md` | StraTA-inspired Strategy Brief, Strategy Revision Gate, and Strategy Self-Review before and after non-trivial work。 |
| Goal-oriented management | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`, `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, `docs/agent/rubrics/` | Goal Prompt, rubric judge, iteration policy, stop conditions, and evidence-based completion contracts for durable work。 |
| Development operating system | `docs/tjg-agent-operating-system.md` | 將 skills 轉成 Taiwan Jackpot Genius 的任務 gates。 |
| Development workflow | `docs/agent-development-workflow.md` | 0 到 7 階段開發流程。 |
| CodeGraph workflow | `docs/codegraph-codex-workflow.md` | Priority-trial repo intelligence workflow for Codex exploration and impact analysis。 |
| Codex workflow | `docs/codex-workflow.md` | 任務模板、本機指令、檢查流程與 commit 規則。 |
| Skill governance | `docs/agent-foundation-layer.md` | Skill Creator、Find Skills、registry、evaluation 與 governance。 |
| Skills / tools routing | `docs/agent-four-layer-skills.md` | Skills Layer 與 Tools Layer 的 capability routing；原四層技能基線保留為 execution routing。 |
| Skill scope | `docs/global-skills-profile.md`, `docs/project-skills-profile.md` | 決定哪些 skills 是 global、project、task scope。 |
| Repo-local skills | `.agents/skills` | Taiwan Jackpot Genius active Project Skills。 |
| Skill registry | `docs/skill-registry.md` | Active/candidate/deprecated skill index。 |
| Security review | `docs/security-review-checklist.md` | Auth、RBAC、PII、OWASP、Agent supply chain 與 deployment review checklist。 |
| Tech radar | `docs/tech-radar/` | External Agent infrastructure, tooling, and methodology intake。 |
| Tool adoption priority | `docs/agent-tool-adoption-priority.md` | CodeGraph、CLI-Anything、OpenHuman 與 future Agent tools 的 A/B/Personal Assess priority matrix。 |
| Context compression | `docs/agent/headroom-context-compression-layer.md`, `docs/engineering/token-cost-benchmark.md` | Headroom PoC governance, context budget policy, token-cost benchmark schema。 |
| Loop engineering | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, `docs/agent/loop-safety-policy.md` | Formal Loop Engineering adoption decision, recurring Agent loop design, registry, runbook, stop conditions, safety limits, and audit policy。 |
| Agent operable tools | `docs/agent-operable-tool-layer.md` | Candidate layer for CLI-Anything-style reviewed CLI operation of GUI / desktop / document tools。 |
| First batch tasks | `docs/agent-first-batch-tasks.md` | Initial Agent infrastructure implementation checklist。 |
| Verification | `scripts/codex-check.ps1`, `scripts/verification-evidence.ps1`, `docs/verification/README.md` | lint、type check、unit test、coverage summary、migration check、security/dependency scan、traceable evidence skeleton。 |
| Project state | `docs/project-state/2026-06-17-progress-and-governance.md`, `docs/99-project-state.md` | Dated cross-tool state snapshot plus rolling detailed project state。 |
| Product source | `docs/development-plan-v1.0.md`, `docs/prd.md`, `docs/user-roles.md`, `docs/core-user-flows.md`, `docs/feature-specifications.md`, `docs/information-architecture.md` | Development plan, product scope, roles, user flows, feature specs, and IA。 |
| WBS source | `docs/wbs-numbering-policy.md`, `docs/wbs-master-backlog.md`, `docs/wbs-00-completion-report.md`, `docs/wbs-01-completion-report.md`, `docs/wbs-epics.md`, `docs/10-wbs.md` | Numbering policy, Master backlog, WBS closure reports, epic backlog, and execution log。 |
| Architecture source | `docs/02-architecture.md`, `docs/03-data-model.md`, `docs/04-api-contract.md` | Architecture, data model, and API contract。 |

## 3. Default Agent Sequence

1. Read `AGENTS.md`.
2. Read `.agents/memory/project.md` and the relevant `.agents/memory/tasks/*.md`.
3. Check `git status --short --branch`.
4. Apply `docs/tjg-agent-operating-system.md` to select the smallest useful skill gates.
5. Identify the workflow phase in `docs/agent-development-workflow.md`.
6. For non-trivial work, use `tjg-strategy-planner` and create a Strategy Brief before selecting tools or editing files.
7. For long-running, high-impact, loop-backed, automation-adjacent, worktree-backed, security-sensitive, release-sensitive, or governance-changing work, use `tjg-goal-mode` and create a Goal Prompt with rubric and stop conditions.
8. Check `docs/agent-tool-adoption-priority.md` before any external Agent tool is promoted, installed, or trialed.
9. If large logs, JSON, CSV reports, MCP outputs, or context compression are involved, apply `docs/agent/headroom-context-compression-layer.md` and `tjg-context-budget`.
10. If recurring automation, heartbeat checks, or repeated Agent loops are involved, apply `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-safety-policy.md`, and `tjg-loop-engineering`.
11. If CodeGraph is installed and approved, use `docs/codegraph-codex-workflow.md` for cross-file impact analysis.
12. If external CLI / GUI tooling is involved, apply `docs/agent-operable-tool-layer.md`.
13. Select relevant repo-local skills from `.agents/skills`.
14. Read the smallest relevant WBS, product, architecture, or domain docs.
15. Implement the narrowest useful slice.
16. Run required checks.
17. For Goal Mode, loop PoC, release-sensitive, or high-impact work, use `tjg-rubric-judge` against the selected rubric.
18. For non-trivial work, run Strategy Self-Review.
19. Update memory, docs, WBS, and project state when behavior, workflow, or phase state changes.
20. Commit coherent changes.

## 4. Escalation Rules

- Ambiguous product scope：use `tjg-project-planner`.
- Non-trivial implementation, governance, loop, tool, ML, security, release, WBS, or cross-module work：use `tjg-strategy-planner` before execution and `tjg-strategy-self-review` after execution.
- Long-running, high-impact, worktree-backed, loop-backed, automation-adjacent, release-sensitive, or governance-changing work：use `tjg-goal-mode` before execution and `tjg-rubric-judge` before final handoff or checkpoint closure.
- Lottery rules or recommendation copy：use `tjg-lottery-domain`.
- API behavior：use `tjg-api-tdd`.
- Data import：use `tjg-data-import-pipeline`.
- ML/backtesting：use `tjg-ml-backtesting`.
- Frontend UI：use `tjg-frontend-design-system`.
- Auth/privacy/admin/external APIs/deployment：use `tjg-security-privacy-review`.
- Large logs/JSON/CSV/MCP outputs/context pressure：use `tjg-context-budget`.
- Headroom evaluation：use `tjg-headroom-evaluation`.
- Token or cost claims：use `tjg-token-cost-benchmark`.
- Loop design, heartbeat automation, recurring Agent workflow, or stop-condition review：use `tjg-loop-engineering`.
- Release/merge/deploy：use `tjg-release-check`.
- Product copy/content/release notes：use `tjg-content-writer`.

## 5. Maintenance

- Add new skills to `.agents/skills` only after defining trigger conditions, prohibited behavior, and validation gates.
- Add stable project lessons to `.agents/memory/project.md` before creating new skills.
- Add or update task memory under `.agents/memory/tasks/` when a phase, vertical slice, or WBS stream reaches a useful handoff point.
- Keep `docs/agent/memory-layer.md` synchronized with Global / Project / Task Memory policy and Dreaming-style consolidation rules.
- Add executable skill scripts only after safety review.
- Keep `docs/skill-registry.md` synchronized with `.agents/skills`.
- Review this stack when Codex runtime, plugins, CI, deployment, or security policy changes.
- Add tech radar notes under `docs/tech-radar/` when external Agent tools or methodology sources may affect project workflow.
- Keep `docs/agent-tool-adoption-priority.md` synchronized with tool status, trial timing, allowed use cases, prohibited use cases, and Skill Registry entries.
- Keep `docs/agent/headroom-context-compression-layer.md` synchronized with Headroom source, package version, Windows issue status, cache/telemetry policy, and PoC evidence.
- Keep `docs/engineering/token-cost-benchmark.md` synchronized with benchmark fields before promoting context compression workflows.
- Keep `docs/agent/strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, and `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md` synchronized when strategy-first rules, templates, or repo-local strategy skills change.
- Keep `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, `docs/agent/rubrics/`, and `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md` synchronized when Goal Prompt, rubric, `/goal`, or judge rules change.
- Keep `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, and `docs/agent/loop-safety-policy.md` synchronized when loops move from `proposed` to `approved-for-poc`, `active`, `paused`, `disabled`, or `rejected`.
- Keep `docs/codegraph-codex-workflow.md` synchronized with CodeGraph trial status, telemetry policy, version pinning, and evaluation results.
- Keep `docs/agent-operable-tool-layer.md` synchronized with CLI-Anything / CLI-Hub candidate status, allowed use cases, denied use cases, and trial evidence.

## 6. Source

- Notion source：建議的 AI Agent 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9`
- Notion source：建議新增到 WBS 的 Epics，`https://app.notion.com/p/37dbaa9ca5ec80128160fb311d1b7974`
- Notion source：AI Agent 頂級生產力簡報，`https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- User request：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15。
- Reference：Anthropic Dreams documentation, `https://platform.claude.com/docs/en/managed-agents/dreams`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
