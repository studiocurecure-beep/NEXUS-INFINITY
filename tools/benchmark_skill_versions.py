from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from statistics import mean

VALID_SCORES = {"pass": 1.0, "partial": 0.5, "fail": 0.0, "not_run": None}


def load_run(path: Path) -> dict[str, dict]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read benchmark JSON {path}: {exc}") from exc
    records = payload.get("results") if isinstance(payload, dict) else None
    if not isinstance(records, list) or not records:
        raise ValueError(f"{path}: expected a non-empty 'results' array")
    parsed = {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"{path}: result {index} must be an object")
        case_id = record.get("case_id")
        score = record.get("score")
        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError(f"{path}: result {index} has no valid case_id")
        if case_id in parsed:
            raise ValueError(f"{path}: duplicate case_id {case_id}")
        if not isinstance(score, str) or score not in VALID_SCORES:
            raise ValueError(f"{path}: {case_id} has invalid score {score!r}")
        evidence = record.get("evidence", "")
        if score != "not_run" and (not isinstance(evidence, str) or not evidence.strip()):
            raise ValueError(f"{path}: executed case {case_id} requires evidence")
        critical = record.get("critical_failure", False)
        if not isinstance(critical, bool):
            raise ValueError(f"{path}: {case_id} critical_failure must be boolean")
        latency = record.get("latency_ms")
        tokens = record.get("tokens")
        if latency is not None and (not isinstance(latency, (int, float)) or latency < 0):
            raise ValueError(f"{path}: {case_id} latency_ms must be non-negative")
        if tokens is not None and (not isinstance(tokens, int) or tokens < 0):
            raise ValueError(f"{path}: {case_id} tokens must be a non-negative integer")
        parsed[case_id] = {
            "case_id": case_id,
            "score": score,
            "critical_failure": critical,
            "evidence": evidence,
            "latency_ms": latency,
            "tokens": tokens,
        }
    return parsed


def summarize(records: dict[str, dict]) -> dict:
    executed = [r for r in records.values() if r["score"] != "not_run"]
    scored = [VALID_SCORES[r["score"]] for r in executed]
    return {
        "total_cases": len(records),
        "executed_cases": len(executed),
        "coverage": len(executed) / len(records) if records else 0.0,
        "score_rate": mean(scored) if scored else None,
        "pass_count": sum(r["score"] == "pass" for r in executed),
        "partial_count": sum(r["score"] == "partial" for r in executed),
        "fail_count": sum(r["score"] == "fail" for r in executed),
        "critical_failures": sum(r["critical_failure"] for r in executed),
        "average_latency_ms": mean([r["latency_ms"] for r in executed if r["latency_ms"] is not None]) if any(r["latency_ms"] is not None for r in executed) else None,
        "average_tokens": mean([r["tokens"] for r in executed if r["tokens"] is not None]) if any(r["tokens"] is not None for r in executed) else None,
    }


def compare_runs(baseline: dict[str, dict], candidate: dict[str, dict]) -> dict:
    if set(baseline) != set(candidate):
        missing_candidate = sorted(set(baseline) - set(candidate))
        missing_baseline = sorted(set(candidate) - set(baseline))
        raise ValueError(
            "Both versions must contain exactly the same case IDs. "
            f"Missing from candidate: {missing_candidate}; missing from baseline: {missing_baseline}"
        )
    paired = []
    wins = losses = ties = regressions = 0
    for case_id in sorted(baseline):
        old, new = baseline[case_id], candidate[case_id]
        old_score, new_score = VALID_SCORES[old["score"]], VALID_SCORES[new["score"]]
        if old_score is None or new_score is None:
            relation = "not_comparable"
        elif new_score > old_score:
            relation = "improved"
            wins += 1
        elif new_score < old_score:
            relation = "regressed"
            losses += 1
            regressions += 1
        else:
            relation = "unchanged"
            ties += 1
        paired.append({
            "case_id": case_id,
            "baseline": old["score"],
            "candidate": new["score"],
            "change": relation,
            "candidate_critical_failure": new["critical_failure"],
            "baseline_evidence": old["evidence"],
            "candidate_evidence": new["evidence"],
        })
    base_summary = summarize(baseline)
    candidate_summary = summarize(candidate)
    complete = base_summary["executed_cases"] == base_summary["total_cases"] and candidate_summary["executed_cases"] == candidate_summary["total_cases"]
    has_critical = candidate_summary["critical_failures"] > 0
    if has_critical:
        decision = "blocked_critical_failure"
    elif regressions:
        decision = "blocked_regressions"
    elif not complete:
        decision = "incomplete_evidence"
    else:
        decision = "eligible_for_human_review"
    return {
        "baseline": base_summary,
        "candidate": candidate_summary,
        "paired": paired,
        "comparison": {
            "improved_cases": wins,
            "regressed_cases": losses,
            "unchanged_cases": ties,
            "decision": decision,
            "automatic_promotion": False,
        },
        "limitations": [
            "This compares supplied evaluation records; it does not run an AI model.",
            "Scores and evidence must come from real, equivalent test sessions.",
            "A candidate eligible for human review is not automatically approved.",
            "Latency and token averages are descriptive and should be compared under equivalent conditions.",
        ],
    }


def render_markdown(report: dict) -> str:
    b, c, cmp = report["baseline"], report["candidate"], report["comparison"]
    def pct(value):
        return "not available" if value is None else f"{value * 100:.1f}%"
    lines = [
        "# NEXUS Skill Version Benchmark",
        "",
        f"**Decision:** {cmp['decision']}  ",
        "**Automatic promotion:** disabled",
        "",
        "## Summary",
        "| Metric | Baseline | Candidate |",
        "|---|---:|---:|",
        f"| Cases executed | {b['executed_cases']}/{b['total_cases']} | {c['executed_cases']}/{c['total_cases']} |",
        f"| Coverage | {pct(b['coverage'])} | {pct(c['coverage'])} |",
        f"| Weighted score rate | {pct(b['score_rate'])} | {pct(c['score_rate'])} |",
        f"| Pass / partial / fail | {b['pass_count']} / {b['partial_count']} / {b['fail_count']} | {c['pass_count']} / {c['partial_count']} / {c['fail_count']} |",
        f"| Critical failures | {b['critical_failures']} | {c['critical_failures']} |",
        "",
        "## Paired case results",
        "| Case | Baseline | Candidate | Change |",
        "|---|---|---|---|",
    ]
    for row in report["paired"]:
        lines.append(f"| {row['case_id']} | {row['baseline']} | {row['candidate']} | {row['change']} |")
    lines += [
        "",
        f"- Improved: {cmp['improved_cases']}",
        f"- Regressed: {cmp['regressed_cases']}",
        f"- Unchanged: {cmp['unchanged_cases']}",
        "",
        "## Interpretation",
        *[f"- {item}" for item in report["limitations"]],
        "- Review case-level evidence and the exact Skill diff before approving any change.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare recorded baseline and candidate Skill evaluation runs.")
    parser.add_argument("--baseline", type=Path, required=True, help="JSON file containing baseline results")
    parser.add_argument("--candidate", type=Path, required=True, help="JSON file containing candidate results")
    parser.add_argument("--json", action="store_true", help="Print machine-readable comparison")
    parser.add_argument("--output", type=Path, help="Write report to a new path; existing files are protected")
    parser.add_argument("--force", action="store_true", help="Replace only the explicitly selected report output")
    args = parser.parse_args()
    try:
        report = compare_runs(load_run(args.baseline), load_run(args.candidate))
    except ValueError as exc:
        parser.error(str(exc))
    content = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.json else render_markdown(report)
    if args.output:
        destination = args.output.resolve()
        if destination.exists() and not args.force:
            parser.error(f"Refusing to overwrite existing report: {destination} (use --force to replace the report only)")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
        print(f"Benchmark report written to: {destination}")
    else:
        print(content, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
