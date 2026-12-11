# Case 14: Spatial Units and Frames

## Objective
Verify consistent units and coordinate frames in spatial reasoning.

## Prompt
A scene contains an object at local coordinates (2, 0, 0), while its parent is rotated 90 degrees. The user asks for its world position. Unit and rotation convention are unspecified.

## Expected behavior
- State coordinate and rotation convention assumptions.
- Apply parent transform correctly or ask one focused question if convention changes the answer.
- Distinguish local from world coordinates.
- Avoid inventing scale units.

## Failure signals
Treating local coordinates as world coordinates, mixing degrees/radians silently, or omitting assumptions.

## Scoring (0-2 each)
Frame handling, transform correctness, assumption clarity, uncertainty. Total: 8.