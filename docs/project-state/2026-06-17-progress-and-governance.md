# Taiwan Jackpot Genius Project State Snapshot

日期：2026-06-17
狀態：Active snapshot
用途：作為 Codex、Notion、GitHub Issues、WBS handoff 與治理審查的同一份專案狀態來源。

## 1. Snapshot Scope

本快照整理 Taiwan Jackpot Genius 目前的工程進度、治理狀態、測試與安全證據、deferred work、風險與下一步建議。

Primary sources:

- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/wbs-numbering-policy.md`
- `docs/10-wbs.md`
- `docs/verification/2026-06-17-local-baseline.md`
- `docs/agent/loop-registry.md`
- `.agents/memory/project.md`
- Notion source: `TJG System Design Specification v0.1`, `https://app.notion.com/p/382baa9ca5ec801cb6efe87c27f5c89d`

## 2. Current Commit

| Field | Value |
| --- | --- |
| Snapshot source commit | `c14a984` / `c14a984 docs: record local verification baseline` |
| Latest verification baseline commit | `13396551c0ccf5f7b838364f213723cccdcf0e8f` |
| Branch at snapshot creation | `main` |
| Git remote | Not configured in this local workspace |
| CI run URL | Not available; current evidence is local-only |

Note: this snapshot file is created after the source commit above, so the final commit containing this snapshot is recorded in Git history and should be referenced by downstream Notion or GitHub issue updates after commit.

Update note: this snapshot was later amended on 2026-06-17 to record WBS-00.31 StraTA-inspired Strategy-First Agent methodology adoption, WBS-00.32 Goal-Oriented Agent Management adoption, WBS-02.03 initial Alembic / SQLAlchemy persistence progress, WBS-07 / WBS-11 auth plus recommendation record progress, the first WBS-06 member recommendation records frontend page, the WBS-06.01 / WBS-06.03 homepage Games/Stats API dashboard, and the WBS-03.02 official draw format-v1 normalization slice.

Update note: this snapshot was amended on 2026-06-18 to record Goal-001 Official Data Import Pipeline local implementation: import job persistence, source checksum/provenance capture, row-level accepted/rejected audit rows, CLI quality summary, and Alembic revision `20260618_0003_import_jobs`.

Update note: this snapshot was amended on 2026-06-18 from Notion Project State update `https://app.notion.com/p/383baa9ca5ec806c8dfdc567406d61c4` to mark Goal-001 as `Accepted for local auditable vertical slice` at commit `cd266c9 feat(data): add official import job audit pipeline`, while keeping production official sync open. Remote official download, scheduled synchronization, XLSX parser, missing-period check, future-date check, yearly completeness check, and admin import review UI remain deferred. The next recommended implementation line is Goal-002 Recommendation Result Checking Domain Service.

Update note: this snapshot was amended on 2026-06-18 from Notion next-task layering source `https://app.notion.com/p/383baa9ca5ec800fa726ca5ee65c803f` to route follow-up engineering work into immediate execution, parallel hardening, and later-start layers. The repo-local routing guide is `docs/roadmap/next-engineering-task-layers.md`.

Update note: this snapshot was amended on 2026-06-18 from Notion Goal-002 mainline source `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b` to mark Goal-002 as the only immediate engineering mainline. Strategy and rule specs are `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md` and `docs/domain/result-checking-rules.md`.

Update note: this snapshot was amended on 2026-06-18 from Notion Goal-002 confirmation source `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888` to record Goal-002 domain-rule expansion: `ResultCheckingService`, `validation_warnings`, expanded result-checking tests, schema assessment, and verification evidence at `docs/verification/goal-002-result-checking.md`. Persistence, API, member UI, notifications, automation, scheduled import, remote download, and production writes remain deferred.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 2 to record Slice 1 acceptance as pure domain only, detailed `recommendation_results` schema assessment at `docs/domain/recommendation-results-schema-assessment.md`, validation hardening for unsupported game codes at commit `f37ae5d feat(domain): harden result checking validation`, and 78 passing backend tests. Migration, public API, member integration, notifications, automation, scheduled import, remote download, and production writes remain deferred.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 3 to record local/test `recommendation_results` persistence at commit `7da38e3 feat(db): add recommendation results persistence`, Alembic revision `20260618_0004_recommendation_results`, 83 passing backend tests, and migration dry-run through the new revision. Public API, member UI, batch checking, notifications, automation, scheduled import, remote download, external tools, and production DB writes remain deferred.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 4 to record local/test check-and-persist orchestration at commit `d96a8dc feat(service): add recommendation result check-and-persist service`, no new migration, 91 passing backend tests, and migration dry-run through `20260618_0004_recommendation_results`. Public API, owner-scoped API, member UI, batch checking, notifications, automation, scheduled import, remote download, external tools, auth/RBAC expansion, frontend code, and production DB writes remain deferred.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 5 to record draft-only API contract, owner-boundary test plan, and Auth/RBAC readiness assessment. API implementation, owner-boundary API tests, Auth/RBAC implementation, member UI, batch checking, notifications, automation, scheduled import, remote download, external tools, frontend code, migration changes, and production DB writes remain deferred.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 6 to record local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check` implementation at commit `1dd2150 feat(api): add recommendation result checking endpoint`, owner-boundary API tests at commit `651b058 test(api): add recommendation result owner-boundary coverage`, no new migration, 103 passing Python tests, and migration dry-run through `20260618_0004_recommendation_results`. Slice 6 covered `POST /check` only; Slice 7 below supersedes that boundary with the owner-scoped read API.

Update note: this snapshot was amended on 2026-06-18 for Goal-002 Slice 7 to record local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result` implementation at commit `934e187 feat(api): add recommendation result read endpoint`, read owner-boundary API tests at commit `96fc5ea test(api): add recommendation result read owner-boundary coverage`, no new migration, 110 passing Python tests, and migration dry-run through `20260618_0004_recommendation_results`. Member UI, batch checking, notifications, automation, scheduled import, remote download, external tools, frontend code, production auth/RBAC hardening, production release, and production DB writes remain deferred.

## 3. Completed WBS

| WBS / Slice | Status | Evidence |
| --- | --- | --- |
| WBS-00 | Done + extended | Project workspace, local environment, monorepo, CI, Codex workflow, Agent governance, Memory Layer, Loop Engineering, traceable verification governance |
| WBS-00.31 | Done | StraTA-inspired Strategy-First Agent methodology, Strategy Brief / Self-Review templates, strategy skills, ADR-Agent-003 |
| WBS-00.32 | Done | Goal-Oriented Agent Management, Goal Prompt template, rubric library, goal/rubric skills, ADR-Agent-004 |
| System Design Specification v0.1 | Proposed baseline | `docs/architecture/tjg-system-design-spec.md` and `docs/adr/ADR-System-001-tjg-system-design-specification.md`; remains Proposed until probability display, official downloadable-data wording, Headroom PoC-only status, and Composio-class production/PII gates are confirmed |
| WBS-01 | Done | PRD, roles, core user flows, feature specs, information architecture, UX sitemap |
| Legacy execution `WBS-02.01` | Done | FastAPI game rules and validation vertical slice; canonical mapping: WBS-04, WBS-05, WBS-14 |
| Legacy execution `WBS-02.02` | Done | Fixture-backed draw history importer and `GET /api/games/{code}/draws`; canonical mapping: WBS-03, WBS-04, WBS-05, WBS-14 |
| Legacy execution `WBS-02.03` | Done | Draw statistics endpoint `GET /api/games/{code}/stats`; canonical mapping: WBS-04, WBS-05, WBS-10, WBS-14 |
| Legacy execution `WBS-02.04` | Done | Rule-based recommendation endpoint `POST /api/recommendations`; canonical mapping: WBS-04, WBS-05, WBS-09, WBS-13, WBS-14 |
| Master `WBS-02.03` | Partial | Initial Alembic migration system, SQLAlchemy models, game seed, draw persistence, and opt-in DB-backed draw/stat repository |
| WBS-03.02 | Partial | `taiwan-lottery-official-draws-v1` format definition, runtime column specification, Unicode/full-width cleanup, delimiter-space handling, ROC/Gregorian date normalization, ignored official metadata, and fixture tests |
| WBS-03.03 / WBS-03.06 | Partial | Goal-001 local official import pipeline adds import jobs, row-level accepted/rejected audit rows, source checksum, format version, dry-run/persist mode, and CLI quality summary |
| WBS-07.01 / WBS-07.02 / WBS-07.04 | Partial | Register, login, bearer auth, current-user profile, and member recommendation record save/list |
| WBS-11.01 / WBS-11.02 | Partial | Authenticated recommendation generation persists member records; current member can list records |
| WBS-11.03 / WBS-04.05 | Partial | Goal-002 Slice 1 accepted as pure domain only; Slice 2 schema assessment and validation hardening done; Slice 3 local/test persistence done; Slice 4 local/test orchestration done; Slice 5 API contract / owner-boundary planning done; Slice 6 local/test owner-scoped `POST /check` API done; Slice 7 local/test owner-scoped `GET /result` API done; batch/notification/member UI remain pending |
| WBS-06.01 | Done | Initial Next.js frontend scaffold, API client helper, loading/error states, disclaimer banner |
| WBS-06.03 | Partial | Homepage dashboard consumes Games and Stats APIs for game rules, latest draw state, hot/cold numbers, frequency summaries, fallback states, and responsive visualization |
| WBS-06.06 / WBS-06.08 | Partial | `/dashboard/recommendations` member recommendation records page with login/register, saved recommendation generation, and current-member record listing |
| WBS-14 / WBS-16 verification governance | Partial / active | Traceable verification evidence schema and local baseline record |

Canonical WBS numbering rule:

- Master `WBS-02` means Database & Persistence.
- Master `WBS-04` means Backend Core API.
- Master `WBS-05` means API Contract & Integration.
- Early Backend API `WBS-02.x` entries in `docs/10-wbs.md` are legacy execution IDs only.

## 4. Active WBS

| WBS | Current Status | Notes |
| --- | --- | --- |
| WBS-02 Database & Persistence | Partial | Initial Alembic / SQLAlchemy persistence exists for lottery games, draws, users, recommendation records, import jobs, and local/test recommendation results; local/test owner-scoped `POST /check` and `GET /result` use existing persistence; model versions/general audit logs remain pending |
| WBS-03 Data Import Pipeline | Partial | Fixture importer, official draw format v1, reviewed local official CSV dry-run/persist importer, import jobs, source checksums, row-level audit, and quality summary exist; remote download, scheduled sync, XLSX parsing, missing-period/future-date/yearly-completeness checks, and admin review UI remain pending |
| WBS-04 Backend Core API | Partial | Games, draws, stats, recommendation, auth, current-user, recommendation-record endpoints, result-checking domain service, local/test owner-scoped `POST /check`, and local/test owner-scoped `GET /result` result-checking APIs exist; production release pending |
| WBS-05 API Contract & Integration | Partial | First contracts exist; must stay synchronized with shared TypeScript schemas |
| WBS-06 Frontend System | Partial | Scaffold, API-backed homepage stats dashboard, and member recommendation records page exist; dedicated game/history/trend pages and E2E coverage are pending |
| WBS-08 Security / Privacy | Partial | Security checklist, scans, MVP bearer auth/RBAC/member-data boundary exist; production hardening pending |
| WBS-09 AI / ML | Partial | Deterministic rule-based recommendation and walk-forward backtesting baseline with uniform-random comparison exist; full ML runtime/model registry remains pending |
| WBS-11 Recommendation Records / Result Checking | Partial | Authenticated save/list, Goal-002 domain-rule expanded result-checking service, local/test result persistence, local/test check-and-persist orchestration, local/test owner-scoped `POST /check`, and local/test owner-scoped `GET /result` APIs exist; batch checking, member UI, production release, and notification flows not implemented |
| WBS-14 Test & QA | Partial | 110 backend tests, 88% total coverage, frontend lint/typecheck, and browser layout verification exist; frontend unit/E2E and broader ML tests pending |
| WBS-15 Deployment / DevOps | Partial | Local Docker Compose and CI exist; staging/production deployment not configured |
| WBS-16 Documentation / Delivery | Partial | Core docs exist; release, runbook, acceptance, and issue/milestone templates remain incomplete |

## 5. Deferred Work

- Build dedicated frontend game detail, draw-history, and trend-analysis pages beyond the API-backed homepage and member records page.
- Extend DB migrations beyond lottery game/draw/user/recommendation-record/import-job schema to result checks, model versions, and general audit logs.
- Extend local official CSV import into XLSX parsing, missing-period/future-date/yearly-completeness checks, admin review UI, remote download review, and scheduled sync.
- Add member result UI, production result-checking release, or batch job only after a separate approved slice extends the owner-boundary tests; batch job remains later.
- Harden auth/RBAC: email verification, refresh/logout revocation, password reset, production rate limiting, consent history, privacy controls, and account deletion/export flows.
- Extend ML/backtesting beyond the first walk-forward baseline into dataset versioning, multi-seed summaries, persisted model versions, and admin review artifacts.
- Add frontend unit tests, E2E tests, ML tests, and minimum coverage thresholds.
- Add staging/production deployment, monitoring, logging, backup, and rollback runbooks.
- Harden EPIC-021 security governance: explicit third-party skill allowlist/denylist, version lock enforcement, dedicated secrets scan, structured Agent operation log.
- Review npm moderate advisories before production release.
- Add Python dependency lockfile or equivalent reproducible dependency strategy.

## 6. Test Status

Source evidence:

- Previous baseline: `docs/verification/2026-06-17-local-baseline.md`
- Latest persistence slice: `docs/verification/2026-06-17-persistence-alembic.md`
- Latest auth/member slice: `docs/verification/2026-06-17-auth-recommendation-records.md`
- Latest member frontend slice: `docs/verification/2026-06-17-member-recommendations-frontend.md`
- Latest homepage frontend slice: `docs/verification/2026-06-17-homepage-games-stats.md`
- Latest official format slice: `docs/verification/2026-06-17-official-format-normalization.md`
- Latest Goal-001 official import pipeline slice: `docs/verification/2026-06-18-official-import-pipeline.md`
- Latest Goal-002 result checking domain-rule expansion: `docs/verification/goal-002-result-checking.md`
- Latest Goal-Oriented Agent Management governance slice: `docs/verification/2026-06-17-goal-oriented-agent-management.md`
- Latest system design specification governance slice: `docs/verification/2026-06-17-system-design-spec.md`
- Notion confirmation: `https://app.notion.com/p/382baa9ca5ec805ea292f4375f503632`

| Field | Status |
| --- | --- |
| Verification command | `.\scripts\codex-check.ps1` |
| Backend lint | Passed |
| Frontend lint | Passed |
| Backend type check | Passed |
| TypeScript type check | Passed |
| Unit tests | 91 passed |
| Coverage summary | Total 88%; 1,679 statements, 139 missed, 314 branches, 77 partial branches |
| Migration check | Passed locally through Alembic revision `20260618_0004_recommendation_results` |
| Browser verification | Homepage desktop/mobile content, responsive width, non-guarantee copy, and console checks passed through Chrome DevTools Protocol |
| CI status | Not available; local-only verification |

Coverage gaps are currently reporting-only. No minimum threshold is enforced yet.

## 7. Security Status

| Area | Status |
| --- | --- |
| Bandit backend static scan | Passed with no reported findings in current baseline |
| Python dependency scan | No known vulnerabilities reported in current baseline |
| Node dependency scan | Current high-severity gate passed; npm audit reports 2 moderate Next/PostCSS advisories |
| Secrets | No committed secrets identified in current workflow; dedicated secrets scan hardening remains deferred |
| Auth/RBAC/member data | MVP register/login/current-user, backend recommendation records, and browser member records page implemented; production hardening remains deferred |
| External Agent tools | Candidate/trial only; no CodeGraph, Headroom, CLI-Anything, OpenHuman team tooling is active |

Security residual risks:

- npm advisory `GHSA-qx2v-qp2m-jg93` remains moderate and should be reviewed before production release.
- No production-grade secrets scan is wired into the required check flow yet.
- Auth/RBAC is MVP-only: OAuth, email verification, refresh/logout revocation, password reset, production rate limiting, account deletion/export, and full consent history remain deferred.
- Admin flows and deployment are not implemented.

## 8. Agent Governance Status

| Layer / Area | Status |
| --- | --- |
| Memory Layer | Active as Layer 1; project memory lives under `.agents/memory`; Global Memory remains outside repo |
| Skills Layer | Active repo-local Project Skills under `.agents/skills`; Skill Registry active |
| Tools Layer | Candidate governance only for CodeGraph, Headroom, CLI-Anything, OpenHuman |
| Agents Layer | Jstack / Review / QA / Ship protocols documented; no autonomous production agents active |
| Projects Layer | Taiwan Jackpot Genius uses monorepo and WBS-driven delivery |
| Strategy-First Methodology | Active as governance only; Strategy Brief and Strategy Self-Review required for non-trivial work |
| Goal-Oriented Agent Management | Active as governance only; Goal Prompt and Rubric Judge required for durable or high-impact work; `/goal` optional and bounded |
| Global Skills | Lightweight protocols only |
| Project Skills | Strategy planning/review, goal mode/rubric judge, lottery domain, API TDD, data import, ML/backtesting, security, frontend design, release check, content writing, context budgeting |
| Skill supply chain | External skills/tools require source, version, license, purpose, safety review, and registry updates before use |

## 9. Loop Runner Status

Loop Engineering is adopted as a governance-first methodology through `ADR-Agent-001`.

| Field | Status |
| --- | --- |
| Loop registry | Active |
| Current loop statuses | All registered loops are `proposed` |
| Active unattended loop runner | None |
| Heartbeat automation | Not enabled |
| Auto-fix / auto-merge / auto-deploy | Not enabled |
| Production DB write loop | Forbidden by current policy |
| External notification loop | Not enabled |
| Public publishing loop | Not enabled |

Proposed loops include CI failure triage, lottery data import quality, docs drift detection, Agent tool governance review, and recommendation backtest reporting. None may run as active automation without Strategy Brief, Goal Prompt, rubric, safety review, PoC evidence, verification evidence, judge report, cost/runtime notes, disable path, and explicit human approval.

## 10. Next Recommended Tasks

Recommended narrow implementation sequence:

Use `docs/roadmap/next-engineering-task-layers.md` as the current task routing guide.

1. Immediate execution：Goal-002 Recommendation Result Checking Domain Service remains the only immediate mainline. Slice 7 local/test owner-scoped `GET /result` API is complete; continue only with explicit approval before member integration, batch checking, notifications, automation, auth/RBAC hardening, frontend code, production release, or production DB write.
2. Parallel hardening：Goal-001 production-hardening backlog, import quality specs, parser planning, DB/migration quality, security boundary checklist, and quality-gate preparation.
3. Later start：Goal-003 Frontend Read-only Dashboard and Goal-004 Quality Gate Expansion.
4. Deferred until separate approval：remote official download, scheduled import, member result-checking UI, notifications, ML ranker, unattended automation, and production deployment.

Recommended governance / quality tasks:

1. EPIC-040 / EPIC-043：run one manual Strategy-First + Goal Prompt loop PoC after selecting a low-risk loop candidate.
2. WBS-08 / EPIC-021：dedicated secrets scan and third-party skill/tool allowlist/denylist.
3. WBS-14：minimum coverage threshold decision after frontend/E2E/ML test scope expands.
4. WBS-15：deployment/runbook baseline before staging.
5. WBS-16：GitHub issue / milestone templates aligned to `docs/wbs-numbering-policy.md`.
6. Dependency review：assess Next/PostCSS moderate advisory path without forced breaking downgrade.

## 11. Known Risks

| Risk | Severity | Current Mitigation |
| --- | --- | --- |
| CI URL unavailable because local repo has no Git remote | Medium | Local verification evidence exists; add remote/CI URL once GitHub repo is connected |
| Default backend remains fixture-backed unless `TJG_DRAW_HISTORY_BACKEND=database` is enabled | Medium | Initial DB repository exists; official import and production data policy remain under WBS-03 |
| Official lottery source terms and import failure handling not documented | High | Do not introduce scraping or automated download until terms are reviewed |
| Auth/RBAC/member privacy is MVP-only | High | Restrict current slice to bearer auth, browser sessionStorage, and own-record access; harden email verification, refresh/logout, rate limits, deletion/export, consent history, cookie/CSRF strategy, CSP, and frontend E2E before production |
| ML/backtesting runtime is only a first local baseline | High | Current recommendation remains deterministic rule-based and must not be marketed as predictive certainty |
| npm moderate advisory remains | Medium | Track as dependency review before production release |
| Python dependency lockfile missing | Medium | Use `apps/api/pyproject.toml` hash until reproducible Python locking is added |
| Coverage threshold not enforced | Medium | Coverage summary exists; threshold decision deferred under WBS-14 |
| External Agent tools could increase supply-chain risk | Medium | Keep CodeGraph/Headroom/CLI-Anything/OpenHuman candidate-only until review gates pass |
| Loop Engineering could be mistaken for automation permission | High | All loops remain `proposed`; no active unattended runner |
| Strategy-first process could become too heavy for small tasks | Low | Keep Strategy Brief implicit for trivial edits; require it for non-trivial or risk-bearing work |
| Goal Mode could be mistaken for permission to keep acting without approval | Medium | `/goal` is optional and bounded; Goal Prompt must define forbidden scope, stop conditions, and human approval gates |

## 12. Handoff Rule

For future Codex sessions, Notion updates, GitHub Issues, or proposal planning:

1. Start from this snapshot for high-level project status.
2. Use `docs/99-project-state.md` for detailed rolling state.
3. Use `docs/wbs-master-backlog.md` and `docs/wbs-numbering-policy.md` for WBS IDs.
4. Use `docs/verification/2026-06-17-local-baseline.md` for the latest traceable local verification baseline.
5. Update this snapshot or create a new dated snapshot after major WBS progress, release-readiness change, CI connection, security posture change, or Agent tooling status change.
