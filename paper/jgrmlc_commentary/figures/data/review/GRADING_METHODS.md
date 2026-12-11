# How the Commentary figure grades were coded

Since 11 December 2026, Figures 1 and 2 are drawn from **element codes**: each rubric criterion is split into the
elements its wording names, and each element is coded 1, 0, N/A or U. That method is the next section and is final.
The sections after it describe the earlier encodings, kept for comparison: the documentation codes 0/1/2 of
10 December 2026 (`../figure1_rubric.csv`, `../figure2_rubric_simulations.csv`) and the percent grades of
7 December 2026 (`../figure1_grades.csv`). No figure is drawn from them.

## Element coding: the method behind Figures 1 and 2 (11 December 2026, final)

**Why.** On the 0/1/2 scale nearly every criterion of every dataset was coded 1 ("documented, but incompletely"), so the
AI readiness scores of Figure 2 sat between 0.88 and 1.33 on a 0 to 2 scale and could not separate datasets. Splitting
each criterion into its elements records *what* is documented, and turns a partial grade into a share.

**The elements.** `analysis/instrument/rubric_elements.csv`: 72 elements taken from the wording of the rubric
(`analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`), approved by M. Denolle on
11 December 2026. Elements per criterion: A1 7, A2 8, A3 6, A4 6, B1 8, B2 8, B3 4, B4 3, B5 10, B6 6, B7 6.

**Codes.**

| Code | Meaning | Recorded with it |
|---|---|---|
| 1 | stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters | verbatim quote, source id, location |
| 0 | not found, or mentioned only in general terms (flag `mentioned_only`) | where the coder looked |
| N/A | does not apply to the dataset's stated use | the reason |
| U | the place it would be documented could not be reached | the place |

Fixed N/A cases, the same for every dataset: B1.5 for observations; B2.2 when the stated use has no targets; B4 when no
augmentation is applied or named; B5 by learning regime (supervised: B5.1 to B5.5 apply; self-supervised: B5.6 to
B5.8; pseudo-labels: all ten); B6.4 and B6.5 when no dimensionality reduction is applied or named.

**Scores.** A criterion's percent is (elements coded 1) / (elements coded 1 or 0); N/A and U are left out. A is the
mean of A1 to A4, B the mean of B1 to B7, and AI readiness = (A + B) / 2. Criteria weigh equally (decision of
M. Denolle, 11 December 2026); `docs/rubric/index.html` recomputes the scores with weights a reader chooses.

**Datasets.** The 9 datasets of Figure 1 (T1 to T9; T9 Cook Inlet DAS added 10 December 2026) and the 21 simulation
datasets of Figure 2 (S01 to S21), 30 in all. Curated benchmarks for the Figure 2 mean: S01 to S21 except S08 and S09
(uncurated releases), plus T2 WeatherBench 2: 20 datasets.

**Procedure.** Two Claude Code workflows, prompts and records in `workflows/rubric_elements_2026-12-11/`: per dataset a
source registry, three independent coders (auditor, reproducer, literalist), a majority resolver, a skeptic on every
element that is not a unanimous 1, and a quote checker on every 1; then 11 calibration judges across datasets, and a
second quote check on the 22 elements calibration raised to 1 (20 kept, 2 reverted). Counts per step, provenance and
limits: `workflows/rubric_elements_2026-12-11/README.md`.

**Outputs** (`../rubric_elements/`): `element_codes.csv` (2160 rows with every intermediate code), `sources.csv` (729
sources with URL, version and access date), `item_scores.csv`, `dataset_scores.csv`, `criterion_means.csv`, and
`review/` (structured agent outputs and distilled agent logs). `check_figures.py` checks that every 1 has a quote and
a registered source and that the scores recompute from the codes.

## Percent grades (7 December 2026, superseded)

For eight curated training datasets, each percent grade codes one of eleven criteria (A1 to A4 analysis readiness, B1 to B7 readiness for training) from the dataset's own public documentation: its paper, data card, README, repository and DOI landing page. Two coders produced the percent grades. The adopted grades come from the second.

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

## Rubric documentation coding, 0/1/2 (10 December 2026, superseded on 11 December 2026)

From 10 to 11 December 2026 both figures used the documentation scale of the rubric the Commentary proposes
(`analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`). The percent grades above remain in
`../figure1_grades.csv` for comparison and for `make_figures.py --percent`; no figure is drawn from them.

**Object of a code.** One dataset, one criterion, for the use the dataset's own authors state, quoted with its source
in `rubric_documentation_uses.csv`. The stated use is one use among others; it is not a list of the tasks the data can
serve, and the Commentary does not prescribe tasks. A different use changes which elements are required: for
self-supervised pretraining, which needs only the data, labels (B5) would be N/A.

**Scale.** Documentation only:

| Code | Meaning |
|---|---|
| 0 | an element the stated use requires is confirmed missing (looked for where it would be, absent) |
| 1 | documented, but incompletely: another team could not check it from the public record alone |
| 2 | another team can verify it from the public record (paper, data card, README, repository, files) |
| U | the place it would be documented could not be reached or read |
| N/A | the criterion does not apply to the stated use; reason given |

The instrument's second scale, adequacy for a declared use (S, C, N, U), is not coded: the Commentary declares no use.

**Datasets.** The 8 curated observational datasets of Figure 1, and the 22 simulation datasets Figure 2 uses: 20
curated benchmarks (WeatherBench 2 among them, coded once as Figure 1's T2) and 2 uncurated releases (Geo-INQUIRE SDL
rupture scenarios, CyberShake Study 22.12). Selection: `workflows/rubric_documentation_2026-12-10/build_args.py`.

**Procedure** (run `wf_97f055c8-27d`, 173 agents, Claude Opus 5.5, none failed; steps and prompts in
`workflows/rubric_documentation_2026-12-10/`): an agent records the authors' stated use; three coders code the 11
criteria independently (documentation auditor, reproducer from another team, rubric literalist), told to ignore the
earlier percent grades; a resolver takes the majority code (middle code if all differ); a skeptic tries to refute every
0, 2, U and N/A against the public record; one calibration judge makes equal facts get equal codes across all 29
datasets. Changes: skeptic 12 cells, calibration 7. One rule was then applied by the main Claude Code session
(`overrides.csv`): B7 is 0 when the authors state no partition at all, even if identifiers would let a user build one.
It changed STEAD B7 and Caravan B7 from 1 to 0 and is flagged for the authors.

**Scores.** Codes are not summed in Figure 1. Figure 2 places each dataset by its AI readiness, the average of two
means: A, the mean code (0, 1, 2) over A1 to A4, and B, the mean code over the B criteria (B1 to B7) that apply to its
stated use; N/A and U are left out, and each group weighs equally whatever its number of criteria (`readiness` in
`make_figures.py`). The disk's left half is filled to A and its right half to B. The point for simulation archives,
"if curated", sits at the mean of the 20 curated benchmarks' scores. These means summarize; the cell that limits a use
can be a single 0 (STEAD and Caravan B7, Sen1Floods11 A1).

**Cook Inlet DAS (T9).** Added on 10 December 2026 in a second run of the same protocol (7 agents; record
`rubric_documentation_raw_T9.json`), with the calibration judge reading the first run's tables as reference. Marine
Denolle is a co-author of this release. Its authors state it as the released output of a study (denoised waveforms and
P and S picks), not as training labels. All its cells are 1 except B4 (N/A).

**Results** (recounted from the committed tables by `compare_rubric.py` and `make_figures.py`):

| Measure | Value |
|---|---|
| Figure 1 codes (99 cells, 9 datasets) | 89 at 1; 3 at 0 (Sen1Floods11 A1, STEAD B7, Caravan B7); 1 at 2 (AQ-Bench A4); 6 N/A (B4 for STEAD, Cook Inlet DAS, WeatherBench 2, AQ-Bench, Caravan, GeoPlant: no augmentation applied or named in the stated use); no U |
| Simulation codes (21 datasets coded only for Figure 2, 231 cells) | 162 at 1, 48 at 2, 19 N/A, 1 U, 1 at 0 |
| A, B and AI readiness, Figure 1 datasets | STEAD 1.00, 0.83, 0.92; Caravan 1.00, 0.83, 0.92; Sen1Floods11 0.75, 1.00, 0.88; AQ-Bench 1.25, 1.00, 1.13; QuakeFlow DAS, Cook Inlet DAS, WeatherBench 2, OceanBench, GeoPlant 1.00, 1.00, 1.00 |
| Curated simulation benchmarks (20) | mean A 1.23, B 1.22, AI readiness 1.22; AI readiness range 1.00 to 1.63 |
| A, B and AI readiness, simulations plotted | ClimSim 1.50, 1.17, 1.33; HEMEW-3D 1.00, 1.33, 1.17; SDL rupture scenarios 1.00, 1.25, 1.13 (4 B criteria apply); The Well 1.00, 1.17, 1.08; OpenFWI 1.00, 1.00, 1.00; CyberShake 1.00, 1.00, 1.00 (4 B criteria apply) |
| Three coders unanimous before resolution | 86 of 99 (Figure 1: 78 of 88 in the first run, 8 of 11 for Cook Inlet DAS); 171 of 231 (simulations) |
| Agreement with the first recode of the same day (first eight datasets) | 77 of 88 |
| Agreement with the 7 December percent grades mapped by meaning (0 to 0; 25, 50, 75 to 1; 100 to 2) | 81 of 88; kappa 0.66 on the 83 cells both code 0, 1 or 2 |

**Limits.** All coders are AI models reading public documents. Agreement between them is agreement between AI
procedures, not inter-rater reliability. The three-level scale puts almost every observational cell at 1, so Figure 1
separates datasets only where an element is missing or verifiable. The 0 versus 1 boundary carries most of the
weight and is the most rule-dependent call (the B7 override is one example). Not adopted by the authors; not checked
cell by cell by a person.

### Superseded: first recode (10 December 2026)

Run `wf_861ce617-e55` (33 agents) coded the 88 Figure 1 cells on documentation and adequacy (S, C, N, U) for a task the
session had chosen, with one coder working as a task-adequacy assessor. The authors dropped adequacy because the
Commentary declares no use, and the documentation coding was rerun alone as described above. Record:
`figure1_rubric_raw.json`, `figure1_rubric_first_run_2026-12-10.csv`,
`workflows/figure1_instrument_recode_2026-12-10/`.
