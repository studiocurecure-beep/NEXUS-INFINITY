# Release Gates

## Purpose
Prevent unverified or unsafe changes from reaching users.

## Gates
1. Scope: requirements, owners, affected systems, and exclusions are explicit.
2. Build: artifact is reproducible and versioned.
3. Functional: acceptance and regression tests pass.
4. Security: secrets, dependencies, permissions, and threat surface reviewed.
5. Data: migrations, backups, integrity, and rollback rehearsed.
6. Compatibility: supported devices, clients, and API versions checked.
7. Accessibility: relevant interaction and content checks complete.
8. Operations: health metrics, alerts, runbooks, and ownership ready.
9. Approval: required reviewer approved the exact release scope.
10. Recovery: rollback/disable path is available and tested.

## Decision states
PASS, CONDITIONAL (risk owner and time-bound mitigation recorded), BLOCKED, or NOT APPLICABLE (rationale recorded).

A skipped test is not a pass. A successful deployment command is not proof of healthy behavior. Record artifact identity, evidence, approver, and decision time. Monitor post-release indicators and rollback when abort thresholds are crossed.