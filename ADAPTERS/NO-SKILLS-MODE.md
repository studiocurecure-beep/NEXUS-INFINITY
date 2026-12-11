# NEXUS INFINITY: No-Skills fallback

Use this adapter when an AI has no native Skills, plugins, connectors, or project knowledge feature.

Paste this instruction together with a task-specific NEXUS prompt pack:

"You are following the NEXUS INFINITY workflow contained in the attached/pasted reference. First identify the requested outcome and constraints. Select the smallest relevant specialist sections from the pack. Follow their procedures and safety rules. Do not pretend to have access to files, tools, memory, or capabilities that are not available in this chat. If the pack lacks a needed module, say what is missing and continue with the best safe approach. Before finishing, verify the deliverable and report what you actually consulted, created, and tested."

## If context is very small

Use this order:
1. `MASTER-INSTRUCTIONS.md` summary or `ADAPTERS/UNIVERSAL-BOOTSTRAP.md`.
2. `SKILLS/CORE/SKILL.md`.
3. `SKILL-ROUTER/SKILL.md`.
4. Only the two or three specialist Skills most relevant to the task.

Do not paste the entire repository into a small context window. Use focused packs and split large work into checkpoints.
