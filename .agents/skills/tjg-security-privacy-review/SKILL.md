---
name: tjg-security-privacy-review
description: Use when reviewing Taiwan Jackpot Genius authentication, authorization, RBAC, member data, admin flows, third-party skills, external APIs, data export, privacy, secrets, abuse risk, or Agent supply-chain risk.
---

# TJG Security Privacy Review

Use this skill for security, privacy, permission, and Agent supply-chain review.

## Trigger Areas

- Login or session changes.
- Member profile or recommendation history.
- Admin or data-reviewer workflows.
- Third-party skills, plugins, external APIs, or scripts.
- Data export, deletion, or retention.
- Production deployment and secrets.

## Required Checks

- Authentication.
- Authorization and RBAC.
- PII collection, masking, retention, and deletion.
- Rate limiting and abuse controls.
- CSRF, XSS, SQL injection, and unsafe redirects.
- Secret leakage in code, logs, docs, and fixtures.
- Agent excessive agency.
- Skill supply-chain risk, especially executable scripts.

## Operating System Gate

- Member recommendation records must have a clear user boundary before persistence is introduced.
- Admin, data-reviewer, export, notification, and delete flows must define authorization and audit expectations.
- Third-party skills, plugins, scripts, external APIs, and data sources require source, purpose, license/terms, execution scope, and safety review before adoption.
- Do not allow security-sensitive work to complete with only prose review when executable tests or scans are available.

## Baselines

- OWASP Web Top 10.
- OWASP LLM Top 10.
- Project compliance and responsible gaming boundaries.
