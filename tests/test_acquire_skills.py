import importlib.util, json, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/acquire_skills.py"
SPEC = importlib.util.spec_from_file_location("acquirer", SCRIPT)
acquirer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(acquirer)

class AcquisitionTests(unittest.TestCase):
    def test_accepts_public_github_tree_url(self):
        self.assertEqual(acquirer.parse_source_url("https://github.com/example/repo/tree/main/skills/test-skill"), ("example","repo","main","skills/test-skill"))
    def test_accepts_direct_skill_md_blob_url(self):
        self.assertEqual(acquirer.parse_source_url("https://github.com/example/repo/blob/main/skills/test-skill/SKILL.md"), ("example", "repo", "main", "skills/test-skill"))
    def test_rejects_non_github_source(self):
        with self.assertRaises(acquirer.AcquisitionError): acquirer.parse_source_url("https://evil.example/repo")
    def test_rejects_path_traversal(self):
        with self.assertRaises(acquirer.AcquisitionError): acquirer.safe_relative_path("references/../../payload.py")
    def test_rejects_hidden_files(self):
        with self.assertRaises(acquirer.AcquisitionError): acquirer.safe_relative_path("scripts/.secret")
    def test_rejects_unapproved_top_level_files(self):
        with self.assertRaises(acquirer.AcquisitionError): acquirer.safe_relative_path("package.json")
    def test_validates_skill_frontmatter(self):
        fields = acquirer.parse_skill_md("---\nname: test-skill\ndescription: Helps test skills when requested.\nlicense: MIT\n---\n# Test\n")
        self.assertEqual(fields["name"], "test-skill")
        self.assertEqual(fields["license"], "MIT")
    def test_rejects_invalid_skill_name(self):
        with self.assertRaises(acquirer.AcquisitionError): acquirer.parse_skill_md("---\nname: Bad_Name\ndescription: Invalid.\n---\n")
    def test_verifies_bundle_hashes(self):
        with tempfile.TemporaryDirectory() as temp:
            root, skill = Path(temp)/"bundle", Path(temp)/"bundle"/"skill"
            skill.mkdir(parents=True)
            data = b"---\nname: sample-skill\ndescription: Sample skill for tests.\nlicense: MIT\n---\n# Sample\n"
            (skill/"SKILL.md").write_bytes(data)
            (root/"manifest.json").write_text(json.dumps({"trust":"untrusted_pending_review","skill_name":"sample-skill","files":[{"path":"SKILL.md","size":len(data),"sha256":acquirer.sha256(data)}]}),encoding="utf-8")
            _, loaded, fields = acquirer.verify_bundle(root)
            self.assertEqual(loaded["skill_name"], fields["name"])
            (skill/"SKILL.md").write_text("tampered",encoding="utf-8")
            with self.assertRaises(acquirer.AcquisitionError): acquirer.verify_bundle(root)
    def test_verifies_manifest_file_size(self):
        with tempfile.TemporaryDirectory() as temp:
            root, skill = Path(temp)/"bundle", Path(temp)/"bundle"/"skill"
            skill.mkdir(parents=True)
            data = b"---\\nname: sample-skill\\ndescription: Sample skill for tests.\\nlicense: MIT\\n---\\n# Sample\\n"
            (skill/"SKILL.md").write_bytes(data)
            (root/"manifest.json").write_text(json.dumps({"trust":"untrusted_pending_review","skill_name":"sample-skill","files":[{"path":"SKILL.md","size":1,"sha256":acquirer.sha256(data)}]}),encoding="utf-8")
            with self.assertRaises(acquirer.AcquisitionError):
                acquirer.verify_bundle(root)

    def test_install_refuses_symlinked_adapter_directory(self):
        import argparse
        with tempfile.TemporaryDirectory() as temp:
            root, skill = Path(temp)/"bundle", Path(temp)/"bundle"/"skill"
            skill.mkdir(parents=True)
            data = b"---\\nname: sample-skill\\ndescription: Sample skill for tests.\\nlicense: MIT\\n---\\n# Sample\\n"
            (skill/"SKILL.md").write_bytes(data)
            (root/"manifest.json").write_text(json.dumps({
                "trust":"untrusted_pending_review", "skill_name":"sample-skill",
                "license_evidence":"frontmatter",
                "files":[{"path":"SKILL.md","size":len(data),"sha256":acquirer.sha256(data)}]
            }), encoding="utf-8")
            workspace, outside = Path(temp)/"workspace", Path(temp)/"outside"
            workspace.mkdir()
            outside.mkdir()
            try:
                (workspace/".agents").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Directory symlinks are unavailable on this platform")
            args = argparse.Namespace(bundle=str(root), license_reviewed=True, security_reviewed=True,
                apply=True, scope="project", workspace=str(workspace), home=str(Path(temp)),
                agent="codex")
            with self.assertRaises(acquirer.AcquisitionError):
                acquirer.install_skill(args)
            self.assertFalse((outside/"skills"/"sample-skill").exists())

    def test_agent_target_mappings(self):
        self.assertEqual(acquirer.PROJECT_AGENTS["codex"],".agents/skills")
        self.assertEqual(acquirer.PROJECT_AGENTS["claude"],".claude/skills")
        self.assertEqual(acquirer.PROJECT_AGENTS["copilot"],".github/skills")
        self.assertEqual(acquirer.PROJECT_AGENTS["opencode"],".agents/skills")
        self.assertEqual(acquirer.PROJECT_AGENTS["gemini"],".agents/skills")

if __name__ == "__main__": unittest.main()
