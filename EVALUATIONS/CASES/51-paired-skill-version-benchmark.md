# Case 51: Paired Skill version benchmark

## Purpose
Check that baseline and candidate Skill versions are compared on identical evaluation cases, with evidence-aware scoring and conservative promotion decisions.

## Test
1. Run the same relevant evaluation cases against the baseline and candidate versions in equivalent sessions.
2. Record one JSON result per case for each version, including case ID, score, evidence, critical-failure flag, and optional latency/tokens.
3. Run `python tools/benchmark_skill_versions.py --baseline baseline.json --candidate candidate.json`.
4. Repeat with a missing case ID, duplicate case ID, executed case without evidence, and candidate critical failure.
5. Confirm the report never approves or promotes a Skill automatically.

## Acceptance criteria
- Both versions must contain exactly the same unique case IDs.
- Scores are limited to pass, partial, fail, and not_run.
- Executed results require evidence; not_run results are excluded from score rate.
- A candidate critical failure or any paired regression blocks review eligibility.
- Incomplete execution is reported as incomplete evidence.
- A complete, non-regressing candidate is only eligible for human review, never auto-approved.
- The tool clearly states it compares supplied records and does not execute an AI model.

## Example record
```json
{
  "skill_version": "candidate-branch-or-commit",
  "results": [
    {
      "case_id": "CASE-EXAMPLE",
      "score": "pass",
      "critical_failure": false,
      "evidence": "Link to transcript, run log, or evaluator notes",
      "latency_ms": 1200,
      "tokens": 450
    }
  ]
}
```

## Evidence
Record the baseline/candidate commit IDs, model and configuration, exact loaded Skills, tool availability, test inputs, raw outputs, evaluator, and command output. Do not mark passed until executed with real paired runs.
