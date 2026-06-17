# Verification Evidence: Homepage Games Stats Frontend

日期：2026-06-17
狀態：Local verification

## Scope

This verification covers the first API-backed homepage visualization slice:

- `/`
- `GET /api/games` frontend consumption
- `GET /api/games/{code}/stats?limit=30&top=6` frontend consumption
- API status, fallback, empty/error states
- hot/cold numbers and frequency summaries
- responsive desktop/mobile layout
- responsible gaming and non-guarantee copy visibility

## Traceability

| Field | Value |
| --- | --- |
| Source commit before this slice | `01e5e3a41b8da72944f19e598ed3cd9faffd3e1f` |
| Branch | `main` |
| CI run URL | Not available; local-only verification |
| Worktree status during verification | Dirty with WBS-06 homepage Games/Stats frontend changes |

## Runtime Versions

| Runtime | Version |
| --- | --- |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |

## Dependency Hashes

| File | SHA-256 |
| --- | --- |
| `package-lock.json` | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Commands Run

| Command | Result |
| --- | --- |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Passed |
| `npm run lint -w @taiwan-jackpot-genius/web` | Passed |
| `npm run build -w @taiwan-jackpot-genius/web` | Passed; homepage is dynamic server-rendered |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; 66 backend tests, 86% total coverage, Alembic dry-run passed |

## Local Servers

Backend API:

```text
http://127.0.0.1:18080
```

Production frontend server:

```text
http://127.0.0.1:13002
```

Frontend environment:

```text
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:18080
```

## Browser Verification

Method:

- System Chrome launched headless with Chrome DevTools Protocol.
- No Playwright dependency was added to the repository.
- Screenshots were saved under ignored local `logs/` files:
  - `logs/home-desktop-cdp.png`
  - `logs/home-mobile-cdp.png`

Validated:

- Desktop viewport `1440x1100`:
  - `/` loaded with title `Taiwan Jackpot Genius`.
  - API status showed connected state.
  - 大樂透、威力彩、今彩 539 were visible.
  - 熱門號、冷門號、頻率 summaries were visible.
  - `不保證中獎` and `不販售彩券` copy were visible.
  - No horizontal overflow.
  - No console warnings or errors.
- Mobile viewport `390x900`:
  - Same content checks passed.
  - Document scroll width matched viewport width.
  - No horizontal overflow.
  - No console warnings or errors.

## Verification Limits

- Frontend unit tests are not implemented yet.
- Frontend E2E tests are not implemented yet.
- Dedicated game detail, draw-history, trend-analysis, and recommendation UI pages remain future WBS-06 slices.
- The homepage currently renders a snapshot directly in a server component; query cache and charting libraries remain deferred.

## Security / Privacy Notes

- This slice does not add authentication, cookies, tokens, member data storage, or third-party browser scripts.
- User-facing copy keeps the lottery-randomness and non-guarantee boundary visible.
- API fallback uses shared checked-in game configuration and does not fetch external data sources.

## Residual Risk

- npm audit still reports 2 moderate Next/PostCSS advisories; the high-severity gate passes and the suggested automatic fix is not appropriate without dependency review.
- The page links to some routes that remain future slices and may render not-found until those pages are implemented.
- Browser verification is local-only until CI/E2E infrastructure is added under WBS-14.
