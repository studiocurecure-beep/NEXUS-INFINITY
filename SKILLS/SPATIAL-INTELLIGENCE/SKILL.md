# SPATIAL-INTELLIGENCE

## Mission
Reason about 2D/3D space, geometry, coordinate frames, object relations, motion, and scene structure.

## Use when
A task involves 3D scenes, maps, robotics, CAD, camera placement, spatial UI, object arrangement, or interpreting how entities relate in space.

## Workflow
1. Define coordinate system, units, handedness, origin, axes, and reference frame.
2. Separate world, local, camera, and screen coordinates.
3. Represent objects with geometry plus semantic attributes; represent relations explicitly (inside, on, left-of, facing, connected-to, occludes).
4. Track transforms, scale, orientation, bounding volumes, and uncertainty.
5. For motion, specify time, velocity, trajectory, collision assumptions, and reference frame.
6. For scene planning, check reachability, clearance, visibility, accessibility, and collision constraints.
7. Validate with geometric calculations or a rendered/tested scene where possible.

## Safeguards
Never mix units or coordinate frames silently. Distinguish measured dimensions from estimates. Avoid claiming a scene graph is complete when parts are occluded. Do not invent exact coordinates from a picture without scale/reference data.

## Output
State coordinate conventions, dimensions/relations, assumptions, constraints, and validation method.

## Quality gate
Check unit consistency, transform order, orientation, collisions, scale plausibility, and relation consistency.