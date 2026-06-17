# Strategic Trajectory Abstraction for Taiwan Jackpot Genius

版本：v0.1
狀態：Active methodology
最後更新：2026-06-17

## 1. 目的

本文件將 StraTA 的核心觀念納入 Taiwan Jackpot Genius 的 Agent 方法論：先抽象出策略，再執行戰術步驟，最後檢討策略是否有效。

這不是模型訓練計畫，也不是彩票預測方法。它是 Codex Agent 的決策與治理方法。

## 2. Adopted Subset

Taiwan Jackpot Genius 採用以下 StraTA-inspired patterns：

| Pattern | Project meaning |
| --- | --- |
| Strategy abstraction | 在實作前先描述任務使命、限制、範圍、驗證與停止條件。 |
| Strategy conditioning | 後續工具使用、檔案修改與測試必須受 Strategy Brief 約束。 |
| Hierarchical execution | 先確認 strategy，再拆成 tactical phases，不直接跳進大範圍改檔。 |
| Critical self-judgment | 完成後比較原策略與實際執行，記錄偏差、風險、驗證與下一步。 |
| Strategy revision | 當測試、風險或 scope 改變時，先修正策略再繼續。 |

## 3. Explicit Non-adoption

本專案不採用：

- Full reinforcement learning training。
- Qwen model fine-tuning。
- GRPO training pipeline。
- Large GPU rollout infrastructure。
- Unattended production agent optimization。
- Lottery-number prediction use cases。
- 任何暗示提高中獎機率、保證命中或破解隨機性的用語。

StraTA 是 Agent 決策方法論，不是 Taiwan Jackpot Genius 的推薦策略或 ML 模型。

## 4. Relationship To Existing Layers

| Existing layer | StraTA-inspired addition |
| --- | --- |
| Memory Layer | Strategy Brief should retrieve relevant project and task memory before selecting skills. |
| Skills Layer | `tjg-strategy-planner` and `tjg-strategy-self-review` become project skills for non-trivial work. |
| Tools Layer | Tools are selected only after the strategy defines allowed scope and validation. |
| Agents Layer | Multi-role review can challenge the strategy before execution or after review. |
| Projects Layer | WBS, project state, and release handoff record accepted strategy decisions when durable. |
| Loop Engineering | Loop design and run reports must include strategy intent and strategy self-review. |

## 5. When Strategy Brief Is Required

Use Strategy Brief for:

- non-trivial code changes,
- backend API or shared contract changes,
- data import or official source handling,
- recommendation, ML, or backtesting work,
- frontend workflow or design-system work,
- auth, RBAC, privacy, admin, deployment, or external API work,
- external Agent tool or Skill evaluation,
- loop design, loop PoC, heartbeat, or recurring automation,
- WBS, ADR, skill registry, AGENTS, memory, or project-state governance changes.

For a small typo, formatting fix, or direct command output request, the strategy can remain implicit.

## 6. Required Artifacts

- Strategy Brief template: `docs/agent/strategy-brief-template.md`
- Strategy Self-Review template: `docs/agent/strategy-self-review-template.md`
- Operating pattern: `docs/agent/strategy-first-agent-pattern.md`
- ADR: `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- Repo-local skills:
  - `.agents/skills/tjg-strategy-planner/SKILL.md`
  - `.agents/skills/tjg-strategy-self-review/SKILL.md`

## 7. References

- StraTA arXiv preprint: `https://arxiv.org/abs/2605.06642`
- Notion StraTA source: `https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion Taiwan Jackpot Genius adoption note: `https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
