"""The prompt files in workflows/model_prompts/ are what the code sends, and the prompt hashes match the run receipts.

Offline: renders every prompt with analysis/scripts/export_model_prompts.py (no API client, no credential file).
"""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("export_model_prompts", ROOT / "analysis" / "scripts" / "export_model_prompts.py")
emp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(emp)

DAS_HASH = "fea5a7ace5f4c907777f65c098a1504b003934299ef8efb8fa13199f29ba16cf"
AUDIT_HASH = "21894a4438ab2c8372df9b1bb44e12f146fffbe417bcc72482103b7b34174698"
DAS_RECEIPTS = ["data/semantic_screen/das_topic_2026-10-29/prepare_manifest.json",
                "data/semantic_screen/das_topic_2026-10-29/batch.json",
                "docs/das_screen_checks_2026-11-06/second_batch/prepare_manifest.json",
                "docs/das_screen_checks_2026-11-06/second_batch/batch.json",
                "docs/das_screen_checks_2026-11-06/second_batch/collect_manifest.json"]
AUDIT_RECEIPTS = ["docs/ai_ready_audit_2026-12-07/screen/manifest.json",
                  "docs/ai_ready_audit_2026-12-07/screen/batch.json",
                  "docs/ai_ready_audit_2026-12-07/screen/collect_manifest.json"]


class ModelPromptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = emp.render()

    def test_committed_files_equal_the_rendered_prompts(self):
        for rel, data in self.files.items():
            with self.subTest(file=rel):
                path = emp.OUT / rel
                self.assertTrue(path.is_file(), f"missing {path}; run analysis/scripts/export_model_prompts.py")
                self.assertEqual(path.read_bytes(), data, f"{rel} differs from what the code renders")

    def test_no_stale_generated_files(self):
        on_disk = {p.relative_to(emp.OUT).as_posix() for p in emp.OUT.rglob("*") if p.is_file() and p.name != "README.md"}
        self.assertEqual(on_disk - set(self.files), set())

    def test_every_prompt_folder_has_a_readme(self):
        folders = {Path(rel).parent for rel in self.files}
        for folder in folders | {Path(".")}:
            with self.subTest(folder=str(folder)):
                self.assertTrue((emp.OUT / folder / "README.md").is_file() or (emp.OUT / folder.parent / "README.md").is_file())

    def test_das_prompt_hash_recomputes_to_the_recorded_value(self):
        from ai_readiness import semantic_screen as ss
        self.assertEqual(ss.prompt_sha256(ss.DEFAULT_MODEL, ss.DEFAULT_EFFORT), DAS_HASH)
        self.assertEqual(emp.RECORDED["das_semantic_screen"], DAS_HASH)
        params = json.loads(self.files["das_semantic_screen_2026-10-29/request_parameters.json"])
        self.assertEqual(params["prompt_sha256"], DAS_HASH)
        for receipt in DAS_RECEIPTS:
            with self.subTest(receipt=receipt):
                record = json.loads((ROOT / receipt).read_text())
                self.assertEqual(record["prompt_sha256"], DAS_HASH)
                self.assertEqual(record.get("model", "claude-opus-5-5"), "claude-opus-5-5")
        checks = json.loads((ROOT / "docs/das_screen_checks_2026-11-06/checks.json").read_text())
        for batch in ("first_batch", "second_batch"):
            self.assertEqual(checks[batch]["prompt_sha256"], DAS_HASH)

    def test_audit_prompt_hash_recomputes_to_the_recorded_value(self):
        from ai_readiness import readiness_audit as ra
        self.assertEqual(ra.prompt_sha256(ra.DEFAULT_MODEL, ra.DEFAULT_EFFORT), AUDIT_HASH)
        self.assertEqual(emp.RECORDED["ai_ready_audit"], AUDIT_HASH)
        params = json.loads(self.files["ai_ready_audit_2026-12-07/request_parameters.json"])
        self.assertEqual(params["prompt_sha256"], AUDIT_HASH)
        for receipt in AUDIT_RECEIPTS:
            with self.subTest(receipt=receipt):
                record = json.loads((ROOT / receipt).read_text())
                self.assertEqual(record["prompt_sha256"], AUDIT_HASH)
                self.assertEqual(record.get("model", "claude-opus-5-5"), "claude-opus-5-5")

    def test_das_screen_rows_name_one_model_and_one_prompt(self):
        rows = [json.loads(line) for line in
                (ROOT / "data/semantic_screen/das_topic_2026-10-29/screen_semantic.jsonl").read_text().splitlines() if line.strip()]
        self.assertEqual(len(rows), 1423)
        self.assertEqual({r["model"] for r in rows}, {"claude-opus-5-5"})
        self.assertEqual({r["prompt_sha256"] for r in rows}, {DAS_HASH})

    def test_rendering_leaves_the_api_client_unloaded(self):
        import sys
        stub = sys.modules.get("anthropic")
        self.assertTrue(stub is None or hasattr(stub, "__version__"), "export left a stub SDK module behind")


if __name__ == "__main__":
    unittest.main()
