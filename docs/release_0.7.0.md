# Version 0.7.0 release

Prepared 16 December 2026. To be archived on Zenodo when the GitHub release `v0.7.0` is published; until then the
citation files point to the concept DOI https://doi.org/10.5281/zenodo.24990506 (all versions).

## What is new

- **Every record of the audit of records labeled AI-ready, with citations**
  (`docs/ai_ready_audit_2026-12-07/records.csv`, `records.bib`): all 253 records of the frame, 184 coded in scope,
  each with its DOI or URL, the registration agency's citation (243 by DOI content negotiation and the Crossref
  record, 10 from OpenAlex) and the in-scope label. 41 single corrections, each with the page it came from, are in
  `records_overrides.csv`. Produced by `analysis/scripts/ai_ready_audit_records.py`; checked by
  `tests/test_audit_records.py` (the list reproduces 253; 184/51/18; 59 datasets and 125 publications; 30 in 2025
  and 119 in 2026).
- **Technical report, 15 December 2026**: section 12 lists these records and links both files.
- **Agent records**: the two-round citation check (`workflows/audit_records_2026-12-15/`, 70 citations, all resolving
  to the audited work) and the check of the Commentary's sentences on two related preprints
  (`workflows/commentary_related_work_2026-12-14/`).

## Not published

The abstracts of the audited records and the per-criterion codes of the audit (`screen/screen.jsonl`) stay in the
private run folder until the 40-record blind validation is done (decision of M. Denolle, 15 December 2026).

## Not checked by a person

The in-scope labels, the element codes, the citations and the bibliography entries are model or AI-agent output.
See the evidence-status table in `README.md`.

## Reproduce

```sh
pixi run all                                  # checksums, offline tests, prompts, toolkit
pixi run -e report commentary-figures-check   # element codes -> scores -> Figures 1 and 2
pixi run -e report report                     # the technical report
python analysis/scripts/ai_ready_audit_records.py write   # needs the private run folder
```

As in earlier releases, the Commentary manuscript text is `export-ignore` and not in the archive; its figures and data are.
