#!/usr/bin/env python3
"""Test the Figure 1 percent grades against the instrument-scale recoding.

Usage: python compare_rubric.py
Reads data/figure1_grades.csv (five-step percent, adopted 2026-12-07) and data/figure1_rubric.csv (instrument
scale: documentation 0/1/2/U/N/A). Maps each percent grade onto the
documentation scale by the meaning of its code (0 -> 0 not addressed; 25, 50, 75 -> 1 incomplete; 100 -> 2 another
team could check it; blank -> N/A) and writes data/review/rubric_vs_percent.json: cross-tabulation, exact agreement,
and Cohen's kappa on the cells both code 0, 1 or 2. Also compares data/figure1_rubric.csv with the first coding run of the
same day (data/review/figure1_rubric_first_run_2026-12-10.csv), which coded documentation together with adequacy.
"""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CRIT = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7"]


def percent_to_doc(p):
    if p == "":
        return "N/A"
    return {"0": "0", "25": "1", "50": "1", "75": "1", "100": "2"}[p]


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return None if pe == 1 else round((po - pe) / (1 - pe), 3)


def main():
    pct = {(g["task_id"], g["criterion"]): g["readiness_percent"] for g in csv.DictReader(open(HERE / "data/figure1_grades.csv"))}
    rub = {(g["task_id"], g["criterion"]): g for g in csv.DictReader(open(HERE / "data/figure1_rubric.csv"))}
    tasks = [t["task_id"] for t in csv.DictReader(open(HERE / "data/figure1_tasks.csv")) if (t["task_id"], "A1") in pct]
    keys = [(t, c) for t in tasks for c in CRIT]           # the 88 cells graded on both scales
    assert set(keys) == set(pct) and set(keys) <= set(rub), "the percent cells must all be recoded"
    mapped = {k: percent_to_doc(pct[k]) for k in keys}
    cross = Counter((mapped[k], rub[k]["documentation"]) for k in keys)
    numeric = [(mapped[k], rub[k]["documentation"]) for k in keys
               if mapped[k] in "012" and rub[k]["documentation"] in ("0", "1", "2")]
    out = {
        "mapping": "percent 0 -> 0; 25, 50, 75 -> 1; 100 -> 2; blank -> N/A",
        "cells": len(keys),
        "exact_agreement_documentation": sum(mapped[k] == rub[k]["documentation"] for k in keys),
        "cross_tab_percent_mapped_by_rubric_documentation": {f"{a}|{b}": n for (a, b), n in sorted(cross.items())},
        "kappa_documentation_0_1_2": kappa(numeric),
        "n_kappa": len(numeric),
        "rubric_documentation_counts": dict(Counter(rub[k]["documentation"] for k in keys)),
    }
    first = {(g["task_id"], g["criterion"]): g["documentation"]
             for g in csv.DictReader(open(HERE / "data/review/figure1_rubric_first_run_2026-12-10.csv"))}
    out["first_run_agreement"] = sum(first[k] == rub[k]["documentation"] for k in keys)
    out["first_run_changes"] = {f"{a}|{b}": n for (a, b), n in
                                sorted(Counter((first[k], rub[k]["documentation"]) for k in keys if first[k] != rub[k]["documentation"]).items())}
    (HERE / "data/review/rubric_vs_percent.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("exact_agreement_documentation", "kappa_documentation_0_1_2",
                                          "rubric_documentation_counts", "first_run_agreement")}))


if __name__ == "__main__":
    main()
