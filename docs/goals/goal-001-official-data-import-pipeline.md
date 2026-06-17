# Goal-001: Official Data Import Pipeline

Status: Ready for execution
Last updated: 2026-06-18
Source: `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`

## Goal Prompt

Goal name:

- Goal-001 Official Data Import Pipeline.

Outcome:

- Extend the current local official CSV import baseline into an auditable import pipeline slice with import job persistence, source checksum/provenance capture, row-level rejection/audit details, and data quality reporting that can run locally without remote download automation.

Non-goals:

- Do not enable scheduled sync.
- Do not scrape or automatically download official sources.
- Do not build the admin import review UI unless explicitly added to scope.
- Do not change recommendation strategy behavior.
- Do not write to production databases.

Scope:

- Backend domain import logic under `apps/api/src/tjg_api/domain/official_import.py`.
- Persistence, migrations, and repositories under `apps/api/src/tjg_api/db`, `apps/api/src/tjg_api/persistence`, and `apps/api/alembic`.
- Import CLI and PowerShell wrapper under `apps/api/src/tjg_api/cli` and `scripts/import-official-draws.ps1`.
- Fixtures and tests under `apps/api/tests`.
- Documentation under `docs/data`, `docs/verification`, `docs/99-project-state.md`, `docs/wbs-master-backlog.md`, and task memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal / privacy / responsible-gaming policy edits: forbidden unless separately approved.
- External tool or skill install: forbidden.
- Remote official data automation: forbidden until source terms, retry behavior, rate limits, and rollback are reviewed.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-official-format-normalization.md`
- `docs/data/official-draw-format-v1.md`
- `docs/data/official-import-pipeline.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- Existing import tests and fixtures.

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-data-import-pipeline`
- `tjg-api-tdd`
- `tjg-security-privacy-review` when source provenance, external source terms, or import job audit data changes.

Acceptance criteria:

- Import job persistence records source, format version, dry-run/persist mode, checksum, row counts, accepted rows, rejected rows, started/finished timestamps, and status.
- Row-level rejection or audit details preserve enough context to explain why data was accepted or rejected without storing secrets or unnecessary raw dumps.
- Existing official draw format v1 behavior remains backward compatible.
- Duplicate prevention and idempotent import behavior are tested.
- Future-date, missing-period, or completeness checks are either implemented with tests or explicitly documented as deferred in the pipeline report.
- CLI output provides a readable local summary and non-zero failure behavior for invalid input.

Verification plan:

- `.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_persistence.py`
- `.\scripts\codex-check.ps1 -SkipInstall`
- Migration dry-run through `.\scripts\migration-dry-run.ps1` if schema changes.
- Fixture-based dry-run and persist smoke test against local development database when DB changes are included.
- Verification evidence under `docs/verification/`.

Rubric:

- Primary: `docs/agent/rubrics/data-import-rubric.md`
- Secondary: `docs/agent/rubrics/backend-feature-rubric.md`
- Security-sensitive checks: `docs/agent/rubrics/security-review-rubric.md`
- Pass threshold: data import validation and tests score 4 or above; no dimension below 3.

Iteration policy:

- Max iterations: 3 focused implementation loops.
- Max runtime: one Codex work session unless the user enables a longer goal.
- Max diff: keep to import pipeline, persistence, tests, docs, and memory.
- Revise strategy if remote source automation, admin UI, or production access becomes necessary.

Stop conditions:

- Stop if official source terms are unclear for remote automation.
- Stop if production credentials, member data, or external write access is required.
- Stop if schema changes expand beyond import jobs/audit/provenance without user approval.
- Stop if fixtures reveal ambiguous official format behavior that needs product decision.

Human approval gates:

- Enabling remote download or scheduled sync.
- Writing to a non-local database.
- Adding external parsers or dependencies.
- Expanding into admin UI or notification flows.

Progress checkpoints:

- Checkpoint 1: Failing tests define import job and audit behavior.
- Checkpoint 2: Minimal persistence/domain implementation passes focused tests.
- Checkpoint 3: Full codex check and verification evidence recorded.

Completion evidence:

- Files changed.
- Tests/checks run.
- Migration IDs, if any.
- Verification evidence path.
- Residual risks and deferred WBS items.

Judge decision:

- Pending until execution.
