# Plan Compliance Evidence Adoption Pilot

Status: Active pilot
Date: 2026-06-19
Related Goal: Goal-004 Slice 4

## Purpose

This pilot applies `docs/quality/plan-compliance-evidence-template.md` to recent
completed slices. The goal is to check whether the template is practical,
complete, and useful for Rubric Judge review without becoming excessive
process overhead.

## Selected Slices

| Slice | Reason selected | Pilot evidence |
| --- | --- | --- |
| Goal-003 Slice 9 | Frontend route metadata, sitemap, robots, accessibility smoke, and Playwright evidence. | `goal-003-slice-9.md` |
| Goal-004 Slice 1 | Local opt-in Playwright / E2E quality-gate readiness with follow-up revalidation evidence. | `goal-004-slice-1.md` |
| Goal-004 Slice 3 | Docs-only governance slice that created the evidence template and Rubric Judge integration. | `goal-004-slice-3.md` |

## How The Template Is Applied

Each pilot file follows the structure of
`docs/quality/plan-compliance-evidence-template.md` and records only evidence
already present in verification docs, project state, memory, or Git history.

If evidence is missing, the pilot records the gap instead of inventing it.

## How To Interpret Findings

- `Pass`: documented evidence supports the completion claim.
- `Needs Review`: evidence exists but one or more required fields are missing or
  unclear.
- `Evidence Missing`: required evidence was not found in existing records.
- `Template Too Heavy`: a field adds overhead without improving review quality.
- `Template Useful`: a field helps future Rubric Judge review.
- `Future Automation Candidate`: a repeated manual check could later be
  automated after more evidence.

## Boundaries

This pilot is not automated scoring. It is not a CI gate. It does not change
`codex-check`, default local gates, product runtime, frontend UI, backend API,
migrations, dependencies, automation, production workflow, external tools, or
external skills.
