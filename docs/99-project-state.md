# Project State

Last updated: 2026-06-12

## Current Repository State

- Workspace path: `F:\Codex Projects\taiwan-jackpot-genius`
- Git repository initialized.
- Source plan copied to `docs/source/plan-v1.0.pdf`.
- Planning documents created from the v1.0 PDF.
- Codex workflow documented in `AGENTS.md` and `docs/codex-workflow.md`.
- Project check script created at `scripts/codex-check.ps1`.
- Development environment configured with Node/Python version files, `.env.example`, Docker Compose, PostgreSQL, Redis, and local startup scripts.
- MVP architecture decision: monorepo.
- Shared TypeScript package created at `packages/shared`.
- Shared lottery game configuration lives at `packages/shared/config/lottery-games.json`.
- Basic GitHub Actions CI created at `.github/workflows/ci.yml`.
- Python baseline is `3.12.10`.
- Product requirements document created at `docs/prd.md`.
- User roles and permission boundaries documented at `docs/user-roles.md`.
- Core user flows documented at `docs/core-user-flows.md`.
- `apps/api` FastAPI vertical slice has been scaffolded and tested.
- Fixture-backed draw history API has been scaffolded at `GET /api/games/{code}/draws`.
- Fixture-backed draw statistics API has been scaffolded at `GET /api/games/{code}/stats`.
- Docker Compose local PostgreSQL and Redis services are configured and currently used for development checks.
- `apps/web` and ML runtime have not been scaffolded yet.
- Git history contains the workspace initialization, API vertical slice, collaboration workflow, local environment, monorepo, CI, PRD, user roles, and core user-flow documentation commits.

## Decisions Already Captured

- Project folder name: `taiwan-jackpot-genius`
- Product name: Taiwan Jackpot Genius
- MVP games: 大樂透, 威力彩, 今彩 539
- Preferred architecture: Next.js frontend, FastAPI backend, PostgreSQL, Redis, Python ML/data layer.
- Recommendation positioning: explainable statistical recommendation, not guaranteed prediction.
- Compliance baseline: age 18+ notice, non-guarantee disclaimer, responsible gaming prompts, privacy controls, account deletion.

## Completed Implementation Step

FastAPI game-rule vertical slice:

- `GET /health`
- `GET /api/games`
- `GET /api/games/{code}`
- `POST /api/games/{code}/validate-selection`
- Domain validation, draw-history importer, draw-statistics, and API tests pass with `34 passed`.

Latest completed planning step:

- WBS-01.03 core user flows for guest, member, and admin journeys are documented in `docs/core-user-flows.md`.

Latest completed implementation step:

- WBS-02.03 draw statistics for hot numbers, cold numbers, frequency, missing periods, shared API schema, and `GET /api/games/{code}/stats`.

## Suggested Next Implementation Step

Start with a narrow vertical slice:

1. Add a minimal recommendation strategy using the existing game rules and stats.
2. Expose `POST /api/recommendations` with disclaimer acceptance and deterministic test coverage.
3. Keep recommendation output versioned with a model version such as `rules-v0.1.0`.
4. Replace fixture-backed draw history with database-backed import once official source terms and import strategy are confirmed.
