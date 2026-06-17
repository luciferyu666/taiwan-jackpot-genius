# Taiwan Jackpot Genius Development Plan v1.0

版本：v0.1
狀態：Active source snapshot
最後更新：2026-06-13

## 1. 目的

本文件將 Notion「Taiwan Jackpot Genius 開發計畫 v1.0」整理為 repo 內的 source snapshot。它用來保存上游開發計畫的產品定位、MVP 到 v1.0 範圍、系統架構、資料模型、API、前端頁面、資料流程、安全隱私、模型評估、驗收標準與風險。

本文件不是取代下列 canonical 文件：

- `docs/prd.md`
- `docs/feature-specifications.md`
- `docs/information-architecture.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/00-project-brief.md`
- `docs/01-roadmap.md`
- `docs/02-architecture.md`
- `docs/03-data-model.md`
- `docs/04-api-contract.md`
- `docs/05-compliance-and-responsible-gaming.md`

當 Notion 開發計畫和 repo canonical 文件有差異時，先更新本 snapshot 的 gap，再由對應文件吸收變更。

## 2. Product Position

Taiwan Jackpot Genius 是臺灣彩券資料分析與 AI 號碼推薦平台。產品核心不是保證中獎或預測下一期號碼，而是：

- 整理官方歷史開獎資料。
- 提供可查詢、可視覺化的統計分析。
- 產生具備解釋理由的推薦號碼。
- 保存會員推薦紀錄與後續對獎狀態。
- 透過回測與隨機基準比較評估策略。
- 內建非保證中獎、年齡提醒、理性投注與隱私保護規則。

Product boundary:

- 不販售彩券。
- 不代購彩券。
- 不兌獎。
- 不保證中獎。
- 不提供投資報酬承諾。
- 不暗示官方授權或破解公平開獎流程。

Suggested positioning sentence:

```text
Taiwan Jackpot Genius 是一個臺灣彩券資料分析與 AI 號碼推薦平台，整合歷史開獎資料、統計趨勢、回測模型與個人推薦紀錄，協助使用者以更透明、更理性的方式理解彩券號碼組合。所有推薦僅供娛樂與資料分析參考，不保證中獎。
```

## 3. Supported Games

MVP games:

| Code | Name | Rule model | Jackpot combination count |
| --- | --- | --- | --- |
| `lotto649` | 大樂透 | 1-49 選 6，另有特別號 | 13,983,816 |
| `super-lotto638` | 威力彩 | 第一區 1-38 選 6，第二區 1-8 選 1 | 22,085,448 |
| `daily-cash` | 今彩 539 | 1-39 選 5 | 575,757 |

Repo mapping:

- Shared game config: `packages/shared/config/lottery-games.json`
- Backend game rules: `apps/api/src/tjg_api/domain/games.py`
- API endpoints: `GET /api/games`, `GET /api/games/{code}`, `POST /api/games/{code}/validate-selection`

## 4. MVP Scope

MVP should provide an end-to-end product core:

| Module | MVP capability | Current repo status |
| --- | --- | --- |
| Home | Recent draw summary, game entry points, risk statement | Planned |
| Game pages | Per-game pages for 大樂透、威力彩、今彩 539 | Planned |
| Draw history | Query by game, date, draw number | API partial: `GET /api/games/{code}/draws` |
| Trend analysis | Hot/cold numbers, frequency, missing periods | API partial: `GET /api/games/{code}/stats` |
| Recommendation | Generate 1-10 combinations | API partial: `POST /api/recommendations` |
| Recommendation explanation | Human-readable reason per recommendation | API partial |
| Recommendation records | Member saved combinations, model version, created time | Planned |
| Result checking | Compare saved recommendation with official draw | Planned |
| Member system | Email login, OAuth-ready design, password reset | Planned |
| Disclaimer | Recommendation is entertainment/data-analysis only | Partial |
| RWD | Desktop, tablet, mobile | Planned |

## 5. v1.0 Scope

v1.0 extends MVP with trust, operations, and long-term usage:

| Module | v1.0 capability | Current repo status |
| --- | --- | --- |
| Backtesting | Past N-draw strategy performance | Planned |
| Strategy comparison | Random, hot, cold, balanced, AI composite | Planned |
| Dashboard charts | Frequency trend, sum distribution, odd/even, high/low, co-occurrence | Planned |
| Advanced recommendations | Conservative, balanced, high coverage, popularity avoidance | Planned |
| Notifications | Notify users after result checking | Planned |
| Export | CSV / JSON recommendation record export | Planned |
| Admin dashboard | Import status, model versions, errors, users | Planned |
| Responsible Gaming | Budget reminders, self-check, cooldown prompts | Planned |
| SEO | Game intro and analysis pages | Planned |
| Monitoring | Error tracking, uptime, audit logs | Planned |

## 6. AI Recommendation Design

The plan favors a multi-strategy ensemble scoring system rather than a single black-box model.

Feature groups:

- Number features: historical count, recent count, gap since last draw.
- Combination features: sum, odd/even ratio, high/low ratio, consecutive numbers, tail distribution.
- Time features: year, month, weekday, draw sequence, recent windows.
- Co-occurrence features: pair and triple frequency.
- Distribution features: whether the combination falls into historically common ranges.
- Risk features: birthday-heavy combinations, overly patterned selections.
- Random baseline: compare every strategy to uniform random selection.

Strategy ladder:

| Strategy | Product label | Stage |
| --- | --- | --- |
| Uniform Random | 純隨機推薦 | MVP baseline planned |
| Rule-based Scoring | 均衡型推薦 | API partial |
| Frequency Weighted | 趨勢型推薦 | Planned |
| Gap Weighted | 冷門回補型 | Planned |
| Diversity Optimizer | 高覆蓋型推薦 | Planned |
| Popularity Avoidance | 避免分獎型推薦 | Planned |
| ML Ranker | AI 綜合推薦 | v1.0 planned |

Required recommendation rules:

- Preserve `modelVersion` / `model_version`.
- Preserve `strategy`.
- Preserve explanation.
- Require disclaimer acknowledgement before recommendation-facing persistence.
- Compare model-facing claims against a random baseline.
- Never use future draw data in evaluation.
- Never present historical backtesting as future performance.

## 7. Recommendation Record Fields

The v1.0 plan expects saved recommendations to preserve:

| Field | Meaning |
| --- | --- |
| `user_id` | User boundary for saved records. |
| `game_type` / `game_id` | Game being recommended. |
| `numbers` | Main recommendation numbers. |
| `special_number` | Special number or second area when applicable. |
| `strategy` | Recommendation strategy. |
| `model_version` | Model/rule version. |
| `feature_snapshot` | Feature state at generation time. |
| `generated_at` | Generation timestamp. |
| `draw_id` / `target_draw_no` | Target draw. |
| `result_status` | Pending, checked, hit count, or prize tier. |
| `disclaimer_accepted` | Whether the user accepted the risk statement. |

Repo mapping:

- Current API response includes `modelVersion`, `strategy`, `explanation`, and `disclaimer`.
- Persistence and result-checking remain planned under WBS-11.

## 8. System Architecture

Target architecture:

```text
Frontend
  Next.js / React / TypeScript
  Tailwind CSS
  ECharts / Recharts
        |
Backend API
  FastAPI
        |
Application Services
  Auth Service
  Lottery Data Service
  Recommendation Service
  Backtesting Service
  Notification Service
        |
Data Layer
  PostgreSQL
  Redis
  Object Storage
        |
ML Layer
  Python
  pandas
  scikit-learn
  LightGBM
  MLflow
        |
Jobs
  Data Import Job
  Feature Build Job
  Model Training Job
  Draw Result Sync Job
```

Repo mapping:

- Architecture doc: `docs/02-architecture.md`
- Local services: `compose.yaml`
- API service: `apps/api`
- Shared schemas/config: `packages/shared`
- Frontend skeleton: scaffolded under `apps/web`
- ML runtime: planned under `ml`

## 9. Data Model

The plan defines these core tables:

- `users`
- `lottery_games`
- `lottery_draws`
- `draw_numbers`
- `recommendations`
- `recommendation_results`

Repo mapping:

- Planning schema: `docs/03-data-model.md`
- Migrations: planned
- Current implementation: fixture-backed draw repository and shared game config

Important planned constraints:

- Unique `(game_id, draw_no)` for draws.
- Unique draw numbers by number type and value.
- Number ranges and pick counts validated through domain rules.
- Recommendation results unique by recommendation and draw.
- Recommendation records preserve model version and disclaimer acceptance.

## 10. API Surface

Notion v1.0 plan API surface:

| Method | Endpoint | Status |
| --- | --- | --- |
| `GET` | `/api/games` | Implemented |
| `GET` | `/api/games/{code}/draws` | Implemented, fixture-backed |
| `GET` | `/api/games/{code}/stats` | Implemented, fixture-backed |
| `POST` | `/api/recommendations` | Implemented, generation only |
| `GET` | `/api/recommendations/me` | Planned |
| `POST` | `/api/recommendations/{id}/check` | Planned |
| `GET` | `/api/backtests/{strategy}` | Planned |
| `POST` | `/api/auth/register` | Planned |
| `POST` | `/api/auth/login` | Planned |
| `POST` | `/api/auth/logout` | Planned |
| `GET` | `/api/me` | Planned |
| `DELETE` | `/api/me` | Planned |

Canonical API contract:

- `docs/04-api-contract.md`

## 11. Frontend Pages

Planned frontend routes:

| Page | Route | Purpose |
| --- | --- | --- |
| Home | `/` | Product intro, supported games, recent draws, CTA. |
| 大樂透 | `/games/lotto649` | History, trends, recommendations. |
| 威力彩 | `/games/super-lotto638` | First-area and second-area recommendations. |
| 今彩 539 | `/games/daily-cash` | History, trends, recommendations. |
| History | `/history` | Filtered draw search. |
| Analytics | `/analytics` | Chart dashboard. |
| Recommend | `/recommend` | Game, strategy, and count selection. |
| My records | `/dashboard/recommendations` | Saved recommendations and result checks. |
| Backtesting | `/backtesting` | Strategy historical performance. |
| Responsible Gaming | `/responsible-gaming` | Budget reminders and self-check. |
| Privacy | `/privacy` | Privacy notice. |
| Terms | `/terms` | Terms, disclaimer, age restriction. |

Repo status:

- `apps/web` is scaffolded with Next.js, TypeScript, Tailwind CSS, lint/typecheck/build scripts, loading/error states, and a responsive home dashboard.
- Frontend design rules live in `docs/frontend-design-foundation.md` and `.agents/skills/tjg-frontend-design-system/SKILL.md`.

## 12. Data Flow

Target data flow:

```text
Scheduled or manual import
  -> load official history
  -> validate columns, draw numbers, dates, and number ranges
  -> normalize game codes
  -> write lottery_draws / draw_numbers
  -> rebuild statistical features
  -> update cache
  -> check saved recommendations against new draws
  -> notify users when enabled
```

Validation requirements:

- Number ranges.
- Number counts.
- Duplicate numbers.
- Draw uniqueness.
- ROC/Gregorian date conversion.
- Missing draw detection.
- Source tracking.

Repo mapping:

- Current importer: `apps/api/src/tjg_api/domain/draw_history.py`
- Current fixture: `apps/api/src/tjg_api/fixtures/draw-history.json`
- Data import skill: `.agents/skills/tjg-data-import-pipeline/SKILL.md`

## 13. Security, Privacy, and Responsible Gaming

Baseline requirements:

- Data minimization and clear notice for member data.
- Password hashing with Argon2id or bcrypt.
- Rate limiting and login abuse prevention.
- HttpOnly / Secure / SameSite session cookies where applicable.
- Short-lived tokens and refresh token rotation when token auth is used.
- PII masking and no sensitive logs.
- Account and recommendation record deletion.
- RBAC and audit logs for admin flows.
- Source allowlist and validation for imported files.
- Encrypted backups and restore tests.
- Incident response SOP for personal data leakage.

Responsible gaming requirements:

- Age 18+ notice.
- Non-guarantee recommendation disclaimer.
- Budget reminder option.
- Self-check prompts for excessive spending, chasing losses, stress, or financial pressure.
- UI must not pressure users to generate more bets or chase losses.

Canonical compliance doc:

- `docs/05-compliance-and-responsible-gaming.md`

## 14. Model Evaluation

Evaluation must be long-term and comparative, not based on a single draw.

Required metrics candidates:

- Hit@K.
- Exact Match Rate.
- Prize Tier Hit Rate.
- Random Baseline Comparison.
- Brier Score.
- Log Loss.
- Coverage Score.
- Diversity Score.
- Stability.
- Backtest leakage check.

Product display must include a statement that historical backtesting does not represent future performance.

Repo mapping:

- ML/backtesting project skill: `.agents/skills/tjg-ml-backtesting/SKILL.md`
- Backtesting implementation: planned

## 15. Roadmap Alignment

The Notion plan maps to current `docs/01-roadmap.md`:

| Phase | Plan intent | Current status |
| --- | --- | --- |
| Phase 0 | Product and data validation | Partial |
| Phase 1 | Core query and charts | API partial, frontend planned |
| Phase 2 | Recommendation engine | First rule-based API slice done |
| Phase 3 | Member and security | Planned |
| Phase 4 | Backtesting and model versioning | Planned |
| Phase 5 | v1.0 launch | Planned |

## 16. MVP Acceptance Criteria

| Area | Acceptance condition | Current status |
| --- | --- | --- |
| Data | Historical data import accuracy at least 99.9%. | Planned; fixture importer exists |
| Query | Search by game, draw number, and date. | API partial |
| Charts | At least five statistical charts usable. | Planned; stats API partial |
| Recommendation | Each game can generate 1-10 combinations. | API partial |
| Explanation | Every recommendation has readable reasoning. | API partial |
| Member | Users can save and view recommendation records. | Planned |
| Result checking | System calculates main and special/second-area hits. | Planned |
| Backtesting | Random, hot-number, balanced, and AI composite strategies. | Planned |
| Security | Password hashing, rate limit, OWASP checks. | Planned/partial governance |
| Compliance | Privacy, terms, age notice, responsible gaming reminders. | Partial docs |
| UX | Mobile recommendation flow within three main steps. | Planned |

## 17. Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Overstating AI prediction ability | Legal and trust risk | Non-guarantee copy and model transparency. |
| Data source changes | Import failures | Validation, source tracking, manual fallback. |
| Excessive user betting | Brand and user-safety risk | Responsible gaming prompts and budget reminders. |
| Model overfitting | Weak recommendation quality | Walk-forward validation and random baseline comparison. |
| Personal data leakage | Legal and reputation risk | Data minimization, secure auth, no sensitive logs, incident SOP. |
| Scraper or source dependency breakage | Data outage | Prefer official downloadable data and reduce real-time dependency. |
| Mistaken for a ticket seller | Compliance risk | State no ticket sales, agency purchase, or redemption. |
| Data usage restrictions | Legal risk | Confirm official data terms before public launch. |

## 18. Gap Summary

Already represented in repo:

- Product positioning and non-goals.
- MVP/v1.0 scope.
- Game rules and combination counts.
- Architecture target.
- Initial data model.
- Initial API contract.
- Compliance and responsible gaming baseline.
- WBS and Epic backlog.
- First API vertical slices for games, draws, stats, and recommendations.

Still planned:

- Official source import policy and DB-backed import pipeline.
- Migrations and persistence.
- Recommendation save/list/check APIs.
- Auth, member boundary, RBAC, and admin flows.
- Frontend scaffold and product pages.
- Backtesting and model evaluation runtime.
- Responsible gaming pages and privacy/terms production copy.
- Monitoring, deployment, backups, and incident SOP.

Suggested next implementation sequence:

1. WBS-11.03 / WBS-04.05：recommendation result checking vertical slice.
2. WBS-11.01：recommendation record save boundary after auth decision.
3. WBS-03.02 / WBS-03.03：official data import format and DB-ready importer.
4. WBS-02.03：migration system and initial DB schema.
5. WBS-06.01 / WBS-06.04：first frontend route using existing API contracts.

## 19. Sources

- Notion source：Taiwan Jackpot Genius 開發計畫 v1.0，`https://app.notion.com/p/37dbaa9ca5ec80999164d12599604724`
- Prior local source：`docs/source/plan-v1.0.pdf`
- Fetched through Notion connector on 2026-06-13 Asia/Taipei.

External references cited by the Notion source include Taiwan Lottery official pages, Taiwan personal data law, NIST SP 800-22, and OWASP Top 10. Treat legal, official data-use, and security requirements as planning inputs that still require final review before public launch.
