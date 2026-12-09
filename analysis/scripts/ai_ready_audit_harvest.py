#!/usr/bin/env python3
"""Harvest the population for the audit of self-described "AI-ready" geoscience records.

Two sources, both read-only and free:
  DataCite datasets whose metadata match the AI_READY phrases and one of the six geoscience
  discipline clauses used in analysis/scripts/platform_readiness_counts.py (same query strings, so the
  population matches the counts already reported).
  OpenAlex works whose title or abstract match the AI_READY phrases and the union of the same
  geoscience clauses.

Usage:
  python analysis/scripts/ai_ready_audit_harvest.py --out runs/ai_ready_audit_<date>

Writes OUT/datacite_records.jsonl, OUT/openalex_works.jsonl, OUT/receipts.json, OUT/summary.json
and every raw response under OUT/raw/. Reads OPENALEX_API_KEY from the environment when set;
the key is never written to a receipt.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[2]
GEO = ("seismology", "geodesy_sar", "optical_remote_sensing", "weather_climate", "hydrology", "ocean")


def load_counts_module():
    spec = importlib.util.spec_from_file_location("platform_readiness_counts", ROOT / "analysis/scripts/platform_readiness_counts.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def text_of(items, key):
    return " ".join((i.get(key) or "") for i in items or [] if isinstance(i, dict)).strip()


def datacite_records(m, c, discipline):
    query = f"{m.DISCIPLINES[discipline]} AND {m.AI_READY}"
    params = {"resource-type-id": "dataset", "query": query, "page[size]": 100, "page[number]": 1}
    out = []
    while True:
        data, _ = c.get(f"datacite_{discipline}_p{params['page[number]']}", "https://api.datacite.org/dois?" + urlencode(params))
        for rec in data.get("data", []):
            a = rec.get("attributes", {})
            out.append({
                "id": rec.get("id"), "doi": a.get("doi"), "url": a.get("url"),
                "title": text_of(a.get("titles"), "title"),
                "description": text_of(a.get("descriptions"), "description"),
                "publisher": a.get("publisher") if isinstance(a.get("publisher"), str) else (a.get("publisher") or {}).get("name"),
                "year": a.get("publicationYear"), "version": a.get("version"),
                "subjects": [s.get("subject") for s in a.get("subjects") or [] if isinstance(s, dict)],
                "formats": a.get("formats"), "sizes": a.get("sizes"),
                "rights": [r.get("rights") for r in a.get("rightsList") or [] if isinstance(r, dict)],
                "related": [{"relation": r.get("relationType"), "id": r.get("relatedIdentifier"), "type": r.get("relatedIdentifierType")}
                            for r in a.get("relatedIdentifiers") or [] if isinstance(r, dict)],
                "matched_discipline": discipline,
            })
        total_pages = data.get("meta", {}).get("totalPages") or 1
        if params["page[number]"] >= total_pages:
            return out, data.get("meta", {}).get("total")
        params["page[number]"] += 1


def openalex_works(m, c):
    geo = " OR ".join(m.DISCIPLINES[d].strip("()") for d in GEO)
    search = f"{m.AI_READY} AND ({geo})"
    params = {"filter": "from_publication_date:2016-01-01", "search": search, "per-page": 200, "cursor": "*",
              "select": "id,doi,title,publication_year,type,primary_topic,abstract_inverted_index,primary_location"}
    out, page = [], 0
    while params["cursor"]:
        page += 1
        data, _ = c.get(f"openalex_p{page}", "https://api.openalex.org/works?" + urlencode(params))
        for w in data.get("results", []):
            inv = w.get("abstract_inverted_index") or {}
            words = sorted(((pos, word) for word, positions in inv.items() for pos in positions))
            topic = w.get("primary_topic") or {}
            source = ((w.get("primary_location") or {}).get("source") or {})
            out.append({"id": w.get("id"), "doi": w.get("doi"), "title": w.get("title"), "year": w.get("publication_year"),
                        "type": w.get("type"), "abstract": " ".join(word for _, word in words),
                        "primary_topic": topic.get("display_name"), "field": (topic.get("field") or {}).get("display_name"),
                        "source": source.get("display_name")})
        params["cursor"] = data.get("meta", {}).get("next_cursor") if data.get("results") else None
        total = data.get("meta", {}).get("count")
    return out, total, search


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    m = load_counts_module()
    c = m.Collector(args.out)

    records, totals = {}, {}
    for discipline in GEO:
        rows, total = datacite_records(m, c, discipline)
        totals[discipline] = {"api_total": total, "harvested": len(rows)}
        for row in rows:
            kept = records.setdefault(row["id"], {**row, "matched_disciplines": []})
            kept["matched_disciplines"].append(discipline)
    for row in records.values():
        row.pop("matched_discipline", None)
    works, oa_total, oa_search = openalex_works(m, c)

    with open(args.out / "datacite_records.jsonl", "w") as f:
        for row in records.values():
            f.write(json.dumps(row) + "\n")
    with open(args.out / "openalex_works.jsonl", "w") as f:
        for row in works:
            f.write(json.dumps(row) + "\n")
    (args.out / "receipts.json").write_text(json.dumps(c.receipts, indent=1))
    summary = {"retrieved_utc": m.now(), "ai_ready_query": m.AI_READY,
               "datacite": {"by_discipline": totals, "unique_records": len(records)},
               "openalex": {"search": oa_search, "api_count": oa_total, "harvested": len(works)},
               "requests": len(c.receipts)}
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    if not records or not works:
        sys.exit("empty harvest: check receipts.json")


if __name__ == "__main__":
    main()
