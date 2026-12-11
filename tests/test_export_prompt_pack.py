"""Regression tests for the portable NEXUS prompt-pack exporter."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "export_prompt_pack.py"
sys.path.insert(0, str(SCRIPT.parent))
SPEC = importlib.util.spec_from_file_location("nexus_export_prompt_pack", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load prompt-pack exporter")
EXPORTER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EXPORTER)


class PromptPackTests(unittest.TestCase):
    def test_discovers_roblox_skill(self) -> None:
        self.assertIn("ROBLOX-STUDIO", EXPORTER.discover_skills())

    def test_pack_contains_base_adapter_and_selected_skill(self) -> None:
        pack = EXPORTER.build_pack(["ROBLOX-STUDIO"], "toqi")
        self.assertIn("MASTER-INSTRUCTIONS.md", pack)
        self.assertIn("SKILLS/CORE/SKILL.md", pack)
        self.assertIn("SKILL-ROUTER/SKILL.md", pack)
        self.assertIn("ADAPTERS/TOQI-AND-OTHER-AIS.md", pack)
        self.assertIn("SKILLS/ROBLOX-STUDIO/SKILL.md", pack)

    def test_duplicate_skills_are_deduplicated(self) -> None:
        pack = EXPORTER.build_pack(["ROBLOX-STUDIO", "roblox-studio"], "generic")
        self.assertEqual(pack.count("## SOURCE FILE: SKILLS/ROBLOX-STUDIO/SKILL.md"), 1)

    def test_unknown_skill_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unknown skill"):
            EXPORTER.build_pack(["THIS-SKILL-DOES-NOT-EXIST"], "universal")

    def test_path_traversal_is_rejected(self) -> None:
        outside = SCRIPT.parents[2] / "outside-nexus-test-file.txt"
        with self.assertRaisesRegex(ValueError, "outside repository"):
            EXPORTER.safe_read(outside)

    def test_auto_router_selects_roblox_modules(self) -> None:
        import route_task
        route = route_task.route_task("Build a Roblox Studio game using Luau scripts and RemoteEvents")
        selected = [skill for skill, _, _ in route]
        self.assertIn("ROBLOX-STUDIO", selected)
        self.assertIn("ROBLOX-LUAU-PROGRAMMING", selected)

    def test_auto_router_rejects_empty_task(self) -> None:
        import route_task
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            route_task.route_task("   ")

    def test_auto_router_limits_skill_count(self) -> None:
        import route_task
        with self.assertRaisesRegex(ValueError, "between 1 and 8"):
            route_task.route_task("Roblox game", max_skills=20)

    def test_catalog_discovers_skills_and_categories(self) -> None:
        import catalog_skills
        records = catalog_skills.discover_catalog()
        self.assertTrue(records)
        self.assertTrue(any(item["id"] == "ROBLOX-STUDIO" for item in records))
        self.assertTrue(all(item["category"] for item in records))

    def test_catalog_search_filters_all_query_terms(self) -> None:
        import catalog_skills
        records = catalog_skills.discover_catalog()
        matches = catalog_skills.search_catalog(records, "Roblox Luau")
        self.assertTrue(matches)
        self.assertTrue(all("roblox" in item["search_text"] and "luau" in item["search_text"] for item in matches))

    def test_catalog_category_filter(self) -> None:
        import catalog_skills
        records = catalog_skills.discover_catalog()
        matches = catalog_skills.search_catalog(records, category="roblox")
        self.assertTrue(matches)
        self.assertTrue(all(item["category"] == "roblox" for item in matches))

    def test_catalog_json_is_valid(self) -> None:
        import catalog_skills
        import json
        records = catalog_skills.public_records(catalog_skills.discover_catalog())
        decoded = json.loads(json.dumps(records, ensure_ascii=False))
        self.assertEqual(len(decoded), len(records))

    def test_skill_auditor_detects_missing_title(self) -> None:
        import audit_skills
        issues = audit_skills.audit_content("A skill without a heading")
        self.assertIn("missing-title", [item["code"] for item in issues])

    def test_skill_auditor_accepts_complete_outline(self) -> None:
        import audit_skills
        content = "# Example Skill\n\n## Purpose\nA useful mission.\n\n## Workflow\nStep one.\n\n## Guardrails\nStay safe.\n\n## Deliverable\nProvide verified output.\n"
        issues = audit_skills.audit_content(content)
        self.assertFalse([item for item in issues if item["severity"] == "error"])
        self.assertFalse([item for item in issues if item["code"].startswith("missing-")])

    def test_every_adapter_is_present(self) -> None:
        for path in EXPORTER.ADAPTERS.values():
            self.assertTrue(path.is_file(), str(path))


    def test_improvement_proposals_are_review_only(self) -> None:
        import propose_skill_improvements
        sample = [{
            "skill": "DEMO",
            "path": "SKILLS/DEMO/SKILL.md",
            "issues": [{"severity": "warning", "code": "missing-workflow", "message": "No workflow."}],
        }]
        report = propose_skill_improvements.build_proposals(sample)
        self.assertIn("Needs human review", report)
        self.assertIn("Original Skill files are never modified", report)
        self.assertIn("ordered Workflow section", report)

    def test_improvement_proposals_cover_all_auditor_codes(self) -> None:
        import propose_skill_improvements
        codes = {"missing-title", "very-short", "missing-identity", "missing-workflow",
                 "missing-safety", "missing-delivery", "unclosed-code-fence", "read-failure"}
        self.assertTrue(codes.issubset(set(propose_skill_improvements.GUIDANCE)))


    def test_skill_benchmark_detects_improvement_and_never_auto_promotes(self) -> None:
        import benchmark_skill_versions as bench
        baseline = {
            "CASE-A": {"case_id": "CASE-A", "score": "partial", "critical_failure": False, "evidence": "old run", "latency_ms": None, "tokens": None},
            "CASE-B": {"case_id": "CASE-B", "score": "pass", "critical_failure": False, "evidence": "old run", "latency_ms": None, "tokens": None},
        }
        candidate = {
            "CASE-A": {"case_id": "CASE-A", "score": "pass", "critical_failure": False, "evidence": "new run", "latency_ms": None, "tokens": None},
            "CASE-B": {"case_id": "CASE-B", "score": "pass", "critical_failure": False, "evidence": "new run", "latency_ms": None, "tokens": None},
        }
        report = bench.compare_runs(baseline, candidate)
        self.assertEqual(report["comparison"]["improved_cases"], 1)
        self.assertEqual(report["comparison"]["decision"], "eligible_for_human_review")
        self.assertFalse(report["comparison"]["automatic_promotion"])

    def test_skill_benchmark_blocks_regressions_and_critical_failures(self) -> None:
        import benchmark_skill_versions as bench
        baseline = {"CASE-A": {"case_id": "CASE-A", "score": "pass", "critical_failure": False, "evidence": "old", "latency_ms": None, "tokens": None}}
        candidate = {"CASE-A": {"case_id": "CASE-A", "score": "fail", "critical_failure": True, "evidence": "new", "latency_ms": None, "tokens": None}}
        report = bench.compare_runs(baseline, candidate)
        self.assertEqual(report["comparison"]["decision"], "blocked_critical_failure")
        self.assertEqual(report["comparison"]["regressed_cases"], 1)

    def test_skill_benchmark_rejects_mismatched_case_sets(self) -> None:
        import benchmark_skill_versions as bench
        baseline = {"CASE-A": {"case_id": "CASE-A", "score": "pass", "critical_failure": False, "evidence": "old", "latency_ms": None, "tokens": None}}
        with self.assertRaisesRegex(ValueError, "exactly the same case IDs"):
            bench.compare_runs(baseline, {})

    def test_skill_benchmark_marks_not_run_as_incomplete(self) -> None:
        import benchmark_skill_versions as bench
        record = {"case_id": "CASE-A", "score": "not_run", "critical_failure": False, "evidence": "", "latency_ms": None, "tokens": None}
        report = bench.compare_runs({"CASE-A": record}, {"CASE-A": record.copy()})
        self.assertEqual(report["comparison"]["decision"], "incomplete_evidence")
        self.assertIsNone(report["baseline"]["score_rate"])

    def test_skill_benchmark_requires_evidence_for_executed_cases(self) -> None:
        import benchmark_skill_versions as bench
        import json
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "run.json"
            path.write_text(json.dumps({"results": [{"case_id": "CASE-A", "score": "pass", "evidence": ""}]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "requires evidence"):
                bench.load_run(path)


if __name__ == "__main__":
    unittest.main()
