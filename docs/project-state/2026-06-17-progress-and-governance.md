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

## 2. Current Commit

| Field | Value |
| --- | --- |
| Snapshot source commit | `c14a984` / `c14a984 docs: record local verification baseline` |
| Latest verification baseline commit | `13396551c0ccf5f7b838364f213723cccdcf0e8f` |
| Branch at snapshot creation | `main` |
| Git remote | Not configured in this local workspace |
| CI run URL | Not available; current evidence is local-only |

Note: this snapshot file is created after the source commit above, so the final commit containing this snapshot is recorded in Git history and should be referenced by downstream Notion or GitHub issue updates after commit.

Update note: this snapshot was later amended on 2026-06-17 to record WBS-00.31 StraTA-inspired Strategy-First Agent methodology adoption and WBS-02.03 initial Alembic / SQLAlchemy persistence progress.

## 3. Completed WBS

| WBS / Slice | Status | Evidence |
| --- | --- | --- |
| WBS-00 | Done + extended | Project workspace, local environment, monorepo, CI, Codex workflow, Agent governance, Memory Layer, Loop Engineering, traceable verification governance |
| WBS-00.31 | Done | StraTA-inspired Strategy-First Agent methodology, Strategy Brief / Self-Review templates, strategy skills, ADR-Agent-003 |
| WBS-01 | Done | PRD, roles, core user flows, feature specs, information architecture, UX sitemap |
| Legacy execution `WBS-02.01` | Done | FastAPI game rules and validation vertical slice; canonical mapping: WBS-04, WBS-05, WBS-14 |
| Legacy execution `WBS-02.02` | Done | Fixture-backed draw history importer and `GET /api/games/{code}/draws`; canonical mapping: WBS-03, WBS-04, WBS-05, WBS-14 |
| Legacy execution `WBS-02.03` | Done | Draw statistics endpoint `GET /api/games/{code}/stats`; canonical mapping: WBS-04, WBS-05, WBS-10, WBS-14 |
| Legacy execution `WBS-02.04` | Done | Rule-based recommendation endpoint `POST /api/recommendations`; canonical mapping: WBS-04, WBS-05, WBS-09, WBS-13, WBS-14 |
| Master `WBS-02.03` | Partial | Initial Alembic migration system, SQLAlchemy models, game seed, draw persistence, and opt-in DB-backed draw/stat repository |
| WBS-06.01 | Done | Initial Next.js frontend scaffold, home dashboard, API client helper, loading/error states, disclaimer banner |
| WBS-14 / WBS-16 verification governance | Partial / active | Traceable verification evidence schema and local baseline record |

Canonical WBS numbering rule:

- Master `WBS-02` means Database & Persistence.
- Master `WBS-04` means Backend Core API.
- Master `WBS-05` means API Contract & Integration.
- Early Backend API `WBS-02.x` entries in `docs/10-wbs.md` are legacy execution IDs only.

## 4. Active WBS

| WBS | Current Status | Notes |
| --- | --- | --- |
| WBS-02 Database & Persistence | Partial | Initial Alembic / SQLAlchemy persistence exists for lottery games, draws, and draw numbers; users/recommendations/results/import jobs/model versions/audit logs remain pending |
| WBS-03 Data Import Pipeline | Partial | Fixture importer exists and can be persisted to DB; official source terms, format handling, DB-ready official importer, and import reporting are pending |
| WBS-04 Backend Core API | Partial | Games, draws, stats, recommendation endpoints exist; result checking and auth-aware save boundaries pending |
| WBS-05 API Contract & Integration | Partial | First contracts exist; must stay synchronized with shared TypeScript schemas |
| WBS-06 Frontend System | Partial | Scaffold exists; data-driven game/history/stats/recommendation pages are pending |
| WBS-08 Security / Privacy | Partial | Security checklist and scans exist; auth/RBAC/member-data controls pending |
| WBS-09 AI / ML | Partial | Deterministic rule-based recommendation exists; ML runtime and backtesting are pending |
| WBS-11 Recommendation Records / Result Checking | Planned | Recommendation save, result checking, and notification flows not implemented |
| WBS-14 Test & QA | Partial | 43 backend tests and coverage reporting exist; frontend/E2E/ML tests pending |
| WBS-15 Deployment / DevOps | Partial | Local Docker Compose and CI exist; staging/production deployment not configured |
| WBS-16 Documentation / Delivery | Partial | Core docs exist; release, runbook, acceptance, and issue/milestone templates remain incomplete |

## 5. Deferred Work

- Build data-driven frontend pages beyond the initial scaffold.
- Extend DB migrations beyond the initial lottery game/draw schema to users, recommendation records, result checks, import jobs, model versions, and audit logs.
- Replace development fixture persistence with an official-source import flow after source terms and failure handling are documented.
- Add recommendation save boundaries after auth decisions are defined.
- Add recommendation result checking against draw results.
- Implement auth, RBAC, member profile, consent, privacy controls, and account deletion flows.
- Implement ML/backtesting runtime, random baseline comparison, leakage checks, and model-version tracking beyond current rule-based endpoint.
- Add frontend tests, E2E tests, ML tests, and minimum coverage thresholds.
- Add staging/production deployment, monitoring, logging, backup, and rollback runbooks.
- Harden EPIC-021 security governance: explicit third-party skill allowlist/denylist, version lock enforcement, dedicated secrets scan, structured Agent operation log.
- Review npm moderate advisories before production release.
- Add Python dependency lockfile or equivalent reproducible dependency strategy.

## 6. Test Status

Source evidence:

- Previous baseline: `docs/verification/2026-06-17-local-baseline.md`
- Latest persistence slice: `docs/verification/2026-06-17-persistence-alembic.md`

| Field | Status |
| --- | --- |
| Verification command | `.\scripts\codex-check.ps1` |
| Backend lint | Passed |
| Frontend lint | Passed |
| Backend type check | Passed |
| TypeScript type check | Passed |
| Unit tests | 49 passed |
| Coverage summary | Total 92%; 721 statements, 33 missed, 152 branches, 31 partial branches |
| Migration check | Passed: Alembic migration dry-run generated SQL for revision `20260617_0001_initial_persistence` |
| CI status | Not available; local-only verification |

Coverage gaps are currently reporting-only. No minimum threshold is enforced yet.

## 7. Security Status

| Area | Status |
| --- | --- |
| Bandit backend static scan | Passed with no reported findings in current baseline |
| Python dependency scan | No known vulnerabilities reported in current baseline |
| Node dependency scan | Current high-severity gate passed; npm audit reports 2 moderate Next/PostCSS advisories |
| Secrets | No committed secrets identified in current workflow; dedicated secrets scan hardening remains deferred |
| Auth/RBAC/member data | Not implemented; future work must use security/privacy review |
| External Agent tools | Candidate/trial only; no CodeGraph, Headroom, CLI-Anything, OpenHuman team tooling is active |

Security residual risks:

- npm advisory `GHSA-qx2v-qp2m-jg93` remains moderate and should be reviewed before production release.
- No production-grade secrets scan is wired into the required check flow yet.
- Auth, RBAC, member data, admin flows, and deployment are not implemented.

## 8. Agent Governance Status

| Layer / Area | Status |
| --- | --- |
| Memory Layer | Active as Layer 1; project memory lives under `.agents/memory`; Global Memory remains outside repo |
| Skills Layer | Active repo-local Project Skills under `.agents/skills`; Skill Registry active |
| Tools Layer | Candidate governance only for CodeGraph, Headroom, CLI-Anything, OpenHuman |
| Agents Layer | Jstack / Review / QA / Ship protocols documented; no autonomous production agents active |
| Projects Layer | Taiwan Jackpot Genius uses monorepo and WBS-driven delivery |
| Strategy-First Methodology | Active as governance only; Strategy Brief and Strategy Self-Review required for non-trivial work |
| Global Skills | Lightweight protocols only |
| Project Skills | Strategy planning/review, lottery domain, API TDD, data import, ML/backtesting, security, frontend design, release check, content writing, context budgeting |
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

Proposed loops include CI failure triage, lottery data import quality, docs drift detection, Agent tool governance review, and recommendation backtest reporting. None may run as active automation without safety review, PoC evidence, verification evidence, cost/runtime notes, disable path, and explicit human approval.

## 10. Next Recommended Tasks

Recommended narrow implementation sequence:

1. WBS-03.02 + WBS-03.03：official import format review and DB-ready importer using the new persistence boundary.
2. WBS-11.03 / WBS-04.05：recommendation result-checking API vertical slice.
3. WBS-11.01：recommendation save boundary after auth decision is clarified.
4. WBS-06.04：first data-driven frontend game/history/stats/recommendation page using existing API contracts.
5. WBS-02.01 / WBS-02.03：extend migrations to users, recommendations, result checks, import jobs, model versions, and audit logs as those slices start.

Recommended governance / quality tasks:

1. EPIC-040：run one manual Strategy-First Loop PoC after selecting a low-risk loop candidate.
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
| Auth/RBAC/member privacy not implemented | High | Do not persist member recommendation records until auth/privacy boundaries are defined |
| ML/backtesting runtime not implemented | High | Current recommendation remains deterministic rule-based and must not be marketed as predictive certainty |
| npm moderate advisory remains | Medium | Track as dependency review before production release |
| Python dependency lockfile missing | Medium | Use `apps/api/pyproject.toml` hash until reproducible Python locking is added |
| Coverage threshold not enforced | Medium | Coverage summary exists; threshold decision deferred under WBS-14 |
| External Agent tools could increase supply-chain risk | Medium | Keep CodeGraph/Headroom/CLI-Anything/OpenHuman candidate-only until review gates pass |
| Loop Engineering could be mistaken for automation permission | High | All loops remain `proposed`; no active unattended runner |
| Strategy-first process could become too heavy for small tasks | Low | Keep Strategy Brief implicit for trivial edits; require it for non-trivial or risk-bearing work |

## 12. Handoff Rule

For future Codex sessions, Notion updates, GitHub Issues, or proposal planning:

1. Start from this snapshot for high-level project status.
2. Use `docs/99-project-state.md` for detailed rolling state.
3. Use `docs/wbs-master-backlog.md` and `docs/wbs-numbering-policy.md` for WBS IDs.
4. Use `docs/verification/2026-06-17-local-baseline.md` for the latest traceable local verification baseline.
5. Update this snapshot or create a new dated snapshot after major WBS progress, release-readiness change, CI connection, security posture change, or Agent tooling status change.
