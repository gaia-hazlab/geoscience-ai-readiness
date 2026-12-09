"""Offline test of analysis/scripts/build_works_index.py on a synthetic OpenAlex record."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_works_index", ROOT / "analysis" / "scripts" / "build_works_index.py")
bwi = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bwi)


class WorksIndexTests(unittest.TestCase):
    def test_projection_drops_the_abstract_and_keeps_ten_fields(self):
        work = {"id": "https://openalex.org/W1", "doi": None, "publication_year": 2021, "type": "article",
                "display_name": "Fibre sensing é", "abstract_inverted_index": {"secret": [0]},
                "primary_location": {"source": {"display_name": "J", "id": "https://openalex.org/S1"}},
                "primary_topic": {"field": {"display_name": "F"}, "subfield": {"display_name": "SF"}}}
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp) / "works.jsonl", Path(tmp) / "index.jsonl"
            src.write_text(json.dumps(work) + "\n" + json.dumps({"id": "W2", "primary_location": None}) + "\n")
            self.assertEqual(bwi.main(["--works", str(src), "--out", str(out)]), 0)
            text = out.read_text(encoding="utf-8")
            self.assertNotIn("secret", text)
            self.assertIn("Fibre sensing é", text)
            rows = [json.loads(line) for line in text.splitlines()]
            self.assertEqual(list(rows[0]), ["paper_id", "doi", "year", "type", "title", "venue", "venue_id",
                                             "field", "subfield", "has_abstract"])
            self.assertTrue(rows[0]["has_abstract"])
            self.assertEqual((rows[1]["venue"], rows[1]["has_abstract"]), (None, False))
            with self.assertRaises(SystemExit):
                bwi.main(["--works", str(src), "--out", str(out)])


if __name__ == "__main__":
    unittest.main()
