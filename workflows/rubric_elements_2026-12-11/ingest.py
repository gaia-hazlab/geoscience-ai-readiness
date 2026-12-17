#!/usr/bin/env python3
"""Turn the result of rubric-elements.js into the committed element codes, source registry and scores.

Usage: python ingest.py RESULT.json [CALIBRATION_QUOTES.json]
  RESULT.json              output of rubric-elements.js (the Workflow output file; its "result" key, or the bare result)
  CALIBRATION_QUOTES.json  output of calibration-quotes.js: every element the judges raised to 1 is kept at 1 only with
                           a verified verbatim quote, and otherwise reverts to its code before calibration
Writes, under paper/jgrmlc_commentary/figures/data/rubric_elements/:
  element_codes.csv   one row per dataset x element (30 x 72 = 2160): final code, quote, source, location, the three
                      coders' codes, the resolved code, skeptic, quote check and calibration changes, with reasons
  sources.csv         every source registered or cited, per dataset, with URL, version, how far it was read
  item_scores.csv     per dataset and rubric item: elements coded 1, applicable elements (1 or 0), U, N/A, percent
  dataset_scores.csv  per dataset: A (mean of A1-A4 percents), B (mean of B1-B7 percents), AI readiness = (A + B) / 2
  criterion_means.csv per rubric item: mean percent over the 9 Figure 1 datasets and over the 20 curated benchmarks
                      (19 curated simulation sets plus WeatherBench 2)
  review/raw.json     the full workflow result (every agent's structured output), local paths replaced
Scoring (approved by M. Denolle, 11 December 2026): element codes 1 / 0 / N/A / U; item percent = elements coded 1 /
elements coded 1 or 0 (N/A and U left out; U counted and reported); items weigh equally within A and within B; A, B and
the means average the unrounded item shares (function score(), shared with merge_a1_5.py; changed 17 December 2026).
Applying order: resolved majority -> skeptic -> quote check (absent -> 0, unreachable -> U, corrected -> new quote)
-> calibration judges (one per rubric item) -> quote check of the codes calibration raised to 1.
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
LENS = ("auditor", "reproducer", "literalist")
ALSO_CURATED = {"T2"}   # WeatherBench 2 is coded once, as T2, and is also one of the 20 curated benchmarks of Figure 2


def scrub(s):
    s = re.sub(r"/Users/[^/\s\"']+/\.claude/projects/[^/\s\"']+/[^/\s\"']+", "<session>", str(s))
    s = re.sub(r"/Users/[^/\s\"']+/GitHub/geoscience-ai-readiness", "<repo>", s)
    s = re.sub(r"/private/tmp/claude-\d+/s/\d+/scratchpad", "<scratch>", s)
    s = re.sub(r"/private/tmp/claude-\d+[^\s\"']*", "<tmp>", s)
    return re.sub(r"/Users/[A-Za-z0-9_.-]*", "<home>", s)


def write(path, rows, fields):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)



def score(codes, elements):
    """Write item_scores.csv, dataset_scores.csv and criterion_means.csv from the element codes.

    Item percent = elements coded 1 / elements coded 1 or 0 (N/A and U left out), written rounded to 0.1. A, B and the
    criterion means average the unrounded shares (check_figures.py recomputes them that way); AI readiness = (A + B) / 2.
    Also used by merge_a1_5.py, so there is one scoring rule."""
    items, by = [], defaultdict(list)
    for r in codes:
        by[(r["id"], r["criterion"])].append(r["code"])
    meta = {r["id"]: r for r in codes}
    exact = {}
    for (i, c), cs in sorted(by.items()):
        n1, n0 = cs.count("1"), cs.count("0")
        if n1 + n0:
            exact[(i, c)] = 100 * n1 / (n1 + n0)
        items.append({"id": i, "dataset": meta[i]["dataset"], "figure": meta[i]["figure"], "curated": meta[i]["curated"],
                      "criterion": c, "coded_1": n1, "applicable": n1 + n0, "U": cs.count("U"), "N/A": cs.count("N/A"),
                      "percent": round(exact[(i, c)], 1) if n1 + n0 else ""})
    write(OUT / "item_scores.csv", items, list(items[0]))
    ds = []
    for i in dict.fromkeys(r["id"] for r in codes):
        pa = [v for (j, c), v in exact.items() if j == i and c[0] == "A"]
        pb = [v for (j, c), v in exact.items() if j == i and c[0] == "B"]
        a = sum(pa) / len(pa) if pa else None
        b = sum(pb) / len(pb) if pb else None
        ds.append({"id": i, "dataset": meta[i]["dataset"], "figure": meta[i]["figure"], "curated": meta[i]["curated"],
                   "A_percent": round(a, 1) if a is not None else "", "A_items": len(pa),
                   "B_percent": round(b, 1) if b is not None else "", "B_items": len(pb),
                   "ai_readiness_percent": round((a + b) / 2, 1) if a is not None and b is not None else ""})
    write(OUT / "dataset_scores.csv", ds, list(ds[0]))
    cm = []
    for c in dict.fromkeys(e["criterion"] for e in elements):
        row = {"criterion": c}
        for name, sel in (("figure1", lambda i: meta[i]["figure"] == "1"),
                          ("curated_benchmarks", lambda i: meta[i]["curated"] == "yes" or i in ALSO_CURATED)):
            v = [x for (i, cc), x in exact.items() if cc == c and sel(i)]
            row[f"{name}_mean_percent"] = round(sum(v) / len(v), 1) if v else ""
            row[f"{name}_datasets"] = len(v)
        cm.append(row)
    write(OUT / "criterion_means.csv", cm, list(cm[0]))

def main(path, calq_path=None):
    res = json.loads(scrub(open(path).read()))
    res = res.get("result", res)
    calq = {}
    if calq_path:
        cq = json.loads(scrub(open(calq_path).read()))
        cq = cq.get("result", cq)
        calq = {(d["id"], c["element_id"]): c for d in cq["checks"] for c in d.get("checks", [])}
    elements = list(csv.DictReader(open(ROOT / "analysis/instrument/rubric_elements.csv")))
    crit_of = {e["element_id"]: e["criterion"] for e in elements}
    cal = {(c["id"], c["element_id"]): (c["code"], c["reason"], x["criterion"])
           for x in res["calibration"] for c in x.get("changes", [])}
    table = {t["id"]: {e["element_id"]: e for e in t["elements"]} for t in res["table"]}
    codes, sources, problems = [], [], []
    for d in res["datasets"]:
        coders = [{e["element_id"]: e for e in (c or {}).get("elements", [])} for c in d["codes"]]
        resolved = {e["element_id"]: e for e in (d.get("resolved") or {}).get("elements", [])}
        skeptic = {e["element_id"]: e for e in (d.get("verify") or {}).get("elements", [])}
        srcs = {}
        reg = d.get("sources") or []          # after the quote stage: registry + resolver + skeptic sources, as a list
        reg = reg.get("sources", []) if isinstance(reg, dict) else reg
        coder_new = [x for c in d["codes"] for x in (c or {}).get("new_sources", [])]
        for s in (reg + (d.get("resolved") or {}).get("sources", []) + (d.get("verify") or {}).get("new_sources", [])
                  + coder_new):
            srcs.setdefault(s["source_id"], s)
        cited = set()
        for e in elements:
            eid = e["element_id"]
            fin = dict(table[d["id"]].get(eid) or {})
            if not fin:
                problems.append(f"{d['id']} {eid}: no final code")
                continue
            row = {"id": d["id"], "dataset": d["name"], "figure": d["figure"], "curated": d.get("curated", ""),
                   "element_id": eid, "criterion": crit_of[eid],
                   **{f"code_{k}": coders[i].get(eid, {}).get("code", "") if i < len(coders) else "" for i, k in enumerate(LENS)},
                   "code_resolved": resolved.get(eid, {}).get("code", ""),
                   "skeptic_changed_from": resolved.get(eid, {}).get("code", "") if eid in skeptic else "",
                   "quote_check": fin.get("quote_check", ""),
                   "code_before_calibration": fin["code"]}
            if (d["id"], eid) in cal:
                new, reason, _ = cal[(d["id"], eid)]
                if new != fin["code"]:
                    row["calibration_changed_from"], row["calibration_reason"] = fin["code"], reason
                    fin["code"] = new          # the quote is kept as the evidence the judge weighed
                    if new == "1" and calq:
                        q = calq.get((d["id"], eid))
                        row["calibration_quote_check"] = q["result"] if q else "missing"
                        if q and q["result"] == "verified":
                            fin.update(quote=q["quote"], source_id=q["source_id"], location=q["location"],
                                       note=f"calibration raised to 1; quote checked: {q['note']}")
                            if q["source_id"] not in srcs:
                                srcs[q["source_id"]] = {"source_id": q["source_id"], "kind": "other", "citation": q["note"],
                                                        "url": "", "version": "", "reached": "full", "note": "added by calibration quote check"}
                        else:
                            fin["code"] = row["calibration_changed_from"]
                            fin["note"] = f"calibration raise to 1 reverted ({q['result'] if q else 'not checked'}): {q['note'] if q else ''}"
            row.update({"code": fin["code"], "mentioned_only": fin.get("mentioned_only", False), "quote": fin.get("quote", ""),
                        "source_id": fin.get("source_id", ""), "location": fin.get("location", ""), "note": fin.get("note", "")})
            if fin.get("source_id"):
                cited.add(fin["source_id"])
            if fin["code"] == "1" and (not fin.get("quote") or fin.get("source_id") not in srcs):
                problems.append(f"{d['id']} {eid}: coded 1 without a quote or with unregistered source '{fin.get('source_id')}'")
            codes.append(row)
        for sid, s in srcs.items():
            sources.append({"id": d["id"], **s, "cited": sid in cited, "accessed": res.get("run_date", "")})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "review").mkdir(exist_ok=True)
    fields = ["id", "dataset", "figure", "curated", "element_id", "criterion", "code", "mentioned_only", "quote", "source_id",
              "location", "note", "code_auditor", "code_reproducer", "code_literalist", "code_resolved",
              "skeptic_changed_from", "quote_check", "code_before_calibration", "calibration_changed_from", "calibration_reason", "calibration_quote_check"]
    write(OUT / "element_codes.csv", codes, fields)
    write(OUT / "sources.csv", sources, ["id", "source_id", "kind", "citation", "url", "version", "reached", "note", "cited", "accessed"])
    score(codes, elements)
    json.dump(res, open(OUT / "review/raw.json", "w"), indent=1)
    if calq_path:
        json.dump(cq, open(OUT / "review/calibration_quotes.json", "w"), indent=1)
    for p in problems:
        print("CHECK", p)
    n = defaultdict(int)
    for r in codes:
        n[r["code"]] += 1
    print(f"{len(codes)} element codes {dict(n)}; {len(sources)} sources; {len(problems)} problems; missing datasets {res.get('missing')}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
