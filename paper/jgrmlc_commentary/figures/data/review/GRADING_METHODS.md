# How the Figure 1 grades were coded

Figure 1 shows, for eight curated training datasets, a readiness percentage for each of eleven criteria (A1 to A4 analysis readiness, B1 to B7 readiness for training). Each percentage is a code assigned from the dataset's own public documentation: its paper, data card, README, repository and DOI landing page. Two coders produced the grades. The adopted grades (`../figure1_grades.csv`) come from the second.

## The codes

| Code | Meaning |
|---|---|
| 0 | not addressed in the documentation |
| 25 | mentioned without detail |
| 50 | partly documented or partly satisfied |
| 75 | mostly, with minor gaps |
| 100 | fully, so that another team could check it |
| NA | the criterion does not apply to this dataset and task; a reason is required |

Criterion definitions are those of the task-conditioned readiness instrument (`analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`). A grade describes what the documentation lets a user establish for the named training task, not the quality of the underlying data.

## Coder 1: first pass (single reader)

- Who: Claude (Anthropic, Opus 5.5), one pass, 7 December 2026.
- Inputs: for five datasets (STEAD, WeatherBench 2, Sen1Floods11, Caravan, OceanBench), the dataset as recalled from its paper, without opening the sources in that session. For three datasets (QuakeFlow DAS, AQ-Bench, GeoPlant), the data card or paper read that day, sometimes through search summaries.
- Output: one code per cell with a one-line basis, marked PROPOSED. Archived as `figure1_grades_v1_firstpass.csv`.
- Known weaknesses: recall instead of reading for five datasets, a single perspective, no check across datasets. Two errors of fact in the basis lines were later found: WeatherBench 2 does not prescribe training, validation and test years (only the evaluation year is fixed), and AQ-Bench re-splits large station clusters without reporting how many independent clusters remain.

## Coder 2: adversarial review (adopted)

- Run: workflow ` (internal review run)`, 7 December 2026, 34 AI agents (Claude Opus 5.5), none failed.
- Step 1, three skeptics per dataset. Each received the rubric, the first-pass grades and bases, and the starting sources, and was told to try to refute every grade, to default to lower or cannot-verify when evidence was missing, to quote at most 25 words with a source, and never to invent a fact, quote or URL. Each used a different lens:
  - documentation auditor: find the exact statement in the paper, card, README or repository that supports the grade;
  - practitioner: look for known problems in later literature and issue trackers (label errors, duplicates, leakage, re-splits, bias);
  - rubric literalist: check that each basis answers what the criterion asks, and that NA is justified.
- Step 2, one resolver per dataset. A grade changed only if at least two skeptics agreed on the direction, or one skeptic had a quoted source the others did not contradict. Split reviews without evidence kept the first-pass grade. Every skeptic's vote and any dissent are recorded.
- Step 3, one calibration judge across all eight datasets, checking that the same evidence receives the same code in every row (for example, an unversioned dataset with silent updates gets 50 for A1 everywhere; augmentation that is not addressed is 0, not NA). It raised 7 issues; all were applied.
- Outputs: `figure1_adversarial_review.md` (every change with evidence and source), `figure1_grades_reviewed.csv` (original and reviewed code per cell), `figure1_review_raw.json` (full verdicts).
- Adoption: the reviewed codes became `../figure1_grades.csv` on 7 December 2026, accepted by M. Denolle. Per-cell expert checking by a domain specialist for each dataset is still recommended before publication.

## How the two coders differ

Computed by comparing the two tables (`coder_agreement.json`); 84 cells carry a number in both, 4 changed from NA to a number.

| Measure | Value |
|---|---|
| Exact agreement | 31 of 84 cells |
| Agreement within one step (25 points) | 78 of 84 |
| Quadratic weighted kappa (five levels) | 0.61 |
| Mean absolute difference | 17.6 points |
| Mean signed difference (reviewed minus first pass) | -14.6 points |
| Mean change, analysis criteria A1 to A4 | -18.8 points |
| Mean change, training criteria B1 to B7 | -12.0 points |
| Largest drops by criterion | B7 domain partition -31.2; A1 provenance -25.0; A2 comparability -21.9 |
| Criteria that rose | B4 augmentation +12.5 (papers describe augmentations the cards omit); B3 noise +3.1 |

The first pass was systematically generous. It credited documentation that sits upstream (for example ERA5's own quality notes counted toward WeatherBench 2), counted rows instead of independent units, accepted license and split statements without checking the repository, and used NA for augmentation where the rubric requires a reason. The review found more evidence in companion papers for two datasets (QuakeFlow DAS, Sen1Floods11), which is why five codes rose.

## What the comparison means for the figures

- No cell remains at 100%. Domain partition (B7) halves for the four datasets the first pass rated best, and falls to 0 for STEAD and Caravan, which define no partition (no train, validation or test sets, and no out-of-domain test).
- Analysis readiness of the curated datasets is mostly 50 to 75, not near 100: licenses are missing or conflicting, versions are absent, and processing between source and release is partly documented.
- Training scores used in Figure 2 (mean over B1 to B3 and B5 to B7) fall by 0 to 21 points per dataset.

## Limits

Both coders are AI models reading public documents; neither is an independent human coder, so the kappa above measures agreement between two AI procedures, not inter-rater reliability in the usual sense. The review lowers codes when evidence is not found, so a grade can be low because documentation is hard to find rather than absent. Sources that blocked automated access were read through archived copies or not at all; the review report lists them.

## Recoding on the instrument's scales (10 December 2026)

The Commentary proposes a rubric that grades documentation and, once a use is declared, adequacy for that use. Figure 1
now uses its documentation scale. `../figure1_rubric.csv` codes each of the 88 cells on the scales of the task-conditioned instrument
(`analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`):

| Scale | Codes |
|---|---|
| Documentation | 0 a required element is confirmed missing; 1 incomplete; 2 another team can verify it; U unassessed or insufficient evidence; N/A inapplicable, with a reason |

- Run: workflow `wf_861ce617-e55`, 10 December 2026, 33 AI agents (Claude Opus 5.5), none failed. Three coders per
  dataset, each with one lens (documentation auditor, task-adequacy assessor, rubric literalist), coded blind to the
  mapping of the percent grades, from the evidence gathered by the adversarial review and the datasets' own
  documentation. One resolver per dataset (majority, otherwise the middle documentation code and the more cautious
  adequacy, unless one coder cited an uncontradicted source). One calibration judge across the eight datasets changed
  4 cells (Caravan B4, AQ-Bench B4, OceanBench B7, WeatherBench 2 A4). Full record: `figure1_rubric_raw.json`.
- Not yet adopted by the authors and not checked cell by cell by a person.

`../../compare_rubric.py` tests the percent grades against the recoding and writes `rubric_vs_percent.json`. Mapping
the percent codes by meaning (0 to 0; 25, 50, 75 to 1; 100 to 2):

| Measure | Value |
|---|---|
| Documentation codes, recoding | 73 cells at 1, 13 at 0, 2 at 2, none U or N/A |
| Exact agreement with the mapped percent grades | 80 of 88 (6 cells 1 to 0, 2 cells 1 to 2) |
| Cohen's kappa on 0, 1, 2 | 0.60 |
| Three-coder unanimity, before resolution (81 cells coded by all three) | documentation 68 |

What the test shows: on the instrument's three-level documentation scale almost every cell is "incomplete", so
documentation alone no longer separates the datasets; the five-step percent scale was resolving degrees of
incompleteness.

Adequacy dropped (10 December 2026). The run above also coded adequacy (S, C, N, U) for a task inferred from each
dataset's paper. The authors declined it: the Commentary declares no task for these datasets and does not prescribe
one, so adequacy has no use to be judged against. The adequacy codes remain in `figure1_rubric_raw.json` as a record
of the run; they were removed from `../figure1_rubric.csv` and are not shown, counted or cited.
