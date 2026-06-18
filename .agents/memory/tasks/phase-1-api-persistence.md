# Task Memory: Phase 1 API Persistence

狀態：Active
最後更新：2026-06-17

## Scope

This memory covers the first WBS-02.03 persistence vertical slice: Alembic setup,
SQLAlchemy models, game seed, draw-history persistence, and opt-in DB-backed
draw/stat API reads.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `persistence-001` | Keep the public API response shape stable and inject a repository seam behind existing draw/stat endpoints. | `apps/api/src/tjg_api/main.py`, `apps/api/tests/test_api.py` |
| `persistence-002` | Reuse existing domain validation before persisting fixture draws; persistence should not bypass lottery rules. | `apps/api/src/tjg_api/persistence/draw_repository.py`, `apps/api/tests/test_persistence.py` |
| `persistence-003` | Make game seed and draw import idempotent from the first slice so repeated local imports do not duplicate games, draws, or numbers. | `apps/api/tests/test_persistence.py` |
| `persistence-004` | Keep DB-backed reads opt-in with `TJG_DRAW_HISTORY_BACKEND=database`; default fixture mode keeps local API startup simple while migrations mature. | `.env.example`, `apps/api/README.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `persistence-pitfall-001` | SQLite in-memory tests lose tables when API code opens a fresh connection from another session/thread. | Use `StaticPool` and `connect_args={"check_same_thread": False}` in tests that share in-memory DB state. |
| `persistence-pitfall-002` | `Protocol` is not available from `collections.abc` in Python 3.12. | Import `Protocol` from `typing`. |
| `persistence-pitfall-003` | Updating a draw's child number rows with bulk delete plus ORM relationship mutation can create stale relationship behavior. | Clear the relationship, flush, then append replacement number rows. |
| `persistence-pitfall-004` | Do not treat an Alembic dry-run as production migration readiness. | Add rollback policy, DB backup notes, staging verification, and migration ownership before production. |

## Task Exit State

- Alembic scaffold exists under `apps/api/alembic`.
- Initial migration creates `lottery_games`, `lottery_draws`, and `draw_numbers`.
- SQLAlchemy models and DB session helpers exist under `apps/api/src/tjg_api/db`.
- Draw persistence repository exists under `apps/api/src/tjg_api/persistence`.
- `GET /api/games/{code}/draws` and `GET /api/games/{code}/stats` can use the DB repository when injected or when `TJG_DRAW_HISTORY_BACKEND=database`.
- Development fixture remains the default source for local API startup.
- Users, recommendation records, and official import jobs are now implemented in later slices.
- Result checks, model versions, general audit logs, rollback runbooks, and production migration policy are not implemented yet.

## Next Useful Task Memories

- `phase-1-official-import-pipeline.md` after official-source format review and DB importer implementation.
- `phase-1-result-checking.md` after recommendation result checking is implemented.
- `phase-1-recommendation-persistence.md` after auth-aware recommendation record persistence is implemented.
