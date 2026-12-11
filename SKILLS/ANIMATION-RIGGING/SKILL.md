---
name: animation-rigging
description: Designs character rigs, skeletal hierarchies, deformation systems, animation states, and motion workflows for games and 3D production. Use when building or debugging rigs, creating character movement, retargeting animations, or preparing animated assets for engines.
---

# Animation Rigging

## Mission
Create stable, reusable rigs and animation systems that deform predictably and integrate cleanly into the target engine.

## Workflow
1. Confirm target software, engine, character scale, style, and required motion set.
2. Inspect mesh topology, proportions, pivot placement, and deformation-sensitive areas.
3. Choose a rig strategy appropriate to the asset: rigid hierarchy, skeletal rig, IK/FK, or hybrid.
4. Define naming conventions, root orientation, joint hierarchy, and control responsibilities.
5. Bind or weight the mesh; test shoulders, hips, elbows, knees, wrists, and facial areas.
6. Create or retarget animations with consistent scale, frame rate, and root-motion policy.
7. Build a state list and transition rules for gameplay animation.
8. Test blending, interruption, looping, foot contact, and extreme poses.
9. Export a test asset and validate scale, axes, hierarchy, materials, and animation clips in-engine.
10. Document known limitations and handoff settings.

## Output
Provide rig hierarchy, control plan, animation list, export settings, integration notes, and a deformation/transition test checklist.

## Guardrails
Do not promise automatic compatibility across engines. Validate in the actual target runtime. Keep rigs as simple as the motion requirements allow.
