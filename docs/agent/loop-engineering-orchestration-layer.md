# Loop Engineering Orchestration Layer

版本：v0.1
狀態：Active governance
最後更新：2026-06-17

## 1. 目的

本文件將 Notion「循環工程（Loop Engineering）」納入 Taiwan Jackpot Genius 的 Agent 開發方法論。

Loop Engineering 不是新工具、不是自動執行授權，也不是取代 Memory / Skills / Tools / Agents / Projects 的新總架構。它是外層 orchestration discipline：把重複工作設計成有觸發條件、可驗證、可停止、可審計、可回滾、需要時可人工核准的小循環。

本專案目前只採用方法論與 proposed registry；沒有任何 loop 被設為 active，也沒有啟用 unattended automation。

## 2. 與現有 Agent 架構的關係

目前 Codex Agent 架構仍維持：

| Layer | Role |
| --- | --- |
| Layer 1：Memory Layer | 保存跨任務與專案經驗。 |
| Layer 2：Skills Layer | 提供可重複 workflow gates。 |
| Layer 3：Tools Layer | 使用經審查的 CLI、MCP、connector、automation。 |
| Layer 4：Agents Layer | Builder、Reviewer、QA、Security、Ship 等角色分工。 |
| Layer 5：Projects Layer | WBS、PRD、code、data、release state。 |

Loop Engineering 橫跨 Layer 2 到 Layer 4：

- Memory 提供上一輪的狀態與失敗教訓。
- Skills 提供每輪必須遵守的 project gates。
- Tools 執行受限操作。
- Agents 分離建置、審查、測試與發版判斷。
- Projects 提供 source of truth 與驗證結果。

## 3. 採用原則

採用低風險、可驗證、可回滾的 loop。暫不採用會直接改 production、會員資料、公開發布或正式合規文案的 loop。

| 場景 | 判斷 | 說明 |
| --- | --- | --- |
| CI failure triage | Priority PoC | 有明確 log、測試與停止條件。 |
| Lottery data import quality | Priority PoC | 適合 staging import 與 fixture 驗證。 |
| Docs drift detection | Priority PoC | 預設產生草稿或 issue，不直接改 legal/privacy。 |
| Agent tool governance review | Priority PoC | 適合檢查 MCP、CLI、connector、third-party skill。 |
| GitHub issue triage draft | Candidate | 低風險，但外部留言需人工核准。 |
| PR review checklist | Candidate | 適合多角色 review，不自動 approve/merge。 |
| Recommendation backtest | Cautious candidate | 成本高，需 random baseline、leakage check、token budget。 |
| Auto code fix loop | Cautious candidate | 必須限制 worktree、paths、diff、iteration、tests。 |
| Production deployment loop | Hold | 不作為預設 loop。 |
| User notification loop | Hold | 涉及會員與合規。 |
| Production DB write loop | Forbidden | 不允許 Agent loop 直接寫 production data。 |

## 4. Loop Contract

每個 loop 必須先登錄到 `docs/agent/loop-registry.md`，至少包含：

| Field | Required Meaning |
| --- | --- |
| `loop_key` | Stable loop id. |
| `status` | `proposed`, `poc`, `active`, `paused`, `disabled`, `blocked`. |
| `goal` | 可觀測 outcome。 |
| `non_goals` | 明確不做事項。 |
| `trigger` | 事件、cadence 或手動觸發條件。 |
| `inputs` | 允許讀取的來源。 |
| `allowed_tools` | 可用工具。 |
| `forbidden_tools` | 禁用工具。 |
| `allowed_paths` | 可讀寫 path。 |
| `forbidden_paths` | 不可讀寫 path。 |
| `max_iterations` | 最大迭代次數。 |
| `max_runtime_minutes` | 最大執行時間。 |
| `max_diff_lines` | 最大 diff。 |
| `verification` | 必須跑的測試或檢查。 |
| `stop_conditions` | 停止條件。 |
| `human_approval_gates` | 人工核准點。 |
| `rollback_plan` | 回滾或停用方式。 |
| `audit_log` | 必須記錄的 run fields。 |

## 5. Safety Defaults

- Code-changing loop must prefer a separate Git worktree.
- One loop run handles one issue, PR, import report, or drift report.
- No loop may auto-merge PRs.
- No loop may auto-deploy production.
- No loop may write production databases.
- No loop may read secrets, `.env`, browser cookies, member data, production dumps, or raw official lottery source files unless a future WBS explicitly approves a narrow case.
- No loop may publish public content, send external messages, or notify users without explicit human approval.
- Stop after repeated failure, missing credentials, missing source, scope creep, high-risk file changes, failed verification, or diff/runtime/iteration limit breach.

## 6. First PoC Candidates

| Loop | Registry Key | Status | Primary Skill Gates |
| --- | --- | --- | --- |
| CI Failure Triage | `ci-failure-triage` | proposed | `tjg-loop-engineering`, `tjg-release-check` |
| Lottery Data Import Quality | `lottery-data-import-quality` | proposed | `tjg-loop-engineering`, `tjg-data-import-pipeline`, `tjg-lottery-domain` |
| Docs Drift Detection | `docs-drift-detection` | proposed | `tjg-loop-engineering`, `tjg-project-planner` |
| Agent Tool Governance | `agent-tool-governance-review` | proposed | `tjg-loop-engineering`, `tjg-security-privacy-review` |
| Recommendation Backtest | `recommendation-backtest-report` | proposed | `tjg-loop-engineering`, `tjg-ml-backtesting`, `tjg-token-cost-benchmark` |

## 7. Required Artifacts

| Artifact | Purpose |
| --- | --- |
| `docs/agent/loop-registry.md` | Canonical loop inventory and status. |
| `docs/agent/loop-runbook.md` | How to design, run, stop, and review loops. |
| `docs/agent/loop-safety-policy.md` | Safety limits, forbidden loops, approvals, audit rules. |
| `.agents/skills/tjg-loop-engineering/SKILL.md` | Repo-local skill for loop design/review tasks. |

## 8. Sources

- Notion source：`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Fetched through Notion connector on 2026-06-17 Asia/Taipei.
