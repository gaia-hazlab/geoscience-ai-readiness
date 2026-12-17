# Unreleased

- Rubric: element A1.5 (permission for model training) folded into A1.4, now "Access terms or license, including any
  limit on model training or redistribution" (decision of M. Denolle, 17 December 2026: for open data the license
  answers it; the two had the same code for 29 of 30 datasets). 71 elements. `workflows/rubric_elements_2026-12-11/merge_a1_5.py`
  removes A1.5 and rescores from the existing codes; the 30 removed codes are kept in
  `rubric_elements/review/element_codes_A1.5_merged_2026-12-17.csv`. AI readiness moves by at most 1.2 points
  (STEAD 68.9 to 68.3; observational range now 52 to 68%). Figures, rubric page, report and Commentary numbers updated.
- README and report open with the rubric: the 11 criteria, the coding rule, the scores, and a comparison with Croissant,
  its Responsible AI extension and GeoCroissant 1.0 (`analysis/instrument/rubric_geocroissant_map.csv`).

# 0.7.0 — 2026-12-16

The public list of every record of the audit of records labeled AI-ready, with citations; the report rebuilt on
15 December 2026; two new Commentary references. Zenodo version DOI 10.5281/zenodo.25295562, added to the citation files, the
README and the Commentary after the release.


- Audit of records labeled AI-ready: every record of the frame is now public with a full citation
  (`docs/ai_ready_audit_2026-12-07/records.csv`, `records.bib`; `analysis/scripts/ai_ready_audit_records.py`):
  253 records, 184 coded in scope, each with DOI or URL, the registration agency's citation (243 by DOI content
  negotiation, 10 from OpenAlex) and the in-scope label. Abstracts and per-criterion codes stay unpublished until the
  human validation. `tests/test_audit_records.py` checks that the list reproduces the published counts. Agents
  checked 70 citations in two rounds (`workflows/audit_records_2026-12-15/`): all resolved to the audited work;
  systematic citation errors were fixed for all records and 41 single corrections, each sourced, are in
  `records_overrides.csv`.
- Workflow record of the check of the Commentary's draft sentences on Weigel et al. and Kuznetsov et al.
  (`workflows/commentary_related_work_2026-12-14/`).
- Technical report (dated 15 December 2026): section 12 lists these records and links both files.
- Commentary references: the draft NOAA Data Strategy web page and Giner-Miguelez et al. (2025).

# 0.6.0 — 2026-12-11

The final coding of the readiness rubric behind Commentary Figures 1 and 2, the technical report rebuilt around it, and
the repository reorganization of 9 December 2026 (next section).

Rubric coding (`workflows/rubric_elements_2026-12-11/`, `paper/jgrmlc_commentary/figures/data/rubric_elements/`):

- Each criterion A1 to B7 is split into the elements its wording names, 72 in all (`analysis/instrument/rubric_elements.csv`,
  approved by M. Denolle on 11 December 2026). Each element of 30 datasets (9 curated observational sets, 21 simulation
  sets) is coded 1 (stated specifically, with verbatim quote, source and location), 0, N/A or U by 221 Claude Opus 5.5
  agents (source registry, three coders, resolver, skeptic, quote checker, 11 calibration judges), and the elements
  calibration raised to 1 were quote-checked again by 15 agents (20 kept, 2 reverted). Final codes: 1124 / 659 / 373 / 4.
- Criterion share = elements coded 1 / elements coded 1 or 0; A and B are unweighted means of the shares; AI readiness
  = (A + B) / 2. Figures 1 and 2 are drawn from these shares (Figure 2 axis 40% to 80%; Cook Inlet DAS shown as
  offshore fiber). Superseded and kept for comparison: the 0/1/2 documentation codes of 10 December 2026
  (`figure1_rubric.csv`, `figure2_rubric_simulations.csv`) and the percent grades of 7 December 2026.
- `check_figures.py` checks that every element is coded, every 1 has a quote and a registered source, and the scores
  recompute from the codes. Distilled agent logs (task text, every URL fetched, tokens, cost) are in
  `rubric_elements/review/logs_<run>/` (`workflows/distill_agent_transcripts.py`); full transcripts stay off the record.
- `docs/rubric/index.html` (`pixi run -e report rubric-page`, `analysis/scripts/build_rubric_page.py`): the rubric,
  every coded element with quote and source, and weight sliders.

Technical report (`docs/report/ai_readiness_solid_earth.html`, dated 11 December 2026):

- New section 7 on the rubric coding (`analysis/scripts/report_rubric.py`): elements, codes, the aggregation with a
  worked example, the protocol with what each step changed, Figures 13 and 14, all 30 scores, file map. Later sections
  renumbered; the limitation "the instrument has not been applied" is replaced.
- Section 12 lists every work analyzed (253 entries) with BibTeX (`analysis/scripts/report_bibliography.py`), from
  `docs/bibliography_2026-12-11/references.bib`, built by `workflows/report_bibliography_2026-12-11/` (32 agents:
  each entry resolved from Crossref, DataCite, arXiv or the page, then checked by a second agent; 38 corrected).
- GAIA HazLab header (logo in `analysis/assets/`) and the Commentary teaser under the title; the teaser names the
  criteria and the 72 elements. `tests/test_report_transparency.py` expects 14 figures and compares author names
  without diacritics.

Records and repository:

- `docs/session_records_2026-12-11/`: activity, workflow launches and cost of the four Claude Code sessions
  (`analysis/scripts/distill_session.py`), with a cost breakdown ($1,080 at API list prices as of 11 December 2026). Verbatim messages are
  kept only in the ignored `private/` folder.
- `analysis/scripts/README.md` maps every script to what it produced; reader notes added to `analysis/metascience/`,
  `analysis/ai_readiness/` and `analysis/instrument/` READMEs; pixi tasks `rubric-page` and `checksums`.
- Removed: seven unused functions of the 0/1/2 figure in `make_figures.py` (outputs unchanged byte for byte).
- Version 0.6.0 in `pixi.toml`, `pyproject.toml`, `CITATION.cff`, `citation.bib`, `.zenodo.json`. Released 11 December
  2026; Zenodo version DOI 10.5281/zenodo.25106843, added to the citation files, the README and the Commentary after the release.

# Reorganization of 9 December 2026 (released in 0.6.0)

The repository now holds the two deliverables (the JGR: Machine Learning and Computation Commentary and the
technical report), the code and frozen data behind them, and every script that downloads, ingests or codes
papers. Material removed below is in release 0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507) and in
the git history.

Moved on 9 December 2026, with `git mv` so that `git log --follow` keeps each file's history: the repository now
has six folders (`paper/`, `docs/`, `data/`, `analysis/`, `workflows/`, `tests/`) plus root files. Every code
folder moved under `analysis/`, and the provenance manifests under `data/`:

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

What changed with the moves:

- Path constants: scripts in `analysis/scripts/` find the repository root two levels up (`parents[2]`), and
  `analysis/scripts/keyword_series/` three levels up. Module loads, notebook paths and `PYTHONPATH` entries name
  `analysis/` instead of `tools/`.
- `pyproject.toml` installs `ai_readiness` from `analysis/ai_readiness`; the `ai-readiness` command is unchanged.
  `pixi.toml` tasks, `analysis/scripts/check_offline.py` suites, `.gitattributes`, `.gitignore`, the README files,
  `docs/provenance.md`, `docs/commentary_data_availability.md`, `THIRD_PARTY_NOTICES.md` and the source cells of the
  four notebooks name the new paths. The modality-codebook test reads the file from the package folder.
- The semantic-screen codebook still names `protocols/modality_codebook_v0.1.json`. Its text is part of the prompt
  behind hash `fea5a7ace5f4`, so it was not edited; the hash recomputed after the move is unchanged.
  `analysis/ai_readiness/README.md` and `docs/provenance.md` say so.
- Hash-pinned manifests, receipts and config copies keep the old paths, as do `docs/release_0.5.0.md`, the command
  logs quoted as run in `workflows/`, and the entries below. `data/README.md` (new) and `docs/provenance.md` give
  the old-to-new table.
- `docs/report/ai_readiness_solid_earth.html` was rebuilt; only path text changed.

Restored on 9 December 2026 (95 of the 151 files first removed), on the owner's instruction that the scripts that
download, ingest and code papers, and the whole analysis behind the report and Commentary figures, stay in the
repository:

| Path | Files | What it is |
|---|---|---|
| `integration/metascience_support/` | 59 | Snapshot of Denolle-Lab/metascience-and-AI at `dc19d45`: DOI selection, Nature and Wiley full-text download, PDF queue, JATS conversion, the Claude paper coder (`code_papers.py`), coding checks, codebooks and schemas. Python code unchanged; one run id in the version history of `agents/coder/CODEBOOK.md` was replaced on 8 December, now recorded in its `SOURCE_MANIFEST.json`; keys come from the environment or a local file outside the repository (`tools/keys.py`), none is included |
| `tools/ai_readiness/`: `adapter.py`, `__main__.py`, `plot_report.py`, `annotation.schema.json`, `cohort_protocol.example.json`, `endpoint_protocol.example.json`, `tests/test_adapter.py`, `tests/test_plot_report.py` | 8 | The offline `ai-readiness` command: import, bind selections, sample, annotate, report, plot. Unchanged |
| `standalone/annotation.schema.json` | 1 | Annotation contract of the standalone `template` and `report` steps. Unchanged |
| `legacy/community_demand/collect_openalex.py`, `assemble_analysis.py` | 2 | Now `scripts/keyword_series/`. Only the path constant changed, to read and write `data/openalex_keyword_series/2026-10-21/` |
| the other 25 `legacy/community_demand/` files | 25 | Now in `data/openalex_keyword_series/2026-10-21/`, bytes unchanged: raw keyword and need-query responses, the twenty-work need sample, its coding, the screening summary and growth metrics |

Added on 9 December 2026: `workflows/`, the producers of every analysis behind the report and the Commentary figures that AI
agents ran rather than a script. It holds five Claude Code Workflow scripts with their inputs (Figure 1 adversarial review,
two rounds of Figure 2 archive volumes, the simulation benchmark screen, the Commentary bibliography), the prompts sent to 11
subagents (archive, benchmark and simulation-corpus sizes on 30 October; five complexity tables and their sourcing protocol on
30 October; archive offerings on 7 December), the main-session commands that wrote or corrected the agent tables and the
Commentary figure tables, the 6 and 10 November edits of the archive tables, and the ScienceBase sweep script. Each folder
README gives date, model, inputs, outputs, human check and rerun steps; `workflows/README.md` indexes every report and figure
input by producer and lists what has no surviving record. Prompts and scripts are verbatim from the session records except for
local paths, run ids and one person's name. `README.md`, `docs/README.md`, `docs/provenance.md` and
`docs/commentary_data_availability.md` (new Producer column) link to it.

Added on 9 December 2026: `workflows/model_prompts/`, the prompts the analysis code sends to Claude through the API, written
by `analysis/scripts/export_model_prompts.py` from the code's own prompt builders (DAS abstract screen, AI-ready audit, and the
full-text paper coder of `analysis/metascience/`, never run here), with request parameters, model and receipts per run;
`tests/test_model_prompts.py` checks the files against the code and the prompt hashes `fea5a7ace5f4…` and `21894a44…`
against the receipts. The batch receipts of the DAS retest (`docs/das_screen_checks_2026-11-06/second_batch/`) and of the
audit coding (`docs/ai_ready_audit_2026-12-07/screen/`) were copied unchanged from the gitignored run folders. A "Models
used" table was added to `README.md` and `docs/provenance.md`. The usage lines of `semantic_screen.py` and
`readiness_audit.py` now say `PYTHONPATH=analysis` (module docstrings, not part of any prompt; both hashes recomputed
unchanged). `.gitignore` also ignores `.pixi` as a symlink.

Review of PR #8 (9 December 2026):
- `analysis/scripts/keyword_series/collect_openalex.py` and `assemble_analysis.py` require `--out` and refuse any folder
  under `data/`; `assemble_analysis.py` reads `--inputs` (default the frozen 2026-10-21 folder). With the default inputs it
  rebuilds the five derived files of that folder byte for byte.
- `workflows/archive_offerings_2026-12-07/sciencebase_sweep.py`: `curl` follows redirects and stops after 60 s.
- Checks trimmed: `pixi run check` runs three suites; the two `analysis/metascience/` suites (full-text coder, never run
  here) moved to `pixi run check-snapshot`. `prompts-check` (`export_model_prompts.py --check`) joined `pixi run all`, and
  `tests/test_model_prompts.py` keeps only the hash and model assertions (3 tests). CI runs `pixi run all` on Linux and the
  figure and report rebuild on macOS, instead of everything on both.

Also on 9 December 2026:

- `scripts/build_works_index.py` writes the abstract-free `works_index.jsonl` of the DAS harvest. Run on the private
  `works.jsonl` it reproduces the committed `data/semantic_screen/das_topic_2026-10-29/works_index.jsonl` byte for byte.
  That folder has a README with its producers.
- `scripts/keyword_series/fetch_raw_responses.py` downloads again every OpenAlex query whose URL is recorded in the
  keyword-series and `data/openalex/2026-10-21/` query files, into a new folder; it refuses `data/`. Offline test in
  `tests/test_fetch_raw_responses.py`.
- `workflows/platform_counts_2026-10-30/` records the two runs of `scripts/platform_readiness_counts.py` and the four `cp`
  commands behind the platform and simulation count files in `docs/archive_readiness_2026-10-30/` (hashes equal the run
  outputs).
- `scripts/check_offline.py` (and so `pixi run all` and CI) also runs the two `integration/metascience_support` suites
  (70 and 61 tests) from that folder, with `METASCIENCE_KEYS` set to a nonexistent path.
- `data/semantic_screen/das_topic_2026-10-29/harvest_config.json`: the opening clause of `frame.definition` reworded to
  "Topic frame for the DAS adoption measurement:"; its hash in that folder's `MANIFEST.json` updated. No other change.
- `.gitignore`: the `provenance_manifest.json` that `assemble_analysis.py` writes into the keyword-series folder is ignored,
  so `update_checksums.py` cannot pick it up.

Still removed (56 tracked files):

| Path | Files | What it was |
|---|---|---|
| `legacy/README.md`, `legacy/targeted_evidence/` | 5 | Folder note (replaced by the README in `data/openalex_keyword_series/2026-10-21/`) and the hand-curated proposal evidence table with its assembler; it neither ingests nor codes papers and no deliverable reads it |
| `reference/` | 19 | Proposal draft figure exports of 20, 21 and 23 October 2026 |
| `src/aidatasets_figures/` | 9 | Proposal Fig. 2B DAS-activity figure and schematics (package, CLI `aidatasets-figures`, snapshot) |
| `scripts/build_das_activity_figure.py`, `scripts/build_figure_examples.py` | 2 | Wrappers over `aidatasets_figures` |
| `tests/test_das_activity.py`, `tests/test_portability.py` | 2 | Tests of `aidatasets_figures` |
| `requirements-tested.txt` | 1 | Pins of the October proposal-figure environment; `pixi.lock` supersedes it |
| `protocols/Literature_Modality_Study_Protocol_2026-10-21.txt`, `protocols/study_design_config_v0.1.json`, `protocols/Readiness_Claims_Verified_References_2026-10-21.json` | 3 | Protocol, allocation config and reference list of the full-text adoption study, which was never run |
| `provenance/original_source_hashes.json`, `installed_figure_comparison_2026-10-29.json`, `v0.1.0_release_validation.json`, `v0.1.0_reproduction_comparison.json`, `v0.2.0_release_validation.json`, `release_validation_2026-10-29.json`, `release_validation_2026-10-30.json` | 7 | Receipts for the proposal figures and releases 0.1.0 to 0.4.0 |
| `docs/archive_readiness_2026-10-30/requery_2026-10-30.md`, `requery_2026-10-30_summary.json` | 2 | Re-query superseded by 2026-11-06 (the report reads the newest) and 2026-12-07 |
| `docs/complexity_2026-10-30/eos_guidelines.json`, `eos_evidence_brief.md`, `SUMMARY.md` | 3 | Notes for the abandoned Eos Opinion |
| `docs/frame_resolution_2026-10-29/` | 2 | Journal-source lookups for a frame that was never frozen |
| `docs/release_0.4.0.md` | 1 | Preparation note for the unpublished 0.4.0 |

Moved, bytes unchanged:

| From | To |
|---|---|
| `legacy/community_demand/annual_title_abstract_article_review_counts.csv` | `data/openalex_keyword_series/2026-10-21/` |
| `legacy/community_demand/queries_primary.json` | `data/openalex_keyword_series/2026-10-21/` |
| `legacy/community_demand/queries_secondary.json` | `data/openalex_keyword_series/2026-10-21/` |
| `legacy/community_demand/das_ml_article_review.json` | `data/openalex_keyword_series/2026-10-21/` |

The new folder has a README (queries, derivation of the CSV, the scripts, caveat) and a `MANIFEST.json` of SHA-256
hashes of all 29 data files. On 9 December 2026 `scripts/keyword_series/assemble_analysis.py`, rerun on a scratch
copy, rewrote the CSV and the four other derived files byte for byte.
`scripts/build_report.py`, `notebooks/01_das_semantic_screen.ipynb` and the `scripts/explore_das_semantic.py`
docstring read the new path.

Build and configuration:

- `pixi.toml`: task `figures` removed; `readiness-help` (removed on 8 December, restored on 9 December) stays, and
  `all` is `verify`, `check` and `readiness-help`; `reportlab`, `pillow` and `poppler` dropped from the default dependencies (`pillow` still arrives through matplotlib).
- `pixi.lock`: the packages that only those removals pulled in (reportlab, rlpycairo, pycairo, freetype-py,
  poppler, poppler-data, libcurl, nss, nspr and their own dependencies) are pruned from every environment,
  and `reportlab` is gone from the editable package's `requires_dist`. Every other pin is unchanged. The
  lock was pruned offline, not re-solved; `pixi lock --check --offline` reports it up to date.
- `pyproject.toml`: one package, `ai_readiness`; console script `aidatasets-figures` and the `reportlab` dependency
  removed. The console script `ai-readiness` was removed on 8 December and restored on 9 December; the lock is
  unaffected (console scripts are not recorded in `pixi.lock`).
- CI (`.github/workflows/checks.yml`) also runs `commentary-figures-check` and rebuilds the report in the
  `report` environment, and on macOS fails if the rebuilt `docs/report/` differs from the committed one.
- `scripts/check_offline.py` no longer puts `src/` on `PYTHONPATH`.
- `.gitattributes`: `.claude/` is `export-ignore` (kept tracked), and `-text` for the CSVs in
  `data/openalex_keyword_series/2026-10-21/` so their CRLF bytes, pinned in `MANIFEST.json`, are never normalized.
- Report wording: the re-query table row "DAS yearly counts (Fig. 2B input)" is now "DAS title/abstract counts
  per year", and the `pixi run all` comment no longer mentions the original figures. `scripts/requery_check.py`
  drops "Fig. 2B" from its docstring and markdown heading. Frozen re-query records in `docs/` keep their wording.
- `provenance/source_manifest.json` drops the entries for removed paths (80 on 8 December; 35 of them back on
  9 December, the 8 toolkit files and the 27 keyword-series files, the latter with `moved_from`) and restores its
  pointer to the metascience snapshot's own manifest. `provenance/ai_readiness_source_hashes.json` is back to its
  0.5.0 list of 16 files with a note: 15 match, the README was rewritten. Hashes of kept entries are unchanged
  (historical).

Documentation:

- `README.md` rewritten around the two deliverables: what the report and the Commentary are, an evidence-status
  table (which results are model coding not yet validated by a person), the contents of the folders that remain,
  "Reproduce the Commentary figures", "Rebuild the report", citation and licensing. The sections on the proposal
  figure and the broader literature study are gone.
- New `docs/commentary_data_availability.md`: every number and claim in `paper/jgrmlc_commentary/manuscript.tex`
  mapped to file and field, marked as script, agent or model output, with four claims that have no source in the
  repository.
- New `docs/README.md`: index of the evidence folders and the `<topic>_<date>` naming rule.
- `docs/provenance.md` rewritten: frozen inputs, DAS counts, public summaries of private runs, manifests, and where
  removed material is. The history of the proposal figures is dropped.
- `docs/semantic_scan_workflow_2026-10-29.md` cut to the method record of the DAS screen: journal-frame candidates,
  the proposal-figure plan, the full-text tier and the state of 29 October before the run are gone; the keyword
  baseline points to `data/openalex_keyword_series/2026-10-21/`.
- `tools/ai_readiness/README.md`, `standalone/README.md` and `protocols/README.md` describe only what the folders
  now hold, including the restored `ai-readiness` command and annotation schemas. `THIRD_PARTY_NOTICES.md` covers
  the 16 files copied from metascience-and-AI, the license boundary of `integration/metascience_support/` and the
  keyword-series sample.
- `docs/complexity_2026-10-30/README.md`: rows for the removed Eos and summary files dropped; the sourcing note says
  which values AI agents read and which a coordinating agent re-read. `docs/archive_readiness_2026-10-30/README.md`:
  the files table lists the 2026-11-06 re-query instead of the removed 2026-10-30 one, and agent and proposal wording
  is replaced. `docs/ai_ready_audit_2026-12-07/README.md` names the scripts that wrote `coding_summary.json` and
  `validation_design.json`. `docs/figure_style.md` is retitled. JSON data files in these folders are unchanged.
- `CITATION.cff` abstract and `.zenodo.json` description no longer mention the unrun study in `protocols/`;
  version fields stay 0.5.0.

# 0.5.0 — 2026-12-08

- Audit of records labeled AI-ready (`scripts/ai_ready_audit_*.py`, `tools/ai_readiness/readiness_audit.py`
  with codebook v0.1): DataCite and OpenAlex harvest of 7 December 2026, a frame of 253 records, model
  coding of what each record states against criteria A1 to B7, and a blind validation sheet of 40 records
  drawn in five strata. All shares from this coding are model coding, not validated, until the human
  sheet is returned. Harvest totals, coding summary
  and validation design in `docs/ai_ready_audit_2026-12-07/`.
- Live re-query of 7 December 2026 (`scripts/requery_check.py --with-hf`, without `--publish`), summary in `docs/requery_2026-12-07/`:
  2025 ML share 4.01% of all fields and 5.18% of Earth and environmental science (frozen: 4.02% and
  5.03%); DataCite records mentioning AI-ready 812 (frozen 707); OpenAlex subfield counts changed
  because OpenAlex reclassified works.
- Archive offerings of 7 December 2026: what each archive offers or plans under an AI-ready or
  analysis-ready label (programs, datasets, formats, access), with source quotes. Summary in
  `docs/archive_offerings_2026-12-07/`.
- JGR: Machine Learning and Computation Commentary in `paper/jgrmlc_commentary/`. The manuscript
  text (`manuscript.md`, `manuscript.tex`, `references.bib`, `agu-template.tex`, `build.sh`, AGU class
  and style files) is `export-ignore` in `.gitattributes`: it is not in the GitHub source archive that
  Zenodo deposits, nor in `scripts/build_release.py` packages. Figure code, figure data and grade
  tables in `paper/jgrmlc_commentary/figures/` are in the release, because the Commentary cites them.
- Bibliography: the 32 entries of `references.bib` were fetched from DOI registries, arXiv or the
  cited page and checked field by field on 8 December 2026. The file stays out of the archive (above).
- Commentary figures (`figures/make_figures.py`): text sized for print at 6.5 in wide (Figure 1 row
  labels 14 pt, smallest text about 10 pt; Figure 2 labels and ticks 13 pt, legend 12 pt), white
  background, Figure 2 legend in two rows below the plot, and final exports (`--final`) without the
  DRAFT stamp. Pixi tasks `commentary-figures` and `commentary-figures-check`.
- Proposal-specific wording removed before archiving (8 December 2026): a drafted proposal paragraph
  and section references in `legacy/targeted_evidence/` (script, CSV, JSON), and review-comment labels
  in `standalone/` and `docs/semantic_scan_workflow_2026-10-29.md`. Evidence rows, sources and quotes
  are unchanged; details in `docs/provenance.md`. The Commentary folder's README (drafting checklist)
  is now `export-ignore`.
- `scripts/overleaf_sync.py` replaces the `git subtree` script (`overleaf_sync.sh`, removed). It keeps
  a private clone of the Overleaf project in `.git/overleaf/`, merges Overleaf edits and committed
  local changes three-way, and pushes to Overleaf only as a fast-forward (Overleaf refuses force
  pushes). If the same lines changed on both sides it stops and changes nothing. Usage in
  `paper/jgrmlc_commentary/OVERLEAF_SYNC.md`.
- Claude Code plugin `gaia-overleaf-bridge` (an `overleaf-publisher` agent, sync, compile and
  bibliography checks) moved to gaia-hazlab/gaia-skills (`community-plugins/gaia-overleaf-bridge`). `.claude/settings.json`
  installs it at project scope from the branch `add-gaia-overleaf-bridge` until that pull request merges. The in-repo copy under `plugins/overleaf-bridge/` was removed.
- `scripts/update_checksums.py` honors `export-ignore` (files left out of the archive are not
  listed in `SHA256SUMS.txt`) and skips `.claude/`; `scripts/build_release.py` honors the same rule.
- Version 0.5.0 in `pyproject.toml`, `pixi.toml`, `CITATION.cff`, `citation.bib`, `.zenodo.json`
  (now filed under the gaia-hazlab Zenodo community), README and `aidatasets_figures`. DOI added
  after archiving.

# 0.4.x corrections — 2026-11-06 (included in 0.5.0)

- Report figures, 2026-11-10: tick and axis labels raised from 8-8.5 pt to 11 pt (a leftover
  setting in `figure_style.py` had kept them small), annotation and legend floor 11 pt, source
  notes 10 pt. Figures 7 and 9 now stack their panels and Figure 5 is narrower, so no figure
  exports wider than about 9.5 inches and none is shrunk more than about 1.5 times in the report
  column. No data changed.
- Report section 11, 2026-11-10: references and data sources built from the tables' source fields
  (archives, whole-record copies, benchmarks, simulation corpora, query services, and every paper
  behind an evidence row, with row ids). All 88 DOIs resolve in the DOI handle API. Tests check that
  every archive source is linked and that every author-year citation in the text has an entry.
- Review fixes, 2026-11-10 (Copilot review of PR 4): the OpenAlex key is joined with `?` when a
  URL has no query string (`with_key`); `das_screen_checks.py` returns None instead of dividing
  by zero on empty inputs and counts screen rows with no harvested text
  (`screen_rows_without_text`, 0 in every year) instead of raising KeyError; the
  `ml_share_abstract_counts.py` docstring states the optional key. Frozen DAS numbers unchanged.
- ERA5 volumes, 2026-11-10 (`docs/archive_readiness_2026-10-30/archives.json`): both ERA5 volume
  rows re-read in their source text. The ECMWF "about 10 PB" covers ERA5-complete and
  ERA5.1-complete raw output on the MARS tape archive and may include ERA5-Land; the ARCO-ERA5
  README's "about 5 PB" is marked likely stale. 14 of the 20 archive rows are still not checked
  in their source text.
- Archive shares: curated benchmarks and whole-record copies are separate
  (`analysis_ready_copies.json`). Row labels now name their denominators, and benchmarks
  are matched to them. Seismology uses the 1.3 PB of EarthScope, NCEDC and SCEDC data in
  Ni et al. (2025). The "ERA5 20%" comparison and "six orders of magnitude" are withdrawn.
- ML rate: numerator and denominator limited to articles with an abstract
  (`scripts/ml_share_abstract_counts.py`).
- DAS: `scripts/das_screen_checks.py` adds a same-denominator keyword comparison, bounds,
  test-retest (second batch, $4.46) and frame drift. Labels remain unvalidated.
- Power laws: 11 "never tested" rows split into 7 not tested and 4 unknown; report lists the
  tests behind the 13 tested rows.
- Report: every figure follows a method statement with input hashes, and the build refuses a
  figure without one. New sections on how the report was produced and on changes. Overclaims
  withdrawn; typed numbers computed.
- `requery_check.py --publish` writes the dated summary; `requery-live` includes Hugging Face.
  `scripts/update_checksums.py` regenerates SHA256SUMS. Contact address removed from the API
  User-Agent. pixi workspace version set to 0.4.0.

# 0.4.0 — 2026-10-30 (prepared; not yet published)

- Restyled all eleven report figures for Earth scientists, with larger typography,
  shared ocean/ochre/moss palette, vector PDF exports and clearer evidence headings.
- Figure 9 retains `n =` annotations; its source note explicitly defines the counts
  as metadata saying AI-ready/ML-ready, not the denominator of the ML percentage.
- Prepared version metadata, reproducible release packaging and refreshed checksums.

- Added `docs/complexity_2026-10-30/`: a scoping note and four sourced tables on
  how complex the geosciences are (power-law exponents and tests, data
  dimensionality, minimal coupled PDE counts, unobserved drivers of outcomes).
- Added `scripts/complexity_tables.py` (offline validator of the sourcing rules),
  `scripts/complexity_figures.py` (two figures) and
  `tests/test_complexity_tables.py`. SHA256SUMS extended to the new files.
- Added `ai_evidence.json` (AI successes and limitations along the four complexity
  axes), `readiness_profile.json` (per-discipline profile citing row ids, never
  summed), `eos_guidelines.json` and `eos_evidence_brief.md` (a fact sheet, not a
  draft: Eos bars AI-written proposals and articles). The validator checks the
  profile; `complexity_figures.py` adds figure 3, the profile.
- Report: new section 6 "Why the geosciences are hard, and why that suits AI"
  (figures 10 to 12, AI-evidence table, profile); Methods, Reproducibility and
  Limitations renumbered to 7 to 9 and extended. New notebook
  `notebooks/04_complexity_and_readiness.ipynb`.


- Standalone harvester 0.3.0: `frame.kind: "topic"` harvests a quoted
  title/abstract phrase per year (AI/ML terms refused in the phrase); manifests,
  plans and sample designs label the frame kind and population. Added
  `standalone/config.das_topic.json`, the DAS topic frame for the DAS adoption measurement.
- New `ai_readiness.semantic_screen`: abstract-level semantic screen through the
  Claude API Message Batches (prepare, pilot, submit, collect, aggregate,
  validation-sample, validate, plot) with `semantic_screen_codebook_v0.1.md`.
  Rows are screening evidence with model, prompt hash and cost recorded; missing
  abstracts and failed answers stay `unclear`. The client is imported only by
  the commands that call it; `pilot` and `submit` need `--execute`.
- Optional `semantic` extra and pixi environment (anthropic 1.x) with DAS tasks;
  the default environment is unchanged.
- Ran the DAS path on 29 October 2026: 1,423 works harvested, 1,264 abstracts
  screened (batch msgbatch_01HdBu5onQdhwxu6adW2ZjqL, $4.48). Results are
  unvalidated and live in the gitignored `runs/` folder; the summary and the
  validation instructions are in `docs/semantic_scan_workflow_2026-10-29.md`.
- `validate` reads coder spreadsheets (CSV) and reports design-weighted
  precision and recall.
- Added `scripts/explore_das_semantic.py`, four exploratory draft plots of the
  DAS screen.
- Domain-level AI-readiness assessment (2026-10-30): `scripts/platform_readiness_counts.py`
  (DataCite, Hugging Face, OpenAlex; ML, AI-ready, simulation and ML-surrogate counts),
  sourced archive, benchmark and simulation-corpus volumes in
  `docs/archive_readiness_2026-10-30/`, and `scripts/archive_readiness_figures.py` (seven figures).
- Reproducibility: `scripts/requery_check.py` verifies frozen-snapshot hashes offline and
  re-queries OpenAlex, DataCite and the DAS series live against the frozen counts.
  The DAS screen outputs are frozen in `data/semantic_screen/das_topic_2026-10-29/`
  (no abstracts); `scripts/explore_das_semantic.py` now reads them there.
- Notebooks `notebooks/01`-`03` and the HTML technical report
  `docs/report/ai_readiness_solid_earth.html` (`scripts/build_report.py`), with an
  opt-in pixi `report` environment (nbclient, nbformat, ipykernel).
- Added a pixi environment (`pixi.toml`, `pixi.lock`) for macOS and Linux with
  tasks for verification, the offline test suites, figures, the instrument
  builder and the standalone dry run. Poppler is now provided by the environment.
- Continuous integration runs through pixi.
- README updated with pixi instructions and the repository location.
- SHA256SUMS regenerated to cover the new and edited files. Analysis code,
  frozen inputs and reference figures are unchanged.

# 0.3.0 — 2026-10-29

- Repackaged all identified AI-readiness analysis components: current metascience
  extension, standalone harvester, task-conditioned instrument/builder, original
  protocol, optional retrieval/semantic support and historical exploratory code.
- Added source manifests, clear executed/planned/historical boundaries, offline
  verification commands and fresh validation. No new scientific result generated.
- Both figure and readiness modules now install from the root pyproject, with
  command-line entry points; the core analysis modules remain unchanged.
- Software distribution renamed geoscience-ai-readiness; figure module name kept.
- Updated release citation metadata without inventing a DOI or repository URL.
- No author proposal document, source repository, private corpus, credentials or
  partner inventory modified or included.

# Changelog

## 0.2.0 — 2026-10-23

- Redesign DAS absolute counts as bars and worldwide-normalized activity as a line.
- Add explicit units, compact headings and readable direct values.
- Retain all six frozen annual observations, source hashes and zero baselines.
- Preserve version 0.1.0 reference artwork and the original release ZIP.

## 0.1.0 — 2026-10-23

- Collect the October 20 conceptual figure generators and October 21 DAS activity
  generator with their frozen aggregate inputs and reference outputs.
- Add a portable offline CLI, Python project metadata, citation files and CI.
- Validate both OpenAlex raw-data hashes and reject missing/invalid series.
- Include the 16 unchanged `ai_readiness` study files and their synthetic tests.
- Record which figures appear in PD v14 and which are historical or unrun.

This is a prepared local release, not a claim of public GitHub/Zenodo publication.
