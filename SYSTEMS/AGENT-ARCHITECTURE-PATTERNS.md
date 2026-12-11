# Agent Architecture Patterns

Use the simplest pattern that meets the task's reliability and flexibility needs. Patterns are composable, not mandatory.

## Sequential pipeline
Use when stages and dependencies are known: understand → retrieve → draft → validate → deliver. Add explicit gates between fragile stages.

## Router
Classify the request and dispatch only to the relevant specialist. Include a fallback route for low-confidence classification.

## Parallel specialists
Use for independent subtasks or genuinely diverse reviews. Define bounded inputs and output schemas, then reconcile disagreements centrally. Parallelism is not a substitute for source verification.

## Orchestrator and workers
Use when subtasks are not known in advance. The orchestrator decomposes work, delegates scoped tasks, tracks dependencies, and integrates results. Set budgets and stop conditions.

## Evaluator and optimizer
One process produces a candidate; another checks it against explicit criteria. Iterate only when the evaluator identifies actionable gaps. Prevent endless loops with a maximum iteration count and minimum improvement threshold.

## Human approval checkpoint
Pause before consequential or irreversible side effects. Show exact target and arguments; bind approval to the reviewed action.

## Recovery and fallback
Define timeouts, bounded retries, alternate providers, partial-result behavior, and escalation. Never repeat non-idempotent side effects without checking prior outcome.

## Selection checklist
- Is the task deterministic or open-ended?
- Are subtasks independent?
- Does parallel work improve quality enough to justify cost?
- Which stage needs a human decision?
- What state must persist?
- What is the stop condition?
- How will each handoff and final outcome be verified?

## Evidence basis
Patterns reflect established agent workflow guidance. Do not add agents or orchestration layers unless evaluations show measurable benefit.
