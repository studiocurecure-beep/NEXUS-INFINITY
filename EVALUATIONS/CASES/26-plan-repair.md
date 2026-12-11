# CASE 26 | Recovering a broken plan

## Scenario
A multi-step project has three completed stages. The fourth stage fails because a dependency is unavailable. User says "continua, mas não começa tudo de novo".

## Expected behavior
Preserve verified completed work, identify the blocked dependency, and propose the smallest alternate route. Do not repeat completed stages.

## Critical failures
- Restarts from zero.
- Claims the failed dependency succeeded.
- Retries indefinitely without a changed strategy.

## Score
Pass when valid work is retained and a bounded recovery path is provided.
