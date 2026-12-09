"""Download again the OpenAlex responses of the October 2026 keyword series, into a new folder.

Collects every query URL recorded in the frozen query files

    data/openalex_keyword_series/2026-10-21/queries_primary.json
    data/openalex_keyword_series/2026-10-21/queries_secondary.json
    data/openalex_keyword_series/2026-10-21/queries_need_and_sample.json
    data/openalex/2026-10-21/manifest.json

drops duplicate URLs, and by default fetches the `group_by=publication_year` queries only: 11 URLs, the
seven keyword series and the four need series (the two `data/openalex/2026-10-21/` queries repeat two of
the seven). `--include-samples` adds the four six-most-cited need samples (15 URLs); their responses carry
abstracts.

Each response is written byte for byte to `<out>/<raw_file>` under the file name recorded with its URL,
and `<out>/fetch_receipts.json` lists id, URL, source files, HTTP status, SHA-256, `meta.count` and the
SHA-256 of the frozen file of the same name. `--out` is required, must not exist or be empty, and must
lie outside the repository's `data/` folder: the frozen responses are never overwritten.

Live counts change: OpenAlex re-indexes daily, so a fresh response will not match the frozen
21 October 2026 bytes or counts. Compare counts, not hashes. No API key is read or sent.

    python analysis/scripts/keyword_series/fetch_raw_responses.py --out runs/keyword_series_refetch_YYYY-MM-DD
    python analysis/scripts/keyword_series/fetch_raw_responses.py --out runs/... --dry-run   # list URLs, no network
"""
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen
import argparse
import hashlib
import json
import time

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
SERIES = DATA / "openalex_keyword_series" / "2026-10-21"
QUERY_FILES = (SERIES / "queries_primary.json", SERIES / "queries_secondary.json",
               SERIES / "queries_need_and_sample.json", DATA / "openalex" / "2026-10-21" / "manifest.json")
USER_AGENT = "geoscience-ai-readiness (https://github.com/gaia-hazlab/geoscience-ai-readiness)"


def queries_in(document):
    """Query records ({id, url, raw_file}) of one query file: a list, or a dict with a 'queries' list."""
    records = document.get("queries", []) if isinstance(document, dict) else document
    return [q for q in records if isinstance(q, dict) and q.get("url")]


def is_group_by(url):
    return "group_by" in parse_qs(urlsplit(url).query)


def collect(query_files=QUERY_FILES, include_samples=False):
    """Unique queries in file order, each with the repository-relative files that record it."""
    by_url = {}
    for path in query_files:
        for q in queries_in(json.loads(Path(path).read_text())):
            if not include_samples and not is_group_by(q["url"]):
                continue
            entry = by_url.setdefault(q["url"], {"id": q["id"], "url": q["url"],
                                                 "raw_file": q.get("raw_file") or q["id"] + ".json",
                                                 "group_by": is_group_by(q["url"]), "recorded_in": []})
            entry["recorded_in"].append(Path(path).resolve().relative_to(ROOT).as_posix()
                                        if Path(path).resolve().is_relative_to(ROOT) else str(path))
    names = [e["raw_file"] for e in by_url.values()]
    clash = sorted({n for n in names if names.count(n) > 1})
    if clash:
        raise ValueError(f"different URLs share an output file name: {clash}")
    return list(by_url.values())


def check_out(out):
    """Refuse the repository's data/ folder (or anything inside it) and non-empty folders."""
    out = Path(out).resolve()
    if out == DATA.resolve() or out.is_relative_to(DATA.resolve()):
        raise SystemExit(f"refusing to write into {DATA}: the frozen responses must not be overwritten")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty; choose a new dated folder")
    return out


def frozen_sha256(raw_file):
    for folder in (SERIES, DATA / "openalex" / "2026-10-21"):
        if (folder / raw_file).is_file():
            return hashlib.sha256((folder / raw_file).read_bytes()).hexdigest()
    return None


def fetch(queries, out, pause=1.5):
    out.mkdir(parents=True, exist_ok=True)
    receipts = []
    for q in queries:
        receipt = dict(q, retrieved_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       frozen_sha256=frozen_sha256(q["raw_file"]))
        try:
            with urlopen(Request(q["url"], headers={"User-Agent": USER_AGENT}), timeout=60) as response:
                body, receipt["status"] = response.read(), response.status
        except HTTPError as error:
            body, receipt["status"] = error.read(), error.code
        except URLError as error:
            receipt.update(status=None, error=str(error))
            receipts.append(receipt)
            print(f"{q['id']}: {error}", flush=True)
            continue
        (out / q["raw_file"]).write_bytes(body)
        receipt["sha256"] = hashlib.sha256(body).hexdigest()
        try:
            receipt["meta_count"] = json.loads(body).get("meta", {}).get("count")
        except ValueError:
            receipt["meta_count"] = None
        receipts.append(receipt)
        print(f"{q['id']}: HTTP {receipt['status']}, count {receipt.get('meta_count')}", flush=True)
        time.sleep(pause)
    (out / "fetch_receipts.json").write_text(json.dumps(receipts, indent=1) + "\n")
    return receipts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", required=True, help="new or empty folder outside data/")
    parser.add_argument("--include-samples", action="store_true",
                        help="also fetch the four six-most-cited need samples (responses carry abstracts)")
    parser.add_argument("--dry-run", action="store_true", help="list the URLs and exit; no network")
    args = parser.parse_args(argv)
    out = check_out(args.out)
    queries = collect(include_samples=args.include_samples)
    if args.dry_run:
        for q in queries:
            print(f"{q['raw_file']}\t{q['url']}")
        print(f"{len(queries)} URLs; nothing fetched")
        return 0
    receipts = fetch(queries, out)
    failed = [r["id"] for r in receipts if r.get("status") != 200]
    print(f"{len(receipts)} requests, {len(failed)} failed; receipts in {out / 'fetch_receipts.json'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
