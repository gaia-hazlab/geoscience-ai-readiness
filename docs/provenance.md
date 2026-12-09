# Provenance

Where the inputs of the report and the Commentary come from, how they are pinned, and where material
removed from the repository can be found.

## Frozen inputs

| Path | Retrieved | Pinned by | Read by |
|---|---|---|---|
| `data/openalex/2026-10-21/` | 21 October 2026, OpenAlex Works API, no key | `manifest.json` (query URLs, SHA-256) | `analysis/scripts/build_report.py`, `analysis/scripts/requery_check.py` |
| `data/openalex_keyword_series/2026-10-21/` | 21 October 2026, OpenAlex Works API, no key; written by `analysis/scripts/keyword_series/collect_openalex.py` and `assemble_analysis.py` | `MANIFEST.json` (29 files) | `analysis/scripts/build_report.py`, `analysis/scripts/explore_das_semantic.py`, notebook 01 (the CSV only) |
| `data/semantic_screen/das_topic_2026-10-29/` | harvest 29 October 2026; model screen the same day | `MANIFEST.json` | `analysis/scripts/build_report.py`, `analysis/scripts/requery_check.py` (manifest hashes), `analysis/scripts/explore_das_semantic.py`, notebook 01 |
| `docs/<topic>_<date>/` | see [docs/README.md](README.md) | receipts in each folder; `SHA256SUMS.txt` | report, notebooks, Commentary |

`pixi run -e report requery-offline` checks the hashes of the 12 frozen files named in the manifests
that `analysis/scripts/requery_check.py` reads. `analysis/scripts/verify_release.py` checks every tracked release file against
`SHA256SUMS.txt`.

## DAS publication counts

`data/openalex/2026-10-21/` holds two OpenAlex `group_by=publication_year` responses:

- numerator: works typed article or review whose title or abstract matches the quoted phrase
  "distributed acoustic sensing", 2020 to 2025, all fields;
- denominator: all indexed articles and reviews in the same years.

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| DAS articles and reviews | 118 | 137 | 194 | 238 | 311 | 424 |

These aggregate counts are not a probability sample, so they carry no sampling interval. Index coverage,
missing abstracts, language coverage, backfilling and publication lag are not corrected, and the
worldwide denominator is not a geoscience denominator. A live query returns different counts: the
re-query of 7 December 2026 gave 100 to 420 over the same years (`docs/requery_2026-12-07/summary.json`,
`das_series`). These counts are the topic frame of the DAS semantic screen, which
`analysis/literature_study/config.das_topic.json` harvests as records.

## Code that downloads, ingests and codes papers

| Step | Code | Produced |
|---|---|---|
| OpenAlex keyword series, need queries, twenty-work sample and its coding | `analysis/scripts/keyword_series/collect_openalex.py`, `assemble_analysis.py` | `data/openalex_keyword_series/2026-10-21/` |
| Fresh download of every recorded keyword-series and need query | `analysis/scripts/keyword_series/fetch_raw_responses.py` | a new folder given with `--out`; never `data/` |
| DAS topic-frame harvest | `analysis/literature_study/literature_study.py harvest` with `analysis/literature_study/config.das_topic.json` | the corpus behind `data/semantic_screen/das_topic_2026-10-29/` |
| DAS works index (abstract-free projection of the harvest) | `analysis/scripts/build_works_index.py` | `data/semantic_screen/das_topic_2026-10-29/works_index.jsonl` |
| DAS abstract screen (Claude) | `analysis/ai_readiness/semantic_screen.py` | `data/semantic_screen/das_topic_2026-10-29/` |
| AI-ready audit harvest and coding (Claude) | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | `docs/ai_ready_audit_2026-12-07/` |
| ML-rate, platform and simulation counts | `analysis/scripts/ml_share_abstract_counts.py`, `analysis/scripts/platform_readiness_counts.py`, `analysis/scripts/requery_check.py` | `docs/archive_readiness_2026-10-30/`, `docs/requery_2026-12-07/` |
| Offline import, sampling, human annotation and reports of existing records | `analysis/ai_readiness` (`ai-readiness` command), `analysis/literature_study/literature_study.py` `screen`, `sample`, `template`, `report` | no committed output: no reviewed real-data annotation exists |
| DOI selection, publisher full-text download, PDF queue, JATS conversion, full-text coding with Claude | `analysis/metascience/tools/` (`select_dois.py`, `download_nature.py`, `download_wiley.py`, `fetch_pdfs.py`, `jats_text.py`, `code_papers.py`) | no committed output; neither deliverable reports full-text coding |

`analysis/metascience/` is a snapshot, with Python code unchanged, of Denolle-Lab/metascience-and-AI at commit
`dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f`, with its own `SOURCE_MANIFEST.json`, `LICENSE` and
`OFFLINE_CHECK_RECEIPT.json`. Credentials are read from the environment or from a key file outside the
repository (`analysis/metascience/tools/keys.py`); none is included.

## Analyses run by AI agents

Tables compiled by AI agents, rather than computed by a script, have their producers in
[`workflows/`](../workflows/README.md): the Claude Code Workflow scripts, the prompts sent to subagents (quoted from the session
records), and the commands the main Claude Code session ran to write or correct the files. The index there maps each dataset to
its producer and human-check status.

| Output | Producer in `workflows/` | Type |
|---|---|---|
| `docs/archive_readiness_2026-10-30/archives.json`, `benchmarks.json`, `simulation_corpora.json`, `analysis_ready_copies.json` | `archive_readiness_2026-10-30/` | 3 subagent prompts (30 October 2026), main-session edits (6 and 10 November) |
| `docs/complexity_2026-10-30/` | `complexity_2026-10-30/` | sourcing protocol, 5 subagent prompts, main-session edits (30 October 2026) |
| `docs/archive_offerings_2026-12-07/` | `archive_offerings_2026-12-07/` | 3 subagent prompts, merge, ScienceBase sweep (7 December 2026) |
| Commentary Figure 1 review files and adopted grades | `figure1_adversarial_review_2026-12-07/` | Workflow script and its input |
| `figure2_volume_sourcing.json`, `figure2_sourcing_round2.json`, `figure2_simulation_sources.json` | `figure2_archive_volumes_2026-12-07/`, `figure2_volumes_and_simulations_2026-12-07/`, `physics_benchmark_alternatives_2026-12-07/` | Workflow scripts |
| `figure1_tasks.csv`, `figure1_grades.csv`, `figure2_volumes.csv`, `figure2_simulations.csv`, `review/coder_agreement.json` | `commentary_figure_tables_2026-12-07/` | main-session commands (7 December 2026) |
| `paper/jgrmlc_commentary/references.bib` | `commentary_bibliography_2026-12-08/` | Workflow script and its input |

## Models used

Every model step behind the report and the Commentary used Claude Opus 5.5 (`claude-opus-5-5`). For the two API steps the
model is the one the API returned on each result row; for the agent steps it is the model in the subagent or Workflow
records quoted in each `workflows/` README. The prompts of the API steps, as sent, are in
[`workflows/model_prompts/`](../workflows/model_prompts/README.md), regenerated from the code by
`analysis/scripts/export_model_prompts.py` and checked by its `--check` mode (pixi task `prompts-check`); `tests/test_model_prompts.py` checks the prompt hashes against the run receipts.

| Analysis | Model id | How run | Prompt record | Receipts with model and batch id |
|---|---|---|---|---|
| DAS abstract screen | `claude-opus-5-5` | Message Batches API, effort medium, 29 October 2026 | `workflows/model_prompts/das_semantic_screen_2026-10-29/` (hash `fea5a7ace5f4…`) | `data/semantic_screen/das_topic_2026-10-29/batch.json`, `prepare_manifest.json`, `collect_manifest.json` |
| DAS screen retest | `claude-opus-5-5` | same prompt and parameters, 6 November 2026 | same folder | `docs/das_screen_checks_2026-11-06/second_batch/` |
| AI-ready audit coding | `claude-opus-5-5` | Message Batches API, effort medium, 7 December 2026 | `workflows/model_prompts/ai_ready_audit_2026-12-07/` (hash `21894a44…`) | `docs/ai_ready_audit_2026-12-07/screen/` |
| Archive tables, complexity tables, archive offerings | `claude-opus-5-5` | Claude Code subagents | `workflows/archive_readiness_2026-10-30/`, `complexity_2026-10-30/`, `archive_offerings_2026-12-07/` | subagent records, not committed |
| Figure 1 grading, Figure 2 sourcing, bibliography | `claude-opus-5-5` | Claude Code Workflow scripts | `workflows/figure1_*`, `figure2_*`, `physics_benchmark_alternatives_2026-12-07/`, `commentary_bibliography_2026-12-08/` | workflow records, not committed |
| Commentary figure tables, Figure 1 first-pass grades, readiness profile | `claude-opus-5-5` | Claude Code main session | `workflows/commentary_figure_tables_2026-12-07/` | session transcript, not committed |
| Full-text paper coder | `claude-opus-5-5` (code constant) | never run from this repository | `workflows/model_prompts/metascience_paper_coding/` | none |

## Public summaries of private runs

Runs that hold raw responses, per-record third-party text or draft codings stay in the gitignored
`runs/` folder. Their public summaries are in `docs/`:

| Folder | Run | Published | Kept private |
|---|---|---|---|
| `docs/requery_2026-12-07/` | `analysis/scripts/requery_check.py --with-hf` | comparison table, live counts, summary, 109 request receipts | raw responses, per-metric comparison rows, Hugging Face top-download lists |
| `docs/archive_offerings_2026-12-07/` | web-reading AI agents (`workflows/archive_offerings_2026-12-07/`) | 126 rows with stated volume and source URL | page quotes and notes |
| `docs/ai_ready_audit_2026-12-07/` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | harvest totals, 21 receipts, model-coding summary, validation design | harvested records, frame, model screen, validation sheet |

Receipt URLs were checked for key, token and e-mail parameters; none carried one. Each folder README
names the command, the date and the source file of every number.

## Manifests in `data/provenance/`

| File | Content |
|---|---|
| `release_validation_2026-11-06.json` | Checks recorded on 6 November 2026 for 0.4.0 plus the corrections that became the report of that date (tests, notebooks, report build, re-query) |
| `source_manifest.json` | Original paths and hashes of the files copied in at version 0.3.0 (29 October 2026). Hashes are historical; files changed since are verified by `SHA256SUMS.txt`. Entries for removed paths were dropped on 8 December 2026 and those for restored paths put back on 9 December 2026; moved files carry `moved_from` |
| `ai_readiness_source_hashes.json` | Hashes of the 16 `analysis/ai_readiness` files imported from metascience commit `dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f`; 15 match, the README was rewritten |

## Folder layout before 9 December 2026

On 9 December 2026 the code folders moved under `analysis/` and the manifests under `data/provenance/`
(git history follows each file through `git log --follow`). Paths written before that date keep the
old layout: the hash-pinned manifests and receipts under `data/` (`MANIFEST.json`, `manifest.json`,
`harvest_manifest.json`, the config copies), the dated receipts under `docs/`, the historical `path`
fields of `data/provenance/source_manifest.json`, `data/provenance/release_validation_2026-11-06.json`,
`docs/release_0.5.0.md`, the `CHANGELOG.md` entries up to 0.5.0, and command logs quoted as run in
`workflows/`. They were not edited, so their hashes still hold.

| Path before 9 December 2026 | Path from 9 December 2026 |
|---|---|
| `scripts/` | `analysis/scripts/` |
| `tools/ai_readiness/` | `analysis/ai_readiness/` |
| `standalone/` | `analysis/literature_study/` |
| `integration/metascience_support/` | `analysis/metascience/` |
| `instrument/` | `analysis/instrument/` |
| `notebooks/` | `analysis/notebooks/` |
| `protocols/modality_codebook_v0.1.json` | `analysis/ai_readiness/modality_codebook_v0.1.json` |
| `protocols/README.md` | folded into `analysis/ai_readiness/README.md` |
| `provenance/` | `data/provenance/` |

The semantic-screen codebook (`analysis/ai_readiness/semantic_screen_codebook_v0.1.md`) still names
`protocols/modality_codebook_v0.1.json`. Its text is part of the prompt behind hash `fea5a7ace5f4`, which
the report cites, so it was left unedited; the prompt hash recomputed after the move is unchanged. Read that
path as `analysis/ai_readiness/modality_codebook_v0.1.json`.

## Removed material

After release 0.5.0 the repository was narrowed to the two deliverables. Removed: the proposal-era
figure package and its reference exports and receipts, the targeted evidence table, the protocol of the
full-text adoption study (never run), superseded re-query files and notes written for an Eos Opinion.
All of it is in release 0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507) and in the git
history. The code that downloads, ingests or codes papers, removed on 8 December 2026, was restored on
9 December 2026 (table above). `CHANGELOG.md` lists every path.

## Excluded from the repository

Proposal text, budgets, personnel disclosures, e-mail records, unpublished partner holdings, article
PDFs and full text, credentials and caches. The Commentary manuscript is tracked but `export-ignore`,
so it is not in the release archives.
