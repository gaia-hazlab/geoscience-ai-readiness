# Quoted from the session record of 10 November 2026 (main Claude Code session, Claude Opus 5.5), run from the repository root.
# The session re-read the two ERA5 source texts that day before running it.
python3 - <<'EOF'
import json
from pathlib import Path
p=Path("docs/archive_readiness_2026-10-30/archives.json"); raw=p.read_text(); d=json.loads(raw)
indent = 1 if raw.startswith('{\n "') else 2
for r in d["archives"]:
    if r["archive"]=="ECMWF ERA5 (raw, on MARS)":
        r["checked_in_text"]=True; r["checked_on"]="2026-11-10"
        r["note"]=("Read in the page text on 2026-11-10. 'These datasets' are ERA5-complete and ERA5.1-complete: raw output on the "
                   "native grid with model levels and full wave spectra, held on the MARS tape archive. The same paragraph also "
                   "mentions ERA5-Land, so the figure may include it.")
    if r["archive"]=="ERA5 total as stated by the ARCO-ERA5 project":
        r["checked_in_text"]=True; r["checked_on"]="2026-11-10"
        r["weak"]=("read in the README text on 2026-11-10; likely stale: the same paragraph dates ERA5 from 1979 (the record now "
                   "starts in 1940) and the ARCO model-level copy alone is 5.88 PB; disagrees with the ECMWF figure of about 10 PB")
d["method"] += " The two ERA5 volume rows were re-read in their source text on 2026-11-10 (checked_on)."
p.write_text(json.dumps(d, indent=indent, ensure_ascii=False) + "\n")
EOF
git diff --stat; git diff docs/archive_readiness_2026-10-30/archives.json | grep '^[-+]' | cut -c1-200 | head -20; python3 -c "
import json; d=json.load(open('docs/archive_readiness_2026-10-30/archives.json'))['archives']; print(sum(not r['checked_in_text'] for r in d),'of',len(d),'rows still not read in source')"
