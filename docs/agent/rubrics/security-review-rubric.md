# Security Review Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-17

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Scope and threat model | Auth, RBAC, PII, external tools, deployment, and data flow boundaries are explicit. | Main risks listed but incomplete edge cases. | No clear security scope. |
| Data protection | No secrets/PII logging, data minimization, owner boundary, retention/export/delete notes where relevant. | Basic protection but some deferred controls. | Secrets or sensitive member data can leak. |
| Access control | Authorization checked at service/API boundaries with tests. | Basic auth exists but RBAC or edge tests weak. | Cross-user/admin bypass risk. |
| Supply-chain / tooling | Source, license, version, script risk, telemetry, sandbox, rollback documented before adoption. | Some metadata missing but no execution. | Installs or executes unreviewed external code. |
| Verification | Security scan, dependency scan, relevant tests and residual-risk notes exist. | Partial verification with documented reason. | No evidence or hidden failures. |

Pass rule: no unresolved critical issue. Data protection, access control, and tooling must be 4 or above for security-sensitive changes.

