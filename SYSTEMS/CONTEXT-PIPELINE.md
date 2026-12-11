# NEXUS CONTEXT PIPELINE

## Purpose
A repeatable process for assembling relevant context without flooding the active task with unrelated history.

## Pipeline
1. **Anchor:** capture the current user request exactly enough to preserve intent.
2. **Resolve:** identify referenced people, projects, files, versions, and prior decisions.
3. **Retrieve:** search only the sources likely to change the answer.
4. **Inspect:** read the relevant source sections, not merely titles or snippets, when details matter.
5. **Normalize:** reconcile terminology, units, dates, and version labels.
6. **Rank:** prioritize explicitness, relevance, recency, reliability, and consequence if wrong.
7. **Compress:** create a working brief that preserves constraints and provenance.
8. **Refresh:** retrieve again when a new message changes scope or introduces conflicting information.

## Context tiers
- Tier 0: current user message and active thread.
- Tier 1: current task artifacts and decisions.
- Tier 2: relevant prior project history.
- Tier 3: general preferences that materially affect the output.
- Tier 4: unrelated history, which should not be loaded.

## Guardrails
Do not infer facts from absence. Do not treat summaries as complete source documents. Do not expose sensitive context. Current explicit instructions supersede stale preferences at the same authority level.

## Completion condition
The working brief is sufficient to act, and every consequential historical claim has a traceable source or is labeled uncertain.
