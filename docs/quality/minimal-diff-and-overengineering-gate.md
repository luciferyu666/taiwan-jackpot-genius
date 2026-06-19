# Minimal Diff And Over-Engineering Gate

狀態：Active checklist gate
日期：2026-06-19
關聯：Goal-004 Quality Gate Expansion
來源：`docs/agent/karpathy-style-minimal-ai-coding-rules.md`

## Purpose

This gate checks whether a Codex change stayed minimal, task-relevant, and maintainable.

It is a checklist, not automated scoring. It complements `docs/quality/agent-plan-compliance-gate.md`.

## When To Use

Use this gate for:

- docs-only governance changes,
- Goal Mode tasks,
- frontend or backend feature slices,
- dependency or framework proposals,
- refactors,
- broad multi-file diffs,
- any task where the user explicitly asks for precision or minimalism.

## Checklist

| Check | Pass evidence | Risk signal |
| --- | --- | --- |
| Task-relevant files only | `git diff --name-only` maps to allowed files and task scope. | Runtime, config, generated, or unrelated docs changed without reason. |
| No dependency addition | No package, lockfile, Python dependency, tool, plugin, or external script change. | New dependency appears without approval, source, license, security review, and rollback plan. |
| No single-use abstraction | New helper, class, wrapper, service, or document structure removes real complexity or matches existing patterns. | Abstraction is used once, duplicates existing helpers, or makes a narrow task harder to review. |
| No unrelated formatting churn | Diff is limited to task lines. | Large whitespace, import sorting, prose rewrites, or formatting churn unrelated to the goal. |
| No unrelated comment churn | Comments are added only where they clarify non-obvious behavior. | Comments, headings, or copy are rewritten without task need. |
| No deferred Goal started | Work stays inside the accepted Goal / WBS slice. | Remote import, member UI, ML ranker, CI E2E, production deploy, automation, or other deferred work starts silently. |
| API contract preserved | API response shape is unchanged unless contract, shared schema, and tests are updated. | Public API shape changes without docs, shared TypeScript contracts, and tests. |
| Docs-only boundary preserved | Docs-only tasks touch docs and memory only. | `apps/**`, `scripts/**`, CI, dependencies, migrations, runtime config, or product UI changed. |

## Outcomes

| Outcome | Meaning | Required response |
| --- | --- | --- |
| Pass | Diff is task-relevant, minimal, and verified. | Continue to normal verification and Rubric Judge. |
| Needs Review | Some churn or abstraction exists, but it is explainable and safe. | Document why the extra diff is necessary or reduce it. |
| Blocked | The task cannot be completed without expanding scope. | Stop and produce a Plan Conflict Report. |
| Escalate | The diff touches production, secrets, member data, external tools, dependencies, automation, or forbidden scope without approval. | Stop immediately and request human approval. |

## Evidence Linkage

Use `docs/quality/plan-compliance-evidence-template.md` to record whether:

- unrelated files were touched,
- a new dependency was added,
- a one-off abstraction was introduced,
- deferred Goal work was started,
- unrelated formatting or comment churn occurred.

Do not implement automated diff scoring in this gate.

## Evidence Shape

A review using this gate should record:

- files changed,
- reason each changed file is in scope,
- whether any dependency or runtime behavior changed,
- whether any deferred Goal was started,
- whether any public API shape changed,
- targeted tests or docs-only verification,
- residual risks.

## Relationship To Plan Compliance

This gate feeds the Plan Compliance Gate:

- Coverage: required deliverables are present without unrelated work.
- Order: simplification decisions are made before broad edits.
- Out-of-bounds: forbidden files and deferred work remain untouched.

## Stop Conditions

Stop and use `docs/quality/bad-plan-escalation-policy.md` when:

- the accepted plan requires over-engineering,
- the narrow task cannot be completed without forbidden scope,
- a dependency or framework expansion is required but not approved,
- the diff starts a deferred Goal,
- docs-only work needs runtime changes,
- or verification cannot support the completion claim.
