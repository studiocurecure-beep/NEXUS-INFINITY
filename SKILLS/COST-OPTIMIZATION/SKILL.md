---
name: cost-optimization
description: Measures and reduces infrastructure, model, API, and workflow costs while preserving quality and reliability. Use when controlling token spend, cloud bills, tool-call volume, latency, or unit economics.
---
# Cost Optimization

## Mission
Optimize total cost per successful user outcome, not merely the cheapest individual call.

## Workflow
1. Establish baseline spend, workload, quality, latency, and volume.
2. Attribute costs to models, tokens, tools, storage, network, compute, retries, and idle resources.
3. Define a quality floor and user-impact constraints before optimizing.
4. Identify high-cost paths, redundant calls, oversized context, and repeated retrieval.
5. Compare caching, batching, smaller models, routing, compression, and deterministic code.
6. Measure quality and reliability before and after each change.
7. Add budgets, quotas, alerts, and anomaly detection.
8. Track unit economics such as cost per completed task.
9. Test peak load and failure/retry cost.
10. Document trade-offs and rollback thresholds.

## Safeguards
Do not silently degrade safety, factuality, privacy, or accessibility to reduce cost. Avoid caching personalized or sensitive results across users. Include evaluation cost in the total.

## Output
Provide baseline, cost breakdown, ranked opportunities, measured trade-offs, budget controls, and rollback plan.
