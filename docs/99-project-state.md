# Project State

Last updated: 2026-06-12

## Current Repository State

- Workspace path: `F:\Codex Projects\taiwan-jackpot-genius`
- Git repository initialized.
- Source plan copied to `docs/source/plan-v1.0.pdf`.
- Planning documents created from the v1.0 PDF.
- No `apps/web`, `apps/api`, database, Docker, or ML runtime has been scaffolded yet.
- No dependencies have been installed yet.
- No initial commit has been created yet.

## Decisions Already Captured

- Project folder name: `taiwan-jackpot-genius`
- Product name: Taiwan Jackpot Genius
- MVP games: 大樂透, 威力彩, 今彩 539
- Preferred architecture: Next.js frontend, FastAPI backend, PostgreSQL, Redis, Python ML/data layer.
- Recommendation positioning: explainable statistical recommendation, not guaranteed prediction.
- Compliance baseline: age 18+ notice, non-guarantee disclaimer, responsible gaming prompts, privacy controls, account deletion.

## Suggested Next Implementation Step

Start with a narrow vertical slice:

1. Create shared game configuration for the three MVP games.
2. Scaffold the FastAPI service with validation tests for lottery rules.
3. Add a tiny draw-history fixture and importer test.
4. Add `GET /api/games` and `GET /api/games/{code}/draws`.
5. Scaffold the Next.js frontend only after the first API contract is executable.
