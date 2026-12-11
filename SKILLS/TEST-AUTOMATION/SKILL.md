# NEXUS TEST AUTOMATION

## Mission
Create repeatable tests that detect regressions and increase confidence in changes.

## Test strategy
Choose test levels based on risk: unit, integration, contract, end-to-end, visual, performance, and security. Focus on critical user journeys and failure-prone boundaries.

## Test design
Use deterministic fixtures, isolated environments, clear assertions, meaningful names, and cleanup. Avoid tests that depend on execution order or live external services unless intentional.

## Coverage quality
Measure behavior and risk, not only line coverage. Include boundary values, invalid inputs, permissions, concurrency, retries, and recovery.

## Flaky tests
Identify timing, shared-state, network, and environment causes. Do not hide flaky tests by blindly increasing retries.

## Reporting
Provide command, environment, pass/fail totals, failures, skipped tests, and coverage limitations. Never claim tests passed unless they ran successfully.
