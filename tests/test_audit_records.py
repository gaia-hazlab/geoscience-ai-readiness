"""The public record list of the AI-ready audit reproduces the published counts (offline)."""
import csv
import json
import re
import unittest
from collections import Counter
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1] / "docs" / "ai_ready_audit_2026-12-07"


class AuditRecords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(AUDIT / "records.csv", encoding="utf-8", newline="") as fh:
            cls.rows = list(csv.DictReader(fh))
        cls.summary = json.loads((AUDIT / "coding_summary.json").read_text())
        cls.bib = (AUDIT / "records.bib").read_text(encoding="utf-8")

    def test_frame_and_scope_match_coding_summary(self):
        self.assertEqual(len(self.rows), self.summary["rows"])
        self.assertEqual(dict(Counter(r["in_scope"] for r in self.rows)), self.summary["in_scope"])

    def test_in_scope_years_match_the_commentary(self):
        years = Counter(r["year"] for r in self.rows if r["in_scope"] == "yes")
        self.assertEqual((years["2025"], years["2026"]), (30, 119))

    def test_in_scope_units(self):
        units = Counter(r["unit"] for r in self.rows if r["in_scope"] == "yes")
        self.assertEqual((units["dataset"], units["publication"]), (59, 125))

    def test_every_record_has_a_citation_link_and_bibtex(self):
        keys = set(re.findall(r"^@\w+\{([^,]+),", self.bib, re.M))
        self.assertEqual(len(keys), len(self.rows))
        for r in self.rows:
            self.assertTrue(r["citation"], r["record_id"])
            self.assertTrue(r["doi"] or r["url"], r["record_id"])
            self.assertIn(r["bib_key"], keys)

    def test_no_abstract_or_code_published(self):
        self.assertFalse(re.search(r"^\s*abstract\s*=", self.bib, re.M | re.I))
        self.assertFalse({"text", "labels", "criteria", "names_use"} & set(self.rows[0]))


if __name__ == "__main__":
    unittest.main()
