# Taiwan Jackpot Genius WBS Epics

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件將 Notion「建議新增到 WBS 的 Epics」整理為 repo 內的 Epic backlog。它補在 `docs/wbs-master-backlog.md` 之上，用來把跨 WBS 的 Agent、Skill、治理與交付能力拆成可追蹤的 Epic。

WBS 保存完整工作分解；Epic 保存可交付的主題型成果。後續拆 Issue 或 milestone 時，應同時標註：

- Master WBS ID，例如 `WBS-16.03`。
- Epic ID，例如 `EPIC-021`。
- 若已進入實作，補上 implementation slice。Master WBS ID 必須遵守 `docs/wbs-numbering-policy.md`；不得把 legacy Backend API `WBS-02.x` 當作新 Epic mapping。

## 2. Status Legend

| Status | Meaning |
| --- | --- |
| Done | 主要交付物已落地，且有 repo 文件或檢查流程可追蹤。 |
| Partial | 已完成基礎能力，但仍有明確治理、工具或流程缺口。 |
| Planned | 尚未開始，或只存在高層規劃。 |

## 3. Epic Summary

| Epic | Title | Status | Master WBS Mapping | Primary Artifacts |
| --- | --- | --- | --- | --- |
| EPIC-019 | AI Agent Productivity Stack | Done | WBS-00.15, WBS-16.02, WBS-16.03 | `docs/agent-productivity-stack.md`, `docs/agent-development-workflow.md`, `docs/skill-registry.md`, `docs/security-review-checklist.md`, `docs/agent-first-batch-tasks.md` |
| EPIC-020 | Project-specific Codex Skills | Done | WBS-00.13, WBS-16.01, WBS-16.03 | `.agents/skills`, `docs/project-skills-profile.md`, `docs/skill-registry.md`, `docs/agent-first-batch-tasks.md` |
| EPIC-021 | Agent Security & Skill Governance | Partial | WBS-00.06, WBS-00.15, WBS-08.01, WBS-08.07, WBS-16.02, WBS-16.03 | `docs/agent-foundation-layer.md`, `docs/security-review-checklist.md`, `docs/skill-registry.md`, `scripts/codex-check.ps1`, `docs/agent-first-batch-tasks.md` |
| EPIC-022 | Codebase Intelligence with CodeGraph | Partial | WBS-00.22, WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/codegraph-codex-workflow.md`, `docs/tech-radar/2026-week115-agent-infra.md`, `docs/security-review-checklist.md`, `.gitignore` |
| EPIC-023 | Agent Operable Tool Layer | Partial | WBS-00.23, WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent-operable-tool-layer.md`, `docs/security-review-checklist.md`, `docs/skill-registry.md`, `.gitignore` |
| EPIC-024 | Agent Tool Adoption Priority Matrix | Done | WBS-00.24, WBS-16.02, WBS-16.03 | `docs/agent-tool-adoption-priority.md`, `docs/skill-registry.md`, `docs/tech-radar/2026-week115-agent-infra.md`, `docs/security-review-checklist.md` |
| EPIC-031 | Context Budgeting & Token Cost Optimization | Partial | WBS-00.25, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent/headroom-context-compression-layer.md`, `docs/engineering/token-cost-benchmark.md`, `.agents/skills/tjg-context-budget` |
| EPIC-032 | Headroom PoC & Evaluation | Planned | WBS-08.01, WBS-14.07, WBS-16.03 | `docs/agent/headroom-context-compression-layer.md`, `.agents/skills/tjg-headroom-evaluation`, `.gitignore` |
| EPIC-033 | Agent Context Observability | Planned | WBS-14.07, WBS-16.02, WBS-16.03 | `docs/engineering/token-cost-benchmark.md`, `.agents/skills/tjg-token-cost-benchmark` |
| EPIC-034 | Agent Memory Layer | Done | WBS-00.26, WBS-16.02, WBS-16.03 | `docs/agent/memory-layer.md`, `.agents/memory/`, `docs/skill-registry.md`, `docs/security-review-checklist.md` |
| EPIC-035 | Loop Engineering Orchestration Layer | Done | WBS-00.27, WBS-00.28, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md`, `.agents/skills/tjg-loop-engineering` |
| EPIC-036 | Safe Agent Loop PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md` |
| EPIC-037 | Loop Safety & Audit System | Planned | WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent/loop-safety-policy.md`, future audit tables |
| EPIC-038 | Strategic Trajectory Abstraction for Agent Decisions | Done | WBS-00.31, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md` |
| EPIC-039 | StraTA-Inspired Project Skills | Done | WBS-00.31, WBS-16.01, WBS-16.03 | `.agents/skills/tjg-strategy-planner`, `.agents/skills/tjg-strategy-self-review`, `docs/skill-registry.md` |
| EPIC-040 | Strategy-First Loop PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent/loop-runbook.md`, `docs/agent/loop-registry.md`, future run reports |
| EPIC-041 | Goal-Oriented Agent Management | Done | WBS-00.32, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`, `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md` |
| EPIC-042 | Rubric-Based Agent Evaluation | Done | WBS-00.32, WBS-14.07, WBS-16.02, WBS-16.03 | `docs/agent/rubrics/`, `.agents/skills/tjg-rubric-judge`, `docs/skill-registry.md` |
| EPIC-043 | Goal Mode PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 | Future Goal Prompt run reports and judge reports |

## 4. EPIC-019：AI Agent Productivity Stack

Goal:

- 建立 Taiwan Jackpot Genius 的 Agent 操作索引，讓 Codex 能在每次任務中找到正確的 workflow、skills、source docs、checks 與交付 gates。

Non-goals:

- 不把所有技能細節塞進常駐上下文。
- 不用 productivity stack 取代 `AGENTS.md`、WBS 或 project-specific skills。

Deliverables:

| Item | Status | Repo Mapping |
| --- | --- | --- |
| 建立 `docs/agent-productivity-stack.md`。 | Done | `docs/agent-productivity-stack.md` |
| 建立 skill registry。 | Done | `docs/skill-registry.md` |
| 建立第三方 skill 審核流程。 | Done | `docs/agent-foundation-layer.md`, `docs/security-review-checklist.md` |
| 建立 Codex 使用規範。 | Done | `AGENTS.md`, `docs/codex-workflow.md` |
| 建立 agent workflow checklist。 | Done | `docs/agent-development-workflow.md`, `scripts/codex-check.ps1` |

Acceptance criteria:

- Agent 可從單一索引找到工作流、skills、WBS、產品文件、架構文件與檢查腳本。
- 新增或變更 skills 時需同步 registry 與 WBS 狀態。
- 每次交付前可使用 `scripts/codex-check.ps1` 作為本機檢查入口。
- 第一批 Agent implementation tasks 可由 `docs/agent-first-batch-tasks.md` 回溯。

## 5. EPIC-020：Project-specific Codex Skills

Goal:

- 建立 Taiwan Jackpot Genius 專案專屬的 repo-local skills，讓 lottery domain、API TDD、資料匯入、ML/backtesting、frontend design、security、release 與內容工作有穩定協作規則。

Non-goals:

- 不把本專案品牌、合規、彩券 domain 規則提升為 Global Skills。
- 不在初始版本加入 executable scripts。

Deliverables:

| Skill | Status | Repo Mapping |
| --- | --- | --- |
| `tjg-project-planner` | Done | `.agents/skills/tjg-project-planner/SKILL.md` |
| `tjg-lottery-domain` | Done | `.agents/skills/tjg-lottery-domain/SKILL.md` |
| `tjg-data-import-pipeline` | Done | `.agents/skills/tjg-data-import-pipeline/SKILL.md` |
| `tjg-api-tdd` | Done | `.agents/skills/tjg-api-tdd/SKILL.md` |
| `tjg-ml-backtesting` | Done | `.agents/skills/tjg-ml-backtesting/SKILL.md` |
| `tjg-frontend-design-system` | Done | `.agents/skills/tjg-frontend-design-system/SKILL.md` |
| `tjg-security-privacy-review` | Done | `.agents/skills/tjg-security-privacy-review/SKILL.md` |
| `tjg-release-check` | Done | `.agents/skills/tjg-release-check/SKILL.md` |
| `tjg-content-writer` | Done | `.agents/skills/tjg-content-writer/SKILL.md` |

Acceptance criteria:

- 每個 repo-local skill 具備 `name`、`description`、觸發條件、流程與禁止事項。
- `docs/skill-registry.md` 登錄所有 active repo-local skills。
- 初始 repo-local skills 不包含 executable scripts；若未來加入 scripts，需先通過 EPIC-021 的審核。

## 6. EPIC-021：Agent Security & Skill Governance

Goal:

- 建立 Agent skill supply-chain、外部技能、scripts、secrets、版本與操作紀錄的安全治理能力，避免未審查技能或腳本破壞專案安全邊界。

Non-goals:

- 不自動安裝第三方 skills。
- 不允許未經審查的 scripts 存取 secrets、刪除資料、改寫 git history 或連線未知服務。

Deliverables:

| Item | Status | Repo Mapping / Gap |
| --- | --- | --- |
| 建立第三方技能 allowlist。 | Partial | Active skills registered in `docs/skill-registry.md`; explicit allowlist policy remains planned. |
| 建立第三方技能 denylist。 | Planned | Needs explicit denylist section or policy file. |
| 建立技能版本鎖定。 | Partial | Registry has version/source fields in `docs/agent-foundation-layer.md`; enforcement remains planned. |
| 建立技能審核 checklist。 | Done | `docs/security-review-checklist.md`, `docs/agent-foundation-layer.md` |
| 建立禁止執行未審核 scripts 規則。 | Done | `AGENTS.md`, `docs/skill-registry.md`, `docs/security-review-checklist.md` |
| 建立 secrets 掃描。 | Partial | Current checks include Bandit and dependency scans; dedicated secrets scanner remains planned. |
| 建立 agent 操作紀錄。 | Partial | `docs/10-wbs.md` and `docs/99-project-state.md` record major changes; structured operation log remains planned. |

Acceptance criteria:

- 所有 active / candidate / deprecated / blocked skills 都有 registry entry。
- 外部 skill 需記錄 source、license、version 或 commit、script risk、evaluation 與 review note。
- 含 scripts 的 skill 在採用前需完成安全審查並記錄結果。
- 本機檢查流程需包含 dependency/security scan；dedicated secrets scan 納入後，需加入 `scripts/codex-check.ps1`。
- Agent 操作紀錄需能回溯重大 skill、workflow、security policy 變更。

Risks:

- 外部 skills 若未鎖定版本，後續內容變更可能引入 supply-chain risk。
- 若 allowlist / denylist 只存在於敘述文件，執行時仍可能被人工漏判。
- secrets scanning 尚未獨立落地前，憑證外洩風險只能由規則與現有 security scan 部分降低。

Suggested next tasks:

1. 建立明確的 skill allowlist / denylist policy section。
2. 為 external skill registry 加入 version / commit lock 欄位的必填規則。
3. 評估並加入 dedicated secrets scan，例如 gitleaks 或 trufflehog。
4. 建立 `docs/agent-operation-log.md` 或等價的結構化操作紀錄。

## 7. EPIC-022：Codebase Intelligence with CodeGraph

Goal:

- 將 CodeGraph-style repository intelligence 納入 Codex 開發工作流，讓 Agent 在大型 monorepo 中先建立可查詢的本地 code graph，再進行跨檔 impact analysis、route tracing、service dependency tracing 與 test selection。

Non-goals:

- 不在未審查前安裝或執行外部 CLI / MCP server。
- 不將 CodeGraph output 視為最終真相。
- 不索引 secrets、會員資料、production dumps 或未授權 source documents。

Deliverables:

| Item | Status | Repo Mapping / Gap |
| --- | --- | --- |
| CodeGraph Codex workflow 文件。 | Done | `docs/codegraph-codex-workflow.md` |
| 技術雷達升級為 priority trial。 | Done | `docs/tech-radar/2026-week115-agent-infra.md` |
| `.codegraph/` Git ignore。 | Done | `.gitignore` |
| Skill Registry 登錄 workflow 與 candidate tooling。 | Done | `docs/skill-registry.md` |
| Security review checklist 補強 CodeGraph gate。 | Done | `docs/security-review-checklist.md` |
| Version pin / commit lock。 | Planned | Required before install. |
| Telemetry policy execution。 | Planned | Disable or explicitly approve before install. |
| MCP config review。 | Planned | Review generated config before enabling. |
| Representative TJG evaluation。 | Planned | Compare with / without CodeGraph on API route, draw history, stats/recommendation impact tasks. |

Acceptance criteria:

- CodeGraph-style workflow is documented in the Codex development sequence.
- Concrete CodeGraph tooling remains candidate until source, license, version, telemetry, MCP config, local-only scope, ignore rules, evaluation, and rollback are complete.
- `.codegraph/` is ignored.
- Trial results must show actual benefit on Taiwan Jackpot Genius tasks before promoting tooling to active.

Risks:

- External executable and MCP configuration may alter Agent behavior globally if not reviewed.
- Telemetry is available in the upstream tool and must be explicitly disabled or approved.
- Stale or incomplete graph output can mislead edits if not verified against source.

Suggested next tasks:

1. Pin CodeGraph version or commit for TJG trial.
2. Review install and MCP config diff in a non-sensitive local environment.
3. Disable or explicitly approve telemetry.
4. Run representative API impact-analysis trial and record results.

## 8. EPIC-023：Agent Operable Tool Layer

Goal:

- 建立 Agent 可操作工具層候選治理，讓 CLI-Anything / CLI-Hub / generated harnesses 這類工具能在安全審查後用於本地開發輔助，而不是讓 Codex 直接自動安裝或操作未知軟體。

Non-goals:

- 不安裝 CLI-Anything、CLI-Hub 或 Codex skill。
- 不允許自動安裝未知 CLI-Hub package。
- 不操作 production、admin、member data、secrets、authenticated browser sessions 或外部發布平台。

Deliverables:

| Item | Status | Repo Mapping / Gap |
| --- | --- | --- |
| Agent 可操作工具層治理文件。 | Done | `docs/agent-operable-tool-layer.md` |
| CLI-Anything / GUI-to-CLI 技術雷達候選狀態。 | Done | `docs/tech-radar/2026-week115-agent-infra.md` |
| Skill Registry 登錄 governance document 與 candidate tooling。 | Done | `docs/skill-registry.md` |
| Security review checklist 補強 CLI-Anything / CLI-Hub gate。 | Done | `docs/security-review-checklist.md` |
| Local/generated CLI state ignore。 | Done | `.gitignore` |
| First sandbox trial。 | Planned | Suggested: LibreOffice report export with non-sensitive local source. |
| Generated harness review template。 | Planned | Needed before any generated CLI is used beyond throwaway tests. |

Acceptance criteria:

- CLI-Anything-style tools remain candidates until source, license, version, script, sandbox, filesystem/network scope, artifact, and rollback review pass.
- Codex cannot autonomously install unknown CLI-Hub packages by default.
- Initial trials are restricted to non-sensitive local development-support artifacts.
- Generated outputs are inspected before use or publication.

Risks:

- CLI-Hub packages may execute external installers or operate real desktop/backend software.
- Generated harnesses can write files, call networks, or mutate app state if scope is not constrained.
- Browser or SaaS harnesses can cross compliance boundaries if used on authenticated sessions or external platforms.

Suggested next tasks:

1. Define a generated harness review template.
2. Run a sandboxed LibreOffice report-export trial with non-sensitive local input.
3. Record installed packages, generated files, outputs, cleanup commands, and residual risk.

## 9. EPIC-024：Agent Tool Adoption Priority Matrix

Goal:

- 將 CodeGraph、CLI-Anything、OpenHuman 的導入優先級轉成可治理、可追蹤、可同步的 project decision matrix。

Non-goals:

- 不安裝或執行任何外部工具。
- 不把 personal context assistant 類工具列為團隊標準。
- 不讓 candidate tooling 繞過 security review、Skill Registry 或 WBS 狀態。

Deliverables:

| Item | Status | Repo Mapping / Gap |
| --- | --- | --- |
| Agent tool adoption priority matrix。 | Done | `docs/agent-tool-adoption-priority.md` |
| CodeGraph A-level priority trial decision。 | Done | `docs/codegraph-codex-workflow.md`, `docs/skill-registry.md` |
| CLI-Anything B-level sandbox candidate decision。 | Done | `docs/agent-operable-tool-layer.md`, `docs/skill-registry.md` |
| OpenHuman personal-assess only decision。 | Done | `docs/agent-tool-adoption-priority.md`, `docs/security-review-checklist.md` |
| Tech radar priority overlay。 | Done | `docs/tech-radar/2026-week115-agent-infra.md` |
| WBS / project state synchronization。 | Done | `docs/10-wbs.md`, `docs/wbs-master-backlog.md`, `docs/99-project-state.md` |

Acceptance criteria:

- CodeGraph is clearly marked A-level priority trial and remains gated before active tooling.
- CLI-Anything is clearly marked B-level sandbox candidate and deferred from MVP-critical scope.
- OpenHuman is clearly marked personal-assess only and blocked from official data, secrets, member data, production context, and authenticated sessions by default.
- No external tooling is installed or executed as part of this epic.

## 10. EPIC-031：Context Budgeting & Token Cost Optimization

Goal:

- 建立大型 logs、JSON、CSV、MCP outputs、長對話與 token/cost pressure 的上下文治理規則，避免 Agent 因上下文膨脹而丟失關鍵資訊或浪費成本。

Non-goals:

- 不安裝 Headroom。
- 不壓縮法律、隱私、資安、raw lottery data、secrets、member data 或 production data。
- 不以外部 savings claims 作為本專案採用依據。

Deliverables:

| Item | Status | Repo Mapping / Gap |
| --- | --- | --- |
| Context compression governance document。 | Done | `docs/agent/headroom-context-compression-layer.md` |
| Token-cost benchmark schema。 | Done | `docs/engineering/token-cost-benchmark.md` |
| Context budget repo-local skill。 | Done | `.agents/skills/tjg-context-budget/SKILL.md` |
| Headroom evaluation repo-local skill。 | Done | `.agents/skills/tjg-headroom-evaluation/SKILL.md` |
| Token benchmark repo-local skill。 | Done | `.agents/skills/tjg-token-cost-benchmark/SKILL.md` |
| Real 10-task benchmark evidence。 | Planned | Required before active tooling promotion. |

## 11. EPIC-032：Headroom PoC & Evaluation

Goal:

- 評估 Headroom 是否適合 Taiwan Jackpot Genius 的 Codex 長任務、logs、tool outputs、data import reports、ML/backtesting reports 與 MCP outputs。

Non-goals:

- 不把 Headroom 設為 default Codex routing。
- 不進 production runtime。
- 不允許 remote install scripts、未審查 MCP config、未受控 proxy routing 或 governance-file auto rewrite。

Acceptance criteria:

- Source、license、version、package identity、telemetry、cache/store、runtime assets、rollback path 都被記錄。
- Windows PowerShell、path with spaces、大 JSON、MCP stdio、proxy mode、SDK mode、retrieve、timeout handling 都被測試。
- Protected fields 可保留或 retrieve。
- `docs/engineering/token-cost-benchmark.md` 有代表性任務結果。
- Security review 無 high-severity unresolved issue。

## 12. EPIC-033：Agent Context Observability

Goal:

- 建立 Agent 任務的 token usage、compression ratio、latency、retrieval、false omission 與 protected-field preservation 觀測紀錄。

Initial scope:

- 先用文件化 benchmark schema，不建立 dashboard 或 runtime instrumentation。
- 後續若有 Headroom PoC 成功，再評估 weekly token report、context bloat alert 與 CodeGraph / MCP 工具使用紀錄關聯。

Acceptance criteria:

- 任務能記錄 token before/after、compression ratio、latency、retrieval count、critical info preserved、false omission count 與 adoption decision。
- 失敗案例與不壓縮決策與成功節省案例同等重要。

## 13. EPIC-034：Agent Memory Layer

Goal:

- 建立 Memory-first Codex Agent 架構，讓專案經驗能在 Global / Project / Task scope 中安全沉澱與複用。

Initial scope:

- 只落地 repo-local Markdown memory governance。
- 不啟用外部 managed memory store、Dreaming API 或自動覆寫工具。
- 不把 secrets、個資、raw official lottery data 或未審核商業資訊保存到 committed memory。

Deliverables:

| Item | Status | Repo Mapping |
| --- | --- | --- |
| 建立 Memory Layer governance。 | Done | `docs/agent/memory-layer.md` |
| 建立 Project Memory。 | Done | `.agents/memory/project.md` |
| 建立 Task Memory baseline。 | Done | `.agents/memory/tasks/phase-0-project-foundation.md` |
| 同步 AGENTS、workflow、registry、安全檢查與 WBS。 | Done | `AGENTS.md`, `docs/codex-workflow.md`, `docs/skill-registry.md`, `docs/security-review-checklist.md`, `docs/10-wbs.md` |

Acceptance criteria:

- Agent 架構清楚升級為 Layer 1 Memory、Layer 2 Skills、Layer 3 Tools、Layer 4 Agents、Layer 5 Projects。
- Project / Task Memory 有明確讀取順序、資料安全邊界與更新規則。
- Managed Dreaming / external memory store 被列為 candidate only，不是已啟用依賴。
- Future sessions 可用 `.agents/memory` 取得專案決策、pitfalls 與 phase handoff。

## 14. EPIC-035：Loop Engineering Orchestration Layer

Goal:

- 將 Loop Engineering 正式納入 Taiwan Jackpot Genius Agent methodology，讓 recurring Agent work 具備 trigger、scope、verification、stop conditions、human approval、audit 與 rollback。

Initial scope:

- 只建立 governance、registry、runbook、safety policy 與一個 text-only Project Skill。
- 不啟用 unattended loop runner。
- 不建立 production deployment、production DB write、member data export、external notification 或 public publishing loop。

Deliverables:

| Item | Status | Repo Mapping |
| --- | --- | --- |
| 建立正式方法論 ADR。 | Done | `docs/adr/ADR-Agent-001-loop-engineering-governance.md` |
| 建立 Loop Engineering governance。 | Done | `docs/agent/loop-engineering-orchestration-layer.md` |
| 建立 loop registry。 | Done | `docs/agent/loop-registry.md` |
| 建立 loop runbook。 | Done | `docs/agent/loop-runbook.md` |
| 建立 loop safety policy。 | Done | `docs/agent/loop-safety-policy.md` |
| 建立 repo-local loop design skill。 | Done | `.agents/skills/tjg-loop-engineering/SKILL.md` |

Acceptance criteria:

- Loop Engineering 被定位為 methodology / orchestration discipline，不是自動執行授權。
- 所有初始 loop 都是 `proposed`，沒有 active unattended loop。
- Loop promotion status 使用 `proposed`、`approved-for-poc`、`active`、`paused`、`disabled`、`rejected`。
- Safety policy 明確定義 forbidden loops、human approval gates、stop conditions、audit fields 與 kill switch。

## 15. EPIC-036：Safe Agent Loop PoC

Goal:

- 用低風險、可驗證、可回滾的 manual PoC 驗證 loop engineering 是否真的降低重複工作成本。

Planned PoCs:

- CI Failure Triage Loop。
- Lottery Data Import Quality Loop。
- Docs Drift Detection Loop。
- Agent Tool Governance Review Loop。

Acceptance criteria:

- 每個 PoC 都有 run report、stop reason、tests/checks、token/runtime estimate、human approval notes 與 keep/modify/disable decision。
- PoC 不碰 production、member data、secrets、deployment、public publishing 或 external notification。

## 16. EPIC-037：Loop Safety & Audit System

Goal:

- 建立未來 active loops 的 audit trail、event records、approval records、dashboard 與 kill switch。

Planned scope:

- Design `agent_loops`, `agent_loop_runs`, `agent_loop_events`, and `agent_loop_approvals` tables when DB/migration work starts.
- Define loop dashboard and weekly loop report only after at least one successful PoC.
- Define disable policy and high-risk approval flow.

Acceptance criteria:

- Active loops cannot exist without run/event/audit records and disable path.
- High-risk loop attempts are blocked until security review and human approval are complete.

## 17. EPIC-038：Strategic Trajectory Abstraction for Agent Decisions

Goal:

- 將 StraTA 的 strategy-first 決策模式納入 Taiwan Jackpot Genius Agent 方法論，讓 non-trivial work 先定義 Strategy Brief，再執行 tactical phases，最後做 Strategy Self-Review。

Scope:

- 建立 formal ADR。
- 建立 Strategic Trajectory Abstraction 方法論文件。
- 建立 Strategy-First Agent Pattern。
- 建立 Strategy Brief 與 Strategy Self-Review templates。
- 建立 tech radar entry。
- 明確排除 full RL training、runtime dependency、lottery prediction usage 與 unattended strategy optimizer。

Acceptance criteria:

- Strategy-first methodology documented and linked from AGENTS, productivity stack, workflow, operating system, Skill Registry, WBS, project state, and memory.
- Strategy rules do not override lottery randomness, responsible gaming, security, privacy, TDD, API contract, loop safety, or release verification gates.

## 18. EPIC-039：StraTA-Inspired Project Skills

Goal:

- 建立 repo-local strategy skills，讓 Strategy Brief 與 Strategy Self-Review 變成可重複執行的 Taiwan Jackpot Genius workflow gates。

Scope:

- `tjg-strategy-planner`
- `tjg-strategy-self-review`
- Project Skills Profile sync
- Skill Registry sync

Acceptance criteria:

- Skills are text protocol only and contain no executable scripts.
- Skills define trigger conditions, process, prohibited behavior, and validation.
- Skills are registered as active project skills.

## 19. EPIC-040：Strategy-First Loop PoC

Goal:

- 在第一個 manual loop PoC 中驗證 Strategy Brief + Loop Contract + Strategy Self-Review 是否降低重複工作風險。

Planned candidates:

- CI failure triage.
- Docs drift detection.
- Agent tool governance review.

Acceptance criteria:

- PoC run report includes Strategy Brief, Strategy Self-Review, verification evidence, stop reason, human approval notes, and keep/amend/reject decision.
- No unattended runner, auto-merge, auto-deploy, production write, public publishing, external notification, or member-data access is enabled.

## 20. EPIC-041：Goal-Oriented Agent Management

Goal:

- 將「目標模式」正式納入 Taiwan Jackpot Genius Agent methodology，作為 durable work 的 scoped completion contract。

Scope:

- Formal ADR。
- Goal-Oriented Agent Management governance。
- Goal Prompt template。
- AGENTS / operating system / workflow / WBS / project state / memory sync。
- 明確區分 Codex `/goal` 可用介面與專案治理授權。

Non-goals:

- 不啟用 unattended runner。
- 不允許 auto-merge、auto-deploy、production DB write、member-data export、external notification、public publishing。
- 不繞過 Loop Engineering、Security Review 或 Release Check。

Acceptance criteria:

- Goal-Oriented Management documented and linked from AGENTS, productivity stack, workflow, operating system, Skill Registry, WBS, project state, and memory.
- `/goal` is documented as optional and bounded, not as automation permission.
- Goal Prompt requires outcome, non-goals, scope, verification, rubric, iteration policy, stop conditions, and human approval gates.

## 21. EPIC-042：Rubric-Based Agent Evaluation

Goal:

- 建立 evidence-based judge 機制，避免 Agent 只用敘述自評完成。

Scope:

- 建立 backend、frontend、data import、recommendation、security、docs quality rubrics。
- 建立 Rubric Judge report template。
- 建立 `tjg-rubric-judge` repo-local skill。

Acceptance criteria:

- Rubrics remain concise and project-specific.
- `tjg-rubric-judge` requires concrete evidence before `Pass`.
- Security, privacy, lottery randomness, recommendation disclaimers, API contract, release verification, and loop safety cannot be waived by rubric judge.

## 22. EPIC-043：Goal Mode PoC

Goal:

- 用低風險手動任務驗證 Goal Prompt + Rubric Judge 是否提升長任務完成品質。

Planned candidates:

- Docs drift detection manual PoC。
- Agent tool governance review PoC。
- CI failure triage PoC。

Acceptance criteria:

- PoC has Goal Prompt, rubric, run report, judge report, verification evidence, stop reason, and keep/amend/reject decision.
- No active automation, auto-merge, auto-deploy, production writes, public publishing, external notification, legal/privacy/responsible-gaming edits, or member-data access is enabled.

## 23. First Batch Implementation Checklist

Detailed first batch task tracking lives in `docs/agent-first-batch-tasks.md`.

Current first batch status:

- AGENT-001 到 AGENT-009：Done。
- SECURITY-001：Done。
- DOCS-001：Done。
- TEST-001：Done。

Remaining follow-up tasks stay under EPIC-021:

- explicit third-party skill allowlist policy。
- explicit third-party skill denylist policy。
- external skill version / commit lock enforcement。
- dedicated secrets scan。
- structured Agent operation log。

## 24. Source

- Notion source：建議新增到 WBS 的 Epics，`https://app.notion.com/p/37dbaa9ca5ec80128160fb311d1b7974`
- Notion source：CodeGraph：高度建議納入 Codex 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec802da4d4fa8bfaa30eca`
- Notion source：CLI-Anything：適合列為「Agent 可操作工具層」候選，`https://app.notion.com/p/37dbaa9ca5ec80bfae5bd1e7e470bd3f`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Conversation source：建議第一批實作任務，2026-06-13 Asia/Taipei.
- Conversation source：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15 Asia/Taipei.
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- Fetched through Notion connector on 2026-06-14 and 2026-06-17 Asia/Taipei.
