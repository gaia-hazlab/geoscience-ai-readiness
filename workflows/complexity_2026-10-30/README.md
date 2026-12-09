# Complexity tables, 30 October 2026

| Item | Value |
|---|---|
| Produced | `docs/complexity_2026-10-30/power_laws.json`, `dimensionality.json`, `coupled_pdes.json`, `unobserved_drivers.json`, `ai_evidence.json`; `readiness_profile.json` was written by the main session |
| Read by | `analysis/scripts/complexity_tables.py` (validator), `analysis/scripts/complexity_figures.py`, `analysis/scripts/build_report.py` (report section 6, figures 10 to 12), notebook 04; Commentary 2 and 4 (rows `ai-28`, `dim-05`, `dim-12`, `dim-18`) |
| Model | Claude Opus 5.5 (`claude-opus-5-5`, from the subagent records) |
| How it ran | Five Claude Code subagents (general-purpose, background), launched from a worktree session; no Workflow script. Every subagent first read [`PROTOCOL.md`](PROTOCOL.md) |

## Steps

| Date (UTC) | Step | Record here |
|---|---|---|
| 2026-10-30 13:11 | Main session wrote the sourcing protocol | [`PROTOCOL.md`](PROTOCOL.md) |
| 2026-10-30 13:12 to 13:24 | Subagent: power-law exponents and tests against alternatives | [`prompt_power_laws.md`](prompt_power_laws.md) |
| 2026-10-30 13:12 to 13:29 | Subagent: nominal and effective dimension of data sets | [`prompt_dimensionality.md`](prompt_dimensionality.md) |
| 2026-10-30 13:12 to 13:26 | Subagent: coupled balance equations and state variables | [`prompt_coupled_pdes.md`](prompt_coupled_pdes.md) |
| 2026-10-30 13:12 to 13:24 | Subagent: unobserved drivers of hazard outcomes | [`prompt_unobserved_drivers.md`](prompt_unobserved_drivers.md) |
| 2026-10-30 13:44 to 13:57 | Subagent: AI successes and limitations by axis (part B, Eos author guidelines, wrote a file no longer in the repository) | [`prompt_ai_evidence.md`](prompt_ai_evidence.md) |
| 2026-10-30 13:24 to 14:01 | Main session copied the outputs into `docs/`, corrected rows, wrote `readiness_profile.json` (13:46, as a JSON file, no prompt) and changed it | [`main_session_edits.md`](main_session_edits.md) |

## What a person checked

Nothing recorded. The main session re-read some numbers itself (rows named in `docs/complexity_2026-10-30/README.md`); the rest
were read only by the subagents. `analysis/scripts/complexity_tables.py` checks the schema and that every row id cited by the readiness
profile exists; it does not recompute values.

## Rerun

Put `PROTOCOL.md` where the prompts expect it (`<scratch>/research/PROTOCOL.md`), send the five prompts to agents with web
access, then run `python analysis/scripts/complexity_tables.py <folder>` on the output before comparing it with the committed tables.
