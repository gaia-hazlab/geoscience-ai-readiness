# docs/

This folder is the GitHub Pages root and holds the evidence behind the two deliverables: the
technical report and the JGR: Machine Learning and Computation Commentary.

## Naming rule

An evidence folder is named `<topic>_<date>`, where the date is the day the data were retrieved or the
run was made (ISO, `YYYY-MM-DD`). Once a folder is cited, its data files are not edited; its README may be corrected, and any file
removed from it is listed in `CHANGELOG.md`. A newer retrieval
gets a new folder with its own date. Corrections are written as new dated files beside the old ones,
as in `archive_readiness_2026-10-30/` (files dated 2026-11-06), and the folder README says what changed.
The report, the tests, the notebooks and the Commentary name these paths, so they do not move.

## Pages and notes

| Path | Content |
|---|---|
| `index.html`, `.nojekyll` | Pages entry; redirects to the report |
| `report/ai_readiness_solid_earth.html` | Technical report of the GAIA HazLab, dated 11 December 2026, built by `analysis/scripts/build_report.py` |
| `rubric/index.html` | The readiness rubric, every coded element with its quote and source, and weight sliders (`pixi run -e report rubric-page`) |
| `bibliography_2026-12-11/` | BibTeX for every work the report and the rubric coding analyzed (`references.bib`, 253 entries), with where each was cited |
| `session_records_2026-12-11/` | Activity, workflow runs and cost of the Claude Code sessions that produced this repository |
| `commentary_data_availability.md` | Every number in the Commentary mapped to its file and field, with how it was produced |
| `provenance.md` | Sources, frozen inputs, what was removed and where to find it |
| [`../workflows/`](../workflows/README.md) | Prompts, Claude Code Workflow scripts and main-session commands of every analysis run by AI agents, indexed by dataset with its human-check status |
| `semantic_scan_workflow_2026-10-29.md` | Method record of the DAS semantic screen and its pending human validation |
| `figure_style.md` | Figure style of the report (`analysis/scripts/figure_style.py`) |
| `release_0.5.0.md` | Notes for release 0.5.0 |

## Rebuilding the report

```sh
pixi run -e report report            # rebuild figures and report/ai_readiness_solid_earth.html
pixi run -e report notebooks         # execute the four notebooks in analysis/notebooks/ in place
pixi run -e report requery-offline   # check the hashes of the frozen snapshots under data/
pixi run -e report requery-live      # network: re-query every source, write a dated summary here
```

The report and notebooks rebuild offline from the frozen inputs. Only `requery-live` contacts
OpenAlex, DataCite and Hugging Face. On macOS the rebuilt HTML matches the committed file byte for byte;
on Linux the embedded figures differ because the preferred font is missing.

## Evidence folders

| Folder | Retrieved | Content | Produced by | Read by |
|---|---|---|---|---|
| `archive_readiness_2026-10-30/` | 2026-10-30, corrected 2026-11-06 | ML share in abstracts, platform counts, archive volumes against curated benchmarks, whole-record copies, simulation counts and corpora, re-query of 2026-11-06 | `analysis/scripts/ml_share_abstract_counts.py`, `analysis/scripts/platform_readiness_counts.py`, `analysis/scripts/requery_check.py`; archive, benchmark and corpus tables by AI agents (web reading; [`workflows/archive_readiness_2026-10-30/`](../workflows/archive_readiness_2026-10-30/)) | report sections 1, 3 to 5 and 8; notebooks 02 and 03; Commentary 3.1 and 3.3 |
| `complexity_2026-10-30/` | 2026-10-30 | Power laws, effective dimension, coupled equations, unobserved drivers, AI evidence, readiness profile | AI agents (web reading; [`workflows/complexity_2026-10-30/`](../workflows/complexity_2026-10-30/)), validated by `analysis/scripts/complexity_tables.py` | report section 6; notebook 04; Commentary 2 and 4 |
| `das_screen_checks_2026-11-06/` | 2026-11-06 | Test-retest, keyword comparison and bounds for the DAS semantic screen; `second_batch/` holds the retest batch receipts (model, prompt hash, batch id) | `analysis/scripts/das_screen_checks.py` | report section 2; notebook 01 |
| `requery_2026-12-07/` | 2026-12-07 | Live re-query of OpenAlex, DataCite and Hugging Face against the frozen counts | `analysis/scripts/requery_check.py --with-hf` | Commentary abstract and 3.1 |
| `archive_offerings_2026-12-07/` | 2026-12-07 | What 126 archive rows offer under an AI-ready or analysis-ready label | AI agents (web reading; [`workflows/archive_offerings_2026-12-07/`](../workflows/archive_offerings_2026-12-07/)); no script in `analysis/scripts/` | Commentary 1 and 3.2 |
| `ai_ready_audit_2026-12-07/` | 2026-12-07 | Harvest totals, model-coding summary and validation design of the audit of records labeled AI-ready; every record of the frame with its citation, DOI or URL and in-scope label (`records.csv`, `records.bib`) | `analysis/scripts/ai_ready_audit_harvest.py`, `ai_ready_audit_frame.py`, `ai_ready_audit_summary.py`, `ai_ready_audit_validation_sheet.py`, `ai_ready_audit_records.py` | Commentary 1 and 3.4 |

Raw responses and per-record text stay in the gitignored `runs/` folder; each folder README names
what is published and what is not. The frozen raw snapshots read by the scripts are under `data/`. The code that
downloads, ingests and codes papers, and what it produced, is listed in [provenance.md](provenance.md).

## Not yet validated by a person

- The DAS semantic screen labels (`data/semantic_screen/das_topic_2026-10-29/`) and the AI-ready audit
  coding (`ai_ready_audit_2026-12-07/coding_summary.json`) are model output. Both human validations are pending.
- Rows compiled by AI agents ([`workflows/`](../workflows/README.md)) carry a source URL and quote, and a `checked_in_text` or `read_in_source` flag
  where the table has one. No person has checked them row by row.
