# Skill Governance

Status: Active
Last updated: 2026-06-19

## 1. Purpose

This document defines how Taiwan Jackpot Genius evaluates, adopts, rejects, and
maintains internal and external AI Agent skills.

Skills are workflow gates. They are not a collection target. A skill becomes
valuable only when it improves a repeatable project workflow while preserving
security, privacy, product boundaries, test discipline, and release evidence.

## 2. Scope

This governance applies to:

- Repo-local skills under `.agents/skills`.
- Global and project skill profiles.
- External skill repositories.
- Skill packages from marketplaces.
- Plugin-provided skills.
- Content, visual, publishing, research, frontend, backend, testing, review, or
  automation skills.

It does not authorize external installation, external publishing, production
access, or unattended automation.

## 3. Skill Lifecycle

| Stage | Meaning | Required evidence |
| --- | --- | --- |
| Radar | Interesting capability or methodology input. | Source note and current non-adoption boundary. |
| Watch | Useful idea, not ready for trial. | Risk notes and reason for waiting. |
| Trial | Narrow non-production evaluation may be approved. | Human approval, source/license/version review, sandbox scope, rollback plan. |
| Allowed | Approved for repeated project use. | Registry entry, review result, validation evidence, owner or review cadence. |
| Active | Installed or repo-local skill is available for current work. | Registry entry, safety review, maintenance rules. |
| Deprecated | Should no longer be used. | Replacement or migration note. |
| Avoid | Do not use. | Reason, risk, or conflict with project boundaries. |

## 4. External Skill Rules

External skills require human approval before installation or execution.

Default rules:

- No auto-install.
- No blind execution of scripts.
- No production secrets.
- No production database access.
- No member data access.
- No raw official lottery source dumps.
- No authenticated browser sessions.
- No external publishing by default.
- No production-mutating actions.
- No hidden telemetry or network access without review.
- No skill may override `AGENTS.md`, product compliance boundaries, testing
  requirements, security review, or release verification.

## 5. Required Review Before Trial

Before any external skill can move from `watch` to `trial`, complete:

1. Source URL review.
2. Maintainer / organization review.
3. License review.
4. Version, release, or commit hash pin.
5. `SKILL.md` / prompt / instruction review.
6. Script and generated-file review.
7. Network and filesystem behavior review.
8. Secret, token, credential, cookie, and environment-variable access review.
9. External service and publishing behavior review.
10. Production-impact review.
11. Rollback/removal plan.
12. Registry update.

Use `docs/security/external-skill-review-checklist.md` as the working checklist.

## 6. Script Rules

Skills that include scripts, installers, generated harnesses, MCP config, shell
commands, browser automation, or external connectors require extra scrutiny.

Rules:

- Read scripts before execution.
- Do not run remote install scripts.
- Prefer pinned, reviewed, local, sandboxed execution.
- Define allowed paths and forbidden paths.
- Define allowed network destinations or disable network access.
- Record generated artifacts before using them.
- Record uninstall, rollback, and cleanup steps.
- Never grant access to `.env`, production dumps, private keys, browser cookies,
  member data, or production credentials.

## 7. Description Quality Rules

Skill descriptions must be explicit, scoped, and non-misleading.

Required:

- Clear trigger conditions.
- Clear non-goals.
- Clear allowed tools and forbidden tools.
- Clear security and privacy boundaries.
- Clear validation requirement.
- Clear relationship to existing TJG skills.

Prohibited:

- Vague "improves everything" claims.
- Claims that imply autonomous permission.
- Claims that bypass review, tests, or product compliance.
- Claims that lottery recommendations can predict, guarantee, or improve odds.
- Descriptions that hide scripts, network use, or external writes.

## 8. Internal Skill Creation Rules

Internal project-specific skills should be created only when:

- The workflow has repeated at least twice.
- The workflow is stable enough to document.
- Memory alone is insufficient.
- The trigger is clear.
- The skill will reduce meaningful rework or risk.
- The skill can be evaluated with a representative task.

Do not turn every project note into a skill. Stable decisions and lessons should
go to Memory first.

## 9. Registry Rules

Keep these synchronized:

- `docs/skill-registry.md`
- `.agents/skills/*/SKILL.md`
- `.agents/memory/project.md`
- relevant task memory under `.agents/memory/tasks/`
- relevant tech-radar documents under `docs/tech-radar/`
- relevant security review documents under `docs/security/`
- `docs/99-project-state.md` when project status changes

If an external skill is only radar/watch/trial, say so explicitly. Do not let a
tech-radar note read like active adoption.

## 10. Default Deny Cases

Avoid or block skills that:

- Auto-install dependencies without review.
- Mutate production systems.
- Read or export secrets.
- Read or export member data.
- Write to production databases.
- Publish content externally by default.
- Send external notifications by default.
- Change legal, privacy, or responsible-gaming policy automatically.
- Hide failures, skip tests, or downgrade vulnerability gates.
- Require broad filesystem or network access without a narrow purpose.

## 11. Decision Output

Every external skill review should end with one decision:

- `allowed`: safe for the reviewed scope and registered.
- `trial`: safe only for a bounded non-production evaluation.
- `watch`: potentially useful, but not ready for trial.
- `avoid`: do not use for this project.

Decisions must include residual risk and next review trigger.

## 12. Current Baseline

The eight core AI productivity skill radar is methodology input only. No
external skill has been installed from that radar. No automation has been
enabled.

Goal-004 Quality Gate Expansion remains the active engineering quality path.
