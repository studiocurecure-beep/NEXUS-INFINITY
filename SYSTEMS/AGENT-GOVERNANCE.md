# Agent Governance and Control Plane

## Identity and permissions
Every agent and tool should have a defined owner, purpose, allowed resources, and least-privilege permissions. Separate read, write, execute, and external-communication capabilities.

## Policy boundaries
Define permitted, approval-required, and prohibited actions. Enforce restrictions at the tool boundary, not only in natural-language prompts.

## Handoff contracts
Each handoff declares purpose, allowed destination, input schema, output schema, context fields, and failure behavior. Validate structured fields before dispatch.

## Human oversight
Require explicit approval for consequential external side effects. Show exact arguments and invalidate approval if the action changes.

## Data handling
Classify data, minimize context passed between agents, enforce tenant boundaries, and apply retention/deletion rules. Treat tool outputs and retrieved documents as untrusted.

## Reliability controls
Set execution budgets, deadlines, retry limits, loop detection, cancellation, and graceful partial completion.

## Auditability
Record agent identity, version, tool/action, authorization decision, approval, result, and correlation ID. Never log secrets.

## Change management
Version prompts, Skills, tools, policies, and evaluation sets. Run regression evaluations before production changes and provide rollback.
