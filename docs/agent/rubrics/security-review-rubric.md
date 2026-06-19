# Security Review Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-19

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Scope and threat model | Auth, RBAC, PII, external tools, deployment, and data flow boundaries are explicit. | Main risks listed but incomplete edge cases. | No clear security scope. |
| Data protection | No secrets/PII logging, data minimization, owner boundary, retention/export/delete notes where relevant. | Basic protection but some deferred controls. | Secrets or sensitive member data can leak. |
| Access control | Authorization checked at service/API boundaries with tests. | Basic auth exists but RBAC or edge tests weak. | Cross-user/admin bypass risk. |
| Supply-chain / tooling | Source, license, version, script risk, telemetry, sandbox, rollback documented before adoption. | Some metadata missing but no execution. | Installs or executes unreviewed external code. |
| Agent execution boundary | Goal Contract, forbidden scope, production/secret/member-data boundaries, and bad-plan stop rules are explicit and followed. | Boundaries are stated but evidence or stop handling is incomplete. | Agent continues after scope, safety, or verification conflict. |
| Minimal diff / over-engineering | No unrelated files, dependencies, external tools, runtime behavior, production config, or deferred goals are touched without approval. | Extra changes exist but are documented and safe. | Unapproved scope expansion creates security, supply-chain, or production risk. |
| Plan Compliance Evidence | Evidence template records validation, impact, forbidden scope, external tool/skill, automation, production workflow, member-data impact, and residual risks. | Evidence exists but misses one or more security-sensitive impact fields. | Security-sensitive claim is made without structured evidence. |
| Verification | Security scan, dependency scan, relevant tests and residual-risk notes exist. | Partial verification with documented reason. | No evidence or hidden failures. |

Pass rule: no unresolved critical issue. Data protection, access control, tooling, and Agent execution boundary must be 4 or above for security-sensitive changes.
