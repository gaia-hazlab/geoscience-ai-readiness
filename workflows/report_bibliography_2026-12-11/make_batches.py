#!/usr/bin/env python3
"""Collect every work the technical report and the rubric coding analyzed, as candidates for the bibliography.

Usage: python workflows/report_bibliography_2026-12-11/make_batches.py SCRATCH
Writes candidates.json beside this script and SCRATCH/batch_00.json ... (20 candidates each) for report-bibliography.js.
Candidates: every paper and data source behind the report's tables (build_report.reference_lists()), and every paper,
preprint or supplement, plus every landing page, data card, documentation site or other source carrying a DOI, in
paper/jgrmlc_commentary/figures/data/rubric_elements/sources.csv.
"""
import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
E = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
DOI = re.compile(r'10\.\d{4,9}/[^\s"<>,;]+')


def main(scratch):
    spec = importlib.util.spec_from_file_location("br", ROOT / "analysis/scripts/build_report.py")
    br = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(br)
    refs = br.reference_lists()
    c = [{"origin": "report", "where": "report complexity/AI-evidence rows " + ",".join(e["rows"]), "citation": e["source"], "url": e["url"] or ""}
         for e in refs["papers"]]
    for k in ("benchmarks", "corpora", "archives", "copies"):
        c += [{"origin": "report", "where": "report " + k, "citation": r.get("name") or r.get("archive"), "url": r.get("source_url") or ""} for r in refs[k]]
    names = {r["id"]: r["dataset"] for r in csv.DictReader(open(E / "dataset_scores.csv"))}
    for x in csv.DictReader(open(E / "sources.csv")):
        k = x["kind"]
        if k in ("paper", "preprint", "supplement") or (k in ("landing_page", "data_card", "documentation_site", "other") and DOI.search(x["url"] + " " + x["citation"])):
            c.append({"origin": "rubric", "where": f"{x['id']} ({names.get(x['id'], '')[:40]}) {x['source_id']} {k}", "citation": x["citation"], "url": x["url"]})
    for i, x in enumerate(c):
        x["n"] = i
    (HERE / "candidates.json").write_text(json.dumps(c, indent=1) + "\n")
    out = Path(scratch)
    out.mkdir(parents=True, exist_ok=True)
    for k in range(0, len(c), 20):
        (out / f"batch_{k // 20:02d}.json").write_text(json.dumps(c[k:k + 20], indent=1))
    print(f"{len(c)} candidates in {(len(c) + 19) // 20} batches")


if __name__ == "__main__":
    main(sys.argv[1])
