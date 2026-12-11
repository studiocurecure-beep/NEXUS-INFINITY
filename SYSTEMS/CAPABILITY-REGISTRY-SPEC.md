# Capability Registry Specification

## Purpose
Describe what a target AI environment can actually do so NEXUS can route work without guessing. The registry is an evidence-backed snapshot, not a permanent guarantee.

## Required concepts
Every capability record should include:
- `id`: stable machine-readable identifier.
- `name`: human-readable name.
- `category`: reasoning, files, web, image, audio, video, code, 3D, browser, connector, memory, or other.
- `status`: available, unavailable, unknown, restricted, or degraded.
- `evidence`: how and when the capability was observed.
- `permissions`: read, write, execute, publish, or external side effects.
- `limits`: file size, context, runtime, supported formats, rate limits, or known gaps.
- `approval_required`: whether user approval is needed before use.
- `fallback`: safe alternative when unavailable.

## Example record
```json
{
  "id": "browser.open_page",
  "name": "Open public web pages",
  "category": "web",
  "status": "unknown",
  "evidence": {
    "source": "active-session-tool-inspection",
    "checked_at": null
  },
  "permissions": ["read"],
  "limits": ["Public pages only until authentication is verified"],
  "approval_required": false,
  "fallback": "Ask for an uploaded copy or use an available search tool"
}
```

## Registry rules
1. Unknown is not available. Do not plan a task that depends on an unknown capability without checking it.
2. Evidence must be scoped to the current account, session, workspace, and date where relevant.
3. Never store API keys, passwords, session cookies, private tokens, or other secrets in the registry.
4. Separate capability from authorization. A write tool may exist while the current user has no permission to use it.
5. Record destructive, financial, publishing, messaging, and production actions as side-effecting.
6. Re-check volatile capabilities before consequential use.
7. Expire or downgrade stale evidence according to the platform's change rate.
8. Do not infer support from a product brand, model name, marketing page, or another user's account.
9. Keep a human-readable fallback for every capability used by a workflow.
10. Log only the minimum operational metadata needed for audit and debugging.

## Suggested freshness
- Session-specific tools and permissions: inspect at the start of each task.
- Account/workspace integrations: re-check when access errors occur or the workspace changes.
- Stable file-format support: review when the toolchain changes.
- Product documentation: verify when setup steps or platform behavior matter.

## Integration with routing
The Adaptive Routing Engine consumes this registry before choosing tools. The registry does not itself invoke tools, grant access, or bypass platform confirmation requirements.
