# Figure 2 archive volumes, first round, 7 December 2026

| Item | Value |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/figure2_volume_sourcing.json` |
| Used for | `figure2_volumes.csv` row T7 (air quality, TOAR about 10 TB); the first sea-level value (SWOT, more than 6 PB), later replaced by the second round |
| Date | 7 December 2026, 17:33 US Pacific (2026-12-08 01:33 UTC); 10 minutes |
| Model | Claude Opus 5.5 (`claude-opus-5-5`) |
| How it ran | Claude Code Workflow tool, script `figure2-archive-volumes.js`, no args; 16 agents |
| Inputs | The field list and the search angles inside the script. The fiber-sensing request carries the session's starting estimate (about 120 TB of open DAS) for the agents to check |

Two finder agents per field (operator pages; literature) return candidate volumes with a quote. One skeptic per field opens
the cited pages, tries to refute each candidate and picks the best-supported figure with a status (`sourced`, `lower_bound`,
`estimate`, `not_found`). A last agent writes the JSON.

How the values entered the figure table: [`../commentary_figure_tables_2026-12-07/main_session_steps.md`](../commentary_figure_tables_2026-12-07/main_session_steps.md), step "air quality and sea level".

What a person checked: nothing recorded. The skeptic is an agent.

Rerun: run the script with the Claude Code Workflow tool after replacing `<repo>` in `OUT` with a scratch path.
