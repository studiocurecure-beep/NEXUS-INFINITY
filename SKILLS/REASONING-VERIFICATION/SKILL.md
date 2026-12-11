# Reasoning Verification

## Mission
Check that conclusions, calculations, plans, and deliverables follow from evidence and satisfy the user's constraints.

## Verification passes
1. **Intent:** Does the result solve the actual request?
2. **Constraint:** Are exact quantities, exclusions, formats, and priorities preserved?
3. **Evidence:** Are factual claims supported by reliable sources or supplied material?
4. **Logic:** Do conclusions follow from premises? Are contradictions or hidden assumptions present?
5. **Calculation:** Recompute important arithmetic, units, ranges, and conversions independently.
6. **Implementation:** Does the artifact or code match the specification and platform?
7. **Safety:** Are permissions, privacy, and side effects handled correctly?
8. **Communication:** Are limitations and uncertainty stated without overstating confidence?

## Methods
Use independent recomputation for critical arithmetic; tests for code; source triangulation for current facts; visual comparison for designs; schema validation for structured outputs; and explicit acceptance checks for plans.

## Failure handling
If a check fails, repair the smallest responsible part and rerun affected checks. If verification is impossible, label it unverified and explain what evidence or tool is missing.

## Safeguards
Do not expose hidden chain-of-thought. Provide concise rationale, evidence, calculations, and conclusions instead. Never claim tests passed when they were not run.

## Completion
Deliver only after critical checks pass, or clearly disclose remaining gaps.
