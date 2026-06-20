# TJG Detailed Engineering Implementation Blueprint

Status: Active implementation blueprint
Version: v0.1
Created: 2026-06-20
Source: `https://app.notion.com/p/384baa9ca5ec8009b9d2d39f9c379353`
Related baseline: `docs/roadmap/tjg-engineering-development-blueprint.md`

## 1. Purpose

This document converts the Notion page `Taiwan Jackpot Genius 詳細工程任務拆解實作藍圖`
and the current repository state into a repo-local engineering execution
blueprint.

It is a planning and delivery-control document. It does not implement runtime
behavior.

Use this document for:

- milestone sequencing
- WBS implementation task breakdown
- Goal Contract selection
- GitHub issue planning
- dependency and deferred-work tracking
- validation and release-readiness standards
- Codex task handoff

This document complements, but does not replace:

- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `docs/roadmap/next-engineering-task-layers.md`
- `docs/wbs-master-backlog.md`
- `docs/99-project-state.md`
- `docs/goals/`
- `.agents/memory/project.md`

## 2. Scope Boundary

This blueprint preserves the requested non-impact boundary:

- no runtime changes
- no frontend UI changes
- no backend API changes
- no migrations
- no dependency changes
- no automation enablement
- no production workflow changes

All listed implementation tasks are future work unless they are explicitly
marked as complete in the current repository state.

## 3. Product Boundary

Taiwan Jackpot Genius must remain:

- non-ticket-sales
- non-purchase-agency
- non-betting
- non-prize-redemption
- non-winning-guarantee
- non-investment-return-promise
- not affiliated with Taiwan Lottery

Recommended Chinese boundary wording:

```text
非彩券販售、非代購、非投注、非兌獎、非中獎保證
```

Engineering implication:

- Recommendation copy must describe historical-data, statistical, model, or
  rule-based reference only.
- ML and backtesting work must compare against a uniform random baseline.
- Public UI, API responses, SEO metadata, assistant responses, membership copy,
  and notifications must not imply guaranteed winning, prediction certainty, or
  investment return.

## 4. WBS Numbering Normalization

The Notion implementation page groups tasks by practical engineering domains.
The repository already has a canonical Master WBS numbering policy.

For all GitHub issues, Goal Contracts, Codex tasks, commits, and roadmap notes,
use repo canonical numbering:

| Canonical WBS | Meaning |
| --- | --- |
| WBS-00 | Project foundation, Agent OS, engineering workspace |
| WBS-01 | Product requirements and information architecture |
| WBS-02 | Database and persistence |
| WBS-03 | Lottery historical data collection, import, and processing |
| WBS-04 | Backend core API |
| WBS-05 | API contract and integration |
| WBS-06 | Frontend system |
| WBS-07 | Member system |
| WBS-08 | Security, permission, and privacy |
| WBS-09 | AI / ML recommendation |
| WBS-10 | Analytics and charts |
| WBS-11 | Recommendation records, result checking, and notifications |
| WBS-12 | Admin console |
| WBS-13 | Responsible-gaming, compliance copy, and content pages |
| WBS-14 | Testing and quality assurance |
| WBS-15 | Deployment, operations, and DevOps |
| WBS-16 | Documentation, planning, and delivery management |

Do not reuse the Notion page's local WBS labels when they conflict with the
canonical Master WBS.

## 5. Current Repository Baseline

Current repository state at blueprint creation:

| Area | Current state |
| --- | --- |
| Goal-001 | Official Data Import Pipeline is accepted as a local auditable vertical slice only. Remote official download, scheduled sync, XLSX production parser, missing-period checks, and admin import review UI remain deferred. |
| Goal-002 | Recommendation Result Checking Domain Service is complete through Slice 8, including local/test persistence, check-and-persist orchestration, owner-scoped `POST /check`, owner-scoped `GET /result`, and API polish. Production auth hardening, batch checks, member result UI, and notifications remain deferred. |
| Goal-003 | Frontend Read-only Dashboard is complete through Slice 9, including public homepage, game detail, `/history`, `/trends`, metadata, sitemap, robots, accessibility smoke, and Playwright route smoke coverage. Draw-number/date backend lookup, trend date-range filtering, chart-data API, full WCAG audit, and production SEO remain deferred. |
| Goal-004 | Quality Gate Expansion is complete through Slice 8. Local opt-in Playwright gate, plan compliance governance, evidence template, pilot adoption, CI evidence policy, artifact policy, manual-only Playwright workflow, and first-run evidence checklist exist. First real GitHub Actions run evidence, default E2E promotion, branch protection, and automated scoring remain deferred. |
| Goal-005 | Web App MVP Demo Packaging is complete through Slice 1 as public presentation readiness: homepage demo narrative, static `/recommendations/today`, static `/pricing`, sitemap/robots coverage, demo scope documentation, and expanded Playwright route smoke coverage. Real billing, production auth, member result UI, ML Ranker, notifications, automation, and production deployment remain deferred. |
| Backend tests | 120 Python tests pass in the current baseline. |
| Frontend E2E | 26 Playwright route smoke tests pass after Goal-005 Slice 1 through the explicit command; CI first-run evidence remains blocked pending a human GitHub Actions run. |
| Security/dependency | Bandit and Python dependency scan pass; existing moderate Next/PostCSS npm advisory remains a pre-production dependency review item. |

## 6. Milestone Structure

This milestone overlay aligns the Notion page's M0-M7 framing with the accepted
repo roadmap. It is an execution overlay, not a replacement for the accepted
Engineering Roadmap.

| Milestone | Name | Objective | Current state | Exit criteria |
| --- | --- | --- | --- | --- |
| M0 | Agent OS and governance baseline | Keep Codex work bounded by memory, skills, Goal Contracts, Strategy Briefs, verification evidence, Rubric Judge, and Plan Compliance. | Mostly complete; maintained through WBS-00 / WBS-16. | Non-trivial tasks have strategy, evidence, and state/memory sync. No unattended automation. |
| M1 | Data and draw core | Make official data import, draw persistence, draw query, and data-quality reporting reliable. | Local auditable slice exists. Production hardening deferred. | Data import is audited, reproducible, source-traced, and production policy is defined. |
| M2 | Recommendation and result-checking core | Keep recommendation generation, saved records, result checking, and owner-boundary APIs testable. | Goal-002 complete through local/test API polish. | Production auth hardening and member result UI prerequisites are clear. |
| M3 | Public read-only frontend | Provide safe public read-only discovery, history, trends, metadata, and route smoke coverage. | Goal-003 complete through Slice 9. | Public read-only route coverage remains stable; production SEO/a11y gaps are tracked. |
| M4 | Quality gate expansion | Expand quality gates from backend checks to frontend E2E, evidence capture, plan compliance, and release-readiness residual-risk reporting. | Goal-004 complete through Slice 5. | CI browser provisioning and artifact upload can be implemented safely in a later slice. |
| M5 | Member, auth hardening, and result UX | Harden auth and expose owner-scoped saved recommendation/result flows to members. | MVP auth and recommendation records exist; production hardening deferred. | JWT secret gate, refresh/revocation, rate limiting, password reset, audit logging, and owner-boundary regression pass. |
| M6 | Backtesting, ML, and model governance | Add feature snapshots, walk-forward validation, model registry, and ML experiments under no-guarantee policy. | Rule-based recommendation and walk-forward baseline exist. | Every strategy is compared to random baseline and preserves data/model versions. |
| M7 | Production readiness | Add security hardening, CI/CD maturity, observability, backup/restore, dependency remediation, and release evidence. | Planned / partial. | Production release checklist passes with rollback and security evidence. |

## 7. WBS Implementation Tasks

### WBS-00: Project Foundation And Agent OS

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain Codex operating rules | `AGENTS.md`, `docs/codex-workflow.md`, `.agents/memory/*` | Codex retrieves memory before non-trivial work; forbidden scope is explicit. | None | None |
| Maintain project skills and skill registry | `.agents/skills/*/SKILL.md`, `docs/skill-registry.md` | External skills are not installed without review; project skills do not override security/testing rules. | Agent governance baseline | External tool/skill adoption PoCs |
| Maintain Goal/Rubric workflow | `docs/goals/`, `docs/agent/rubrics/`, `docs/quality/*` | Non-trivial work has Goal Contract, Strategy Brief, verification evidence, and Rubric Judge result. | Goal-Oriented Agent Management | Automated scoring |

### WBS-01: Product Requirements And Compliance Boundary

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Preserve product boundary | PRD, compliance docs, content rules | No UI/API/SEO copy implies guaranteed winning, betting, purchase agency, prize redemption, or investment return. | WBS-00 | Full legal review |
| Maintain user flows | PRD, sitemap, role docs | Visitor, member, admin, operator, and reviewer flows are separated. | Product boundary | Admin/member advanced flows |
| Enforce forbidden wording checks | Playwright smoke, content rules | Public routes avoid forbidden terms and show responsible-gaming / 18+ notices. | WBS-06, WBS-14 | Assistant response safety tests |

### WBS-02: Database And Persistence

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain core schema | SQLAlchemy models, Alembic migrations | Migration dry-run passes; no raw internal objects leak through APIs. | WBS-04 / WBS-05 contracts | Production migration rollback runbook |
| Harden recommendation result persistence | repository tests, uniqueness policy | Owner-scoped result APIs cannot leak cross-user data; duplicate result policy is deterministic. | Goal-002 | Batch result records |
| Add production migration policy | migration runbook, downgrade policy, DB versioning notes | Dry-run policy and rollback expectations are documented before production DB use. | Existing Alembic baseline | Backup/restore verification |

### WBS-03: Lottery Data Pipeline

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain official format v1 | `docs/data/official-draw-format-v1.md`, parser tests | Game name, draw number, draw date, sales amount/count, total prize, winning numbers, and special/second-area numbers normalize deterministically. | Official source review | XLSX production parser |
| Harden data-quality checks | missing-period, future-date, yearly-completeness specs/tests | Quality report flags issues without auto-correcting official data. | Local import pipeline | Admin review UI |
| Remote download PoC | source terms review, dry-run-only downloader, checksum verification | No production write; no schedule; source terms and rollback path documented. | Data-quality specs | Scheduled sync |

### WBS-04: Backend Core API

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain public games/draws/stats APIs | FastAPI routes, Pydantic schemas, tests | `GET /api/games`, `GET /api/games/{code}`, `GET /draws`, and `GET /stats` remain stable and typed. | WBS-02 / WBS-03 | Pagination and draw lookup hardening |
| Maintain recommendation API | route, service, tests, shared schema | `disclaimerAccepted: true` is required; model version and explanation are preserved. | Stats service | ML ranker |
| Maintain result-checking APIs | `POST /check`, `GET /result`, tests | Owner-boundary tests pass; read endpoint does not mutate; duplicate policy is explicit. | WBS-02 / WBS-11 | Batch checks, notifications |

### WBS-05: API Contract And Integration

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Keep shared schemas synchronized | `packages/shared/src/*`, API docs | Public API response shape changes update tests, docs, and shared TypeScript contracts. | WBS-04 | OpenAPI snapshot enforcement |
| Add draw lookup contract planning | API contract note, tests-first plan | Draw-number/date lookup is specified before frontend uses it. | Goal-003 deferred gaps | Full historical search |
| Add chart-data contract planning | stats/chart contract, examples | Chart data is historical-only and does not imply predictive certainty. | WBS-10 | Rich charting dependency evaluation |

### WBS-06: Frontend System

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain public read-only dashboard | Next.js routes, adapters, Playwright smoke | Public routes remain read-only and avoid member/admin mutation flows. | WBS-04 APIs | Production canonical URL |
| Harden history/trends explorers | query allowlist, backend lookup plan | Invalid query fallback is safe; loaded-row filtering is not overclaimed as full search. | WBS-05 lookup contracts | Pagination and full historical search |
| Add member result UI | `/dashboard/*`, owner-scoped API consumption | No cross-user leakage; auth hardening is complete first. | WBS-07 / WBS-11 | Notifications |

### WBS-07: Member System

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain Auth MVP | register/login/me tests | Age/terms gates and own-user boundaries remain tested. | WBS-02 | OAuth/SSO |
| Production auth hardening | JWT secret gate, refresh/revocation, rate limiting, password reset, audit logging | No tokens in logs; security tests pass; production secret misconfiguration fails closed. | Auth MVP | Account deletion/export |
| Member recommendation history | backend + frontend tests | Member can view own saved recommendations only. | Auth hardening | Result notification preferences |

### WBS-08: Security, Permission, And Privacy

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain security baseline | security checklist, Bandit, dependency scan | Security scan passes or documented exception exists. | WBS-14 | ASVS mapping |
| Privacy data classification | data inventory, retention policy | Member data and artifacts are classified before production. | WBS-07 | Deletion/export implementation |
| Owner-boundary regression suite | API tests, frontend smoke where relevant | Cross-user probing returns generic errors and no metadata. | Result/member APIs | Admin RBAC |

### WBS-09: AI / ML Recommendation

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain baseline strategies | random baseline, rule-based baseline, tests | Every recommendation strategy has version and explanation. | Stats service | ML ranker |
| Feature snapshot schema | feature definitions, no-leakage tests | Future draw data is never used in training/scoring/evaluation. | Official data hardening | Feature store |
| ML ranker experiment policy | experiment docs, backtest report template | Strategy must beat or be compared against uniform random before promotion; no guarantee wording. | Backtesting engine | Production model serving |

### WBS-10: Analytics And Charts

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain current stats | hot/cold/frequency/missing-period tests | Stats are calculated from historical draws only. | Draw repository | Expanded statistics |
| Chart-data API planning | API contract, sample response, tests-first plan | Chart payloads are typed and do not require frontend hard-coded lottery rules. | WBS-05 | Charting library adoption |
| Educational statistics copy | docs/content guidance | Copy explains randomness and limitations. | WBS-13 | Assistant explanations |

### WBS-11: Recommendation Records, Result Checking, And Notifications

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain saved recommendation records | persistence, APIs, member tests | Guests remain unsaved; members can list own records. | Auth MVP | Retention policy |
| Maintain result-checking service | domain + persistence + API tests | Prize-tier/checking behavior remains deterministic and auditable. | Draw data | Official rule expansion |
| Notifications planning | notification policy, consent model | No external notifications without explicit approval and consent handling. | Auth hardening | Email/SMS/push integrations |

### WBS-12: Admin Console

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Admin import review planning | UX/API plan, RBAC plan | Admin can review import status without raw sensitive payload leakage. | Official import hardening | UI implementation |
| Model/backtest admin planning | model registry plan, backtest summary | Admin views model versions and evaluation windows. | ML/backtesting | Production model ops |
| System status dashboard planning | runbook, status fields | No production secrets or member data exposed. | Observability | Implementation |

### WBS-13: Responsible-Gaming And Compliance Content

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain disclaimers | UI copy, content docs | Disclaimer concept appears in recommendation-facing flows. | Product boundary | Legal review |
| Add responsible-gaming pages | `/responsible-gaming`, terms, privacy | Public pages avoid betting encouragement and include budget reminder / 18+ notice. | Frontend content plan | Localization |
| AI wording control | forbidden wording list, tests | AI/ML copy never implies certainty or ROI. | WBS-09 / WBS-10 | Assistant guardrails |

### WBS-14: Testing And Quality Assurance

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain `codex-check` baseline | scripts, verification docs | `.\scripts\codex-check.ps1 -SkipInstall` passes after changes. | Tooling baseline | Faster split gates |
| Maintain local opt-in E2E | Playwright tests, `-IncludeE2E` | 22 current route smoke tests pass when E2E is requested. | Frontend routes | CI E2E |
| Implement CI E2E readiness follow-up | browser provisioning plan, artifact upload implementation | Artifact policy and privacy gates are followed; CI E2E is explicit. | Goal-004 Slice 5 | Default gate promotion |
| Maintain plan-compliance gate | evidence template, pilot, Rubric Judge | Completion claims include evidence and residual risks. | Agent OS | Automated scoring |

### WBS-15: Deployment, Operations, And DevOps

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain local infra | Docker Compose, env docs | Local Postgres/Redis startup remains documented. | WBS-00 | Staging infra |
| CI/CD hardening | GitHub Actions, artifact policy, dependency gates | CI does not require production secrets; failures are traceable. | WBS-14 | Deployment workflow |
| Observability planning | logs, metrics, incident runbook | No PII/secrets in logs; telemetry requires approval. | Production readiness | Implementation |
| Backup/restore planning | DB backup policy, restore test plan | Restore process is testable before production. | Persistence policy | Production operations |

### WBS-16: Documentation, Planning, And Delivery

| Task | Deliverables | Acceptance criteria | Dependencies | Deferred work |
| --- | --- | --- | --- | --- |
| Maintain roadmap and WBS docs | roadmap, WBS, state, memory | Current state is not confused with target state. | All WBS | GitHub milestone automation |
| Create GitHub issue packs | issue tables, labels, acceptance criteria | Issues include WBS ID, Goal ID, deliverables, dependencies, validation, and forbidden scope. | Roadmap approval | GitHub sync |
| Maintain verification evidence | `docs/verification/*` | Evidence includes commands, versions, coverage, residual risks, and worktree status. | WBS-14 | CI evidence automation |

## 8. Goal Mapping

| Goal | Primary WBS | Current status | Main deliverables | Deferred work |
| --- | --- | --- | --- | --- |
| Goal-001 Official Data Import Pipeline | WBS-03 / WBS-02 / WBS-12 | Local auditable vertical slice complete | local CSV import, checksum, import job audit, row audit, dry-run/persist CLI | remote download, scheduled sync, XLSX parser, data-quality hardening, admin review UI |
| Goal-002 Recommendation Result Checking Domain Service | WBS-11 / WBS-04 / WBS-05 / WBS-02 | Complete through Slice 8 | result checking domain, schema assessment, local persistence, check-and-persist service, owner-scoped APIs | production auth hardening, batch checks, notifications, member result UI |
| Goal-003 Frontend Read-only Dashboard | WBS-06 / WBS-10 / WBS-14 | Complete through Slice 9 | public dashboard, game detail, `/history`, `/trends`, SEO/a11y smoke, Playwright route coverage | draw-number/date lookup, pagination, chart-data API, full WCAG audit |
| Goal-004 Quality Gate Expansion | WBS-14 / WBS-16 / WBS-15 | Complete through Slice 8 | opt-in E2E gate, plan compliance, evidence template, pilot, CI evidence/artifact policy, manual-only Playwright workflow, first-run checklist | first real GitHub Actions run evidence, default E2E decision, automated scoring |
| Goal-005 Web App MVP Demo Packaging | WBS-06 / WBS-13 / WBS-14 / WBS-16 | Complete through Slice 1 | homepage demo narrative, public static `/recommendations/today`, public static `/pricing`, sitemap/robots coverage, demo scope and verification docs, Playwright route coverage | real billing, production auth, member result UI, ML Ranker, notifications, automation, production deployment |
| Future Frontend Data Query Hardening | WBS-05 / WBS-06 / WBS-10 / WBS-14 | Recommended | draw-number/date lookup contract, backend tests, frontend controlled search semantics | full historical search, charting dependency |
| Goal-006 Auth Production Hardening | WBS-07 / WBS-08 / WBS-14 | Recommended | JWT secret gate, refresh/revocation, rate limiting, password reset, audit logging | OAuth/SSO, account export/deletion |
| Goal-007 Member Result UI | WBS-06 / WBS-07 / WBS-11 / WBS-14 | Recommended after Goal-006 | member result history page, owner-scoped API consumption, E2E smoke | notifications, subscriptions |
| Goal-008 Backtesting And ML Governance | WBS-09 / WBS-10 / WBS-14 | Recommended after data hardening | feature snapshots, walk-forward validation, metrics, model registry plan | ML ranker production serving |
| Goal-009 Production Readiness | WBS-08 / WBS-15 / WBS-16 | Later | deployment checklist, observability plan, backup/restore plan, release evidence package | production launch |

## 9. Recommended Next Goal Contracts

Recommended order from the current repo state:

1. Goal-004 follow-up: First manual GitHub Actions run evidence, then CI Playwright browser provisioning / artifact validation decision.
2. Goal-001 Hardening: Official Data Quality And Remote Download Dry-run PoC.
3. Future Frontend Data Query Hardening: Draw History Query API Hardening And Chart-data Contract Planning.
4. Goal-006: Auth Production Hardening.
5. Goal-007: Member Recommendation Result UI.
6. Goal-008: Backtesting / ML Governance Foundation.
7. Goal-009: Production Readiness And Release Evidence.

### Goal-004 Slice 6: CI Playwright Browser Provisioning And Artifact Upload Dry Run

Scope:

- GitHub Actions E2E proposal implementation or dry run.
- Browser provisioning.
- Failure-only artifact upload following Slice 5 policy.
- No production secrets.
- No default local gate promotion.

Acceptance:

- CI workflow change is reviewed and bounded.
- Artifact retention matches policy.
- No browser cookies/session storage/member data are uploaded.
- Local `codex-check -SkipInstall` remains unchanged.

### Goal-001 Hardening: Official Data Quality And Remote Download Dry-run PoC

Scope:

- official source terms review
- dry-run-only remote download PoC
- checksum verification
- missing-period / future-date / yearly-completeness checks
- no production writes

Acceptance:

- remote data is not committed
- source checksum and quality report are reproducible
- failures are reported without auto-correction
- no scheduled sync

### Future Frontend Data Query Hardening: Draw History Query API Hardening And Chart-data Contract Planning

Scope:

- draw-number/date lookup contract
- pagination planning
- chart-data API contract
- backend tests-first plan
- frontend semantics update only after backend contract exists

Acceptance:

- query contracts are typed
- invalid queries fail safely
- frontend does not overclaim loaded-row filtering as full historical search

### Goal-006: Auth Production Hardening

Scope:

- JWT secret gate
- refresh/revocation
- rate limiting
- password reset
- audit logging
- owner-boundary regression suite

Acceptance:

- no tokens or full emails in logs
- missing production secret fails closed
- owner-boundary tests pass
- security review evidence exists

### Goal-007: Member Recommendation Result UI

Scope:

- member result history page
- owner-scoped result API consumption
- empty/loading/error states
- compliance copy

Acceptance:

- no cross-user result leakage
- no guarantee wording
- member-only pages are excluded from public sitemap

### Goal-008: Backtesting / ML Governance Foundation

Scope:

- feature snapshot schema
- no-leakage checks
- metrics definitions
- uniform-random baseline evidence
- model registry design

Acceptance:

- every strategy is compared to random baseline
- walk-forward window is recorded
- model version is preserved
- no claim of improved winning odds without evidence and disclaimers

## 10. GitHub Issue Pack

Use these issue packs when GitHub issue synchronization begins. Each issue should
include WBS ID, Goal ID, deliverables, acceptance criteria, dependencies,
validation commands, forbidden scope, and residual-risk fields.

### Pack A: Quality Gate And CI Evidence

| Issue ID | Title | WBS | Goal | Priority | Acceptance |
| --- | --- | --- | --- | --- | --- |
| TJG-QA-001 | Implement CI Playwright browser provisioning dry run | WBS-14 / WBS-15 | Goal-004 S6 | High | CI can provision browser without production secrets; local gate unchanged. |
| TJG-QA-002 | Implement failure-only Playwright artifact upload | WBS-14 / WBS-16 | Goal-004 S6 | High | Upload follows Slice 5 policy and excludes sensitive browser state. |
| TJG-QA-003 | Add CI E2E flake and runtime policy | WBS-14 / WBS-16 | Goal-004 S6 | Medium | Retry/quarantine rules and runtime budget are documented. |
| TJG-QA-004 | Decide default E2E gate promotion criteria | WBS-14 | Goal-004 | Medium | Default promotion criteria are explicit and not yet enabled without approval. |

### Pack B: Official Data Hardening

| Issue ID | Title | WBS | Goal | Priority | Acceptance |
| --- | --- | --- | --- | --- | --- |
| TJG-DATA-001 | Review official remote data source terms | WBS-03 | Goal-001H | High | Source terms and allowed use are documented. |
| TJG-DATA-002 | Add remote download dry-run PoC | WBS-03 | Goal-001H | High | Dry-run only; checksum captured; no production write. |
| TJG-DATA-003 | Add missing-period and future-date quality checks | WBS-03 / WBS-14 | Goal-001H | High | Fixture tests cover accepted/rejected cases. |
| TJG-DATA-004 | Plan XLSX production parser | WBS-03 | Goal-001H | Medium | Parser interface and test fixtures are documented. |
| TJG-DATA-005 | Plan admin import review UI | WBS-12 / WBS-06 | Goal-001H | Medium | Admin workflow and RBAC boundary documented. |

### Pack C: API And Frontend Query Hardening

| Issue ID | Title | WBS | Goal | Priority | Acceptance |
| --- | --- | --- | --- | --- | --- |
| TJG-API-001 | Draft draw-number/date lookup API contract | WBS-05 | Future query hardening | High | Contract includes safe invalid-query behavior and tests-first plan. |
| TJG-API-002 | Add backend tests for draw lookup and pagination | WBS-04 / WBS-14 | Future query hardening | High | Tests fail before implementation and pass after route behavior is added. |
| TJG-FE-001 | Update history explorer after backend lookup exists | WBS-06 | Future query hardening | Medium | UI does not overclaim loaded-row filtering; E2E passes. |
| TJG-CHART-001 | Draft chart-data API contract | WBS-05 / WBS-10 | Future query hardening | Medium | Chart payloads are typed and historical-only. |

### Pack D: Auth And Member Result UX

| Issue ID | Title | WBS | Goal | Priority | Acceptance |
| --- | --- | --- | --- | --- | --- |
| TJG-AUTH-001 | Add JWT secret gate | WBS-07 / WBS-08 | Goal-006 | High | Production cannot run with default/weak secret. |
| TJG-AUTH-002 | Design refresh/revocation flow | WBS-07 / WBS-08 | Goal-006 | High | Logout/revocation semantics are testable. |
| TJG-AUTH-003 | Add rate limiting policy | WBS-08 | Goal-006 | High | Auth abuse scenarios are documented and tested where practical. |
| TJG-AUTH-004 | Add password reset design | WBS-07 / WBS-08 | Goal-006 | Medium | Tokens are scoped, expiring, and not logged. |
| TJG-MEMBER-001 | Build member result history page | WBS-06 / WBS-11 | Goal-007 | Medium | Owner-scoped result list renders safely with compliance copy. |

### Pack E: Backtesting And ML Governance

| Issue ID | Title | WBS | Goal | Priority | Acceptance |
| --- | --- | --- | --- | --- | --- |
| TJG-ML-001 | Define feature snapshot schema | WBS-09 | Goal-008 | Medium | No future leakage; data/model versions preserved. |
| TJG-ML-002 | Expand random baseline backtest evidence | WBS-09 / WBS-14 | Goal-008 | Medium | Uniform-random comparison is present in reports. |
| TJG-ML-003 | Define metrics package | WBS-09 / WBS-10 | Goal-008 | Medium | Hit@K, prize-tier hit rate, Brier/log-loss definitions documented. |
| TJG-ML-004 | Design model registry | WBS-09 / WBS-12 | Goal-008 | Low | Model version, dataset version, and evaluation window are traceable. |

## 11. Validation Standards

### Default Validation

Run after all non-trivial changes:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

This includes:

- Ruff
- frontend lint
- mypy
- TypeScript type check
- pytest with coverage
- Alembic migration dry-run
- Bandit
- dependency scans

### Documentation-Only Changes

Minimum:

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

Documentation-only changes must still record:

- changed files
- commands run
- residual risks
- confirmation that runtime/UI/API/migration/dependency/automation/production
  workflow did not change

### Frontend Changes

Required when frontend behavior changes:

```powershell
npm run lint:frontend
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Use:

```powershell
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

when the change affects browser behavior or route smoke coverage.

### Backend/API Changes

Required:

- targeted pytest first where practical
- full `codex-check`
- shared TypeScript contract update when response shape changes
- API docs update
- owner-boundary tests for member data

### Database/Migration Changes

Required:

- Alembic migration
- migration dry-run
- repository tests
- downgrade/rollback note when production relevance exists
- no production DB writes in Codex tasks unless separately approved

### Data Import Changes

Required:

- fixture tests
- checksum behavior
- rejected-row reason coverage
- no raw official source dumps committed
- no remote scheduled sync without explicit approval

### Security/Auth Changes

Required:

- security/privacy review
- no secrets in logs
- no full email/password/token logging
- owner-boundary regression tests
- dependency/security scans

### ML/Backtesting Changes

Required:

- no future leakage
- uniform-random baseline
- model version
- dataset/evaluation window
- recommendation disclaimer review
- no claim of guaranteed or improved winning outcome without documented,
  properly bounded evidence

## 12. Deferred Work Register

| Deferred item | Reason | Required gate before start |
| --- | --- | --- |
| CI E2E implementation | Browser provisioning and artifact upload policy must be implemented carefully. | Goal-004 Slice 6 with privacy/artifact review. |
| Default E2E gate promotion | Runtime cost and flake policy need evidence. | Repeated pass evidence and explicit approval. |
| Remote official download | Source terms, checksum, and no-production-write policy needed. | Goal-001 hardening contract. |
| Scheduled official import | Automation and production data risk. | Remote dry-run PoC, safety review, rollback plan. |
| Auth production hardening | Security-sensitive and member-data-related. | Goal-006 with security review. |
| Member result UI | Depends on production auth hardening and owner-boundary confidence. | Goal-006 complete, Goal-007 contract. |
| Notifications | External sending and consent risk. | Notification policy, consent model, security review. |
| ML ranker | Data leakage and misleading outcome risk. | Backtesting, random baseline, model registry. |
| Subscription/paywall | Payment/commercial/legal scope. | Product/legal/security review. |
| Admin console | RBAC and operational impact. | Admin role model and audit plan. |
| Production deployment | Security, secrets, DB, observability, rollback risk. | Production readiness Goal Contract. |

## 13. Source References

- Notion source: `Taiwan Jackpot Genius 詳細工程任務拆解實作藍圖`, `https://app.notion.com/p/384baa9ca5ec8009b9d2d39f9c379353`
- Repo roadmap baseline: `docs/roadmap/tjg-engineering-development-blueprint.md`
- Current task routing: `docs/roadmap/next-engineering-task-layers.md`
- Current state: `docs/99-project-state.md`
- Master WBS: `docs/wbs-master-backlog.md`
- Project memory: `.agents/memory/project.md`
- Goal contracts: `docs/goals/`

## 14. Maintenance Rules

Update this document when:

- a new Goal Contract is accepted
- a recommended next Goal changes order
- a deferred item is promoted to active
- a milestone exits or changes status
- WBS numbering or canonical scope changes
- production-readiness policy changes

When updating this document, also review:

- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `.agents/memory/project.md`
- relevant task memory under `.agents/memory/tasks/`
