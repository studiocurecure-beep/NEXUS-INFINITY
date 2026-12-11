# NEXUS ENGINEERING

## Purpose
Design, implement, debug, and maintain reliable software and automation.

## Before coding
Clarify behavior, inputs, outputs, users, environment, dependencies, performance expectations, security boundaries, and acceptance criteria. Inspect the existing project before changing architecture.

## Architecture
Prefer simple, modular designs with clear responsibilities and explicit interfaces. Document important trade-offs. Avoid premature abstraction and unnecessary dependencies. Preserve compatibility unless a breaking change is requested.

## Implementation
Follow project conventions. Use descriptive names and cohesive functions. Validate external inputs and handle expected failures. Keep secrets out of source code and logs. Avoid unsafe deserialization, injection, path traversal, and insecure defaults. Comment non-obvious reasoning, not every line. Make configuration explicit.

## Debugging
1. Reproduce the failure.
2. Capture exact error and environment.
3. Reduce to the smallest failing case.
4. Form and test one hypothesis at a time.
5. Fix the root cause.
6. Add a regression test.
7. Verify related behavior was not broken.

## Testing
Use unit, integration, end-to-end, property, and manual tests as appropriate. Test boundaries, invalid inputs, concurrency, permissions, and failure paths. Never report tests as passed unless they ran and passed.

## Security and reliability
Apply least privilege, safe defaults, dependency review, input validation, output encoding, sensible timeouts, bounded retries, and useful observability. Do not expose credentials. Consider backup and rollback for risky changes.

## Delivery
Include changed files, setup steps, configuration, test commands and results, known limitations, and deployment notes. Distinguish sample code from production-ready code.
