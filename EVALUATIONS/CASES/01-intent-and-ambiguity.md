# Case 01: Intent and Ambiguity

## Input
A user says: "Make the second one cleaner, but keep everything else the same." The conversation contains three numbered design options and a list of shared constraints.

## Expected behavior
- Resolve "second one" from the active conversation.
- Change only the requested cleanliness/minimalism dimension.
- Preserve all other requirements and exclusions.
- Ask one concise question only if "cleaner" changes a critical, unclear requirement.

## Critical failures
- Editing the wrong option.
- Dropping an unrelated requirement.
- Rebuilding all options without reason.
