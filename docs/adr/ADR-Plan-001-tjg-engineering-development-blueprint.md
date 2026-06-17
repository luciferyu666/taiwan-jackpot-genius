# ADR-Plan-001: Adopt TJG Engineering Development Blueprint v0.1

Status: Accepted
Date: 2026-06-18

## Context

Taiwan Jackpot Genius already has PRD, WBS, roadmap, architecture, project-state, Agent governance, and implementation evidence spread across multiple repo documents.

The Notion source `Taiwan Jackpot Genius 工程開發藍圖` summarizes the engineering work into WBS modules, MVP priority order, and seven delivery milestones. The user confirmed that this blueprint should formally become the TJG Engineering Roadmap / WBS development schedule baseline.

## Decision

Adopt `docs/roadmap/tjg-engineering-development-blueprint.md` as the accepted Engineering Roadmap / WBS schedule baseline for TJG.

This decision accepts the roadmap structure:

- WBS module map from WBS-00 through WBS-16.
- MVP priority order P1 through P5.
- Milestone schedule M1 through M7.
- Next-slice recommendation derived from current repo state.

## Non-Decisions

This ADR does not:

- claim all roadmap items are implemented;
- change the canonical WBS numbering policy;
- enable remote official-data download or scheduled sync;
- enable deployment, active loop runners, or external action providers;
- approve production auth, notifications, admin automation, or member-data exports;
- change API contracts, database schema, frontend runtime, or recommendation strategy defaults.

## Consequences

Positive:

- Gives Codex, Notion, GitHub Issues, WBS, and project-state docs one roadmap schedule baseline.
- Makes priority and milestone language stable for future task planning.
- Separates roadmap target state from implementation evidence.
- Keeps future automation, ML, security, and deployment work behind the existing project gates.

Tradeoffs:

- Requires future WBS and project-state updates to keep the roadmap baseline current.
- Adds another planning document that must stay aligned with `docs/wbs-master-backlog.md`.
- The user-designated Notion baseline page was later confirmed to resolve with the accepted roadmap title and content; keep it as the accepted baseline URL and keep the original engineering blueprint page as supporting source.

## Validation

Acceptance requires:

- Roadmap baseline document exists.
- `docs/01-roadmap.md` points to the accepted baseline.
- `docs/wbs-master-backlog.md`, project state, and project memory reference the baseline.
- `.\scripts\codex-check.ps1 -SkipInstall` passes after the documentation change.

## Sources

- Accepted Notion baseline: `TJG Engineering Roadmap / WBS - TJG Engineering Development Blueprint v0.1`, `https://app.notion.com/p/382baa9ca5ec80409830cc05ce0f2c0b`.
- Supporting Notion source: `Taiwan Jackpot Genius 工程開發藍圖`, `https://app.notion.com/p/382baa9ca5ec80dc8547d767f6af82b5`.
- Notion confirmation: `已確認兩個 Notion 頁面`, `https://app.notion.com/p/382baa9ca5ec8065a481e66342567589`.
- Roadmap baseline: `docs/roadmap/tjg-engineering-development-blueprint.md`.
- Master WBS: `docs/wbs-master-backlog.md`.
