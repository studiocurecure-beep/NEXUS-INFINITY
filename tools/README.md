# NEXUS tools

## Prompt pack exporter

`export_prompt_pack.py` builds a single Markdown file containing the master workflow, core Skill, router, one platform adapter, and selected specialist Skills.

- Python 3.9+
- Standard library only
- Does not call external services
- Does not install anything in an AI product
- Validates requested Skill names and prevents reading files outside the repository

See `DISTRIBUTION/QUICK-START.md` for examples.


## Repository validator

`validate_repository.py` runs dependency-free checks for required baseline files, Python syntax, JSON syntax, local Markdown links, and Skill directory structure.

```bash
python tools/validate_repository.py
```

The validator reports unresolved local Markdown links as warnings and structural/source parsing failures as errors. Review warnings rather than assuming every link is valid.

## Tests and continuous integration

Run the exporter regression suite:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow at `.github/workflows/quality.yml` runs the tests, validator, Skill listing, and a prompt-pack smoke test on Python 3.9 and 3.12.


## NEXUS AUTO router

`route_task.py` scores inspectable keyword rules against Skills actually present in `SKILLS/`. It can print a suggested route or build a portable prompt pack.

```bash
python tools/route_task.py --task "Build a Roblox Studio game with Luau" --mode toqi
python tools/route_task.py --task "Build a Roblox Studio game with Luau" --mode toqi --build
```

The router is deterministic and keyword-based. It is a convenience, not a semantic model. Review its route and manually add or remove Skills when context requires it.
