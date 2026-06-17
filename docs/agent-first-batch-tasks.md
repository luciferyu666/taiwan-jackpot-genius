# Agent First Batch Implementation Tasks

版本：v0.1
狀態：Active
最後更新：2026-06-13

## 1. 目的

本文件追蹤 Taiwan Jackpot Genius 的第一批 Codex AI Agent 基礎建設任務。這批任務聚焦於 Agent 協作規範、productivity stack、skill registry、repo-local Project Skills、安全治理與每次變更後的驗證流程。

這份文件不是新的產品功能需求；它是 EPIC-019、EPIC-020、EPIC-021 的第一批 implementation checklist。

## 2. Scope

Feature goal:

- 建立 Codex AI Agent 在本專案長期協作所需的最小治理與技能基礎。
- 讓後續 backend、frontend、data、ML、security、release 任務都能套用一致的 workflow、skills、registry 與 verification gates。

Explicit non-goals:

- 不實作新的彩券產品功能。
- 不新增外部第三方 skills。
- 不加入未審查 executable skill scripts。
- 不把 Taiwan Jackpot Genius 的 domain / brand / compliance 規則提升為 Global Skills。

Dependencies:

- `AGENTS.md`
- `docs/codex-workflow.md`
- `docs/agent-productivity-stack.md`
- `docs/skill-registry.md`
- `docs/security-review-checklist.md`
- `.agents/skills`
- `scripts/codex-check.ps1`

Risks:

- 若後續新增外部 skills 而未鎖定版本，可能引入 supply-chain risk。
- 若未建立 explicit allowlist / denylist，第三方 skill 審核仍依賴人工判斷。
- 若未加入 dedicated secrets scan，憑證外洩風險只能由規則、Bandit 與人工 review 部分降低。

Acceptance criteria:

- 每個第一批任務都有 status、Epic mapping、WBS mapping 與 repo artifact。
- Repo-local skills 均已登錄在 `docs/skill-registry.md`。
- 第三方 skill 審核規則與禁止未審查 scripts 規則可被追蹤。
- 每次 Codex 變更後的 required check flow 可由 `scripts/codex-check.ps1` 執行。

## 3. Task Status

| Task ID | Task | Status | Epic | Master WBS / Execution WBS | Artifact |
| --- | --- | --- | --- | --- | --- |
| AGENT-001 | Create `AGENTS.md` for taiwan-jackpot-genius | Done | EPIC-019 | WBS-00.02, WBS-00.14 | `AGENTS.md` |
| AGENT-002 | Create `docs/agent-productivity-stack.md` | Done | EPIC-019 | WBS-00.15 | `docs/agent-productivity-stack.md` |
| AGENT-003 | Create `docs/skill-registry.md` | Done | EPIC-019, EPIC-021 | WBS-00.15, WBS-16.03 | `docs/skill-registry.md` |
| AGENT-004 | Create `.agents/skills/tjg-lottery-domain/SKILL.md` | Done | EPIC-020 | WBS-00.13 | `.agents/skills/tjg-lottery-domain/SKILL.md` |
| AGENT-005 | Create `.agents/skills/tjg-data-import-pipeline/SKILL.md` | Done | EPIC-020 | WBS-00.13 | `.agents/skills/tjg-data-import-pipeline/SKILL.md` |
| AGENT-006 | Create `.agents/skills/tjg-api-tdd/SKILL.md` | Done | EPIC-020 | WBS-00.13 | `.agents/skills/tjg-api-tdd/SKILL.md` |
| AGENT-007 | Create `.agents/skills/tjg-ml-backtesting/SKILL.md` | Done | EPIC-020 | WBS-00.13 | `.agents/skills/tjg-ml-backtesting/SKILL.md` |
| AGENT-008 | Create `.agents/skills/tjg-security-privacy-review/SKILL.md` | Done | EPIC-020, EPIC-021 | WBS-00.13, WBS-08.01 | `.agents/skills/tjg-security-privacy-review/SKILL.md` |
| AGENT-009 | Create `.agents/skills/tjg-release-check/SKILL.md` | Done | EPIC-020 | WBS-00.13, WBS-16.02 | `.agents/skills/tjg-release-check/SKILL.md` |
| SECURITY-001 | Create third-party skill review checklist | Done | EPIC-021 | WBS-00.06, WBS-08.01, WBS-16.02 | `docs/security-review-checklist.md`, `docs/agent-foundation-layer.md` |
| DOCS-001 | Add Codex workflow guide | Done | EPIC-019 | WBS-00.02, WBS-00.15 | `docs/codex-workflow.md` |
| TEST-001 | Add verification checklist for every Codex-generated change | Done | EPIC-019, EPIC-021 | WBS-00.02, WBS-14.01, WBS-14.07 | `docs/codex-workflow.md`, `scripts/codex-check.ps1` |

## 4. Remaining Follow-up Tasks

These are not blockers for the first batch, but they remain open under EPIC-021:

| Task ID | Task | Status | Reason |
| --- | --- | --- | --- |
| SECURITY-002 | Add explicit third-party skill allowlist policy | Planned | Current registry lists active skills, but does not yet define an explicit allowlist section. |
| SECURITY-003 | Add explicit third-party skill denylist policy | Planned | Deny rules exist as prose, but not as a dedicated denylist. |
| SECURITY-004 | Enforce version / commit lock requirements for external skills | Planned | Registry has version/source fields, but enforcement policy can be stricter. |
| SECURITY-005 | Add dedicated secrets scan to required checks | Planned | Current checks include Bandit and dependency scans; secrets scanning remains a separate hardening task. |
| SECURITY-006 | Create structured Agent operation log | Planned | WBS and project state capture major changes; a structured log can improve auditability. |

## 5. Verification

Required verification for this first batch:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

Expected current-stage result:

- Ruff lint passes.
- Frontend lint now runs for `apps/web`; frontend E2E and route-level tests are still future work.
- mypy passes.
- TypeScript type check passes.
- pytest passes.
- Migration check passes for current stage.
- Bandit/security scan passes.
- Dependency scan passes with documented exceptions only.

## 6. Source

- User-provided first batch task list in Codex conversation on 2026-06-13 Asia/Taipei.
