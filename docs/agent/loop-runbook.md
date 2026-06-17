# Agent Loop Runbook

版本：v0.2
狀態：Active runbook
最後更新：2026-06-17

## 1. 目的

本 runbook 定義如何設計、手動試行、停止與回顧 Taiwan Jackpot Genius 的 Agent loops。

目前沒有 active unattended loop；所有 PoC 都必須以人工觸發、可審查輸出與可回滾工作區為預設。

## 2. Design Flow

1. Read `AGENTS.md`, `.agents/memory/project.md`, and relevant task memory.
2. Use `tjg-strategy-planner` to define the loop strategy before drafting the contract.
3. Use `tjg-goal-mode` to define the Goal Prompt, rubric, iteration policy, stop conditions, and human approval gates.
4. Use `tjg-loop-engineering`.
5. Confirm the task is recurring, scoped, verifiable, reversible, and cost-bounded.
6. Draft the loop contract in `docs/agent/loop-registry.md`.
7. Review safety with `docs/agent/loop-safety-policy.md`.
8. Add required skill gates, tools, allowed paths, forbidden paths, stop conditions, human approval gates, strategy revision gates, and judge rubric.
9. Keep the loop `proposed` until safety review explicitly moves it to `approved-for-poc`.

## 3. Manual PoC Flow

1. Create or select an isolated worktree for code-changing loops.
2. Pin the single issue, PR, import report, drift report, or tool request being processed.
3. Run only allowlisted tools.
4. Stop immediately if the loop needs credentials, secrets, production access, or a forbidden path.
5. Run the required verification.
6. Produce a run report, Strategy Self-Review, and Rubric Judge report.
7. Update registry status only after review; do not mark a loop `active` without accepted PoC evidence.

## 4. Stop Flow

Stop the loop when:

- max iterations reached,
- max runtime reached,
- max diff exceeded,
- same failure repeats,
- verification cannot run,
- tests fail twice without a new hypothesis,
- secrets or production/member data are required,
- auth/RBAC/privacy/deployment/legal changes appear,
- user approval is required,
- scope expands beyond the registry contract.

## 5. Run Report Template

```text
Loop key:
Run status:
Trigger:
Inputs reviewed:
Worktree/branch:
Iterations:
Files changed:
Tools used:
Tests/checks run:
Stop reason:
Strategy brief:
Goal prompt:
Rubric used:
Strategy followed:
Strategy deviations:
Judge decision:
Human approvals needed:
Risks found:
Token/runtime estimate:
Rollback/cleanup:
Decision:
  keep proposed | keep approved-for-poc | repeat PoC | promote to active | pause | disable | reject
```

## 6. Retrospective Questions

- Did the loop solve the intended recurring problem?
- Did the loop follow the Strategy Brief?
- Did the loop satisfy the Goal Prompt?
- Did a Strategy Revision Gate trigger?
- Did the Rubric Judge pass the evidence?
- Was verification sufficient?
- Did the loop stop at the correct time?
- Did it touch unexpected files or tools?
- Did it increase comprehension debt?
- Were token/runtime costs acceptable?
- Should the loop stay manual, remain `approved-for-poc`, become active, be disabled, or be rejected?

## 7. Sources

- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/agent/loop-safety-policy.md`
- `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- `docs/agent/strategy-first-agent-pattern.md`
- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
