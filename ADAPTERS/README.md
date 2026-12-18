# NEXUS INFINITY adapters

Adapters make the same NEXUS knowledge base usable across AI products with different capabilities. They do not install plugins, grant permissions, or create tools that a platform does not provide.

## Choose an adapter

- `UNIVERSAL-BOOTSTRAP.md`: portable instructions for any assistant that accepts a system prompt or pasted instructions.
- `CLAUDE.md`: setup guidance for Claude, including project instructions and optional native Skills workflows.
- `CHATGPT.md`: setup guidance for ChatGPT using project instructions, uploaded reference files, and available tools.
- `TOQI-AND-OTHER-AIS.md`: workflow for assistants that can browse, inspect media, or use external tools but do not support Skills/plugins.
- `NO-SKILLS-MODE.md`: compact fallback for assistants with only one prompt/context field.

## Claude repository onboarding

For Claude Code or a Claude environment with GitHub/repository access, start with the root `CLAUDE.md` and follow `CLAUDE-REPOSITORY-INGESTION.md`. That guide explains repository access, bounded onboarding, a copy-and-paste startup prompt, and how to keep the context current. Sharing a URL alone does not guarantee that Claude can read the repository or permanently learn it.

## Recommended workflow

1. Keep the full NEXUS repository as the source of truth.
2. Read `MASTER-INSTRUCTIONS.md` and `SKILL-ROUTER/SKILL.md`.
3. Identify the task and choose only the relevant specialist Skills.
4. If the target AI cannot open repository files, generate one portable prompt pack with `python tools/export_prompt_pack.py --skill ROBLOX-STUDIO --skill ROBLOX-LUAU-PROGRAMMING --mode universal`.
5. Paste or upload the generated Markdown into the target AI.
6. Give the AI the task and ask it to state which NEXUS modules it actually consulted.

## Compatibility principle

NEXUS separates **knowledge format** from **execution capability**. Markdown is the portable baseline. Native Skills, project instructions, connectors, MCP servers, browsing, code execution, and other integrations are optional enhancements. Never claim an integration exists until it has been configured and tested on that platform.

See `DISTRIBUTION/QUICK-START.md` for a user-facing setup guide.
