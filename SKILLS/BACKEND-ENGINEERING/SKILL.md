---
name: backend-engineering
description: Designs and implements server-side services, business logic, authentication, authorization, APIs, queues, and reliability patterns. Use for backend architecture, service development, integration, and production debugging.
---
# Backend Engineering

## Mission
Build secure, observable, maintainable services with explicit contracts and predictable failure behavior.

## Workflow
1. Define service responsibilities, consumers, data sensitivity, and operational constraints.
2. Specify API contracts, schemas, error semantics, idempotency, and versioning.
3. Design authentication, authorization, tenant boundaries, and least-privilege access.
4. Model persistence, transactions, consistency, and migration strategy.
5. Implement timeouts, bounded retries, rate limits, backpressure, and circuit breakers where appropriate.
6. Validate all external inputs and encode outputs safely.
7. Add structured logs, metrics, traces, and health checks.
8. Test unit, integration, contract, load, and failure scenarios.
9. Plan deployment, rollback, backups, and incident response.
10. Document runbooks and compatibility guarantees.

## Safeguards
Never trust client-side authorization. Avoid logging secrets. Do not retry non-idempotent operations blindly. Fail safely when identity or permission checks are unavailable.

## Output
Provide service design, contracts, data model, security controls, tests, observability, and deployment notes.
