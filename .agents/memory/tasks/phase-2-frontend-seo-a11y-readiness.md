# Task Memory: Phase 2 Frontend SEO / Accessibility Readiness

狀態：Active
最後更新：2026-06-19

## Scope

This memory covers Goal-003 Slice 9: public route metadata, sitemap, robots,
and lightweight accessibility smoke coverage for the public read-only frontend.

## Accepted Behavior

| id | memory | evidence |
| --- | --- | --- |
| `seo-a11y-001` | Public metadata must describe Taiwan Jackpot Genius as a historical data and statistics product. Safe concepts are historical draws, trend review, rational participation, and no guaranteed result. | `apps/web/app/layout.tsx`, `apps/web/app/page.tsx`, `apps/web/app/games/[code]/page.tsx`, `apps/web/app/history/page.tsx`, `apps/web/app/trends/page.tsx` |
| `seo-a11y-002` | Metadata must avoid guaranteed-winning, prediction-certainty, investment-return, ticket-sale, ticket-agency, or Taiwan Lottery affiliation wording. | `apps/web/e2e/read-only-dashboard.spec.ts` |
| `seo-a11y-003` | Sitemap includes only the public read-only route set: `/`, `/games/lotto649`, `/games/super-lotto638`, `/games/daily-cash`, `/history`, and `/trends`. | `apps/web/app/sitemap.ts`, `apps/web/e2e/read-only-dashboard.spec.ts` |
| `seo-a11y-004` | Robots allows the public read-only route families and disallows non-public paths such as dashboard, API, admin, member, and recommendations. | `apps/web/app/robots.ts`, `apps/web/e2e/read-only-dashboard.spec.ts` |
| `seo-a11y-005` | Accessibility coverage in Slice 9 is smoke coverage only: route title, meta description, heading, visible `main`, accessible primary navigation, compliance copy, and no horizontal overflow. | `apps/web/e2e/read-only-dashboard.spec.ts`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `seo-a11y-pitfall-001` | Importing shared runtime values into Next.js metadata can fail if the shared package runtime files are not emitted where the package index expects them. | Use stable frontend-local display metadata until shared package runtime distribution is intentionally solved. |
| `seo-a11y-pitfall-002` | Exact browser title behavior can differ from assumed title-template composition. | Assert real browser titles in Playwright and make page titles explicit for public route metadata. |
| `seo-a11y-pitfall-003` | Broad nav link selectors become ambiguous as `/history` and `/trends` links are added to multiple pages. | Scope route-link assertions to the primary navigation or use href selectors for cross-page links. |
| `seo-a11y-pitfall-004` | Basic heading/main/nav checks are not a full accessibility audit. | Keep full keyboard, screen-reader, contrast, focus-order, landmark, and WCAG review as a separate hardening slice. |

## Deferred Work

- Production canonical URL / `metadataBase` policy.
- Open Graph and social preview metadata.
- Structured data / schema.org evaluation.
- Full WCAG audit.
- Keyboard-only and screen-reader validation.
- Frontend unit/component tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
