# Prompt: Satellite archives example data

Sent to one Claude Code subagent (general-purpose, background). Started 2026-12-07T21:01:44.670Z, finished 2026-12-07T21:12:45.624Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Today is 2026-12-07. Research task, read-only on the web; write one output file. Do not create accounts, request API keys, or submit forms.

Goal: record what national and major satellite / remote-sensing Earth data archives THEMSELVES provide as example, sample, tutorial, ML-ready / AI-ready, labeled, or cloud-native (analysis-ready) data, as of today. The question is "what does the archive hand a would-be ML user as an example or ready-made dataset", not what academics built from the archive.

Archives to cover (check each one's own site, data services, docs, tutorials, GitHub org, and announcements from 2024-2026):
- NASA Earthdata / EOSDIS and its DAACs: any NASA "AI-ready" data initiative or guidance, NASA IMPACT, the Prithvi foundation models and HLS (Harmonized Landsat Sentinel) training data, Earthdata Cloud (AWS) and cloud-optimized formats, ML training data catalogs (e.g., Radiant MLHub / Source Cooperative successors if NASA links them), Earthdata tutorials/cookbooks.
- ASF DAAC (SAR): OPERA products, HyP3, any ML-ready SAR sets, NISAR status and sample products.
- USGS EROS / Landsat: Landsat Collection 2 on AWS, any ML-ready or labeled datasets.
- ESA / Copernicus Data Space Ecosystem: sample data, Phi-lab / AI4EO, Major TOM (ESA-led), any official ML-ready products, Copernicus on cloud.
- NOAA satellite (NESDIS) only insofar as GOES/JPSS ML-ready examples exist.

Already recorded in our repo (do not re-research sizes; just note if the archive itself hosts or promotes them): Hephaestus, Major TOM Core-S1RTC / S2L2A / S2L1C, Sen1Floods11, BigEarthNet v2.0, SEN12MS, SSL4EO-S12, SatlasPretrain, Prithvi-EO-2.0 pretraining, Sentinel-2 L2A COGs on AWS. Repo archive volumes: NASA EOSDIS / Earth science 225.7 PB deduplicated; ASF SAR >20 PB (2023); Copernicus Sentinel 91 PB.

Rules:
- Fetch the actual page (WebFetch) for every row; quote the sentence that supports it verbatim. If you only saw a search snippet, mark read_in_source=false.
- State who provides it: the archive itself, or a third party hosted/linked by the archive.
- Give sizes, sample counts, labels and formats only when stated; never estimate.
- Note when something is announced/planned versus available now.
- Note absences you checked for.

Write a JSON file to <scratch>/archives_satellite_2026-12-07.json: {"retrieved":"2026-12-07","scope":"satellite","rows":[{"archive","offering","kind" (one of: ml_ready_labeled, sample_or_tutorial, analysis_ready_cloud_copy, ai_ready_program_or_label, model_or_pretrained, api_or_service, none_found),"data_described","size_stated","labels","format","access","provider" (archive|third_party_hosted|third_party_linked),"available_or_planned","date_on_page","source_url","quote","read_in_source"}],"absences":[...],"notes":"..."}

Final reply (under 400 words): a table of the most notable offerings per archive, the absences, and anything that changed since 2025. Plain prose, no em-dashes.
````
