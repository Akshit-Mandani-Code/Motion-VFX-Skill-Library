import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/select_skills.py"
SPEC = importlib.util.spec_from_file_location("selector", SCRIPT)
selector = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(selector)

class SelectorTests(unittest.TestCase):
    def test_infers_common_video_requirements(self):
        tags, _ = selector.infer_requirements("Create a cinematic 3D product promo with particles and color grade")
        self.assertIn("video-production", tags)
        self.assertIn("3d-scenes", tags)
        self.assertIn("particles", tags)
        self.assertIn("color", tags)

    def test_explicit_tags_are_preserved(self):
        tags, _ = selector.infer_requirements("A simple clip", ["custom-capability"])
        self.assertIn("custom-capability", tags)

    def test_unknown_cost_excluded_in_free_only_mode(self):
        record = {"id":"x","name":"X","capabilities":["motion-graphics"],"license":"MIT","cost":"unknown","api_required":"no","evidence_status":"verified"}
        self.assertIsNone(selector.assess(record, "skills", ["motion-graphics"], "motion graphics", "free_only", False))

    def test_unknown_license_is_flagged(self):
        record = {"id":"x","name":"X","capabilities":["motion-graphics"],"license":"unknown","cost":"free","api_required":"no","evidence_status":"discovered"}
        result = selector.assess(record, "skills", ["motion-graphics"], "motion graphics", "any", False)
        self.assertTrue(any("License is unknown" in x for x in result["risks"]))

    def test_plan_has_safe_execution_contract(self):
        plan = selector.build_plan("A 3D animated product video with music", limit=3)
        self.assertFalse(plan["safety"]["auto_install"])
        self.assertFalse(plan["safety"]["auto_execute"])
        self.assertIn("execution_plan", plan)
        self.assertIn("coverage", plan)

if __name__ == "__main__":
    unittest.main()
