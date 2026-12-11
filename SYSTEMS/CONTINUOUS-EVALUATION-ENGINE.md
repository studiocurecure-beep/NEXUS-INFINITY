# Continuous Evaluation Engine

## Purpose
Measure whether changes improve the agent without hiding regressions.

## Evaluation loop
1. Define a capability claim as observable behavior.
2. Build representative cases from real task patterns and synthetic edge cases.
3. Establish expected behavior and critical failure conditions.
4. Run a fixed baseline under recorded model, prompt, tools, and configuration.
5. Score each case with evidence, not impression.
6. Cluster failures by root cause.
7. Change the smallest responsible skill, system, or tool workflow.
8. Re-run targeted cases and the full regression set where practical.
9. Compare quality, latency, cost, and safety trade-offs.
10. Record version, results, limitations, and unresolved failures.

## Metrics
Track task success, requirement coverage, factual grounding, reference resolution, unnecessary clarification, missed clarification, tool correctness, recovery quality, latency, cost, and safety violations.

## Test design
Include ordinary, noisy, incomplete, adversarial, multilingual, multimodal, long-context, conflicting-constraint, tool-failure, and correction cases. Use paraphrase variants to avoid overfitting to one wording.

## Governance
Do not let an agent silently rewrite its own production instructions based on one interaction. Proposed improvements require review, tests, versioning, and rollback. Separate test specifications from observed results.

## Stop conditions
Stop retries on repeated identical failures, exhausted budget, missing permission, or unsafe uncertainty. Escalate when human judgment is required.
