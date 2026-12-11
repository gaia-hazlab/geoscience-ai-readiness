#!/usr/bin/env python3
"""Merge the report-bibliography workflow output into one BibTeX file and one table.

Usage: python workflows/report_bibliography_2026-12-11/ingest_bibliography.py [RAW]
RAW defaults to docs/bibliography_2026-12-11/raw.json (the workflow result, local paths replaced by placeholders).
For each entry the skeptic's version is used (verdict correct or fixed); an entry the skeptic called
wrong_work_unfixable is dropped and listed. Entries are merged across batches by DOI, then by key; two different
works that share a key get suffixes a, b. Writes docs/bibliography_2026-12-11/references.bib and entries.csv
(key, kind, doi, method, verdict, the candidates each entry covers and where they were cited) and checks that every
candidate in candidates.json is covered by an entry or skipped with a reason.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "docs/bibliography_2026-12-11"


def normalize(bib):
    """Make an entry compile with standard BibTeX styles: @software and @online become @misc, an organization with no
    author becomes the author, and a degree sign used as a number sign becomes 'no.'."""
    bib = re.sub(r"^@(software|online|dataset)\{", "@misc{", bib.strip(), count=1, flags=re.I)
    if not re.search(r"^\s*author\s*=", bib, re.M | re.I):
        bib = re.sub(r"^(\s*)organization(\s*=)", r"\1author\2", bib, count=1, flags=re.M | re.I)
    return bib.replace("N{\\textdegree}", "no.").replace("N{\\textdegree }", "no.")


def rekey(bib, key):
    return re.sub(r"^(@\w+\{)[^,]*,", lambda m: m.group(1) + key + ",", bib.strip(), count=1)


def main(raw_path):
    raw = json.loads(Path(raw_path).read_text())
    batches = raw.get("result", raw)["batches"]
    cands = json.loads((HERE / "candidates.json").read_text())
    merged, dropped, skipped = {}, [], []
    for b in batches:
        res, ver = b["resolved"], (b.get("verify") or {}).get("checks", [])
        skipped += res["skipped"]
        for pos, e in enumerate(res["entries"]):
            c = next((v for v in ver if v["key"] == e["key"]), None) or \
                next((v for v in ver if e["doi"] and v["doi"].lower() == e["doi"].lower()), None) or \
                (ver[pos] if pos < len(ver) else None)
            if c is None:
                raise SystemExit(f"batch {b['id']}: no skeptic verdict for {e['key']}")
            if c["verdict"] == "wrong_work_unfixable":
                dropped.append((e["key"], c["evidence"]))
                continue
            bib = c["bibtex"] if c["verdict"] == "fixed" else e["bibtex"]
            key = re.match(r"@\w+\{([^,]+),", bib.strip()).group(1).strip()
            doi = (c["doi"] or e["doi"]).lower()
            ident = ("doi", doi) if doi else ("key", key)
            if ident in merged:
                merged[ident]["covers"] |= set(e["covers"])
                continue
            merged[ident] = {"key": key, "kind": e["kind"], "doi": doi, "method": e["method"], "verdict": c["verdict"],
                             "bib": bib, "covers": set(e["covers"])}
    by_key = {}
    for m in merged.values():
        by_key.setdefault(m["key"], []).append(m)
    for key, ms in by_key.items():
        if len(ms) > 1:
            for suffix, m in zip("abcdefgh", sorted(ms, key=lambda m: m["doi"] or m["bib"])):
                m["key"] = key + suffix
    entries = sorted(merged.values(), key=lambda m: m["key"])
    for m in entries:
        m["bib"] = normalize(rekey(m["bib"], m["key"]))
    covered = set().union(*(m["covers"] for m in entries)) | {s["n"] for s in skipped}
    missing = sorted(set(range(len(cands))) - covered)
    if missing:
        raise SystemExit(f"candidates covered by no entry: {missing}")
    OUT.mkdir(parents=True, exist_ok=True)
    head = ("% Bibliography of the technical report 'Measuring the AI readiness of the geosciences' (GAIA HazLab).\n"
            "% Every work the report's tables and the rubric coding of 11 December 2026 analyzed. Built by\n"
            "% workflows/report_bibliography_2026-12-11/ (agents resolved each entry from DOI registries, arXiv or the page,\n"
            "% and a second agent checked it against the registry record). Do not edit by hand: rerun ingest_bibliography.py.\n\n")
    (OUT / "references.bib").write_text(head + "\n\n".join(m["bib"] for m in entries) + "\n")
    with open(OUT / "entries.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["key", "kind", "doi", "method", "verdict", "candidates", "cited_by"])
        for m in entries:
            w.writerow([m["key"], m["kind"], m["doi"], m["method"], m["verdict"], " ".join(map(str, sorted(m["covers"]))),
                        "; ".join(sorted({cands[n]["where"] for n in m["covers"]}))])
    print(f"{len(entries)} entries ({sum(m['verdict'] == 'fixed' for m in entries)} fixed by the skeptic), "
          f"{len(skipped)} candidates skipped, {len(dropped)} dropped as unfixable; {len(cands)} candidates covered")
    for s in skipped:
        print(f"  skipped {s['n']}: {s['reason']}")
    for k, ev in dropped:
        print(f"  dropped {k}: {ev[:120]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else OUT / "raw.json")
