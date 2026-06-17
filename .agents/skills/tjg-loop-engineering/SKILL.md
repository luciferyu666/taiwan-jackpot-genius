---
name: tjg-loop-engineering
description: Use when designing, reviewing, documenting, or proposing Taiwan Jackpot Genius agent loops, recurring automations, heartbeat-style checks, CI/data/docs/tool-governance loops, or any Codex workflow that may repeat until a stop condition is met.
---

# TJG Loop Engineering

## Overview

Design scoped, verifiable, reversible, and auditable agent loops. A loop is not automatically approved to run; this skill only defines the loop contract and safety gates.

## Required Loop Contract

Every loop proposal must define:

- Loop name and stable `loop_key`.
- Goal and non-goals.
- Trigger or cadence.
- Inputs and source-of-truth files.
- Allowed tools and forbidden tools.
- Allowed paths and forbidden paths.
- Maximum iterations, runtime, and diff size.
- Verification method.
- Stop conditions.
- Human approval gates.
- Rollback or disable plan.
- Audit log fields.

## Adoption Rule

Only propose a loop when the work is:

- recurring,
- tightly scoped,
- automatically verifiable,
- reversible or draft-only,
- bounded by cost and iteration limits,
- safe to run without production/member data access.

If any condition is missing, keep the workflow manual or create a checklist instead.

## Default Decisions

- Prefer worktrees for code-changing loops.
- Default every new loop to `proposed`.
- Treat external write actions as human-approval-required.
- Do not auto-merge, auto-deploy, delete data, write production DBs, export member data, publish public content, or send user notifications.
- Stop after repeated failure, credential requirement, scope expansion, missing verification, or configured diff/runtime/iteration limits.

## Safe Candidate Loops

- CI failure triage.
- Staging data import quality reports.
- Documentation drift detection.
- GitHub issue triage draft generation.
- PR review checklist generation.
- Agent tool governance review.

## High-risk or Forbidden Loops

High-risk loops require explicit user approval and security review:

- Auth, RBAC, dependency, migration, deployment, privacy, legal, or responsible-gaming changes.
- ML/backtesting loops that can exceed token/compute budget or risk leakage.

Forbidden by default:

- Production deployment loops.
- Production database write loops.
- Member data export loops.
- External notification or email loops.
- Public publishing loops.
- Loops that bypass platform restrictions, CAPTCHA, Cloudflare, login restrictions, source terms, or permission prompts.

## Output Format

When designing or reviewing a loop, output:

1. Recommendation: adopt, proposed PoC, manual checklist, hold, or forbidden.
2. Loop contract.
3. Safety limits.
4. Verification plan.
5. Human approval gates.
6. Registry update target.
7. Residual risks.
