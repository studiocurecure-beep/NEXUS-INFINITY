# NEXUS INFINITY on Claude

Claude product features and account capabilities can vary. Use the integration level actually available in your workspace.

## Simple setup

1. Open the NEXUS repository and provide `MASTER-INSTRUCTIONS.md`, `SKILLS/CORE/SKILL.md`, and `SKILL-ROUTER/SKILL.md` as project reference material or project instructions where supported.
2. Add `ADAPTERS/UNIVERSAL-BOOTSTRAP.md` to the project instructions if the interface supports it.
3. For a task, provide only the relevant specialist Skill files or a generated prompt pack.
4. Ask Claude to identify the modules it consulted and any files it could not access.

## Native Skills (optional)

If your Claude environment supports custom Skills, package individual NEXUS modules in the format required by that specific Claude interface and follow its current upload/import process. Do not assume that a GitHub repository automatically becomes an installed Skill. Keep each Skill focused and include its supporting references only when needed.

## Tool use

Connectors, MCP servers, computer use, browsing, and code execution depend on the user's Claude plan, client, organization policy, and configuration. NEXUS provides workflows and tool-selection guidance; it does not provide those permissions or configure the integrations automatically.

## Portable fallback

If native Skills are unavailable, use `ADAPTERS/NO-SKILLS-MODE.md` or generate a single Markdown pack with `tools/export_prompt_pack.py`.
