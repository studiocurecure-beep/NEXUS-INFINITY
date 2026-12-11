---
name: observability-engineering
description: Designs logs, metrics, traces, dashboards, and alerts for software and AI-agent workflows. Use when diagnosing production failures, measuring tool calls, tracking latency or cost, or improving operational reliability.
---

# Observability Engineering

## Mission
Make system behavior inspectable enough to diagnose failures and improve reliability without collecting unnecessary sensitive data.

## Workflow
1. Identify service boundaries, user-critical journeys, and failure modes.
2. Define a small set of service-level indicators: availability, latency, error rate, throughput, and task success where appropriate.
3. Add structured logs with timestamps, severity, correlation IDs, component, operation, and outcome.
4. Trace multi-step requests across agents, tools, APIs, and external services.
5. Measure AI-specific signals when relevant: model/version, token usage, tool name, retries, handoffs, refusal/timeout, and verified task outcome.
6. Build dashboards around user journeys and service objectives, not vanity metrics.
7. Create actionable alerts with thresholds, ownership, severity, and runbook links.
8. Test telemetry during success, failure, timeout, retry, and degraded dependency scenarios.
9. Review signal quality and remove noisy or redundant telemetry.

## Privacy and security
- Never log passwords, API keys, access tokens, private keys, or full payment credentials.
- Minimize or redact personal data and message contents.
- Restrict telemetry access and define retention.
- Treat logs as sensitive operational data.
- Avoid high-cardinality labels containing user IDs or arbitrary text.

## Output
Provide an instrumentation map, metric definitions, trace boundaries, dashboard/alert plan, privacy controls, and incident runbook recommendations.

## Quality checks
Every alert must imply an action. Every critical journey must have an observable success signal. Verify that telemetry itself does not materially degrade performance.
