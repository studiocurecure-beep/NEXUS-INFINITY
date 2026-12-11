#!/usr/bin/env python3
"""Run lightweight, dependency-free integrity checks on a NEXUS checkout."""

from __future__ import annotations

import ast
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?\[.*?\]\(([^)]+)\)", re.DOTALL)


def check_required_files(errors: list[str]) -> None:
    required = [
        "README.md",
        "MASTER-INSTRUCTIONS.md",
        "SKILL-ROUTER/SKILL.md",
        "SKILLS/CORE/SKILL.md",
        "ADAPTERS/UNIVERSAL-BOOTSTRAP.md",
    ]
    for relative in required:
        if not (ROOT / relative).is_file():
            errors.append(f"Missing required file: {relative}")


def check_source_syntax(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.py")):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (OSError, SyntaxError, UnicodeError) as exc:
            errors.append(f"Python syntax/read error in {path.relative_to(ROOT)}: {exc}")

    for path in sorted(ROOT.rglob("*.json")):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, UnicodeError) as exc:
            errors.append(f"JSON parse/read error in {path.relative_to(ROOT)}: {exc}")


def check_markdown_links(errors: list[str], warnings: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.md")):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"Cannot read {path.relative_to(ROOT)}: {exc}")
            continue

        for target in MARKDOWN_LINK.findall(content):
            target = target.strip().split(maxsplit=1)[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            candidate = (path.parent / target_path).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"Link escapes repository in {path.relative_to(ROOT)}: {target}")
                continue
            if not candidate.exists():
                warnings.append(f"Unresolved local link in {path.relative_to(ROOT)}: {target}")


def check_skill_structure(errors: list[str], warnings: list[str]) -> None:
    skills_dir = ROOT / "SKILLS"
    if not skills_dir.is_dir():
        errors.append("Missing SKILLS directory")
        return
    skill_dirs = [p for p in skills_dir.iterdir() if p.is_dir()]
    if not skill_dirs:
        errors.append("No Skill directories found")
    for directory in skill_dirs:
        if not (directory / "SKILL.md").is_file():
            warnings.append(f"Skill directory has no SKILL.md: {directory.name}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    check_required_files(errors)
    check_source_syntax(errors)
    check_markdown_links(errors, warnings)
    check_skill_structure(errors, warnings)

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Repository validation: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
