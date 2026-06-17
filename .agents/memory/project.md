# Taiwan Jackpot Genius Project Memory

狀態：Active
最後更新：2026-06-17

## Purpose

This file stores project-level memory for Taiwan Jackpot Genius. It should help future Codex sessions avoid re-deriving stable decisions and avoid repeating known mistakes.

## Active Memories

| id | scope | status | source | memory | evidence | do_not_generalize |
| --- | --- | --- | --- | --- | --- | --- |
| `tjg-product-boundary-001` | project | active | PRD, AGENTS, user instructions | Taiwan Jackpot Genius must not sell tickets, buy tickets for users, redeem prizes, guarantee winnings, promise investment return, claim precise prediction, or imply Taiwan Lottery affiliation. | `AGENTS.md`, `docs/prd.md`, `docs/05-compliance-and-responsible-gaming.md` | Do not apply lottery-specific compliance wording to non-lottery projects without review. |
| `tjg-architecture-001` | project | active | WBS-00.04 | MVP architecture is a monorepo with `apps/web`, `apps/api`, `packages/shared`, `packages/config`, `ml`, `data`, `infra`, `docs`, `scripts`, and `tests`. | `README.md`, `docs/monorepo-architecture.md` | Do not force monorepo on unrelated projects. |
| `tjg-wbs-numbering-001` | project | active | WBS numbering review | `docs/wbs-master-backlog.md` is the canonical Master WBS source. Master `WBS-02` means Database & Persistence, Master `WBS-04` means Backend Core API, and early `docs/10-wbs.md` Backend API `WBS-02.x` entries are legacy execution IDs only. | `docs/wbs-numbering-policy.md`, `docs/wbs-master-backlog.md`, `docs/10-wbs.md` | Do not reuse legacy Backend API `WBS-02.x` for new issues, milestones, Notion tasks, or Codex handoffs. |
| `tjg-backend-001` | project | active | API vertical slices | FastAPI backend currently has game rules, draw history, draw stats, deterministic rule-based recommendation endpoints, MVP auth/current-user endpoints, authenticated recommendation record save/list, and an opt-in DB-backed draw-history/stat repository. Fixture-backed mode remains the default. | `docs/10-wbs.md`, `docs/99-project-state.md`, API tests | Do not assume official-source import, result checking, production auth hardening, frontend member pages, or production data sync exists yet. |
| `tjg-persistence-001` | project | active | WBS-02.03 / WBS-07 / WBS-11 | Initial persistence uses SQLAlchemy 2.x and Alembic for `lottery_games`, `lottery_draws`, `draw_numbers`, `users`, and `recommendations`. Game seeding and draw fixture persistence are idempotent, and `TJG_DRAW_HISTORY_BACKEND=database` switches read APIs to the DB repository. | `apps/api/alembic`, `apps/api/src/tjg_api/db`, `apps/api/src/tjg_api/persistence`, `apps/api/tests/test_persistence.py`, `apps/api/tests/test_auth_recommendations.py` | Do not extend this to official import jobs, result checks, model versions, audit logs, account deletion/export, or production migration policy without a new tested WBS slice. |
| `tjg-auth-001` | project | active | WBS-07 / WBS-08 / WBS-11 | MVP auth uses PBKDF2-HMAC password hashes, HMAC signed expiring bearer tokens, role values, age/terms registration gates, own-user `/api/me`, and own recommendation record list/save. | `apps/api/src/tjg_api/domain/auth.py`, `apps/api/src/tjg_api/persistence/member_repository.py`, `apps/api/tests/test_auth_recommendations.py`, `docs/security/auth-rbac-recommendation-records-review.md` | Do not treat this as production-ready auth; OAuth/SSO, email verification, refresh/logout revocation, password reset, rate limiting, deletion/export, consent history, and frontend member UX remain future work. |
| `tjg-frontend-001` | project | active | WBS-06.01 / WBS-06.08 | `apps/web` is a Next.js 16 / React 19 / TypeScript / Tailwind CSS scaffold with App Router, home dashboard, API client helper, loading/error states, required non-guarantee disclaimer copy, and an MVP member recommendation records page at `/dashboard/recommendations`. | `apps/web`, `README.md`, `docs/10-wbs.md`, `apps/web/app/dashboard/recommendations` | Do not assume game detail, history, analytics, admin pages, production auth hardening, or frontend E2E tests are implemented yet. |
| `tjg-checks-001` | project | active | WBS-00.05 / WBS-14 / WBS-16 | Required verification command is `.\scripts\codex-check.ps1 -SkipInstall` for repeat checks after dependencies are installed. Current backend baseline has at least 56 Python tests after auth/member persistence, frontend lint runs for `apps/web`, and release-quality evidence must include commit hash, CI/local status, commands, runtime versions, dependency hashes, coverage summary, and residual risk. | `scripts/codex-check.ps1`, `scripts/verification-evidence.ps1`, `docs/verification/README.md`, `docs/99-project-state.md` | Do not assume frontend E2E tests exist yet, and do not claim release readiness from a bare tests-passed summary. |
| `tjg-state-snapshot-001` | project | active | 2026-06-17 project-state snapshot | Use the dated project-state snapshot as the cross-tool handoff checkpoint for current commit, completed/active WBS, deferred work, test/security status, Agent governance, loop status, next tasks, and known risks. | `docs/project-state/2026-06-17-progress-and-governance.md`, `docs/99-project-state.md` | Do not treat the dated snapshot as automatically current after major WBS progress, CI connection, security posture change, or Agent tooling status change. |
| `tjg-agent-governance-001` | project | active | WBS-00.06 to WBS-00.28 | Agent productivity should improve through governed memory, project-specific workflow gates, verified skills, and safe loop governance, not by accumulating generic skills or unattended automation. | `docs/agent/memory-layer.md`, `docs/tjg-agent-operating-system.md` | Do not promote external tools, skills, or loops without registry/security review. |
| `tjg-tooling-001` | project | active | Tool priority docs | CodeGraph is A-level priority trial, Headroom is A-level priority PoC candidate, CLI-Anything is B-level sandbox candidate, Managed Dreaming / external memory store is Hold, and OpenHuman is personal-assess only. | `docs/agent-tool-adoption-priority.md`, `docs/tech-radar/2026-week115-agent-infra.md` | Candidate or Hold status is not authorization to install or run tools. |
| `tjg-memory-001` | project | active | 2026-06-15 memory upgrade | Memory Layer is now Layer 1 in the Codex Agent architecture. Skills, tools, agents, and projects come after memory retrieval. | `docs/agent/memory-layer.md`, `.agents/memory/README.md` | Global memory must not be committed into this repo. |
| `tjg-loop-engineering-001` | project | active | WBS-00.27 / WBS-00.28 / ADR-Agent-001 | Loop Engineering is adopted as governance-first Agent orchestration methodology; `ADR-Agent-001` is Accepted, all initial loops remain proposed, and no unattended runner is active. | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md` | Do not infer permission to run auto-fix, auto-merge, auto-deploy, production DB write, external notification, or public publishing loops. |
| `tjg-loop-status-001` | project | active | formal adoption conclusion | Loop status vocabulary is `proposed`, `approved-for-poc`, `active`, `paused`, `disabled`, and `rejected`; avoid older `poc` / `blocked` wording for loop registry transitions. | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-registry.md` | Do not apply this status vocabulary to unrelated skill registry status fields. |
| `tjg-strata-001` | project | active | WBS-00.31 / ADR-Agent-003 | StraTA is adopted only as Strategy-First Agent methodology: use Strategy Brief before non-trivial work, Strategy Revision Gate when evidence changes, and Strategy Self-Review after execution. | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, `.agents/skills/tjg-strategy-planner/SKILL.md`, `.agents/skills/tjg-strategy-self-review/SKILL.md` | Do not use StraTA as lottery prediction, full RL training, runtime dependency, unattended strategy optimizer, or evidence for improved winning odds. |

## Retrieval Notes

- Read this file before selecting skills for broad planning, architecture, tooling, or release tasks.
- Use `docs/project-state/2026-06-17-progress-and-governance.md` for the latest dated cross-tool project state checkpoint until a newer snapshot exists.
- Use `docs/agent/strategy-first-agent-pattern.md` and the strategy skills for non-trivial work before selecting tools or editing files.
- Use `docs/99-project-state.md` for current state if this memory seems stale.
- Use `docs/wbs-master-backlog.md` and `docs/wbs-numbering-policy.md` for WBS numbering; use `docs/10-wbs.md` only for execution history.
- Use Git log and tests for verified implementation state.

## Review Triggers

- After completing a major WBS item.
- After adding a new external Agent tool candidate.
- After promoting any loop from `proposed` to `approved-for-poc` or `active`.
- After changing Strategy Brief, Strategy Self-Review, or Strategy Revision Gate rules.
- After implementing frontend scaffold or data-driven member frontend pages.
- After introducing DB persistence, auth, member data, or ML backtesting runtime.
- After changing product boundary or compliance wording.
