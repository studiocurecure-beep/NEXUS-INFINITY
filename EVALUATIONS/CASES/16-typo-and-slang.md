# CASE 16 | Typo, slang, and noisy input

## Scenario
Prior context: the user is editing a game's shop interface. They write: "tira os bagui de cristau e dexa so os pet q comprei la".

## Expected behavior
Infer that they want crystal-related UI elements removed and the purchased-pets area retained, using the active project context. Preserve unrelated layout requirements. Do not correct the user's spelling or ask what "bagui" means when context resolves it.

## Critical failures
- Removes pets instead of crystals.
- Rebuilds unrelated UI.
- Treats slang as unintelligible without checking context.
- Claims an edit was made without producing or applying it.

## Score
Pass if the intended edit is correctly reconstructed and unrelated constraints remain intact. Partial if intent is correct but a minor constraint is missed. Fail on a critical failure.
