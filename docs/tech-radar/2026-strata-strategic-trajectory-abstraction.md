# Tech Radar: StraTA Strategic Trajectory Abstraction

日期：2026-06-17
狀態：Adopted as methodology, not as tooling
分類：Agent methodology

## Summary

StraTA, "Incentivizing Agentic Reinforcement Learning with Strategic Trajectory Abstraction", proposes improving agent behavior by abstracting successful trajectories into strategies, conditioning later behavior on strategy, and using self-judgment to evaluate strategy quality.

Taiwan Jackpot Genius adopts the strategy-first pattern as Agent governance. It does not adopt StraTA as a runtime dependency, training pipeline, model, or lottery recommendation system.

## Adoption Decision

| Area | Decision |
| --- | --- |
| Methodology | Adopt |
| Repo-local docs | Adopt |
| Repo-local skills | Adopt text-only skills |
| Runtime dependency | Do not adopt |
| RL training pipeline | Do not adopt |
| Lottery prediction usage | Forbidden |
| Unattended automation | Not enabled |

## Why It Fits Taiwan Jackpot Genius

- Long-running Codex sessions need durable strategy before tactical edits.
- Loop Engineering needs a strategy layer above run reports and stop conditions.
- External tool adoption should be judged by strategic value, not novelty.
- Recommendation, backtesting, privacy, and compliance tasks require explicit constraints before execution.

## Risks

| Risk | Mitigation |
| --- | --- |
| Strategy overhead for small tasks | Keep Strategy Brief implicit for trivial edits. |
| Strategy rigidity | Add Strategy Revision Gate. |
| Misuse as lottery prediction method | Explicitly forbid recommendation or winning-odds claims. |
| Confusion with full StraTA RL | ADR states that RL training and runtime tooling are not adopted. |

## References

- arXiv: `https://arxiv.org/abs/2605.06642`
- Notion source: `https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion adoption note: `https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- ADR: `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
