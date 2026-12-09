# Semantic screen of DAS abstracts: method record

Run on 29 October 2026, checks added on 6 November 2026. This note records how the distributed acoustic
sensing (DAS) corpus was harvested and screened with the Claude API, what the screen returned, and what
remains before its shares can be reported as validated. The frozen outputs are in
`data/semantic_screen/das_topic_2026-10-29/`; the report's section 2 and notebook 01 read them.

## What the screen measures

The keyword baseline is the frozen OpenAlex count of articles and reviews with "distributed acoustic
sensing" in title or abstract (`data/openalex/2026-10-21/`): 118 in 2020 to 424 in 2025. A keyword match
shows activity, not use. The semantic screen reads each title and abstract and labels:

- `ai_role`: AI as a method, AI as the subject, none, or unclear;
- AI method families and measurement families (`analysis/ai_readiness/modality_codebook_v0.1.json`);
- `das_used`: whether the paper's own analysis uses DAS data;
- a one-line rationale, model, prompt hash and timestamp.

A missing abstract is `unclear`, never negative. The reported share is AI as a method among abstracts
whose analysis uses DAS, per year, with the missing-abstract count beside it. A title and abstract label
is screening evidence: it does not establish actual use, which needs the full text.

## How it was run

| Step | Command | Result |
|---|---|---|
| Topic frame | `analysis/literature_study/config.das_topic.json` (`frame.kind: topic`), the same filter as the frozen counts | 6 queries, one per year |
| Harvest | `pixi run -e semantic das-harvest` into `runs/das_topic_2026-10-29/` | 18 pages, `frame_complete: true`, 1,423 unique works |
| OpenAlex counts per year, 2020 to 2025 | from the harvest | 118, 137, 194, 238, 312, 425 (2024 and 2025 one higher than the frozen snapshot) |
| Prepare | `das-screen-prepare` | 1,264 requests, 159 works without abstract |
| Measured input | `count_tokens` on 40 requests | 3,330 tokens per request, system prompt included |
| Pilot | `das-screen-pilot`, 5 abstracts, Claude Opus 5.5, effort medium | 5 valid labels, $0.046, median 152 output tokens |
| Batch | `das-screen-submit`, then `das-screen-collect` and `das-screen-aggregate` | see below |

OpenAlex rejects `sort=id:asc` (HTTP 400); the harvester sorts by `publication_date:asc`, which works
with cursor paging. Pages beyond the first of each year need an existing key in `OPENALEX_API_KEY`. The
keys were read from a key file outside the repository into the command environment only; no key was
written to the run folder (checked by search). The tools create no key.

Pilot labels, read against the abstracts: a dark-matter paper that mentions DAS is `das_used: no`; two
railway papers that apply a neural network to DAS are `ai_as_method`; a train-tracking algorithm and a
DAS instrument-response study are `none`. All five agree with a reading of the abstract.

## Batch results, 29 October 2026 (not validated)

Batch `msgbatch_01HdBu5onQdhwxu6adW2ZjqL`, Claude Opus 5.5, effort medium, prompt hash `fea5a7ac...`,
submitted 21:02 UTC, ended 21:16 UTC. All 1,264 requests succeeded; 1,262 passed validation and 2 had
rationales over 40 words (kept as `unclear`). Recorded cost $4.48 at batch prices; 4.59 million input
tokens were read from the prompt cache. The frozen copy of the outputs is
`data/semantic_screen/das_topic_2026-10-29/` (`screen_semantic.jsonl`, `summary.json`, `summary.csv`).

| Year | Works | No abstract | Analysis uses DAS | AI as method among those | Share | Wilson 95% |
|---|---|---|---|---|---|---|
| 2020 | 118 | 18 | 85 | 13 | 15.3% | 9.2 to 24.4% |
| 2021 | 137 | 10 | 98 | 16 | 16.3% | 10.3 to 24.9% |
| 2022 | 193 | 17 | 142 | 26 | 18.3% | 12.8 to 25.5% |
| 2023 | 238 | 25 | 186 | 42 | 22.6% | 17.2 to 29.1% |
| 2024 | 312 | 34 | 243 | 59 | 24.3% | 19.3 to 30.0% |
| 2025 | 425 | 55 | 325 | 93 | 28.6% | 24.0 to 33.8% |

The Wilson intervals cover label sampling only, not classifier error. Of the 249 papers the screen marks
as using DAS with AI as a method, 198 name deep learning, 47 classical ML, 14 a generative model and 3 a
foundation model; 22 state ML without a family (labels can overlap).

Multimodality caution: 120 of the papers with two or more measurement families pair `seismic_elastic`
with `other`, mostly distributed temperature sensing on the same fiber. That share (15% in 2020, 18% in
2025) depends on whether temperature sensing counts as a separate family. It is not reported until that
is decided.

## Keyword baseline

Keyword co-occurrence from the frozen 21 October 2026 series
(`data/openalex_keyword_series/2026-10-21/annual_title_abstract_article_review_counts.csv`, queries
`das_article_review` and `das_ml_article_review`). This is not a semantic result.

| Year | DAS articles and reviews | with "machine learning" or "deep learning" | Share |
|---|---|---|---|
| 2020 | 118 | 12 | 10.2% |
| 2021 | 137 | 13 | 9.5% |
| 2022 | 194 | 21 | 10.8% |
| 2023 | 238 | 34 | 14.3% |
| 2024 | 311 | 42 | 13.5% |
| 2025 | 424 | 71 | 16.7% |

The semantic screen is higher because it also counts named methods (CNN, U-Net, random forest) written
without the generic phrase. The two series have different denominators; the checks below recompute the
keyword share on the abstracts the screen labeled.

## Checks added 6 November 2026

`docs/das_screen_checks_2026-11-06/checks.json` (`analysis/scripts/das_screen_checks.py`) holds counts only. None
of them validates the labels.

- A second batch, `msgbatch_01K4bnZbSjUVPqLqgAyxp174`, used the same requests, model and prompt hash at
  $4.46, for test-retest agreement.
- The keyword share is recomputed on the abstracts the screen labeled. The comparison above uses
  different denominators and two phrases, so it overstates the gap.
- Bounds count every unknown work as not AI and then as AI.
- A new harvest on 2026-11-06 returned 1,412 works against 1,423. OpenAlex also lists one 2022 DOI under
  two records, so 2022 has 193 works against its count of 194.

## Validation, pending

`validation-sample --n-per-stratum 8 --seed das-validation-2026-10-29` drew 130 abstracts across 22
year x model-label strata (`validation_design.json`). Two blank sheets, `validation_coder_A.csv` and
`validation_coder_B.csv`, are in the gitignored run folder. Each coder, independently and without opening
`screen_semantic.jsonl`:

- reads `analysis/ai_readiness/semantic_screen_codebook_v0.1.md` and codes from title and abstract only;
- fills `human_ai_role` (ai_as_method, ai_as_subject, none, unclear), `human_das_used` (yes, no,
  unclear), and optionally `human_ai_method_families` and `human_measurement_families` as codebook names
  separated by `;`;
- leaves `coder_id` as A or B and uses `notes` for hard cases.

The two coders then agree on `validation_adjudicated.csv`, and:

```sh
python -m ai_readiness.semantic_screen validate --out runs/das_topic_2026-10-29/semantic \
  --human validation_adjudicated.csv --human2 validation_coder_B.csv
python -m ai_readiness.semantic_screen aggregate --out runs/das_topic_2026-10-29/semantic_validated \
  --validation runs/das_topic_2026-10-29/semantic/validation_metrics.json
```

`validate` reports unweighted and design-weighted precision and recall. Each coded row is weighted by
N/n of its stratum, because "none" strata are sampled at about 1 in 10 to 1 in 30 and unweighted recall
would hide misses there. The second `aggregate` needs `screen_semantic.jsonl` copied into the new folder.
Any figure caption uses the weighted values. Until then every share above is model output.
