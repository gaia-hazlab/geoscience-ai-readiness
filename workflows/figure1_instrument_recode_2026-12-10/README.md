# Figure 1 instrument recode, 10 December 2026 (superseded)

First recode of the 88 Figure 1 cells on the rubric's scales. Superseded the same day by
[`../rubric_documentation_2026-12-10/`](../rubric_documentation_2026-12-10/); kept as the record of what was run.

| Item | Value |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/review/figure1_rubric_raw.json`; its documentation codes, after resolution and calibration, are kept in `review/figure1_rubric_first_run_2026-12-10.csv` |
| Date | 10 December 2026 |
| Model | Claude Opus 5.5 (`claude-opus-5-5`) |
| How it ran | Claude Code Workflow tool, script `figure1-instrument-recode.js` (datasets and prompts inline, no `args`), run `wf_861ce617-e55`; 33 agents, none failed |
| Steps | three coders per dataset (documentation auditor, task-adequacy assessor, rubric literalist), one resolver per dataset, one calibration judge across the eight |

## Why it was superseded

The coders coded two scales, documentation and adequacy (S, C, N, U), for a task the session had chosen for each
dataset (`figure1_tasks.csv`, 7 December). The authors dropped adequacy because the Commentary declares no use for
these datasets. Documentation codes made beside an adequacy judgment, with one coder working as a task-adequacy
assessor, could not be described as a documentation-only method, so the documentation coding was rerun alone, for the
use each dataset's own authors state. The two runs agree on 77 of 88 cells (`review/rubric_vs_percent.json`).

The script is verbatim except that the local repository path was replaced by `<repo>`.
