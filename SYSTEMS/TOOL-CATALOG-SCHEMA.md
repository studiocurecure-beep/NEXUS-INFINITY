# Tool Catalog Schema

## Purpose
Maintain an accurate inventory of callable tools and their operational boundaries.

## Required manifest fields
- tool_id, name, provider, version
- description and intended use
- input_schema and output_schema
- authentication method (never store secrets in the manifest)
- permissions/scopes and data classes accessed
- side_effect_level: read, reversible_write, consequential_write
- idempotency behavior and retry policy
- rate limits, timeout, and cost profile
- availability/health and last_verified_at
- error taxonomy and recovery guidance
- approval requirement and audit fields

## Invocation protocol
1. Discover the exact current tool and schema.
2. Check permission and user intent.
3. Validate arguments before invocation.
4. Minimize data passed to the tool.
5. Require approval for consequential side effects.
6. Execute with bounded timeout/retries.
7. Validate returned structure and side effects.
8. Record outcome without storing credentials or unnecessary payloads.

## Drift management
Recheck schemas after errors or version changes. Mark stale tools unavailable rather than guessing. Keep examples separate from authoritative schemas.

## Quality checks
Schema validity, least privilege, version freshness, side-effect classification, auditability, and failure behavior.