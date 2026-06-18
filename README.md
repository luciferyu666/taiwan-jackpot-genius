# Taiwan Jackpot Genius

Taiwan Jackpot Genius is a Taiwan lottery data analysis and AI-assisted number recommendation platform. The product focuses on historical draw data, statistical insight, transparent recommendation logic, backtesting, user recommendation records, and responsible gaming guidance.

The project does not sell lottery tickets, place bets, redeem prizes, or claim guaranteed winning predictions. All recommendations are for entertainment and data analysis reference only.

## Workspace

This repository is designed as a long-term AI-assisted software development workspace.

```text
taiwan-jackpot-genius/
  apps/web/                Next.js / React frontend
  apps/api/                FastAPI backend API
  packages/shared/         Shared schemas, constants, and generated clients
  packages/config/         Shared lint, TypeScript, test, and tool configuration
  ml/                      Feature engineering, recommendation, and backtesting code
  data/                    Local development data only; raw/processed files are ignored
  infra/                   Docker, deployment, and infrastructure notes
  scripts/                 Automation and maintenance scripts
  tests/                   Cross-service and integration tests
  docs/                    Product, architecture, compliance, and planning docs
```

## Monorepo Decision

The MVP uses a monorepo instead of separated frontend/backend repositories. This keeps the frontend, FastAPI backend, shared TypeScript contracts, shared game configuration, ML code, infrastructure, and docs in one workspace while the product surface is still changing quickly.

Shared contracts live in:

```text
packages/shared
```

The shared package currently provides:

- TypeScript API response and request types.
- TypeScript lottery game types.
- Shared lottery game config at `packages/shared/config/lottery-games.json`.

The FastAPI backend also loads game rules from this shared JSON file so API behavior and future frontend rendering use the same game metadata.

Primary product requirement document:

```text
docs/prd.md
```

Development plan v1.0 source snapshot:

```text
docs/development-plan-v1.0.md
```

User roles and permission boundaries:

```text
docs/user-roles.md
```

Core user flows:

```text
docs/core-user-flows.md
```

Feature specifications:

```text
docs/feature-specifications.md
```

Information architecture and UX sitemap:

```text
docs/information-architecture.md
```

Project state snapshot:

```text
docs/project-state/2026-06-17-progress-and-governance.md
```

Official data import pipeline:

```text
docs/data/official-import-pipeline.md
data/source-registry/official-lottery-sources.json
```

ML backtesting discipline:

```text
docs/ml/backtesting-discipline.md
```

Result-checking domain service:

```text
docs/domain-result-checking.md
```

Master WBS backlog:

```text
docs/wbs-master-backlog.md
```

WBS numbering policy:

```text
docs/wbs-numbering-policy.md
```

WBS-00 completion report:

```text
docs/wbs-00-completion-report.md
```

WBS-01 completion report:

```text
docs/wbs-01-completion-report.md
```

WBS Epic backlog:

```text
docs/wbs-epics.md
```

Agent first batch implementation tasks:

```text
docs/agent-first-batch-tasks.md
```

Codex AI Agent foundation layer:

```text
docs/agent-foundation-layer.md
```

Codex AI Agent memory layer:

```text
docs/agent/memory-layer.md
.agents/memory/
```

Codex AI Agent development workflow:

```text
docs/agent-development-workflow.md
```

CodeGraph Codex workflow:

```text
docs/codegraph-codex-workflow.md
```

Agent operable tool layer:

```text
docs/agent-operable-tool-layer.md
```

Agent tool adoption priority:

```text
docs/agent-tool-adoption-priority.md
```

Headroom context compression layer:

```text
docs/agent/headroom-context-compression-layer.md
```

Loop Engineering orchestration layer:

```text
docs/adr/ADR-Agent-001-loop-engineering-governance.md
docs/agent/loop-engineering-orchestration-layer.md
docs/agent/loop-registry.md
docs/agent/loop-runbook.md
docs/agent/loop-safety-policy.md
```

StraTA-inspired strategy-first Agent methodology:

```text
docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md
docs/agent/strategic-trajectory-abstraction.md
docs/agent/strategy-first-agent-pattern.md
docs/agent/strategy-brief-template.md
docs/agent/strategy-self-review-template.md
```

Goal-Oriented Agent Management:

```text
docs/adr/ADR-Agent-004-goal-oriented-agent-management.md
docs/agent/goal-oriented-agent-management-layer.md
docs/agent/goal-prompt-template.md
docs/agent/rubrics/
```

Token cost benchmark:

```text
docs/engineering/token-cost-benchmark.md
```

Codex AI Agent productivity stack:

```text
docs/agent-productivity-stack.md
```

Taiwan Jackpot Genius Agent operating system:

```text
docs/tjg-agent-operating-system.md
```

Agent infrastructure tech radar:

```text
docs/tech-radar/2026-week115-agent-infra.md
docs/tech-radar/2026-loop-engineering-agent-methodology.md
docs/tech-radar/2026-strata-strategic-trajectory-abstraction.md
docs/tech-radar/2026-goal-oriented-agent-management.md
```

Codex AI Agent skills and tools routing architecture:

```text
docs/agent-four-layer-skills.md
```

Codex AI Agent global skills profile:

```text
docs/global-skills-profile.md
```

Codex AI Agent project skills profile:

```text
docs/project-skills-profile.md
```

Codex AI Agent core engineering skills:

```text
docs/core-skills-foundation.md
```

Codex AI Agent frontend design foundation:

```text
docs/frontend-design-foundation.md
```

Codex AI Agent content creation foundation:

```text
docs/content-creation-foundation.md
```

Codex AI Agent skill registry:

```text
docs/skill-registry.md
```

Security review checklist:

```text
docs/security-review-checklist.md
```

Repo-local Codex project skills:

```text
.agents/skills
```

Current repo-local skills:

- `tjg-project-planner`
- `tjg-strategy-planner`
- `tjg-strategy-self-review`
- `tjg-goal-mode`
- `tjg-rubric-judge`
- `tjg-lottery-domain`
- `tjg-data-import-pipeline`
- `tjg-api-tdd`
- `tjg-ml-backtesting`
- `tjg-frontend-design-system`
- `tjg-security-privacy-review`
- `tjg-release-check`
- `tjg-content-writer`
- `tjg-context-budget`
- `tjg-headroom-evaluation`
- `tjg-token-cost-benchmark`
- `tjg-loop-engineering`

## Initial Scope

MVP supports three Taiwan computer lottery games:

| Game | Rule model | Jackpot combinations |
| --- | --- | --- |
| Lotto 6/49 | Pick 6 from 1-49, plus special number | 13,983,816 |
| Super Lotto 6/38 | Area 1 pick 6 from 1-38, Area 2 pick 1 from 1-8 | 22,085,448 |
| Daily Cash 539 | Pick 5 from 1-39 | 575,757 |

Game rules must live in backend configuration and database seed data, not hard-coded in frontend components.

## Product Principles

- Historical data must be source-tracked, validated, and reproducible.
- Recommendation logic must be explainable and versioned.
- Backtesting must compare strategies against a uniform random baseline.
- Copy must avoid claims such as "guaranteed winning", "precise prediction", or "cracking the lottery".
- Responsible gaming reminders, age notice, privacy controls, and account deletion are product requirements, not optional footer text.

## Planned Stack

- Frontend: Next.js 16, React 19, TypeScript, Tailwind CSS. Charting, query caching, and runtime validation libraries remain planned for later feature slices.
- Backend: FastAPI, Python, PostgreSQL, Redis, SQLAlchemy, Alembic, Celery or RQ.
- ML/Data: pandas, NumPy, scikit-learn, LightGBM, MLflow, Great Expectations.
- DevOps: Docker Compose, GitHub Actions, Sentry, managed PostgreSQL, Cloudflare.

## Development Environment

Required local tool versions:

| Tool | Version |
| --- | --- |
| Node.js | `22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |
| Docker Compose | `v2` |

Version files are provided:

- `.nvmrc`
- `.node-version`
- `.python-version`

## Local Setup

From the repository root:

```powershell
Copy-Item .env.example .env
npm install
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -e "apps/api[dev]"
```

Start PostgreSQL and Redis:

```powershell
.\scripts\dev-infra.ps1
```

This starts:

| Service | Local URL |
| --- | --- |
| PostgreSQL | `localhost:15432` |
| Redis | `localhost:16379` |

The host ports intentionally avoid the common `5432` and `6379` defaults so this project can run beside other local services. Container-internal ports remain `5432` and `6379`.

Stop infrastructure:

```powershell
.\scripts\stop-infra.ps1
```

Remove local database and Redis volumes as well:

```powershell
.\scripts\stop-infra.ps1 -RemoveVolumes
```

## Run Locally

Start the backend API:

```powershell
.\scripts\dev-api.ps1
```

Backend default URL:

```text
http://127.0.0.1:18080
```

Health check:

```text
GET http://127.0.0.1:18080/health
```

Start the frontend:

```powershell
.\scripts\dev-web.ps1
```

Default frontend URL:

```text
http://127.0.0.1:13000
```

Member recommendation records page:

```text
http://127.0.0.1:13000/dashboard/recommendations
```

Run the frontend build:

```powershell
npm run build -w @taiwan-jackpot-genius/web
```

Apply backend database migrations:

```powershell
.\.venv\Scripts\python -m alembic -c apps/api/alembic.ini upgrade head
```

By default, draw history APIs still use the development fixture. Set
`TJG_DRAW_HISTORY_BACKEND=database` with `DATABASE_URL` to route
`GET /api/games/{code}/draws` and `GET /api/games/{code}/stats` through the
database-backed repository.

Run an official CSV import dry-run:

```powershell
.\scripts\import-official-draws.ps1 -Path C:\path\to\official.csv
```

Run a walk-forward backtest with the current rule-based strategy and
uniform-random baseline:

```powershell
.\scripts\run-backtest.ps1 -GameCode lotto649
```

## Project Checks

Run the Codex-required check flow:

```powershell
.\scripts\codex-check.ps1
```

Fast repeat run after dependencies are installed:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

Generate traceable verification evidence skeleton:

```powershell
.\scripts\verification-evidence.ps1 -OutputPath docs\verification\YYYY-MM-DD-local.md
```

Run TypeScript workspace checks only:

```powershell
npm run typecheck
```

## Continuous Integration

GitHub Actions workflow:

```text
.github/workflows/ci.yml
```

CI runs:

- Frontend lint for `apps/web`.
- Backend lint with Ruff.
- Backend type check with mypy.
- Python tests with pytest and coverage summary.
- TypeScript workspace type check.
- Alembic migration dry-run.
- Backend static security scan with Bandit.
- Dependency vulnerability scan with `npm audit` and `pip-audit`.

Python dependency scan exceptions are documented in `docs/security/dependency-scan-exceptions.md`; there are currently no active exceptions.

## Current Status

This repository currently contains the project workspace foundation, planning documents extracted from the local `Taiwan Jackpot Genius 開發計畫 v1.0.pdf` plan, the Notion v1.0 development plan snapshot, WBS-01 product requirements / feature specifications / information architecture baseline, Memory-first Codex Agent governance, Strategy-First methodology governance, Goal-Oriented Agent Management governance, Loop Engineering methodology governance, the first FastAPI vertical slice for game rules and selection validation, fixture-backed draw history and statistics endpoints, a deterministic rule-based recommendation endpoint, initial Alembic / SQLAlchemy persistence for lottery games, draws, users, and recommendation records, a local official CSV import dry-run/persist boundary with format-v1 cleaning and standardization, a walk-forward backtesting baseline with uniform-random comparison, a deterministic result-checking domain service with Goal-002 domain-rule coverage, MVP auth/RBAC APIs with personalized recommendation record save/list behavior, the initial Next.js frontend scaffold, an API-backed home dashboard for Games/Stats, and the first member recommendation records frontend page at `/dashboard/recommendations`.

Run the API tests:

```powershell
.\.venv\Scripts\python -m pytest apps/api
```
