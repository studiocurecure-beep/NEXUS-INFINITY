# Roblox Project Playbook

## Purpose
Provide a repeatable path from game idea to tested Roblox experience.

## Phases
1. Concept: audience, fantasy, core loop, differentiator, session length.
2. Requirements: player actions, progression, economy, multiplayer rules, devices, monetization boundaries.
3. Prototype: build the smallest playable loop with placeholder assets.
4. Architecture: server/client responsibilities, remotes, persistence, module boundaries, asset structure.
5. Vertical slice: one polished representative path from join to reward.
6. Content production: models, animation, audio, UI, levels, optimization.
7. Validation: functional, multi-client, latency, exploit, mobile, and performance tests.
8. Release: staged publish, monitoring, rollback, support readiness.
9. Live operations: events, balance, updates, player safety, post-release learning.

## Required artifacts
Game design brief; system diagram and data schema; remote-event contract and server validation rules; asset/style guide; economy/progression specification; test matrix; release/rollback checklist.

## Roblox-specific principles
Server owns critical game state. Validate all client requests. Test with multiple clients and realistic latency. Keep server-only logic out of replicated containers. Treat network ownership as a security/performance decision.

## Quality gate
The core loop is understandable, progression is fair, state is secure, mobile UI is usable, and the experience is stable under multiplayer tests.