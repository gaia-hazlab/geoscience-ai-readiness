# Prompt: Research ML-ready geoscience benchmark sizes

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T11:47:30.226Z, finished 2026-10-30T11:55:51.569Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Goal: a sourced table of the size of the main published ML-ready / AI-ready benchmark datasets in the geosciences, for a grant proposal that compares the volume of AI-ready packaged data with the volume of the raw archives each discipline draws from. Today is 2026-10-30. Accuracy and sourcing matter more than coverage.

Disciplines and examples to check (add the clearly major ones you find; aim for 3 to 6 per discipline):
- Seismology and DAS: SeisBench-hosted datasets (STEAD, INSTANCE, ETHZ, PNW, CEED and others), MLAAPDE, any public DAS ML benchmarks (for example on Hugging Face or Zenodo).
- Geodesy and SAR/InSAR: ML-ready InSAR or SAR benchmarks (for example Hephaestus, S1 or SAR datasets on Hugging Face), GNSS ML datasets.
- Optical/multispectral remote sensing: BigEarthNet, SEN12MS, MajorTOM, SatlasPretrain, SSL4EO-S12, and foundation-model pretraining corpora (Prithvi / HLS).
- Weather and climate: WeatherBench 2, ClimateBench, ClimSim, ERA5 subsets packaged for ML (e.g., ARCO-ERA5 on Google Cloud).
- Hydrology: CAMELS family, Caravan, LamaH.
- Ocean: any widely used ML-ready ocean benchmark.

For each dataset return: name, discipline, what it is derived from (source archive, e.g., IRIS/EarthScope, Copernicus Sentinel-2, ERA5, USGS NWIS), size in bytes as stated (and sample count if stated), release year, license, host (Zenodo, Hugging Face, cloud bucket, agency), the exact source URL, and a verbatim supporting quote of at most 15 words for the size. Prefer the dataset's own page, paper or repository README. If no byte size is stated anywhere, report the sample count and write size "not stated"; do not estimate bytes yourself.

Use web search and fetch. Do not create any accounts, sign in, or download dataset files (reading landing pages, READMEs and API metadata is fine). Return a JSON array (fields: name, discipline, derived_from, size_value, size_unit, samples, year, license, host, source_url, quote, notes), then a short note on gaps. Keep the report under 900 words plus the JSON.
````
