# Quoted from the session record of 6 November 2026 (main Claude Code session, Claude Opus 5.5), where it was written to
# <scratch>/apply_data_edits.py and run from the repository root. The values were read by that session from the source pages
# (through a page summary unless noted); no subagent was used.
"""One-off edits of the archive tables and profile, 2026-11-06. Run from the repository root."""
import json

D = 'docs/archive_readiness_2026-10-30/'


def dump(obj, path):
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write('\n')


a = json.load(open(D + 'archives.json'))
new = [
    {"archive": "US seismic archives combined (EarthScope, NCEDC, SCEDC), as processed by Ni et al. 2025", "discipline": "seismology", "bytes": 1.3e15,
     "stated": ">1.3 PB continuous data, 47,354 stations, 2002-01-01 to 2025-03-31", "as_of": "2025-03", "projection": False,
     "source_url": "https://doi.org/10.26443/seismica.v4i2.1738", "quote": "for a total of more than 1.3 PB", "checked_in_text": False, "retrieved": "2026-11-06",
     "weak": "data used in one study, so a lower bound on holdings; no per-archive split; Marine Denolle is a co-author; quote read through a page summary of arXiv 2505.18874v1 (the Seismica abstract figure is row dim-15)"},
    {"archive": "NCEDC holdings", "discipline": "seismology", "bytes": 184e12, "stated": ">184 TB, 29 networks, 2,640 stations", "as_of": "2024-02", "projection": False,
     "source_url": "https://ncedc.org/blog", "quote": "NCEDC data holdings currently consist of more than 184 TB of data encompassing 29 networks and 2,640 stations.",
     "checked_in_text": False, "retrieved": "2026-11-06"},
    {"archive": "SCEDC open data set on AWS", "discipline": "seismology", "bytes": 100e12, "stated": "100+ TB continuous waveforms", "as_of": "2020-04", "projection": False,
     "source_url": "https://seismosoc.secure-platform.com/a/solicitations/9/sessiongallery/191/application/5424",
     "quote": "The SCEDC open data set contains 100+ TBs of continuous ground motion velocity and acceleration seismic waveforms",
     "checked_in_text": False, "retrieved": "2026-11-06", "weak": "2020 conference abstract"},
    {"archive": "ERA5 total as stated by the ARCO-ERA5 project", "discipline": "weather_climate", "bytes": 5e15, "stated": "about 5 PB", "as_of": "undated README, read 2026-11-06",
     "projection": False, "source_url": "https://github.com/google-research/arco-era5", "quote": "The total ERA5 dataset is about 5 petabytes in size.",
     "checked_in_text": False, "retrieved": "2026-11-06", "weak": "disagrees with the ECMWF figure of about 10 PB; both kept"},
]
have = {x['archive'] for x in a['archives']}
a['archives'] += [n for n in new if n['archive'] not in have]
note = (" Rows with 'retrieved': '2026-11-06' were added that day from page summaries (checked_in_text false). The 91 PB Copernicus figure covers all "
        "Sentinel missions; no per-mission volume was found in readable sources (the CDSE 2024 and 2025 and Sentinel Data Access 2023 report PDFs exceeded the fetch limit and were not read).")
if note not in a['method']:
    a['method'] += note
dump(a, D + 'archives.json')

b = json.load(open(D + 'benchmarks.json'))
b['datasets'] = [d for d in b['datasets'] if not d['name'].startswith('ARCO')]
if not any(d['name'] == 'Major TOM Core-S2L1C' for d in b['datasets']):
    b['datasets'].append({"name": "Major TOM Core-S2L1C", "discipline": "optical", "derived_from": "Sentinel-2 L1C", "bytes": 23e12, "stated": "about 23 TB",
                          "samples": None, "year": 2024, "host": "Hugging Face", "source_url": "https://huggingface.co/Major-TOM"})
note = (" Edit of 2026-11-06: ARCO-ERA5 moved to analysis_ready_copies.json because it is a reformatted copy of the record, not a curated benchmark; "
        "Major TOM L1C added as its own row. CEED and SCEDC (SeisBench) both draw on SCEDC, so byte totals are not distinct-data totals.")
if note not in b['method']:
    b['method'] += note
dump(b, D + 'benchmarks.json')

c = {"retrieved": "2026-11-06",
     "method": ("Copies of an archive that a compute job can read as a whole, kept apart from curated ML benchmarks. For data mining and pretraining the archive is the "
                "intended population, so this table asks how much of that population is reachable. Values as stated on the source page, read through a page summary on "
                "2026-11-06 unless noted; computed marks sums. Regridded stores can exceed the raw archive in bytes, so a byte ratio is not a coverage fraction. "
                "Not searched: GNSS, OOI, DAS, hydrology, InSAR, Sentinel-1."),
     "rows": [
         {"discipline": "Reanalysis: ERA5", "name": "ARCO-ERA5, 0.25 degree pressure and surface levels", "form": "analysis ready, regridded Zarr",
          "source_archive": "ECMWF ERA5 (raw, on MARS)", "bytes": 2.05e15, "stated": "2.05 PB", "as_of": "read 2026-11-06", "computed": False,
          "source_url": "https://github.com/google-research/arco-era5", "quote": "Size: 2.05 PB"},
         {"discipline": "Reanalysis: ERA5", "name": "ARCO-ERA5, 0.25 degree model levels", "form": "analysis ready, regridded Zarr",
          "source_archive": "ECMWF ERA5 (raw, on MARS)", "bytes": 5.88e15, "stated": "5.88 PB", "as_of": "read 2026-11-06", "computed": False,
          "source_url": "https://github.com/google-research/arco-era5", "quote": "Size: 5.88 PB"},
         {"discipline": "Reanalysis: ERA5", "name": "ARCO-ERA5, four native-grid stores", "form": "cloud optimized Zarr, native grid",
          "source_archive": "ECMWF ERA5 (raw, on MARS)", "bytes": 2.42e12 + 60.9e12 + 664e12 + 1.54e15, "stated": "2.42 TB + 60.9 TB + 664 TB + 1.54 PB", "as_of": "read 2026-11-06",
          "computed": True, "source_url": "https://github.com/google-research/arco-era5", "quote": "Size: 1.54 PB"},
         {"discipline": "Climate projections: CMIP6", "name": "Pangeo CMIP6 on Google Cloud, AWS mirror", "form": "analysis ready Zarr, subset of the archive",
          "source_archive": "CMIP6 on ESGF, distinct", "bytes": 1e15, "stated": "> 1 PB and counting", "as_of": "2022-05", "computed": False,
          "source_url": "https://speakerdeck.com/jbusecke/going-both-far-and-fast-as-a-community-climate-science-with-pangeo", "quote": "> 1 PB and counting",
          "weak": "2022 slide against a 2025 denominator; lower bound"},
         {"discipline": "Seismology", "name": "EarthScope, NCEDC and SCEDC read in cloud by Ni et al. 2025",
          "form": "native miniSEED on S3, not analysis ready; EarthScope access for credentialed users",
          "source_archive": "US seismic archives combined (EarthScope, NCEDC, SCEDC), as processed by Ni et al. 2025", "bytes": 1.3e15, "stated": ">1.3 PB", "as_of": "2025-03", "computed": False,
          "source_url": "https://doi.org/10.26443/seismica.v4i2.1738", "quote": "for a total of more than 1.3 PB",
          "weak": "numerator equals the denominator by construction; shows reachable for inference, not training; Marine Denolle is a co-author"},
         {"discipline": "Optical: Sentinel-2", "name": "Sentinel-2 L2A Cloud-Optimized GeoTIFFs on AWS", "form": "cloud optimized GeoTIFF", "source_archive": None, "bytes": None,
          "stated": "size not found", "as_of": "read 2026-11-06", "computed": False, "source_url": "https://registry.opendata.aws/sentinel-2-l2a-cogs/", "quote": None},
     ]}
dump(c, D + 'analysis_ready_copies.json')

path = 'docs/complexity_2026-10-30/readiness_profile.json'
p = json.load(open(path))
ren = {"pair:Seismology": "pair:Seismology: EarthScope, NCEDC, SCEDC", "pair:SAR: Sentinel-1": "pair:SAR: all ASF holdings"}
for r in p['rows']:
    for v in r.values():
        if isinstance(v, dict):
            v['evidence'] = [ren.get(e, e) for e in v['evidence']]
row = lambda name: next(r for r in p['rows'] if r['discipline'].startswith(name))
row('Seismology')['ml_ready']['note'] = 'upper bound; byte overlap between benchmarks; denominator is data used in one study'
row('Radar')['ml_ready']['note'] = 'denominator is all ASF SAR holdings from a secondary source, not Sentinel-1 alone'
row('Weather')['ml_ready']['note'] = 'curated ERA5 benchmark size not stated; whole-record copies are reported separately'
dump(p, path)
print('data edits applied')
