# Version 0.5.0 release

*Note added 11 December 2026: paths below such as `scripts/build_release.py` are the 0.5.0 layout; since the
reorganization of 9 December 2026 these scripts are in `analysis/scripts/` (see `CHANGELOG.md`).*

Prepared 8 December 2026. Archived on Zenodo on 9 December 2026 (UTC): https://doi.org/10.5281/zenodo.24990507
(concept DOI https://doi.org/10.5281/zenodo.24990506).

Adds the audit of records labeled AI-ready (frame of 253 records, coded against criteria A1 to B7,
blind validation sheet of 40 records), the readiness-audit coding module and its codebook v0.1, and
the November corrections to the report (separate curated benchmarks and whole-record copies, ML rate
over articles with an abstract, DAS screen checks, ERA5 volume rows read in source, references
section, larger figure text). The DAS model screen and the audit coding are model coding, not
validated.

Dated summaries added under `docs/`:

| Folder | Contents |
|---|---|
| `docs/requery_2026-12-07/` | Live re-query of OpenAlex, DataCite, Hugging Face and the DAS series against the frozen counts |
| `docs/archive_offerings_2026-12-07/` | What archives offer or plan under an AI-ready or analysis-ready label, with source quotes |
| `docs/ai_ready_audit_2026-12-07/` | Harvest totals and receipts, the model-coding summary (not yet validated by a person) and the validation design |

## The Commentary and what Zenodo receives

`paper/jgrmlc_commentary/` holds the JGR: Machine Learning and Computation Commentary. Its manuscript
text (`manuscript.md`, `manuscript.tex`, `references.bib`, `agu-template.tex`, `build.sh`, AGU class
and style files) is `export-ignore` in `.gitattributes`, so it is not in the GitHub source archive
Zenodo deposits, nor in `scripts/build_release.py` packages or `SHA256SUMS.txt`. The figure code,
figure data and grade tables in `paper/jgrmlc_commentary/figures/` are in the release, because the
Commentary cites them. The 32 bibliography entries were checked field by field against DOI
registries, arXiv or the cited page on 8 December 2026.

Figure exports in `figures/out/` are final (built with `--final`, no DRAFT stamp): text sized for
print at 6.5 in wide, white background, Figure 2 legend below the plot.

## Overleaf sync

`scripts/overleaf_sync.py` replaces the `git subtree` script. It merges Overleaf edits and committed
local changes three-way and pushes to Overleaf only as a fast-forward; on conflicting lines it stops
and changes nothing. Setup and daily use are in `paper/jgrmlc_commentary/OVERLEAF_SYNC.md`. The Claude
Code plugin `gaia-overleaf-bridge` moved to gaia-hazlab/gaia-skills; `.claude/settings.json` installs it at
project scope from the branch `add-gaia-overleaf-bridge` until that pull request merges; the in-repo copy under `plugins/` was removed.

## Rebuild and package

```sh
pixi run all
pixi run -e report report
pixi run -e report commentary-figures-check
pixi run python scripts/build_release.py
```

Zenodo archives the source archive GitHub builds for the release tag, which honors `export-ignore`.
Tag `v0.5.0` on `main` after the reviewed PR is merged. The record is filed in the gaia-hazlab
community by `.zenodo.json`; add the minted DOI to `CITATION.cff`, `citation.bib`, the README and the
Commentary's data availability statement.
