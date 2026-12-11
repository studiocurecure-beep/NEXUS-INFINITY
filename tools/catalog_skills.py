#!/usr/bin/env python3
"""Discover, search, and export a live catalog of NEXUS Skills."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "SKILLS"

CATEGORY_RULES = [
    ("roblox", ("roblox",)),
    ("programming", ("programming", "python", "javascript", "typescript", "rust", "golang", "java", "kotlin", "cpp", "sql", "code", "debug", "testing", "compiler", "api", "backend", "frontend", "database", "software", "git", "build", "devops", "cloud", "docker", "kubernetes")),
    ("3d-and-game-development", ("3d", "game", "animation", "rigging", "spatial", "creative-computing")),
    ("design-and-user-experience", ("design", "ux", "ui", "accessibility", "information-architecture", "conversational")),
    ("research-and-analysis", ("research", "scientific", "data", "financial", "analytics", "simulation", "knowledge", "retrieval")),
    ("ai-and-agents", ("agent", "memory", "reasoning", "understanding", "multimodal", "machine-learning", "computer-vision", "speech", "video", "spatial-intelligence")),
    ("security-and-governance", ("security", "secure", "privacy", "incident", "governance", "human-in-the-loop", "safety")),
    ("writing-and-communication", ("writing", "documentation", "localization", "language", "communication", "content")),
]

def infer_category(slug: str) -> str:
    normalized = slug.casefold()
    for category, needles in CATEGORY_RULES:
        if any(needle in normalized for needle in needles):
            return category
    return "general"

def extract_summary(content: str) -> str:
    lines = content.splitlines()
    preferred = re.compile(r"^##\\s+(purpose|mission|overview|description)\\s*$", re.IGNORECASE)
    for index, line in enumerate(lines):
        if preferred.match(line.strip()):
            for candidate in lines[index + 1:]:
                value = candidate.strip()
                if value and not value.startswith("#") and not value.startswith("```"):
                    return re.sub(r"\\s+", " ", value).strip()
    for line in lines:
        value = line.strip()
        if value and not value.startswith("#") and not value.startswith("```"):
            return re.sub(r"\\s+", " ", value).strip()
    return "No summary declared."

def discover_catalog() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    if not SKILLS_DIR.is_dir():
        return records
    for path in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        if path.parent.name.casefold() == "core":
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        slug = path.parent.name
        heading = next((line[2:].strip() for line in content.splitlines() if line.startswith("# ")), slug)
        records.append({
            "id": slug.upper(),
            "name": heading,
            "category": infer_category(slug),
            "summary": extract_summary(content),
            "path": path.relative_to(ROOT).as_posix(),
            "search_text": (slug + " " + heading + " " + content).casefold(),
        })
    return records

def search_catalog(records: list[dict[str, str]], query: str = "", category: str = "") -> list[dict[str, str]]:
    terms = [term for term in re.findall(r"[\\w-]+", query.casefold()) if term]
    category_key = category.strip().casefold().replace("_", "-")
    filtered = []
    for record in records:
        if category_key and record["category"] != category_key:
            continue
        if terms and not all(term in record["search_text"] for term in terms):
            continue
        filtered.append(record)
    return filtered

def render_markdown(records: list[dict[str, str]]) -> str:
    lines = ["# NEXUS Skill Catalog", "", f"Skills encontradas: {len(records)}", "", "| Skill | Categoria | Descrição | Arquivo |", "|---|---|---|---|"]
    for item in records:
        summary = item["summary"].replace("|", "\\\\|")
        lines.append(f'| {item["id"]} | {item["category"]} | {summary} | {item["path"]} |')
    return "\\n".join(lines) + "\\n"

def public_records(records: list[dict[str, str]]) -> list[dict[str, str]]:
    return [{key: item[key] for key in ("id", "name", "category", "summary", "path")} for item in records]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="", help="Search Skill names and full Skill contents")
    parser.add_argument("--category", default="", help="Filter by category slug")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output", type=Path, help="Write the catalog to a file instead of stdout")
    parser.add_argument("--categories", action="store_true", help="List available category names")
    args = parser.parse_args()
    records = discover_catalog()
    if args.categories:
        for category in sorted({item["category"] for item in records}):
            print(category)
        return 0
    matches = search_catalog(records, args.query, args.category)
    rendered = json.dumps(public_records(matches), ensure_ascii=False, indent=2) + "\\n" if args.format == "json" else render_markdown(matches)
    if args.output:
        output = args.output if args.output.is_absolute() else Path.cwd() / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
        print(f"Catalog written to {output} ({len(matches)} Skills)")
    else:
        sys.stdout.write(rendered)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
