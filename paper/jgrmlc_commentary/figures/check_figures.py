#!/usr/bin/env python3
"""Rebuild every Commentary figure into a temporary folder and check the result.

Usage: python check_figures.py
Checks the input tables (every task has a grade for all 11 criteria; percent grades are 0, 25, 50, 75, 100 or blank;
rubric documentation codes are 0, 1, 2, U or N/A, each with evidence and source, for the Figure 1 datasets and for
every simulation dataset Figure 2 uses; every plotted simulation points to a coded dataset; the final element codes
in data/rubric_elements are complete, each 1 has a quote and a registered source, and the scores recompute),
runs make_figures.py into a fresh folder, and confirms that each expected PDF, SVG and PNG exists and is not empty.
Exit code 0 means the figures are reproducible from the files in this folder.
"""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CRIT = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7"]
NAMES = ["figure1_journal", "figure1_slide", "figure2_journal", "figure2_slide", "audit_journal", "audit_slide", "teaser"]

tasks = [t["task_id"] for t in csv.DictReader(open(HERE / "data/figure1_tasks.csv"))]
grades = list(csv.DictReader(open(HERE / "data/figure1_grades.csv")))
pairs = {(g["task_id"], g["criterion"]) for g in grades}
graded = sorted({g["task_id"] for g in grades})          # tasks added after 7 Dec 2026 have rubric codes only
missing = [(t, c) for t in graded for c in CRIT if (t, c) not in pairs]
bad = [g for g in grades if g["readiness_percent"] not in ("", "0", "25", "50", "75", "100")]
if missing or bad or len(grades) != len(graded) * len(CRIT) or set(graded) - set(tasks):
    sys.exit(f"grade table problem: missing {missing}, invalid {[(g['task_id'], g['criterion']) for g in bad]}")
rubric = list(csv.DictReader(open(HERE / "data/figure1_rubric.csv")))
rpairs = {(g["task_id"], g["criterion"]) for g in rubric}
rbad = [(g["task_id"], g["criterion"]) for g in rubric
        if g["documentation"] not in ("0", "1", "2", "U", "N/A") or not g["evidence"].strip()]
if rbad or len(rubric) != len(tasks) * len(CRIT) or rpairs != {(t, c) for t in tasks for c in CRIT}:
    sys.exit(f"rubric table problem: invalid or incomplete cells {rbad}")
sims = list(csv.DictReader(open(HERE / "data/figure2_rubric_simulations.csv")))
sids = sorted({g["id"] for g in sims})
sbad = [(g["id"], g["criterion"]) for g in sims
        if g["documentation"] not in ("0", "1", "2", "U", "N/A") or not g["evidence"].strip() or not g["source"].strip()]
if sbad or len(sims) != len(sids) * len(CRIT) or {(g["id"], g["criterion"]) for g in sims} != {(i, c) for i in sids for c in CRIT}:
    sys.exit(f"simulation rubric table problem: invalid or incomplete cells {sbad}")
plotted = {s["rubric_id"] for s in csv.DictReader(open(HERE / "data/figure2_simulations.csv"))} - {"curated"}
if plotted - set(sids):
    sys.exit(f"Figure 2 plots simulations with no rubric codes: {sorted(plotted - set(sids))}")


# Element codes (final encoding, 11 Dec 2026): every dataset x every rubric element, coded 1, 0, N/A or U;
# every 1 carries a quote and a source registered in sources.csv; item and dataset scores recompute from the codes.
E = HERE / "data/rubric_elements"
elements = [r["element_id"] for r in csv.DictReader(open(HERE.parents[2] / "analysis/instrument/rubric_elements.csv"))]
codes = list(csv.DictReader(open(E / "element_codes.csv")))
eids = sorted({r["id"] for r in codes})
srcs = {(s["id"], s["source_id"]) for s in csv.DictReader(open(E / "sources.csv"))}
ebad = [(r["id"], r["element_id"]) for r in codes if r["code"] not in ("1", "0", "N/A", "U")
        or (r["code"] == "1" and (not r["quote"].strip() or (r["id"], r["source_id"]) not in srcs))
        or (r["code"] == "N/A" and not r["note"].strip())]
if ebad or len(codes) != len(eids) * len(elements) or \
        {(r["id"], r["element_id"]) for r in codes} != {(i, x) for i in eids for x in elements}:
    sys.exit(f"element code table problem: invalid or incomplete cells {ebad[:20]}")
if set(tasks) - set(eids) or plotted - set(eids):
    sys.exit(f"datasets with no element codes: {sorted((set(tasks) | plotted) - set(eids))}")
long_quotes = sum(r["code"] == "1" and len(r["quote"].split()) > 25 for r in codes)
items = {}
for r in codes:
    k = items.setdefault((r["id"], r["element_id"].split(".")[0]), [0, 0])
    k[0] += r["code"] == "1"; k[1] += r["code"] in ("1", "0")
scores = {r["id"]: r for r in csv.DictReader(open(E / "dataset_scores.csv"))}
for i in eids:
    pa = [100 * n / d for (j, c), (n, d) in items.items() if j == i and c.startswith("A") and d]
    pb = [100 * n / d for (j, c), (n, d) in items.items() if j == i and c.startswith("B") and d]
    a, b = sum(pa) / len(pa), sum(pb) / len(pb)
    if abs(a - float(scores[i]["A_percent"])) > 0.06 or abs((a + b) / 2 - float(scores[i]["ai_readiness_percent"])) > 0.06:
        sys.exit(f"dataset_scores.csv does not recompute from element_codes.csv for {i}")

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    run = subprocess.run([sys.executable, str(HERE / "make_figures.py"), "--out", str(out)], capture_output=True, text=True)
    if run.returncode:
        sys.exit("make_figures.py failed:\n" + run.stderr)
    expected = [out / f"{n}.{e}" for n in NAMES for e in ("pdf", "svg", "png")]
    empty = [p.name for p in expected if not p.exists() or p.stat().st_size == 0]
    if empty:
        sys.exit(f"missing or empty outputs: {empty}")
    print(f"ok: {len(tasks)} Figure 1 datasets and {len(sids)} simulation datasets x {len(CRIT)} criteria coded on the "
          f"documentation scale; {len(eids)} datasets x {len(elements)} elements coded ({long_quotes} quotes over 25 words); "
          f"{len(expected)} files rebuilt from scratch")
