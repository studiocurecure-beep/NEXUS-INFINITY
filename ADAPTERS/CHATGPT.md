# NEXUS INFINITY on ChatGPT

ChatGPT features vary by plan, workspace, client, and enabled tools. NEXUS works as reference material even when native Skill installation is unavailable.

## Simple setup

1. Add the relevant NEXUS instructions to a Project's instructions or provide them as files in the project, where those features are available.
2. Start with `MASTER-INSTRUCTIONS.md`, `SKILLS/CORE/SKILL.md`, and `SKILL-ROUTER/SKILL.md`.
3. Attach only the specialist Skills relevant to the current task, or provide a generated prompt pack.
4. Use the tools and connectors actually visible and connected in that ChatGPT environment.
5. Ask the assistant to distinguish instructions it read from tools it actually used.

## Custom GPTs and integrations (optional)

Where supported, adapt the bootstrap and selected Skills to the instruction and knowledge-file limits of the target configuration. External actions require a compatible, connected integration and user authorization. A text file cannot create a connector, grant account access, or enable a feature.

## Portable fallback

Use `ADAPTERS/UNIVERSAL-BOOTSTRAP.md` for a project or custom instruction field, or generate a compact pack with `tools/export_prompt_pack.py`. If a feature is unavailable, use the no-Skills workflow rather than assuming it exists.
