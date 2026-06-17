# Monorepo Architecture

Taiwan Jackpot Genius uses a monorepo for the MVP.

## Decision

Use one repository for frontend, backend, shared contracts, ML code, infrastructure, scripts, and documentation.

Rejected alternative: separated frontend and backend repositories.

## Rationale

- MVP development needs fast cross-service changes.
- API response types, game configuration, and frontend usage should stay aligned.
- Codex can reason across product docs, backend code, frontend code, and shared contracts in one workspace.
- One repository keeps WBS tracking, local scripts, and CI checks simpler during early development.

Separated repositories can be reconsidered after v1.0 if independent release cadence, team boundaries, or access control require it.

## Workspace Boundaries

```text
apps/web              Next.js frontend scaffold
apps/api              FastAPI backend
packages/shared       Shared TypeScript types, API schemas, and game config
packages/config       Shared TypeScript/tool config
ml                    ML, feature engineering, scoring, and backtesting
data                  Local development data only
infra                 Infrastructure and deployment assets
docs                  Product, WBS, architecture, and workflow docs
scripts               Local development and verification scripts
tests                 Cross-service tests
```

## Shared Package

`packages/shared` is the first shared monorepo package.

It owns:

- TypeScript API response types.
- TypeScript request types for API calls.
- Shared lottery game configuration JSON.
- Typed exports for game config lookup.

Important files:

```text
packages/shared/config/lottery-games.json
packages/shared/src/api-schemas.ts
packages/shared/src/lottery-games.ts
packages/shared/src/index.ts
```

## Backend Usage

The FastAPI service reads game rules from:

```text
packages/shared/config/lottery-games.json
```

This prevents the backend and future frontend from maintaining separate hard-coded lottery rule tables.

The backend can override the config path for tests or deployment with:

```text
TJG_GAME_CONFIG_PATH
```

## Frontend Usage

`apps/web` is the first Next.js frontend scaffold.

It currently owns:

- App Router layout and home dashboard.
- Tailwind CSS token baseline and number-ball/disclaimer UI primitives.
- Loading, error, and not-found states.
- API client URL helper for `NEXT_PUBLIC_API_BASE_URL`.
- Frontend lint, type check, and build scripts.

## Type Check

Run TypeScript workspace checks:

```powershell
npm run typecheck
```

Run the full project check:

```powershell
.\scripts\codex-check.ps1
```
