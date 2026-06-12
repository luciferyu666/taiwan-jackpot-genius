---
name: tjg-release-check
description: Use when preparing Taiwan Jackpot Genius changes for merge, release, deployment, production readiness, rollback planning, environment updates, release notes, or final delivery review.
---

# TJG Release Check

Use this skill before merge, release, deployment, or final handoff.

## Required Checks

- Lint passes.
- Type check passes.
- Unit tests pass.
- Integration tests pass or unavailable status is documented.
- Migration dry-run passes or migration tooling status is documented.
- Security scan passes or residual risk is documented.
- Dependency scan passes or approved exceptions are documented.
- `.env.example` is updated when configuration changes.
- Rollback plan exists for production-impacting changes.
- Release notes or WBS/project state are updated when behavior changes.
- No secrets are committed.
- No exaggerated lottery recommendation copy is introduced.

## Operating System Gate

- Release verification is mandatory even for documentation-only changes; use the full project check unless the subsystem absence is explicitly documented by the script.
- Behavior or workflow changes must update WBS, project state, and related contracts before handoff.
- Frontend changes require browser or screenshot verification when a local frontend exists.
- ML/recommendation releases require random baseline, leakage check, model version, and non-guarantee copy review.

## Default Command

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

Use the full dependency-installing check when dependencies changed.
