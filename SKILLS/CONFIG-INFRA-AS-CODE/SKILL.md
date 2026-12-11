# CONFIG INFRA AS CODE

## Mission
Manage configuration and infrastructure as reviewed, versioned code. Separate secrets, validate schemas, use least privilege, plan state changes, test before apply, and make changes idempotent and reversible.

## Workflow
1. Confirm outcome, environment, versions, and constraints.
2. Inspect existing interfaces and operational assumptions.
3. Design a minimal testable change and state uncertainties.
4. Implement with explicit ownership, error paths, and observability.
5. Validate boundary, failure, and security-relevant scenarios.
6. Review compatibility, maintainability, documentation, and rollback.

## Guardrails
Do not invent runtime behavior or test results. Treat external inputs as untrusted. Protect secrets and existing user work. Require authorization for destructive or production-impacting actions.

## Delivery
Return usable code or a precise patch, integration instructions, checks actually performed, and anything still unverified.
