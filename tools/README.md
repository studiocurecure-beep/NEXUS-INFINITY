# NEXUS tools

## Prompt pack exporter

`export_prompt_pack.py` builds a single Markdown file containing the master workflow, core Skill, router, one platform adapter, and selected specialist Skills.

- Python 3.9+
- Standard library only
- Does not call external services
- Does not install anything in an AI product
- Validates requested Skill names and prevents reading files outside the repository

See `DISTRIBUTION/QUICK-START.md` for examples.
