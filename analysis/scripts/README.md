# analysis/scripts/

Each script, grouped by what it is for. Every script that produced a committed file stays, even when no build
reads it (see the repository README). Run the pixi task where there is one.

## Build the technical report (`pixi run -e report report`)

| Script | Role |
|---|---|
| `build_report.py` | Writes `docs/report/ai_readiness_solid_earth.html`; runs the three figure scripts below first |
| `report_rubric.py` | Section 7 (the rubric applied to 30 datasets), computed from `paper/jgrmlc_commentary/figures/data/rubric_elements/` |
| `report_bibliography.py` | Section 12 bibliography, from `docs/bibliography_2026-12-11/references.bib` |
| `archive_readiness_figures.py` | Report Figures 1, 2, 5 to 9 into `build/archive_readiness/` |
| `explore_das_semantic.py` | Report Figures 3 and 4 (DAS screen) into `build/das_semantic/` |
| `complexity_figures.py` | Report Figures 10 to 12 into `build/complexity/` |
| `figure_style.py` | Shared figure style (palette, fonts) |
| `complexity_tables.py` | Validates the sourced tables in `docs/complexity_2026-10-30/` |
| `run_notebooks.py` | Executes `analysis/notebooks/` (`pixi run -e report notebooks`) |

## Produced the frozen evidence the report reads (rerun only to make a new dated folder)

| Script | Produced |
|---|---|
| `platform_readiness_counts.py` | OpenAlex, DataCite and Hugging Face counts in `docs/archive_readiness_2026-10-30/` |
| `ml_share_abstract_counts.py` | ML mention rates over articles with an abstract |
| `keyword_series/collect_openalex.py`, `assemble_analysis.py`, `fetch_raw_responses.py` | `data/openalex_keyword_series/2026-10-21/` and its raw responses |
| `build_works_index.py` | The DAS works index from the `literature_study.py` harvest |
| `das_screen_checks.py` | `docs/das_screen_checks_2026-11-06/checks.json` (bounds, retest, frame drift) |
| `requery_check.py` | Dated re-query summaries; `--offline` checks the frozen hashes (`pixi run -e report requery-offline`) |

## Produced Commentary numbers

| Script | Produced |
|---|---|
| `ai_ready_audit_harvest.py`, `ai_ready_audit_frame.py`, `ai_ready_audit_summary.py`, `ai_ready_audit_validation_sheet.py`, `ai_ready_audit_records.py` | The audit of records labeled AI-ready, `docs/ai_ready_audit_2026-12-07/` (coding by `analysis/ai_readiness/readiness_audit.py`); `ai_ready_audit_records.py` writes the public list of all 253 records with citations (`records.csv`, `records.bib`) |
| `build_rubric_page.py` | `docs/rubric/index.html`, the rubric page with reweighting (`pixi run -e report rubric-page`) |

The Commentary figures themselves are built by `paper/jgrmlc_commentary/figures/make_figures.py`.

## Release, checks and records

| Script | Role |
|---|---|
| `update_checksums.py`, `verify_release.py` | Write and check `SHA256SUMS.txt` (`pixi run checksums`, `pixi run verify`) |
| `build_release.py` | Local release archives in `dist/` |
| `check_offline.py` | The offline test suites (`pixi run check`, `pixi run check-snapshot`) |
| `export_model_prompts.py` | `workflows/model_prompts/`, the exact prompts the code sends to Claude (`pixi run prompts-check`) |
| `overleaf_sync.py` | Syncs `paper/jgrmlc_commentary/` with Overleaf from `main` |
| `distill_session.py` | `docs/session_records_2026-12-11/`: activity, workflow and cost records of the Claude Code sessions |
