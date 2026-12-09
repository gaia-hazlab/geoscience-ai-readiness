# Prompt: Weather/climate/ocean archives data

Sent to one Claude Code subagent (general-purpose, background). Started 2026-12-07T21:01:44.682Z, finished 2026-12-07T21:13:12.654Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Today is 2026-12-07. Research task, read-only on the web; write one output file. Do not create accounts, request API keys, or submit forms.

Goal: record what national and major weather, climate, ocean and water data archives THEMSELVES provide as example, sample, tutorial, ML-ready / AI-ready, labeled, or cloud-native (analysis-ready) data, as of today. The question is "what does the archive hand a would-be ML user as an example or ready-made dataset", not what academics built from the archive.

Archives to cover (check each one's own site, data services, docs, tutorials, GitHub org, and announcements from 2024-2026):
- NOAA: NCEI, the NOAA Open Data Dissemination (NODD) program on AWS/Google/Azure, NOAA Center for AI and any NOAA "AI-ready data" guidance, checklist or datasets, NOAA's own AI weather model training data.
- ECMWF: ERA5 / CDS, any ML-ready datasets or AI training data ECMWF publishes (e.g., for AIFS, Anemoi datasets), WeatherBench involvement, ECMWF open data.
- NSF NCAR GDEX (formerly RDA): ML-ready or cloud-native products, tutorials.
- ESGF / CMIP6 / CMIP7 data, including any official cloud-native (zarr) copies and AI-oriented guidance.
- OOI (Ocean Observatories Initiative): data explorer, cloud/zarr products, ML examples, RCA DAS if any.
- USGS water (NWIS / Water Data for the Nation, new Water Data APIs), and USGS ScienceBase ML-ready datasets for water.
- Optional if time: NSF NCAR / Unidata (THREDDS, sample data), UK Met Office / CEDA if they have AI-ready offerings.

Already recorded in our repo (do not re-research sizes; just note if the archive itself hosts or promotes them): WeatherBench 2, ClimSim high-res, ClimateBench, CAMELS US, Caravan v1.6, LamaH-CE, Samudra-OM4, OceanBench; ARCO-ERA5 (Google), Pangeo CMIP6 on Google Cloud / AWS mirror. ERA5 raw about 10 PB on MARS per ECMWF.

Rules:
- Fetch the actual page (WebFetch) for every row; quote the sentence that supports it verbatim. If you only saw a search snippet, mark read_in_source=false.
- State who provides it: the archive itself, or a third party hosted/linked by the archive.
- Give sizes, sample counts, labels and formats only when stated; never estimate.
- Note when something is announced/planned versus available now.
- Note absences you checked for.

Write a JSON file to <scratch>/archives_weather_climate_ocean_2026-12-07.json: {"retrieved":"2026-12-07","scope":"weather, climate, ocean, water","rows":[{"archive","offering","kind" (one of: ml_ready_labeled, sample_or_tutorial, analysis_ready_cloud_copy, ai_ready_program_or_label, model_or_pretrained, api_or_service, none_found),"data_described","size_stated","labels","format","access","provider" (archive|third_party_hosted|third_party_linked),"available_or_planned","date_on_page","source_url","quote","read_in_source"}],"absences":[...],"notes":"..."}

Final reply (under 400 words): a table of the most notable offerings per archive, the absences, and anything that changed since 2025. Plain prose, no em-dashes.
````
