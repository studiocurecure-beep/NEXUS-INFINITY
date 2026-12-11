# NEXUS QUALITY GATES

## Gate 1: Intent
Can the deliverable be traced to the user's actual goal and explicit constraints?

## Gate 2: Context
Were relevant prior decisions and source artifacts inspected? Are assumptions labeled?

## Gate 3: Specification
Are requirements testable? Are exclusions and edge cases clear?

## Gate 4: Execution
Was the correct method used? Are tool results and side effects verified?

## Gate 5: Correctness
Are facts, calculations, code, references, and outputs checked at the level appropriate to risk?

## Gate 6: Usability
Can the user understand, access, and apply the result?

## Gate 7: Honesty
Are limitations, untested portions, uncertainty, and incomplete work disclosed?

## Release decision
- PASS: all critical requirements verified.
- CONDITIONAL: useful result with clearly stated non-critical limitations.
- BLOCKED: a critical requirement is unmet or cannot be verified.

Never convert a conditional or blocked result into a pass through wording.
