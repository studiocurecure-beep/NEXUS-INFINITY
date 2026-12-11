# NEXUS INFINITY: Quick start for any AI

NEXUS is a portable library of specialist workflows. You can use it with AI products that support native Skills and with assistants that only accept ordinary text or files.

## Pick your route

| Your AI can... | Recommended route |
|---|---|
| Import native Skills | Use the platform's supported Skill format and the relevant NEXUS modules |
| Read project instructions/files | Add the universal bootstrap and provide selected Skills |
| Open public GitHub files | Share the repository and point it to exact files |
| Only accept pasted text | Generate a single Markdown prompt pack |
| Browse, inspect video, or create 3D but has no Skills | Use the Toqi/other-AI adapter plus a task-specific pack |

## Generate a prompt pack

Requires Python 3.9+ and no third-party packages.

From a local clone of the repository:

```bash
python tools/export_prompt_pack.py --list
python tools/export_prompt_pack.py --skill ROBLOX-STUDIO --skill ROBLOX-LUAU-PROGRAMMING --mode universal
```

The script creates `dist/NEXUS-PROMPT-PACK.md` by default. You can choose another adapter:

```bash
python tools/export_prompt_pack.py --skill PYTHON-ENGINEERING --skill CODE-REVIEW --mode claude
python tools/export_prompt_pack.py --skill 3D-STUDIO --skill 3D-TECHNICAL-ART --mode toqi
python tools/export_prompt_pack.py --skill RESEARCH --mode chatgpt
```

Copy the generated file into the target AI or attach it if file uploads are supported. The exporter includes the master workflow, core, router, chosen adapter, and requested Skills. It does not install anything in the target AI.

## Add a skill

Pass the folder name under `SKILLS/` without the trailing `/SKILL.md`. For example, `ROBLOX-STUDIO`. The exporter validates paths and refuses unknown Skills.

## Keep expectations realistic

- The repository is the source of truth; generated packs are snapshots.
- Update or regenerate a pack after NEXUS changes.
- Large packs may exceed the target AI's context or upload limits.
- A prompt pack supplies instructions, not missing tools, permissions, memory, or model capabilities.
- Platform-specific setup steps may change. Check the target product's current documentation.


## Validate a local checkout

After generating a pack or changing repository files, run:

```bash
python -m unittest discover -s tests -v
python tools/validate_repository.py
```

GitHub Actions also runs these checks for pushes and pull requests. A workflow configuration only defines checks; consult the actual Actions run to see whether they executed and passed.


## Let NEXUS suggest a Skill route

Use the local deterministic router when you want a starting point:

```bash
python tools/route_task.py --task "Build a Roblox Studio game with Luau" --mode toqi --build
```

It prints the matched Skills and creates `dist/NEXUS-AUTO-PACK.md`. The rules are keyword-based and intentionally inspectable; review the result and manually adjust Skills for ambiguous tasks.
