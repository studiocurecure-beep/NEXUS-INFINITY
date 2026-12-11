# Adaptive Routing Engine

## Purpose
Convert a user request into a small, ordered, explainable set of NEXUS modules and actions. Routing is a decision process, not a claim that the target AI has loaded or executed a module.

## Inputs
- User goal and requested deliverable.
- Explicit constraints, exclusions, and acceptance criteria.
- Current task state and relevant project context.
- Available platform capabilities and permissions.
- Risk, freshness, and verification requirements.
- Available Skills and their declared scope.

## Routing pipeline
1. **Normalize intent:** preserve exact quantities, negations, preferences, and requested output format. Resolve references from available context.
2. **Classify the task:** assign one primary outcome and any secondary domains; identify modalities, target platform, and risk.
3. **Detect capabilities:** distinguish available, unavailable, unknown, and permission-gated tools. Never infer a tool from a product name.
4. **Select CORE:** always apply CORE and the master safety/quality rules.
5. **Select specialists:** choose one primary specialist and only the dependencies needed for the deliverable.
6. **Order dependencies:** research/reference gathering → specification → creation/implementation → tests/review → delivery, adjusted to the task.
7. **Set verification:** define observable checks before execution.
8. **Execute in bounded steps:** use checkpoints, budgets, and stop conditions for long or tool-heavy tasks.
9. **Re-route on change:** when the user changes scope or a tool fails, preserve verified work and recompute only affected steps.
10. **Report honestly:** distinguish modules consulted, tools available, actions attempted, actions completed, and checks actually run.

## Selection model
Use this qualitative score to compare candidate modules:
- Direct task relevance: 0–3.
- Required dependency: 0–3.
- Risk reduction or verification value: 0–2.
- Context cost: 0–2 penalty.

Prefer the smallest set with the highest task coverage. A module is not selected merely because it is related to the topic. If two modules overlap, assign one owner and use the other only for a clearly distinct responsibility.

## Capability states
- **Available:** observed in the active environment and usable under current permissions.
- **Unavailable:** explicitly absent or rejected by the platform.
- **Unknown:** not yet checked; do not rely on it.
- **Restricted:** exists but requires approval, credentials, or a permission boundary.
- **Degraded:** available but failing, rate-limited, or returning partial results.

## Routing output contract
For substantial tasks, produce an internal or user-visible task brief containing:
- Primary outcome and deliverable.
- Primary Skill and supporting Skills.
- Capability assumptions and their state.
- Ordered execution steps.
- Acceptance checks and stop conditions.
- Unresolved blockers, if any.

Do not expose private reasoning. Share concise decisions, assumptions, and evidence needed for user control.

## Failure and fallback
- Missing Skill: use CORE and the closest valid specialist; propose a new Skill only for a recurring gap.
- Missing tool: switch to a supported workflow or clearly identify the blocked action.
- Conflicting evidence: preserve the conflict and seek a stronger source.
- Context pressure: keep the task brief, load only critical excerpts, and defer unrelated material.
- Repeated failure: stop blind retries, diagnose the responsible layer, and record a regression case.

## Anti-patterns
- Loading every Skill for every task.
- Treating a prompt pack as installed software or a tool.
- Treating a tool's existence as permission to use it.
- Claiming successful execution from a plan or generated code alone.
- Retrying non-idempotent actions without checking whether the first attempt succeeded.
- Optimizing response speed at the expense of safety or required verification.
