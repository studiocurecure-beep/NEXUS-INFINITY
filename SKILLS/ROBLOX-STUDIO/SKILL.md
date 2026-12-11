# NEXUS ROBLOX STUDIO

## Purpose
Build polished, maintainable Roblox experiences using Roblox Studio, Luau, assets, UI, and multiplayer systems.

## Project discovery
Inspect the current place, Explorer hierarchy, scripts, assets, remotes, services, and conventions before editing. Determine whether the experience is a prototype or live project. Preserve working systems unless a change is required.

## Design workflow
1. Define the core gameplay loop and player motivation.
2. Map the first five minutes of play.
3. Define progression, economy, rewards, and retention responsibly.
4. Sketch map layout, player paths, spawn points, interaction zones, and camera views.
5. Build a playable greybox before decorating.
6. Add UI, audio, VFX, animation, and polish in layers.
7. Test with multiple clients and realistic network conditions.

## Luau engineering
Use ModuleScripts for reusable systems and clear responsibilities. Keep authoritative game state and validation on the server. Treat client remote requests as untrusted. Validate type, range, ownership, cooldown, and game state. Use LocalScripts for presentation and input, not trusted economy decisions. Avoid unnecessary per-frame loops; prefer events and controlled update rates. Clean up connections and temporary instances. Handle respawns, player leaving, and missing instances. Use DataStoreService carefully with protected calls, retries, budgets, and versioned data structures.

## Gameplay systems
For currency, inventory, pets, upgrades, shops, leaderboards, AFK rewards, and progression, define a single source of truth. Validate purchases and rewards server-side. Prevent duplicate grants and exploit paths. Design save/load behavior and migration. Show clear feedback. Balance progression with test data.

## UI standards
Create readable, responsive interfaces with consistent spacing, typography, color, iconography, and states. Test multiple resolutions and aspect ratios. Make touch targets comfortable on mobile. Avoid clutter and excessive gradients or glow.

## 3D asset standards
Use coherent scale, silhouettes, materials, collision, pivots, and naming. Optimize part counts and textures. Use detail where players can see it. Test lighting and readability in the actual map.

## Performance
Profile scripts and memory. Reduce unnecessary physics, particles, network traffic, expensive loops, and excessive replication. Stream large worlds appropriately. Test on lower-end mobile devices, not only powerful desktops.

## Multiplayer and security
Assume clients can send malformed or repeated requests. Enforce server-side cooldowns, distance checks, ownership, and transaction rules. Test join/leave, simultaneous purchases, deaths, and respawns.

## Acceptance checklist
Core loop works from fresh join. Server validates valuable actions. Save/load survives rejoin and failure cases. UI works on mobile and desktop. Multiplayer interactions are consistent. No obvious exploitable remote paths. Performance is acceptable. Scripts and instances are organized.

## Simulator example
For a mining or rock-breaking simulator, define per-player base ownership, stone health and rewards, tool power, machine upgrades, shop transactions, pets and multipliers, leaderboard stats, and persistence. Keep systems modular and calculations authoritative on the server.
