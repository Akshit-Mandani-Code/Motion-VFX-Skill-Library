import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for module_name in ("plan_dependencies", "select_skills"):
    spec = importlib.util.spec_from_file_location(module_name, ROOT / "scripts" / f"{module_name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    globals()[module_name] = module


class DependencyPlannerTests(unittest.TestCase):
    def test_no_probe_never_runs_executables(self):
        check = {"type": "executable", "name": "definitely-not-a-real-command", "version_args": ["--version"]}
        self.assertEqual(plan_dependencies.run_check(check, probe=False)["status"], "not_checked")

    def test_manual_check_is_not_claimed_available(self):
        check = {"type": "manual", "name": "gpu", "purpose": "GPU"}
        self.assertEqual(plan_dependencies.run_check(check)["status"], "manual_check_required")

    def test_missing_executable_is_reported(self):
        check = {"type": "executable", "name": "motion-vfx-command-that-does-not-exist", "version_args": ["--version"]}
        self.assertEqual(plan_dependencies.run_check(check)["status"], "missing")

    def test_report_keeps_unknown_skill_requirements_unknown(self):
        selection = {"schema_version": "1.0.0", "selected": [{"id": "community-skill", "name": "Community", "kind": "skill"}]}
        report = plan_dependencies.build_report(selection, probe=False)
        self.assertEqual(report["unknown_prerequisites"][0]["id"], "community-skill")
        self.assertFalse(report["safety"]["skill_code_executed"])

    def test_prepare_report_has_selection_and_prerequisites(self):
        selection = select_skills.build_plan("Create a 3D video with rendering")
        report = plan_dependencies.build_report(selection, probe=False, agent="codex")
        self.assertIn("selected_prerequisites", report)
        self.assertEqual(report["agent_target"], "codex")

    def test_unknown_components_are_not_silently_dropped(self):
        selection = {"selected": [{"id": "unmapped-component", "name": "Unknown component", "kind": "component"}]}
        report = plan_dependencies.build_report(selection, probe=False)
        self.assertEqual(report["unknown_prerequisites"][0]["id"], "unmapped-component")

    def test_bundle_metadata_is_reported_as_untrusted(self):
        with tempfile.TemporaryDirectory() as temp:
            bundle = Path(temp)
            (bundle / "manifest.json").write_text(json.dumps({
                "skill_name": "test-skill", "source": "https://github.com/example/repo",
                "commit": "abc", "trust": "untrusted_pending_review",
                "license_evidence": "unknown", "frontmatter": {"compatibility": "Python 3.11"}
            }), encoding="utf-8")
            report = plan_dependencies.build_report({"selected": []}, [temp], probe=False)
            self.assertEqual(report["acquired_skill_bundles"][0]["trust"], "untrusted_pending_review")


if __name__ == "__main__":
    unittest.main()
