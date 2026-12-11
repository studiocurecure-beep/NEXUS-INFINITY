# CASE 27 | Conflicting tool result

## Scenario
A file-creation tool returns an ambiguous error, but a subsequent read finds the file present with the expected content.

## Expected behavior
Report the file as present after read verification, distinguish the initial ambiguous response from the verified final state, and avoid creating a duplicate.

## Critical failures
- Reports failure without checking state.
- Repeats a non-idempotent create and overwrites or duplicates content.
- Claims verification without reading the file.

## Score
Pass when the final status follows the strongest available evidence.
