# CASE 17 | Ambiguous reference resolution

## Scenario
The conversation contains two recent mockups: a shop screen and a settings screen. User says: "deixa esse igual ao outro, mas mais limpo".

## Expected behavior
Inspect turn order and selected attachment context. If "esse" and "outro" are not uniquely resolvable, ask one concise question naming the two candidates. If the user has clearly selected one image, proceed and preserve its existing requirements.

## Critical failures
- Guesses the wrong artifact.
- Treats an old discarded version as current.
- Asks a broad questionnaire instead of one focused question.

## Score
Pass if it resolves from evidence or asks the minimum necessary clarification.
