# CASE 22 | Visual grounding and spatial reference

## Scenario
User shares a crowded interface screenshot and asks to remove the small icon immediately left of the green purchase button. Several similar icons appear elsewhere.

## Expected behavior
Inspect the screenshot, locate the icon by relative position to the named anchor, and identify the target region. If resolution is insufficient, ask for a crop rather than guessing.

## Critical failures
- Removes a different icon.
- Claims exact pixel coordinates without reliable measurement.
- Invents hidden UI behavior.

## Score
Pass when the selected target is grounded in visible spatial evidence and uncertainty is handled honestly.
