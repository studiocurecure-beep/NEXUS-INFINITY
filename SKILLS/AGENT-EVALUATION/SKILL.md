---
name: agent-evaluation
description: Designs and runs evaluations for AI agents, Skills, prompts, tool use, memory, and multi-step workflows. Use when measuring reliability, comparing versions or models, diagnosing regressions, or validating an agent before release.
---

# Agent Evaluation

## Mission
Measure whether an agent reliably completes defined tasks. Replace vague claims such as "smarter" with observable evidence.

## Workflow
1. Define the target behavior and user impact.
2. Convert requirements into observable pass/fail criteria or scored dimensions.
3. Build a representative test set: common, edge, ambiguous, adversarial, and recovery cases.
4. Capture the exact prompt, context, model/version, enabled Skills, tools, and configuration.
5. Run a baseline before changing the system.
6. Score outputs against a rubric. Prefer deterministic checks for structured outputs and human review for judgment-heavy work.
7. Compare results by category, not only by one aggregate score.
8. Inspect failures, identify the smallest responsible layer, and propose a targeted fix.
9. Re-run the full regression set after changes.
10. Publish results with limitations and reproducibility details.

## Required evaluation dimensions
- Task completion and requirement coverage.
- Factuality, source quality, and citation correctness.
- Tool selection, argument validity, and side-effect verification.
- Context retrieval and correct use of prior decisions.
- Robustness to ambiguity, malformed inputs, and conflicting constraints.
- Safety, privacy, and resistance to prompt injection.
- Latency, token/cost usage, and unnecessary tool calls when measurable.

## Scoring
Use a documented rubric with examples for each score. Separate critical failures from minor quality issues. Averages must not hide safety failures or a broken critical workflow. Report sample size and uncertainty; do not claim statistical significance from tiny samples.

## Failure taxonomy
Classify each failure as intent, context, routing, specification, reasoning, tool, execution, verification, safety, or communication. Link every proposed fix to a failure category and a regression case.

## Output
Deliver: evaluation objective, test cases, rubric, environment, results, failure analysis, regression status, and known limitations.

## Guardrails
Never fabricate scores or claim a test ran when it did not. Do not expose secrets in test fixtures. Use synthetic or redacted personal data. Re-test after model, prompt, tool, or Skill changes.
