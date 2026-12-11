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

    def test_every_adapter_is_present(self) -> None:
        for path in EXPORTER.ADAPTERS.values():
            self.assertTrue(path.is_file(), str(path))


if __name__ == "__main__":
    unittest.main()

## Skill catalog

`catalog_skills.py` scans the current `SKILLS/*/SKILL.md` files at runtime, assigns a lightweight category from the Skill folder name, and supports full-content keyword search.

```bash
python tools/catalog_skills.py
python tools/catalog_skills.py --query "Roblox Luau"
python tools/catalog_skills.py --category programming
python tools/catalog_skills.py --categories
python tools/catalog_skills.py --query "DataStore" --json
```

Categories are heuristic labels, not authoritative metadata. Search requires every query term to occur in the Skill text. The catalog is generated from the checkout, so it does not become stale when Skills are added or edited.
