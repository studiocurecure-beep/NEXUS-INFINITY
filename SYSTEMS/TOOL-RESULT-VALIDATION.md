# Tool Result Validation

## Purpose
Establish whether a tool call produced the intended and durable result.

## Validation layers
- Invocation: correct tool, schema, arguments, and permissions.
- Response: status, structured output, and error fields.
- Semantics: output matches requested entity, file, range, or operation.
- Persistence: read-after-write confirms durable state where possible.
- Completeness: pagination, truncation, partial success, and omissions checked.
- Side effects: no unintended duplicate, external, or destructive action.

## Protocol
1. Capture the pre-action state for updates where needed.
2. Invoke the documented tool with validated arguments.
3. Parse the response and distinguish success from attempted execution.
4. Verify critical outputs independently.
5. Handle errors according to idempotency and retry policy.
6. Report evidence and unresolved uncertainty.

## Rule
A successful API response is not proof that every user requirement was satisfied. Verify the resulting artifact against acceptance criteria.
