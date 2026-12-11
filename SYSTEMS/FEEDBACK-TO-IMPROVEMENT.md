# Feedback to Improvement

## Purpose
Convert user corrections into reliable fixes rather than cosmetic repetition.

## Feedback categories
- Intent reconstruction error.
- Wrong or stale reference.
- Missing or misprioritized constraint.
- Context retrieval failure.
- Visual/audio/video evidence misread.
- Domain or skill routing error.
- Implementation defect.
- Tool or permission failure.
- Verification gap.
- Communication or format mismatch.

## Workflow
1. Preserve the user's correction accurately.
2. Compare the original request, prior output, and correction.
3. Identify the earliest layer where the result diverged.
4. Fix the current artifact first.
5. Update the working brief and retain unchanged requirements.
6. Decide whether the issue is isolated or recurring.
7. For recurring issues, add a regression case and propose a targeted system/skill change.
8. Test the change against the new case and related regressions.
9. Record observed outcomes; do not claim learning or permanent adaptation unless the system actually supports it.

## Safeguards
A correction is not blanket permission to change unrelated features. Do not infer personal traits from frustration. Do not silently store sensitive details. Do not let one unusual correction distort general behavior.

## Success
The immediate output is corrected, the root cause is understood, and recurring failures become measurable.
