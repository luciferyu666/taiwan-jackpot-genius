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
- Domain validation, draw-history importer, and API tests pass with `25 passed`.

Latest completed planning step:

- WBS-01.03 core user flows for guest, member, and admin journeys are documented in `docs/core-user-flows.md`.

Latest completed implementation step:

- WBS-02.02 draw-history fixture, importer validation, shared API schema, and `GET /api/games/{code}/draws`.

## Suggested Next Implementation Step

Start with a narrow vertical slice:

1. Add basic draw statistics on top of the fixture-backed draw repository.
2. Expose `GET /api/games/{code}/stats`.
3. Add frontend scaffolding only after the draw and stats API contracts are both executable.
4. Replace fixture-backed draw history with database-backed import once official source terms and import strategy are confirmed.
