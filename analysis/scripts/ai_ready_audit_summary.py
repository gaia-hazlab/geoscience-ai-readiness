#!/usr/bin/env python3
"""Summarize the model screen of self-described AI-ready records (unvalidated until human coding).

Usage: python analysis/scripts/ai_ready_audit_summary.py RUN/screen
Writes RUN/screen/summary.json and prints it.
"""
import collections
import json
import math
import sys
from pathlib import Path

CRITERIA = ("A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7")


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return {"k": k, "n": n, "share": round(p, 3), "lo": round(c - h, 3), "hi": round(c + h, 3)}


def block(rows):
    n = len(rows)
    lab = [r["labels"] for r in rows]
    out = {"n": n,
           "reduces_to_analysis_ready": {v: sum(l["reduces_to_analysis_ready"] == v for l in lab) for v in ("yes", "no", "unclear")},
           "analysis_only_share_of_decided": wilson(sum(l["reduces_to_analysis_ready"] == "yes" for l in lab),
                                                    sum(l["reduces_to_analysis_ready"] != "unclear" for l in lab)),
           "names_use": wilson(sum(l["names_use"] == "yes" for l in lab), n),
           "refers_to": dict(collections.Counter(x for l in lab for x in l["ai_ready_refers_to"]).most_common()),
           "criterion_stated_any": {c: wilson(sum(l["criteria"][c] >= 1 for l in lab), n) for c in CRITERIA},
           "criterion_stated_specific": {c: wilson(sum(l["criteria"][c] == 2 for l in lab), n) for c in CRITERIA},
           "any_B_specific": wilson(sum(any(l["criteria"][c] == 2 for c in CRITERIA[4:]) for l in lab), n),
           "B5_and_B7_specific": wilson(sum(l["criteria"]["B5"] == 2 and l["criteria"]["B7"] == 2 for l in lab), n)}
    return out


def main(screen):
    rows = [json.loads(l) for l in open(screen / "screen.jsonl")]
    labeled = [r for r in rows if r["status"] == "labeled"]
    scope = collections.Counter(r["labels"]["in_scope"] for r in labeled)
    ins = [r for r in labeled if r["labels"]["in_scope"] == "yes"]
    summary = {"rows": len(rows), "labeled": len(labeled), "in_scope": dict(scope), "validated": False,
               "in_scope_all": block(ins),
               "in_scope_by_unit": {u: block([r for r in ins if r["unit"] == u]) for u in ("dataset", "publication")},
               "in_scope_by_year": {str(y): len([r for r in ins if r["year"] == y]) for y in sorted({r["year"] for r in ins})},
               "unit_kind": dict(collections.Counter(r["labels"]["unit_kind"] for r in ins))}
    (screen / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
