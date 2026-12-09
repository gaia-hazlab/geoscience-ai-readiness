# Prompt: Solid-earth archives example data

Sent to one Claude Code subagent (general-purpose, background). Started 2026-12-07T21:01:44.656Z, finished 2026-12-07T21:14:52.888Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Today is 2026-12-07. Research task, read-only on the web; write one output file. Do not create accounts, request API keys, or submit forms.

Goal: record what national and major solid-earth data archives THEMSELVES provide as example, sample, tutorial, ML-ready / AI-ready, labeled, or cloud-native (analysis-ready) data, as of today. The question is "what does the archive hand a would-be ML user as an example or ready-made dataset", not what academics built from the archive.

Archives to cover (check each one's own site, data services, docs, tutorials, GitHub org, and news/announcements from 2024-2026):
- EarthScope Consortium (seismic, formerly IRIS DMC; and geodetic, formerly UNAVCO/GAGE). Include its cloud migration (e.g., data on AWS/S3, miniSEED/ASDF/TileDB/zarr), any ML-ready datasets, short courses, notebooks, SeisBench-style examples it hosts, DAS data it accepts.
- NCEDC (Berkeley) and SCEDC (Caltech), including SCEDC's AWS Open Data bucket and its tutorials/PhaseNet examples.
- USGS earthquake hazards: ComCat and any ML-ready products; USGS ScienceBase ML datasets for solid earth.
- European: EIDA / ORFEUS, GEOFON (GFZ), EPOS data portal. Japan: NIED (Hi-net etc.). Any ML-ready or labeled datasets they publish.
- DAS: any archive offering DAS data or examples (e.g., EarthScope DAS repository, PubDAS, FORGE/GDR DAS, OOI RCA DAS).

Already recorded in our repo (do not re-research their sizes; just note if the archive itself hosts or promotes them): STEAD, INSTANCE, ETHZ, PNW-ML ComCat, CEED, SCEDC (SeisBench), CREW, MLAAPDE, QuakeFlow DAS, DeepSubDAS, Stanford DAS earthquake detection, DAS fin whale labeled; and "EarthScope, NCEDC and SCEDC read in cloud by Ni et al. 2025".

Rules:
- Fetch the actual page (WebFetch) for every row; quote the sentence that supports it verbatim. If you only saw a search snippet, mark read_in_source=false.
- State who provides it: the archive itself, or a third party hosted/linked by the archive.
- Give sizes, sample counts, labels and formats only when stated; never estimate.
- Note when something is announced/planned versus available now.
- Note absences you checked for (e.g., "no ML-ready dataset found on NCEDC site after checking X and Y pages").

Write a JSON file to <scratch>/archives_solid_earth_2026-12-07.json: {"retrieved":"2026-12-07","scope":"solid earth","rows":[{"archive","offering","kind" (one of: ml_ready_labeled, sample_or_tutorial, analysis_ready_cloud_copy, ai_ready_program_or_label, model_or_pretrained, api_or_service, none_found),"data_described","size_stated","labels","format","access","provider" (archive|third_party_hosted|third_party_linked),"available_or_planned","date_on_page","source_url","quote","read_in_source"}],"absences":[...],"notes":"..."}

Final reply (under 400 words): a table of the most notable offerings per archive, the absences, and anything that changed since 2025. Plain prose, no em-dashes.
````
