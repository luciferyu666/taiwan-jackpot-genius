# Goal-004 Quality Gate Expansion Verification

Status: Pass
Last updated: 2026-06-19
Implementation commit: `806d45e741fe6f082102dab08235b314cb5e08cb`
CI run URL: Not available / local verification only

## Scope Verified

Goal-004 Slice 1 added:

- `scripts/codex-check.ps1 -IncludeE2E` as an opt-in local E2E gate.
- `docs/goals/goal-004-quality-gate-expansion/slice-1-frontend-e2e-gate-readiness-strategy-brief.md`.
- `docs/quality/current-quality-gates-assessment.md`.
- `docs/quality/playwright-gate-readiness-plan.md`.

Default `.\scripts\codex-check.ps1 -SkipInstall` behavior remains unchanged.
GitHub Actions CI remains unchanged. No product UI, backend API, database
migration, automation, deployment, dependency, or external-tool behavior was
changed.

## Environment

| Field | Value |
| --- | --- |
| OS / shell | Windows / PowerShell |
| Python | `Python 3.12.10` |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| `package-lock.json` SHA-256 | `FFBD7C1FBC5567DA80BA3CE40B7004F77911E688A65EE7C5620234E3A16B0759` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

Python lockfile is not configured yet; `apps/api/pyproject.toml` is recorded
as the Python dependency definition hash.

## Commands and Results

| Command | Result |
| --- | --- |
| `git diff --check` | Pass. Git reported LF/CRLF normalization warning for `scripts/codex-check.ps1`; no whitespace errors. |
| `npm run typecheck:shared` | Pass. Shared TypeScript `tsc --noEmit` completed. |
| `npm run lint -w @taiwan-jackpot-genius/web` | Pass. Web ESLint completed. |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Pass. Web TypeScript `tsc --noEmit` completed. |
| `npm run build -w @taiwan-jackpot-genius/web` | Pass. Next.js 16.2.9 production build completed. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | Pass. 22 Playwright tests passed in 52.6s. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Pass. Default gate completed without running E2E. |
| `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` | Pass. Opt-in gate ran Playwright and completed. 22 Playwright tests passed in 53.1s. |

## Follow-up Revalidation: Game Detail Query Controls

Follow-up date: 2026-06-19
Follow-up fix commit: `088b945`

During a repeat Goal-004 Slice 1 validation run, the explicit Playwright command
initially failed 2 of 22 tests:

- `game detail draw history controls update read-only query state safely`
- `game detail draw history controls are usable on mobile`

Both failures showed visible, correctly rendered links with valid `href` values,
but the page URL did not update after clicking same-route query/hash controls on
`/games/[code]`. The fix changes only the game-detail draw-history query
controls from `next/link` to native anchors, preserving the same `href`, styling,
`aria-current`, and `#recent-draws` behavior while making browser navigation
deterministic.

Post-fix verification:

| Command | Result |
| --- | --- |
| `npm run test:e2e -w @taiwan-jackpot-genius/web -- -g "game detail draw history controls"` | Pass. 2 targeted Playwright tests passed. |
| `npm run typecheck:shared` | Pass. |
| `npm run lint -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run build -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | Pass. 22 Playwright tests passed. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Pass. Default gate still does not run E2E. |
| `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` | Pass. Opt-in gate ran 22 Playwright tests and completed. |

Scope confirmation: no product UI scope, backend route, API schema, migration,
automation, production deployment, external tool, dependency update, or
production configuration was added.

## Follow-up Revalidation: Explorer Query Controls

Follow-up date: 2026-06-19
Follow-up fix commit: `e81236d`

During the next resume validation run, the explicit Playwright command initially
failed 1 of 22 tests:

- `trend explorer query controls switch games, windows, top count, and mode`

The failed assertion showed the same class of issue as the game-detail controls:
the rendered `Top 10` link had the correct `href`, but clicking a same-route
query control on `/trends` did not update the URL from `top=8` to `top=10`.

The fix changes the dedicated `/history` and `/trends` query control links from
`next/link` to native anchors while preserving the same `href`, styling,
`aria-current`, and allowlisted query behavior. This keeps read-only query state
navigation deterministic across all current public query-control surfaces.

Post-fix verification:

| Command | Result |
| --- | --- |
| `npm run test:e2e -w @taiwan-jackpot-genius/web -- -g "(history explorer query controls|history explorer controls are usable|trend explorer query controls|trend explorer controls are usable)"` | Pass. 4 targeted Playwright tests passed. |
| `npm run typecheck:shared` | Pass. |
| `npm run lint -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run build -w @taiwan-jackpot-genius/web` | Pass. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | Pass. 22 Playwright tests passed. |
| `git diff --check` | Pass. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Pass. Default gate still does not run E2E. |
| `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` | Pass. Opt-in gate ran 22 Playwright tests and completed. |

Scope confirmation: no external skill, external script, external tool,
automation, product UI scope, backend route, API schema, migration, dependency
update, CI workflow, production deployment, production configuration, or
production write was added.

## Coverage Summary

Both full Codex checks reported:

- Python tests: `120 passed`.
- Warnings: 2 known warnings.
  - Starlette/FastAPI `TestClient` deprecation warning.
  - Alembic `path_separator` deprecation warning.
- Coverage: `TOTAL 1816 statements, 148 missed, 352 branches, 84 partial, 89%`.
- Coverage XML written to `coverage.xml` as a local generated artifact.

## Security and Dependency Scan

| Check | Result |
| --- | --- |
| Bandit | Pass. |
| Python dependency scan | Pass. No known vulnerabilities found. |
| npm audit through dependency scan | Completed with existing moderate advisory. |

Residual npm advisory:

- `postcss <8.5.10` via `next`, severity `moderate`.
- npm reports `2 moderate severity vulnerabilities`.
- Available force fix would install a breaking Next.js version path, so it
  remains a pre-production dependency review item rather than a Slice 1
  auto-fix.

## Gate Decision

Accepted for this slice:

- `.\scripts\codex-check.ps1 -SkipInstall` remains the default gate.
- `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` is available as a local
  opt-in blocking E2E gate.
- `npm run test:e2e -w @taiwan-jackpot-genius/web` remains the targeted frontend
  browser smoke command.

Deferred:

- Default local E2E gate.
- GitHub Actions E2E gate.
- Playwright artifact upload.
- Browser provisioning policy for CI.
- Frontend unit/component tests.
- Full WCAG accessibility audit.

## Strategy Self-Review

| Question | Result |
| --- | --- |
| Did the default gate stay unchanged? | Yes. Default `-SkipInstall` completed without Playwright. |
| Is E2E blocking when explicitly requested? | Yes. `-IncludeE2E` ran `npm run test:e2e -w @taiwan-jackpot-genius/web` and would fail through `Invoke-Step` on nonzero exit. |
| Did this slice avoid CI/browser provisioning risk? | Yes. `.github/workflows/ci.yml` was not changed. |
| Did this slice avoid product/backend/DB/deploy scope creep? | Yes. Only script and documentation/governance files changed. |

Rubric Judge decision: Pass.

Residual risk is acceptable for the current project stage because E2E is now
available as an explicit blocking local gate while default and CI promotion
remain gated behind browser provisioning, artifact, runtime, and flake policy
work.
