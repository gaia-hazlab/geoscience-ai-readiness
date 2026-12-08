# JGR: Machine Learning and Computation Commentary

Working title: "Analysis Ready Is Not AI Ready: Taking Stock of the Geosciences".
Two publications: this Commentary, and the full technical report (`docs/report/`) archived on Zenodo with its own DOI and cited by the Commentary.

## Files

| File | Role |
|---|---|
| `manuscript.md` | Source of the first draft: front matter (title, key points, abstract, Open Research, acknowledgments with the AI-use disclosure) and body |
| `agu-template.tex` | Pandoc template that wraps the body in AGU's `agujournal2019` structure |
| `references.bib` | Bibliography; entries marked `TODO verify` are not checked against the publisher |
| `build.sh` | `manuscript.md` to `manuscript.tex` with pandoc (`--natbib`, so `[@key]` becomes `\citep{key}`) |
| `manuscript.tex` | Generated; upload to Overleaf |

## Workflow: md, then tex, then Overleaf

1. Edit `manuscript.md`, run `./build.sh` (until Overleaf takes over).
2. Sync with Overleaf from this repository with `overleaf_sync.sh` (git subtree against Overleaf's own git remote; no second GitHub repository). Setup and rules: `OVERLEAF_SYNC.md`.
3. From then on `manuscript.tex` on Overleaf is the master copy: pull before editing here, and do not rebuild it from markdown.
4. This folder is excluded from the Zenodo release archive (`.gitattributes`, `export-ignore`).

## AGU limits (read on agu.org, 7 December 2026)

Commentary: at most 6 publication units (PU = words/500 + figures + tables) and at most 2 tables or figures; recommended about 2,000 words. Word count includes abstract, text, in-text citations and captions; excludes references and the Open Research section. Key points: up to 3, at most 140 characters each, no abbreviations. AI tools must be disclosed with tool and use in Methods or a similar section. AGU does not accept citations to manuscripts under review without an editor exception.

Current draft: about 1,220 words (abstract 178, body 957, captions 82) plus 2 figures, about 4.4 PU.

## Sections and the four dimensions

| Section | Dimension | Evidence (source) |
|---|---|---|
| 1 A label without a definition | AI-ready claims | audit frame by year (`runs/ai_ready_audit_2026-12-07`) |
| 2 Two kinds of readiness | definition | instrument `instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`; Figure 1 |
| 3.1 Observational data | observations | ML share (`runs/requery_2026-12-07`); benchmark shares (report section 3) |
| 3.2 Cloud archives | cloud readiness | archive sweep (`runs/archive_offerings_2026-12-07`) |
| 3.3 Simulations | simulations | report section 4; re-freeze before submission |
| 3.4 What AI-ready claims document | AI-ready claims | audit screen and validation; Figure 2 |
| 4 Opportunities | all | report sections 3, 4, 6 |
| 5 Toward a shared rubric | community step | |

## Before submission

- [ ] Marine's 40-record validation; replace Section 3.4 numbers with design-weighted values and add agreement to the Figure 2 caption.
- [ ] Marine's grades for the two Figure 1 profiles.
- [ ] Re-freeze snapshots once (ML share, simulation counts, DataCite) and rebuild the report.
- [ ] Zenodo DOI for the repository release (report, data, audit); fill `denolle2026report` and the Open Research section.
- [ ] Verify every `TODO verify` bib entry; decide how to cite Weigel et al. (ESSD discussion DOI or editor exception).
- [ ] Co-authors, affiliations, funding.
- [ ] Draw Figures 1 and 2 to the shared A/B color system; export SVG, PDF, PNG; CC-BY on Zenodo.
