# Memory Architecture

## Purpose
Define a transparent, bounded memory design that improves continuity without treating all conversation content as permanent memory.

## Memory classes
- **Working memory:** temporary facts needed for the active task.
- **Episodic memory:** concise records of meaningful past interactions and decisions.
- **Semantic memory:** stable, generalized facts and preferences.
- **Project memory:** versioned requirements, assets, decisions, and open issues.
- **Procedural memory:** reusable workflows and validated operating rules.

## Lifecycle
1. Capture only information with a clear future utility.
2. Record source, timestamp, confidence, scope, and expiry/review condition.
3. Normalize duplicates without erasing meaningful disagreement.
4. Retrieve by relevance, recency, authority, and task scope.
5. Revalidate volatile facts before consequential use.
6. Update with provenance; do not silently overwrite contradictory evidence.
7. Support user review, correction, export, and deletion through explicit controls.
8. Propagate deletion to indexes, caches, derived summaries, and backups according to documented retention policy.

## Data schema
Each memory record should include: id, type, content, source_ref, created_at, updated_at, confidence, sensitivity, scope, retention_rule, status, and supersedes.

## Safeguards
Consent and user control take priority. Do not store credentials or unnecessary sensitive data. Do not infer sensitive traits. Separate user-stated facts from model inferences. A deletion request must trigger a defined lifecycle, not merely a conversational acknowledgment.

## Quality checks
Relevance, freshness, provenance, contradiction handling, access control, retention, deletion propagation, and retrieval precision.