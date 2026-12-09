#!/usr/bin/env python3
"""Draw the stratified human-validation sample for the AI-ready audit and write a blind coding sheet.

Strata come from the model screen: out of scope (model in_scope != yes), then in-scope records split
by unit (dataset or publication) and by the model's reduces_to_analysis_ready verdict (yes or not yes).
The sheet holds the record text only, never the model labels. The design file records every
stratum's population N and sample n so the validation can be design weighted.

Usage:
  python analysis/scripts/ai_ready_audit_validation_sheet.py RUN/screen --n 40 --n-out-of-scope 6 --seed SEED
Writes RUN/screen/validation_sheet.csv and RUN/screen/validation_design.json.
"""
import argparse
import csv
import hashlib
import json
import random
from pathlib import Path

CRITERIA = ("A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7")


def stratum(row):
    lab = row["labels"]
    if lab["in_scope"] != "yes":
        return "out_of_scope"
    verdict = "analysis_only" if lab["reduces_to_analysis_ready"] == "yes" else "not_analysis_only"
    return f"{row['unit']}|{verdict}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("screen_dir", type=Path)
    p.add_argument("--n", type=int, default=40)
    p.add_argument("--n-out-of-scope", type=int, default=6)
    p.add_argument("--seed", default="ai-ready-audit-validation-2026-12-07")
    args = p.parse_args()
    run = args.screen_dir.parent
    rows = [json.loads(l) for l in open(args.screen_dir / "screen.jsonl")]
    labeled = [r for r in rows if r["status"] == "labeled"]
    frame = {}
    for i, line in enumerate(open(run / "frame.jsonl")):
        frame[f"rec{i:04d}"] = json.loads(line)
    groups = {}
    for r in labeled:
        groups.setdefault(stratum(r), []).append(r)
    rng = random.Random(args.seed)
    alloc = {"out_of_scope": min(args.n_out_of_scope, len(groups.get("out_of_scope", [])))}
    inscope = sorted(k for k in groups if k != "out_of_scope")
    remaining = args.n - alloc["out_of_scope"]
    base = remaining // len(inscope)
    for k in inscope:
        alloc[k] = min(base, len(groups[k]))
    spare = args.n - sum(alloc.values())
    for k in sorted(inscope, key=lambda k: -len(groups[k])):   # hand leftovers to the largest strata
        while spare > 0 and alloc[k] < len(groups[k]):
            alloc[k] += 1
            spare -= 1
    sample = []
    for k, n in alloc.items():
        sample += [(k, r) for r in rng.sample(sorted(groups[k], key=lambda r: r["custom_id"]), n)]
    rng.shuffle(sample)
    fields = (["sample_id", "record_id", "url", "unit", "year", "title", "text", "human_in_scope", "human_unit_kind",
               "human_names_use"] + [f"human_{c}" for c in CRITERIA] + ["human_reduces_to_analysis_ready", "human_ai_ready_refers_to", "notes"])
    with open(args.screen_dir / "validation_sheet.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i, (k, r) in enumerate(sample):
            rec = frame[r["custom_id"]]
            w.writerow({"sample_id": f"v{i + 1:02d}", "record_id": rec["id"], "url": rec["url"], "unit": rec["unit"], "year": rec["year"],
                        "title": rec["title"], "text": rec["text"]})
    design = {"seed": args.seed, "n": len(sample), "labeled_rows": len(labeled), "unlabeled_rows": len(rows) - len(labeled),
              "strata": [{"stratum": k, "N": len(groups[k]), "n": alloc[k]} for k in sorted(alloc)],
              "sample": [{"sample_id": f"v{i + 1:02d}", "custom_id": r["custom_id"], "stratum": k} for i, (k, r) in enumerate(sample)],
              "screen_sha256": hashlib.sha256((args.screen_dir / "screen.jsonl").read_bytes()).hexdigest(),
              "note": "Coder sees record text only. Weight each stratum by N/n when comparing with the model."}
    (args.screen_dir / "validation_design.json").write_text(json.dumps(design, indent=1))
    print(json.dumps({k: v for k, v in design.items() if k != "sample"}, indent=1))


if __name__ == "__main__":
    main()
