#!/usr/bin/env python3
"""Build args.json for rubric-elements.js: the 30 datasets coded on the rubric documentation scale on 10 December 2026
(T1-T9 for Figure 1, S01-S21 for Figure 2), with each dataset's stated use and the 72 rubric elements.

Usage: python build_args.py > args.json   (run from this folder; reads committed files only)
The workflow itself was run with run_args.json: the same datasets, trimmed to the fields the script reads, plus repo,
run_date and scratch (written by --run REPO SCRATCH; repo and scratch are replaced by <repo> and <scratch> in the commit).
Inputs:
  ../rubric_documentation_2026-12-10/args.json and args_cook_inlet.json   dataset names, landing pages, papers, evidence
  paper/jgrmlc_commentary/figures/data/review/rubric_documentation_uses.csv   the use each dataset's authors state
  analysis/instrument/rubric_elements.csv                                     the 72 elements approved on 11 Dec 2026
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREV = ROOT / "workflows/rubric_documentation_2026-12-10"
REV = "paper/jgrmlc_commentary/figures/data/review"
uses = {u["id"]: u for u in csv.DictReader(open(ROOT / REV / "rubric_documentation_uses.csv"))}
datasets = json.load(open(PREV / "args.json")) + json.load(open(PREV / "args_cook_inlet.json"))
for d in datasets:
    if "papers" in d:   # the 10 Dec run stated this as fact; it was never confirmed
        d["papers"] = d["papers"].replace("(DeepSubDAS, reuses the Alaska picks as labels)", "(DeepSubDAS; whether it reuses these picks is not confirmed)")
    u = uses[d["id"]]
    d["stated_use"] = {k: u[k] for k in ("use", "learning_regime", "quote", "source", "other_uses_stated")}
    table = "figure1_rubric.csv" if d["id"].startswith("T") else "figure2_rubric_simulations.csv"
    raw = "rubric_documentation_raw_T9.json" if d["id"] == "T9" else "rubric_documentation_raw.json"
    d["evidence"] = d.get("evidence", []) + [
        f"paper/jgrmlc_commentary/figures/data/{table} (rows for {d['id']}: cell evidence and sources from the 10 Dec 2026 coding)",
        f"{REV}/{raw} (datasets entry {d['id']}: three coders, resolver, skeptic)"]
elements = list(csv.DictReader(open(ROOT / "analysis/instrument/rubric_elements.csv")))
assert len(datasets) == 30 and len(elements) == 72
import sys
if "--run" in sys.argv:
    repo, scratch = sys.argv[sys.argv.index("--run") + 1:][:2]
    keep = ("id", "figure", "name", "curated", "source_url", "papers", "evidence")
    run = {"repo": repo, "run_date": "2026-12-11", "scratch": scratch, "element_ids": [e["element_id"] for e in elements],
           "datasets": [{k: v for k, v in d.items() if k in keep} | {"regime": d["stated_use"]["learning_regime"][:80]} for d in datasets]}
    print(json.dumps(run, indent=1))
else:
    print(json.dumps({"datasets": datasets, "elements": elements}, indent=1))
