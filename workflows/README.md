# workflows/

Records of the analyses behind the technical report and the Commentary figures that AI agents ran, rather than a script in
`analysis/scripts/`. Each folder holds what was sent to the agents (a Claude Code Workflow script, or the prompts sent to subagents),
the commands the main Claude Code session ran around them, and a README with the date, model, inputs, outputs, human check
and how to rerun.

Everything here was taken from the Claude Code session records on 9 December 2026. Workflow scripts and prompts are verbatim
except that local paths were replaced by `<repo>` (the repository root) or `<scratch>` (a session scratch folder), run ids were
replaced by the workflow name, and one person's name was removed from one script. Whole transcripts are not included. All agents
ran Claude Opus 5.5 (`claude-opus-5-5`), as recorded in the session and workflow records.

**The final path for the Commentary figures (11 December 2026):**
`rubric_elements_2026-12-11/build_args.py` → `rubric-elements.js` and `calibration-quotes.js` (Claude Code Workflows) →
`ingest.py` → `paper/jgrmlc_commentary/figures/make_figures.py`. The earlier encodings (`figure1_adversarial_review_2026-12-07/`,
`figure1_instrument_recode_2026-12-10/`, `rubric_documentation_2026-12-10/`) are superseded and kept as records.
**The report bibliography:** `report_bibliography_2026-12-11/make_batches.py` → `report-bibliography.js` → `ingest_bibliography.py`.

The prompts that analysis code sends to Claude through the API (DAS abstract screen, AI-ready audit, and the unrun
full-text paper coder) are in [`model_prompts/`](model_prompts/README.md), generated from the code.

Code in this folder is a record. Rerunning an agent step reads live web pages and will not reproduce the committed values
exactly; every README says what a rerun overwrites.

## Index

Producer types: **script** (code in this repository, no model); **script + model** (code in this repository that sends text to
Claude through the API); **agent workflow** (Claude Code Workflow tool; the script is here); **agent prompts** (Claude Code
subagents; the prompts are here); **main session** (commands or files written by the main Claude Code session; quoted here
where they hold logic).

### Report (`docs/report/ai_readiness_solid_earth.html`)

| Dataset | Producer | Type | Human check |
|---|---|---|---|
| `docs/archive_readiness_2026-10-30/archives.json`, `benchmarks.json`, `simulation_corpora.json` | [`archive_readiness_2026-10-30/`](archive_readiness_2026-10-30/): 3 subagents (30 Oct), main-session edits (6 and 10 Nov) | agent prompts + main session | none recorded |
| `docs/archive_readiness_2026-10-30/analysis_ready_copies.json` | [`archive_readiness_2026-10-30/edits_2026-11-06.py`](archive_readiness_2026-10-30/edits_2026-11-06.py) | main session (web reading, no subagent) | none recorded |
| `docs/complexity_2026-10-30/` five row tables | [`complexity_2026-10-30/`](complexity_2026-10-30/): 5 subagents under `PROTOCOL.md`, then main-session edits | agent prompts + main session | none recorded; schema checked by `analysis/scripts/complexity_tables.py` |
| `docs/complexity_2026-10-30/readiness_profile.json` | main session, 30 Oct, written as JSON then edited ([`complexity_2026-10-30/main_session_edits.md`](complexity_2026-10-30/main_session_edits.md)); 6 Nov edits in `edits_2026-11-06.py` | main session | none recorded |
| `docs/archive_readiness_2026-10-30/platform_counts.json`, `simulation_counts.json` and receipts | `analysis/scripts/platform_readiness_counts.py`, two runs copied into `docs/` under new names ([`platform_counts_2026-10-30/`](platform_counts_2026-10-30/) has the commands) | script | not applicable |
| `docs/archive_readiness_2026-10-30/ml_share_abstract_2026-11-06*.json` | `analysis/scripts/ml_share_abstract_counts.py` | script | not applicable |
| `docs/archive_readiness_2026-10-30/requery_2026-11-06*` | `analysis/scripts/requery_check.py` | script | not applicable |
| `data/openalex_keyword_series/2026-10-21/` | `analysis/scripts/keyword_series/collect_openalex.py`, `assemble_analysis.py`; the seven `*_article_review.json` responses were not written by any script in the repository (URLs in `queries_primary.json`, `queries_secondary.json`); `analysis/scripts/keyword_series/fetch_raw_responses.py` downloads every recorded query again into a new folder | script | 20-work need sample coded by one unreplicated reviewer, not recorded whether person or agent |
| `data/openalex/2026-10-21/` | no script; byte-identical to `all_article_review.json` and `das_article_review.json` above; query URLs in its `manifest.json` | none | not applicable |
| `data/semantic_screen/das_topic_2026-10-29/` | `analysis/literature_study/literature_study.py harvest`, then `analysis/ai_readiness/semantic_screen.py` (Message Batches API); `works_index.jsonl` by `analysis/scripts/build_works_index.py` | script + model | pending: 130-abstract validation sample, no human code entered |
| `docs/das_screen_checks_2026-11-06/checks.json` | `analysis/scripts/das_screen_checks.py` (reads gitignored `runs/`) | script | not applicable (model against model) |

### Commentary figures (`paper/jgrmlc_commentary/figures/`)

| Dataset | Producer | Type | Human check |
|---|---|---|---|
| `data/figure1_tasks.csv` | [`commentary_figure_tables_2026-12-07/`](commentary_figure_tables_2026-12-07/); `task_detail` for T1, T4, T5, T6 rewritten on 10 Dec 2026 to the use the dataset's authors state (`review/rubric_documentation_uses.csv`) | main session | datasets chosen in the session at M. Denolle's direction |
| `data/review/figure1_grades_v1_firstpass.csv` | [`commentary_figure_tables_2026-12-07/main_session_steps.md`](commentary_figure_tables_2026-12-07/main_session_steps.md) | main session (five datasets graded from recall) | none |
| `data/review/figure1_review_raw.json`, `figure1_grades_reviewed.csv`, `figure1_adversarial_review.md` | [`figure1_adversarial_review_2026-12-07/`](figure1_adversarial_review_2026-12-07/) | agent workflow | see next row |
| `data/figure1_grades.csv` | adoption step in [`commentary_figure_tables_2026-12-07/main_session_steps.md`](commentary_figure_tables_2026-12-07/main_session_steps.md) | main session | adopted as a whole by M. Denolle, 7 Dec 2026; no per-cell check |
| `data/review/figure1_rubric_raw.json`, `review/figure1_rubric_first_run_2026-12-10.csv` | [`figure1_instrument_recode_2026-12-10/`](figure1_instrument_recode_2026-12-10/) (superseded) | agent workflow | none |
| `data/figure1_rubric.csv`, `data/figure2_rubric_simulations.csv`, `data/review/rubric_documentation_uses.csv`, `data/review/rubric_documentation_raw.json`, `data/review/rubric_documentation_raw_T9.json` | [`rubric_documentation_2026-12-10/`](rubric_documentation_2026-12-10/) (superseded 11 Dec 2026): workflow (two runs: 29 datasets, then Cook Inlet DAS from `args_cook_inlet.json`), then `ingest.py` with `overrides.csv` | agent workflow + script | none cell by cell; one override rule applied by the main session, flagged for the authors |
| `data/rubric_elements/` (all files) | [`rubric_elements_2026-12-11/`](rubric_elements_2026-12-11/): `rubric-elements.js` (run `wf_dbc72a83-be6`, 221 agents), `calibration-quotes.js` (run `wf_eb14ee8c-201`, 15 agents), then `ingest.py`; agent logs distilled by [`distill_agent_transcripts.py`](distill_agent_transcripts.py) | agent workflow + script | element list, codes and equal weights approved by M. Denolle, 11 Dec 2026; quotes reopened by agents; none element by element by a person |
| `data/review/rubric_documentation_logs/` | [`distill_agent_transcripts.py`](distill_agent_transcripts.py) on runs `wf_97f055c8-27d` and `wf_c627d1cb-210` of `rubric_documentation_2026-12-10/` (superseded) | script | not applicable |
| `docs/rubric/index.html` | `analysis/scripts/build_rubric_page.py` (`pixi run -e report rubric-page`) from `paper/jgrmlc_commentary/figures/data/rubric_elements/` | script | not applicable |
| `docs/bibliography_2026-12-11/` (`references.bib`, `entries.csv`, `raw.json`) | [`report_bibliography_2026-12-11/`](report_bibliography_2026-12-11/): `make_batches.py`, `report-bibliography.js` (run `wf_e4c90cae-03a`, 32 agents), `ingest_bibliography.py` | agent workflow + script | each entry checked by a second agent against the DOI registry or the page; none by a person |
| `docs/ai_ready_audit_2026-12-07/records.csv`, `records.bib`, `records_overrides.csv` | [`audit_records_2026-12-15/`](audit_records_2026-12-15/): `verify-audit-records.js` (run `wf_fe3c2f86-abd`, 4 agents), `verify-audit-records-round2.js` (run `wf_ffd7c4fe-aa5`, 3 agents); the list itself by `analysis/scripts/ai_ready_audit_records.py` | script + agent check | 70 of 253 citations checked by agents against registries and landing pages; none by a person |
| Commentary Section 1 sentences on Weigel et al. and Kuznetsov et al. (drafts given to M. Denolle) | [`commentary_related_work_2026-12-14/`](commentary_related_work_2026-12-14/): `verify-preprint-framing.js` (run `wf_56c07420-001`, 4 agents) | agent workflow | none by a person |
| `docs/session_records_2026-12-11/` | `analysis/scripts/distill_session.py` on the Claude Code session transcript (verbatim messages only in gitignored `private/`) | script | not applicable |
| `data/review/coder_agreement.json` | same file, agreement step | main session | not applicable |
| `data/figure2_volume_sourcing.json` | [`figure2_archive_volumes_2026-12-07/`](figure2_archive_volumes_2026-12-07/) | agent workflow | none recorded |
| `data/figure2_sourcing_round2.json` | [`figure2_volumes_and_simulations_2026-12-07/`](figure2_volumes_and_simulations_2026-12-07/) | agent workflow | none recorded |
| `data/figure2_simulation_sources.json` | [`physics_benchmark_alternatives_2026-12-07/`](physics_benchmark_alternatives_2026-12-07/) | agent workflow | none recorded |
| `data/figure2_volumes.csv`, `data/figure2_simulations.csv` | [`commentary_figure_tables_2026-12-07/`](commentary_figure_tables_2026-12-07/), from the three Figure 2 workflows; on 10 Dec 2026 the main session added `rubric_id` (simulations) and moved label positions (`label_pos`) for the rubric-scored Figure 2 | main session | none recorded; DAS upper end and first river range are M. Denolle's estimates |
| `data/figure2_audit_summary_unvalidated.json` | `analysis/scripts/ai_ready_audit_summary.py` on the coding of `analysis/ai_readiness/readiness_audit.py`; copied by the main session | script + model | pending: 40-record validation sample, no human code entered |

### Other Commentary numbers (`docs/commentary_data_availability.md`)

| Dataset | Producer | Type | Human check |
|---|---|---|---|
| `docs/archive_offerings_2026-12-07/` | [`archive_offerings_2026-12-07/`](archive_offerings_2026-12-07/): 3 subagents, merge, ScienceBase sweep, slimmed by a release-preparation agent | agent prompts + main session + script | none |
| `docs/ai_ready_audit_2026-12-07/` | `analysis/scripts/ai_ready_audit_harvest.py`, `ai_ready_audit_frame.py`, `ai_ready_audit_summary.py`, `ai_ready_audit_validation_sheet.py`; coding by `analysis/ai_readiness/readiness_audit.py` | script + model | pending |
| `docs/requery_2026-12-07/` | `analysis/scripts/requery_check.py --with-hf --publish` | script | not applicable |
| `paper/jgrmlc_commentary/references.bib` | [`commentary_bibliography_2026-12-08/`](commentary_bibliography_2026-12-08/) | agent workflow | none recorded |

## No record survives

| Item | What is missing |
|---|---|
| The main-session commands that wrote `archives.json`, `benchmarks.json` and `simulation_corpora.json` on 30 October 2026 | They survive, but they are the JSON data itself; the selection the session made from the subagents' replies is not written down anywhere else |
| The web pages the main session read on 6 November 2026 for `analysis_ready_copies.json` and the new archive rows | Only the URLs and quotes in the rows; the session read them through page summaries |
| Which `docs/archive_offerings_2026-12-07/` rows came from the ScienceBase sweep | Not traced |
| The four numbers listed under "Values with no source in the repository" in `docs/commentary_data_availability.md` | No dataset, script or agent record |
| The reviewer of the 20-work need sample in `data/openalex_keyword_series/2026-10-21/` | The files do not say whether the reviewer was a person or an agent |
