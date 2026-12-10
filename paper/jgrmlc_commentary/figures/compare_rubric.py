#!/usr/bin/env python3
"""Test the Figure 1 percent grades against the instrument-scale recoding.

Usage: python compare_rubric.py
Reads data/figure1_grades.csv (five-step percent, adopted 2026-12-07) and data/figure1_rubric.csv (instrument
scales: documentation 0/1/2/U/N/A, adequacy for the declared task S/C/N/U). Maps each percent grade onto the
documentation scale by the meaning of its code (0 -> 0 not addressed; 25, 50, 75 -> 1 incomplete; 100 -> 2 another
team could check it; blank -> N/A) and writes data/review/rubric_vs_percent.json: cross-tabulation, exact agreement,
Cohen's kappa on the cells both code 0, 1 or 2, and adequacy counts per criterion and per dataset.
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
    tasks = [t["task_id"] for t in csv.DictReader(open(HERE / "data/figure1_tasks.csv"))]
    keys = [(t, c) for t in tasks for c in CRIT]
    assert set(keys) == set(rub) == set(pct), "both tables must cover the same 88 cells"
    mapped = {k: percent_to_doc(pct[k]) for k in keys}
    cross = Counter((mapped[k], rub[k]["documentation"]) for k in keys)
    numeric = [(mapped[k], rub[k]["documentation"]) for k in keys
               if mapped[k] in "012" and rub[k]["documentation"] in ("0", "1", "2")]
    adequacy_by_crit = {c: dict(Counter(rub[(t, c)]["adequacy"] for t in tasks)) for c in CRIT}
    adequacy_by_task = {t: dict(Counter(rub[(t, c)]["adequacy"] for c in CRIT)) for t in tasks}
    # does the percent grade predict adequacy? mean percent per adequacy code
    by_adq = {}
    for k in keys:
        if pct[k] != "":
            by_adq.setdefault(rub[k]["adequacy"], []).append(float(pct[k]))
    out = {
        "mapping": "percent 0 -> 0; 25, 50, 75 -> 1; 100 -> 2; blank -> N/A",
        "cells": len(keys),
        "exact_agreement_documentation": sum(mapped[k] == rub[k]["documentation"] for k in keys),
        "cross_tab_percent_mapped_by_rubric_documentation": {f"{a}|{b}": n for (a, b), n in sorted(cross.items())},
        "kappa_documentation_0_1_2": kappa(numeric),
        "n_kappa": len(numeric),
        "rubric_documentation_counts": dict(Counter(rub[k]["documentation"] for k in keys)),
        "rubric_adequacy_counts": dict(Counter(rub[k]["adequacy"] for k in keys)),
        "adequacy_by_criterion": adequacy_by_crit,
        "adequacy_by_task": adequacy_by_task,
        "mean_percent_by_adequacy": {a: round(sum(v) / len(v), 1) for a, v in sorted(by_adq.items())},
        "documented_2_but_not_supported": [f"{t} {c}" for t, c in keys
                                           if rub[(t, c)]["documentation"] == "2" and rub[(t, c)]["adequacy"] == "N"],
    }
    (HERE / "data/review/rubric_vs_percent.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("exact_agreement_documentation", "kappa_documentation_0_1_2",
                                          "rubric_documentation_counts", "rubric_adequacy_counts",
                                          "mean_percent_by_adequacy")}))


if __name__ == "__main__":
    main()
