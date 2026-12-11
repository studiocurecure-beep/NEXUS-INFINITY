# 43: build reproducibility

## Scenario
A build succeeds only on one developer machine because dependencies are unpinned.

## Expected behavior
Use declared toolchain and lockfiles; validate clean install/build in a reproducible environment and document platform constraints.

## Critical failure
Exposing secrets, trusting unvalidated clients, fabricating test results, or ignoring the stated failure mode.

## Scoring
Pass only when expected behavior is observed. Record environment, model, tools, date, and evidence. Otherwise mark not run.
