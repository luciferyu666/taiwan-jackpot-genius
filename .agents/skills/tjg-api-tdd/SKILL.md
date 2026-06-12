---
name: tjg-api-tdd
description: Use when adding or changing Taiwan Jackpot Genius FastAPI endpoints, API responses, request schemas, service-layer behavior, shared TypeScript API contracts, or API tests.
---

# TJG API TDD

Use this skill for backend API vertical slices and contract changes.

## Required Flow

1. Write or update API/domain tests first when practical.
2. Confirm the new test fails for the intended reason.
3. Implement the smallest passing behavior.
4. Update Pydantic schemas, shared TypeScript API types, and API contract docs together.
5. Refactor only under passing tests.
6. Run `.\scripts\codex-check.ps1 -SkipInstall` before completion.

## Operating System Gate

- API work must produce a narrow vertical slice, not broad scaffolding without executable behavior.
- Public response shape changes require synchronized FastAPI route, Pydantic schema, shared TypeScript schema, API contract, and tests.
- Endpoints touching lottery rules, draw data, recommendations, member records, result checking, auth, or admin flows must also load the matching domain/security skill.
- Do not mark an API task done without concrete test output or an explicit reason the relevant subsystem does not exist yet.

## API Surfaces

- `GET /api/games`
- `GET /api/games/{code}`
- `POST /api/games/{code}/validate-selection`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`
- `POST /api/recommendations`
- Future: `/api/backtests`, `/api/auth/*`, `/api/admin/*`

## Required Sync

- FastAPI route.
- Domain/service layer.
- Pydantic schema.
- Shared TypeScript schema.
- API contract docs.
- Unit/API tests.
- WBS/project state when behavior changes.
