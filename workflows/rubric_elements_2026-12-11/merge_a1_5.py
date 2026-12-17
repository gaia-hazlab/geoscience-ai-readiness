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
Scoring is as in ingest.py (approved 11 December 2026): item percent = elements coded 1 / elements coded 1 or 0; A and
B are the means of their item percents; AI readiness = (A + B) / 2.
Idempotent: a second run finds no A1.5 and only rescores.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
RUBRIC = ROOT / "analysis/instrument/rubric_elements.csv"
A14 = "Access terms or license, including any limit on model training or redistribution"
ALSO_CURATED = {"T2"}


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

    items, by = [], defaultdict(list)
    for r in codes:
        by[(r["id"], r["criterion"])].append(r["code"])
    meta = {r["id"]: r for r in codes}
    for (i, c), cs in sorted(by.items()):
        n1, n0 = cs.count("1"), cs.count("0")
        items.append({"id": i, "dataset": meta[i]["dataset"], "figure": meta[i]["figure"], "curated": meta[i]["curated"],
                      "criterion": c, "coded_1": n1, "applicable": n1 + n0, "U": cs.count("U"), "N/A": cs.count("N/A"),
                      "percent": round(100 * n1 / (n1 + n0), 1) if n1 + n0 else ""})
    write(OUT / "item_scores.csv", items, list(items[0]))
    ds = []
    for i in dict.fromkeys(r["id"] for r in codes):
        # means of the unrounded shares, as check_figures.py recomputes them
        pa = [100 * x["coded_1"] / x["applicable"] for x in items if x["id"] == i and x["criterion"][0] == "A" and x["applicable"]]
        pb = [100 * x["coded_1"] / x["applicable"] for x in items if x["id"] == i and x["criterion"][0] == "B" and x["applicable"]]
        a = sum(pa) / len(pa) if pa else None
        b = sum(pb) / len(pb) if pb else None
        ds.append({"id": i, "dataset": meta[i]["dataset"], "figure": meta[i]["figure"], "curated": meta[i]["curated"],
                   "A_percent": round(a, 1) if a is not None else "", "A_items": len(pa),
                   "B_percent": round(b, 1) if b is not None else "", "B_items": len(pb),
                   "ai_readiness_percent": round((a + b) / 2, 1) if a is not None and b is not None else ""})
    write(OUT / "dataset_scores.csv", ds, list(ds[0]))
    cm = []
    for c in dict.fromkeys(e["criterion"] for e in elements):
        row = {"criterion": c}
        for name, sel in (("figure1", lambda x: x["figure"] == "1"),
                          ("curated_benchmarks", lambda x: x["curated"] == "yes" or x["id"] in ALSO_CURATED)):
            v = [100 * x["coded_1"] / x["applicable"] for x in items if x["criterion"] == c and sel(x) and x["applicable"]]
            row[f"{name}_mean_percent"] = round(sum(v) / len(v), 1) if v else ""
            row[f"{name}_datasets"] = len(v)
        cm.append(row)
    write(OUT / "criterion_means.csv", cm, list(cm[0]))
    print(f"{len(elements)} elements, {len(codes)} codes, {len(removed)} A1.5 rows moved to review/")


if __name__ == "__main__":
    main()
