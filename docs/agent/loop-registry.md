# Agent Loop Registry

版本：v0.1
狀態：Active registry
最後更新：2026-06-17

## 1. 目的

本文件是 Taiwan Jackpot Genius 的 canonical loop registry。任何 recurring automation、heartbeat-style check、agent loop、background repair workflow 或 repeated Codex run，在執行前都必須先登錄於此。

目前所有 loop 都是 `proposed`；沒有 active unattended loop。

## 2. Status Legend

| Status | Meaning |
| --- | --- |
| proposed | 只完成設計，尚未執行。 |
| poc | 可在 sandbox / worktree / staging 資料中手動試行。 |
| active | 已通過安全、驗證、成本與 rollback gates，可依明確 trigger 執行。 |
| paused | 暫停，需 review 後才可恢復。 |
| disabled | 停用，不可執行。 |
| blocked | 因安全、資料、權限或工具問題被阻擋。 |

## 3. Proposed Loops

| loop_key | status | risk | trigger | allowed scope | verification | human approval gates |
| --- | --- | --- | --- | --- | --- | --- |
| `ci-failure-triage` | proposed | medium | PR CI fails or manual request | CI logs, changed files, targeted tests in worktree | failing check reproduced, targeted test passes, diff under limit | posting PR comment, pushing branch, dependency changes |
| `lottery-data-import-quality` | proposed | medium | staging import report created | import report, failed rows, fixtures, staging-only data | number range/count/duplicate checks, idempotency tests | changing importer behavior, official source ambiguity |
| `docs-drift-detection` | proposed | low | weekly or major PR merge | docs, API contract, WBS, project state | markdown/link checks when available, no legal/privacy edits | legal/privacy/responsible-gaming changes |
| `agent-tool-governance-review` | proposed | high | new MCP/CLI/connector/skill requested | tool manifest, requested scopes, install method, registry entry | security checklist complete, no unreviewed scripts/secrets | install, network access, external write action |
| `recommendation-backtest-report` | proposed | high | recommendation strategy changes | strategy config, historical fixture/staging draws, baseline metrics | random baseline, leakage check, cost budget, report only | changing default model/version, long compute run |

## 4. Loop Definition Template

```yaml
loop_key:
status: proposed
risk_level: low | medium | high
goal:
non_goals:
trigger:
inputs:
allowed_tools:
forbidden_tools:
allowed_paths:
forbidden_paths:
max_iterations: 3
max_runtime_minutes: 20
max_diff_lines: 300
verification:
stop_conditions:
human_approval_gates:
rollback_plan:
audit_log_fields:
```

## 5. Registry Rules

- New loops start as `proposed`.
- Moving to `poc` requires `docs/agent/loop-safety-policy.md` review.
- Moving to `active` requires at least one successful PoC run report, cost/runtime evidence, verification evidence, and a disable path.
- Any loop touching auth, RBAC, member data, admin flows, external APIs, deployment, dependency changes, official lottery data, or ML/backtesting must also use `tjg-security-privacy-review`.
- Any active loop must update this registry when paused, disabled, blocked, or materially changed.

## 6. Sources

- `docs/agent/loop-engineering-orchestration-layer.md`
- Notion source：`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
