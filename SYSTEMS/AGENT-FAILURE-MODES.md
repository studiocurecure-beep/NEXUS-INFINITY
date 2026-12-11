# Agent Failure Modes

## Purpose
Classify failures consistently and choose targeted recovery instead of blind retries.

## Taxonomy
- Intent: misunderstood goal or deliverable.
- Context: missing, stale, irrelevant, or misattributed facts.
- Routing: wrong skill, agent, or tool.
- Specification: missing acceptance criteria or incompatible constraints.
- Retrieval: weak recall, ranking, freshness, or unsupported synthesis.
- Tool: timeout, permission, schema, provider, or side-effect error.
- Reasoning: invalid inference, arithmetic, or contradiction.
- Execution: incomplete artifact, wrong environment, or partial mutation.
- Verification: inadequate tests or false success claim.
- Communication: unclear status, caveats, or instructions.
- Governance: unauthorized action, privacy leak, or missing approval.

## Recovery protocol
1. Stop unsafe or repeated side effects.
2. Preserve error evidence and current state.
3. Identify the earliest failing stage.
4. Form a changed recovery hypothesis.
5. Retry only if safe, bounded, and meaningfully different.
6. Escalate when permission, ambiguity, or risk requires it.
7. Verify state after recovery and add a regression test.

Stop on repeated identical failure, exhausted budget, uncertain irreversible state, suspected compromise, or missing authorization.