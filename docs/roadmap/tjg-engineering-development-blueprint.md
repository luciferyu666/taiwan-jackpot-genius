# TJG Engineering Development Blueprint v0.1

Status: Accepted roadmap baseline
Last updated: 2026-06-19
Owning ADR: `docs/adr/ADR-Plan-001-tjg-engineering-development-blueprint.md`

## 1. Purpose

This document is the accepted Engineering Roadmap / WBS schedule baseline for Taiwan Jackpot Genius (TJG).

It converts the Notion engineering blueprint into a repo-local execution reference for:

- Master WBS scope sequencing.
- Milestone planning.
- MVP priority ordering.
- Epic / Issue planning.
- Codex task handoff.
- Roadmap governance.

This is a planning baseline, not evidence that every item is implemented. Actual implementation state remains tracked in `docs/99-project-state.md`, `docs/project-state/`, `docs/10-wbs.md`, verification evidence, and Git history.

## 2. Sources

Accepted baseline source:

- Notion source: `TJG Engineering Roadmap / WBS - TJG Engineering Development Blueprint v0.1`, `https://app.notion.com/p/382baa9ca5ec80409830cc05ce0f2c0b`.
- Fetch note: confirmed on 2026-06-18 Asia/Taipei that this page resolves with the accepted roadmap baseline title and content.
- Notion confirmation: `已確認兩個 Notion 頁面`, `https://app.notion.com/p/382baa9ca5ec8065a481e66342567589`.

Supporting source:

- Notion source: `Taiwan Jackpot Genius 工程開發藍圖`, `https://app.notion.com/p/382baa9ca5ec80dc8547d767f6af82b5`.
- This was the complete engineering blueprint source used to create the repo-local baseline.

Related repo sources:

- `docs/wbs-master-backlog.md`
- `docs/wbs-numbering-policy.md`
- `docs/01-roadmap.md`
- `docs/architecture/tjg-system-design-spec.md`
- `docs/99-project-state.md`
- `.agents/memory/project.md`

## 3. Product and Engineering Boundaries

All roadmap execution inherits TJG product boundaries:

- No lottery ticket sales.
- No ticket purchase agency.
- No prize redemption.
- No guaranteed winning.
- No prediction certainty.
- No investment return promise.
- No implication of Taiwan Lottery affiliation.

Roadmap items that mention automation, official data import, model ranking, notifications, deployment, or external tools are future scoped work and must still pass the project gates for source terms, security, privacy, human approval, testing, and release verification before implementation.

## 4. WBS Module Map

The engineering blueprint groups TJG into 17 major work areas.

| WBS | Area | Roadmap role | Current repo status source |
| --- | --- | --- | --- |
| WBS-00 | Foundation & Engineering Workspace | Project setup, local environment, Codex workflow, CI, Agent governance | `docs/99-project-state.md`, `docs/wbs-00-completion-report.md` |
| WBS-01 | Product Requirements & Information Architecture | PRD, roles, core flows, feature specs, sitemap | `docs/wbs-01-completion-report.md` |
| WBS-02 | Database & Persistence | Schema, migrations, constraints, indexes, backup strategy | `docs/wbs-master-backlog.md` |
| WBS-03 | Lottery Data Pipeline | Official source review, import, cleaning, idempotency, quality report | `docs/data/official-import-pipeline.md` |
| WBS-04 | Backend Core API | FastAPI services for games, draws, stats, recommendations, result checks, backtesting | `docs/04-api-contract.md` |
| WBS-05 | API Contract & Integration | REST conventions, OpenAPI, contract sync, shared types | `packages/shared`, `docs/04-api-contract.md` |
| WBS-06 | Frontend System | Next.js UI, design system, homepage, history, recommendation, analytics, dashboard | `apps/web`, `docs/frontend-design-foundation.md`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| WBS-07 | Member System | Register, login, session, recommendation records, privacy rights | `docs/security/auth-rbac-recommendation-records-review.md` |
| WBS-08 | Security / Permission / Privacy | OWASP, ASVS, RBAC, auth hardening, privacy controls, audit | `docs/security-review-checklist.md` |
| WBS-09 | AI / ML Recommendation | Feature engineering, baseline, rule-based and ML strategies, model versioning | `docs/ml/backtesting-discipline.md` |
| WBS-10 | Analytics & Charts | Frequency, gaps, odd/even, high/low, sum ranges, visualizations | `GET /api/games/{code}/stats`, frontend roadmap |
| WBS-11 | Recommendation Records / Result Checking / Notifications | Saved recommendations, result checks, post-draw evaluation, notifications | `docs/domain-result-checking.md` |
| WBS-12 | Admin Console | Import status, model versions, users, monitoring, system controls | Planned |
| WBS-13 | Responsible Gaming / Compliance Content | Disclaimers, risk notices, AI wording control, terms/privacy content | `docs/05-compliance-and-responsible-gaming.md` |
| WBS-14 | Test & QA | Unit, integration, frontend, E2E, data quality, ML leakage, non-functional tests | `docs/verification/README.md` |
| WBS-15 | Deployment / Operations / DevOps | CI/CD, Docker, scheduling, logging, monitoring, backup, rollback | `infra`, `.github/workflows/ci.yml` |
| WBS-16 | Documentation / Planning / Delivery | Architecture, roadmap, issue/milestone planning, acceptance criteria, runbooks | `docs/wbs-master-backlog.md` |

## 5. MVP Priority Order

### P1: Data and Display Foundation

Goal:

- Establish project foundation, persistence baseline, official-history import path, historical query APIs, and first usable frontend views.

Primary WBS:

- WBS-00
- WBS-01
- WBS-02
- WBS-03
- WBS-04
- WBS-05
- WBS-06
- WBS-14
- WBS-16

Required gates:

- Official source terms reviewed before remote automation.
- Data import fixture/dry-run tests.
- Number range, count, duplicate, date, and draw uniqueness validation.
- API contract and shared TypeScript sync.

### P2: Statistics and Baseline Recommendation

Goal:

- Add statistics services, trend chart data, random/rule-based recommendation, recommendation explanation, and compliance disclaimer UX.

Primary WBS:

- WBS-04
- WBS-05
- WBS-06
- WBS-09
- WBS-10
- WBS-13
- WBS-14

Required gates:

- Uniform-random baseline exists.
- No future draw leakage.
- Recommendation copy does not imply guaranteed winning or prediction certainty.
- Model version is preserved in API and persistence records.

### P3: Member and Result Checking

Goal:

- Implement member registration/login hardening, saved recommendations, post-draw result checking, and member dashboard flow.

Primary WBS:

- WBS-02
- WBS-04
- WBS-05
- WBS-06
- WBS-07
- WBS-08
- WBS-11
- WBS-14

Required gates:

- Own-user record boundaries.
- Auth and RBAC review.
- No sensitive identifiers in logs.
- Result-checking domain tests and API tests.
- Frontend member workflow verification.

### P4: Advanced AI, Backtesting, and Admin

Goal:

- Add backtesting center, model version management, strategy comparison, ML ranker experiments, and admin review controls.

Primary WBS:

- WBS-02
- WBS-04
- WBS-05
- WBS-09
- WBS-10
- WBS-12
- WBS-14

Required gates:

- Walk-forward validation.
- Strategy compared against uniform-random.
- Model/version registry.
- Admin authorization.
- Backtest artifacts preserve data version and evaluation window.

### P5: v1.0 Production Readiness

Goal:

- Complete security hardening, performance work, monitoring, backup/restore, release checklist, and production readiness review.

Primary WBS:

- WBS-08
- WBS-13
- WBS-14
- WBS-15
- WBS-16

Required gates:

- Security review.
- Dependency vulnerability review.
- Secrets scan.
- Rate limiting and abuse protection.
- Deployment rollback plan.
- Backup and restore verification.
- Release evidence package.

## 6. Milestone Schedule Baseline

| Milestone | Name | Outcome | Main WBS | Status in current repo |
| --- | --- | --- | --- | --- |
| M1 | Project Foundation | Monorepo, local env, basic CI, Codex workflow, initial frontend/backend skeleton | WBS-00, WBS-01, WBS-16 | Mostly done |
| M2 | Lottery Data Core | Data model, official import baseline, draw query APIs, data validation | WBS-02, WBS-03, WBS-04, WBS-05, WBS-14 | Partial |
| M3 | Analytics Dashboard | Statistics services and trend visualization pages | WBS-04, WBS-05, WBS-06, WBS-10, WBS-14 | Partial; read-only dashboard app shell, homepage data-state integration, game detail / recent draw history route, draw-history controls, lightweight historical trend visualization, dedicated `/history` explorer, dedicated `/trends` explorer, public metadata / sitemap / robots readiness, and explicit frontend smoke/E2E route regression complete |
| M4 | Recommendation MVP | Baseline recommendation strategies, explanation, recommendation UI, disclaimer flow | WBS-04, WBS-05, WBS-06, WBS-09, WBS-13, WBS-14 | Partial |
| M5 | Member System | Auth, member dashboard, saved recommendations, result checking | WBS-02, WBS-04, WBS-05, WBS-06, WBS-07, WBS-08, WBS-11, WBS-14 | Partial |
| M6 | Backtesting & Model Versioning | Walk-forward backtesting, model/version management, strategy comparison center | WBS-02, WBS-04, WBS-05, WBS-09, WBS-12, WBS-14 | Planned / partial baseline |
| M7 | Admin, Security, Production Readiness | Admin console, security hardening, deployment, observability, backup/restore | WBS-08, WBS-12, WBS-14, WBS-15, WBS-16 | Planned |

Milestone statuses are repo-state summaries, not contractual delivery promises.

## 7. Current Next-Slice Recommendation

Given the current repo state, use `docs/roadmap/next-engineering-task-layers.md` as the active task routing guide.

The first executable contracts for these slices now live under `docs/goals/`. Use the Goal Contract files as the execution layer before starting implementation.

1. Latest completed frontend/governance slice: Goal-003 Slice 9 SEO / metadata / sitemap / accessibility readiness, followed by Goal-004 Slice 1 frontend E2E gate readiness as local opt-in only. This does not complete draw-number/date backend lookup, pagination, full historical search, trend date-range filtering, chart-data APIs, production canonical URL policy, full WCAG audit, frontend unit tests, CI E2E provisioning, or default E2E gate promotion.
2. Parallel hardening: Goal-001 production-hardening backlog, import data-quality specs, parser planning, DB/migration quality, and security boundary checklist.
3. Next explicit implementation choice: Goal-003 draw-number/date backend lookup hardening, trend date-range filtering / chart-data contract planning, production SEO/a11y hardening, or Goal-004 CI Playwright provisioning / artifact policy.
4. Deferred until separate approval: remote official download, scheduled import, member result-checking UI, notifications, ML ranker, unattended automation, and production deployment.

## 8. Acceptance Criteria for Roadmap Use

This blueprint is valid as a planning baseline when:

- New issues and Codex tasks reference Master WBS IDs from `docs/wbs-master-backlog.md`.
- Roadmap priority uses P1-P5 from this document.
- Milestones use M1-M7 from this document.
- Product boundaries from `AGENTS.md` and `docs/prd.md` are preserved.
- Implementation status is checked against Git, tests, and project-state docs before claiming completion.
- Security, privacy, data import, ML/backtesting, and release gates are applied before implementation work.

## 9. Maintenance Rules

Update this document when:

- Master WBS scope changes.
- Milestone order changes.
- A WBS moves from Planned to Partial or Done in a meaningful way.
- A new project-state snapshot supersedes the current next-slice recommendation.
- The Notion source page is edited with materially different priorities.

Synchronization targets:

- `docs/01-roadmap.md`
- `docs/wbs-master-backlog.md`
- `docs/99-project-state.md`
- `docs/project-state/`
- `.agents/memory/project.md`
- relevant GitHub Issues / Notion task pages after GitHub integration exists.
