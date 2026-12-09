# Prompt: Research geoscience raw archive sizes

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T11:47:30.207Z, finished 2026-10-30T11:56:16.072Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Goal: a sourced table of the current total holdings (bytes) of the major raw geoscience data archives, for a grant proposal that compares archive volume with the volume of data packaged as AI/ML-ready. Today is 2026-10-30. Accuracy and sourcing matter more than coverage.

Archives to cover (add others only if clearly major):
- NASA Earth Science Data Systems / EOSDIS (Earthdata Cloud) total archive; and the SAR-specific part (ASF DAAC holdings, NISAR expected daily/annual volume).
- EarthScope Consortium archives: seismological (former IRIS DMC / SAGE) and geodetic (former UNAVCO / GAGE), total and per part if given.
- USGS: water data (NWIS / Water Data for the Nation), ScienceBase, and Landsat archive (EROS).
- NCAR / NSF NCAR: Research Data Archive (RDA, now GDEX if renamed) and the campaign/HPSS archive if stated.
- NOAA NCEI total archive.
- ECMWF: MARS archive total and ERA5 size.
- ESA / Copernicus: Sentinel data archive (Copernicus Data Space Ecosystem) total.
- Optional if quick: OOI ocean observatories, Copernicus Climate Data Store, CMIP6 total (ESGF).

For each row return: archive, what is counted (total holdings vs a subset vs projected), value and unit as stated, the as-of date of the figure, the exact source URL, the publisher (agency page, annual report, paper), and a verbatim supporting quote of at most 15 words. Prefer primary sources (agency pages, annual reports, data management plans, peer-reviewed papers) dated 2023 to 2026. When sources disagree, give both with dates. Clearly flag projections (for example "expected to reach") versus current holdings. Do not estimate or interpolate a number yourself; if you cannot find a sourced figure, say "not found" and list what you searched.

Use web search and fetch. Do not create any accounts or sign in anywhere. Return the table as a JSON array (fields: archive, scope, value, unit, as_of, projection (true/false), source_url, publisher, quote, notes) followed by a short note on which figures are weakest. Keep the final report under 900 words plus the JSON.
````
