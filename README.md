# Measuring the AI readiness of the geosciences: technical report, data and toolkit

**Version 0.7.0 · December 16, 2026** · Marine Denolle, University of Washington.

This repository holds the code, frozen data and agent records behind a Commentary on AI readiness in the
geosciences and its companion technical report. Every number in both traces to a file here.

## The rubric

Two questions for any dataset: is it **ready for analysis** (A1 to A4, for any use), and is it **ready for training a
model** for the use its authors state (B1 to B7)? Each criterion splits into elements, 71 in all
([analysis/instrument/rubric_elements.csv](analysis/instrument/rubric_elements.csv)); the
[rubric page](https://gaia-hazlab.github.io/geoscience-ai-readiness/rubric/) lists them with every coded dataset.

| | Criterion | The documentation states | Elements | Croissant / GeoCroissant field |
|---|---|---|---|---|
| A1 | Provenance and permission | source, version, identifier, license (including any limit on training), redistribution, processing trace | 6 | mostly (license, version, citation); none for upstream redistribution |
| A2 | Comparability | units, time base, coordinates, instrument response, resolution, uncertainty, transformations, origin | 8 | partly (CRS, resolution, instrument) |
| A3 | Quality and gaps | quality flags, gaps, fill values, detection limits, exclusions, effect of cleaning | 6 | partly (missing data) |
| A4 | Structure and access | data dictionary, axes, units in files, keys, manifest, loader | 6 | yes (Croissant's purpose) |
| B1 | Diversity and independence | independent events, sites, regions, time span, dependence, coverage | 8 | partly (spatial and temporal coverage) |
| B2 | Distribution | input and target distributions, rare conditions, imbalance, sampling policy, shifts | 8 | partly (sampling strategy, biases) |
| B3 | Noise | measurement and processing uncertainty, what counts as signal and noise for the use | 4 | **no** |
| B4 | Augmentation | each transformation, its justification, a test that targets survive | 3 | **no** |
| B5 | Labels or learning structure | target definition, label provenance, consistency, uncertainty, negatives; self-supervised and pseudo-label items | 10 | partly (annotation protocol) |
| B6 | Dimensionality and scale | sample shape, resolution, independent samples, reduction, compute at scale | 6 | partly (shape, resolution) |
| B7 | Domain partition | the split, its grouping unit, leakage protection, test type, within-domain versus transfer results | 6 | **no** |

Each element is coded **1** (stated specifically enough that another team could check it, with a verbatim quote and its
source), **0** (absent or only mentioned), **N/A** (does not apply to the stated use) or **U** (source unreachable). A
criterion's score is the share of its applicable elements coded 1; A and B are the means of their criteria; AI readiness
= (A + B) / 2, with equal weights that the rubric page lets you change. The last column compares the rubric with
[Croissant](https://docs.mlcommons.org/croissant/docs/croissant-spec.html), its Responsible AI extension and
[GeoCroissant 1.0](https://docs.mlcommons.org/croissant/docs/croissant-geo-spec.html) (read 17 December 2026); the
element-by-element mapping is [analysis/instrument/rubric_geocroissant_map.csv](analysis/instrument/rubric_geocroissant_map.csv).
These metadata standards cover analysis readiness well; noise, augmentation and the domain partition have no field.

## Deliverables

- **The Commentary** "Assessing AI-readiness in Geosciences", in preparation for JGR: Machine Learning
  and Computation, in `paper/jgrmlc_commentary/`. It separates analysis readiness, which archives
  provide, from readiness for a declared learning task, and proposes a shared rubric. Its two figures are
  built here. The manuscript is mirrored from Overleaf and left out of the release archive.
  [docs/commentary_data_availability.md](docs/commentary_data_availability.md) maps each number to a file and field.
- **The technical report**, dated 15 December 2026, at <https://gaia-hazlab.github.io/geoscience-ai-readiness/>
  (source: [docs/report/ai_readiness_solid_earth.html](docs/report/ai_readiness_solid_earth.html)). It
  measures how often geoscience papers mention machine learning (ML), how much of each raw archive is
  packaged as curated ML benchmarks or whole-record cloud copies, how simulation output is published, how
  geoscience datasets appear on data platforms, and how complex the geosciences are along four measurable
  directions. It is a keyword and metadata study: no number in it measures actual use or reuse.

## Layout

| Folder | Content |
|---|---|
| `paper/` | The Commentary: manuscript mirrored from Overleaf, figure code, figure data and grade tables |
| `docs/` | The technical report (GitHub Pages root) and dated evidence folders `<topic>_<date>/`; index in [docs/README.md](docs/README.md) |
| `data/` | Hash-pinned raw snapshots (OpenAlex, DAS semantic screen) and provenance manifests; see [data/README.md](data/README.md) |
| `analysis/` | All code that produces the numbers (subfolders below) |
| `workflows/` | Prompts, scripts and commands of every analysis run by AI agents, with human-check status; see [workflows/README.md](workflows/README.md) |
| `tests/` | Repository-level offline tests: report transparency, complexity tables, re-query, works index, raw-response fetcher, model prompts |

| `analysis/` subfolder | Content |
|---|---|
| `scripts/` | What each script is for: [README](analysis/scripts/README.md). Report and figure builds, re-query, ML-rate and platform counts, DAS screen checks, AI-ready audit, works index, release packaging, checksums, Overleaf sync; `keyword_series/` collects the October 2026 OpenAlex keyword series |
| `notebooks/` | The four analysis notebooks the report draws on |
| `ai_readiness/` | Python package: DAS semantic screen, AI-ready audit coder, their codebooks, and the `ai-readiness` command |
| `literature_study/` | OpenAlex topic-frame harvester that produced the DAS corpus ([README](analysis/literature_study/README.md)) |
| `metascience/` | Opt-in snapshot of the paper download and full-text coding pipeline ([README](analysis/metascience/README.md)) |
| `instrument/` | Task-conditioned readiness instrument, criteria A1 to A4 and B1 to B7 ([README](analysis/instrument/README.md)) |

The code folders moved into this layout on 9 December 2026. Records written earlier (manifests, receipts,
release notes, `CHANGELOG.md` entries up to 0.5.0) keep the old paths; the old-to-new table is in
[data/README.md](data/README.md). Proposal-era figures, the targeted evidence table, the protocol of the
unrun full-text adoption study, superseded notes and older receipts were removed after 0.5.0; they remain
in the 0.5.0 Zenodo archive and the git history, and `CHANGELOG.md` lists every removed path.

## Evidence status

| Result | Produced by | Status |
|---|---|---|
| ML mention rates, platform counts, simulation counts, DAS keyword series | scripts from frozen OpenAlex, DataCite and Hugging Face responses with receipts | keyword and metadata counts, not use |
| DAS semantic screen (`data/semantic_screen/das_topic_2026-10-29/`) | Claude, codebook `analysis/ai_readiness/semantic_screen_codebook_v0.1.md` | model coding, **not validated by a person**; 130-abstract validation pending |
| Audit of records labeled AI-ready (`docs/ai_ready_audit_2026-12-07/`) | Claude, codebook `analysis/ai_readiness/readiness_audit_codebook_v0.1.md` | model coding, **not validated by a person**; 40-record validation pending |
| Commentary Figures 1 and 2 element codes (`paper/jgrmlc_commentary/figures/data/rubric_elements/`) | AI-agent coding workflow, 11 December 2026; element list, codes and equal weights approved by M. Denolle | final encoding; every code of 1 backed by a verbatim quote reopened by a quote checker; not checked element by element by a person |
| Superseded documentation codes 0/1/2 (`figure1_rubric.csv`, `figure2_rubric_simulations.csv`) | AI-agent coding workflow, 10 December 2026 | kept for comparison, no figure drawn from them |
| Earlier percent grades (`paper/jgrmlc_commentary/figures/data/figure1_grades.csv`) | adversarial review by AI agents | adopted on 7 December 2026; kept for comparison, no figure drawn from them |
| Archive volumes, benchmark sizes, simulation corpora, archive offerings, complexity tables, Figure 2 volumes and simulation grades | AI agents reading web pages and papers ([workflows/](workflows/README.md)) | each row has a source and quote; not checked row by row by a person |

No field-wide AI-readiness score is supplied. Test fixtures are synthetic.

## How readiness is measured

### The criteria

Readiness is defined for one dataset and one declared use, never for a dataset alone. The criteria come from
the task-conditioned readiness instrument of 23 October 2026
([analysis/instrument/](analysis/instrument/README.md)), adapted from M. Denolle's MLGeo lecture on AI-ready
data. They fall into two groups:

| Group | Criteria | Question |
|---|---|---|
| Analysis readiness | A1 provenance and permission, A2 homogenization and physical comparability, A3 quality and gaps, A4 structure and metadata | Can a person or a program read and trust the data? |
| Readiness for training | B1 diversity and independence, B2 distribution, B3 noise, B4 augmentation, B5 labels or learning structure, B6 dimensionality, B7 partitioning | Does the dataset carry the evidence a model needs to learn the task and to test the claimed generalization? |

B7 asks for a domain partition: which domain the training data represent and which domain the test leaves,
statistically, in space and time, or physically. A random hold-out does not meet it.

### Four ways the repository measures readiness

| Method | Unit | How the criteria are encoded | Who codes | Output |
|---|---|---|---|---|
| Instrument (proposed rubric) | one dataset, version and declared use | Documentation 0 (confirmed missing), 1 (incomplete), 2 (another team can verify it), U (unassessed), N/A (with a reason); separately, adequacy for the use S (supported), C (conditional), N (not supported), U (unresolved). Grades are never summed | a reviewer filling in the form | blank form only; no completed review is in the repository |
| Dataset grading (Commentary Figures 1 and 2) | 9 curated observational datasets (Figure 1) and 22 simulation datasets (Figure 2), each by 11 criteria, for the use the dataset's own authors state (quoted in `review/rubric_documentation_uses.csv`; one use among others) | each criterion split into the elements its wording names (72, `analysis/instrument/rubric_elements.csv`); each element 1 (stated specifically enough to check, with a verbatim quote and source), 0 (absent or mentioned only in general terms), N/A (with a reason) or U (unreachable); no adequacy, since the Commentary declares no use | Claude Opus 5.5, 221 + 15 agents on 11 December 2026: source registry, three blind coders, resolver, skeptic, quote checker, 11 calibration judges, second quote check ([workflow](workflows/rubric_elements_2026-12-11/README.md)). Earlier encodings kept for comparison: documentation codes 0/1/2 (173 agents, 10 December 2026) and percent grades (34 agents, 7 December 2026) | `paper/jgrmlc_commentary/figures/data/rubric_elements/` (`element_codes.csv`, `sources.csv`, scores); method in [GRADING_METHODS.md](paper/jgrmlc_commentary/figures/data/review/GRADING_METHODS.md) |
| Audit of records labeled AI-ready (Commentary 3.4) | 253 records whose title, description or abstract says AI-ready, ML-ready or machine-learning-ready, harvested from DataCite (six geoscience discipline queries) and OpenAlex (a geoscience term also required), with versions collapsed into one family, retrieved 7 December 2026; 184 coded in scope | each criterion 0 (not stated), 1 (mentioned without the detail another team would need), 2 (stated so another team could check it); plus `names_use` (yes/no), `ai_ready_refers_to` (what the phrase is attached to) and `reduces_to_analysis_ready` (yes when every supporting property is an A criterion) | Claude Opus 5.5 under [the audit codebook](analysis/ai_readiness/readiness_audit_codebook_v0.1.md); 40-record human validation pending | shares of the 184 with 95% Wilson intervals, in `docs/ai_ready_audit_2026-12-07/coding_summary.json` |
| Archive and literature measures (technical report, Figure 2) | archives, benchmarks, simulation corpora, OpenAlex articles | no grade: bytes and counts. Curated share = benchmark bytes divided by archive bytes, written "at most" when the archive volume is a lower bound. ML share = articles whose title or abstract matches "machine learning", "deep learning" or "neural network", over articles with an abstract | scripts for the counts; AI agents for archive and benchmark volumes, each row with a source and quote | `docs/archive_readiness_2026-10-30/`, `docs/requery_2026-12-07/`, `paper/jgrmlc_commentary/figures/data/figure2_*` |

The DAS abstract screen of the report is a fifth coding, but of AI adoption, not readiness: each of 1,264
abstracts gets an `ai_role` (`ai_as_method`, `ai_as_subject`, `none`, `unclear`), method and measurement families
and `das_used` ([codebook](analysis/ai_readiness/semantic_screen_codebook_v0.1.md)). A second batch with the same
prompt agreed on 99.6% of AI roles (kappa 0.99, `docs/das_screen_checks_2026-11-06/checks.json`).

### Scores derived from the grades

- **Figure 1** shows, for each of the 99 dataset-criterion pairs (9 datasets), the share of the criterion's elements coded 1 among those coded 1 or 0 (`item_scores.csv`).
- **Figure 2** places each dataset vertically by its AI readiness in percent: the average of A, the mean of the A1
  to A4 shares, and B, the mean of the shares of the B criteria that apply to its stated use (`dataset_scores.csv`);
  the disk's halves are filled to A and B. Criteria weigh equally; `docs/rubric/index.html` lets a reader set other
  weights. Simulation archives are drawn at 61%, the mean of the 20 curated benchmarks. The mean is a summary for placing points; Figure 1 keeps every cell.
- **The audit** reports, per criterion, the share of records coded at least 1 ("stated") and the share coded 2
  ("stated specifically"). These are unweighted model shares. Once the 40-record sample (5 strata) is coded by a
  person, each stratum is weighted by N/n to compare with the model (`docs/ai_ready_audit_2026-12-07/validation_design.json`).

### The three scales are not yet aligned

The instrument, the superseded 0/1/2 codes and percent grades, and the audit grade
the same eleven criteria on three scales: 0/1/2 plus U, N/A and a separate adequacy judgment once a use is declared;
0 to 100 in steps of 25; and 0/1/2 from the record's text alone. The 88 Figure 1 cells agree with the percent grades
mapped by meaning in 81 cases (kappa 0.66, `paper/jgrmlc_commentary/figures/data/review/rubric_vs_percent.json`). All
three grade documentation only. The top code means the same thing in all three ("another team could check it"); the
intermediate codes do not map one to one.

## Reproduce

The environment is managed with [pixi](https://pixi.sh): `pixi.toml` and `pixi.lock` pin Python 3.12 and
the packages for macOS and Linux. `pixi task list` shows every task. No step below needs the network.

```sh
# Commentary figures: validate inputs, rebuild every figure in a temporary folder
pixi run -e report commentary-figures-check
```

`pixi run -e report commentary-figures -- --final` rebuilds into `paper/jgrmlc_commentary/figures/out/`
and overwrites the 21 committed files with a new date stamp, so `pixi run verify` fails until you run
`python analysis/scripts/update_checksums.py`.

```sh
# Technical report: rebuild docs/report/ai_readiness_solid_earth.html (more tasks in docs/README.md)
pixi run -e report report
```

```sh
# Offline checks: release hashes against SHA256SUMS.txt, three test suites, prompt files, ai-readiness --help
pixi run all
```

CI (`.github/workflows/checks.yml`) runs `pixi run all` on Linux and rebuilds the figures and the report on macOS, where the
report must match the committed HTML byte for byte. `pixi run check-snapshot` adds the two suites of the unrun
full-text coder in `analysis/metascience/`. The latest validation receipt is
`data/provenance/release_validation_2026-11-06.json`.

## Models used

| Analysis | Model id | How run | Records | Human check |
|---|---|---|---|---|
| DAS abstract screen (report) | `claude-opus-5-5` | API, Message Batches, 29 Oct 2026; retest 6 Nov | 1,264 abstracts | pending |
| AI-ready audit (Commentary 3.4) | `claude-opus-5-5` | API, Message Batches, 7 Dec 2026 | 253 records | pending |
| Figures 1 and 2 element codes (final) | `claude-opus-5-5` | Claude Code Workflows, 221 + 15 agents, 11 Dec 2026 | 30 datasets x 72 elements (71 since A1.5 was merged into A1.4, 17 Dec) | quotes reopened by agents; no person yet |
| Documentation codes 0/1/2 (superseded) | `claude-opus-5-5` | Claude Code Workflow, 173 + 7 agents, 10 Dec 2026 | 30 datasets | none |
| Earlier percent grades (Figure 1 until 10 Dec) | `claude-opus-5-5` | Claude Code Workflow, 34 agents | 8 datasets | adopted as a whole |
| Figure 2 sourcing | `claude-opus-5-5` | 3 Claude Code Workflows, 16 + 32 + 44 agents | volumes, simulations | none |
| Archive tables (report) | `claude-opus-5-5` | 3 Claude Code subagents | archives, benchmarks, corpora | none |
| Complexity tables (report) | `claude-opus-5-5` | 5 Claude Code subagents | five row tables | none |
| Archive offerings | `claude-opus-5-5` | 3 Claude Code subagents | 126 rows | none |
| Commentary bibliography | `claude-opus-5-5` | Claude Code Workflow, 60 agents | 32 entries | none recorded |
| Commentary figure tables, Figure 1 first pass, readiness profile | `claude-opus-5-5` | Claude Code main session | `paper/jgrmlc_commentary/figures/data/*.csv`, `docs/complexity_2026-10-30/readiness_profile.json` | none recorded |
| Full-text paper coder (`analysis/metascience/`) | `claude-opus-5-5` in code | never run here | 0 | not applicable |

API prompts as sent: [workflows/model_prompts/](workflows/model_prompts/README.md); agent prompts: the other `workflows/`
folders. The API steps run only with `--execute` in the `semantic` environment and spend money
([analysis/ai_readiness/README.md](analysis/ai_readiness/README.md)); full-text coding needs publisher entitlements.

## Citation

`CITATION.cff`, `citation.bib` and `.zenodo.json` describe version 0.7.0. Each GitHub release is archived
on Zenodo in the gaia-hazlab community.

| | DOI |
|---|---|
| Version 0.7.0 | https://doi.org/10.5281/zenodo.25295562 |
| Version 0.6.0 | https://doi.org/10.5281/zenodo.25106843 |
| Version 0.5.0 | https://doi.org/10.5281/zenodo.24990507 |
| All versions (concept DOI, resolves to the latest) | https://doi.org/10.5281/zenodo.24990506 |

> Denolle, M. (2026). *Measuring the AI readiness of the geosciences: technical report, data and
> toolkit* (Version 0.7.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25295562

Cite OpenAlex separately for the literature counts.

## License and personal data

The code is MIT (`LICENSE`). The Commentary figures, their exports and the tables in
`paper/jgrmlc_commentary/figures/` are CC BY 4.0 (`paper/jgrmlc_commentary/figures/LICENSE`). Frozen
OpenAlex responses keep OpenAlex's CC0 terms. Third-party terms are in `THIRD_PARTY_NOTICES.md`.

The repository holds no budgets, proposal text, private partner inventories, article PDFs or
credentials. The Commentary manuscript, which lists the authors' e-mail addresses, is `export-ignore` in
`.gitattributes`, so it is not in the release archives. `pixi.toml` carries the maintainer e-mail as
package metadata.
