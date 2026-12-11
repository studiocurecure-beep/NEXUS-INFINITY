#!/usr/bin/env python3
"""Build a portable, task-specific NEXUS Markdown pack. Python standard library only."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "SKILLS"
ADAPTERS = {
    "universal": ROOT / "ADAPTERS" / "UNIVERSAL-BOOTSTRAP.md",
    "claude": ROOT / "ADAPTERS" / "CLAUDE.md",
    "chatgpt": ROOT / "ADAPTERS" / "CHATGPT.md",
    "toqi": ROOT / "ADAPTERS" / "TOQI-AND-OTHER-AIS.md",
    "generic": ROOT / "ADAPTERS" / "NO-SKILLS-MODE.md",
}
BASE_FILES = [
    ROOT / "MASTER-INSTRUCTIONS.md",
    SKILLS_DIR / "CORE" / "SKILL.md",
    ROOT / "SKILL-ROUTER" / "SKILL.md",
]


def discover_skills() -> dict[str, Path]:
    found: dict[str, Path] = {}
    if not SKILLS_DIR.is_dir():
        return found
    for path in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        found[path.parent.name.upper()] = path
    return found


def safe_read(path: Path) -> str:
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT.resolve()):
        raise ValueError(f"Refusing to read outside repository: {path}")
    if not resolved.is_file():
        raise FileNotFoundError(f"Required NEXUS file not found: {path.relative_to(ROOT)}")
    return resolved.read_text(encoding="utf-8").strip()


def build_pack(skill_names: list[str], mode: str) -> str:
    catalog = discover_skills()
    requested = list(dict.fromkeys(name.strip().upper() for name in skill_names))
    unknown = [name for name in requested if name not in catalog]
    if unknown:
        available = ", ".join(sorted(catalog))
        raise ValueError(f"Unknown skill(s): {', '.join(unknown)}. Available: {available}")

    sections: list[str] = [
        "# NEXUS INFINITY: Portable Prompt Pack",
        f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "This is a portable snapshot. It provides reference instructions only; it does not install tools, grant permissions, or expand the target AI's context window.",
    ]
    ordered = BASE_FILES + [ADAPTERS[mode]] + [catalog[name] for name in requested]
    seen: set[Path] = set()
    for path in ordered:
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        relative = resolved.relative_to(ROOT.resolve()).as_posix()
        sections.extend([f"\n---\n\n## SOURCE FILE: {relative}\n", safe_read(resolved)])
    return "\n".join(sections).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", action="append", default=[], help="Skill folder name, e.g. ROBLOX-STUDIO (repeatable)")
    parser.add_argument("--mode", choices=sorted(ADAPTERS), default="universal", help="Target AI adapter")
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "NEXUS-PROMPT-PACK.md")
    parser.add_argument("--list", action="store_true", help="List available Skills and exit")
    args = parser.parse_args()

    if args.list:
        for name in sorted(discover_skills()):
            print(name)
        return 0
    if not args.skill:
        parser.error("provide at least one --skill, or use --list")

    try:
        content = build_pack(args.skill, args.mode)
        output = args.output if args.output.is_absolute() else (Path.cwd() / args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(content, encoding="utf-8")
        print(f"Created {output} ({len(content)} characters)")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
