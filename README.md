# Measuring the AI readiness of the geosciences: technical report, data and toolkit

**Version 0.5.0 · December 8, 2026** · Marine Denolle, University of Washington.

A technical report on the AI readiness of the geosciences
([docs/report/ai_readiness_solid_earth.html](docs/report/ai_readiness_solid_earth.html)),
the frozen hash-checked snapshots and query receipts behind it, and the scripts that
compute its numbers. The repository also holds a task-conditioned readiness
instrument, an audit of records labeled AI-ready, a semantic screen of distributed
acoustic sensing (DAS) abstracts, and the figure code and data of a Commentary in
preparation for JGR: Machine Learning and Computation.

**Evidence status:** the report's literature numbers are OpenAlex keyword counts
(ML mentions in titles and abstracts, DAS publication activity), not measured
adoption. The model coding of the DAS screen and of the AI-ready audit is
**unvalidated** until the human coding sheets are returned. The human-reviewed,
full-text adoption study designed in `protocols/` **has not been run**. No
field-wide AI-readiness score is supplied. Test fixtures are synthetic.

## Contents

| Location | Purpose and status |
|---|---|
| `tools/ai_readiness/` | Preferred analysis for existing literature records: identity-bound sampling, annotations, evidence-gated reports, endpoint comparisons and plots. Matches the current metascience snapshot. |
| `standalone/` | Earlier standard-library harvest/sample/report prototype. Retrieval is opt-in; example source IDs are unresolved. Separate schema and runs from the preferred workflow. |
| `instrument/` | Task-conditioned readiness rubric, Word/text forms and Python builder. Research instrument, not a validated universal score. |
| `src/aidatasets_figures/` | Offline figure generators: revised DAS graph and two labeled conceptual schematics. |
| `data/`, `reference/` | Frozen DAS inputs, query hashes and dated reference exports. |
| `protocols/` | Proposed study design/codebook; some planned analyses remain unimplemented. |
| `integration/metascience_support/` | Optional retrieval/semantic-coding snapshot with its own provenance. Not installed/run by default. |
| `legacy/` | Original exploratory analysis and targeted evidence assembler, preserved for audit, not new inference. |
| `docs/report/`, `docs/archive_readiness_2026-10-30/`, `notebooks/` | Technical report, its sourced tables and receipts, and the notebooks that run its analyses. |
| `scripts/` | Report and figure builds, live re-query, ML-rate counts, DAS screen checks, AI-ready audit (harvest, frame, summary, validation sheet), release packaging and Overleaf sync. |
| `paper/jgrmlc_commentary/` | Commentary in preparation. Its figure code, data and grade tables (`figures/`) are in the release; the manuscript text is kept out of the release archive. |
| `docs/requery_2026-12-07/`, `docs/archive_offerings_2026-12-07/`, `docs/ai_ready_audit_2026-12-07/` | Dated summaries: live re-query against the frozen counts, what archives offer under an AI-ready or analysis-ready label, and the AI-ready audit (harvest totals, model-coding summary not yet validated by a person, validation design). |
| `provenance/`, `docs/` | Source hashes, interpretation, status and validation receipts. |

## Install and reproduce the completed figure

The recommended environment is managed with [pixi](https://pixi.sh). The
manifest `pixi.toml` and lock file `pixi.lock` pin Python 3.12, NumPy, ReportLab,
Pillow, Poppler (for `pdftoppm`), Matplotlib and python-docx from conda-forge for
macOS (Apple silicon and Intel) and Linux (x86-64 and aarch64), and install this
package in editable mode.

```sh
pixi install          # create the environment from pixi.lock
pixi run all          # verify hashes, run the three offline test suites, rebuild figures
pixi run figures      # figures only, written to build/figures
pixi task list        # other tasks: check, verify, instrument, dry-run, readiness-help
```

`pixi shell` opens a shell with the commands `aidatasets-figures` and
`ai-readiness` on the path. A smaller environment without Matplotlib and
python-docx is available as `pixi run -e core figures`.

Without pixi, use Python 3.10+ and install Poppler (`pdftoppm`) through your
system package manager, or set `PDFTOPPM` to its executable:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m aidatasets_figures --out build/figures
```

This makes three SVG/PDF/PNG figures, captions, DAS data and a reproduction receipt
**offline** using packaged, hash-checked inputs. No API/model call or private file
is needed. Installed commands `aidatasets-figures` and `ai-readiness` also work
outside this folder. Without installation, from this folder:

```sh
PYTHONPATH=src:tools python -m aidatasets_figures --out build/figures
PYTHONPATH=tools python -m ai_readiness --help
```

The DAS counts for 2020–2025 are **118, 137, 194, 238, 311 and 424**: worldwide
indexed article/review matches in titles/abstracts. The normalized panel uses all
indexed articles/reviews, not a geoscience denominator. These are not actual AI
use, multimodality, users, reuse, community demand or causal adoption barriers.
See [methods and provenance](docs/provenance.md).

## Continue the broader study

1. Use `ai_readiness` for existing metascience records, or the separate standalone
   prototype for a new bounded harvest. Keep their schemas and run folders separate.
2. Verify/freeze a defensible frame, including conference coverage for AI/CS.
   Keep AI keywords out of the primary denominator; align planned and implemented
   sampling allocations before acquisition.
3. Preserve metadata receipts, stable identities and sampling probabilities.
   Ranked convenience cohorts remain descriptive.
4. Calibrate the codebook, review full-text evidence, double-code the pilot and
   adjudicate. Unknown/inaccessible never means no.
5. Assess uncertainty, coverage and nonresponse before field-wide claims. Sparse
   FM mentions cannot establish adoption barriers or whether lean models meet needs.

Labels distinguish AI, DL, neural FM use and FM pretraining; scientific measurement
families and CS information channels; co-use and joint model inputs; supervised,
self-supervised and pseudo-label self-training regimes. Supervised readiness needs
reliable task-specific targets; pretraining readiness needs defensible samples,
objectives, correspondence, permissions and scalable access. File homogenization
alone establishes neither.

For the abstract-level semantic screen (AI as method, measurement families, DAS
use from title and abstract through the Claude API, opt-in, with human validation
before any figure) see the semantic screen section of the same guide and
`docs/semantic_scan_workflow_2026-10-29.md`. The DAS topic frame is
`standalone/config.das_topic.json`; `pixi run -e semantic das-harvest` and the
`das-screen-*` tasks run it once `OPENALEX_API_KEY` and Claude credentials exist.

A domain-level assessment, framed from a solid-earth perspective, is in
[docs/report/ai_readiness_solid_earth.html](docs/report/ai_readiness_solid_earth.html)
with its data and method notes in `docs/archive_readiness_2026-10-30/`, checks on the DAS
labels in `docs/das_screen_checks_2026-11-06/` and the analysis notebooks in `notebooks/`.
Each report figure follows a statement of how it was made. Rebuild and check it with `pixi run -e report report`,
`pixi run -e report notebooks` and `pixi run -e report requery-live`.

Start with [the preferred workflow guide](tools/ai_readiness/README.md):

```sh
ai-readiness --help
python standalone/literature_study.py harvest \
  --config standalone/config.example.json --dry-run
```

The dry run makes no network call and reports unresolved source IDs. Historical
API syntax/limits must be checked before new retrieval. This release includes one
harvest, one live re-query and the model coding of the AI-ready audit (7 December 2026,
summaries in `docs/`); the default package runs no acquisition or model job. Optional metascience clients can retrieve
content or spend model credits when explicitly run; the default package never
imports them or loads credentials. See their separate README.

Optional plotting of **reviewed** reports uses Matplotlib:

```sh
python -m pip install '.[study]'
python -m ai_readiness.plot_report reviewed_report.json \
  --outprefix build/study/readiness
```

The plotter refuses empty/unreviewed templates. No placeholder adoption curve is
presented as a result. To rebuild the instrument, install `.[instrument]` then
run `python instrument/build_readiness_instrument.py`; this overwrites the dated
example forms beside the builder. Make a working copy before annotating them.
Documentation and task adequacy remain separate; **do not sum a universal score**.

## Offline checks

```sh
python scripts/check_offline.py
python scripts/verify_release.py
python -m aidatasets_figures --out build/figures
```

The first runs the figure, preferred-analysis and standalone suites, without
retrieval or model execution. The second checks release-file hashes; use it before
editing. The latest recorded checks are in
`provenance/release_validation_2026-11-06.json`; earlier receipts are historical.
Optional Matplotlib rendering status is recorded separately.

## GitHub and citation

The repository is hosted at <https://github.com/gaia-hazlab/geoscience-ai-readiness>.
Python sources, tests, frozen inputs, the pixi manifest and lock file, and citation
metadata are under version control. The ignore file excludes environments,
credentials, working corpora and generated outputs. No budgets, personnel disclosures, author proposal text,
private partner inventories or article PDFs are included. The author e-mail addresses in the Commentary
manuscript under `paper/` stay out of the release archives (`.gitattributes`, `export-ignore`).
`pixi.toml` carries the maintainer e-mail as package metadata (`pyproject.toml` carries the name only);
this is the only personal data in the release archive.

`CITATION.cff`, `citation.bib` and `.zenodo.json` describe version 0.5.0. Each GitHub
release is archived on Zenodo through the GitHub integration and filed in the
gaia-hazlab community. Version 0.5.0 is https://doi.org/10.5281/zenodo.24990507; the concept DOI
https://doi.org/10.5281/zenodo.24990506 always resolves to the latest version.

> Denolle, M. (2026). *Measuring the AI readiness of the geosciences: technical
> report, data and toolkit* (Version 0.5.0) [Computer software].
> Zenodo. https://doi.org/10.5281/zenodo.24990507

Cite OpenAlex separately for DAS inputs. A software citation does not establish execution of
the broader study. See `LICENSE` and `THIRD_PARTY_NOTICES.md` for licensing. The Commentary figures and figure data in
`paper/jgrmlc_commentary/figures/` are CC BY 4.0 (that folder's `LICENSE`); the code is MIT.
