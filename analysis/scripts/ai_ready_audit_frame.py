#!/usr/bin/env python3
"""Build the audit frame from a harvest made by analysis/scripts/ai_ready_audit_harvest.py.

Keeps DataCite records whose title or description carries an AI-ready phrase, collapsing
versions and sibling records (same normalized title prefix) into one family. Keeps OpenAlex
works whose title or abstract carries an AI-ready phrase and a geoscience term (the OpenAlex
search also matches full text, so this local filter is what restricts it to title and abstract),
dropping OpenAlex datasets already present as a DataCite family.

Usage:
  python analysis/scripts/ai_ready_audit_frame.py runs/ai_ready_audit_<date>
Writes RUN/frame.jsonl and prints counts. The frame is not yet screened for geoscience scope.
"""
import collections
import json
import re
import sys
from pathlib import Path

AI = re.compile(r"\b(AI|ML)[- ]ready\b|machine[- ]learning[- ]ready", re.I)
GEO = re.compile(r"seismi|seismolog|earthquake|distributed acoustic sensing|insar|gnss|geodetic|synthetic aperture radar|"
                 r"remote sensing|landsat|sentinel-2|multispectral|hyperspectral|weather|climate|reanalysis|era5|cmip6|"
                 r"hydrolog|streamflow|groundwater|soil moisture|oceanograph|sea surface|argo|ocean model", re.I)


def family_key(title):
    t = title.lower()
    t = re.sub(r"v?\d+(\.\d+)+", "", t)
    t = re.sub(r"\(.*?\)|#\d+|\b[a-z]\d\b", "", t)
    t = re.sub(r"[^a-z ]", " ", t)
    return " ".join(t.split()[:6])


def main(run):
    frame, families = [], {}
    for line in open(run / "datacite_records.jsonl"):
        x = json.loads(line)
        if not AI.search(x["title"] + " " + x["description"]):
            continue
        key = family_key(x["title"])
        if key in families:
            families[key]["n_versions_or_siblings"] += 1
            continue
        row = {"unit": "dataset", "source": "datacite", "id": x["doi"], "url": x["url"], "title": x["title"], "year": x["year"],
               "publisher": x["publisher"], "disciplines": x["matched_disciplines"], "text": x["description"][:4000],
               "n_versions_or_siblings": 1}
        families[key] = row
        frame.append(row)
    for line in open(run / "openalex_works.jsonl"):
        x = json.loads(line)
        text = (x["title"] or "") + " " + (x["abstract"] or "")
        if not (AI.search(text) and GEO.search(text)):
            continue
        if x["type"] == "dataset" and family_key(x["title"] or "") in families:
            continue
        frame.append({"unit": "dataset" if x["type"] == "dataset" else "publication", "source": "openalex",
                      "id": x["doi"] or x["id"], "url": x["doi"] or x["id"], "title": x["title"], "year": x["year"],
                      "publisher": x["source"], "type": x["type"], "field": x["field"], "text": (x["abstract"] or "")[:4000],
                      "n_versions_or_siblings": 1})
    with open(run / "frame.jsonl", "w") as f:
        for row in frame:
            f.write(json.dumps(row) + "\n")
    print(len(frame), dict(collections.Counter(r["unit"] for r in frame)))
    print(sorted(collections.Counter((r["unit"], r["year"]) for r in frame).items()))
    if not frame:
        sys.exit("empty frame")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
