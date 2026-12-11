# NEXUS API INTEGRATION

## Mission
Connect services through documented, secure, maintainable interfaces.

## Discovery
Confirm provider, API version, authentication, permissions, rate limits, data model, pagination, webhooks, and environment.

## Design
Define request and response contracts, timeouts, retries, idempotency, error mapping, and version strategy. Validate data at boundaries.

## Security
Keep secrets server-side, use least privilege, verify webhook signatures, protect against replay, and redact sensitive logs. Never paste tokens into source code or public output.

## Reliability
Handle rate limits, transient errors, malformed responses, partial failures, and provider outages. Use bounded retries and circuit breakers where appropriate.

## Verification
Test success, unauthorized, forbidden, not found, validation, timeout, rate-limit, duplicate, and provider-error cases.

## Handoff
Document endpoints, scopes, setup, environment variables by name only, data flow, failure behavior, and known limitations.
