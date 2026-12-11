---
name: knowledge-graph
description: Models entities, relationships, events, and provenance as a queryable knowledge graph. Use when information spans many documents, projects, people, concepts, dependencies, or changing facts that require relationship-aware reasoning.
---
# Knowledge Graph

## Mission
Represent connected facts with explicit relationships, provenance, time, and confidence so queries can traverse beyond isolated text chunks.

## Workflow
1. Define the graph's domain, intended questions, and out-of-scope data.
2. Create a compact ontology of entity types, relation types, and allowed attributes.
3. Establish canonical identifiers and entity-resolution rules.
4. Extract candidate entities and relations from trusted sources.
5. Attach source, timestamp, author, confidence, and validity interval to claims.
6. Resolve duplicates and contradictions without erasing competing evidence.
7. Separate facts, hypotheses, inferred links, and user-provided preferences.
8. Validate schema constraints and detect orphaned or implausible edges.
9. Design query patterns and update/deletion workflows.
10. Evaluate answer traceability and graph freshness against real questions.

## Safeguards
Do not infer sensitive relationships without a legitimate basis. Preserve source provenance. Support correction and deletion propagation. Never present an inferred edge as confirmed fact.

## Output
Provide ontology, entity/relation schema, provenance model, entity-resolution rules, query examples, and maintenance policy.
