# OpenAlex keyword series, 21 October 2026

Per-year counts of OpenAlex works (type article or review, published 2020 to 2025) whose title or
abstract matches a keyword query, retrieved from the public OpenAlex Works API on 21 October 2026
without an API key, together with a need-keyword query per topic, the twenty most-cited matched works
and a preliminary single-reviewer coding of their abstracts. Until December 2026 these files sat in
`legacy/community_demand/`; they moved here unchanged (same bytes, see `MANIFEST.json`) on 8 and
9 December 2026. The two scripts that wrote them are in `analysis/scripts/keyword_series/`.

## What reads it

| Reader | Uses |
|---|---|
| `analysis/scripts/build_report.py` | `das_ml_article_review` / `das_article_review` per year, 2020 to 2025: the column "Earlier keyword series, all works, two phrases" of the keyword-versus-screen table in the report's DAS section |
| `analysis/notebooks/01_das_semantic_screen.ipynb` | Same comparison, in the notebook |

## Files

| File | Content |
|---|---|
| `annual_title_abstract_article_review_counts.csv` | 42 rows: 7 queries x 6 years. Columns `query_id`, `year`, `count`, `all_article_review_count`, `per_100000_all_article_reviews` |
| `queries_primary.json` | Raw `group_by=publication_year` responses with URL and filter for 5 queries, including the denominator `all_article_review` |
| `queries_secondary.json` | Raw responses for 2 queries, including `das_ml_article_review` |
| `das_ml_article_review.json` | Standalone raw response for `das_ml_article_review`; its per-year counts equal the entry in `queries_secondary.json` |
| `all_article_review.json`, `das_article_review.json`, `earthquake_simulation_article_review.json`, `geodesy_ml_article_review.json`, `hydrology_ml_article_review.json`, `geodetic_deformation_ml_article_review.json` | Standalone raw responses of the queries assembled in `queries_primary.json` and `queries_secondary.json` (named there under `raw_file`). No script in the repository wrote them; the URL and filter of each are in the query files |
| `title_das.json`, `abstract_das.json`, `title_abstract_das.json`, `openalex_das_pilot.json` | Pilot DAS responses, 2020 to 2025, without the article/review filter: title only (1,598 works), abstract only (3,080), title or abstract (3,414), full text (6,260). Not read by any script |
| `das_need_annual.json`, `earthquake_simulation_need_annual.json`, `geodesy_ml_need_annual.json`, `hydrology_ml_need_annual.json` | Per-year responses of each topic query combined with the need keywords (data scarcity, data sharing, benchmark dataset, interoperability, standardization, training data and others), written by `collect_openalex.py` |
| `*_need_sample.json` (four files) | The six most-cited works matching each topic and need query, with abstracts, written by `collect_openalex.py` |
| `queries_need_and_sample.json` | URL, filter, count and per-year groups of the eight need queries above (41 DAS, 2 earthquake-simulation, 59 geodesy-ML and 387 hydrology-ML works) |
| `need_sample_20.json`, `need_sample_20.csv` | The 20 sampled works (six per topic; earthquake simulation has two): OpenAlex ID, DOI, title, year, citations at snapshot, abstract, landing page |
| `need_sample_20_coded.json`, `need_sample_20_coded.csv` | The same 20 works with a screen code and note, written by `assemble_analysis.py` |
| `manual_screening_summary.json` | Counts per screen code with the sampling rule and limitations |
| `growth_metrics.json` | 2020 and 2025 counts, 2025/2020 ratio, five-interval growth rate and the ratio normalized by all articles and reviews, for six queries |
| `MANIFEST.json` | SHA-256 of each file above |

## Queries

Every query also carries the filter `from_publication_date:2020-01-01,to_publication_date:2025-12-31,type:article|review`.
Counts are the 2020 to 2025 totals in the raw response (`meta.count`).

| `query_id` | Added `title_and_abstract.search` clause | Works, 2020 to 2025 |
|---|---|---|
| `das_article_review` | `"distributed acoustic sensing"` | 1,422 |
| `das_ml_article_review` | `"distributed acoustic sensing" AND ("machine learning" OR "deep learning")` | 193 |
| `earthquake_simulation_article_review` | `earthquake AND ("rupture simulation" OR "wavefield simulation" OR "synthetic seismograms")` | 248 |
| `geodesy_ml_article_review` | `(geodesy OR geodetic OR GNSS) AND ("machine learning" OR "deep learning")` | 1,050 |
| `geodetic_deformation_ml_article_review` | `(geodesy OR geodetic OR "crustal deformation" OR "geodetic time series") AND ("machine learning" OR "deep learning")` | 180 |
| `hydrology_ml_article_review` | `(hydrology OR hydrological) AND ("machine learning" OR "deep learning")` | 4,495 |
| `all_article_review` | none (denominator) | 38,807,493 |

## Derivation of the CSV

For each query in `queries_primary.json` followed by `queries_secondary.json`, and each year from 2020 to 2025:

- `count` is the `groups` entry for that year (0 if the year is absent);
- `all_article_review_count` is the `all_article_review` count for the same year;
- `per_100000_all_article_reviews` is `count / all_article_review_count * 100000`, rounded to 6 decimals.

`analysis/scripts/keyword_series/assemble_analysis.py` applies these rules. On 9 December 2026 it was rerun on a
scratch copy of this folder (default pixi environment, Python 3.12) and rewrote the CSV, `growth_metrics.json`,
`need_sample_20_coded.json`, `need_sample_20_coded.csv` and `manual_screening_summary.json` byte for byte.

## Scripts

| Script | Does | Network |
|---|---|---|
| `analysis/scripts/keyword_series/collect_openalex.py` | Runs the four need queries (per-year counts and six most-cited works each) and writes the `*_need_*` files, `queries_need_and_sample.json` and `need_sample_20.*` into `--out` | Yes: OpenAlex, no key. Refuses any folder under `data/`. Its 2026 API syntax may be obsolete |
| `analysis/scripts/keyword_series/assemble_analysis.py` | Reads this folder (or `--inputs`) and writes the CSV, `growth_metrics.json`, the coded sample, the screening summary, and `provenance_manifest.json` (SHA-256 of the input JSON files) into `--out` | No. Refuses any folder under `data/` |
| `analysis/scripts/keyword_series/fetch_raw_responses.py` | Downloads again the responses of the 11 `group_by=publication_year` queries whose URLs are recorded in `queries_primary.json`, `queries_secondary.json`, `queries_need_and_sample.json` and `data/openalex/2026-10-21/manifest.json` (`--include-samples` adds the four need samples), into a folder given with `--out`, with a receipt per request | Yes: OpenAlex, no key. Refuses any folder under `data/` |

On 21 October 2026 `collect_openalex.py` and `assemble_analysis.py` wrote into this folder. Since 9 December 2026 both
require `--out` and refuse any folder under `data/`, so a rerun cannot overwrite the frozen files.
`assemble_analysis.py --out <new folder>` with the default inputs rebuilds the CSV, `growth_metrics.json`,
`need_sample_20_coded.*` and `manual_screening_summary.json` byte for byte (checked 9 December 2026). The run-together
words in `manual_screening_summary.json` ("onlytwo", "by20") come from the script's strings and are kept as recorded.
The `provenance_manifest.json` it writes also hashes the input JSON files; it is not part of the snapshot.

No script in the repository wrote the seven `*_article_review.json` responses; their URLs are in the query files.
`fetch_raw_responses.py` downloads them (and the four need series) again, but live counts change: OpenAlex
re-indexes continuously, so a fresh download will not match the frozen bytes or the 21 October 2026 counts. Compare
`meta.count` and the per-year groups (the receipt lists the frozen file's SHA-256 next to the new one), not hashes.

The screen codes in `assemble_analysis.py` are hard-coded by topic and rank. They belong to this snapshot
only: a refreshed search changes the ranking, and applying them to it would be invalid. New coding must
bind stable paper IDs, for example with `analysis/ai_readiness/`. Some codes and notes carry labels from the
October 2026 framing, which asked whether papers requested a specific set of shared Earth-science data
holdings (`outside_target_earth_science_scope`, and notes that mention "targeted" or "proposed" holdings).
They are kept as written, with the data.

The twenty-work sample is most-cited, not random, and coded by one reviewer from title and abstract;
three abstracts are missing. It gives no prevalence, demand or adoption estimate. Do not turn its code
counts into percentages of a field.

## Caveat

These are keyword activity series. A title or abstract match does not show that a paper used DAS, used AI, or
asked for shared data, and stemmed search adds false positives. Do not read the counts or the per-100,000 rates
as prevalence of AI use in a field. OpenAlex indexes change daily, so a live query today returns different
numbers; the re-query receipts in `docs/` record how much they moved.
