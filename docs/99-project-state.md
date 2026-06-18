# Project State

Last updated: 2026-06-18

## Current Repository State

- Workspace path: `F:\Codex Projects\taiwan-jackpot-genius`
- Git repository initialized.
- Source plan copied to `docs/source/plan-v1.0.pdf`.
- Notion v1.0 development plan snapshot documented in `docs/development-plan-v1.0.md`.
- Project progress and governance snapshot documented in `docs/project-state/2026-06-17-progress-and-governance.md`.
- Planning documents created from the v1.0 PDF.
- Codex workflow documented in `AGENTS.md` and `docs/codex-workflow.md`.
- AGENTS.md mandatory workflow rules strengthened from the Notion AGENTS.md core-rules source.
- WBS-00 completion report documented in `docs/wbs-00-completion-report.md`.
- Master WBS backlog documented in `docs/wbs-master-backlog.md`.
- WBS numbering policy documented in `docs/wbs-numbering-policy.md`.
- WBS Epic backlog documented in `docs/wbs-epics.md`.
- Agent first batch implementation tasks documented in `docs/agent-first-batch-tasks.md`.
- Codex AI Agent Development Workflow documented in `docs/agent-development-workflow.md`.
- CodeGraph Codex workflow documented in `docs/codegraph-codex-workflow.md`.
- Agent operable tool layer candidate governance documented in `docs/agent-operable-tool-layer.md`.
- Agent tool adoption priority matrix documented in `docs/agent-tool-adoption-priority.md`.
- Headroom context compression governance documented in `docs/agent/headroom-context-compression-layer.md`.
- Token cost benchmark schema documented in `docs/engineering/token-cost-benchmark.md`.
- Codex Agent Memory Layer governance documented in `docs/agent/memory-layer.md`.
- Repo-local Project / Task Memory created under `.agents/memory`.
- Loop Engineering formal adoption decision documented in `docs/adr/ADR-Agent-001-loop-engineering-governance.md`.
- Loop Engineering orchestration governance documented in `docs/agent/loop-engineering-orchestration-layer.md`.
- Agent loop registry, runbook, and safety policy documented in `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, and `docs/agent/loop-safety-policy.md`.
- StraTA-inspired Strategy-First Agent methodology documented in `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, `docs/agent/strategy-brief-template.md`, and `docs/agent/strategy-self-review-template.md`.
- Goal-Oriented Agent Management documented in `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`, `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, and `docs/agent/rubrics/`.
- First executable Goal Contracts documented under `docs/goals/`, converting the accepted roadmap into Goal-001 Official Data Import Pipeline, Goal-002 Recommendation Result Checking Domain Service, Goal-003 Frontend Read-only Dashboard, and Goal-004 Quality Gate Expansion.
- TJG System Design Specification v0.1 documented as a proposed baseline in `docs/architecture/tjg-system-design-spec.md`, with adoption decision tracked in `docs/adr/ADR-System-001-tjg-system-design-specification.md`.
- TJG Engineering Development Blueprint v0.1 documented as the accepted Engineering Roadmap / WBS schedule baseline in `docs/roadmap/tjg-engineering-development-blueprint.md`, with adoption decision tracked in `docs/adr/ADR-Plan-001-tjg-engineering-development-blueprint.md`.
- Next engineering task layers documented in `docs/roadmap/next-engineering-task-layers.md`, dividing follow-up work into immediate execution, parallel hardening, and later-start layers.
- Goal-002 is complete through Slice 8, and Goal-003 Slice 2 read-only dashboard data integration / UI states are complete; the next engineering mainline must be selected explicitly from Goal-003 Slice 3, Goal-004, or an approved hardening slice.
- Goal-002 domain-rule expansion added `ResultCheckingService`, `ResultCheck.validation_warnings`, 0-hit/no-prize tests, order-invariance tests, out-of-range rejection coverage, schema assessment, and local/test persistence while leaving public API, member UI, notifications, automation, and production writes deferred.
- Goal-002 Slice 1 is accepted as a pure domain result-checking service only. Goal-002 is not fully complete; owner-scoped public API, member integration, batch checking, and notifications remain deferred.
- Goal-002 Slice 2 schema assessment and validation hardening are documented in `docs/domain/recommendation-results-schema-assessment.md` and `docs/goals/goal-002-recommendation-result-checking/slice-2-persistence-strategy-brief.md`; implementation commit `f37ae5d feat(domain): harden result checking validation`; migration plan only, migration not applied.
- Goal-002 Slice 3 local/test `recommendation_results` persistence is documented in `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`; implementation commit `7da38e3 feat(db): add recommendation results persistence`; Alembic revision `20260618_0004_recommendation_results` added for local/test persistence only; public API, member UI, batch checking, notifications, automation, and production DB writes remain deferred.
- Goal-002 Slice 4 local/test check-and-persist orchestration is documented in `docs/goals/goal-002-recommendation-result-checking/slice-4-check-and-persist-strategy-brief.md`; implementation commit `d96a8dc feat(service): add recommendation result check-and-persist service`; no new migration; public API, owner-scoped API, member UI, batch checking, notifications, automation, auth/RBAC, frontend code, and production DB writes remain deferred.
- Goal-002 Slice 5 API contract / owner-boundary planning is documented in `docs/goals/goal-002-recommendation-result-checking/slice-5-api-contract-owner-boundary-strategy-brief.md`, `docs/api/recommendation-result-checking-api-contract.md`, `docs/security/recommendation-result-owner-boundary-test-plan.md`, and `docs/security/auth-rbac-readiness-for-result-checking.md`; route implementation, Auth/RBAC implementation, member UI, batch checking, notifications, remote official download, scheduled import, automation, external tools, frontend code, migrations, and production DB writes remain deferred.
- Goal-002 Slice 6 local/test owner-boundary API implementation is documented in `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`, `apps/api/tests/test_recommendation_result_checking_api.py`, `apps/api/src/tjg_api/main.py`, `apps/api/src/tjg_api/schemas.py`, and `packages/shared/src/api-schemas.ts`; implementation commit `1dd2150 feat(api): add recommendation result checking endpoint`; no new migration; Slice 6 covered `POST /check` only, and Slice 7 below supersedes that boundary with the read API.
- Goal-002 Slice 7 local/test read-result API implementation is documented in `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`, `apps/api/tests/test_recommendation_result_checking_api.py`, and `apps/api/src/tjg_api/main.py`; implementation commit `934e187 feat(api): add recommendation result read endpoint`; no new migration; member UI, batch checking, notifications, production auth/RBAC hardening, frontend code, production release, and production DB writes remain deferred.
- Goal-002 Slice 8 local/test API polish is documented in `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`, `apps/api/tests/test_recommendation_result_checking_api.py`, `packages/shared/src/api-schemas.ts`, `docs/api/recommendation-result-checking-api-contract.md`, and `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`; commits `76d008a`, `8e680ba`, `8154bf9`, and `a36236f`; no route implementation change and no new migration; Goal-003 was ready for planning with conditions, and Slice 1 has since completed the public read-only app shell. Dedicated Goal-003 pages, member UI, batch checking, notifications, production auth/RBAC hardening, production release, and production DB writes remain deferred.
- Goal-003 Slice 1 read-only dashboard app shell is documented in `docs/goals/goal-003-frontend-read-only-dashboard/slice-1-app-shell-strategy-brief.md`, `docs/frontend/frontend-app-shell-assessment.md`, `docs/frontend/read-only-dashboard-api-consumption-plan.md`, `apps/web/app/page.tsx`, `apps/web/src/lib/read-only-api.ts`, and `docs/verification/goal-003-frontend-read-only-dashboard.md`; commits `178e852`, `e422f69`, `c5c69b0`, and `c856452`; no backend route changes, no migrations, no member result UI, no notifications, no ML ranker UI, no admin/import/scheduler UI, no external tools, no production deployment, and no production DB writes. Full Goal-003 dedicated game/detail/history/trend pages remain future slices.
- Goal-003 Slice 2 read-only dashboard data integration is documented in `docs/goals/goal-003-frontend-read-only-dashboard/slice-2-data-integration-strategy-brief.md`, `apps/web/src/lib/dashboard-data.ts`, `apps/web/app/page.tsx`, `apps/web/app/loading.tsx`, `apps/web/app/globals.css`, `docs/frontend/read-only-dashboard-api-consumption-plan.md`, and `docs/verification/goal-003-frontend-read-only-dashboard.md`; commits `fc13c53` and `ae58189`; homepage now consumes public Games, Stats, and latest Draws endpoints through a view-model adapter with route loading, ready, partial, empty, error, and fallback states. Full `codex-check` passed with 120 Python tests, 89% total coverage, Alembic dry-run through `20260618_0004_recommendation_results`, and Rubric Judge decision `Pass`. No backend route changes, migrations, member result UI, notifications, ML ranker UI, admin/import/scheduler UI, external tools, production deployment, or production DB writes were added. Full Goal-003 dedicated game/detail/history/trend pages remain future slices.
- Codex AI Agent Productivity Stack documented in `docs/agent-productivity-stack.md`.
- Taiwan Jackpot Genius Agent Operating System documented in `docs/tjg-agent-operating-system.md`.
- Tech radar intake started under `docs/tech-radar`, beginning with `docs/tech-radar/2026-week115-agent-infra.md`.
- Loop Engineering methodology radar documented in `docs/tech-radar/2026-loop-engineering-agent-methodology.md`.
- StraTA Strategic Trajectory Abstraction radar documented in `docs/tech-radar/2026-strata-strategic-trajectory-abstraction.md`.
- Goal-Oriented Agent Management radar documented in `docs/tech-radar/2026-goal-oriented-agent-management.md`.
- Codex AI Agent Skill Registry documented in `docs/skill-registry.md`.
- Security Review Checklist documented in `docs/security-review-checklist.md`.
- Codex AI Agent Global Skills Profile documented in `docs/global-skills-profile.md`.
- Codex AI Agent Project Skills Profile documented in `docs/project-skills-profile.md`.
- Codex AI Agent Four-Layer Skills Architecture documented in `docs/agent-four-layer-skills.md`.
- Codex AI Agent Foundation Layer documented in `docs/agent-foundation-layer.md`.
- Repo-local Codex Project Skills created under `.agents/skills`.
- Codex AI Agent Core Skills Foundation documented in `docs/core-skills-foundation.md`.
- Codex AI Agent Frontend Design Foundation documented in `docs/frontend-design-foundation.md`.
- Codex AI Agent Content Creation Foundation documented in `docs/content-creation-foundation.md`.
- Project check script created at `scripts/codex-check.ps1`.
- Traceable verification evidence schema documented in `docs/verification/README.md`; local evidence skeleton generator created at `scripts/verification-evidence.ps1`; first local baseline evidence recorded in `docs/verification/2026-06-17-local-baseline.md`; StraTA methodology governance verification recorded in `docs/verification/2026-06-17-strata-methodology.md`; Goal-Oriented Agent Management verification recorded in `docs/verification/2026-06-17-goal-oriented-agent-management.md`; member recommendation frontend verification recorded in `docs/verification/2026-06-17-member-recommendations-frontend.md`; homepage Games/Stats API frontend verification recorded in `docs/verification/2026-06-17-homepage-games-stats.md`; engineering roadmap baseline verification recorded in `docs/verification/2026-06-18-engineering-development-blueprint.md`; Goal-001 official import pipeline verification recorded in `docs/verification/2026-06-18-official-import-pipeline.md`; Goal-002 result checking verification through Slice 8 recorded in `docs/verification/goal-002-result-checking.md`; Goal-003 read-only dashboard Slice 1-2 verification recorded in `docs/verification/goal-003-frontend-read-only-dashboard.md`.
- Development environment configured with Node/Python version files, `.env.example`, Docker Compose, PostgreSQL, Redis, and local startup scripts.
- MVP architecture decision: monorepo.
- Shared TypeScript package created at `packages/shared`.
- Shared lottery game configuration lives at `packages/shared/config/lottery-games.json`.
- Basic GitHub Actions CI created at `.github/workflows/ci.yml`.
- Python baseline is `3.12.10`.
- API dependency baseline includes `fastapi==0.137.1` and `starlette==1.3.1`; dependency scan currently has no active ignored exceptions.
- WBS-00 project initialization and engineering workspace setup are complete for current stage.
- Product requirements document created at `docs/prd.md`.
- Development plan v1.0 source snapshot created at `docs/development-plan-v1.0.md`.
- User roles and permission boundaries documented at `docs/user-roles.md`.
- Core user flows documented at `docs/core-user-flows.md`.
- Feature specifications documented at `docs/feature-specifications.md`.
- Information architecture and UX sitemap documented at `docs/information-architecture.md`.
- WBS-01 completion report documented in `docs/wbs-01-completion-report.md`.
- `apps/api` FastAPI vertical slice has been scaffolded and tested.
- Fixture-backed draw history API has been scaffolded at `GET /api/games/{code}/draws`.
- Fixture-backed draw statistics API has been scaffolded at `GET /api/games/{code}/stats`.
- Rule-based recommendation API has been scaffolded at `POST /api/recommendations`.
- Initial Alembic / SQLAlchemy persistence slice exists for lottery games, draw history, and draw numbers.
- Draw-history and draw-statistics APIs can use the database-backed repository when `TJG_DRAW_HISTORY_BACKEND=database`; fixture-backed mode remains the default.
- Goal-001 Official Data Import Pipeline local slice exists with import job persistence, row-level accepted/rejected audit rows, source checksum capture, format version capture, dry-run/persist mode recording, and CLI JSON quality summary.
- MVP auth/RBAC backend slice exists with register, login, current-user profile, bearer-token member boundary, and authenticated recommendation record save/list.
- `apps/web` Next.js frontend scaffold has been created with TypeScript, Tailwind CSS, ESLint, API client helpers, loading/error states, an API-backed responsive public read-only home dashboard for Games/Stats, disclaimer copy, read-only API helper boundary, and the first member recommendation records page at `/dashboard/recommendations`.
- Docker Compose local PostgreSQL and Redis services are configured and currently used for development checks.
- ML backtesting has a first local executable baseline under `apps/api/src/tjg_api/domain/backtesting.py`, `scripts/run-backtest.ps1`, and `docs/ml/backtesting-discipline.md`; full ML runtime/model registry is not scaffolded yet.
- Git history contains the workspace initialization, API vertical slice, collaboration workflow, local environment, monorepo, CI, PRD, user roles, core user-flow, feature-specification, and information-architecture documentation commits.

## Decisions Already Captured

- Project folder name: `taiwan-jackpot-genius`
- Product name: Taiwan Jackpot Genius
- MVP games: 大樂透, 威力彩, 今彩 539
- Preferred architecture: Next.js frontend, FastAPI backend, PostgreSQL, Redis, Python ML/data layer.
- WBS management baseline: `docs/wbs-master-backlog.md` is the canonical Master WBS source, `docs/wbs-numbering-policy.md` defines numbering rules and legacy mapping, `docs/wbs-epics.md` stores cross-WBS epics, and `docs/10-wbs.md` remains the repo execution log. Master `WBS-02` means Database & Persistence; early Backend API `WBS-02.x` entries in `docs/10-wbs.md` are legacy execution IDs only.
- Recommendation positioning: explainable statistical recommendation, not guaranteed prediction.
- Compliance baseline: age 18+ notice, non-guarantee disclaimer, responsible gaming prompts, privacy controls, account deletion.
- Global skills baseline: Skill Creator, Find Skills, Superpowers / TDD, Jstack, Review / QA / Ship, security review, testing, versioning, and Skill Registry are configured as concise always-on global protocols.
- Project skills baseline: Frontend Design, UIUX Pro Max, brand design rules, Design System, compliance copy, tech-stack conventions, API contract sync, and lottery domain workflows are configured as Taiwan Jackpot Genius project protocols.
- Skills routing baseline: original capability expansion, engineering delivery, frontend design, content creation, integration automation, and context compression / cost optimization are configured as Agent capability routing layers.
- Repo-local skills baseline: 17 active project skills are checked into `.agents/skills` without executable scripts.
- AGENTS.md mandatory workflow baseline: requirement clarification, affected-module identification, relevant skill checks, TDD preference, API contract sync, lottery/recommendation safeguards, security review triggers, and traceable verification evidence are required.
- Agent development workflow baseline: 0-7 phases from project startup through requirements, architecture, development, frontend, AI/ML, QA, and content/release are documented.
- Agent foundation baseline: Skill Creator and Find Skills are adopted as governed foundation capabilities for skill creation, discovery, management, evaluation, and knowledge-base growth.
- Core skills baseline: Superpowers, Jstack, and Frontend Expert M are adopted as project engineering protocols for TDD, QA, multi-expert review, requirement discovery, prioritization, architecture governance, and continuous improvement.
- Frontend design baseline: Anthropic Frontend Design reference and UIUX Pro Max are adopted as project protocols for visual direction, design system growth, usability, accessibility, anti-pattern detection, and design QA.
- Content creation baseline: Cover Image, Information Graphic, Xiao Image, Markdown2HTML, publication-grade translation, and publishing package workflows are adopted as project protocols for content-to-publishing work.
- Agent governance epics baseline: EPIC-019 and EPIC-020 are done; EPIC-021 is partial pending explicit allowlist/denylist, version lock enforcement, dedicated secrets scan, and structured operation log.
- CodeGraph baseline: CodeGraph-style repository intelligence is priority-trial workflow; concrete CodeGraph tooling remains candidate until version pinning, telemetry policy, MCP config review, local evaluation, and rollback are complete.
- Agent operable tool baseline: CLI-Anything-style tooling is a candidate layer for local development-support tasks only; concrete CLI-Hub packages or generated harnesses require source, license, version, script, sandbox, artifact, and rollback review.
- Agent tool adoption priority baseline: CodeGraph is A-level priority trial; Headroom is A-level priority PoC candidate; CLI-Anything is B-level sandbox candidate; OpenHuman is personal-assess only and not a team standard.
- Context compression baseline: Headroom is governed as a candidate local context compression layer only; no Codex, MCP, SDK, proxy, LLM, memory, or learn routing is active until source/version/telemetry/cache/Windows/protected-field/benchmark/security/rollback gates pass.
- Memory layer baseline: Codex Agent architecture is Layer 1 Memory, Layer 2 Skills, Layer 3 Tools, Layer 4 Agents, Layer 5 Projects. Project memory lives in `.agents/memory/project.md`; task memory lives in `.agents/memory/tasks/`; Global Memory remains outside the repo and is not committed.
- Dreaming-style memory baseline: consolidation produces reviewable output and must not automatically overwrite or delete source memory. Managed Dreaming / external memory stores remain candidate only; no external memory API or memory store is enabled.
- Loop engineering baseline: `ADR-Agent-001` is Accepted. Loop Engineering is adopted as a governance-first Agent orchestration methodology with proposed loops only. No unattended loop runner, heartbeat automation, auto-fix, auto-merge, auto-deploy, production DB write, external notification, or public publishing loop is active. Registry status values are `proposed`, `approved-for-poc`, `active`, `paused`, `disabled`, and `rejected`.
- StraTA strategy-first baseline: `ADR-Agent-003` is Accepted. StraTA is adopted only as Strategy Brief, Strategy Revision Gate, and Strategy Self-Review methodology for non-trivial Codex work. Full RL training, Qwen/GRPO pipelines, GPU rollout infrastructure, unattended strategy optimizers, and lottery prediction usage are not adopted.
- Goal-oriented management baseline: `ADR-Agent-004` is Accepted. Goal-Oriented Agent Management is adopted only as Goal Prompt, rubric, iteration policy, stop conditions, human approval gates, and evidence-based judge methodology for durable Codex work. Codex `/goal` is an optional bounded execution surface, not permission for unattended production automation, active loops, deploys, external writes, member-data access, or compliance policy edits.
- Goal contracts baseline: `docs/goals/` is the execution-contract layer that turns the accepted roadmap into bounded Codex work. The first batch is Goal-001 Official Data Import Pipeline, Goal-002 Recommendation Result Checking Domain Service, Goal-003 Frontend Read-only Dashboard, and Goal-004 Quality Gate Expansion. Notion confirmation `https://app.notion.com/p/382baa9ca5ec808a8228e3c8c1feee6b` confirms commit `3a749aa` created execution contracts only, with no API/UI/DB implementation, automation, remote official download, or external tool execution. Follow-up confirmation `https://app.notion.com/p/382baa9ca5ec8030b982c3825d57ab00` confirms commit `f4afa1d` recorded that traceability boundary. Second-level confirmation record `https://app.notion.com/p/382baa9ca5ec8032ba7ee9450206c37a` confirms commit `81cf29e` recorded the follow-up confirmation.
- Goal-001 acceptance baseline: commit `cd266c9 feat(data): add official import job audit pipeline` is accepted for the local auditable vertical slice, but not accepted as production official sync. Completed scope includes `OfficialDrawImportReport` format version, raw-file SHA-256 checksum, row counts, accepted row numbers, quality report, `import_jobs` / `import_job_rows` migration and repository, CLI dry-run job recording with `--database-url`, persist job recording with `--persist`, and row audit fields without raw row payload persistence. Verification evidence is `docs/verification/2026-06-18-official-import-pipeline.md`: targeted pytest 12 passed, full `codex-check` passed, 71 Python tests passed, coverage 88%, Alembic dry-run passed through `20260618_0003_import_jobs`, and CLI smoke passed for no-DB dry-run plus sqlite DB dry-run job recording. Deferred production-hardening items remain remote official download, scheduled synchronization, XLSX parser, missing-period check, future-date check, yearly completeness check, and admin import review UI. Existing npm moderate Next/PostCSS advisories remain pre-production review items. Source confirmation: `https://app.notion.com/p/383baa9ca5ec806c8dfdc567406d61c4`.
- Goal-002 result-checking baseline: implementation commit `7d7bbdf feat(domain): expand result checking coverage` followed the Notion confirmation `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`, narrowing immediate work to result-checking tests, pure domain service shape, schema assessment, verification evidence, and state/memory sync. Slice 1 is accepted as pure domain only; Slice 2 adds schema assessment and validation hardening without applying a migration. Slice 3 adds local/test `recommendation_results` persistence at commit `7da38e3 feat(db): add recommendation results persistence`. Slice 4 adds local/test check-and-persist orchestration at commit `d96a8dc feat(service): add recommendation result check-and-persist service`. Slice 5 adds draft-only API contract, owner-boundary test plan, and Auth/RBAC readiness assessment. Slice 6 adds local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check` at commit `1dd2150 feat(api): add recommendation result checking endpoint`, after red owner-boundary API tests at commit `651b058`. Slice 7 adds local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result` at commit `934e187 feat(api): add recommendation result read endpoint`, after red read owner-boundary tests at commit `96fc5ea`. Slice 8 adds API polish / error contract hardening / Goal-003 readiness gate at commits `76d008a`, `8e680ba`, `8154bf9`, and `a36236f`. Verification evidence is `docs/verification/goal-002-result-checking.md`: Slice 8 targeted API tests passed with 29 tests, full `codex-check` passed with 120 Python tests, total coverage 89%, FastAPI route coverage 89%, result-checking domain coverage 95%, recommendation-results repository coverage 85%, and Alembic dry-run through `20260618_0004_recommendation_results`. Member UI, batch checking, notifications, production auth hardening, and production release remain deferred.
- Goal-003 frontend baseline: Slice 1 public read-only dashboard app shell and API consumption plan are complete at commits `178e852`, `e422f69`, `c5c69b0`, and `c856452`. Slice 2 homepage data integration and UI states are complete at commits `fc13c53` and `ae58189`. Completed Slice 2 scope includes dashboard data adapter, latest draw summaries via `GET /api/games/{code}/draws?limit=1`, per-game stats via `GET /api/games/{code}/stats?limit=30&top=6`, overview state panels, route loading copy, browser CDP desktop/mobile verification, full codex-check, and no owner-scoped/member/admin/mutation API consumption. Verification evidence is `docs/verification/goal-003-frontend-read-only-dashboard.md`. Existing npm moderate Next/PostCSS advisory remains a pre-production review item. This is not full Goal-003 completion; dedicated game detail, draw-history, trend/statistics pages, charting, frontend unit tests, and frontend E2E tests remain deferred.
- System design baseline: `ADR-System-001` is Proposed. `docs/architecture/tjg-system-design-spec.md` is the proposed architecture-level baseline for product boundary, probability baseline, official data governance, recommendation integrity, backtesting discipline, Agent governance, external action-provider boundaries, security/privacy, and verification expectations. It is not Accepted until probability display corrections, official downloadable-data wording, Headroom PoC-only positioning, and Composio-class no-production-write/no-PII gates are confirmed.
- Engineering roadmap baseline: `ADR-Plan-001` is Accepted. `docs/roadmap/tjg-engineering-development-blueprint.md` is the accepted Engineering Roadmap / WBS schedule baseline, defining WBS-00 through WBS-16 module sequencing, P1-P5 MVP priority order, and M1-M7 milestone schedule. Its Notion baseline and supporting source were confirmed in `https://app.notion.com/p/382baa9ca5ec8065a481e66342567589`. It is a planning baseline only and does not claim runtime implementation, remote automation, deployment, external tool activation, or production readiness.
- Agent first batch baseline: AGENT-001 through AGENT-009, SECURITY-001, DOCS-001, and TEST-001 are tracked as done in `docs/agent-first-batch-tasks.md`.
- Development plan baseline: Notion v1.0 plan is captured as a source snapshot; canonical implementation details remain in PRD, WBS, roadmap, architecture, data model, API contract, and compliance docs.
- Agent operating system baseline: skills are treated as project workflow gates, not a quantity goal; TJG gates enforce lottery randomness, data correctness, TDD/API contract sync, frontend design quality, ML backtesting discipline, security/privacy review, and release verification.
- Tech radar baseline: external Agent infrastructure and tooling ideas are captured as methodology input under `docs/tech-radar/`, not adopted automatically as tools or dependencies; Headroom is tracked as a context compression / token-cost PoC candidate.
- WBS-00 closure baseline: project initialization, local environment, monorepo structure, CI, Codex workflow, Agent governance, repo-local skills, release checks, CodeGraph Codex workflow priority-trial documentation, Agent operable tool layer candidate governance, Agent tool adoption priority matrix, Headroom context compression governance, Memory Layer repo-local project/task memory, Loop Engineering orchestration governance, Loop Engineering formal adoption ADR, StraTA-inspired Strategy-First Agent methodology, and Goal-Oriented Agent Management methodology are complete; frontend scaffold and initial DB persistence have since started under later WBS items. Official import, auth, backtesting, deployment, CodeGraph tooling activation, Headroom tooling activation, managed Dreaming / external memory store activation, active loop runner / heartbeat automation, CLI-Anything tooling activation, OpenHuman team adoption, Goal Mode PoC, and secrets-scan hardening remain under later WBS items.
- WBS-01 closure baseline: PRD, user roles, core flows, feature specifications, information architecture, and UX sitemap are complete for the current planning baseline; implementation remains under later WBS vertical slices.
- WBS-02 persistence baseline: Alembic scaffold, SQLAlchemy models, lottery game seed, draw-history persistence, users, recommendation records, import jobs, import job row audits, local/test recommendation result records, and DB-backed draw reads are implemented for the first narrow slices. This includes the local/test owner-scoped result-checking `POST /check` and `GET /result` APIs using existing persistence, but does not include batch checking, general audit logs, rollback runbooks, or production migration policy.
- WBS-03 official import baseline: source registry, official draw format v1, local CSV normalization, Unicode/full-width cleanup, ROC date conversion, three-game mapping, rejected-row reporting, duplicate detection, optional local DB draw persistence, import job persistence, row-level audit logs, source checksums, and CLI quality summary are implemented. Remote download, scheduled sync, XLSX parsing, missing-period/future-date/yearly-completeness checks, and admin review UI remain deferred.
- WBS-09 backtesting baseline: walk-forward evaluation with `uniform-random` baseline comparison exists for the current `balanced` strategy. Full feature engineering, model training, model registry, persisted backtest runs, and admin model review remain deferred.
- WBS-07 / WBS-11 auth and recommendation record baseline: registration requires age and terms consent, passwords are stored as PBKDF2-HMAC hashes, bearer tokens are HMAC signed with expiration, `GET /api/me` returns current member profile, authenticated recommendation requests save records, guests remain unsaved, `/dashboard/recommendations` provides the first member-facing save/list UI, result-checking domain logic exists, local/test recommendation-result persistence exists, local/test check-and-persist orchestration exists, local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check` exists, and local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result` exists. OAuth, email verification, refresh/logout revocation, password reset, rate limiting, member result UI, account deletion/export, retention policy, production browser auth hardening, and full consent history remain deferred.

## Completed Implementation Step

FastAPI backend vertical slices:

- `GET /health`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/me`
- `GET /api/games`
- `GET /api/games/{code}`
- `POST /api/games/{code}/validate-selection`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`
- `POST /api/recommendations`
- `GET /api/recommendations/me`
- `POST /api/recommendations/{recommendation_id}/check`
- `GET /api/recommendations/{recommendation_id}/result`
- Domain validation, draw-history importer, official CSV importer, draw-statistics, recommendation, auth, member recommendation persistence, result checking, local/test recommendation-result persistence, local/test result check-and-persist orchestration, local/test owner-boundary result-checking API, walk-forward backtesting, and API tests currently pass with the existing 120-test backend baseline; release-quality evidence must include commit hash, CI/local status, command, runtime versions, dependency hashes, coverage summary, and residual-risk notes per `docs/verification/README.md`.

Latest completed planning step:

- WBS-00.32 Goal-Oriented Agent Management Methodology is complete; it adds formal ADR, methodology docs, Goal Prompt template, rubric library, `tjg-goal-mode`, `tjg-rubric-judge`, WBS/registry/state/memory sync, and explicit non-adoption of unattended production automation or uncontrolled `/goal` execution.

Latest completed implementation step:

- WBS-06.01 / WBS-06.03 Next.js frontend scaffold plus API-backed home dashboard consuming `GET /api/games`, `GET /api/games/{code}/stats`, and `GET /api/games/{code}/draws?limit=1` for game rules, latest draw summaries, hot/cold numbers, frequency summaries, and missing-period summaries.
- Goal-003 Slice 1 public read-only dashboard app shell and API consumption plan, followed by Goal-003 Slice 2 read-only data integration and UI states, including read-only API helper, dashboard view-model adapter, product-copy cleanup, and desktop/mobile browser verification.
- WBS-06.06 / WBS-06.08 MVP member recommendation records page at `/dashboard/recommendations`, including login/register, saved recommendation generation, and current-member record listing.
- WBS-02.03 initial Alembic / SQLAlchemy persistence slice for `lottery_games`, `lottery_draws`, and `draw_numbers`, plus opt-in DB-backed draw-history and stats repository.
- Goal-001 / WBS-03.03 / WBS-03.06 local official CSV import pipeline, including `taiwan-lottery-official-draws-v1` format definition, cleaning rules, source checksum, import job persistence, row-level audit rows, and CLI quality summary.
- WBS-09.02 / WBS-09.05 / WBS-09.07 walk-forward backtesting baseline with uniform-random comparison.
- WBS-07.01 / WBS-07.02 / WBS-07.04 MVP auth/RBAC and member recommendation record save/list backend slice.

## Suggested Next Implementation Step

Start with a narrow vertical slice:

Use `docs/roadmap/next-engineering-task-layers.md` as the current task routing guide.

1. Latest completed execution: Goal-002 is complete through Slice 8, and Goal-003 Slice 2 read-only dashboard data integration / UI states are complete. Continue next only with explicit approval for Goal-003 Slice 3 dedicated read-only pages, Goal-004 Quality Gate Expansion, member integration, batch checking, notifications, automation, auth/RBAC hardening, production release, or production DB write.
2. Parallel hardening: Goal-001 production-hardening backlog, database/migration quality, security boundary checklist, and future quality gates.
3. Later start: Goal-003 dedicated game/detail/history/trend pages, Goal-004 Quality Gate Expansion, remote official download, scheduling, member result-checking UI, notifications, ML ranker, unattended automations, and production deployment.
