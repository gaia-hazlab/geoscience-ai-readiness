# Main-session steps that wrote the Commentary figure tables

Commands that the main Claude Code session (Claude Opus 5.5) ran on 7 December 2026 (US Pacific; 8 December UTC) to write the Commentary figure tables in `paper/jgrmlc_commentary/figures/data/`. They are quoted from the session record. Local paths were replaced by `<repo>` and `<scratch>`, and workflow run ids by the workflow name. Steps that only moved figure labels or edited drawing code in `make_figures.py` (label positions, axis mapping, legend) are left out, as is one later step that removed two sentences about unpublished planning documents from the simulation screen before it was committed as `figure2_simulation_sources.json`. Values typed into these commands were read from the workflow outputs in the sibling folders, or are the author guidance the commands say they are.

## Figure 1, first version of the task list and first-pass grades (T1 to T5, deployment row D1)

Run 2026-12-08 01:06 UTC.

````bash
cat > <repo>/paper/jgrmlc_commentary/figures/data/figure1_tasks.csv <<'EOF'
task_id,mode,discipline,task,dataset
T1,training,Seismology,Phase picker for new regions,STEAD
T2,training,Weather,Medium-range forecast emulator,WeatherBench 2 (ERA5)
T3,training,Radar remote sensing,Flood maps in unseen countries,Sen1Floods11
T4,training,Hydrology,Streamflow in ungauged basins,Caravan
T5,training,Oceanography,Sea-surface height from sparse altimetry,OceanBench
D1,deployment,Seismology,Run a trained picker over the archive,SCEDC and EarthScope cloud archives
EOF
cat > <repo>/paper/jgrmlc_commentary/figures/data/figure1_grades.csv <<'EOF'
task_id,criterion,readiness_percent,basis
T1,A1,75,"PROPOSED. Sources and license documented; versioning partial"
T1,A2,50,"PROPOSED. Resampled and detrended; instrument response not removed"
T1,A3,50,"PROPOSED. SNR per trace; noise class provided"
T1,A4,100,"PROPOSED. HDF5 and CSV metadata; SeisBench loader"
T1,B1,50,"PROPOSED. Event and station counts given; regions uneven"
T1,B2,50,"PROPOSED. Magnitude and distance distributions shown"
T1,B3,50,"PROPOSED. SNR given; pick uncertainty partial"
T1,B4,25,"PROPOSED. No guidance on physically valid augmentation"
T1,B5,75,"PROPOSED. Catalog picks; manual versus automatic partly flagged"
T1,B6,75,"PROPOSED. Fixed 60 s three-component windows; sample count stated"
T1,B7,25,"PROPOSED. No split by region or event; random splits leak"
T2,A1,100,"PROPOSED. ERA5 version and DOI"
T2,A2,100,"PROPOSED. Regridding documented"
T2,A3,75,"PROPOSED. Reanalysis known gaps documented upstream"
T2,A4,100,"PROPOSED. Analysis-ready Zarr in the cloud"
T2,B1,50,"PROPOSED. Years as units; temporal dependence not quantified"
T2,B2,75,"PROPOSED. Climatology baselines"
T2,B3,50,"PROPOSED. Reanalysis uncertainty not carried into the benchmark"
T2,B4,,"Not applicable"
T2,B5,100,"PROPOSED. Targets are future states, defined"
T2,B6,75,"PROPOSED. Resolutions and sizes stated"
T2,B7,100,"PROPOSED. Train, validation and test by year"
T3,A1,75,"PROPOSED. Sentinel-1 sources and license"
T3,A2,75,"PROPOSED. GRD processing documented"
T3,A3,50,"PROPOSED. Cloud and no-data masks partial"
T3,A4,75,"PROPOSED. GeoTIFF chips with catalog"
T3,B1,75,"PROPOSED. Flood events and countries counted"
T3,B2,50,"PROPOSED. Class balance reported in part"
T3,B3,50,"PROPOSED. Weak labels distinguished from hand labels"
T3,B4,25,"PROPOSED. Not addressed"
T3,B5,100,"PROPOSED. Hand-labeled chips with provenance"
T3,B6,50,"PROPOSED. Chip size stated; independence of chips not"
T3,B7,100,"PROPOSED. One country held out as a transfer test"
T4,A1,100,"PROPOSED. Sources, licenses and versions per basin"
T4,A2,75,"PROPOSED. Forcing harmonized from one reanalysis"
T4,A3,50,"PROPOSED. Gauge gaps flagged; quality varies by source"
T4,A4,100,"PROPOSED. netCDF and CSV with attributes"
T4,B1,75,"PROPOSED. Basins counted across continents"
T4,B2,50,"PROPOSED. Catchment attributes; flow regime balance partial"
T4,B3,25,"PROPOSED. Streamflow measurement uncertainty absent"
T4,B4,,"Not applicable"
T4,B5,75,"PROPOSED. Observed streamflow targets"
T4,B6,75,"PROPOSED. Daily series and attribute counts stated"
T4,B7,25,"PROPOSED. No prescribed spatial split for ungauged tests"
T5,A1,75,"PROPOSED. Model and altimetry sources documented"
T5,A2,75,"PROPOSED. Processing steps standardized"
T5,A3,50,"PROPOSED. Sparsity documented; gaps by design"
T5,A4,100,"PROPOSED. xarray pipelines"
T5,B1,50,"PROPOSED. Regions and periods limited"
T5,B2,25,"PROPOSED. Distribution of conditions not characterized"
T5,B3,50,"PROPOSED. Simulated versus real noise discussed"
T5,B4,,"Not applicable"
T5,B5,75,"PROPOSED. Simulated truth for the simulation task"
T5,B6,50,"PROPOSED. Grid sizes stated"
T5,B7,75,"PROPOSED. Simulation-to-observation transfer defined"
D1,A1,100,"PROPOSED. Open FDSN data with network citations"
D1,A2,75,"PROPOSED. Responses in StationXML; instrument changes over decades"
D1,A3,50,"PROPOSED. Gaps visible per channel, not summarized"
D1,A4,100,"PROPOSED. miniSEED in cloud object storage"
D1,B1,,"Not applicable to inference"
D1,B2,50,"PROPOSED. Shift from the model's training data not characterized"
D1,B3,50,"PROPOSED. Noise varies by station and era"
D1,B4,,"Not applicable to inference"
D1,B5,,"Not applicable to inference"
D1,B6,100,"PROPOSED. Petabyte-scale throughput measured by Ni et al. 2025"
D1,B7,,"Not applicable to inference"
EOF
echo ok
````

## Figure 1, deployment row dropped; task list reshaped

Run 2026-12-08 01:20 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && python3 -I - <<'EOF'
import csv
rows=[r for r in csv.DictReader(open('data/figure1_tasks.csv')) if r['mode']=='training']
label={'T1':'Earthquake catalogs','T2':'Weather forecasting','T3':'Flood mapping','T4':'Streamflow prediction','T5':'Sea level mapping'}
with open('data/figure1_tasks.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['task_id','application','discipline','dataset','task_detail']); w.writeheader()
    for r in rows: w.writerow({'task_id':r['task_id'],'application':label[r['task_id']],'discipline':r['discipline'],'dataset':r['dataset'],'task_detail':r['task']})
g=[r for r in csv.DictReader(open('data/figure1_grades.csv')) if r['task_id']!='D1']
with open('data/figure1_grades.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(g[0])); w.writeheader(); w.writerows(g)
print(open('data/figure1_tasks.csv').read()); print(len(g),'grade rows')
p='make_figures.py'
s=open(p).read()
i=s.index('CRIT_SHORT = '); j=s.index('\n\n\ndef disk')
s=s[:i]+'''CRIT_SHORT = {"A1": "Source", "A2": "Units", "A3": "Gaps", "A4": "Format", "B1": "Diversity", "B2": "Balance",
              "B3": "Noise", "B4": "Augment", "B5": "Labels", "B6": "Scale", "B7": "Splits"}'''+s[j:]
i=s.index('def figure1'); j=s.index('def figure2')
new='''def figure1(draft, slide):
    tasks = list(csv.DictReader(open(HERE / "data/figure1_tasks.csv")))
    grades = {(g["task_id"], g["criterion"]): (float(g["readiness_percent"]) if g["readiness_percent"] else None)
              for g in csv.DictReader(open(HERE / "data/figure1_grades.csv"))}
    crit = list(CRIT_NAMES)
    # rows: applications trained on curated datasets; columns: criteria
    w, h, fs = (13.33, 7.5, 18) if slide else (6.5, 3.9, 11)
    x0, dx, rowh, r = (6.2, 1.18, 1.15, 0.38) if slide else (5.2, 1.12, 1.05, 0.36)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.02, 0.06, 0.96, 0.74] if slide else [0, 0, 1, 1])
    xs, x = {}, x0
    for c in crit:
        if c == "B1":
            x += 0.5
        xs[c] = x; x += dx
    ys = [2.45 + k * rowh for k in range(len(tasks))]
    y_end = ys[-1] + rowh / 2
    ax.set_xlim(0, x); ax.set_ylim(y_end + 1.05, -0.35); ax.set_aspect("equal"); ax.axis("off")
    for c in crit:
        ink = TEAL if c.startswith("A") else OCHRE
        ax.text(xs[c], 0.8, c, fontsize=fs - 1, color=ink, fontweight="bold", ha="center", va="center")
        ax.text(xs[c], 1.4, CRIT_SHORT[c], fontsize=fs - 5, color=MUTED, ha="center", va="center")
    ax.text(xs["A1"] - r, 0.0, "Analysis ready", fontsize=fs - 1, color=TEAL, fontweight="bold", va="center")
    ax.text(xs["B1"] - r, 0.0, "Ready for training", fontsize=fs - 1, color=OCHRE, fontweight="bold", va="center")
    for yy, t in zip(ys, tasks):
        ax.text(0.15, yy, t["application"], fontsize=fs, color=INK, va="center")
        for c in crit:
            disk(ax, xs[c], yy, grades[(t["task_id"], c)], TEAL if c.startswith("A") else OCHRE, r)
    ly = y_end + 0.6
    for k, pct in enumerate((0, 25, 50, 75, 100)):
        cx = 0.45 + k * (1.55 if slide else 1.45)
        disk(ax, cx, ly, pct, MUTED, r * 0.7)
        ax.text(cx + 0.38, ly, f"{pct}%", fontsize=fs - 5, color=MUTED, va="center")
    cx = 0.45 + 5 * (1.55 if slide else 1.45)
    disk(ax, cx, ly, None, MUTED, r * 0.7)
    ax.text(cx + 0.38, ly, "not applicable", fontsize=fs - 5, color=MUTED, va="center")
    if slide:
        fig.text(0.02, 0.95, "Training readiness depends on the task", fontsize=26, fontfamily="DejaVu Serif", color=INK, va="top")
        fig.text(0.02, 0.012, "Curated training datasets graded under the task-conditioned readiness rubric. " + LICENSE, fontsize=9, color=MUTED)
    save(fig, "figure1_slide" if slide else "figure1_journal", draft)


'''
s=s[:i]+new+s[j:]
open(p,'w').write(s)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 1, final task list; first-pass grades for T6 to T8; B4 "not addressed" set to 0

Run 2026-12-08 01:22 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && python3 -I - <<'EOF'
import csv
tasks=[
('T1','Earthquakes','Seismology','STEAD','Phase picking'),
('T6','Fiber sensing','Seismology','QuakeFlow DAS','Earthquake detection on fiber-optic cables'),
('T2','Weather','Atmosphere','WeatherBench 2 (ERA5)','Medium-range forecasting'),
('T7','Air quality','Atmospheric chemistry','AQ-Bench','Ozone metrics at stations from site conditions'),
('T3','Floods','Radar remote sensing','Sen1Floods11','Flood mapping'),
('T4','Rivers','Hydrology','Caravan','Streamflow in ungauged basins'),
('T5','Sea level','Oceanography','OceanBench','Sea-surface height from sparse altimetry'),
('T8','Ecology','Biogeography','GeoPlant (GeoLifeCLEF 2024)','Plant species distribution in Europe'),
]
with open('data/figure1_tasks.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['task_id','application','discipline','dataset','task_detail']); w.writerows(tasks)
g=list(csv.DictReader(open('data/figure1_grades.csv')))
for r in g:   # consistency: "not addressed" augmentation is 0, not 25
    if r['criterion']=='B4' and r['readiness_percent']=='25':
        r['readiness_percent']='0'; r['basis']=r['basis'].replace('PROPOSED.','PROPOSED.')+' (0: not addressed)'
new={
'T6':[(75,'Sources named (Ridgecrest, Arcata, Monterey); MIT license on the card'),(50,'Units, sampling interval and channel spacing given; gauge length and interrogator settings partial'),(25,'Card notes missing event attributes; no gap or quality documentation'),(75,'HDF5 in the DAS Seismic Event Format'),(50,'Three arrays; event counts per array for two of three'),(25,'No magnitude or distance distribution on the card'),(0,'No noise examples or noise description'),(0,'Not addressed'),(25,'Card does not say how picks were made'),(75,'Array shape, sampling and channel spacing stated'),(0,'No train, validation or test split')],
'T7':[(75,'Dataset DOI on B2SHARE; TOAR sources; dataset license not stated separately'),(75,'Aggregated 2010-2014 metrics with defined processing'),(75,'Data-capture criteria for valid means; trend bias noted'),(75,'Tables with baseline code'),(100,'5,577 stations, grouped in 50 km clusters'),(75,'Zero-inflated exceedance counts and sparse extremes described'),(50,'Measurement error and drift acknowledged, not quantified'),(None,'Not applicable'),(100,'Ozone metric targets defined'),(75,'Samples against features discussed'),(100,'60/20/20 split by spatial cluster')],
'T8':[(75,'Occurrence sources and rasters documented'),(75,'Satellite, climate and soil rasters harmonized'),(50,'Presence-only sampling bias acknowledged'),(100,'Structured patches and time series with loaders'),(75,'About 89,000 presence-absence surveys across Europe'),(75,'Strong species imbalance reported, 5,016 species'),(50,'Observer and detection bias discussed qualitatively'),(0,'Not addressed'),(75,'Presence-absence surveys separate from presence-only records'),(75,'Image size, resolution and sample counts stated'),(100,'Spatial block hold-out on a 10 km grid')],
}
crit=['A1','A2','A3','A4','B1','B2','B3','B4','B5','B6','B7']
for tid,vals in new.items():
    for c,(v,b) in zip(crit,vals):
        g.append({'task_id':tid,'criterion':c,'readiness_percent':'' if v is None else str(v),'basis':'PROPOSED, read in the dataset documentation 2026-12-07. '+b})
with open('data/figure1_grades.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['task_id','criterion','readiness_percent','basis']); w.writeheader(); w.writerows(g)
print(len(g),'grades')
p='make_figures.py'
s=open(p).read()
a='    w, h, fs = (13.33, 7.5, 18) if slide else (6.5, 3.9, 11)\n    x0, dx, rowh, r = (6.2, 1.32, 1.15, 0.38) if slide else (5.8, 1.12, 1.05, 0.36)'
b='    w, h, fs = (13.33, 7.5, 17) if slide else (6.5, 4.5, 11)\n    x0, dx, rowh, r = (5.4, 1.32, 1.0, 0.36) if slide else (4.6, 1.12, 1.0, 0.35)'
assert s.count(a)==1; s=s.replace(a,b)
s=s.replace('    ax = fig.add_axes([0.02, 0.06, 0.96, 0.74] if slide else [0, 0, 1, 1])','    ax = fig.add_axes([0.02, 0.05, 0.96, 0.80] if slide else [0, 0, 1, 1])')
open(p,'w').write(s)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 1, agreement between first pass and adversarial review (writes review/coder_agreement.json)

Run 2026-12-08 01:59 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && python3 -I - <<'EOF'
import csv,collections,json
a={(g['task_id'],g['criterion']):g['readiness_percent'] for g in csv.DictReader(open('data/figure1_grades.csv'))}
b={(g['task_id'],g['criterion']):g['readiness_percent'] for g in csv.DictReader(open('data/review/figure1_grades_candidate.csv'))}
keys=sorted(a)
num=lambda v: None if v in ('','NA') else int(float(v))
pairs=[(num(a[k]),num(b[k]),k) for k in keys]
both=[(x,y,k) for x,y,k in pairs if x is not None and y is not None]
na_change=[(k,a[k],b[k]) for x,y,k in pairs if (x is None)!=(y is None)]
exact=sum(x==y for x,y,_ in both); within25=sum(abs(x-y)<=25 for x,y,_ in both)
diff=[y-x for x,y,_ in both]
mad=sum(abs(d) for d in diff)/len(diff); bias=sum(diff)/len(diff)
# quadratic weighted kappa on the 5-level scale
levels=[0,25,50,75,100]; n=len(both); idx={v:i for i,v in enumerate(levels)}
O=[[0]*5 for _ in range(5)]
for x,y,_ in both: O[idx[x]][idx[y]]+=1
ra=[sum(O[i]) for i in range(5)]; rb=[sum(O[i][j] for i in range(5)) for j in range(5)]
W=lambda i,j: (i-j)**2/16
num_=sum(W(i,j)*O[i][j] for i in range(5) for j in range(5)); den=sum(W(i,j)*ra[i]*rb[j]/n for i in range(5) for j in range(5))
qwk=1-num_/den
per=collections.defaultdict(list)
for x,y,k in both: per[k[1]].append(y-x)
res={'n_cells':len(keys),'n_both_numeric':n,'na_changes':len(na_change),'exact_agreement':exact,'within_one_step':within25,
     'mean_abs_diff_points':round(mad,1),'mean_signed_diff_points':round(bias,1),'quadratic_weighted_kappa':round(qwk,3),
     'per_criterion_mean_change':{c:round(sum(v)/len(v),1) for c,v in sorted(per.items())},
     'mean_A_change':round(sum(d for x,y,k in both if k[1].startswith('A') for d in [y-x])/sum(1 for x,y,k in both if k[1].startswith('A')),1),
     'mean_B_change':round(sum(d for x,y,k in both if k[1].startswith('B') for d in [y-x])/sum(1 for x,y,k in both if k[1].startswith('B')),1)}
json.dump(res,open('data/review/coder_agreement.json','w'),indent=1)
print(json.dumps(res,indent=1)); print('NA changes:',na_change)
EOF
````

## Figure 1, adoption: first pass archived, reviewed grades become figure1_grades.csv

Run 2026-12-08 01:59 UTC.

````bash
cp data/figure1_grades.csv data/review/figure1_grades_v1_firstpass.csv && python3 -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('data/review/figure1_grades_candidate.csv')))
for r in rows:
    r['basis']=r['basis'].replace('REVIEWED 2026-12-07 (<figure1-adversarial-review run>), awaiting expert sign-off.','REVIEWED 2026-12-07 (<figure1-adversarial-review run>); adopted by M. Denolle 2026-12-07.')
with open('data/figure1_grades.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['task_id','criterion','readiness_percent','basis']); w.writeheader(); w.writerows(rows)
print(len(rows),'rows adopted')
EOF
cmp -s data/figure1_grades.csv data/review/figure1_grades_v1_firstpass.csv && echo SAME || echo "adopted table differs from first pass"
````

## Figure 2, first volume table

Run 2026-12-08 01:33 UTC.

````bash
cat > <repo>/paper/jgrmlc_commentary/figures/data/figure2_volumes.csv <<'EOF'
task_id,application,archive,bytes,volume_label,status,source,read_in_source
T1,Earthquakes,"US seismic archives (EarthScope, NCEDC, SCEDC)",1.3e15,>1.3 PB,lower_bound,"Ni et al. 2025, Seismica, doi:10.26443/seismica.v4i2.1738 (archives.json)",false
T6,Fiber sensing,"Open DAS data, no central archive (PubDAS about 90 TB; OOI cable array tests about 30 TB)",1.2e14,about 120 TB,lower_bound_scattered,"PubDAS page; OOI RAPID pages (runs/archive_offerings_2026-12-07)",true
T2,Weather,ERA5 raw output on ECMWF MARS,1.0e16,about 10 PB,sourced,"ECMWF How to download ERA5 (archives.json)",true
T7,Air quality,not yet sourced,,,not_found,,
T3,Floods,ASF DAAC SAR archive (holds Sentinel-1),2.0e16,>20 PB,lower_bound,"ASF, 2023 (archives.json)",false
T4,Rivers,not yet sourced (USGS NWIS volume not stated),,,not_found,,
T5,Sea level,not yet sourced,,,not_found,,
T8,Ecology,not yet sourced,,,not_found,,
EOF
echo ok
````

## Figure 2, volume ranges with author guidance; first simulation table (also rewrites figure2() in make_figures.py)

Run 2026-12-08 01:41 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && cat > data/figure2_volumes.csv <<'EOF'
task_id,application,archive,bytes_low,bytes_high,volume_label,status,source,read_in_source
T1,Earthquakes,"US seismic archives (EarthScope, NCEDC, SCEDC)",1.3e15,,>1.3 PB,lower_bound,"Ni et al. 2025, Seismica, doi:10.26443/seismica.v4i2.1738 (archives.json)",false
T6,Fiber sensing,"DAS recorded by the research community, mostly not public",1.0e15,1.0e16,1 to 10 PB,estimate,"Author estimate (M. Denolle), 2026-12-07; open DAS alone is about 120 TB (PubDAS, OOI); being checked by <figure2-volumes-and-simulations run>",false
T2,Weather,ERA5 raw output on ECMWF MARS,1.0e16,,about 10 PB,sourced,"ECMWF How to download ERA5 (archives.json)",true
T7,Air quality,not yet sourced,,,,not_found,"being sourced by <figure2-archive-volumes run>",
T3,Floods,ASF DAAC SAR archive (holds Sentinel-1),2.0e16,,>20 PB,lower_bound,"ASF, 2023 (archives.json)",false
T4,Rivers,"River and surface-water archives (gauges and satellite)",1.0e16,2.0e16,10 to 20 PB,estimate,"Author guidance: similar to the flood archives; being sourced by <figure2-volumes-and-simulations run>",false
T5,Sea level,"NOAA and European altimetry and tide-gauge archives",,,,not_found,"being sourced by <figure2-volumes-and-simulations run>",
T8,Ecology,"Agriculture, vegetation and forestry archives (USDA, Landsat, Sentinel-2, GEDI, ESA CCI)",,,,not_found,"being sourced by <figure2-volumes-and-simulations run>",
EOF
cat > data/figure2_simulations.csv <<'EOF'
name,label,bytes_low,bytes_high,public,curated,readiness_percent,source
The Well,Physics benchmarks (The Well),1.5e13,,yes,yes,,"simulation_corpora.json; readiness being graded by <figure2-volumes-and-simulations run>"
PDEBench,PDE benchmarks (PDEBench),3.9e12,,yes,yes,,"simulation_corpora.json; being graded"
ClimSim,Climate emulation (ClimSim),4.12e13,,yes,yes,,"simulation_corpora.json; being graded"
OpenFWI,Seismic imaging (OpenFWI),2.1e12,,yes,yes,,"simulation_corpora.json; being graded"
CyberShake,Earthquake simulations (CyberShake),2.5e15,,no,no,,"2.5 PB managed during Study 22.12; 75 TB archived (simulation_corpora.json)"
CMIP6,Climate projections (CMIP6),1.6e16,,yes,no,,"ESGF, >16 PB distinct (archives.json)"
EOF
python3 -I - <<'EOF'
p='make_figures.py'
s=open(p).read()
i=s.index('def figure2(draft, slide):'); j=s.index('def teaser(draft):')
new='''VIOLET = "#6A4CE2"      # simulations; passes all-pairs CVD and contrast checks with TEAL and OCHRE on PAPER


def figure2(draft, slide):
    import math
    tasks = list(csv.DictReader(open(HERE / "data/figure1_tasks.csv")))
    grades = {(g["task_id"], g["criterion"]): (float(g["readiness_percent"]) if g["readiness_percent"] else None)
              for g in csv.DictReader(open(HERE / "data/figure1_grades.csv"))}
    vols = {v["task_id"]: v for v in csv.DictReader(open(HERE / "data/figure2_volumes.csv"))}
    sims = list(csv.DictReader(open(HERE / "data/figure2_simulations.csv")))
    fs = 26 if slide else 15
    w, h = (13.33, 7.5) if slide else (7.0, 6.4)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.0, 0.0, 1.0, 0.86] if slide else [0.0, 0.0, 1.0, 1.0])
    lx = lambda b: math.log10(float(b)) - 12          # 0 = 1 TB ... 5 = 100 PB
    gx = -1.0                                          # column for fields whose volume is not sourced yet
    ax.set_xlim(gx - 2.3, 5.25); ax.set_ylim(-1.25, 4.7); ax.set_aspect("equal"); ax.axis("off")
    for k in range(5):
        ax.plot([0, 5], [k, k], color=GRID, lw=0.8, zorder=1)
        ax.text(-0.15, k, f"{25 * k}%", ha="right", va="center", fontsize=fs - 6, color=MUTED)
    for k, lab in enumerate(("1 TB", "10 TB", "100 TB", "1 PB", "10 PB", "100 PB")):
        ax.plot([k, k], [0, 4], color=GRID, lw=0.8, zorder=1)
        ax.text(k, -0.22, lab, ha="center", va="top", fontsize=fs - 6, color=MUTED)
    ax.text(2.5, -0.78, "Archive volume", ha="center", va="top", fontsize=fs - 2, color=TEAL, fontweight="bold")
    ax.text(0.0, 4.42, "Training readiness", ha="left", va="center", fontsize=fs - 2, color=OCHRE, fontweight="bold")
    ax.text(gx - 0.5, 4.42, "volume\\nnot sourced", ha="center", va="center", fontsize=fs - 8, color=MUTED, linespacing=1.0)
    ax.plot([gx + 0.3, gx + 0.3], [0, 4], color=GRID, lw=1.0, ls=(0, (2, 3)))
    r = 0.17
    placed, gutter, pts = [], [], []
    for t in tasks:
        score = training_score(grades, t["task_id"])
        v = vols.get(t["task_id"], {})
        y = score / 25 if score is not None else 0
        if v.get("bytes_low"):
            x0 = lx(v["bytes_low"]); x1 = lx(v["bytes_high"]) if v.get("bytes_high") else None
            pts.append(((x0 + x1) / 2 if x1 else x0, y, score, v, t, x0, x1, OCHRE))
        else:
            gutter.append((y, score, t))
    for sm in sims:
        if not sm["readiness_percent"]:
            continue                                   # drawn once graded
        x0 = lx(sm["bytes_low"]); x1 = lx(sm["bytes_high"]) if sm.get("bytes_high") else None
        pts.append(((x0 + x1) / 2 if x1 else x0, float(sm["readiness_percent"]) / 25, float(sm["readiness_percent"]),
                    {"status": "sim" if sm["public"] == "yes" else "sim_unreleased"}, {"application": sm["label"]}, x0, x1, VIOLET))
    def label(x, y, text, color):
        above = (x, y + r + 0.07)
        clash = any(abs(above[0] - px) < 1.35 and abs(above[1] - py) < 0.36 for px, py in placed)
        tx, ty, va = (x, y - r - 0.07, "top") if clash else (above[0], above[1], "bottom")
        placed.append((tx, ty))
        ax.text(tx, ty, text, ha="center", va=va, fontsize=fs - 5, color=color)
    for x, y, score, v, t, x0, x1, col in sorted(pts, key=lambda p: -p[1]):
        if x1:
            ax.plot([x0, x1], [y, y], color=TEAL, lw=5, alpha=0.35, solid_capstyle="round", zorder=2)
        disk(ax, x, y, score, col, r)
        if v["status"] == "sim_unreleased":
            ax.add_patch(Circle((x, y), r + 0.05, facecolor="none", edgecolor=col, lw=1.2, ls=(0, (2, 2)), zorder=5))
        if v["status"].startswith("lower_bound"):
            ax.annotate("", xy=(x + 0.45, y), xytext=(x + r + 0.02, y), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
        label(x, y, t["application"], INK if col == OCHRE else col)
    last = None
    for y, score, t in sorted(gutter, key=lambda g: -g[0]):
        if last is not None and last - y < 0.45:
            y = last - 0.45
        last = y
        disk(ax, gx, y, score, MUTED, r * 0.85)
        ax.text(gx - 0.25, y, t["application"], ha="right", va="center", fontsize=fs - 6, color=MUTED)
    # legend row: observations, simulations, estimate range, lower bound
    ly = -1.12
    items = ((OCHRE, "observations"), (VIOLET, "simulations"))
    for k, (col, lab) in enumerate(items):
        disk(ax, -2.6 + k * 2.6, ly, 75, col, r * 0.7)
        ax.text(-2.35 + k * 2.6, ly, lab, va="center", fontsize=fs - 7, color=MUTED)
    ax.plot([2.55, 3.05], [ly, ly], color=TEAL, lw=5, alpha=0.35, solid_capstyle="round")
    ax.text(3.15, ly, "estimated range", va="center", fontsize=fs - 7, color=MUTED)
    if slide:
        fig.text(0.02, 0.97, "Where the data are, and how ready they are for training", fontsize=30, fontfamily="DejaVu Serif",
                 color=INK, va="top")
        fig.text(0.02, 0.012, "Disk = mean readiness over training criteria B1-B3, B5-B7. " + LICENSE, fontsize=10, color=MUTED)
    save(fig, "figure2_slide" if slide else "figure2_journal", draft)


'''
s=s[:i]+new+s[j:]
open(p,'w').write(s)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 2, air quality and sea level from the figure2-archive-volumes run

Run 2026-12-08 01:44 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && python3 -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('data/figure2_volumes.csv')))
for r in rows:
    if r['task_id']=='T7':
        r.update(archive='TOAR database (TOAR-II), research-grade ozone and air-quality time series',bytes_low='1.0e13',bytes_high='',volume_label='close to 10 TB',status='lower_bound',
                 source='TOAR Data FAQ v2.0.0, Forschungszentrum Juelich, read 2026-12-07 (<figure2-archive-volumes run>); excludes OpenAQ, EPA AQS, EEA',read_in_source='true')
    if r['task_id']=='T5':
        r.update(archive='SWOT science data products (NASA PO.DAAC and CNES), through July 2024',bytes_low='6.0e15',bytes_high='',volume_label='>6 PB',status='lower_bound',
                 source='NASA Earthdata news, 14 Aug 2024, read from a Wayback copy (<figure2-archive-volumes run>); NOAA and European archives being sourced by <figure2-volumes-and-simulations run>',read_in_source='true')
with open('data/figure2_volumes.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 2, ecology, fiber sensing, rivers and sea level from the figure2-volumes-and-simulations run; simulation grades

Run 2026-12-08 03:40 UTC.

````bash
python3 -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('data/figure2_volumes.csv')))
upd={
 'T8':dict(archive='Vegetation, agriculture and forestry imagery: NAIP (16 PB), Landsat (about 16 PB), Sentinel-2 (50.89 PB)',bytes_low='1.6e16',bytes_high='8.3e16',volume_label='16 to 83 PB',status='estimate',
           source='USDA NAIP NGAC slides 2024; USGS Landsat page; ESA LPS25 talk 2025-06-25; high end is an undeduplicated sum (<figure2-volumes-and-simulations run>)',read_in_source='true',label_pos='above'),
 'T6':dict(archive='DAS recorded in named research experiments, mostly not public',bytes_low='2.0e15',bytes_high='1.0e16',volume_label='2 to 10 PB',status='estimate',
           source='Sum of sourced experiment volumes 2.0-2.3 PB (<figure2-volumes-and-simulations run>); upper end is the author estimate, untested',read_in_source='true'),
 'T4':dict(archive='River and surface-water archives; only SWOT reaches PB scale',bytes_low='1.0e15',bytes_high='2.0e16',volume_label='1 to 20 PB',status='estimate',
           source='SWOT >6 PB through July 2024 incl. ocean (NASA); dedicated river archives at GB scale; upper end extrapolated (<figure2-volumes-and-simulations run>)',read_in_source='true'),
 'T5':dict(archive='Sea-level altimetry at EUMETSAT (Sentinel-6 802 TB, Sentinel-3 4.3 PB); NOAA total not stated',bytes_low='8.0e14',bytes_high='5.1e15',volume_label='0.8 to 5.1 PB',status='estimate',
           source='EUMETSAT 2024 holdings (<figure2-volumes-and-simulations run>)',read_in_source='true'),
}
for r in rows:
    if r['task_id'] in upd: r.update(upd[r['task_id']])
with open('data/figure2_volumes.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
sims=[
 dict(name='The Well',label='The Well',bytes_low='1.5e13',bytes_high='',public='yes',curated='yes',readiness_percent='62.5',source='15 TB; B1 75 B2 50 B3 50 B5 75 B6 75 B7 50 (<figure2-volumes-and-simulations run>)',label_pos='above'),
 dict(name='PDEBench',label='PDEBench',bytes_low='3.9e12',bytes_high='',public='yes',curated='yes',readiness_percent='54.2',source='3.9 TB; B1 75 B2 50 B3 25 B5 75 B6 75 B7 25',label_pos='below'),
 dict(name='ClimSim',label='ClimSim',bytes_low='4.12e13',bytes_high='',public='yes',curated='yes',readiness_percent='58.3',source='41.2 TB; B1 50 B2 50 B3 50 B5 75 B6 75 B7 50',label_pos='right'),
 dict(name='OpenFWI',label='OpenFWI',bytes_low='2.1e12',bytes_high='',public='yes',curated='yes',readiness_percent='54.2',source='2.1 TB; B1 50 B2 50 B3 25 B5 75 B6 75 B7 50',label_pos='left'),
 dict(name='Simulation archives',label='Simulation archives, if curated',bytes_low='1.6e16',bytes_high='1.0e18',public='no',curated='no',readiness_percent='57.3',
      source='Public about 19 PB (CMIP6, E3SM, JHTDB, CyberShake, Syngine); non-public about 0.8 EB (ECMWF, NCAR). Readiness = mean of the four graded physics benchmarks, a proxy for what curation could reach (<figure2-volumes-and-simulations run>)',label_pos='above'),
 dict(name='UCSD Simulation Data Lake',label='Earthquake rupture scenarios (UCSD)',bytes_low='1.3e12',bytes_high='',public='yes',curated='partly',readiness_percent='',source='Simulation Data Lake, e.g. doi:10.82554/sdl-266.264; being graded (<physics-benchmark-alternatives run>)',label_pos='above'),
]
with open('data/figure2_simulations.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(sims[0])); w.writeheader(); w.writerows(sims)
p='make_figures.py'
s=open(p).read()
reps=[
('    ax.set_xlim(gx - 2.3, 5.25); ax.set_ylim(-1.0, 4.65); ax.set_aspect("equal"); ax.axis("off")',
 '    ax.set_xlim(gx - 2.3, 6.3); ax.set_ylim(-1.0, 4.65); ax.set_aspect("equal"); ax.axis("off")'),
('    for k in range(5):\n        ax.plot([0, 5], [k, k], color=GRID, lw=0.8, zorder=1)',
 '    for k in range(5):\n        ax.plot([0, 6], [k, k], color=GRID, lw=0.8, zorder=1)'),
('    for k, lab in enumerate(("1 TB", "10 TB", "100 TB", "1 PB", "10 PB", "100 PB")):',
 '    for k, lab in enumerate(("1 TB", "10 TB", "100 TB", "1 PB", "10 PB", "100 PB", "1 EB")):'),
('    ax.text(2.5, -0.78, "Archive volume"','    ax.text(3.0, -0.78, "Archive volume"'),
('        if x1:\n            ax.plot([x0, x1], [y, y], color=TEAL, lw=5, alpha=0.35, solid_capstyle="round", zorder=2)',
 '        if x1:\n            ax.plot([x0, x1], [y, y], color=TEAL if col == OCHRE else col, lw=5, alpha=0.35, solid_capstyle="round", zorder=2)'),
]
for a,b in reps:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 2, simulation table rebuilt from the physics-benchmark-alternatives screen; "if curated" proxy computed

Run 2026-12-08 04:00 UTC.

````bash
python3 -I - <<'EOF'
import json,csv
d=json.load(open('runs/figure2_simulations_2026-12-07/physics_benchmarks.json'))
T=['B1','B2','B3','B5','B6','B7']
def score(r):
    g={x['criterion'].split()[0]:x['percent'] for x in r['grades']}
    v=[float(g[c]) for c in T if g.get(c) not in (None,'NA')]
    return sum(v)/len(v)
ml=[(r['name'],score(r)) for r in d if r.get('keep') and r['curated_for_ml']=='yes']
prev={'The Well':62.5,'PDEBench':54.2,'ClimSim':58.3,'OpenFWI':54.2}
allml=[s for _,s in ml]+list(prev.values())
proxy=round(sum(allml)/len(allml),1)
print('curated-for-ML benchmarks:',len(allml),'mean training score',proxy)
def find(k): return next(r for r in d if k in r['name'])
pick=[('The Well','The Well',1.5e13,'yes','yes',62.5,'15 TB; graded in <figure2-volumes-and-simulations run>','above'),
      ('ClimSim','ClimSim',4.12e13,'yes','yes',58.3,'41.2 TB; graded in <figure2-volumes-and-simulations run>','right'),
      ('OpenFWI','OpenFWI',2.1e12,'yes','yes',54.2,'2.1 TB; graded in <figure2-volumes-and-simulations run>','below')]
for key,label,pos in [('HEMEW','HEMEW-3D','left'),('Geo-INQUIRE','Rupture scenarios (Simulation Data Lake)','below'),
                      ('CyberShake','CyberShake','below'),('Johns Hopkins','Turbulence (JHTDB)','above'),('FireBench','FireBench','right')]:
    r=find(key); pick.append((r['name'][:60],label,r['bytes'],r['public'],r['curated_for_ml'],round(score(r),1),
                              (r['stated'][:160]+' | '+r['source_url']).replace('\n',' '),pos))
rows=[dict(name=n,label=l,bytes_low=f'{b:.4g}',bytes_high='',public=p,curated=c,readiness_percent=str(s),source=src,label_pos=lp,bytes_point='')
      for n,l,b,p,c,s,src,lp in pick]
# lower bound for the SDL record (one experiment of a larger collection)
for r in rows:
    if r['label'].startswith('Rupture'): r['source']+=' | one experiment; the collection is larger'
rows.append(dict(name='Simulation archives',label='Simulation archives, if curated',bytes_low='1.6e16',bytes_high='1.0e18',public='no',curated='no',
                 readiness_percent=str(proxy),source=f'Public about 19 PB (CMIP6, E3SM, JHTDB, CyberShake, Syngine); non-public about 0.8 EB (ECMWF, NCAR) (<figure2-volumes-and-simulations run>). Readiness = mean training score of {len(allml)} curated physics and climate benchmarks (<physics-benchmark-alternatives run>, <figure2-volumes-and-simulations run>)',
                 label_pos='above',bytes_point='3.0e17'))
p='paper/jgrmlc_commentary/figures/data/figure2_simulations.csv'
with open(p,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(r['label'],r['bytes_low'],r['readiness_percent'],r['curated'])
EOF
pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````

## Figure 2, two simulation rows dropped (JHTDB, FireBench); label edits

Run 2026-12-08 04:01 UTC.

````bash
cd <repo>/paper/jgrmlc_commentary/figures && python3 -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('data/figure2_simulations.csv')))
keep=[]
for r in rows:
    if r['label'] in ('Turbulence (JHTDB)','FireBench'): continue
    if r['label'].startswith('Rupture'): r['label'],r['label_pos']='Rupture scenarios (SDL)','above'
    if r['label']=='CyberShake': r['label_pos']='right'
    keep.append(r)
with open('data/figure2_simulations.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(keep)
print([r['label'] for r in keep])
p='make_figures.py'
s=open(p).read()
a='                    {"status": "sim" if sm["public"] == "yes" else "sim_unreleased"}, {"application": sm["label"]}, x0, x1, VIOLET,'
b='                    {"status": "sim_unreleased" if sm["name"] == "Simulation archives" else "sim"}, {"application": sm["label"]}, x0, x1, VIOLET,'
assert s.count(a)==1; s=s.replace(a,b)
i=s.index('    if slide:     # stacked legend in the empty lower-left of the plot'); j=s.index('    else:         # legend in the band above the plot')
s=s[:i]+s[j:].replace('    else:         # legend in the band above the plot\n','    if True:      # legend in the band above the plot, both versions\n',1)
open(p,'w').write(s)
EOF
cd <repo> && pixi run -e report commentary-figures-check 2>&1 | tail -1 && pixi run -e report commentary-figures >/dev/null 2>&1; echo rebuilt
````
