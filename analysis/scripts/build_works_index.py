"""Write the abstract-free works index of a harvested OpenAlex corpus.

Reads the `works.jsonl` that `analysis/literature_study/literature_study.py harvest` writes (full OpenAlex work
records, abstracts included) and writes one JSON line per work with ten fields: `paper_id`, `doi`,
`year`, `type`, `title`, `venue`, `venue_id`, `field`, `subfield` (venue from the primary location,
field and subfield from the primary topic) and `has_abstract` (whether the record carries an inverted
abstract index). No abstract text is written, so the index can be committed where `works.jsonl`
cannot.

This is the projection that produced
`data/semantic_screen/das_topic_2026-10-29/works_index.jsonl` on 30 October 2026, from the gitignored
`runs/das_topic_2026-10-29/works.jsonl` (SHA-256 in that folder's `MANIFEST.json`, key
`works_jsonl_sha256`). Offline. `--out` is required and an existing file is not overwritten unless
`--force` is given, so the frozen copy is not replaced by accident.

    python analysis/scripts/build_works_index.py --works runs/das_topic_2026-10-29/works.jsonl --out build/works_index.jsonl \
        --compare data/semantic_screen/das_topic_2026-10-29/works_index.jsonl
"""
from pathlib import Path
import argparse
import hashlib
import json


def index_row(work):
    """Abstract-free projection of one OpenAlex work record."""
    topic = work.get("primary_topic") or {}
    source = (work.get("primary_location") or {}).get("source") or {}
    return {"paper_id": work["id"], "doi": work.get("doi"), "year": work.get("publication_year"),
            "type": work.get("type"), "title": work.get("display_name"), "venue": source.get("display_name"),
            "venue_id": source.get("id"), "field": (topic.get("field") or {}).get("display_name"),
            "subfield": (topic.get("subfield") or {}).get("display_name"),
            "has_abstract": bool(work.get("abstract_inverted_index"))}


def build(works_path, out_path):
    """Write the index in input order; return the number of rows."""
    n = 0
    with open(works_path, encoding="utf-8") as src, open(out_path, "w", encoding="utf-8") as out:
        for line in src:
            out.write(json.dumps(index_row(json.loads(line)), ensure_ascii=False) + "\n")
            n += 1
    return n


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--works", required=True, help="works.jsonl written by the harvester")
    parser.add_argument("--out", required=True, help="index to write")
    parser.add_argument("--force", action="store_true", help="overwrite an existing --out")
    parser.add_argument("--compare", help="existing index to compare byte for byte; exit 1 if it differs")
    args = parser.parse_args(argv)
    out = Path(args.out)
    if out.exists() and not args.force:
        raise SystemExit(f"{out} exists; pass --force or choose another path.")
    n = build(args.works, out)
    print(f"{n} works indexed; works.jsonl sha256 {sha256(args.works)}; index sha256 {sha256(out)}")
    if args.compare:
        same = Path(args.compare).read_bytes() == out.read_bytes()
        print(("identical to " if same else "DIFFERS from ") + args.compare)
        return 0 if same else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
