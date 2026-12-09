"""Offline tests for analysis/scripts/keyword_series/fetch_raw_responses.py: URL extraction and the data/ guard (no network)."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("fetch_raw_responses", ROOT / "analysis" / "scripts" / "keyword_series" / "fetch_raw_responses.py")
fr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fr)

GROUPED = "https://api.openalex.org/works?filter=type%3Aarticle&group_by=publication_year&per_page=200"
SAMPLE = "https://api.openalex.org/works?filter=type%3Aarticle&per_page=6&sort=cited_by_count%3Adesc"


class UrlExtractionTests(unittest.TestCase):
    def test_frozen_query_files_give_eleven_group_by_urls_and_fifteen_with_samples(self):
        grouped = fr.collect()
        self.assertEqual(len(grouped), 11)
        self.assertTrue(all(q["group_by"] for q in grouped))
        self.assertEqual(len({q["url"] for q in grouped}), 11)
        self.assertIn("das_ml_article_review.json", {q["raw_file"] for q in grouped})
        both = [q for q in grouped if q["raw_file"] == "all_article_review.json"][0]["recorded_in"]
        self.assertEqual(both, ["data/openalex_keyword_series/2026-10-21/queries_primary.json",
                                "data/openalex/2026-10-21/manifest.json"])
        self.assertEqual(len(fr.collect(include_samples=True)), 15)

    def test_list_and_manifest_layouts_dedupe_by_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.json", Path(tmp) / "b.json"
            a.write_text(json.dumps([{"id": "x", "url": GROUPED, "raw_file": "x.json"},
                                     {"id": "s", "url": SAMPLE, "raw_file": "s.json"}, {"id": "nourl"}]))
            b.write_text(json.dumps({"queries": [{"id": "x", "url": GROUPED, "raw_file": "x.json"}]}))
            got = fr.collect((a, b))
            self.assertEqual([q["raw_file"] for q in got], ["x.json"])
            self.assertEqual(len(got[0]["recorded_in"]), 2)
            self.assertEqual([q["raw_file"] for q in fr.collect((a, b), include_samples=True)], ["x.json", "s.json"])

    def test_name_clash_between_different_urls_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "a.json"
            a.write_text(json.dumps([{"id": "x", "url": GROUPED, "raw_file": "x.json"},
                                     {"id": "y", "url": GROUPED + "&x=1", "raw_file": "x.json"}]))
            with self.assertRaises(ValueError):
                fr.collect((a,))


class OutputGuardTests(unittest.TestCase):
    def test_refuses_data_and_its_subfolders(self):
        for target in (ROOT / "data", ROOT / "data" / "openalex_keyword_series" / "2026-10-21", ROOT / "data" / "new"):
            with self.assertRaises(SystemExit):
                fr.check_out(target)
        with self.assertRaises(SystemExit):
            fr.main(["--out", str(ROOT / "data" / "openalex_keyword_series" / "2026-10-21"), "--dry-run"])

    def test_refuses_non_empty_folder_and_accepts_new_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "f").write_text("x")
            with self.assertRaises(SystemExit):
                fr.check_out(tmp)
            self.assertEqual(fr.check_out(Path(tmp) / "new"), (Path(tmp) / "new").resolve())

    def test_dry_run_and_guard_never_open_a_connection(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(fr, "urlopen", side_effect=AssertionError("network")):
            self.assertEqual(fr.main(["--out", str(Path(tmp) / "out"), "--dry-run"]), 0)
            self.assertFalse((Path(tmp) / "out").exists())

    def test_user_agent_names_only_the_repository(self):
        self.assertNotIn("@", fr.USER_AGENT)
        self.assertIn("geoscience-ai-readiness", fr.USER_AGENT)


if __name__ == "__main__":
    unittest.main()
