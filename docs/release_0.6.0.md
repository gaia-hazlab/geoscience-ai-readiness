# Version 0.6.0 release

Prepared 11 December 2026. Released 11 December 2026 (tag `v0.6.0`); archived on Zenodo as https://doi.org/10.5281/zenodo.25106843
(concept DOI, all versions: https://doi.org/10.5281/zenodo.24990506).

## What is new

- **Final coding of the readiness rubric.** The 11 criteria are split into 72 elements and every element of the 30
  datasets in Commentary Figures 1 and 2 is coded 1, 0, N/A or U, each 1 with a verbatim quote and its source
  (`paper/jgrmlc_commentary/figures/data/rubric_elements/`, method in `workflows/rubric_elements_2026-12-11/README.md`).
- **Technical report, 11 December 2026.** Section 7 explains the coding end to end; section 12 lists the 253 works
  analyzed with BibTeX (`docs/bibliography_2026-12-11/references.bib`); GAIA HazLab header and teaser.
- **Rubric page** (`docs/rubric/index.html`): every coded element, and scores recomputed with weights a reader sets.
- **Records**: distilled agent logs for every coding run and a cost record of the sessions
  (`docs/session_records_2026-12-11/`).
- **Reorganization of 9 December 2026**: six top-level folders; every producer kept (see `CHANGELOG.md`).

## Not checked by a person

The element codes, the bibliography entries, the audit coding and the DAS screen are AI-agent or model output; quotes
were reopened by agents, not by a person. See the evidence-status table in `README.md`.

## Reproduce

```sh
pixi run all                                  # checksums, offline tests, prompts, toolkit
pixi run -e report commentary-figures-check   # element codes -> scores -> Figures 1 and 2
pixi run -e report report                     # the technical report
pixi run -e report rubric-page                # the rubric page
```

As in 0.5.0, the Commentary manuscript text is `export-ignore` and not in the archive; its figures and data are.
