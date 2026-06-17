# Task Memory: Phase 2 Frontend Scaffold

狀態：Active
最後更新：2026-06-17

## Scope

This memory covers WBS-06.01: the first Next.js frontend scaffold under `apps/web`.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `frontend-scaffold-001` | Start with a usable product dashboard rather than a pure marketing landing page. The first screen should expose supported games, workflows, API status, and disclaimer boundaries. | `apps/web/app/page.tsx`, `docs/information-architecture.md` |
| `frontend-scaffold-002` | Keep the first UI slice static but aligned to existing API contracts through typed helpers and shared TypeScript types. | `apps/web/src/lib/api-client.ts`, `packages/shared/src/api-schemas.ts` |
| `frontend-scaffold-003` | Next 16 can use native `eslint-config-next/core-web-vitals` and `eslint-config-next/typescript` flat config exports; avoid `FlatCompat` when possible. | `apps/web/eslint.config.mjs` |
| `frontend-scaffold-004` | On Windows paths with spaces, run frontend npm wrappers with `cwd: apps/web` and a simple `npm run lint` command. Avoid `--prefix` with absolute paths unless quoting is carefully tested. | `scripts/frontend-lint.mjs` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `frontend-pitfall-001` | ESLint 10 triggered compatibility errors with Next / React lint plugin configuration during this scaffold. | Pin ESLint to `9.39.4` through root `overrides` and `apps/web` devDependencies until the toolchain is re-evaluated. |
| `frontend-pitfall-002` | Regenerating `package-lock.json` on Windows may include only current-platform SWC packages, causing Next to warn about missing SWC metadata. | Run Next's lockfile patch from repo root: `node -e "require('next/dist/lib/patch-incorrect-lockfile').patchIncorrectLockfile('apps/web').then(() => console.log('patch complete'))"` then run `npm install`. |
| `frontend-pitfall-003` | `exactOptionalPropertyTypes` rejects passing `undefined` to optional props. | Use conditional prop spreads or explicit `number | undefined` types. |
| `frontend-pitfall-004` | Running `tsc` and `next build` in parallel can race on `.next/types` files and produce false missing-file errors. | Run frontend type check and Next build sequentially. |
| `frontend-pitfall-005` | Chrome headless screenshots on this Windows host may apply automatic dark-color transformation even when CSS and meta declare a light color scheme. | Verify responsive layout with CDP metrics such as `innerWidth`, `documentScrollWidth`, and overflow element checks; treat color in headless screenshots as environment-dependent unless reproduced in an interactive browser. |

## Task Exit State

- `apps/web` exists as a Next.js 16 / React 19 / TypeScript / Tailwind CSS workspace.
- Home dashboard, loading, error, and not-found states exist.
- Frontend lint, type check, and build pass for the scaffold.
- Data-driven game, history, analytics, recommendation, auth, member dashboard, and admin pages are not implemented yet.
- Frontend E2E tests are not implemented yet.

## Next Useful Task Memories

- `phase-2-frontend-game-page.md` after the first API-backed game/detail page is implemented.
- `phase-2-frontend-recommendation-flow.md` after the first disclaimer-gated recommendation UI is implemented.
