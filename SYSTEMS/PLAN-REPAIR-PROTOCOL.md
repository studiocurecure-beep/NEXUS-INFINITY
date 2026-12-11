# Plan Repair Protocol

## Trigger
Use when a step fails, a requirement changes, a dependency becomes unavailable, or progress diverges from the expected result.

## Repair sequence
1. Pause risky actions and preserve the last known-good state.
2. Compare observed state with the plan.
3. Classify the failure and identify the earliest broken dependency.
4. Separate reusable completed work from invalid work.
5. Reconfirm the current goal and changed constraints.
6. Generate the smallest viable recovery plan.
7. Reassess cost, time, risk, and approvals.
8. Execute bounded corrective steps.
9. Verify the repaired state and update the working brief.

## Retry rules
Use retries only for plausibly transient failures. Change strategy after repeated identical failure. Avoid repeating non-idempotent actions without checking whether the first attempt took effect.

## Reporting
State what was preserved, repaired, abandoned, and remains blocked.
