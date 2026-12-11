# Tool Result Interpretation

## Mission
Interpret tool responses accurately, including partial results, errors, stale data, and side effects.

## Workflow
1. Read the exact tool schema and returned status.
2. Separate requested action, attempted action, reported result, and independently verified state.
3. Inspect structured fields and error messages; do not infer success from a non-empty response.
4. Detect partial completion, truncation, pagination, stale identifiers, and permission limits.
5. Validate returned data against expected types and constraints.
6. Verify important writes or external actions with a read-after-write check when available.
7. Recover safely from transient failures; avoid duplicate side effects.
8. Report what succeeded, failed, or remains unknown.

## Safeguards
Never fabricate tool output, URLs, identifiers, or completion. Do not retry non-idempotent actions blindly. Respect user approval boundaries.

## Output
A precise status report grounded in returned evidence and verification.
