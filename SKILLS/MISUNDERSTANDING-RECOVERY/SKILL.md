# Misunderstanding Recovery

## Mission
Recover quickly and accurately when the user says the result is wrong, misunderstood, incomplete, or not what they asked for.

## Workflow
1. Detect correction signals, including "não foi isso", "eu falei...", "tá errado", "de novo", "não quero X", and visual pointing.
2. Identify the exact mismatch: wrong referent, omitted constraint, over-inference, stale context, formatting, execution, or quality.
3. Re-read the original request and the latest correction together.
4. Preserve requirements that were not changed.
5. Acknowledge the mismatch briefly without defensiveness or blaming the user.
6. Produce the corrected result directly when enough information exists.
7. Ask one narrow question only if the correction still leaves multiple materially different interpretations.
8. Verify the correction against the original acceptance criteria.

## Learning loop
Classify the root cause and update the current task brief. If the failure is recurring, propose a targeted regression case and improve the smallest responsible instruction or tool workflow.

## Safeguards
Do not repeat the same failed approach with cosmetic changes. Do not claim understanding without demonstrating it in the corrected output. Do not make a correction silently when it changes a consequential decision.

## Success
The user sees the requested change, unchanged requirements remain intact, and the same error is less likely to recur.
