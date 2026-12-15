import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/select_skills.py"
SPEC = importlib.util.spec_from_file_location("selector", SCRIPT)
selector = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(selector)


class SelectorTests(unittest.TestCase):
    def test_infers_common_video_requirements(self):
        tags, _ = selector.infer_requirements(
            "Create a cinematic 3D product promo with particles and color grade"
        )
        self.assertIn("video-production", tags)
        self.assertIn("3d-scenes", tags)
        self.assertIn("particles", tags)
        self.assertIn("color", tags)

    def test_explicit_tags_are_preserved(self):
        tags, evidence = selector.infer_requirements("A simple clip", ["custom-capability"])
        self.assertIn("custom-capability", tags)
        self.assertEqual(evidence["custom-capability"], ["explicit CLI tag"])

    def test_unknown_cost_excluded_in_free_only_mode(self):
        record = {
            "id": "x", "name": "X", "capabilities": ["motion-graphics"],
            "license": "MIT", "cost": "unknown", "api_required": "no",
            "evidence_status": "verified",
        }
        self.assertIsNone(
            selector.assess(record, "skills", ["motion-graphics"], "motion graphics", "free_only", False)
        )

    def test_unknown_api_excluded_in_local_only_mode(self):
        record = {
            "id": "x", "name": "X", "capabilities": ["motion-graphics"],
            "license": "MIT", "cost": "free", "api_required": "unknown",
            "evidence_status": "verified",
        }
        self.assertIsNone(
            selector.assess(record, "skills", ["motion-graphics"], "motion graphics", "any", True)
        )

    def test_unknown_license_is_flagged(self):
        record = {
            "id": "x", "name": "X", "capabilities": ["motion-graphics"],
            "license": "unknown", "cost": "free", "api_required": "no",
            "evidence_status": "discovered",
        }
        result = selector.assess(record, "skills", ["motion-graphics"], "motion graphics", "any", False)
        self.assertTrue(any("License is unknown" in risk for risk in result["risks"]))

    def test_index_only_component_is_flagged(self):
        record = {
            "id": "shatter", "name": "shatter", "capabilities": ["particles"],
            "license": "Apache-2.0", "cost": "free", "api_required": "no",
            "evidence_status": "discovered", "manifest_audit": "index_only",
        }
        result = selector.assess(record, "components", ["particles"], "shatter", "any", False)
        self.assertTrue(any("index-only" in risk for risk in result["risks"]))

    def test_greedy_selection_avoids_redundant_candidates(self):
        candidates = [
            {"id": "a", "kind": "tool", "score": 80, "matched_requirements": ["3d", "rendering"]},
            {"id": "b", "kind": "tool", "score": 99, "matched_requirements": ["3d"]},
            {"id": "c", "kind": "skill", "score": 70, "matched_requirements": ["typography"]},
        ]
        selected = selector._select_minimal(candidates, ["3d", "rendering", "typography"], 3)
        self.assertEqual({x["id"] for x in selected}, {"a", "c"})

    def test_plan_has_safe_execution_contract_and_no_duplicate_alternatives(self):
        fixture = {
            "skills": [{
                "id": "s1", "name": "skill", "capabilities": ["video-production"],
                "license": "MIT", "cost": "free", "api_required": "no",
                "evidence_status": "verified",
            }],
            "components": [],
            "tools": [{
                "id": "t1", "name": "tool", "capabilities": ["rendering"],
                "license": "Apache-2.0", "cost": "free", "api_required": "no",
                "evidence_status": "partially_verified", "integration": "CLI",
            }],
        }
        with patch.object(selector, "load_catalogs", return_value=fixture):
            plan = selector.build_plan("video render", limit=2)
        self.assertFalse(plan["safety"]["auto_install"])
        self.assertFalse(plan["safety"]["auto_execute"])
        self.assertFalse(plan["safety"]["network_access"])
        selected_ids = {x["id"] for x in plan["selected"]}
        alternative_ids = {x["id"] for x in plan["alternatives"]}
        self.assertFalse(selected_ids & alternative_ids)
        self.assertIn("coverage", plan)


if __name__ == "__main__":
    unittest.main()
