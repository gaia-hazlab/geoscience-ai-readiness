# Provenance

Where the inputs of the report and the Commentary come from, how they are pinned, and where material
removed from the repository can be found.

## Frozen inputs

| Path | Retrieved | Pinned by | Read by |
|---|---|---|---|
| `data/openalex/2026-10-21/` | 21 October 2026, OpenAlex Works API, no key | `manifest.json` (query URLs, SHA-256) | `scripts/build_report.py`, `scripts/requery_check.py` |
| `data/openalex_keyword_series/2026-10-21/` | 21 October 2026, OpenAlex Works API, no key | `MANIFEST.json` | `scripts/build_report.py`, `scripts/explore_das_semantic.py`, notebook 01 |
| `data/semantic_screen/das_topic_2026-10-29/` | harvest 29 October 2026; model screen the same day | `MANIFEST.json` | `scripts/build_report.py`, `scripts/requery_check.py` (manifest hashes), `scripts/explore_das_semantic.py`, notebook 01 |
| `docs/<topic>_<date>/` | see [docs/README.md](README.md) | receipts in each folder; `SHA256SUMS.txt` | report, notebooks, Commentary |

`pixi run -e report requery-offline` checks the hashes of the 12 frozen files named in the manifests
that `scripts/requery_check.py` reads. `scripts/verify_release.py` checks every tracked release file against
`SHA256SUMS.txt`.

## DAS publication counts

`data/openalex/2026-10-21/` holds two OpenAlex `group_by=publication_year` responses:

- numerator: works typed article or review whose title or abstract matches the quoted phrase
  "distributed acoustic sensing", 2020 to 2025, all fields;
- denominator: all indexed articles and reviews in the same years.

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| DAS articles and reviews | 118 | 137 | 194 | 238 | 311 | 424 |

These aggregate counts are not a probability sample, so they carry no sampling interval. Index coverage,
missing abstracts, language coverage, backfilling and publication lag are not corrected, and the
worldwide denominator is not a geoscience denominator. A live query returns different counts: the
re-query of 7 December 2026 gave 100 to 420 over the same years (`docs/requery_2026-12-07/summary.json`,
`das_series`). These counts are the topic frame of the DAS semantic screen, which
`standalone/config.das_topic.json` harvests as records.

## Public summaries of private runs

Runs that hold raw responses, per-record third-party text or draft codings stay in the gitignored
`runs/` folder. Their public summaries are in `docs/`:

| Folder | Run | Published | Kept private |
|---|---|---|---|
| `docs/requery_2026-12-07/` | `scripts/requery_check.py --with-hf` | comparison table, live counts, summary, 109 request receipts | raw responses, per-metric comparison rows, Hugging Face top-download lists |
| `docs/archive_offerings_2026-12-07/` | web-reading AI agents, no script | 126 rows with stated volume and source URL | page quotes and notes |
| `docs/ai_ready_audit_2026-12-07/` | `scripts/ai_ready_audit_*.py`, `tools/ai_readiness/readiness_audit.py` | harvest totals, 21 receipts, model-coding summary, validation design | harvested records, frame, model screen, validation sheet |

Receipt URLs were checked for key, token and e-mail parameters; none carried one. Each folder README
names the command, the date and the source file of every number.

## Manifests in `provenance/`

| File | Content |
|---|---|
| `release_validation_2026-11-06.json` | Checks recorded on 6 November 2026 for 0.4.0 plus the corrections that became the report of that date (tests, notebooks, report build, re-query) |
| `source_manifest.json` | Original paths and hashes of the files copied in at version 0.3.0 (29 October 2026). Hashes are historical; files changed since are verified by `SHA256SUMS.txt`. Entries for removed paths were dropped on 8 December 2026; moved files carry `moved_from` |
| `ai_readiness_source_hashes.json` | Hashes of the `tools/ai_readiness` files imported from metascience commit `dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f`; files removed on 8 December 2026 are listed under `removed_2026-12-08` |

## Removed material

After release 0.5.0 the repository was narrowed to the two deliverables. Removed: the proposal-era
figure package and its reference exports and receipts, the October 2026 community-demand and targeted
evidence analysis, the snapshot of Denolle-Lab/metascience-and-AI, the protocol and toolkit of the
full-text adoption study (never run), superseded re-query files and notes written for an Eos Opinion.
All of it is in release 0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507) and in the git
history. `CHANGELOG.md` lists every path.

## Excluded from the repository

Proposal text, budgets, personnel disclosures, e-mail records, unpublished partner holdings, article
PDFs and full text, credentials and caches. The Commentary manuscript is tracked but `export-ignore`,
so it is not in the release archives.
