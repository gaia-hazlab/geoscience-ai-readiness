# Simulation benchmark screen, 7 December 2026

| Item | Value |
|---|---|
| Produced | `runs/figure2_simulations_2026-12-07/physics_benchmarks.json` (gitignored); its public copy is `paper/jgrmlc_commentary/figures/data/figure2_simulation_sources.json` (39 records) |
| Used for | `figure2_simulations.csv` rows HEMEW-3D, Rupture scenarios (SDL) and CyberShake; the readiness of "Simulation archives, if curated" (mean training score of 20 curated benchmarks: the 16 records with `keep` true and `curated_for_ml` yes, plus the 4 graded in the second round) |
| Date | 7 December 2026, 17:47 US Pacific (2026-12-08 01:47 UTC); 132 minutes |
| Model | Claude Opus 5.5 (`claude-opus-5-5`) |
| How it ran | Claude Code Workflow tool, script `physics-benchmark-alternatives.js`, no args; 44 agents |
| Inputs | The four benchmark families and the grading rubric inside the script. One person's name in the solid-earth family was replaced by `[name of a group lead removed]`; nothing else in the script was changed except the output path |
| Result | 39 candidates after deduplication, 29 kept |

Four sweep agents list candidates per family. One skeptic per candidate opens its page and paper, tries to refute the stated
size and the public and curated-for-ML labels, sets `keep`, and grades B1, B2, B3, B5, B6, B7. A last agent writes the JSON.

Two steps by the main session followed:

- The figure table was rebuilt from this screen (step "simulation table rebuilt" in
  [`../commentary_figure_tables_2026-12-07/main_session_steps.md`](../commentary_figure_tables_2026-12-07/main_session_steps.md)).
- On 8 December 2026 the screen was copied to `figure2_simulation_sources.json` after two sentences about unpublished planning
  documents were removed from the agents' free text. That command is not reproduced here because it quotes the removed sentences.

Note: the `description` field of `figure2_simulation_sources.json` says the screen came from the second-round run. The session
record shows it was copied from `physics_benchmarks.json`, which this workflow wrote. The Commentary folder is an Overleaf
mirror, so the description is left as is and corrected here.

What a person checked: nothing recorded.

Rerun: run the script with the Claude Code Workflow tool after replacing `<repo>` in `OUT` with a scratch path.
