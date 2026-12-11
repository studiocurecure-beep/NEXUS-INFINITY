# NEXUS INFINITY for Toqi and other tool-capable AIs

This adapter is designed for assistants that can browse websites, inspect images/videos, manipulate 3D assets, or operate tools, but do not offer a native Skills or plugin system.

## The reference-pack method

1. Generate a task-specific Markdown pack from the NEXUS repository, or attach the relevant files manually.
2. Give the AI the pack before the task.
3. Tell it: "Use this document as your task workflow and specialist reference. Select only the relevant modules, follow their safeguards, and use only capabilities available in this session."
4. Provide the actual task, references, files, and success criteria.
5. Ask for a short execution report listing files/modules consulted, tools actually used, checks performed, and limitations.

## When the AI can open websites

Give it the repository URL and ask it to open the exact files needed. If it cannot browse GitHub, provide the generated Markdown pack instead. Do not assume it can clone repositories, download folders, or access private repositories.

## When the AI can inspect videos or model 3D

Route to the relevant NEXUS modules, but keep evidence and execution separate:
- Video inspection must cite timestamps or describe observable frames/events.
- 3D work must specify target application, geometry, scale, materials, topology, export format, and validation where relevant.
- A visual reference is guidance, not proof that a model or project file was created.
- Confirm that the target AI can save or export the requested artifact before promising a deliverable.

## Important limitation

NEXUS cannot add missing capabilities to the target AI. If the AI cannot read files, browse, inspect video, create 3D assets, or run code, provide the closest supported workflow and state the limitation. Do not describe the AI as having unlimited context, memory, tokens, or access unless the platform itself documents and demonstrates that behavior.
