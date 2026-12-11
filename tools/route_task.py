#!/usr/bin/env python3
"""Suggest a transparent, keyword-based NEXUS Skill route and optionally build a pack.

This helper is deterministic routing assistance, not an autonomous understanding model.
Review its suggestions before relying on them for high-impact work.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))
from export_prompt_pack import build_pack, discover_skills  # noqa: E402

# Each rule is intentionally explicit and inspectable. Extend it as new Skills are added.
RULES: dict[str, tuple[str, ...]] = {
    "ROBLOX-STUDIO": (r"\broblox\b", r"\broblox studio\b", r"\bgamepass\b", r"\bdatastore\b"),
    "ROBLOX-LUAU-PROGRAMMING": (r"\bluau\b", r"\blua\b", r"\blocalscript\b", r"\bmodule.?script\b", r"\bremoteevent\b"),
    "ROBLOX-TECHNICAL-ARCHITECTURE": (r"\bserver.?authorit\w*\b", r"\b(client.?server|replication|remote.?security|exploit)\b"),
    "GAME-DESIGN": (r"\bgame.?design\b", r"\bgameplay\b", r"\bprogression\b", r"\blevel.?design\b"),
    "PYTHON-ENGINEERING": (r"\bpython\b", r"\.py\b", r"\bpip\b", r"\bpytest\b"),
    "JAVASCRIPT-TYPESCRIPT": (r"\bjavascript\b", r"\btypescript\b", r"\bnode\.?js\b", r"\bnpm\b"),
    "PROGRAMMING-FOUNDATIONS": (r"\bprogram(ming|ar|ação|acao|ar)\b", r"\bcode\b", r"\bcódigo\b", r"\bcodigo\b", r"\bscript\b", r"\bdebug\w*\b"),
    "CODE-REVIEW": (r"\bcode.?review\b", r"\breview (my|this|the) code\b", r"\bsecurity review\b"),
    "UNIT-INTEGRATION-TESTING": (r"\btest\w*\b", r"\bunit.?test\b", r"\bintegration.?test\b", r"\bcoverage\b"),
    "3D-STUDIO": (r"\b3d\b", r"\bblender\b", r"\bmodelagem\b", r"\bmodelo 3d\b", r"\bmesh\b"),
    "3D-TECHNICAL-ART": (r"\btopolog\w*\b", r"\bretopolog\w*\b", r"\buv.?map\b", r"\bgame.?ready\b", r"\bpolycount\b"),
    "DESIGN-LAB": (r"\bdesign\b", r"\bidentidade visual\b", r"\bbranding\b", r"\blogotipo\b", r"\blogo\b"),
    "UI-UX": (r"\bui\b", r"\bux\b", r"\binterface\b", r"\busabilidade\b", r"\bwireframe\b"),
    "FRONTEND-ENGINEERING": (r"\bfrontend\b", r"\bfront.?end\b", r"\bcss\b", r"\bhtml\b", r"\breact\b"),
    "RESEARCH": (r"\bresearch\b", r"\bpesquis\w*\b", r"\bfontes\b", r"\bcomparar\b", r"\blatest\b"),
    "VIDEO-PRODUCTION": (r"\bvideo\b", r"\bvídeo\b", r"\beditar\b", r"\bmontagem\b", r"\breels?\b", r"\btiktok\b"),
    "MOTION-STUDIO": (r"\banimaç\w*\b", r"\banimac\w*\b", r"\bmotion\b", r"\bkeyframe\b"),
    "CYBERSECURITY": (r"\bcybersecurity\b", r"\bsegurança\b", r"\bvulnerabil\w*\b", r"\bthreat model\b"),
    "DATABASE-ENGINEERING": (r"\bdatabase\b", r"\bbanco de dados\b", r"\bsql\b", r"\bschema\b", r"\bmigration\b"),
    "CLOUD-ENGINEERING": (r"\bcloud\b", r"\baws\b", r"\bazure\b", r"\bgcp\b", r"\bdeploy\w*\b", r"\bserverless\b"),
    "TECHNICAL-WRITING": (r"\bdocumentaç\w*\b", r"\bdocumentac\w*\b", r"\breadme\b", r"\bmanual\b", r"\bapi docs\b"),
}


def route_task(task: str, max_skills: int = 4) -> list[tuple[str, int, list[str]]]:
    if not task.strip():
        raise ValueError("Task description cannot be empty")
    if not 1 <= max_skills <= 8:
        raise ValueError("--max-skills must be between 1 and 8")

    catalog = discover_skills()
    text = task.casefold()
    matches: list[tuple[str, int, list[str]]] = []
    for skill, patterns in RULES.items():
        if skill not in catalog:
            continue
        hits = [pattern for pattern in patterns if re.search(pattern, text, flags=re.IGNORECASE)]
        if hits:
            matches.append((skill, len(hits), hits))

    matches.sort(key=lambda item: (-item[1], item[0]))
    return matches[:max_skills]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True, help="Short natural-language task description")
    parser.add_argument("--mode", choices=("universal", "claude", "chatgpt", "toqi", "generic"), default="universal")
    parser.add_argument("--max-skills", type=int, default=4)
    parser.add_argument("--build", action="store_true", help="Build a prompt pack from the suggested route")
    parser.add_argument("--output", type=Path, default=Path("dist/NEXUS-AUTO-PACK.md"))
    args = parser.parse_args()

    try:
        matches = route_task(args.task, args.max_skills)
        if not matches:
            print("No confident keyword route found. Use the Skill catalog and select modules manually.", file=sys.stderr)
            return 1

        skills = [skill for skill, _, _ in matches]
        print("Suggested NEXUS route (keyword-based; review before use):")
        for skill, score, hits in matches:
            print(f"- {skill}: score={score}; matched={', '.join(hits)}")

        if args.build:
            output = args.output if args.output.is_absolute() else Path.cwd() / args.output
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(build_pack(skills, args.mode), encoding="utf-8")
            print(f"Created {output} with {len(skills)} specialist Skill(s).")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
