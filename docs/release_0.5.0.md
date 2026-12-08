# Version 0.5.0 release

Prepared 8 December 2026.

Adds the audit of records labeled AI-ready, the readiness-audit coding module and its codebook,
and the November corrections to the report (separate curated benchmarks and whole-record copies,
ML rate over articles with an abstract, DAS screen checks, references section, larger figure text).
The DAS model screen and the audit model coding remain unvalidated.

The `paper/` folder (the JGR: Machine Learning and Computation Commentary, its figures and grade
tables) is excluded from the release archives by `.gitattributes` and is published separately.

## Rebuild and package

```sh
pixi run all
pixi run -e report report
pixi run python scripts/build_release.py
```

Zenodo archives the source archive GitHub builds for the release tag, which honors `export-ignore`.
Tag `v0.5.0` on `main` after the reviewed PR is merged. The record is filed in the gaia-hazlab
community by `.zenodo.json`; add the minted DOI to `CITATION.cff`, `citation.bib` and the README.
