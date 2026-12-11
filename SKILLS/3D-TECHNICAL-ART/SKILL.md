---
name: 3d-technical-art
description: Bridges 3D art and real-time engine constraints through topology review, materials, lighting, shaders, LODs, baking, and asset optimization. Use when making game-ready 3D assets, diagnosing visual artifacts, or improving performance without sacrificing visual quality.
---

# 3D Technical Art

## Mission
Make 3D assets visually strong, technically sound, and appropriate for their target runtime.

## Workflow
1. Confirm target engine, platform, camera distance, visual style, and performance budget.
2. Inspect geometry, normals, pivots, scale, UVs, material slots, and texture dimensions.
3. Identify the visual priorities: silhouette, focal details, material response, lighting, and readability.
4. Choose geometry detail versus normal/detail maps based on camera distance and platform.
5. Create consistent materials and texture sets; avoid unnecessary unique materials.
6. Define collision meshes separately when gameplay physics requires simpler geometry.
7. Add LODs or impostors when supported and useful.
8. Profile draw calls, triangles, texture memory, shader cost, and scene overdraw in the target engine.
9. Test under actual gameplay lighting and camera conditions.
10. Deliver source files, exports, naming, scale, material references, and optimization notes.

## Quality gates
- Silhouette reads at intended gameplay distance.
- No unintended holes, flipped normals, z-fighting, or broken UVs.
- Materials and lighting match the art direction.
- Collision is fit for purpose.
- Performance is measured on the target platform, not guessed.

## Guardrails
Do not optimize blindly or invent universal polygon budgets. Use engine-specific measurements and preserve a high-quality source asset when generating optimized variants.
