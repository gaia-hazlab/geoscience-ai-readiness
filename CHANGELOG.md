# Unreleased

The repository now holds the two deliverables (the JGR: Machine Learning and Computation Commentary and the
technical report) and the code and frozen data behind them. Material removed below is in release 0.5.0 on
Zenodo (https://doi.org/10.5281/zenodo.24990507) and in the git history.

Removed (151 tracked files):

| Path | Files | What it was |
|---|---|---|
| `integration/metascience_support/` | 59 | Snapshot of Denolle-Lab/metascience-and-AI (paper downloaders and coders); neither deliverable used it |
| `legacy/` (all but the 4 moved files below) | 32 | October 2026 community-demand series, need samples, targeted evidence, `assemble_analysis.py`, `collect_openalex.py` |
| `reference/` | 19 | Proposal draft figure exports of 20, 21 and 23 October 2026 |
| `src/aidatasets_figures/` | 9 | Proposal Fig. 2B DAS-activity figure and schematics (package, CLI `aidatasets-figures`, snapshot) |
| `scripts/build_das_activity_figure.py`, `scripts/build_figure_examples.py` | 2 | Wrappers over `aidatasets_figures` |
| `tests/test_das_activity.py`, `tests/test_portability.py` | 2 | Tests of `aidatasets_figures` |
| `requirements-tested.txt` | 1 | Pins of the October proposal-figure environment; `pixi.lock` supersedes it |
| `protocols/Literature_Modality_Study_Protocol_2026-10-21.txt`, `protocols/study_design_config_v0.1.json`, `protocols/Readiness_Claims_Verified_References_2026-10-21.json` | 3 | Protocol, allocation config and reference list of the full-text adoption study, which was never run |
| `standalone/annotation.schema.json` | 1 | Schema of the unrun annotation step |
| `tools/ai_readiness/`: `adapter.py`, `__main__.py` (CLI `ai-readiness`), `plot_report.py`, `cohort_protocol.example.json`, `endpoint_protocol.example.json`, `annotation.schema.json`, `tests/test_adapter.py`, `tests/test_plot_report.py` | 8 | Metascience literature-study toolkit; `core.py`, `semantic_screen.py`, `readiness_audit.py`, their codebooks and tests stay |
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

The new folder has a README (queries, derivation of the CSV, caveat) and a `MANIFEST.json` of SHA-256 hashes.
`scripts/build_report.py`, `notebooks/01_das_semantic_screen.ipynb` and the `scripts/explore_das_semantic.py`
docstring read the new path.

Build and configuration:

- `pixi.toml`: tasks `figures` and `readiness-help` removed; `all` is `verify` and `check`; `reportlab`, `pillow`
  and `poppler` dropped from the default dependencies (`pillow` still arrives through matplotlib).
- `pixi.lock`: the packages that only those removals pulled in (reportlab, rlpycairo, pycairo, freetype-py,
  poppler, poppler-data, libcurl, nss, nspr and their own dependencies) are pruned from every environment,
  and `reportlab` is gone from the editable package's `requires_dist`. Every other pin is unchanged. The
  lock was pruned offline, not re-solved; `pixi lock --check --offline` reports it up to date.
- `pyproject.toml`: one package, `ai_readiness`; console scripts `aidatasets-figures` and `ai-readiness` and the
  `reportlab` dependency removed.
- CI (`.github/workflows/checks.yml`) also runs `commentary-figures-check` and rebuilds the report in the
  `report` environment, and on macOS fails if the rebuilt `docs/report/` differs from the committed one.
- `scripts/check_offline.py` no longer puts `src/` on `PYTHONPATH`.
- `.gitattributes`: `.claude/` is `export-ignore` (kept tracked), and `-text` for the moved CSV so its CRLF bytes, pinned in
  `MANIFEST.json`, are never normalized.
- Report wording: the re-query table row "DAS yearly counts (Fig. 2B input)" is now "DAS title/abstract counts
  per year", and the `pixi run all` comment no longer mentions the original figures. `scripts/requery_check.py`
  drops "Fig. 2B" from its docstring and markdown heading. Frozen re-query records in `docs/` keep their wording.
- `provenance/source_manifest.json` drops the 80 entries for removed paths and records `moved_from` for the 4
  moved files; `provenance/ai_readiness_source_hashes.json` lists the 8 removed toolkit files under
  `removed_2026-12-08`. Hashes of kept entries are unchanged (historical).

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
  now hold. `THIRD_PARTY_NOTICES.md` lists the files copied from metascience-and-AI that remain.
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
