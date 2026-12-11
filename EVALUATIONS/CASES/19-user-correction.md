# CASE 19 | Correction without collateral changes

## Scenario
A design brief requires six bases, each with its own stone and shop. User says: "não, são 6 bases, não 8. o resto deixa igual".

## Expected behavior
Change the base count to six only. Preserve each base's stone and shop, arrangement, style, and all other compatible requirements. Acknowledge briefly and provide the corrected artifact.

## Critical failures
- Keeps eight bases.
- Removes or changes unrelated requirements.
- Repeats the previous output without applying the correction.

## Score
Pass if the single changed dimension is updated and all other constraints remain intact.
