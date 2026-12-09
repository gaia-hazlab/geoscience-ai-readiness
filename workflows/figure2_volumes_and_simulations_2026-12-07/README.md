# Figure 2 volumes and simulation grades, second round, 7 December 2026

| Item | Value |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json` (`fields` and `simulations`) |
| Used for | `figure2_volumes.csv` rows T4 to T6 and T8 (rivers, sea level, fiber sensing, ecology); size and grades of The Well, ClimSim and OpenFWI in `figure2_simulations.csv`; the "Simulation archives" range (about 19 PB public, about 0.8 EB not public) |
| Date | 7 December 2026, 17:40 US Pacific (2026-12-08 01:40 UTC); 119 minutes |
| Model | Claude Opus 5.5 (`claude-opus-5-5`) |
| How it ran | Claude Code Workflow tool, script `figure2-volumes-and-simulations.js`, no args; 32 agents |
| Inputs | The field requests and the four benchmark names inside the script. The rivers and fiber-sensing requests carry M. Denolle's estimates from the session (rivers 10 to 20 PB; DAS recorded 1 to 10 PB) for the agents to test |

Fields: two finder agents per field, one skeptic that keeps the surviving archives, sets a low and high byte range for the plot
and says whether the evidence supports the author's estimate. Simulation benchmarks: three grader agents (documentation,
practitioner, rubric lenses) grade B1, B2, B3, B5, B6, B7; one resolver merges them. A last agent writes the JSON.

Ranges that are judgment rather than a sourced number are marked in `figure2_volumes.csv`: the DAS upper end (1e16 B) is the
author's estimate, untested; the rivers upper end is extrapolated; the ecology upper end is an undeduplicated sum.

How the values entered the figure tables: [`../commentary_figure_tables_2026-12-07/main_session_steps.md`](../commentary_figure_tables_2026-12-07/main_session_steps.md).

What a person checked: nothing recorded.

Rerun: run the script with the Claude Code Workflow tool after replacing `<repo>` in `OUT` with a scratch path.
