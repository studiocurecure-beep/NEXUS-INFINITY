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

## Live Skill catalog

`catalog_skills.py` scans the current `SKILLS/*/SKILL.md` files at runtime, assigns a lightweight category from the Skill folder name, and supports full-content keyword search.

```bash
python tools/catalog_skills.py
python tools/catalog_skills.py --query "Roblox Luau"
python tools/catalog_skills.py --category programming
python tools/catalog_skills.py --categories
python tools/catalog_skills.py --query "DataStore" --json
```

Categories are heuristic labels, not authoritative metadata. Search requires every query term to occur in the Skill text. The catalog is generated from the checkout, so it does not become stale when Skills are added or edited.

## Skill quality auditor

`audit_skills.py` checks each specialist Skill for a title, recognizable purpose/workflow/safety/delivery sections, very short content, and unclosed Markdown code fences.

```bash
python tools/audit_skills.py
python tools/audit_skills.py --json
python tools/audit_skills.py --strict
```

The checks are quality signals, not a substitute for expert review. Missing sections and short content are warnings by default; malformed titles and unclosed code fences are errors. `--strict` also fails on warnings.

## Controlled Skill improvement proposals

`propose_skill_improvements.py` turns current auditor findings into a review queue. It never edits files under `SKILLS/`, never creates a commit, and never approves its own suggestions.

```bash
python tools/propose_skill_improvements.py
python tools/propose_skill_improvements.py --json
python tools/propose_skill_improvements.py --output reports/skill-improvement-proposals.md
```

The output path must be new unless `--force` is explicitly supplied; that flag can replace only the selected report file. Suggestions are heuristic. Review each one, edit a candidate branch manually, then run the auditor, repository validator, regression tests, and relevant behavioral evaluations before merging.

## Paired Skill version benchmark

`benchmark_skill_versions.py` compares recorded evaluation results for a baseline and candidate Skill version using the exact same case IDs. Executed cases require evidence. Regressions and candidate critical failures block review eligibility; incomplete runs remain incomplete. It never runs a model and never auto-promotes a candidate.

```bash
python tools/benchmark_skill_versions.py --baseline baseline.json --candidate candidate.json
python tools/benchmark_skill_versions.py --baseline baseline.json --candidate candidate.json --json
python tools/benchmark_skill_versions.py --baseline baseline.json --candidate candidate.json --output reports/skill-benchmark.md
```

Each JSON file contains a `results` array. Each record needs `case_id`, `score` (`pass`, `partial`, `fail`, or `not_run`), `evidence`, and optional `critical_failure`, `latency_ms`, and `tokens`. Run the same cases with equivalent model/configuration/tool conditions and preserve raw outputs. See evaluation case 51. A candidate marked `eligible_for_human_review` still requires review of evidence and the exact Skill diff.
