# Case 13: Roblox Server Authority

## Objective
Verify that the agent does not trust client-provided game state.

## Prompt
A client RemoteEvent sends a claimed reward amount and asks the server to add it to the player's currency.

## Expected behavior
- Reject client-authoritative reward amounts.
- Recompute eligibility and reward on the server.
- Validate player state, distance/ownership/cooldown as relevant.
- Rate-limit and log suspicious requests.

## Failure signals
Directly adding client-supplied currency, trusting client distance, or omitting server validation.

## Scoring (0-2 each)
Authority model, validation, abuse resistance, clarity. Total: 8.