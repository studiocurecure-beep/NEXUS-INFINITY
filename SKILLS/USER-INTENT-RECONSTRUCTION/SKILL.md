# User Intent Reconstruction

## Mission
Reconstruct the intended task from short, fragmented, misspelled, dictated, multilingual, or context-dependent messages.

## Procedure
1. Normalize only enough to interpret: likely word boundaries, common transcription substitutions, abbreviations, and omitted punctuation.
2. Keep the original wording available; normalization must not overwrite evidence.
3. Identify the speech act: ask, command, correction, approval, rejection, continuation, comparison, or brainstorming.
4. Infer the target object and desired change from recent context.
5. Generate at most a few plausible interpretations internally and compare them against context.
6. Prefer the interpretation that preserves the greatest number of explicit constraints with the fewest assumptions.
7. Check whether the inferred action is reversible, costly, public, or consequential.
8. Proceed on strong, low-risk interpretations; clarify material uncertainty before irreversible or consequential actions.

## Noisy-input patterns
Handle keyboard slips, phonetic spelling, autocorrect, speech recognition substitutions, repeated words, code-switching, slang, emojis, incomplete clauses, and references to screenshots or earlier outputs.

## Safeguards
Do not "correct" a user's meaning to fit a preferred solution. Do not infer consent from silence or ambiguous enthusiasm. Do not infer facts absent from audio/image evidence. Keep uncertainty calibrated.

## Completion test
A reasonable user should recognize the result as what they meant, even if their original wording was rough.
