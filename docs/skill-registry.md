# Skill Registry

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件是 Taiwan Jackpot Genius 的 Skill Registry。它集中記錄 Global Skills、Project Skills、repo-local Skills、Memory governance 與候選能力，避免技能與記憶散落在多份文件中而無法治理。

詳細治理規則仍以 `docs/agent-foundation-layer.md` 為準。

## 2. Registry Fields

| Field | Meaning |
| --- | --- |
| `id` | Skill or capability identifier. |
| `scope` | `global`, `project`, or `task`. |
| `status` | `active`, `candidate`, `deprecated`, or `blocked`. |
| `source` | Repo file, local skill path, plugin, external URL, or Notion source. |
| `capability` | Primary use case. |
| `script_risk` | Whether the skill currently includes executable scripts. |
| `review_note` | Current adoption or review note. |

## 3. Global Skills

| id | scope | status | source | capability | script_risk | review_note |
| --- | --- | --- | --- | --- | --- | --- |
| `skill-creator` | global | active | Local Codex system skill + `docs/global-skills-profile.md` | Skill creation and evaluation | none in repo | Always-on concise governance. |
| `find-skills` | global | active | `docs/global-skills-profile.md` | Skill discovery and management | none in repo | External skills require review before adoption. |
| `superpowers-tdd` | global | active | `docs/global-skills-profile.md`, `docs/core-skills-foundation.md` | TDD and quality workflow | none in repo | Use Red -> Green -> Refactor when practical. |
| `jstack-framework` | global | active | `docs/global-skills-profile.md`, `docs/core-skills-foundation.md` | Multi-role review | none in repo | Use selectively based on risk. |
| `review-qa-ship` | global | active | `docs/global-skills-profile.md`, `docs/codex-workflow.md` | Delivery readiness | none in repo | Requires real verification evidence. |
| `security-testing-versioning-registry` | global | active | `docs/global-skills-profile.md` | Security, tests, versioning, registry | none in repo | Baseline governance. |

## 4. Project Skills Documents

| id | scope | status | source | capability | script_risk | review_note |
| --- | --- | --- | --- | --- | --- | --- |
| `project-skills-profile` | project | active | `docs/project-skills-profile.md` | Taiwan Jackpot Genius project context | none | Defines project-level skills and boundaries. |
| `tjg-agent-operating-system` | project | active | `docs/tjg-agent-operating-system.md` | Project-specific skill gate operating system | none | Turns skills into task gates for lottery randomness, data correctness, TDD, ML, security, frontend, and release. |
| `agent-four-layer-skills` | project | active | `docs/agent-four-layer-skills.md` | Skills / tools capability routing | none | Maps work to skill/tool capability layers with extensions; Memory Layer remains above it. |
| `agent-development-workflow` | project | active | `docs/agent-development-workflow.md` | 0-7 phase development workflow | none | Maps request-to-release workflow. |
| `agent-productivity-stack` | project | active | `docs/agent-productivity-stack.md` | Agent operating stack | none | Indexes operating docs, skills, checks, and gates. |
| `tech-radar` | project | active | `docs/tech-radar/` | External Agent infrastructure and tooling intake | none | Radar items are methodology inputs, not automatic tool adoption. |
| `agent-tool-adoption-priority` | project | active | `docs/agent-tool-adoption-priority.md` | Agent tool priority matrix | none | Canonical A/B/Personal Assess adoption priority for CodeGraph, Headroom, CLI-Anything, OpenHuman, and future Agent tools. |
| `agent-memory-layer` | project | active | `docs/agent/memory-layer.md` | Global / Project / Task Memory governance and Dreaming-style consolidation | none | Layer 1 governance; external managed memory tools remain candidate only. |
| `repo-local-project-memory` | project | active | `.agents/memory/project.md` | Taiwan Jackpot Genius project decisions, constraints, pitfalls, and retrieval notes | none | Sanitized project memory committed to repo. |
| `repo-local-task-memory` | project | active | `.agents/memory/tasks/` | Phase and vertical-slice task memory | none | Task handoff files committed only when safe and useful. |
| `adr-agent-001-loop-engineering-governance` | project | active | `docs/adr/ADR-Agent-001-loop-engineering-governance.md` | Formal accepted Loop Engineering methodology decision | none | Governance-first adoption; runner disabled and all loops remain proposed. |
| `adr-agent-003-strategic-trajectory-abstraction` | project | active | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md` | Formal accepted StraTA-inspired Strategy-First Agent methodology decision | none | Methodology only; no RL training, runtime dependency, lottery prediction use, or unattended optimizer. |
| `adr-agent-004-goal-oriented-agent-management` | project | active | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md` | Formal accepted Goal-Oriented Agent Management decision | none | Completion contract only; `/goal` optional and bounded, not unattended automation permission. |
| `strategic-trajectory-abstraction` | project | active | `docs/agent/strategic-trajectory-abstraction.md` | Strategy-first Agent decision governance | none | Adds Strategy Brief, Strategy Revision Gate, and Strategy Self-Review for non-trivial work. |
| `strategy-first-agent-pattern` | project | active | `docs/agent/strategy-first-agent-pattern.md` | Operating protocol for Strategy Brief and self-review | none | Requires strategy before non-trivial execution and review after execution. |
| `strategy-templates` | project | active | `docs/agent/strategy-brief-template.md`, `docs/agent/strategy-self-review-template.md` | Strategy Brief and Strategy Self-Review templates | none | Templates only; no executable artifacts. |
| `goal-oriented-agent-management-layer` | project | active | `docs/agent/goal-oriented-agent-management-layer.md` | Goal Prompt, rubric, iteration policy, stop conditions, and judge governance | none | Active methodology; does not authorize unattended runners or production automation. |
| `goal-prompt-template` | project | active | `docs/agent/goal-prompt-template.md` | Goal Prompt template for durable work | none | Template only; use with `tjg-goal-mode`. |
| `agent-rubrics` | project | active | `docs/agent/rubrics/` | Evidence-based judging rubrics and report template | none | Use with `tjg-rubric-judge`; keep concise to avoid context bloat. |
| `loop-engineering-orchestration-layer` | project | active | `docs/agent/loop-engineering-orchestration-layer.md` | Loop Engineering governance | none | Methodology adopted; no active unattended loops. |
| `loop-registry` | project | active | `docs/agent/loop-registry.md` | Canonical loop status and contract registry | none | All loops currently proposed. |
| `loop-runbook` | project | active | `docs/agent/loop-runbook.md` | Manual PoC, run report, stop flow, retrospective | none | Use before any loop PoC. |
| `loop-safety-policy` | project | active | `docs/agent/loop-safety-policy.md` | Loop limits, forbidden defaults, approvals, audit, kill switch | none | Required for loop promotion. |
| `headroom-context-compression-layer` | project | active | `docs/agent/headroom-context-compression-layer.md` | Candidate governance for context compression and token-cost optimization | external executable risk if installed | Headroom policy adopted as PoC governance; concrete tooling remains candidate. |
| `token-cost-benchmark` | project | active | `docs/engineering/token-cost-benchmark.md` | Benchmark schema for token, latency, quality, retrieval, and safety evidence | none | Required before context compression tooling promotion. |
| `codegraph-codex-workflow` | project | active | `docs/codegraph-codex-workflow.md` | Priority-trial repo intelligence workflow for Codex | external executable risk if installed | Workflow adopted; specific tool install remains gated. |
| `agent-operable-tool-layer` | project | active | `docs/agent-operable-tool-layer.md` | Candidate governance for CLI-Anything-style agent-operable tools | external executable risk if installed | Layer documented; concrete tools remain candidates. |
| `core-skills-foundation` | project | active | `docs/core-skills-foundation.md` | TDD, review, QA, prioritization, architecture governance | none | Engineering protocol. |
| `frontend-design-foundation` | project | active | `docs/frontend-design-foundation.md` | Visual design, UI/UX, design system | none | Frontend design protocol. |
| `content-creation-foundation` | project | active | `docs/content-creation-foundation.md` | Content, translation, publishing packages | none | Draft-only unless explicitly authorized. |
| `security-review-checklist` | project | active | `docs/security-review-checklist.md` | Security and privacy review | none | Checklist for security-sensitive changes. |

## 5. Repo-local Active Skills

| id | scope | status | source | capability | script_risk | review_note |
| --- | --- | --- | --- | --- | --- | --- |
| `tjg-project-planner` | project | active | `.agents/skills/tjg-project-planner/SKILL.md` | PRD, WBS, epic, risk, acceptance planning | none | Text protocol only. |
| `tjg-strategy-planner` | project | active | `.agents/skills/tjg-strategy-planner/SKILL.md` | Strategy Brief before non-trivial work | none | Text protocol only; methodology gate, not runtime automation. |
| `tjg-strategy-self-review` | project | active | `.agents/skills/tjg-strategy-self-review/SKILL.md` | Strategy Self-Review after non-trivial work | none | Text protocol only; requires validation evidence and deviation review. |
| `tjg-goal-mode` | project | active | `.agents/skills/tjg-goal-mode/SKILL.md` | Goal Prompt, completion contract, rubric, iteration policy, stop conditions, human gates | none | Text protocol only; does not authorize unattended automation. |
| `tjg-rubric-judge` | project | active | `.agents/skills/tjg-rubric-judge/SKILL.md` | Evidence-based judge report and Pass / Needs Revision / Blocked / Stop / Escalate decision | none | Text protocol only; requires concrete evidence. |
| `tjg-lottery-domain` | project | active | `.agents/skills/tjg-lottery-domain/SKILL.md` | Lottery rules, validation, result checking, recommendation copy | none | Text protocol with operating-system and expanded Goal-002 result-checking gates. |
| `tjg-data-import-pipeline` | project | active | `.agents/skills/tjg-data-import-pipeline/SKILL.md` | Draw import, CSV/Excel normalization, data quality | none | Text protocol only. |
| `tjg-api-tdd` | project | active | `.agents/skills/tjg-api-tdd/SKILL.md` | FastAPI endpoint TDD and API contract sync | none | Text protocol with operating-system gate. |
| `tjg-ml-backtesting` | project | active | `.agents/skills/tjg-ml-backtesting/SKILL.md` | Recommendations, random baseline, backtesting, metrics | none | Text protocol with operating-system gate. |
| `tjg-frontend-design-system` | project | active | `.agents/skills/tjg-frontend-design-system/SKILL.md` | Tailwind tokens, UI components, responsive design | none | Text protocol with operating-system gate. |
| `tjg-security-privacy-review` | project | active | `.agents/skills/tjg-security-privacy-review/SKILL.md` | Auth, RBAC, PII, OWASP, Agent supply chain | none | Text protocol with operating-system gate. |
| `tjg-release-check` | project | active | `.agents/skills/tjg-release-check/SKILL.md` | Release, merge, deploy, rollback, readiness | none | Text protocol with operating-system gate. |
| `tjg-content-writer` | project | active | `.agents/skills/tjg-content-writer/SKILL.md` | Product copy, education, responsible gaming, drafts | none | Text protocol only. |
| `tjg-context-budget` | project | active | `.agents/skills/tjg-context-budget/SKILL.md` | Context budget, large output triage, summarization/compression decisions | none | Text protocol only; protects no-compression zones before any Headroom use. |
| `tjg-headroom-evaluation` | project | active | `.agents/skills/tjg-headroom-evaluation/SKILL.md` | Headroom source review, PoC gate, Windows test matrix, adoption decision | none | Text protocol only; does not authorize installation by itself. |
| `tjg-token-cost-benchmark` | project | active | `.agents/skills/tjg-token-cost-benchmark/SKILL.md` | Token/cost/latency/quality benchmark for context optimization | none | Text protocol only; required before promoting compression tooling. |
| `tjg-loop-engineering` | project | active | `.agents/skills/tjg-loop-engineering/SKILL.md` | Loop design, stop conditions, safety limits, human approval gates, audit/rollback planning | none | Text protocol only; does not authorize running unattended loops. |

## 6. Candidate Skills

| id | scope | status | source | capability | script_risk | review_note |
| --- | --- | --- | --- | --- | --- | --- |
| `fastapi-vertical-slice` | project | candidate | `docs/core-skills-foundation.md` | Repeatable backend vertical slice creation | none | Promote only after repeated workflow. |
| `api-contract-sync` | project | candidate | `docs/project-skills-profile.md` | API docs and TypeScript schema synchronization | none | Currently handled by `tjg-api-tdd`. |
| `lottery-result-checking` | project | candidate | `docs/project-skills-profile.md`, `docs/core-user-flows.md` | Recommendation result checking and prize tier logic | none | Promote after implementation slice. |
| `content-to-publishing-package` | task | candidate | `docs/content-creation-foundation.md` | Draft-only publication packages | possible future scripts | External publishing remains blocked without authorization. |
| `codegraph-tooling` | project | candidate | `https://github.com/colbymchenry/codegraph`, `docs/codegraph-codex-workflow.md`, `docs/agent-tool-adoption-priority.md` | Local repo knowledge graph and MCP context for Codex | yes, external CLI / MCP | A-level priority trial only; requires version pin, telemetry decision, MCP review, and local evaluation before active use. |
| `headroom-tooling` | project | candidate | `https://github.com/chopratejas/headroom`, `https://pypi.org/project/headroom-ai/`, `docs/agent/headroom-context-compression-layer.md` | Local context compression through proxy, SDK, MCP, wrap, memory, and retrieval | yes, external CLI / SDK / MCP / cache | A-level priority PoC candidate; not installed; requires version pin, telemetry/cache review, Windows reliability test, benchmark, and rollback before active use. |
| `managed-dreaming-memory` | project | candidate | `https://platform.claude.com/docs/en/managed-agents/dreams`, `docs/agent/memory-layer.md` | Managed memory-store consolidation inspired by Dreaming | external API / memory store risk if adopted | Not installed or enabled; current implementation is repo-local Markdown memory only. Requires API, retention, privacy, cost, and rollback review before use. |
| `cli-anything-tooling` | project | candidate | `https://github.com/HKUDS/CLI-Anything`, `docs/agent-operable-tool-layer.md`, `docs/agent-tool-adoption-priority.md` | Agent-native CLI harnesses for GUI / desktop / document / creative tools | yes, external CLI / generated harnesses | B-level sandbox candidate; no autonomous CLI-Hub install, no production/member/admin data, no external publishing, requires script and artifact review. |
| `openhuman-personal-context-assistant` | task | candidate | Notion priority source, `docs/agent-tool-adoption-priority.md` | Personal knowledge base and developer context assistant | possible external desktop / memory tooling | Personal Assess only; not a team standard, no official data, no secrets, no member data, no production context, no authenticated browser sessions by default. |
| `tjg-loop-runner` | project | candidate | `docs/agent/loop-runbook.md` | Controlled execution protocol for allowlisted loop PoCs | possible future scripts/connectors | Do not create until at least one manual PoC proves the runbook. |
| `tjg-loop-safety-review` | project | candidate | `docs/agent/loop-safety-policy.md` | Dedicated safety review for active loop promotion | none | Currently handled by `tjg-loop-engineering` and `tjg-security-privacy-review`. |
| `tjg-loop-retrospective` | project | candidate | `docs/agent/loop-runbook.md` | Loop run retrospective and improvement decision protocol | none | Promote only after repeated PoC runs. |

## 7. Adoption Rules

- Active repo-local skills may not contain executable scripts unless safety review is documented.
- External skills require source, license, version or commit, script review, and evaluation before active status.
- Deprecated skills must retain migration notes.
- Update this registry when `.agents/memory`, `.agents/skills`, skill docs, external memory stores, or external skill adoption changes.

## 7.1 External Skill Radar -- Not Installed

This section records external or externally inspired skill categories from
`docs/tech-radar/2026-eight-core-ai-productivity-skills.md`.

No external skill listed here is installed. No external skill script has been
executed. No automation, production workflow, production database access,
external publishing, or secret access is enabled by this radar.

| Ring | Skill / capability | Registry position | Governance note |
| --- | --- | --- | --- |
| Adopt | Internal project-specific skills | Already active under `.agents/skills` | Adopt internal, text-only TJG skills that match repeated project workflows. |
| Adopt | Skill Creator | Active as governed practice | Use for project-owned skill extraction only after repeated, verified workflow evidence. |
| Trial | Superpowers-style TDD | Methodology inspiration only | Current TJG equivalent is `tjg-api-tdd` plus `docs/core-skills-foundation.md`; do not install external Superpowers without review. |
| Trial | GStack-style review | Methodology inspiration only | Current TJG equivalent is Jstack/review/QA/ship governance; do not install external GStack without review. |
| Trial | Frontend Design inspiration | Project protocol already active | Current TJG equivalent is `tjg-frontend-design-system` plus `docs/frontend-design-foundation.md`; no external install. |
| Watch | Skill Search / Skill Discovery | Governed discovery only | Search is allowed; auto-install is forbidden. |
| Watch | NotebookLM-style knowledge workflow | Radar only | No external knowledge upload or integration without privacy/security review. |
| Watch | Baoyu content / visual skills | Radar only | Draft-only ideas; no external publishing, platform connection, or generated scripts by default. |
| Watch | UIUX Pro Max | Radar only | Extract project-specific design review principles only when a concrete workflow repeats. |
| Avoid | Auto-installed unreviewed skills | Blocked by default | Requires human approval, source/license/version/script review, and rollback plan before trial. |
| Avoid | Production-mutating skills | Blocked by default | No production secrets, production DB access, external publishing, notifications, deploys, or member-data access by default. |

## 8. Source

- Notion source：建議的 AI Agent 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9`
- Notion source：AI Agent 頂級生產力簡報，`https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- User request：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15。
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- Related registry source：`docs/agent-foundation-layer.md`
