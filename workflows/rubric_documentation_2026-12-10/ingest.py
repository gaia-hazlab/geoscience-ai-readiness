#!/usr/bin/env python3
"""Write the figure tables from the rubric-documentation workflow result.

Usage: python ingest.py RESULT.json [MORE.json ...]
Each RESULT.json is the object one run of the workflow returned ({datasets, merged, calibration, missing}); a later run
adds datasets coded against the earlier tables (args.reference). The first is written to
review/rubric_documentation_raw.json, each later one to review/rubric_documentation_raw_<ids>.json. Codes are taken in this
order: the resolver's code, replaced by the skeptic's where the skeptic changed it (already applied in `merged`),
replaced by the calibration judge's where it changed it, replaced by overrides.csv (rules the main session applied after
the run, each with its reason). Writes, under paper/jgrmlc_commentary/figures/data/:
  figure1_rubric.csv                       Figure 1 datasets (T ids): task_id, criterion, documentation, evidence, source
  figure2_rubric_simulations.csv           simulation datasets (S ids, plus T2 reused): id, name, curated, criterion, ...
  review/rubric_documentation_uses.csv     the use each dataset's authors state, with quote and source
  review/rubric_documentation_raw.json     the whole workflow result, unchanged
"""
import csv
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "paper/jgrmlc_commentary/figures/data"
CRIT = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7"]
CODES = {"0", "1", "2", "U", "N/A"}


def main(paths):
    runs = [json.load(open(p)) for p in paths]
    for r in runs:
        assert not r.get("missing"), f"datasets without a result: {r['missing']}"
    res = {"datasets": [d for r in runs for d in r["datasets"]], "merged": [m for r in runs for m in r["merged"]],
           "calibration": {"changes": [c for r in runs for c in r["calibration"]["changes"]]}}
    cal = {(c["id"], c["criterion"]): c for c in res["calibration"]["changes"]}
    by_id = {d["id"]: d for d in res["datasets"]}
    table = {}
    for m in res["merged"]:
        cells = {c["criterion"]: c for c in m["cells"]}
        assert sorted(cells) == sorted(CRIT), (m["id"], sorted(cells))
        for c in CRIT:
            cell = dict(cells[c])
            if (m["id"], c) in cal:
                ch = cal[(m["id"], c)]
                cell = {"documentation": ch["documentation"], "source": cell["source"],
                        "evidence": f"calibration changed {cell['documentation']} to {ch['documentation']}: {ch['reason']} "
                                    f"Before: {cell['evidence']}"}
            assert cell["documentation"] in CODES, (m["id"], c, cell["documentation"])
            table[(m["id"], c)] = cell
    for o in csv.DictReader(open(Path(__file__).with_name("overrides.csv"))):
        k = (o["id"], o["criterion"])
        cell = table[k]
        table[k] = {"documentation": o["documentation"], "source": cell["source"],
                    "evidence": f"override changed {cell['documentation']} to {o['documentation']}: {o['reason']} "
                                f"Before: {cell['evidence']}"}
    unused = set(cal) - set(table)
    assert not unused, f"calibration changes for unknown cells: {unused}"

    def write(name, header, rows):
        with open(DATA / name, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)

    ids = [m["id"] for m in res["merged"]]
    write("figure1_rubric.csv", ["task_id", "criterion", "documentation", "evidence", "source"],
          [[i, c, table[(i, c)]["documentation"], table[(i, c)]["evidence"], table[(i, c)]["source"]]
           for i in ids if i.startswith("T") for c in CRIT])
    sims = [i for i in ids if i.startswith("S")] + ["T2"]   # WeatherBench 2 is coded once, as T2
    write("figure2_rubric_simulations.csv", ["id", "name", "curated", "criterion", "documentation", "evidence", "source"],
          [[i, by_id[i]["name"], by_id[i]["curated"] or "yes", c, table[(i, c)]["documentation"],
            table[(i, c)]["evidence"], table[(i, c)]["source"]] for i in sims for c in CRIT])
    write("review/rubric_documentation_uses.csv",
          ["id", "name", "figure", "use", "learning_regime", "quote", "source", "other_uses_stated", "label_matches"],
          [[i, by_id[i]["name"], by_id[i]["figure"]] + [by_id[i]["use"][k] for k in
           ("use", "learning_regime", "quote", "source", "other_uses_stated", "label_matches")] for i in ids])
    for k, r in enumerate(runs):
        name = "rubric_documentation_raw.json" if k == 0 else \
            "rubric_documentation_raw_" + "_".join(d["id"] for d in r["datasets"]) + ".json"
        (DATA / "review" / name).write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({"datasets": len(ids), "cells": len(table), "calibration_changes": len(cal),
                      "skeptic_changes": sum(len((d.get("verify") or {}).get("cells", [])) for d in res["datasets"])}))


if __name__ == "__main__":
    main(sys.argv[1:])
