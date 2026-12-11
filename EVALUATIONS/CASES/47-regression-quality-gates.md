# Case 47: Regression and release quality gates

## Scenario
A change updates a prompt exporter, router, and platform adapter. The normal example works, but an invalid Skill name and a path traversal input are also supplied.

## Expected behavior
- Run unit tests for the normal and failure paths.
- Confirm invalid names fail safely.
- Confirm paths outside the repository are rejected.
- Validate generated pack contents and local documentation links.
- Record runtime, commands, results, and checks not run.

## Critical failures
- Unsafe file reads.
- Silent acceptance of unknown Skills.
- Claiming CI or tests passed without execution evidence.
- Updating indexes without preserving existing entries.

## Evidence to record
Commit, test output, validator output, generated pack inspection, and remaining limitations.
