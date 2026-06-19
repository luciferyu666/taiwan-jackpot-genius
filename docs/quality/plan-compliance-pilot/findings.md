# Plan Compliance Evidence Pilot Findings

Status: Active findings
Date: 2026-06-19
Related Goal: Goal-004 Slice 4

## Summary

The Plan Compliance Evidence Template was practical to apply to three recent
slices:

- Goal-003 Slice 9
- Goal-004 Slice 1
- Goal-004 Slice 3

The template is useful for Rubric Judge because it forces the review to separate
scope, execution order, validation, impact, bad-plan status, and residual risks.
It should remain manual for now.

## Findings

| Category | Finding |
| --- | --- |
| Pass | All three pilot slices had enough documented evidence to remain accepted with residual risks. |
| Template Useful | The Impact and Plan Compliance sections quickly exposed whether runtime/API/migration/dependency/automation scope changed. |
| Evidence Missing | Worktree status is not consistently recorded in older slice evidence. Slice 3 had final clean-worktree evidence; Slice 9 and Slice 1 did not consistently record it in the slice evidence itself. |
| Repeated Residual Risk | Existing moderate Next/PostCSS advisory, CI E2E deferral, default E2E gate deferral, frontend unit/component test absence, and full WCAG audit deferral repeat across slices. |
| Template Too Heavy | No field should be removed yet, but the template is too heavy for tiny one-file fixes. Keep it for non-trivial Goal / Slice work. |
| Future Automation Candidate | `git diff --name-only`, forbidden path checks, and required section presence could be automated later. |

## Reclassification Decision

No selected slice should be reclassified as `Needs Review` based on this pilot.

Rationale:

- documented strategy briefs exist;
- documented validation exists;
- forbidden-scope boundaries are recorded;
- residual risks are explicit;
- no hidden runtime, production, external-tool, or automation impact was found.

## Template Adjustments

No immediate template change is required.

Recommended future refinement:

- add a short hint that worktree status may be `not documented` for older
  retrospective evidence;
- consider a compact form for low-risk one-file changes;
- keep the full form for Goal Mode, release-sensitive, security-sensitive,
  governance-changing, frontend, backend, API, data, and ML slices.

## Automation Position

Automated scoring should remain deferred.

Possible future automation should be limited to evidence completeness checks,
such as:

- required heading presence;
- forbidden path diff scan;
- dependency-file diff scan;
- validation command field presence;
- residual-risk field presence.

Automation must not decide `Pass` without human/Rubric Judge review.
