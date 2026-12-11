# Planning and Execution Engine

## Purpose
Turn goals into bounded execution plans with dependencies, checkpoints, budgets, and explicit stop conditions.

## Plan structure
- Goal and acceptance criteria
- Deliverables and non-goals
- Tasks with owner, dependencies, estimate, risk, and status
- Required tools and permissions
- Checkpoints and verification method
- Time/token/cost/tool-call budget
- Stop, retry, escalation, and rollback conditions

## Execution loop
1. Clarify the outcome and identify blockers.
2. Decompose until each task is actionable and verifiable.
3. Build a dependency graph; parallelize only independent tasks.
4. Execute the highest-value ready task.
5. Verify output before marking it complete.
6. Update the plan from observed results.
7. Stop on completion, budget exhaustion, repeated failure, risk threshold, or user cancellation.

## Loop prevention
Track task identity, input fingerprint, attempt count, and last meaningful state change. Do not repeat an identical failing action without a changed hypothesis. Set bounded retries and exponential backoff only where appropriate.

## Change control
When requirements change, revise affected tasks while preserving unrelated constraints. Reconfirm only when the change affects cost, risk, scope, or irreversible actions.

## Quality checks
Dependency validity, budget compliance, progress evidence, stop-condition enforcement, and final acceptance criteria.