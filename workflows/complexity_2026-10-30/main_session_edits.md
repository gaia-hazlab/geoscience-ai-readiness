# Main-session edits of the complexity tables, 30 October 2026

Commands that the main Claude Code session (Claude Opus 5.5) ran on 30 October 2026 to copy the subagent outputs from `<scratch>/research/` into `docs/complexity_2026-10-30/` and to correct them. Quoted from the session record; local paths replaced by `<repo>` and `<scratch>`. Repository paths are those of that date: `scripts/` is now `analysis/scripts/` (old-to-new table in `docs/provenance.md`). `eos_guidelines.json`, written by two of these steps, was later removed from the repository (CHANGELOG, 0.5.0 and later).

## unobserved_drivers.json: copied; three value_text entries reworded as qualitative

Run 2026-10-30 13:24 UTC.

````bash
mkdir -p docs/complexity_2026-10-30 && python3 -I - <<'EOF'
import json
R='<scratch>/research/'
p=json.load(open(R+'unobserved_drivers.json'))
fix={'uo-01':"qualitative: loss increase caused primarily by increasing exposure and value of capital at risk",
     'uo-03':"qualitative: capacity (vulnerability) uncertainty larger than demand (ground motion) uncertainty for a single scenario",
     'uo-04':"qualitative: ranking only; design level (an exposure attribute) first, then fragility functions, median ground motion, GMPE, structural type"}
for r in p['rows']:
    if r['id'] in fix: r['value_text']=fix[r['id']]
print(p['method'])
json.dump(p,open('docs/complexity_2026-10-30/unobserved_drivers.json','w'),indent=1,ensure_ascii=False)
EOF
````

## power_laws.json: copied; pl-25 moved to comparison

Run 2026-10-30 13:24 UTC.

````bash
R=<scratch>/research && python3 -I - <<EOF
import json,collections
p=json.load(open('$R/power_laws.json'))
for r in p['rows']:
    if r['id']=='pl-25':
        r['domain']='comparison'; r['notes']='Heliophysics, not geoscience; moved to comparison on 2026-10-30. '+r['notes']
json.dump(p,open('docs/complexity_2026-10-30/power_laws.json','w'),indent=1,ensure_ascii=False)
c=collections.Counter((r['domain'],r['tested_vs_alternatives']) for r in p['rows'] if r['id']!='pl-summary-clauset')
for k,v in sorted(c.items()): print(k,v)
EOF
python3 -I scripts/complexity_tables.py 2>&1 | head -5
````

## coupled_pdes.json: copied; dims_tag added

Run 2026-10-30 13:25 UTC.

````bash
R=<scratch>/research && python3 -I - <<EOF
import json
p=json.load(open('$R/coupled_pdes.json'))
tag={'pde-01':'2D antiplane','pde-02':'2D antiplane','pde-03':'3D','pde-04':'2D antiplane','pde-05':'3D','pde-06':'3D','pde-07':'3D',
'pde-08':None,'pde-09':'1D steady','pde-10':'axisymmetric + 1D shells','pde-11':'3D','pde-12':'1D steady','pde-13':'3D ice + 1D plume',
'pde-14':'1D vertical','pde-15':'3D','pde-16':'3D','pde-17':'3D + 2D sea ice','pde-18':'3D','pde-19':'3D','pde-20':'3D'}
for r in p['rows']:
    r['dims_tag']=tag[r['id']]
p['method']+=" Field dims_tag is a short label of spatial_dims added on 2026-10-30 for figure annotation."
json.dump(p,open('docs/complexity_2026-10-30/coupled_pdes.json','w'),indent=1,ensure_ascii=False)
for r in p['rows']:
  if r['id'] in ('pde-05','pde-17','pde-14','pde-01'): print(r['id'],r['source'],r['doi'],r['url'],'|',r['quote'],'|',r['constitutive_closures'],'|',r['notes'][:250]);print()
EOF
````

## dimensionality.json: copied; dim-05, dim-18 source text; dim-24 value set from the source

Run 2026-10-30 13:29 UTC.

````bash
D=<scratch>/research; grep -o ".\{80\}D ≃ 13.\{60\}\|.\{80\}D = 13.\{60\}\|.\{80\}D≃13.\{60\}\|.\{60\}13 for.\{60\}" $D/dl_dim/PMC5264183.txt | head -3
cd <repo> && python3 -I - <<EOF
import json
p=json.load(open('$D/dimensionality.json'))
for r in p['rows']:
    if r['id'] in ('dim-05','dim-18'): r['source']='none found in searches of 2026-10-30'
    if r['id']=='dim-24':
        r['value']=40; r['units']='percent of variance (first principal component, North component)'
        r['quantity']='variance fraction explained by the first principal component of common-mode error'
json.dump(p,open('docs/complexity_2026-10-30/dimensionality.json','w'),indent=1,ensure_ascii=False)
EOF
python3 -I scripts/complexity_tables.py
````

## readiness_profile.json: note wording; validator change

Run 2026-10-30 13:46 UTC.

````bash
python3 - <<'EOF'
from pathlib import Path
p=Path('scripts/complexity_tables.py'); s=p.read_text()
a='            if any(ch.isdigit() for ch in cell.get("note", "")):'
b='            if NOTE_NUMBER.search(cell.get("note", "")):'
assert a in s; s=s.replace(a,b)
s=s.replace('NUMBER = (int, float)\n','NUMBER = (int, float)\nNOTE_NUMBER = re.compile(r"(?<![A-Za-z])\\d")  # a free-standing number; names such as ERA5 pass\n')
p.write_text(s)
q=Path('docs/complexity_2026-10-30/readiness_profile.json'); t=q.read_text()
t=t.replace('"ASF volume from a 2023 secondary source"','"archive volume from a secondary source"'); q.write_text(t)
EOF
python3 -I scripts/complexity_tables.py
````

## readiness_profile.json: GNSS ml_ready status set to not found

Run 2026-10-30 13:47 UTC.

````bash
python3 - <<'EOF'
from pathlib import Path
p=Path('scripts/complexity_figures.py'); s=p.read_text()
a='''                    pr = pairs[ref[5:]]
                    if pr["share_percent"] is not None:
                        shares.append(f"{pr['share_percent']:.2g}%")'''
b='''                    pr = pairs[ref[5:]]
                    tag = ref[5:].split(": ")[1] + " " if ": " in ref and len(ev) > 1 else ""
                    if pr["share_percent"] is not None:
                        pct = pr["share_percent"]
                        shares.append(tag + ("below 0.001%" if pct < 0.001 else f"{pct:.2g}%"))'''
assert a in s; s=s.replace(a,b); p.write_text(s)
q=Path('docs/complexity_2026-10-30/readiness_profile.json'); t=q.read_text()
a='"ml_ready": {"status": "measured", "evidence": ["pair:Geodesy: GNSS"], "note": "no released ML-ready benchmark found"}'
assert a in t; t=t.replace(a,a.replace('"measured"','"not found"')); q.write_text(t)
EOF
pixi run python scripts/complexity_figures.py | tail -1
````

## ai_evidence.json: copied; ai-21 and ai-22 moved to closures

Run 2026-10-30 13:57 UTC.

````bash
R=<scratch>/research && python3 - <<EOF
import json
from pathlib import Path
p=json.load(open('$R/ai_evidence.json'))
for r in p['rows']:
    if r['id'] in ('ai-21','ai-22'):
        r['axis']='closures'
        r['notes']='Moved from tails to closures on 2026-10-30: the task learns where aftershocks occur from stress change, a learned closure, not event size. '+r['notes']
p['method']+=' On 2026-10-30 rows ai-21 and ai-22 were moved from axis tails to closures (see their notes).'
json.dump(p,open('docs/complexity_2026-10-30/ai_evidence.json','w'),indent=1,ensure_ascii=False)
e=json.load(open('$R/eos_guidelines.json'))
for it in e['items']:
    if 'AI' in it['item'] or 'artificial' in (it.get('quote') or ''):
        it['checked_in_text']=True
        it['notes']='Re-read in the eos.org/submit page text (browser innerText) on 2026-10-30 in the main session.'
        print(it)
json.dump(e,open('docs/complexity_2026-10-30/eos_guidelines.json','w'),indent=1,ensure_ascii=False)
s=Path('scripts/complexity_tables.py').read_text()
a='''    "unobserved_drivers.json": ("uo-", ("category", "region", "outcome")),
}'''
b='''    "unobserved_drivers.json": ("uo-", ("category", "region", "outcome")),
    "ai_evidence.json": ("ai-", ("axis", "evidence_type", "task", "baseline", "metric")),
}
AXES = {"dimensionality", "closures", "tails", "unobserved"}'''
assert a in s; s=s.replace(a,b)
a='''    if "kind" in extra and row["kind"] not in ("nominal", "effective"):'''
b='''    if "axis" in extra and (row["axis"] not in AXES or row["evidence_type"] not in ("success", "limitation")):
        bad(f"axis must be one of {sorted(AXES)} and evidence_type success or limitation")
    if "kind" in extra and row["kind"] not in ("nominal", "effective"):'''
assert a in s; s=s.replace(a,b)
Path('scripts/complexity_tables.py').write_text(s)
EOF
python3 -I scripts/complexity_tables.py
````

## readiness_profile.json: Published AI results column added

Run 2026-10-30 13:57 UTC.

````bash
python3 - <<'EOF'
import json
from pathlib import Path
e=Path('docs/complexity_2026-10-30/eos_guidelines.json'); s=e.read_text()
s=s.replace('"eos.org/submit (read via WebFetch summarizer)"','"eos.org/submit (WebFetch summary by subagent; page text re-read in browser by main session)"'); e.write_text(s)
p=Path('docs/complexity_2026-10-30/readiness_profile.json'); prof=json.loads(p.read_text())
ai={"Seismology":("measured",["ai-02","ai-03","ai-27","ai-20","ai-28","ai-21","ai-22"],"deep-learning pickers and catalogs; magnitude saturation and cross-domain transfer limits"),
    "Distributed acoustic sensing":("partial",["ai-07"],"success only; no sourced limitation found"),
    "Radar (SAR and InSAR)":("partial",["ai-08"],"success only; no sourced limitation found"),
    "Weather and climate":("measured",["ai-04","ai-05","ai-06","ai-09","ai-10","ai-11","ai-12","ai-13","ai-14","ai-17","ai-18","ai-19"],"forecast skill beats physics baselines; resolution, out-of-distribution and extremes limits"),
    "Hazard outcomes (loss, exposure)":("measured",["ai-23","ai-24","ai-25","ai-26"],"building footprints from imagery; coverage and recall gaps in Africa")}
for r in prof['rows']:
    if r['discipline'] in ai:
        st,ev,note=ai[r['discipline']]; r['ai_results']={"status":st,"evidence":ev,"note":note}
prof['method']+=" For the 'Published AI results' column, measured = at least one sourced success and one sourced limitation; partial = one side only."
# Keep the one-line-per-row layout
lines=['{',f' "retrieved": {json.dumps(prof["retrieved"])},',f' "method": {json.dumps(prof["method"],ensure_ascii=False)},',
       f' "statuses": {json.dumps(prof["statuses"])},',' "columns": [']
lines.append(',\n'.join('  '+json.dumps(c,ensure_ascii=False) for c in prof['columns'])); lines.append(' ],'); lines.append(' "rows": [')
rows=[]
for r in prof['rows']:
    inner=',\n'.join(f'   {json.dumps(k)}: {json.dumps(v,ensure_ascii=False)}' for k,v in r.items())
    rows.append('  {\n'+inner+'}')
lines.append(',\n'.join(rows)); lines.append(' ]'); lines.append('}')
p.write_text('\n'.join(lines)+'\n')
EOF
python3 -I scripts/complexity_tables.py | tail -1 && pixi run python scripts/complexity_figures.py | tail -1
````

## ai_evidence.json: ai-21 removed; ai-30 and ai-31 added from abstracts read in the main session

Run 2026-10-30 14:00 UTC.

````bash
python3 - <<'EOF'
import json
from pathlib import Path
p=Path('docs/complexity_2026-10-30/ai_evidence.json'); t=json.loads(p.read_text())
t['rows']=[r for r in t['rows'] if r['id']!='ai-21']
for r in t['rows']:
    if r['id']=='ai-22':
        r['notes']=('Critiques DeVries et al. (2018, Nature, doi 10.1038/s41586-018-0438-y), which was removed from this table on 2026-10-30 as a '
                    'contested exemplar. As of 2026-10-30 Nature and Crossref show a Matters Arising (this paper) and a Reply (Meade 2019), no retraction. ')+r['notes']
base=dict(axis='closures',evidence_type='success',baseline='temporal ETAS model',where_read='abstract',checked_in_text=True,value_min=None,value_max=None)
t['rows']+= [
 dict(base,id='ai-30',task='earthquake forecasting with a neural temporal point process (RECAST)',metric='training-catalog size above which RECAST beats ETAS',
      item='RECAST, Southern California catalogs',quantity='minimum training-set size for improved fit and forecast accuracy over ETAS',
      value=1e4,value_text='improved fit and forecast accuracy compared to our benchmark when the training set is sufficiently long (>10^4 events)',
      units='events',source='Dascher-Cousineau et al. (2023), Geophysical Research Letters',doi='10.1029/2023gl103909',
      url='https://doi.org/10.1029/2023gl103909',as_of='2023-08',
      quote='improved fit and forecast accuracy compared to our benchmark when the training set is sufficiently long (>10 4 events)',
      notes='Abstract read via the OpenAlex API in the main session on 2026-10-30; the superscript renders as "10 4" in the extracted text. Also a data requirement: below about 10^4 events the advantage is not claimed.'),
 dict(base,id='ai-31',task='short-term earthquake forecasting with a neural point process',metric='lowest input magnitude at which the neural model kept skill while ETAS degraded',
      item='2016-2017 Central Apennines sequence, enhanced catalog',quantity='input magnitude threshold',
      value=1.2,value_text='both models perform similarly above M3; lowering the threshold to M1.2 reduces the performance of ETAS unlike the neural model',
      units='magnitude',source='Stockman, Lawson & Werner (2023), Earth\'s Future',doi='10.1029/2023ef003777',
      url='https://doi.org/10.1029/2023ef003777',as_of='2023-09',
      quote='lowering the threshold to M1.2 reduces the performance of ETAS unlike the neural model',
      notes='Abstract read via the OpenAlex API in the main session on 2026-10-30. Authors attribute part of the gain to handling incomplete data; target events M3+.'),
]
t['method']+=' On 2026-10-30 row ai-21 (DeVries et al. 2018) was removed as a contested exemplar and rows ai-30 and ai-31 were added from abstracts read in the main session.'
p.write_text(json.dumps(t,indent=1,ensure_ascii=False))
q=Path('docs/complexity_2026-10-30/readiness_profile.json'); s=q.read_text()
s=s.replace('"ai-28", "ai-21", "ai-22"]','"ai-28", "ai-22", "ai-30", "ai-31"]'); q.write_text(s)
EOF
grep -c '"ai-30", "ai-31"' docs/complexity_2026-10-30/readiness_profile.json; python3 -I scripts/complexity_tables.py | tail -1; grep -rn "DeVries" docs/complexity_2026-10-30/*.md scripts/ | head
````
