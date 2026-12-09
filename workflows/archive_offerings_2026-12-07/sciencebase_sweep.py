"""ScienceBase sweep for USGS solid-earth ML-ready data releases, 2026-12-07.

Queries the public catalog JSON API for pairs of ML terms and solid-earth topics,
saves every raw response, and writes the unique items to items.json.
"""
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlencode

OUT = Path(sys.argv[1])
RAW = OUT / "raw"
RAW.mkdir(parents=True, exist_ok=True)

ML = ['"machine learning"', '"deep learning"', '"neural network"', '"training data"', '"training dataset"', 'benchmark']
TOPICS = ["earthquake", "seismic", "seismology", "volcano", "landslide", "InSAR", "GNSS", "geodetic", "fault",
          '"ground motion"', "tsunami", "liquefaction", "magnetotelluric", "gravity", "borehole",
          '"distributed acoustic sensing"', "geothermal", '"induced seismicity"', "aftershock", '"phase picks"',
          "lidar", "geologic map", "mineral"]
FIELDS = "title,dates,summary,browseCategories,files,webLinks,parentId,link,contacts"

items, log = {}, []
for ml in ML:
    for topic in TOPICS:
        q = f"{ml} {topic}"
        url = "https://www.sciencebase.gov/catalog/items?" + urlencode(
            {"q": q, "format": "json", "max": 100, "fields": FIELDS})
        fn = RAW / f"{len(log):03d}.json"
        res = subprocess.run(["curl", "-sL", "--max-time", "60", "-o", str(fn), "-w", "%{http_code}", url], capture_output=True, text=True)
        status = res.stdout.strip()
        total, n = None, 0
        try:
            d = json.loads(fn.read_text())
            total = d.get("total")
            for it in d.get("items", []):
                n += 1
                rec = items.setdefault(it["id"], {"id": it["id"], "title": it.get("title"), "queries": [],
                                                  "summary": (it.get("summary") or "")[:600],
                                                  "dates": it.get("dates"), "browseCategories": it.get("browseCategories"),
                                                  "bytes": sum(f.get("size") or 0 for f in it.get("files") or []),
                                                  "n_files": len(it.get("files") or []),
                                                  "url": f"https://www.sciencebase.gov/catalog/item/{it['id']}",
                                                  "doi_links": [w.get("uri") for w in it.get("webLinks") or [] if "doi" in (w.get("uri") or "")]})
                rec["queries"].append(q)
        except Exception as exc:  # keep going; record the failure
            status += f" parse-error {exc}"
        log.append({"q": q, "status": status, "total": total, "returned": n, "file": fn.name})
        time.sleep(0.3)

(OUT / "items.json").write_text(json.dumps(list(items.values()), indent=1))
(OUT / "log.json").write_text(json.dumps(log, indent=1))
bad = [l for l in log if not l["status"].startswith("200")]
print(f"{len(log)} queries, {len(bad)} not 200, {len(items)} unique items")
