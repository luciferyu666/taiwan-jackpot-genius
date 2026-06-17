# Task Memory: Phase 0 Project Foundation

狀態：Active
最後更新：2026-06-17

## Scope

This memory covers the initial Taiwan Jackpot Genius project foundation:

- WBS-00 project initialization and engineering workspace.
- WBS-01 product requirements and information architecture.
- First FastAPI backend vertical slices.
- Agent governance, tool governance, and memory-layer upgrade.
- Loop Engineering governance and proposed-loop registry.
- Loop Engineering formal adoption ADR.
- StraTA-inspired Strategy-First Agent methodology.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `phase0-vertical-slice-001` | The most effective implementation pattern was a narrow vertical slice: game rules first, then draw history, stats, and recommendation. | `docs/10-wbs.md`, commits `c7d6f90`, `06d4322`, `03dbb20` |
| `phase0-shared-config-001` | Shared lottery game config should live in `packages/shared/config/lottery-games.json` and be loaded by the FastAPI backend, preventing frontend/backend rule drift. | `docs/monorepo-architecture.md`, `README.md` |
| `phase0-checks-001` | `.\scripts\codex-check.ps1 -SkipInstall` is the release gate even for docs/governance changes; release-quality verification also needs commit hash, CI/local status, command, runtime versions, dependency hashes, coverage summary, and residual-risk notes. | `docs/codex-workflow.md`, `docs/verification/README.md`, `docs/99-project-state.md` |
| `phase0-agent-docs-001` | Agent governance works best when every new layer is linked from AGENTS, README, productivity stack, skill registry, WBS, and project state. | WBS-00.22 to WBS-00.28 |
| `phase0-tooling-001` | External tools should be documented as candidate/trial first; do not install CodeGraph, Headroom, CLI-Anything, or memory tooling just because they are useful. | `docs/agent-tool-adoption-priority.md`, `docs/security-review-checklist.md` |
| `phase0-loop-engineering-001` | Loop Engineering should start as registry/runbook/safety governance with proposed loops only; do not create an active loop runner before manual PoC evidence exists. | `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md` |
| `phase0-loop-engineering-002` | `ADR-Agent-001` formally accepts Loop Engineering as governance-first orchestration, not runtime automation. Use `approved-for-poc` for reviewed manual PoCs and keep all current loops `proposed`. | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-registry.md` |
| `phase0-strata-001` | Strategy-first governance is useful when new Agent methods are introduced: define Strategy Brief, forbidden scope, validation, stop conditions, and self-review before adding tools or automation. | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `phase0-pitfall-001` | Editable Python install can generate `*.egg-info`; this must not be committed. | `.gitignore` includes `*.egg-info/`. |
| `phase0-pitfall-002` | Windows PowerShell can mis-handle long commands, backticks, and path strings with `:` after variables. | Prefer targeted scripts, explicit `${var}`, and verification reads. |
| `phase0-pitfall-003` | Docs can drift when WBS, README, Project State, Skill Registry, and AGENTS are not updated together. | Use release checklist and cross-file `rg` scans. |
| `phase0-pitfall-004` | Memory can accidentally become another skill registry. | Keep memory as facts, decisions, pitfalls, and retrieval notes; keep workflows in skills/docs. |
| `phase0-pitfall-005` | Loop Engineering can accidentally become unattended automation permission. | Keep all loops proposed until safety review, PoC run report, verification, and disable path exist. |
| `phase0-pitfall-006` | WBS numbering can drift because early execution logs used `WBS-02.x` for Backend API while the canonical Master WBS uses `WBS-02` for Database & Persistence. | Use `docs/wbs-numbering-policy.md`; new backend work uses Master `WBS-04.x`, API contract work uses `WBS-05.x`, and DB/persistence work uses `WBS-02.x`. |
| `phase0-pitfall-007` | Strategy methods can become heavy process or be confused with ML prediction capability. | Keep Strategy Brief concise for non-trivial work only; explicitly forbid StraTA lottery prediction and full RL training adoption. |

## Task Exit State

- WBS-00 completed and extended to Memory Layer governance.
- WBS-00 extended to Loop Engineering governance and formal adoption ADR with no active unattended loops.
- WBS-00 extended to StraTA-inspired Strategy-First Agent methodology with `ADR-Agent-003`, two strategy templates, and two repo-local strategy skills.
- WBS-01 completed for PRD, roles, flows, specs, and information architecture.
- Backend API has 43 passing tests.
- Frontend Next.js scaffold exists under `apps/web`; data-driven feature pages are not implemented yet.
- DB migrations and persistence are not implemented.
- Auth, RBAC, member recommendation records, and notifications are not implemented.
- ML/backtesting runtime is not implemented.

## Next Useful Task Memories

- `phase-1-api-persistence.md` after DB/migration work starts.
- `phase-2-frontend-scaffold.md` to capture frontend scaffold lessons and next page-slice decisions.
- `phase-3-ml-backtesting.md` after recommendation strategy evaluation begins.
