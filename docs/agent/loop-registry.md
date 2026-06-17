# Agent Loop Registry

版本：v0.2
狀態：Active registry
最後更新：2026-06-17

## 1. 目的

本文件是 Taiwan Jackpot Genius 的 canonical loop registry。任何 recurring automation、heartbeat-style check、agent loop、background repair workflow 或 repeated Codex run，在執行前都必須先登錄於此。

目前所有 loop 都是 `proposed`；沒有 active unattended loop。正式採納決策見 `docs/adr/ADR-Agent-001-loop-engineering-governance.md`。

StraTA-inspired Strategy Brief is required before any loop moves beyond `proposed`; Goal Prompt and rubric are required before any PoC run; Strategy Self-Review and Rubric Judge report are required after any PoC run.

## 2. Status Legend

| Status | Meaning |
| --- | --- |
| proposed | 只完成設計，尚未執行。 |
| approved-for-poc | 已通過安全審查，可在 sandbox / worktree / staging 資料中人工試行。 |
| active | 已通過 PoC、驗證、成本與 rollback gates，可依明確 trigger 執行。 |
| paused | 暫停，需 review 後才可恢復。 |
| disabled | 停用，不可執行。 |
| rejected | 因安全、資料、權限、驗證、價值或維護成本問題被拒絕。 |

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
strategy_brief:
goal_prompt:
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
rubric:
stop_conditions:
strategy_revision_gate:
human_approval_gates:
rollback_plan:
audit_log_fields:
strategy_self_review:
rubric_judge_report:
```

## 5. Registry Rules

- New loops start as `proposed`.
- Moving to `approved-for-poc` requires `docs/agent/loop-safety-policy.md` review and explicit human approval.
- Moving to `active` requires at least one successful PoC run report, cost/runtime evidence, verification evidence, and a disable path.
- Moving beyond `proposed` requires a Strategy Brief and explicit Strategy Revision Gate.
- Every PoC run must define a Goal Prompt and rubric before execution.
- Every PoC run report must include Strategy Self-Review and Rubric Judge report.
- Any loop touching auth, RBAC, member data, admin flows, external APIs, deployment, dependency changes, official lottery data, or ML/backtesting must also use `tjg-security-privacy-review`.
- Any active loop must update this registry when paused, disabled, rejected, or materially changed.
- Short names from planning notes, such as `docs-drift-check` or `agent-tool-governance`, are aliases only. The canonical loop keys are listed in Section 3.

## 6. Sources

- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- `docs/agent/strategy-first-agent-pattern.md`
- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- Notion formal adoption conclusion：`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion Goal Mode source：`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
