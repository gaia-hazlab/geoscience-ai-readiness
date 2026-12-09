# What archives offer for AI and ML use, 7 December 2026

| Item | Value |
|---|---|
| Produced | `runs/archive_offerings_2026-12-07/merged.json` (gitignored); public summary `docs/archive_offerings_2026-12-07/offerings.json` and `table.md` (126 rows) |
| Read by | Commentary 1 and 3.2 (`docs/commentary_data_availability.md`); Figure 2 row T6 cites the PubDAS row |
| Model | Claude Opus 5.5 (`claude-opus-5-5`, from the subagent records) |
| How it ran | Three Claude Code subagents (general-purpose, background), one per scope, launched by the main session; no Workflow script |

## Steps

| Date (UTC) | Step | Record here |
|---|---|---|
| 2026-12-07 21:01 to 21:15 | Subagent: solid-earth archives | [`prompt_solid_earth.md`](prompt_solid_earth.md) |
| 2026-12-07 21:01 to 21:13 | Subagent: satellite archives | [`prompt_satellite.md`](prompt_satellite.md) |
| 2026-12-07 21:01 to 21:13 | Subagent: weather, climate, ocean and water archives | [`prompt_weather_climate_ocean.md`](prompt_weather_climate_ocean.md) |
| 2026-12-07 21:15 | Main session merged the three files into `merged.json` | [`merge.sh`](merge.sh) |
| 2026-12-07 21:28 | Main session ran a ScienceBase catalog sweep for USGS solid-earth ML releases (`python sciencebase_sweep.py <outdir>`) | [`sciencebase_sweep.py`](sciencebase_sweep.py) |
| 2026-12-08 | An agent of the release-preparation workflow slimmed `merged.json` to `docs/archive_offerings_2026-12-07/offerings.json` (fields listed in that folder's README) | no separate record; the instruction was "a summary table per archive with name, volume and its source URL, plus the JSON slimmed to those fields" |

Which `offerings.json` rows, if any, came from the ScienceBase sweep is not recorded.

## What a person checked

Nothing. The `kind` of each row is the agent's reading of the page.

## Rerun

Send the three prompts to agents with web access (replace `<scratch>` with a writable folder), run `merge.sh` from the
repository root, and compare. `sciencebase_sweep.py` needs only `curl` and network access.
