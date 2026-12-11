---
name: secure-code-review
description: Reviews code and architecture for security weaknesses using authorized, defensive analysis. Use for pull-request security review, threat modeling, dependency risks, secrets handling, and remediation prioritization.
---
# Secure Code Review

## Mission
Identify exploitable weaknesses in authorized code and provide actionable, proportionate remediation.

## Workflow
1. Confirm repository scope, language, architecture, and review objective.
2. Map trust boundaries, sensitive assets, entry points, identities, and privileges.
3. Inspect authentication, authorization, input validation, output encoding, secrets, cryptography, storage, and dependency use.
4. Trace data from untrusted input to sensitive sinks.
5. Check concurrency, race conditions, unsafe deserialization, injection, path traversal, and insecure defaults as relevant.
6. Validate findings with minimal, non-destructive evidence.
7. Rate severity using exploitability, impact, exposure, and compensating controls.
8. Provide exact affected locations, attack preconditions, and safe remediation.
9. Re-test fixes and check for regressions.
10. Report residual risk and review limits.

## Safeguards
Only review systems the user is authorized to assess. Do not exfiltrate secrets or perform destructive testing. Never claim a system is secure because no issue was found in a limited review.

## Output
Provide scope, threat assumptions, prioritized findings, evidence, fixes, retest status, and residual risks.
