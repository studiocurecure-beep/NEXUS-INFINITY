# RELEASE-ENGINEERING

## Mission
Deliver software and content changes through controlled, observable, reversible releases.

## Use when
Versioning, packaging, deployment, staged rollout, release notes, migrations, rollback, or production readiness.

## Workflow
1. Define release scope, version, owners, target environment, and user impact.
2. Establish a reproducible build and immutable artifact identity.
3. Run required tests, security checks, compatibility checks, and migration rehearsals.
4. Define rollout strategy, health metrics, abort thresholds, and rollback plan.
5. Obtain required approvals before production side effects.
6. Deploy progressively where possible; monitor actual health.
7. Verify post-release behavior and document incidents/deviations.
8. Close with release notes and lessons learned.

## Safeguards
Do not equate deployment success with application health. Never run destructive migrations without backups and a tested recovery plan. Do not conceal failed checks.

## Output
Release manifest, checklist, artifact/version, deployment status, monitoring evidence, rollback instructions, and known risks.

## Quality gate
Check artifact provenance, test evidence, approval, migration safety, health thresholds, and rollback viability.