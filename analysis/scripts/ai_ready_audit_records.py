#!/usr/bin/env python3
"""List every record of the 7 December 2026 audit of records labeled AI-ready, with full citations.

    python analysis/scripts/ai_ready_audit_records.py fetch  # registry metadata into the private run folder (network)
    python analysis/scripts/ai_ready_audit_records.py write  # records.csv and records.bib in docs/ (offline)

Input, private (gitignored): runs/ai_ready_audit_2026-12-07/frame.jsonl (the audit frame, written by
analysis/scripts/ai_ready_audit_frame.py) and screen/screen.jsonl (the model screen, written by
analysis/ai_readiness/readiness_audit.py). Only bibliographic fields and the in-scope label leave the run
folder: no abstract or description text and no per-criterion code is written to docs/.

fetch: for each record with a DOI, BibTeX and an APA citation from doi.org content negotiation (the
registration agency's own record: Crossref, DataCite or others); for the records without a DOI, the
OpenAlex work record. Responses are cached in runs/ai_ready_audit_2026-12-07/citations/ with the HTTP status
and retrieval time, so write is offline and repeatable. No key, token or e-mail is sent.
"""
import csv
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs" / "ai_ready_audit_2026-12-07"
CACHE = RUN / "citations"
OUT = ROOT / "docs" / "ai_ready_audit_2026-12-07"
UA = "geoscience-ai-readiness-citation-fetch/1.0"
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>]+", re.I)


def records():
    with open(RUN / "frame.jsonl", encoding="utf-8") as fh:
        frame = [json.loads(l) for l in fh]
    with open(RUN / "screen" / "screen.jsonl", encoding="utf-8") as fh:
        screen = {s["record_id"]: s for s in (json.loads(l) for l in fh)}
    assert len(frame) == len(screen) == 253, (len(frame), len(screen))
    out = []
    for r in frame:
        m = DOI_RE.search(str(r["id"]) + " " + str(r.get("url") or ""))
        doi = m.group(0).rstrip(".").lower() if m else ""
        oa = r["id"] if str(r["id"]).startswith("https://openalex.org/") else ""
        out.append({**r, "doi": doi, "openalex": oa,
                    "in_scope": (screen[r["id"]].get("labels") or {}).get("in_scope", "")})
    return out


def cache_name(r):
    key = r["doi"] or r["openalex"].rsplit("/", 1)[-1]
    return re.sub(r"[^A-Za-z0-9._-]+", "_", key)


def get(url, accept):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.geturl(), resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, e.read().decode("utf-8", "replace")[:500]
    except Exception as e:  # network error: recorded, retried on the next fetch
        return 0, url, repr(e)


def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    for i, r in enumerate(records(), 1):
        path = CACHE / (cache_name(r) + ".json")
        if path.exists():
            prev = json.loads(path.read_text())
            if prev.get("ok") and (not r["doi"] or "crossref_status" in prev):
                continue
            if prev.get("ok") and r["doi"]:  # earlier fetch without the Crossref record: add it only
                time.sleep(0.3)
                st, _, body = get("https://api.crossref.org/works/" + urllib.parse.quote(r["doi"], safe=""), "application/json")
                prev["crossref_status"] = st
                prev["crossref"] = json.loads(body)["message"] if st == 200 else None
                prev["crossref_retrieved_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                path.write_text(json.dumps(prev, ensure_ascii=False, indent=1) + "\n")
                print(f"{i:3d} crossref {st} {r['doi']}", flush=True)
                continue
        rec = {"record_id": r["id"], "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        if r["doi"]:
            url = "https://doi.org/" + urllib.parse.quote(r["doi"], safe="/:;()._-")
            rec["bibtex_status"], _, rec["bibtex"] = get(url, "application/x-bibtex; charset=utf-8")
            time.sleep(0.3)
            rec["apa_status"], _, rec["apa"] = get(url, "text/x-bibliography; style=apa; locale=en-US")
            rec["ok"] = rec["bibtex_status"] == 200 and rec["bibtex"].lstrip().startswith("@")
            time.sleep(0.3)  # Crossref's JSON record: article number, type, venue (404 for DataCite DOIs)
            st, _, body = get("https://api.crossref.org/works/" + urllib.parse.quote(r["doi"], safe=""), "application/json")
            rec["crossref_status"] = st
            rec["crossref"] = json.loads(body)["message"] if st == 200 else None
        else:
            wid = r["openalex"].rsplit("/", 1)[-1]
            rec["openalex_status"], _, body = get("https://api.openalex.org/works/" + wid, "application/json")
            rec["openalex"] = json.loads(body) if rec["openalex_status"] == 200 else body
            rec["ok"] = rec["openalex_status"] == 200
        path.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        print(f"{i:3d} {'ok ' if rec['ok'] else 'ERR'} {r['doi'] or r['openalex']}", flush=True)
        time.sleep(0.3)


# ---------------------------------------------------------------- write

def ascii_fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def bib_fields(entry):
    """Top-level fields of one BibTeX entry, brace-aware; values keep their inner braces."""
    m = re.match(r"\s*@(\w+)\s*\{\s*([^,]*),", entry)
    etype, fields, i = m.group(1).lower(), {}, m.end()
    while True:
        m = re.compile(r"\s*(\w+)\s*=\s*", re.S).match(entry, i)
        if not m:
            break
        name, j = m.group(1).lower(), m.end()
        if entry[j] == "{":
            depth, k = 0, j
            while True:
                depth += {"{": 1, "}": -1}.get(entry[k], 0)
                k += 1
                if depth == 0:
                    break
            val, i = entry[j + 1:k - 1], k
        elif entry[j] == '"':
            k = entry.index('"', j + 1)
            val, i = entry[j + 1:k], k + 1
        else:
            m2 = re.compile(r"[^,}\s]+").match(entry, j)
            val, i = m2.group(0), m2.end()
        fields[name] = " ".join(val.split())
        m3 = re.compile(r"\s*,?").match(entry, i)
        i = m3.end()
    return etype, fields


TYPES = {"article", "book", "inbook", "incollection", "inproceedings", "misc", "phdthesis", "mastersthesis",
         "techreport", "unpublished", "proceedings", "manual"}


def make_key(fields, year, used):
    first = fields.get("author", "").split(" and ")[0]
    last = first.split(",")[0] if "," in first else (first.split()[-1] if first.split() else "anon")
    last = re.sub(r"[^a-z]", "", ascii_fold(re.sub(r"[{}\\'\"`^~]", "", last)).lower()) or "anon"
    words = [w for w in re.findall(r"[a-z0-9]+", ascii_fold(re.sub(r"[{}\\]", "", fields.get("title", ""))).lower())
             if w not in {"a", "an", "the", "of", "on", "for", "and", "in", "to", "with", "from", "ai", "ready"}]
    key = f"{last}{year}{words[0] if words else 'record'}"[:48]
    base, n = key, 1
    while key in used:
        n += 1
        key = f"{base}{chr(96 + n)}"
    used.add(key)
    return key


def latex_escape(s):
    s = s.replace("\\", " ").replace("{", "").replace("}", "")
    for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("$", r"\$")):
        s = s.replace(a, b)
    return s


def openalex_entry(w):
    """A BibTeX entry built only from fields of the OpenAlex work record."""
    authors = " and ".join(latex_escape(a["author"]["display_name"]) for a in w.get("authorships", [])
                           if a.get("author", {}).get("display_name"))
    src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    url = ((w.get("primary_location") or {}).get("landing_page_url")) or w["id"]
    f = {"title": "{" + latex_escape(w.get("display_name") or w.get("title") or "") + "}",
         "year": str(w.get("publication_year") or ""), "url": url, "note": f"OpenAlex {w['id'].rsplit('/', 1)[-1]}"}
    if authors:
        f["author"] = authors
    if src:
        f["howpublished"] = "{" + latex_escape(src) + "}"
    return "misc", f


def clean_value(name, v):
    """Registry text to BibTeX: HTML entities decoded (some are double-encoded), bare &, %, # escaped."""
    for _ in range(2):
        v = html.unescape(v)
    v = " ".join(v.replace("\u00a0", " ").split())
    if name in ("url", "doi"):
        return v
    v = re.sub(r"(?<!\\)([&%#_])", r"\\\1", v)
    if name in ("author", "editor"):  # registry names ending in a stray comma ("Mehedi," or "Moreno, and")
        v = re.sub(r",\s*(?= and |$)", "", v)
    if name == "title" and not (v.startswith("{") and v.endswith("}")):
        v = "{" + v + "}"  # keep the registry's capitalization
    return v


def normalize(f, etype):
    """Make each entry compile with standard styles without inventing a field.

    An @article the registry gives without a journal (preprints, conference abstracts, repository copies)
    becomes @misc with the publisher as howpublished; a thesis without a school takes the publisher as school;
    an entry without an author gets a sort key from its title."""
    f = {k: clean_value(k, v) for k, v in f.items()}
    for name in ("author", "editor"):  # Crossref records that tag an affiliation as a nameless author
        if f.get(name):
            people = [a.strip() for a in re.split(r"\s+and\s+", " " + f[name] + " ") if a.strip().strip(",")]
            f[name] = " and ".join(people)
            if not f[name]:
                f.pop(name)
    if etype == "article" and not f.get("journal"):
        etype = "misc"
        if f.get("publisher"):
            f["howpublished"] = f.pop("publisher")
    if etype == "phdthesis" and not f.get("school") and f.get("publisher"):
        f["school"] = f.pop("publisher")
    if etype == "inproceedings" and not f.get("booktitle"):
        etype = "misc" if f.get("author") else "proceedings"
    if not f.get("author") and not f.get("editor"):
        f["key"] = re.sub(r"[{}\\]", "", f.get("title", ""))[:40]
    return f, etype


PREPRINT_SERVERS = {"10.22541/essoar": "ESS Open Archive", "10.31223/": "EarthArXiv", "10.31235/": "SocArXiv",
                    "10.21203/rs": "Research Square", "10.1101/": "bioRxiv", "10.20944/preprints": "Preprints.org",
                    "10.2139/ssrn": "SSRN", "10.48550/arxiv": "arXiv"}


def copernicus_meeting(doi):
    """Venue of a Copernicus meeting abstract, read from its DOI (egusphere-egu26-9855, ems2025-526, ...)."""
    m = re.match(r"10\.5194/egusphere-egu(\d\d)-(\d+)$", doi)
    if m:
        return f"Abstract EGU{m.group(1)}-{m.group(2)}, EGU General Assembly 20{m.group(1)}"
    m = re.match(r"10\.5194/ems(\d{4})-(\d+)$", doi)
    if m:
        return f"Abstract EMS{m.group(1)}-{m.group(2)}, EMS Annual Meeting {m.group(1)}"
    m = re.match(r"10\.5194/egusphere-(gc\d+)-([a-z]+)-(\d+)$", doi)
    if m:
        return f"Abstract {m.group(1).upper()}-{m.group(2).capitalize()}-{m.group(3)}, EGU Galileo Conference {m.group(1).upper()}"
    return ""


def enrich(f, etype, doi, cr):
    """Fields the content-negotiation BibTeX leaves out, from the Crossref record of the same DOI or the DOI itself."""
    if cr:
        if cr.get("article-number") and not f.get("pages"):
            f["pages"] = cr["article-number"]
        if cr.get("type") == "journal-article" and not f.get("journal") and cr.get("container-title"):
            etype, f["journal"] = "article", clean_value("journal", cr["container-title"][0])
    venue = copernicus_meeting(doi)
    if venue:
        etype, f["howpublished"] = "misc", venue
        f.pop("publisher", None)
    elif (cr or {}).get("subtype") == "preprint" or doi.startswith("10.48550/arxiv"):
        server = next((v for k, v in PREPRINT_SERVERS.items() if doi.startswith(k)), "")
        server = server or ", ".join(i["name"] for i in (cr or {}).get("institution") or [])
        if server:
            etype, f["howpublished"] = "misc", "Preprint, " + server
            f.pop("publisher", None)
    return f, etype


def load_overrides():
    out = {}
    path = OUT / "records_overrides.csv"
    if path.exists():
        with open(path, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                out.setdefault(row["record_id"], []).append(row)
    return out


def apply_overrides(f, etype, rows):
    for row in rows:
        if row["field"] == "type":
            etype = row["value"]
        elif row["value"]:
            f[row["field"]] = row["value"]
        else:
            f.pop(row["field"], None)
    return f, etype


def detex(s):
    s = re.sub(r"\\[`'^\"~=.uvHcr]\{?(\\?[A-Za-z])\}?", lambda m: {"\\i": "i"}.get(m.group(1), m.group(1)), s)
    s = s.replace("{\\textdegree}", "°").replace("\\&", "&").replace("\\%", "%").replace("\\#", "#").replace("\\_", "_")
    s = s.replace("--", "–")
    return " ".join(re.sub(r"[{}]", "", s).split())


def cite(f, etype, tag=""):
    """One citation string from the final BibTeX fields: Authors (year). Title. Venue, volume(number), pages. Link."""
    names = []
    for a in re.split(r"\s+and\s+", f.get("author", "")):
        a = detex(a)
        if not a:
            continue
        last, first = (a.split(",", 1) + [""])[:2] if "," in a else (a.rsplit(" ", 1)[::-1] + [""])[:2]
        initials = " ".join("-".join(q[0] + "." for q in p.split("-") if q) for p in re.split(r"[\s.]+", first.strip()) if p)
        names.append(last.strip() + (", " + initials if initials else ""))
    who = (", ".join(names[:-1]) + ", & " + names[-1]) if len(names) > 1 else (names[0] if names else "")
    if len(names) > 20:
        who = ", ".join(names[:19]) + ", ... " + names[-1]
    venue = detex(f.get("journal") or f.get("booktitle") or f.get("howpublished") or f.get("school")
                  or f.get("institution") or f.get("publisher") or "")
    vol = f.get("volume", "") + (f"({f['number']})" if f.get("number") and etype == "article" else "")
    if etype == "techreport" and f.get("number"):
        venue += f", {f['number']}"
    tail = ", ".join(x for x in (venue, vol, detex(f.get("pages", ""))) if x)
    link = ("https://doi.org/" + f["doi"]) if f.get("doi") else f.get("url", "")
    parts = [f"{who} ({f.get('year') or 'n.d.'})." if who else f"{detex(f.get('title', ''))} ({f.get('year') or 'n.d.'}).",
             (f"{detex(f.get('title', ''))}" + (f" {tag}" if tag else "") + ".") if who else tag, f"{tail}." if tail else "", link]
    return " ".join(p for p in parts if p)


def write():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, entries, used, missing = [], [], set(), []
    overrides = load_overrides()
    for r in records():
        path = CACHE / (cache_name(r) + ".json")
        c = json.loads(path.read_text()) if path.exists() else {}
        if not c.get("ok"):
            missing.append(r["doi"] or r["openalex"])
            continue
        if r["doi"]:
            etype, f = bib_fields(c["bibtex"])
            if etype not in TYPES:
                etype = "misc"
            f.pop("abstract", None)
            f["doi"] = r["doi"]
            f, etype = enrich(f, etype, r["doi"], c.get("crossref"))
            if not f.get("title"):  # registry record without a title: the title the audit read
                f["title"] = "{" + latex_escape(" ".join(str(r["title"]).split())) + "}"
            f.setdefault("url", "https://doi.org/" + r["doi"])
            source = "doi.org content negotiation" + (" and Crossref record" if c.get("crossref") else "")
        else:
            etype, f = openalex_entry(c["openalex"])
            source = "OpenAlex work record"
        f, etype = normalize(f, etype)
        if r["id"] in overrides:
            f, etype = apply_overrides(f, etype, overrides.pop(r["id"]))
            source += "; corrected from records_overrides.csv"
        year = re.sub(r"\D", "", f.get("year", "")) or str(r["year"])
        f["year"] = year
        key = make_key(f, year, used)
        f["note"] = "; ".join(x for x in (f.get("note", ""), f"Audit record {r['id']}") if x)
        # Resource type as the registry's own citation labels it ([Dataset], [Computer software], ...).
        m = re.search(r"\[(Dataset|Data set|Computer software|Software|Preprint|Data)[^\]]*\]", c.get("apa") or "")
        tag = m.group(0) if m else ("[Dataset]" if not r["doi"] and r["unit"] == "dataset" else "")
        apa = cite(f, etype, tag)
        order = ["author", "editor", "key", "title", "journal", "booktitle", "howpublished", "publisher", "school", "institution",
                 "address", "type", "volume", "number", "pages", "month", "year", "doi", "eprint", "archiveprefix", "url", "note"]
        body = ",\n".join(f"  {k:<12} = {{{f[k]}}}" for k in order if f.get(k))
        entries.append(f"@{etype}{{{key},\n{body}\n}}")
        rows.append({
            "record_id": r["id"], "bib_key": key, "in_scope": r["in_scope"],
            "unit": r["unit"], "source": r["source"], "year": r["year"],
            "doi": r["doi"], "url": r.get("url") or "", "title": " ".join(str(r["title"]).split()),
            "publisher": r.get("publisher") or "", "disciplines": ";".join(r.get("disciplines") or []),
            "n_versions_or_siblings": r.get("n_versions_or_siblings") or "",
            "citation": apa, "citation_source": source, "retrieved_utc": c["retrieved_utc"],
        })
    if overrides:
        sys.exit(f"overrides for records not in the frame: {sorted(overrides)}")
    if missing:
        sys.exit(f"{len(missing)} records without fetched metadata; run fetch again: {missing[:5]}")
    with open(OUT / "records.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    head = ("% Every record of the audit of records labeled AI-ready (frame of 253; 184 coded in scope).\n"
            "% Written by analysis/scripts/ai_ready_audit_records.py write; see records.csv for the in-scope label.\n\n")
    (OUT / "records.bib").write_text(head + "\n\n".join(entries) + "\n", encoding="utf-8")
    n_in = sum(r["in_scope"] == "yes" for r in rows)
    print(f"Wrote {len(rows)} records ({n_in} in scope) to records.csv and records.bib.")


if __name__ == "__main__":
    {"fetch": fetch, "write": write}[sys.argv[1] if len(sys.argv) > 1 else ""]()
