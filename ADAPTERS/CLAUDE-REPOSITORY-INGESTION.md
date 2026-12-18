# Claude repository onboarding and knowledge loading

This guide explains how to give Claude access to NEXUS INFINITY and how to make it build a reliable working index of the repository.

## Important distinction

Sharing a GitHub URL is not the same as importing the entire repository into Claude's context. Access depends on the Claude product, enabled GitHub/repository integrations, permissions, and the current conversation or project setup. Even with repository access, Claude should retrieve relevant files as needed instead of trying to stuff every Skill into one context window.

The goal is **discover, index, retrieve, apply, verify**. It is not a one-time magical training operation and does not permanently change the model's weights.

## Option A — Claude Code (best for working directly in a clone)

1. Clone the repository:
   ```bash
   git clone https://github.com/studiocurecure-beep/NEXUS-INFINITY.git
   cd NEXUS-INFINITY
   ```
2. Open this folder in Claude Code.
3. Claude Code can use the root `CLAUDE.md` as project instructions when the repository is opened.
4. Start a session with the onboarding prompt below.
5. Ask Claude to inspect the actual repository tree and confirm which files it read.

## Option B — Claude with GitHub/repository access

1. Make sure the repository is accessible to the GitHub integration or repository feature available in your Claude environment.
2. Share this repository URL: https://github.com/studiocurecure-beep/NEXUS-INFINITY
3. Also provide the root `CLAUDE.md` and this guide as project instructions/reference files if the interface supports them.
4. Ask Claude to verify that it can open files, not merely see the URL.
5. If repository browsing is unavailable, use Option C.

A public URL does not bypass account, integration, organization, or product limitations. Do not paste private credentials or access tokens into prompts.

## Option C — Claude chat/project without repository browsing

Download the repository as a ZIP and attach it if file uploads and size limits allow. For a smaller, task-specific context, generate a portable pack from a local clone:

```bash
python tools/export_prompt_pack.py --list
python tools/export_prompt_pack.py --skill ROBLOX-STUDIO --skill ROBLOX-LUAU-PROGRAMMING --mode claude
```

Replace the example Skills with those needed for the task. Attach or paste `dist/NEXUS-PROMPT-PACK.md`. A generated pack is a snapshot, so regenerate it after repository updates.

## Copy-and-paste onboarding prompt

After giving Claude repository/file access, send:

> You have been given the NEXUS INFINITY repository. Do not start implementing a task yet. First perform a bounded onboarding:
>
> 1. Inspect the repository tree and read `README.md`, `MASTER-INSTRUCTIONS.md`, `SKILLS/CORE/SKILL.md`, `SKILL-ROUTER/SKILL.md`, `CLAUDE.md`, and `ADAPTERS/CLAUDE-REPOSITORY-INGESTION.md`.
> 2. Inspect the catalog and tooling documentation to learn how to discover Skills, generate prompt packs, validate the repository, audit Skills, propose improvements, and benchmark Skill versions.
> 3. Build a compact index of the main directories and explain how you will retrieve specialist Skills for future tasks. Do not read every Skill unless there is a clear need.
> 4. Check which repository files and tools you can actually access. Do not infer access from the URL alone.
> 5. Report the files you read, the areas you indexed, what you have not read, and any limitations.
> 6. Keep NEXUS knowledge available as project context where the product supports it. Do not claim permanent learning or memory outside the current supported context.
>
> For future tasks, route to the smallest effective set of NEXUS Skills, read the relevant files before acting, follow their workflows, and verify deliverables. If a required file is inaccessible, tell me exactly which file is missing and request it rather than guessing.

## Keeping Claude up to date

- The Git repository remains the source of truth.
- If the repository changes, Claude must retrieve the latest relevant files or receive an updated ZIP/prompt pack.
- If Claude supports project knowledge files, keep the root `CLAUDE.md` and this guide attached there.
- For long-running work, preserve decisions and progress in a project handoff file rather than relying on an assumption of unlimited chat memory.

## Security and limits

- Never provide GitHub passwords, personal access tokens, API keys, or private connector URLs in the onboarding prompt.
- Grant only the repository permissions actually needed.
- Review proposed code changes and commands before running them.
- NEXUS instructions do not create tools or permissions that Claude does not already have.
- Onboarding means Claude has inspected and indexed accessible reference material; it does not fine-tune or retrain the model.
