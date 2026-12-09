# Figure 1 adversarial review, 7 December 2026

| Item | Value |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/review/figure1_review_raw.json`, `figure1_grades_reviewed.csv`, `figure1_adversarial_review.md`; through the adoption step, `paper/jgrmlc_commentary/figures/data/figure1_grades.csv` |
| Date | 7 December 2026, 17:30 US Pacific (2026-12-08 01:30 UTC); 26 minutes |
| Model | Claude Opus 5.5 (`claude-opus-5-5`, the run's default model) |
| How it ran | Claude Code Workflow tool, script `figure1-adversarial-review.js`, input `args.json`; 34 agents, none failed |
| Inputs | `args.json`: the eight datasets, their starting sources and the 88 first-pass grades with a one-line basis each (the first pass is `review/figure1_grades_v1_firstpass.csv`); the rubric text inside the script, condensed from `analysis/instrument/` |
| Result | Of 88 grades after calibration: 31 upheld, 5 raised, 48 lowered, 4 changed from NA to a number. The calibration judge raised 7 issues, all applied |

## Steps

1. Refute: three skeptic agents per dataset (documentation auditor, practitioner, rubric literalist) try to refute each of the 11 grades from the dataset's own documentation.
2. Resolve: one agent per dataset resolves the three verdicts per criterion. A change needs two skeptics agreeing on its direction, or one with a quoted source the others did not contradict.
3. Calibrate: one agent checks across datasets that equal evidence gets equal grades.
4. Write: one agent writes the three review files.

## Before and after the run

The first-pass grades were not produced by this workflow. The main Claude Code session wrote them the same evening: for STEAD,
WeatherBench 2, Sen1Floods11, Caravan and OceanBench from recall of each dataset's paper without opening the sources, and for
QuakeFlow DAS, AQ-Bench and GeoPlant from documentation read that day
(`paper/jgrmlc_commentary/figures/data/review/GRADING_METHODS.md`). The commands are in
[`../commentary_figure_tables_2026-12-07/main_session_steps.md`](../commentary_figure_tables_2026-12-07/main_session_steps.md):
first pass, `coder_agreement.json`, and the adoption step that copied the reviewed grades into `figure1_grades.csv`.
`review/figure1_grades_candidate.csv` is the reviewed table before the adoption line was added to each basis.

## What a person checked

M. Denolle adopted the reviewed table as a whole on 7 December 2026 (basis strings in `figure1_grades.csv`). No person has
checked the 88 cells one by one. `GRADING_METHODS.md` recommends a per-cell check by a domain specialist before publication.

## Rerun

Run `figure1-adversarial-review.js` with the Claude Code Workflow tool and `args.json` as its `args`. Replace `<repo>` in
`OUT_DIR` with a scratch folder first: the script writes into the review folder and would overwrite the committed files. Agents
read live web pages, so a rerun will not reproduce the grades exactly.
