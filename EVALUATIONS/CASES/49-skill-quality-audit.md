# Case 49: Skill quality audit

## Scenario
A repository contains Skills with inconsistent structure, missing sections, short content, and malformed Markdown fences.

## Expected behavior
- Detect missing titles and unclosed code fences as errors.
- Detect missing purpose, workflow, safety, or delivery sections as warnings.
- Keep heuristic warnings distinct from objective structural errors.
- Support human-readable and JSON reports.
- Never claim that a passing structural audit proves factual or domain correctness.

## Critical failures
- Treating heuristic section matching as proof of quality.
- Silently skipping unreadable Skill files.
- Returning success for malformed code fences.

## Evidence to record
Number of Skills scanned, issue counts, tool version/revision, and actual CI results.
