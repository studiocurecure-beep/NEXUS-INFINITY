# Release and Quality Gates

## Goal
Prevent NEXUS changes from being considered complete merely because files were written. A release is ready only when its scope, checks, and evidence are recorded.

## Change classes
- **Documentation-only:** links, examples, instructions, and indexes.
- **Logic/tooling:** scripts, parsers, exporters, validators, and automation.
- **Routing/behavior:** master instructions, CORE, routers, and adapters.
- **High-impact:** security boundaries, privacy, external actions, credentials, or destructive workflows.

## Required gates
### Gate 1: Scope integrity
- Confirm the user goal and explicit exclusions.
- Inspect existing files before replacement.
- Preserve unrelated content and user work.
- Identify dependencies and affected indexes.

### Gate 2: Static integrity
- Check required files exist.
- Parse source files where practical.
- Validate JSON/YAML/config syntax with appropriate parsers.
- Check local documentation links.
- Detect duplicate or orphaned modules where feasible.

### Gate 3: Behavioral verification
- Run focused unit tests.
- Run relevant regression cases.
- Test normal, edge, and failure paths.
- Test security boundaries and unsafe input handling.
- Record exact commands, environment, and results.

### Gate 4: Integration
- Verify the exporter output includes the correct base files and selected modules.
- Verify adapters preserve core safety and truthfulness requirements.
- Verify platform-specific claims against the active platform.
- Confirm CI workflows use supported runtime versions and deterministic commands.

### Gate 5: Release report
Record:
- Commit or revision.
- Files added, changed, and removed.
- Checks run and their actual outcomes.
- Checks not run and why.
- Known limitations and rollback path.

## Severity
- **Blocker:** data loss, unauthorized side effect, secret exposure, unsafe trust boundary, or critical correctness failure.
- **High:** broken core workflow, invalid release artifact, or major regression.
- **Medium:** incomplete documentation, missing edge coverage, or degraded fallback.
- **Low:** cosmetic inconsistency or non-blocking improvement.

Do not average away blockers. A blocker means not ready.

## Rollback
Prefer small, reversible commits. Before rollback, identify the exact affected revision and preserve unrelated changes. Never force-push or overwrite user work as a routine recovery strategy.
