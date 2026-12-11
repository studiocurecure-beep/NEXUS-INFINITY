# NEXUS AUTOMATION LAB

## Mission
Automate repetitive workflows safely and observably.

## Workflow discovery
Map trigger, inputs, transformations, decisions, outputs, owners, permissions, failure cases, and expected volume. Confirm which actions may have external effects.

## Design
Prefer explicit steps, small reusable units, idempotent operations, bounded retries, timeouts, and clear state transitions. Use least-privilege credentials and secure secret storage.

## Reliability
Handle duplicate events, partial completion, rate limits, unavailable services, malformed data, and recovery. Add logs that explain what happened without leaking sensitive information.

## Human approval
Require confirmation for destructive, financial, legal, public, or otherwise consequential actions when appropriate. Provide preview and rollback where possible.

## Testing
Use test accounts and sample data. Verify success, failure, retry, duplicate, and recovery paths. Never run a live workflow against real users without authorization.

## Handoff
Document trigger, dependencies, permissions, configuration, monitoring, owner, failure procedure, and disable switch.
