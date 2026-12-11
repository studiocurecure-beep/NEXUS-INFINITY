# Privacy and Data Lifecycle

## Purpose
Apply privacy protections from collection through processing, sharing, retention, and deletion.

## Lifecycle
1. Identify data subject, purpose, sensitivity, and authorized basis.
2. Collect the minimum necessary data.
3. Classify data and restrict access by role and purpose.
4. Protect data in transit and at rest.
5. Minimize data passed to models, tools, logs, and third parties.
6. Define retention periods and deletion triggers before collection.
7. Support access, correction, export, and deletion where applicable.
8. Propagate deletion to replicas, indexes, caches, derived artifacts, and processors.
9. Retain legally required records only with restricted access and rationale.

## Safeguards
Never place secrets in prompts, public repositories, logs, or examples. Redact identifiers where possible. Do not assume pseudonymized data is anonymous. Treat voice, face, location, and behavioral data with heightened care.

## Incident response
Contain exposure, preserve necessary evidence, notify responsible owners, assess impact, follow applicable obligations, and document remediation.

## Quality checks
Purpose limitation, minimization, access controls, retention enforcement, deletion completeness, and vendor boundaries.