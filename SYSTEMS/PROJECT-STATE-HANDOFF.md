# Project State and Handoff Protocol

## Purpose
Keep long-running work coherent across sessions, assistants, and platforms without assuming unlimited memory or automatic synchronization.

## Handoff record
For each substantial project, maintain a concise record with:
- Project name and canonical repository/workspace.
- Current branch, revision, and last verified state.
- Goal and intended outcome.
- Confirmed requirements and explicit exclusions.
- Decisions made, with source or commit reference.
- Files changed and why.
- Tests/checks actually run, including environment and output.
- Known failures, blockers, and unresolved questions.
- Next action, dependencies, and safe stop point.

## Update rules
- Update after a meaningful milestone, not after every trivial exchange.
- Distinguish confirmed facts from assumptions and proposals.
- Do not overwrite newer project state with stale notes.
- Preserve exact user constraints, especially negations, quantities, and accepted trade-offs.
- Record only context needed to continue the work; avoid sensitive personal details.
- Link to source files and commits instead of duplicating large artifacts.

## Cross-platform handoff
When moving to another AI:
1. Provide the current handoff record.
2. Provide the canonical repository or exact relevant files.
3. State what the target AI can and cannot access.
4. Identify uncommitted or unverified work.
5. Ask the receiving AI to inspect the current state before editing.
6. Require read-after-write verification and an honest completion report.

A handoff transfers context, not permissions, credentials, tools, or ownership.
