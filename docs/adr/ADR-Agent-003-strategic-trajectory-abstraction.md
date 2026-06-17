# ADR-Agent-003: StraTA-Inspired Strategic Trajectory Abstraction

狀態：Accepted
日期：2026-06-17

## Context

Taiwan Jackpot Genius 已建立 Memory Layer、Project Skills、Loop Engineering、tool adoption priority、release verification 與安全審查。這些治理文件能控制工具與交付品質，但長任務仍可能出現幾種偏移：

- Agent 直接進入戰術編輯，沒有先描述任務策略。
- Loop 或重複性任務只記錄步驟，缺少策略層級檢討。
- 遇到測試失敗、scope 擴張或安全風險時，沒有明確要求先修正策略再繼續。
- Agent tool / Skill / workflow 數量增加後，可能重回「會做很多事，但不知道先做什麼」的狀態。

StraTA paper 提出把 agent trajectory 抽象成 strategy，再用 strategy conditioning、hierarchical rollout 與自我判斷改善長期決策。Taiwan Jackpot Genius 採用其中的 strategy-first 設計思想，作為 Agent 方法論與 Loop Engineering 的補強。

## Decision

Adopt a StraTA-inspired Strategy-First Agent Decision Pattern for Taiwan Jackpot Genius.

This project adopts:

- Strategy Brief before non-trivial work.
- Strategy Self-Review after non-trivial work.
- Strategy Revision Gate when assumptions, tests, risk, or scope change.
- Repo-local skills for strategy planning and strategy self-review.
- Strategy fields in loop contracts, run reports, project state, WBS, and Skill Registry.

This project does not adopt:

- Full StraTA reinforcement learning training.
- Qwen model training or GRPO pipelines.
- H100 / large-scale RL rollout infrastructure.
- Autonomous strategy optimization over production systems.
- Using StraTA or any strategy abstraction to predict lottery numbers.
- Any claim that strategy abstraction improves lottery winning odds.

## Strategy Brief Requirement

Non-trivial planning, implementation, Agent tool evaluation, loop design, ML/backtesting, security-sensitive work, broad refactors, WBS governance, or release work should begin with a brief containing:

| Field | Required meaning |
| --- | --- |
| Mission | What outcome this task should achieve. |
| Non-goals | What will not be changed or decided. |
| Context | Relevant memory, docs, code paths, constraints, and current state. |
| Constraints | Product, security, compliance, architecture, data, and verification limits. |
| Allowed scope | Files, modules, tools, commands, and actions allowed for this task. |
| Forbidden scope | Files, modules, tools, commands, and actions that require separate approval. |
| Tactical phases | Small ordered steps that execute the strategy. |
| Validation plan | Tests, checks, reviews, screenshots, or evidence required. |
| Stop conditions | Conditions that require stopping the task. |
| Human approval gates | Any action that requires explicit user approval. |
| Strategy revision gate | Conditions that require updating the strategy before continuing. |

The brief can be concise for small tasks, but the decision boundaries must still be explicit when risk is non-trivial.

## Strategy Self-Review Requirement

After non-trivial execution, run a self-review that answers:

- Was the Strategy Brief followed?
- Which deviations occurred and why?
- Were there wasteful or risky steps?
- Did tests or source evidence validate the strategy?
- Did any hidden requirement, safety risk, or scope expansion appear?
- Should future work keep, amend, revert, or escalate this strategy?

## Strategy Revision Gate

Stop and revise the strategy before continuing when:

- a key assumption is proven wrong,
- tests refute the chosen approach,
- the task expands beyond the allowed scope,
- auth, RBAC, member data, privacy, deployment, migration, or compliance changes appear,
- production secrets, official raw data, external write actions, or authenticated browser sessions are needed,
- diff size, runtime, iteration count, token use, or tool behavior exceeds the planned limit,
- a loop repeats the same failure without a new hypothesis.

## Consequences

Positive:

- Codex work starts from a strategy, not a list of reactive edits.
- Loop Engineering gets a strategy layer above run reports and stop conditions.
- Future retrospectives can compare intended strategy against actual execution.
- Agent tool adoption can be evaluated by whether it improves strategy execution, not only whether it looks powerful.

Tradeoffs:

- Some tasks add a small amount of planning overhead.
- Strategies can become stale if not revised when evidence changes.
- Strategy wording must stay concise enough to remain useful in long Codex sessions.

## References

- StraTA arXiv preprint: `https://arxiv.org/abs/2605.06642`
- Notion source: `https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source: `https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Related: `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- Related: `docs/agent/loop-safety-policy.md`
- Related: `docs/tjg-agent-operating-system.md`
