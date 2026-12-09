# OpenAlex keyword series, 21 October 2026

Per-year counts of OpenAlex works (type article or review, published 2020 to 2025) whose title or
abstract matches a keyword query, retrieved from the public OpenAlex Works API on 21 October 2026
without an API key. Until December 2026 these files sat in `legacy/community_demand/`; they moved
here unchanged (same bytes, see `MANIFEST.json`) when `legacy/` was removed.

## What reads it

| Reader | Uses |
|---|---|
| `scripts/build_report.py` | `das_ml_article_review` / `das_article_review` per year, 2020 to 2025: the column "Earlier keyword series, all works, two phrases" of the keyword-versus-screen table in the report's DAS section |
| `notebooks/01_das_semantic_screen.ipynb` | Same comparison, in the notebook |

## Files

| File | Content |
|---|---|
| `annual_title_abstract_article_review_counts.csv` | 42 rows: 7 queries x 6 years. Columns `query_id`, `year`, `count`, `all_article_review_count`, `per_100000_all_article_reviews` |
| `queries_primary.json` | Raw `group_by=publication_year` responses with URL and filter for 5 queries, including the denominator `all_article_review` |
| `queries_secondary.json` | Raw responses for 2 queries, including `das_ml_article_review` |
| `das_ml_article_review.json` | Standalone raw response for `das_ml_article_review`; its per-year counts equal the entry in `queries_secondary.json` |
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

The script that wrote the CSV, `legacy/community_demand/assemble_analysis.py`, was removed with `legacy/`: it also
read a twenty-paper need sample that is no longer in the repository, so it could not run here. It is in release
0.5.0 on Zenodo (doi:10.5281/zenodo.24990507). On 8 December 2026 the CSV was recomputed from the two query
files with the three rules above, in Python 3, and matched the committed file byte for byte.

## Caveat

These are keyword activity series. A title or abstract match does not show that a paper used DAS, used AI, or
asked for shared data, and stemmed search adds false positives. Do not read the counts or the per-100,000 rates
as prevalence of AI use in a field. OpenAlex indexes change daily, so a live query today returns different
numbers; the re-query receipts in `docs/` record how much they moved.
