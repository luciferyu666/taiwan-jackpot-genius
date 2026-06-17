# Tech Radar 2026: Loop Engineering Agent Methodology

版本：v0.2
狀態：Active radar note
最後更新：2026-06-17

## 1. 目的

本文件將 Notion「循環工程（Loop Engineering）」整理為 Taiwan Jackpot Genius 的 Agent methodology radar note。

結論：採用 Loop Engineering 作為方法論與治理層；不直接啟用 unattended automation、loop runner、production deployment loop 或 production DB write loop。正式採納決策登記於 `docs/adr/ADR-Agent-001-loop-engineering-governance.md`。

## 2. Radar Decision

| Item | Category | Ring | TJG Decision |
| --- | --- | --- | --- |
| Loop Engineering | Agent Orchestration Methodology | Adopt | 正式納入 Agent 開發方法論。 |
| ADR-Agent-001 | Agent Methodology Decision Record | Adopt | Accepted；正式定位為 governance-first Agent orchestration layer。 |
| Heartbeat-style checks | Agent Automation | Priority PoC | 只從 CI、docs drift、staging data quality 開始。 |
| Worktree-based loops | Agent Execution Safety | Adopt | code-changing loop PoC 預設使用隔離 worktree。 |
| Connector-based loops | Agent Tooling | Candidate | 需遵守 MCP/connector/security review。 |
| Sub-agent review loops | Agent Collaboration | Candidate | 可用於 review/QA/security 分工，但不可自我核准。 |
| Loop runner tooling | Agent Automation | Hold | 先不建立 runner；待 manual PoC 成功後再評估。 |
| Production deployment loop | Release Automation | Hold | 不作為預設 Agent loop。 |
| Production DB write loop | Data Safety | Forbidden | 不允許 Agent loop 直接寫 production data。 |

## 3. Taiwan Jackpot Genius Fit

Loop Engineering 適合本專案的原因：

- CI、API、資料匯入、文件 drift、工具治理都有明確驗證方法。
- 既有 Project Skills 可作為每輪 loop 的 guardrails。
- Memory Layer 可保存上輪失敗原因與停止理由。
- Release Check 和 Security Review 可作為 promotion gates。

主要風險：

- over-baking：為小問題做過大改動。
- comprehension debt：loop 交付速度快於人類理解速度。
- scope creep：從 triage 演變成未授權修復或發布。
- privilege creep：loop 要求更高權限、secrets 或 production access。
- cost creep：長時間 backtest / log analysis 消耗過高 token 或 compute。

## 4. First Recommended PoCs

| PoC | Priority | Why |
| --- | --- | --- |
| CI Failure Triage | High | failure log 和測試結果可重現。 |
| Lottery Data Import Quality | High | staging import / fixture validation 規則清楚。 |
| Docs Drift Detection | Medium | 可先產生 issue 或草稿。 |
| Agent Tool Governance Review | Medium | 可降低 MCP/CLI/skill adoption 風險。 |

## 5. Required Follow-up Artifacts

Completed in current governance baseline:

- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/agent/loop-registry.md`
- `docs/agent/loop-runbook.md`
- `docs/agent/loop-safety-policy.md`
- `.agents/skills/tjg-loop-engineering/SKILL.md`

Future only after PoC evidence:

- loop runner skill,
- loop retrospective skill,
- database tables for loop audit events,
- dashboard or weekly loop report,
- actual heartbeat automation.

## 6. Source

- Notion formal adoption conclusion：`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Fetched through Notion connector on 2026-06-17 Asia/Taipei.
