# JGR: Machine Learning and Computation Commentary

Title on Overleaf: "Assessing AI-readiness in Geosciences".
Two publications: this Commentary, and the full technical report (`docs/report/`), archived on Zenodo with the repository release (version 0.5.0, https://doi.org/10.5281/zenodo.24990507) and cited by the Commentary as `denolle2026report`.

## Files

| File | Role |
|---|---|
| `manuscript.md` | Source of the first draft: front matter (title, key points, abstract, Open Research, acknowledgments with the AI-use disclosure) and body |
| `agu-template.tex` | Pandoc template that wraps the body in AGU's `agujournal2019` structure |
| `references.bib` | Bibliography; 32 entries checked field by field on 8 December 2026 |
| `build.sh` | `manuscript.md` to `manuscript.tex` with pandoc (`--natbib`, so `[@key]` becomes `\citep{key}`) |
| `manuscript.tex` | Master copy since the move to Overleaf; synced both ways with `scripts/overleaf_sync.py` |
| `OVERLEAF_SYNC.md` | How to sync between Overleaf and this repository |
| `figures/` | Figure scripts, input tables and exports (`figures/README.md`) |

## Workflow: md, then tex, then Overleaf

1. Edit `manuscript.md`, run `./build.sh` (until Overleaf takes over).
2. Sync with Overleaf with `python3 scripts/overleaf_sync.py sync` (Overleaf's own git remote; no second GitHub repository). Setup and rules: `OVERLEAF_SYNC.md`.
3. From then on `manuscript.tex` on Overleaf is the master copy: pull before editing here, and do not rebuild it from markdown.
4. The manuscript text and this README are excluded from the Zenodo release archive (`.gitattributes`, `export-ignore`); `figures/` and `OVERLEAF_SYNC.md` are in it.

## AGU limits (read on agu.org, 7 December 2026)

Commentary: at most 6 publication units (PU = words/500 + figures + tables) and at most 2 tables or figures; recommended about 2,000 words. Word count includes abstract, text, in-text citations and captions; excludes references and the Open Research section. Key points: up to 3, at most 140 characters each, no abbreviations. AI tools must be disclosed with tool and use in Methods or a similar section. AGU does not accept citations to manuscripts under review without an editor exception.

### Current length

Counted 2026-12-08 from `manuscript.tex` at commit 16fc54c (Overleaf sync of 9aae3ddc1c8f), by the rule above.

| Part | Words |
|---|---|
| Abstract | 188 |
| Body: text 1,266, section headings 25, in-text citations 83 | 1,374 |
| Captions: text 187, in-text citations 48 | 235 |
| Total | 1,797 |
| Publication units: 1,797/500 + 2 figures + 0 tables | 5.6 (limit 6) |

The total still contains 35 words of drafting markers (nine `DRAFT.` and two bracketed TODO notes in Sections 3.3 and 3.4). Without them: 1,762 words, 5.5 PU. Key points, Open Research, acknowledgments and references are not counted.

How counted: `texcount -sum <part>.tex` (TeX Live texcount) on each part cut out of `manuscript.tex`: the abstract is the text inside `\begin{abstract}`, the body runs from the first `\section` to the end of Section 5, the captions are the two `\caption{}` arguments. texcount counts citation pre-notes such as "e.g.," but not the cited keys, so each of the 35 cited keys was added as AGU renders it: one author is name plus year (2 words), two authors 3 words ("&" not counted), three or more 4 words ("Name et al., 2024"); an organization author counts every word of its name plus the year. Author lists come from `references.bib`.

## Sections and the four dimensions

| Section | Dimension | Evidence (source) |
|---|---|---|
| 1 A label without a definition | AI-ready claims | audit frame by year (`docs/ai_ready_audit_2026-12-07`) |
| 2 Two kinds of readiness | definition | instrument `instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`; Figure 1 |
| 3.1 Observational data | observations | ML share (`docs/requery_2026-12-07`); benchmark shares (report section 3) |
| 3.2 Cloud archives | cloud readiness | archive sweep (`docs/archive_offerings_2026-12-07`) |
| 3.3 Simulations | simulations | report section 4; re-freeze before submission |
| 3.4 What AI-ready claims document | AI-ready claims | audit screen and validation; audit charts in `figures/out/audit_*` and `docs/ai_ready_audit_2026-12-07/` |
| 4 Opportunities | all | report sections 3, 4, 6 |
| 5 Toward a shared rubric | community step | |

## Before submission

State on 2026-12-08.

- [x] Co-authors, affiliations, ORCID iDs and e-mails in `manuscript.tex` (commit e7c3f34; ORCID iDs and e-mails sit in comments and go into GEMS at submission).
- [x] Figures 1 and 2 drawn to the shared A/B color system, white background, Figure 2 legend below the plot; exported as SVG, PDF and PNG without the DRAFT stamp, captions without DRAFT (commits bc85ca2, ccda73d). Figures and figure data under CC BY 4.0 (`figures/LICENSE`); the code is MIT.
- [x] Figure 1 grades adopted 2026-12-07 from the adversarial review and accepted by the authors (`figures/data/figure1_grades.csv`, `figures/data/review/GRADING_METHODS.md`).
- [x] No `TODO verify` entries left in `references.bib`; Weigel et al. is cited as arXiv preprint 2611.27313.
- [x] Zenodo DOI for release 0.5.0: 10.5281/zenodo.24990507 (concept DOI 10.5281/zenodo.24990506), in the Open Research section and `denolle2026report`.
- [ ] Human validation of the 40-record audit sample: pending. Then replace the Section 3.4 numbers with design-weighted values, report coder agreement in Section 3.4, and update the Open Research and AI-use sentences that call the validation planned.
- [ ] AI-use statement in the acknowledgments: needs agreement from all authors.
- [ ] Funding: acknowledgments still read "TODO funding".
- [ ] Re-freeze snapshots once (ML share, simulation counts, DataCite) and rebuild the report; remove the TODO note in Section 3.3.
- [ ] Remove the `DRAFT.` markers and bracketed notes from the text.
