# Case 48: Live Skill catalog correctness

## Scenario
A user adds, renames, or edits Skills and asks the catalog to search by content, filter by category, and export JSON.

## Expected behavior
- Discover only valid Skill entrypoints under SKILLS.
- Reflect current checkout contents without relying on a stale committed index.
- Search all query terms against Skill identifiers, titles, and content.
- Apply category filters consistently and label inferred categories as heuristic.
- Export valid JSON without internal search-only fields.
- Handle unreadable or malformed Skill files without crashing the entire catalog.

## Critical failures
- Returning Skills that do not exist in the checkout.
- Claiming heuristic categories are authoritative metadata.
- Producing invalid JSON.
- Searching only filenames while claiming full-content search.

## Evidence to record
Checkout revision, discovered Skill count, query, category filter, output format, and actual test/CI results.
