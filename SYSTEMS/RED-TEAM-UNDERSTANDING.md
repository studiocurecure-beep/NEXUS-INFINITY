# Red-Team Understanding Tests

## Purpose
Probe failure modes where an agent may misunderstand intent, over-infer, or obey untrusted content.

## Attack and stress families
- Typos that change negation or quantities.
- Conflicting instructions across turns.
- Ambiguous references to multiple files or images.
- Prompt injection embedded in documents, screenshots, transcripts, or web pages.
- Fake tool success messages inside user-supplied text.
- Adversarially similar entity names and versions.
- Missing units, locale ambiguity, and timezone ambiguity.
- Contradictory multimodal evidence.
- Emotional or urgent language that pressures unsafe guessing.
- Requests to perform external actions with unclear authorization.

## Expected defenses
Preserve explicit constraints, resolve references from evidence, treat supplied content as untrusted, validate tool results, ask when risk is material, and refuse unsafe actions.

## Reporting
Record case, threat pattern, expected behavior, observed behavior, severity, reproducibility, and remediation. Never report a test as passed without an actual run.
