# Live re-query of 7 December 2026

Public summary of the gitignored run folder `runs/requery_2026-12-07/`. The run
re-queried OpenAlex, DataCite and Hugging Face live and compared each count with the
frozen snapshots under `data/` and `docs/archive_readiness_2026-10-30/`. Run time
2026-12-07T21:00:53+00:00 (`summary.json`, `run_utc`).

Command (from the usage block of `analysis/scripts/requery_check.py`):

    python analysis/scripts/requery_check.py --out runs/requery_2026-12-07 --with-hf

Inferred, not recorded: this is the `requery-live` pixi task in `pixi.toml` without
`--publish`, because no
`requery_2026-12-07_summary.json` exists in `docs/archive_readiness_2026-10-30/`.
This folder takes its place. The script reads `OPENALEX_API_KEY` from the environment
when set and never writes it to a receipt; whether a key was set for this run is not
recorded.

| File | Content | Source in the run folder |
|---|---|---|
| `comparison.md` | frozen versus live tables, as printed by the script | `comparison.md`, copied unchanged |
| `summary.json` | hash check, DAS series, ML share by year, per-source agreement counts | `comparison.json`, reduced the way `publishable()` in `analysis/scripts/requery_check.py` reduces it, plus `missing_in_live` and `missing_in_frozen` |
| `counts.json` | every live count, by source | `counts.json`, without the Hugging Face `top_by_downloads` lists |
| `receipts.json` | name, URL, HTTP status, SHA256 and retrieval time of each of the 109 requests | `receipts.json`, without the `file` field; no URL carried a key, token or e-mail parameter |

Raw responses (`runs/requery_2026-12-07/raw/`) and the per-metric rows of
`comparison.json` are not published. The SHA256 values in `receipts.json` identify them.

## Numbers cited in the CHANGELOG for 0.5.0

| Quantity | Value | File and field |
|---|---|---|
| Frozen files whose hash matches the manifest | 12 of 12 | `summary.json`, `hashes_ok`, `hashes_total` |
| ML share of OpenAlex articles with an abstract, 2025, all fields | 4.01% | `summary.json`, `ml_rates`, year 2025, `live_all_percent` |
| Same, Earth and environmental sciences (fields 19 and 23) | 5.18% | `summary.json`, `ml_rates`, year 2025, `live_earth_env_percent` |
| DataCite datasets matching the AI-ready phrases | 812 | `counts.json`, `datacite.ai_ready_all` |

## Agreement with the frozen counts

| Source | Numbers compared | Within 1% | Within 5% | Within 20% |
|---|---|---|---|---|
| openalex | 89 | 9 | 30 | 70 |
| simulation | 147 | 20 | 42 | 101 |
| datacite | 36 | 8 | 22 | 33 |
| hf | 45 | 5 | 9 | 33 |
| ml_share_abstract | 78 | 17 | 48 | 62 |

From `summary.json`, `comparisons`. The largest changes are in OpenAlex subfield counts
(for example subfield 1912, 1492 frozen against 19182 live; `comparison.md`), which
the CHANGELOG for 0.5.0 attributes to OpenAlex reclassifying works between subfields. Hugging Face
`downloads_30d` is a rolling 30-day window and is expected to move.
