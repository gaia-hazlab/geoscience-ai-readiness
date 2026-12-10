#!/usr/bin/env python3
"""Rebuild every Commentary figure into a temporary folder and check the result.

Usage: python check_figures.py
Checks the input tables (every task has a grade for all 11 criteria; percent grades are 0, 25, 50, 75, 100 or blank;
rubric codes are documentation 0, 1, 2, U or N/A and adequacy S, C, N, U, or N/A only with documentation N/A),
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
missing = [(t, c) for t in tasks for c in CRIT if (t, c) not in pairs]
bad = [g for g in grades if g["readiness_percent"] not in ("", "0", "25", "50", "75", "100")]
if missing or bad or len(grades) != len(tasks) * len(CRIT):
    sys.exit(f"grade table problem: missing {missing}, invalid {[(g['task_id'], g['criterion']) for g in bad]}")
rubric = list(csv.DictReader(open(HERE / "data/figure1_rubric.csv")))
rpairs = {(g["task_id"], g["criterion"]) for g in rubric}
rbad = [(g["task_id"], g["criterion"]) for g in rubric
        if g["documentation"] not in ("0", "1", "2", "U", "N/A") or g["adequacy"] not in ("S", "C", "N", "U", "N/A")
        or (g["adequacy"] == "N/A") != (g["documentation"] == "N/A") or not g["evidence"].strip()]
if rbad or len(rubric) != len(tasks) * len(CRIT) or rpairs != {(t, c) for t in tasks for c in CRIT}:
    sys.exit(f"rubric table problem: invalid or incomplete cells {rbad}")

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    run = subprocess.run([sys.executable, str(HERE / "make_figures.py"), "--out", str(out)], capture_output=True, text=True)
    if run.returncode:
        sys.exit("make_figures.py failed:\n" + run.stderr)
    expected = [out / f"{n}.{e}" for n in NAMES for e in ("pdf", "svg", "png")]
    empty = [p.name for p in expected if not p.exists() or p.stat().st_size == 0]
    if empty:
        sys.exit(f"missing or empty outputs: {empty}")
    print(f"ok: {len(tasks)} tasks x {len(CRIT)} criteria graded on both scales; {len(expected)} files rebuilt from scratch")
