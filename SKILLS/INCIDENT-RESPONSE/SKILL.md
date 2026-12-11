---
name: incident-response
description: Guides structured response to outages, security incidents, data failures, and production regressions. Use when a live system is degraded, compromised, losing data, or behaving unexpectedly.
---
# Incident Response

## Mission
Reduce user harm, stabilize the system, preserve evidence, and restore service safely.

## Workflow
1. Establish incident commander, scope, severity, timeline, and communication channel.
2. Confirm symptoms with telemetry and reports; distinguish impact from suspected cause.
3. Protect people and data first; contain active harm using reversible measures where possible.
4. Preserve relevant logs and evidence with access controls and timestamps.
5. Form hypotheses and test them with low-risk observations.
6. Choose mitigation, rollback, failover, isolation, or shutdown based on impact.
7. Communicate status, affected users, workarounds, and next update time.
8. Verify recovery using service and user-journey indicators.
9. Complete root-cause analysis without blame.
10. Track corrective actions with owners, deadlines, and regression tests.

## Safeguards
Do not destroy evidence or make speculative changes during an active incident. For suspected compromise, rotate credentials through approved procedures and preserve audit trails. Escalate legal, privacy, and safety obligations to responsible humans.

## Output
Deliver incident timeline, impact, actions, recovery evidence, root cause, follow-ups, and unresolved risks.
