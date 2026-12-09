# What archives offer for AI and ML use, 7 December 2026

Public summary of the gitignored run folder `runs/archive_offerings_2026-12-07/`.
The rows list, per archive, what it offers beyond the raw record: ML-ready labeled
sets, analysis-ready cloud copies, samples and tutorials, APIs and services,
pretrained models, AI-readiness programs, or nothing found. Retrieved 2026-12-07
(`merged.json`, `retrieved`).

How it was produced: no script in `analysis/scripts/` or task in `pixi.toml` made this file.
Web-reading agent sessions read archive pages on 2026-12-07 and wrote one JSON file
per scope (satellite; solid earth; weather, climate, ocean, water); the three files were
merged into `merged.json`. A ScienceBase catalog sweep for USGS solid-earth releases
(`runs/archive_offerings_2026-12-07/sciencebase/sweep.py`, kept with the run) ran the
same day; this summary does not trace which rows came from it. The kind assigned to each row is the agents'
reading of the page and has not been checked row by row by a person.

| File | Content | Source in the run folder |
|---|---|---|
| `offerings.json` | 126 rows: archive, offering, kind, scope, stated volume, source URL, and whether the agent read the page itself | `merged.json`, slimmed to those fields |
| `table.md` | the same rows as tables grouped by scope | generated from `offerings.json` |

Dropped from `merged.json`: page quotes, format, access, label and provider notes,
`data_described`, `labels`, `available_or_planned`, `date_on_page`, and free-text comments.

## Counts

| Measure | Value |
|---|---|
| Rows | 126 |
| Distinct archive names as written | 72 |
| Rows, satellite | 44 |
| Rows, solid earth | 36 |
| Rows, weather, climate, ocean, water | 46 |
| Rows whose page the agent read itself (`read_in_source` true) | 118 |
| Rows with a stated volume or count other than "n/a" or "not stated" | 40 |

| Kind | Rows |
|---|---|
| ml_ready_labeled | 25 |
| analysis_ready_cloud_copy | 23 |
| sample_or_tutorial | 23 |
| api_or_service | 18 |
| ai_ready_program_or_label | 16 |
| model_or_pretrained | 16 |
| none_found | 5 |

All values counted from `offerings.json`.

## Reading the volume column

`size_stated` is the size as the source page states it, copied verbatim. It mixes bytes,
file counts, sample counts and quotas, and many pages state none. It is not a measured
archive volume and the rows are not comparable without reading the source. The
whole-archive volumes used in the report are in
`docs/archive_readiness_2026-10-30/archives.json`. Archive names are as the agents wrote
them, so one archive can appear under several names (for example EarthScope with
different qualifiers).
