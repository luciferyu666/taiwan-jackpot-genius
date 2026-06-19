# Taiwan Jackpot Genius Project Presentation Brief v0.1

狀態：Active
最後更新：2026-06-19
文件性質：docs-only project presentation brief
來源：Notion「Taiwan Jackpot Genius 專案簡報文件」任務指示

本文件是 Taiwan Jackpot Genius 的精簡專案簡報版本，用於需求備份、提案溝通、Agent 長期記憶、Engineering Knowledge Base 與後續開發依據。它不是產品行為規格、正式發版公告或生產上線核准。

## Executive Summary

Taiwan Jackpot Genius 是以台灣彩券公開歷史資料為基礎的資料分析與推薦參考系統。MVP 目標是建立可驗證的彩券規則、歷史開獎查詢、統計趨勢、推薦紀錄、對獎邏輯、會員紀錄與品質治理，而不是販售彩券或宣稱可預測開獎結果。

目前 repo 已完成 monorepo 基礎、FastAPI 後端 vertical slices、Next.js read-only dashboard、官方資料匯入本地可稽核切片、推薦結果核對 domain/API 切片、Playwright route smoke coverage 與 Agent governance 文檔。下一步工程主線仍需由已核准 Goal / WBS slice 中明確選擇。

## Product Boundary

Taiwan Jackpot Genius 的產品邊界如下：

- Does not sell lottery tickets.
- Does not purchase tickets on behalf of users.
- Does not place bets.
- Does not redeem prizes.
- Does not guarantee winning.
- Does not promise investment return.
- Not affiliated with Taiwan Lottery.

精準中文定位為：非彩券販售、非代購、非投注、非兌獎、非中獎保證。

## Compliance Principles

- 推薦內容只能描述為基於歷史資料、統計特徵、規則與模型版本的參考，不得描述為確定性預測。
- 所有推薦、趨勢、回測與對獎相關內容都必須保留隨機性提醒：彩券開獎具隨機性，任何結果皆無法保證。
- 使用者介面與文案必須包含 18+、理性投注、預算提醒、隱私控制與非官方隸屬聲明。
- 不得使用暗示保證獲利、提高中獎確定性、內線資訊或投資報酬的措辭。
- 會員資料、推薦紀錄、對獎紀錄與身份驗證流程必須遵守最小化、owner boundary、不可洩漏敏感資訊與可追溯審查原則。

## Monorepo Architecture

| Area | Path | Current role |
| --- | --- | --- |
| Frontend | `apps/web` | Next.js read-only dashboard, game detail, history explorer, trends explorer, first member recommendation page |
| Backend API | `apps/api` | FastAPI routes, domain services, persistence, auth MVP, result checking, import pipeline, tests |
| Shared contracts | `packages/shared` | Shared TypeScript schemas and lottery game configuration |
| Shared config | `packages/config` | Shared engineering and tool configuration |
| ML / backtesting | `ml` | Future ML runtime area; current backtesting baseline is backend/script driven |
| Data | `data` | Local data workspace; raw/processed production data is not committed |
| Infra | `infra` | Infrastructure scaffolding area |
| Docs | `docs` | Product, WBS, Agent OS, verification, security, roadmap, presentation docs |
| Scripts | `scripts` | Local development, checks, import, verification and backtesting scripts |
| Tests | `tests` | Cross-project test area; service-local tests live near each app |

The MVP architecture remains a single monorepo. Frontend/backend separation into different repositories is not approved.

## Goal Contract Status

| Goal | Current status | Evidence file or commit | Deferred work |
| --- | --- | --- | --- |
| Goal-001 Official Data Import Pipeline | Local auditable slice accepted; production official sync not enabled | `docs/verification/2026-06-18-official-import-pipeline.md`; commit `cd266c9` | Remote official download, scheduled sync, XLSX parsing, deeper completeness checks, admin review UI, production DB sync |
| Goal-002 Recommendation Result Checking Domain Service | Complete through Slice 8 as local/test domain, persistence, orchestration, owner-scoped API and error-contract readiness | `docs/verification/goal-002-result-checking.md`; commits include `f37ae5d`, `7da38e3`, `d96a8dc`, `1dd2150`, `934e187`, `76d008a`, `8e680ba`, `8154bf9`, `a36236f` | Member result UI, batch checking, notifications, production Auth/RBAC hardening, production release and production DB write policy |
| Goal-003 Frontend Read-only Dashboard | Complete through Slice 9 as public read-only dashboard, game detail, history explorer, trends explorer, SEO metadata, sitemap and accessibility readiness polish | `docs/verification/goal-003-frontend-read-only-dashboard.md`; commits include `1434779`, `b62cafe`, `2f63cca`, plus prior Goal-003 slice commits | Draw-number/date backend lookup, pagination, full historical search, trend date-range filtering, chart-data API, richer charting evaluation, production canonical URL, full WCAG audit, frontend unit/component tests, CI E2E provisioning |
| Goal-004 Quality Gate Expansion | Slice 1 local opt-in Playwright E2E gate and Slice 2 Agent plan-compliance governance complete; full CI/default quality gate still not complete | `docs/verification/goal-004-quality-gate-expansion.md`; commits `806d45e`, `af246c5`, `8f855fb`; if a future release requires broader Goal-004 proof, mark it as needs evidence confirmation before claiming full completion | Default local E2E gate, GitHub Actions E2E gate, Playwright artifact upload, CI browser provisioning, frontend unit/component tests, full WCAG audit, automated plan-compliance scoring, default/CI integration |

## Agent OS / Skill Governance

- Memory Layer: Project and task memory live under `.agents/memory`; Memory is Layer 1 before Skills, Tools, Agents and Projects.
- Skill Governance: Global Skills remain lightweight protocols; Taiwan Jackpot Genius project skills stay scoped to lottery domain, API TDD, data import, ML backtesting, frontend design, security/privacy and release checks.
- Goal-Oriented Agent Management: Long-running or high-impact work must have a bounded Goal Prompt, acceptance criteria, stop conditions and evidence.
- Loop Engineering: Loops are governance-first and not permission for unattended automation; no production loop is active.
- StraTA-inspired Strategy Briefs: Non-trivial work should start with a Strategy Brief and end with self-review when durable decisions are created.
- Plan Compliance / Bad Plan Escalation: Agent work must compare execution against the accepted plan and stop or revise when evidence contradicts the plan.
- External Skill Governance: External skills require source, license, maintainer, script, network, filesystem, secret, production-impact and rollback review before adoption. No auto-install is allowed.

## Quality Gates

Current local gate baseline:

- `git diff --check` for whitespace and patch hygiene.
- `.\scripts\codex-check.ps1 -SkipInstall` for default lint, type check, backend tests, coverage, migration dry-run, security scan and dependency scan.
- `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` for local opt-in Playwright E2E when explicitly required.
- Verification evidence must record commands, results, commit hashes, coverage, migration status, dependency/security scan status and residual risks.
- Existing moderate npm advisory remains a pre-production dependency review item and must not be hidden behind generic pass wording.

## Deferred Work

- Production official data download and scheduled import pipeline.
- Admin import review UI and operational data-quality dashboards.
- Member result-checking UI, batch checking and notifications.
- Auth production hardening: JWT secret gate, refresh/revocation, rate limiting and password reset.
- Trend date-range filtering, chart-data API and richer chart components.
- Frontend unit/component tests, CI Playwright provisioning and artifact retention.
- Full WCAG audit, production canonical URL policy and public social metadata package.
- ML model registry, advanced ranker, strategy comparison and release-grade backtesting reports.
- Staging/production deployment, monitoring, backup and incident response runbooks.

## Current Engineering Focus

The current engineering focus should remain on approved Goal/WBS slices rather than adding more generic Agent skills. The practical next choices are:

- Goal-003 follow-up: draw-number/date backend lookup hardening or trend date-range/chart-data contract planning.
- Goal-004 follow-up: CI Playwright provisioning, artifact policy and default-gate promotion criteria.
- Goal-001 hardening: official data source download, completeness validation and admin review workflow.
- Goal-002 hardening: member result UI, production Auth/RBAC hardening and batch/notification design.

Any new mainline should be captured as a Goal Contract before implementation.

## Official Source Note

Official Taiwan Lottery downloadable data is the primary source for historical draw data. The official downloadable data includes game name, draw number, draw date, sales amount, sales count, total prizes, winning numbers and special number, and is updated monthly to the previous month.

This note documents the intended primary source for historical data. Production import still requires source-term review, failure handling, completeness checks and audit evidence before remote download or scheduled sync is enabled.
