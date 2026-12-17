#!/usr/bin/env python3
"""Fold element A1.5 (permission for model training) into A1.4 (access terms or license) and rescore.

Usage: python workflows/rubric_elements_2026-12-11/merge_a1_5.py
Decision of M. Denolle, 17 December 2026: for open scientific products the license already says whether a model may be
trained on the data; A1.5 had the same code as A1.4 for 29 of the 30 coded datasets. A1.4 becomes "Access terms or
license, including any limit on model training or redistribution"; the rubric has 71 elements.

The A1.4 codes stand as coded: a dataset whose license is stated is coded 1, which under the merged wording also says
whether training is allowed (an open license permits it; a restrictive one states the limit). The one dataset whose
A1.4 and A1.5 codes differed (T3 Sen1Floods11: no license found, A1.4 = 0; training is its stated purpose, A1.5 = 1)
keeps A1.4 = 0. No element is recoded and no agent is run.

Writes, under paper/jgrmlc_commentary/figures/data/rubric_elements/:
  review/element_codes_A1.5_merged_2026-12-17.csv  the 30 removed A1.5 rows, unchanged, for the record
  element_codes.csv, item_scores.csv, dataset_scores.csv, criterion_means.csv  rescored without A1.5
and analysis/instrument/rubric_elements.csv without the A1.5 row and with the merged A1.4 wording.
Scoring is ingest.score(), the one rule both scripts use: item percent = elements coded 1 / elements coded 1 or 0; A and
B are the means of the unrounded item shares; AI readiness = (A + B) / 2.
Idempotent: a second run finds no A1.5 and only rescores.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest import score  # noqa: E402  one scoring rule for both scripts

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
RUBRIC = ROOT / "analysis/instrument/rubric_elements.csv"
A14 = "Access terms or license, including any limit on model training or redistribution"


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    elements = read(RUBRIC)
    if any(e["element_id"] == "A1.5" for e in elements):
        elements = [e for e in elements if e["element_id"] != "A1.5"]
        for e in elements:
            if e["element_id"] == "A1.4":
                e["element"] = A14
        write(RUBRIC, elements, ["element_id", "criterion", "element", "applies_when"])
    codes = read(OUT / "element_codes.csv")
    fields = list(codes[0])
    removed = [r for r in codes if r["element_id"] == "A1.5"]
    if removed:
        write(OUT / "review/element_codes_A1.5_merged_2026-12-17.csv", removed, fields)
        codes = [r for r in codes if r["element_id"] != "A1.5"]
        write(OUT / "element_codes.csv", codes, fields)
    assert len(codes) == len(elements) * len({r["id"] for r in codes}), "element table incomplete"

    score(codes, elements)
    print(f"{len(elements)} elements, {len(codes)} codes, {len(removed)} A1.5 rows moved to review/")


if __name__ == "__main__":
    main()
