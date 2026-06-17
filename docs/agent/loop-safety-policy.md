# Agent Loop Safety Policy

版本：v0.2
狀態：Active policy
最後更新：2026-06-17

## 1. 目的

本 policy 防止 Agent loops 失控、過度修改、重複失敗、越權讀寫、製造不可審計變更，或把風險自動化。

正式採納決策見 `docs/adr/ADR-Agent-001-loop-engineering-governance.md`。目前沒有 active unattended loop runner；所有初始 loop 維持 `proposed`。

## 2. Default Limits

| Limit | Default |
| --- | --- |
| `max_iterations` | 3 |
| `max_runtime_minutes` | 20 |
| `max_diff_lines` | 300 |
| code-changing workspace | separate worktree preferred |
| external write action | human approval required |
| production access | forbidden by default |
| strategy brief | required before PoC |
| goal prompt and rubric | required before PoC |
| strategy self-review | required after PoC |
| rubric judge report | required after PoC |

## 3. Forbidden Defaults

Loops must not:

- auto-merge pull requests,
- auto-deploy production,
- write production databases,
- export member data,
- read secrets, `.env`, tokens, browser cookies, private keys, or production dumps,
- publish public content,
- send user emails, Slack messages, or notifications externally,
- edit legal, privacy, terms, or responsible-gaming policy text without human review,
- bypass CAPTCHA, Cloudflare, login restrictions, source terms, robots, or permission prompts,
- hide failed iterations,
- continue after repeated failure without a new hypothesis.

## 4. Human Approval Required

Require explicit approval before:

- pushing a branch created by a loop,
- posting external comments,
- changing dependencies,
- changing auth, RBAC, permission, or session behavior,
- creating or modifying migrations,
- touching deployment config,
- changing privacy, legal, responsible-gaming, or compliance text,
- accessing official lottery source data beyond fixtures/staging,
- running long ML/backtesting jobs,
- enabling new MCP/connector/CLI tooling.

## 5. Audit Fields

Every PoC or active loop run must record:

- loop key,
- strategy brief reference or summary,
- goal prompt reference or summary,
- rubric used,
- trigger,
- inputs,
- worktree or branch,
- tools used,
- files changed,
- tests/checks run,
- stop reason,
- strategy deviations,
- strategy revision gate result,
- rubric judge decision,
- human approvals requested,
- risk flags,
- runtime/token estimate when available,
- reviewer decision.

## 6. Kill Switch

Disable or pause a loop immediately when:

- it touches forbidden paths,
- it needs secrets or production access,
- it exceeds limits,
- it repeats the same failure,
- it produces unrelated changes,
- it modifies compliance boundaries,
- it creates unreviewable output,
- the registry entry is stale or missing.

## 7. Strategy Revision Gate

Stop the loop and revise the Strategy Brief before continuing when:

- a core assumption is wrong,
- test or verification evidence refutes the approach,
- scope expands beyond the registry contract,
- auth, RBAC, member data, privacy, deployment, migration, official raw data, external write, or compliance policy scope appears,
- the loop needs secrets, credentials, browser cookies, authenticated sessions, or production access,
- runtime, token use, iterations, diff size, or tool behavior exceeds the Strategy Brief or Goal Prompt,
- the same failure repeats without a new hypothesis.

## 8. Sources

- `docs/security-review-checklist.md`
- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- `docs/agent/strategy-first-agent-pattern.md`
- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
