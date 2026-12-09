# Measuring the AI readiness of the geosciences: technical report, data and toolkit

**Version 0.5.0 · December 8, 2026** · Marine Denolle, University of Washington.

This repository holds two deliverables and the code and frozen data behind them.

- **The technical report**, [docs/report/ai_readiness_solid_earth.html](docs/report/ai_readiness_solid_earth.html),
  dated 6 November 2026 and served on the repository's GitHub Pages site. It measures, from a
  solid-earth perspective, how often geoscience papers mention machine learning (ML), how much of each
  raw archive has been packaged as curated ML benchmarks or whole-record cloud copies, how simulation
  output is used and published, how geoscience datasets appear on data platforms, and how complex
  the geosciences are along four measurable directions. It is a keyword and metadata study: no
  number in it measures actual use or reuse.
- **The Commentary** "Assessing AI-readiness in Geosciences", in preparation for JGR: Machine Learning
  and Computation, in `paper/jgrmlc_commentary/`. It separates analysis readiness, which archives
  provide, from readiness for a declared learning task, and proposes a shared rubric. Its two figures
  are built here. The manuscript text is kept on Overleaf and mirrored in that folder; it is not part of
  the release archive. [docs/commentary_data_availability.md](docs/commentary_data_availability.md)
  maps every number in it to a file and field.

## Evidence status

| Result | Produced by | Status |
|---|---|---|
| ML mention rates, platform counts, simulation counts, DAS keyword series | scripts from frozen OpenAlex, DataCite and Hugging Face responses with receipts | keyword and metadata counts, not use |
| DAS semantic screen (`data/semantic_screen/das_topic_2026-10-29/`) | Claude, codebook `analysis/ai_readiness/semantic_screen_codebook_v0.1.md` | model coding, **not validated by a person**; 130-abstract validation pending |
| Audit of records labeled AI-ready (`docs/ai_ready_audit_2026-12-07/`) | Claude, codebook `analysis/ai_readiness/readiness_audit_codebook_v0.1.md` | model coding, **not validated by a person**; 40-record validation pending |
| Commentary Figure 1 grades (`paper/jgrmlc_commentary/figures/data/figure1_grades.csv`) | adversarial review by AI agents | adopted by the authors on 7 December 2026; not checked cell by cell |
| Archive volumes, benchmark sizes, simulation corpora, archive offerings, complexity tables, Figure 2 volumes and simulation grades | AI agents reading web pages and papers; prompts and workflow scripts in [workflows/](workflows/README.md) | each row has a source and quote; not checked row by row by a person |

No field-wide AI-readiness score is supplied. Test fixtures are synthetic.

## Contents

Six folders, plus the release, citation and environment files at the root.

| Folder | Content |
|---|---|
| `paper/` | The Commentary (`jgrmlc_commentary/`): manuscript mirrored from Overleaf (export-ignored), figure code, figure data and grade tables (`figures/`) |
| `docs/` | The technical report (`report/`, served on GitHub Pages), dated evidence and public summaries of private runs (`<topic>_<date>/`), the data-availability map of the Commentary, provenance, DAS screen method record, figure style, release notes. Index and naming rule in [docs/README.md](docs/README.md) |
| `data/` | Hash-pinned raw snapshots: OpenAlex DAS counts (`openalex/2026-10-21/`), OpenAlex keyword series with the October need queries, twenty-work need sample and its coding (`openalex_keyword_series/2026-10-21/`), DAS semantic screen (`semantic_screen/das_topic_2026-10-29/`); validation receipt, source manifest and `ai_readiness` source hashes (`provenance/`). See [data/README.md](data/README.md) |
| `analysis/` | All code that produces the numbers, listed below |
| `workflows/` | Records of the analyses run by AI agents: Claude Code Workflow scripts, subagent prompts and main-session commands behind the agent-compiled tables and the Commentary figure tables, with date, model, inputs and human-check status ([index](workflows/README.md)) |
| `tests/` | Repository-level offline tests: report transparency, complexity tables, re-query, works index, raw-response fetcher |

| `analysis/` subfolder | Content |
|---|---|
| `scripts/` | Report and figure builds, live re-query, ML-rate and platform counts, DAS screen checks, AI-ready audit (harvest, frame, summary, validation sheet), works index, release packaging, checksums, Overleaf sync |
| `scripts/keyword_series/` | OpenAlex collector, assembler and raw-response fetcher of the October 2026 keyword series and need sample |
| `notebooks/` | The four analysis notebooks the report draws on |
| `ai_readiness/` | Python package: the DAS semantic screen, the AI-ready audit coder, their codebooks, the measurement-family codebook named in the screen prompt, the offline evidence functions they share, and the `ai-readiness` command (import, sample, annotate, report, plot) |
| `literature_study/` | OpenAlex topic-frame harvester that produced the DAS corpus, with its offline screen, sample, annotation and report steps |
| `metascience/` | Snapshot of Denolle-Lab/metascience-and-AI: DOI selection, publisher full-text download, PDF queue, JATS conversion, the Claude paper coder and its codebooks and checks. Opt-in; nothing runs by default |
| `instrument/` | Task-conditioned readiness instrument (criteria A1 to A4 and B1 to B7) and its builder |

The folders moved into this layout on 9 December 2026. Records written before then (manifests, receipts,
release notes, `CHANGELOG.md` entries up to 0.5.0) keep the old paths; the old-to-new table is in
[data/README.md](data/README.md) and [docs/provenance.md](docs/provenance.md).

## Install

The environment is managed with [pixi](https://pixi.sh). `pixi.toml` and `pixi.lock` pin Python 3.12,
NumPy, Matplotlib and python-docx from conda-forge for macOS (Apple silicon and Intel) and Linux (x86-64
and aarch64), and install `ai_readiness` in editable mode. The `report` environment adds nbformat,
nbclient and ipykernel.

```sh
pixi install          # default environment, from pixi.lock
pixi run all          # verify release hashes, run the five offline test suites, print `ai-readiness --help`
pixi task list        # all tasks
```

## Reproduce the Commentary figures

```sh
pixi run -e report commentary-figures-check      # validate inputs, rebuild all figures in a temporary folder
pixi run -e report commentary-figures -- --final # rebuild into paper/jgrmlc_commentary/figures/out
```

The second command overwrites the 21 committed files in `paper/jgrmlc_commentary/figures/out/` with a
new date stamp and new SVG clip-path ids, so `pixi run verify` fails until you run
`python analysis/scripts/update_checksums.py`. Use the check task alone to confirm the figures reproduce.

Inputs are the tables in `paper/jgrmlc_commentary/figures/data/`; the sourcing record of each grade and
volume is described in `paper/jgrmlc_commentary/figures/README.md`, and the agent runs that produced them
are in [workflows/](workflows/README.md). No network access is needed.

## Rebuild the report

```sh
pixi run -e report report            # rebuild figures and docs/report/ai_readiness_solid_earth.html
pixi run -e report notebooks         # execute the four notebooks in place
pixi run -e report requery-offline   # check the hashes of the frozen snapshots
pixi run -e report requery-live      # network: re-query every source, write a dated summary to docs/
```

The report and notebooks rebuild offline from the frozen inputs. Only `requery-live` contacts
OpenAlex, DataCite and Hugging Face. On macOS the rebuilt HTML matches the committed file byte for byte;
on Linux the embedded figures differ because the preferred font is missing.

## Model-coded steps (opt-in, spend money)

The DAS semantic screen and the AI-ready audit call the Claude API only when run with `--execute`, in
the `semantic` environment (`pixi run -e semantic das-harvest`, then the `das-screen-*` tasks), and need
existing credentials (`OPENALEX_API_KEY`, `ANTHROPIC_API_KEY`). Nothing in the repository creates a key.
The default environment never imports the API client. Commands and validation steps are in
[analysis/ai_readiness/README.md](analysis/ai_readiness/README.md) and
[docs/semantic_scan_workflow_2026-10-29.md](docs/semantic_scan_workflow_2026-10-29.md).

Paper download and full-text coding live in `analysis/metascience/` (DOI selection, Nature and
Wiley downloads, `code_papers.py`). They need publisher entitlements or API keys that the user already holds,
read from the environment or a key file outside the repository; read
[analysis/metascience/README.md](analysis/metascience/README.md) before running any of them.
Its own offline tests: from that folder, `METASCIENCE_KEYS=/nonexistent python -m unittest discover -s tools -p 'test_*.py'`.

To rebuild the instrument forms, run `pixi run instrument`. It overwrites the dated example forms in
`analysis/instrument/`, so work on a copy when filling one in. Do not sum the instrument into one score.

## Offline checks

```sh
python analysis/scripts/check_offline.py    # tests/, analysis/ai_readiness/tests, analysis/literature_study/tests, analysis/metascience suites
python analysis/scripts/verify_release.py   # SHA-256 of every release file against SHA256SUMS.txt
```

After editing tracked files, run `python analysis/scripts/update_checksums.py` before `verify_release.py`. CI
(`.github/workflows/checks.yml`) runs `pixi run all`, `commentary-figures-check` and `report` on Linux
and macOS. The latest validation receipt is `data/provenance/release_validation_2026-11-06.json`.

## Removed material

Proposal-era figures and their package, the targeted evidence table, the protocol of the unrun full-text
adoption study, superseded notes and older receipts were removed after release 0.5.0. They remain in
release 0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507) and in the git history.
`CHANGELOG.md` lists every removed path, and the code and data restored on 9 December 2026.

## Citation

`CITATION.cff`, `citation.bib` and `.zenodo.json` describe version 0.5.0. Each GitHub release is archived
on Zenodo and filed in the gaia-hazlab community.

| | DOI |
|---|---|
| Version 0.5.0 | https://doi.org/10.5281/zenodo.24990507 |
| All versions (concept DOI, resolves to the latest) | https://doi.org/10.5281/zenodo.24990506 |

> Denolle, M. (2026). *Measuring the AI readiness of the geosciences: technical
> report, data and toolkit* (Version 0.5.0) [Computer software].
> Zenodo. https://doi.org/10.5281/zenodo.24990507

Cite OpenAlex separately for the literature counts.

## License and personal data

The code is MIT (`LICENSE`). The Commentary figures, their PDF, SVG and PNG exports and the tables in
`paper/jgrmlc_commentary/figures/` are CC BY 4.0 (`paper/jgrmlc_commentary/figures/LICENSE`). Frozen
OpenAlex responses keep OpenAlex's CC0 terms. Third-party terms are in `THIRD_PARTY_NOTICES.md`.

The repository is at <https://github.com/gaia-hazlab/geoscience-ai-readiness>. It holds no budgets,
proposal text, private partner inventories, article PDFs or credentials. The Commentary manuscript,
which lists the authors' e-mail addresses, is `export-ignore` in `.gitattributes`, so it is not in the
release archives. `pixi.toml` carries the maintainer e-mail as package metadata.
