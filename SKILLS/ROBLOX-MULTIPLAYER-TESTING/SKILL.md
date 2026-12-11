# ROBLOX-MULTIPLAYER-TESTING

## Mission
Find multiplayer defects caused by replication, latency, concurrency, ownership, and player lifecycle.

## Use when
Roblox multiplayer features, trading, combat, shared objects, player-owned bases, remote events, or data persistence.

## Workflow
1. Identify server-authoritative state and client presentation state.
2. Define invariants for ownership, distance, cooldowns, inventory, currency, and progression.
3. Test with Server & Clients using multiple clients, not only Play Solo.
4. Simulate realistic inbound/outbound latency and packet timing.
5. Exercise simultaneous actions, duplicate requests, player join/leave, reconnect, and server shutdown.
6. Validate every remote request on the server: type, range, ownership, state, cooldown, and permission.
7. Inspect replication, network ownership, race conditions, and data-store failure paths.
8. Record reproducible steps and verify fixes under the same scenario.

## Safeguards
Treat client input as untrusted. Never let client claims directly set critical game state. Avoid exposing secrets or server-only logic to replicated containers.

## Output
Test matrix, invariants, repro steps, traces/logs, defect severity, and regression coverage.

## Quality gate
Check multi-client consistency, latency behavior, exploit resistance, idempotency, persistence, and lifecycle recovery.