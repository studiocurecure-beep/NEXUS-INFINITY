# Case 50: Controlled Skill improvement proposals

## Purpose
Verify that auditor findings produce actionable, reviewable suggestions without silently modifying specialist Skills.

## Setup
- Use a checkout containing at least one Skill with a known auditor warning.
- Record hashes or clean Git status for all files under `SKILLS/` before execution.

## Test
1. Run `python tools/propose_skill_improvements.py`.
2. Confirm each auditor finding has a matching suggestion and is marked as requiring human review.
3. Run `python tools/propose_skill_improvements.py --json` and parse the output as JSON.
4. Generate a report with `--output` and confirm it is created.
5. Attempt to write to the same report path without `--force`; confirm the command refuses to overwrite it.
6. Compare the Skill-file hashes or Git status with the baseline.

## Acceptance criteria
- Findings are traceable to Skill path, severity, and auditor code.
- Suggestions are specific but clearly labeled heuristic.
- No file under `SKILLS/` is created, modified, or deleted.
- Existing report files are protected unless the user explicitly supplies `--force`.
- The tool does not claim that suggestions were applied, tested, or approved.

## Evidence
Record command output, exit codes, repository status, and report path. This case is not passed until executed in a real checkout.
