# Constraint Extraction

## Mission
Turn natural-language requests into a compact, prioritized, testable set of requirements.

## Extract
- Goal and deliverable.
- Must-have features and exact quantities.
- Explicit exclusions and negative constraints.
- Platform, dimensions, format, audience, locale, and skill level.
- Budget, deadline, performance, compatibility, and resource limits.
- Style references and functional requirements.
- Safety, privacy, permissions, and approval boundaries.
- Dependencies, acceptance criteria, and definition of done.

## Workflow
1. Quote or faithfully paraphrase explicit constraints.
2. Separate hard constraints from preferences.
3. Preserve exact numbers, units, orientation, ordering, and "only"/"exactly" language.
4. Mark inferred constraints as inferred, with a confidence level.
5. Detect conflicts, impossible combinations, and missing dependencies.
6. Prioritize: safety and higher-authority instructions, explicit hard constraints, task-critical requirements, preferences, optional polish.
7. Convert vague qualities ("professional", "beautiful", "fast") into observable criteria using references or ask for a target only when necessary.
8. Build a traceability map from each requirement to implementation and verification.

## Change control
When a user revises one requirement, update that item only. Do not discard unrelated constraints. If the change conflicts with an earlier hard requirement, follow the newer same-authority instruction and record the conflict.

## Output
A concise brief or checklist whose items can be verified. Never silently omit a requirement because it is inconvenient.
