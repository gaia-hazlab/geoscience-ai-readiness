# Archive, benchmark and simulation-corpus tables, 30 October 2026

| Item | Value |
|---|---|
| Produced | `docs/archive_readiness_2026-10-30/archives.json`, `benchmarks.json`, `simulation_corpora.json`; on 6 November 2026 also `analysis_ready_copies.json` and new rows in `archives.json` and `benchmarks.json` |
| Read by | `analysis/scripts/archive_readiness_figures.py` (writes `build/archive_readiness/archive_pairs.csv` and report figures 5 and 8), `analysis/scripts/complexity_figures.py` (readiness profile), `analysis/scripts/build_report.py`; Commentary 3.1 to 3.3 and Figure 2 row T1 |
| Model | Claude Opus 5.5 (`claude-opus-5-5`, from the subagent records) |
| How it ran | Three Claude Code subagents (general-purpose, background) on 30 October 2026, launched by the main session; no Workflow script |

## Steps

| Date (UTC) | Step | Record here |
|---|---|---|
| 2026-10-30 11:47 to 11:56 | Subagent: holdings of the raw archives | [`prompt_raw_archive_sizes.md`](prompt_raw_archive_sizes.md) |
| 2026-10-30 11:47 to 11:56 | Subagent: sizes of ML-ready benchmarks | [`prompt_ml_benchmark_sizes.md`](prompt_ml_benchmark_sizes.md) |
| 2026-10-30 12:18 to 12:25 | Subagent: simulation archives and ML-ready simulation corpora | [`prompt_simulation_archives_and_corpora.md`](prompt_simulation_archives_and_corpora.md) |
| 2026-10-30 11:56 to 12:26 | Main session wrote the three JSON files from the subagents' replies (`archives.json` 11:57, `benchmarks.json` 11:56, `simulation_corpora.json` 12:25) | not reproduced: the commands are the JSON data itself, now committed |
| 2026-11-06 | Main session added four archive rows (Ni et al. 2025, NCEDC, SCEDC, ARCO-ERA5 total), moved ARCO-ERA5 out of the benchmarks, added Major TOM L1C, wrote `analysis_ready_copies.json` and adjusted `readiness_profile.json`, from pages it read through page summaries | [`edits_2026-11-06.py`](edits_2026-11-06.py) |
| 2026-11-10 | Main session re-read the two ERA5 source texts and set `checked_in_text` and `checked_on` | [`edits_2026-11-10.sh`](edits_2026-11-10.sh) |

The subagent prompts say the table is "for a grant proposal" or "a technical report"; the tables were later used in the report
and the Commentary. The prompts are kept verbatim.

## What a person checked

Nothing recorded. Each row carries a source URL and a quote; `checked_in_text` false means the quote came from a page summary
and was not seen in the page text. Every archive denominator the Commentary cites is `checked_in_text` false except the two ERA5
rows, which the Claude session (not a person) re-read on 10 November 2026.

## Rerun

Send the three prompts to agents with web access, then compare their JSON with the committed tables row by row. The edits of
6 and 10 November are one-off scripts against the committed files and must not be rerun on them.
