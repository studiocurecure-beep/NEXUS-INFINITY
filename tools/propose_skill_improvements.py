from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from audit_skills import audit_repository


GUIDANCE = {
    "missing-title": "Add one clear level-one title naming the Skill. Keep any existing frontmatter intact.",
    "very-short": "Expand the Skill only where needed: define its purpose, required inputs, practical workflow, guardrails, failure handling, and a verifiable deliverable. Avoid filler.",
    "missing-identity": "Add a concise Purpose or Mission section explaining when this Skill should be selected and what outcome it owns.",
    "missing-workflow": "Add an ordered Workflow section with actionable steps, decision points, and expected intermediate outputs.",
    "missing-safety": "Add Guardrails or Safety guidance covering permissions, untrusted inputs, privacy, risky side effects, and escalation where relevant.",
    "missing-delivery": "Add a Deliverable or Validation section defining what a complete result contains and how it is checked.",
    "unclosed-code-fence": "Find the unmatched Markdown code fence and close it, preserving the intended code block language and content.",
    "read-failure": "Resolve the file encoding or access problem, then rerun the auditor before proposing content changes.",
}


def build_proposals(results: list[dict]) -> str:
    lines = [
        "# NEXUS Skill Improvement Proposals",
        "",
        "> This is a review queue, not an auto-fix. Original Skill files are never modified by this tool.",
        "",
        "## Approval workflow",
        "1. Review the finding and proposed change in context.",
        "2. Edit a separate candidate copy or branch.",
        "3. Run the Skill auditor, repository validator, and relevant regression tests.",
        "4. Compare behavior against the relevant evaluation cases.",
        "5. Merge only after a human approves the exact diff and evidence.",
        "",
        "## Summary",
    ]
    issue_count = sum(len(item.get("issues", [])) for item in results)
    lines += [f"- Skills scanned: {len(results)}", f"- Findings: {issue_count}", ""]
    findings = [(item, issue) for item in results for issue in item.get("issues", [])]
    if not findings:
        lines += ["No findings were reported by the current structural auditor.", ""]
    for item, issue in findings:
        code = issue.get("code", "unknown")
        lines += [
            f"### {item.get('skill', 'Unknown')} · {code}",
            f"- File: `{item.get('path', '')}`",
            f"- Severity: **{issue.get('severity', 'unknown')}**",
            f"- Auditor finding: {issue.get('message', 'No message supplied')}",
            f"- Suggested improvement: {GUIDANCE.get(code, 'Inspect the finding, determine its root cause, and propose the smallest evidence-backed correction.')}",
            "- Status: **Needs human review**",
            "",
        ]
    lines += [
        "## Limitations",
        "- Suggestions are heuristic and may not fit the Skill's domain.",
        "- Structural warnings do not prove that a Skill is incorrect.",
        "- This report does not rewrite files, create commits, or claim tests passed.",
        "- Re-run the auditor after any approved change; compare behavior, not just headings.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate human-reviewed improvement proposals from the NEXUS Skill auditor.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable findings and suggestions.")
    parser.add_argument("--output", type=Path, help="Write a report to a new path; existing files are protected.")
    parser.add_argument("--force", action="store_true", help="Allow replacing the explicitly selected report output only.")
    args = parser.parse_args()

    results = audit_repository()
    report = build_proposals(results)
    if args.json:
        payload = {
            "skills_scanned": len(results),
            "findings": [
                {
                    "skill": item.get("skill"),
                    "path": item.get("path"),
                    "severity": issue.get("severity"),
                    "code": issue.get("code"),
                    "message": issue.get("message"),
                    "suggestion": GUIDANCE.get(issue.get("code"), "Review and propose the smallest evidence-backed correction."),
                    "status": "needs-human-review",
                }
                for item in results for issue in item.get("issues", [])
            ],
            "writes_skill_files": False,
            "auto_approval": False,
        }
        report = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"

    if args.output:
        destination = args.output.resolve()
        if not args.force and destination.exists():
            parser.error(f"Refusing to overwrite existing report: {destination} (use --force to replace the report only)")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(report, encoding="utf-8")
        print(f"Proposal report written to: {destination}")
    else:
        print(report, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
