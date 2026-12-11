#!/usr/bin/env python3
"""Build args.json for rubric-documentation.js: the datasets of Commentary Figures 1 and 2 to code.

Usage: python build_args.py > args.json   (run from this folder; reads the committed figure tables)
Figure 1: the eight rows of figure1_tasks.csv. Figure 2: the simulation datasets that enter the figure, that is the
16 records with keep true and curated_for_ml yes in figure2_simulation_sources.json, the 4 records in
figure2_sourcing_round2.json, and the two uncurated releases plotted on their own (Geo-INQUIRE SDL rupture scenarios,
CyberShake Study 22.12). WeatherBench 2 is in both sets and is coded once, as T2.
"""
import csv
import json
from pathlib import Path

D = Path(__file__).resolve().parents[2] / "paper/jgrmlc_commentary/figures/data"
REL = "paper/jgrmlc_commentary/figures/data"
out = []
for t in csv.DictReader(open(D / "figure1_tasks.csv")):
    out.append({"id": t["task_id"], "figure": "1", "name": t["dataset"], "label": t["application"],
                "use_label": t["task_detail"],
                "evidence": [f"{REL}/review/figure1_adversarial_review.md (section for {t['dataset']})",
                             f"{REL}/review/figure1_review_raw.json (resolved_grades entry {t['task_id']})",
                             f"{REL}/figure1_grades.csv (basis column, rows {t['task_id']})"]})
src = json.load(open(D / "figure2_simulation_sources.json"))["records"]
k = 0
for i, r in enumerate(src):
    curated = str(r["keep"]) == "True" and r["curated_for_ml"] == "yes"
    plotted_uncurated = r["name"].startswith(("Geo-INQUIRE Simulation Data Lake", "CyberShake Study 22.12"))
    if not (curated or plotted_uncurated):
        continue
    if r["name"].startswith("WeatherBench 2"):
        continue                                  # coded once as T2
    k += 1
    out.append({"id": f"S{k:02d}", "figure": "2", "name": r["name"], "curated": "yes" if curated else "no",
                "source_url": r["source_url"],
                "evidence": [f"{REL}/figure2_simulation_sources.json (records[{i}]: domain, physics, reason, grades evidence)"]})
for i, r in enumerate(json.load(open(D / "figure2_sourcing_round2.json"))["simulations"]):
    k += 1
    out.append({"id": f"S{k:02d}", "figure": "2", "name": r["dataset"], "curated": "yes",
                "evidence": [f"{REL}/figure2_sourcing_round2.json (simulations[{i}]: summary, grades evidence)"]})
print(json.dumps(out, indent=1))
