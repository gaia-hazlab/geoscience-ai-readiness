# Commentary figure tables, 7 December 2026

The tables in `paper/jgrmlc_commentary/figures/data/` were written by the main Claude Code session (Claude Opus 5.5), not by a
script in `analysis/scripts/`. It typed values returned by the agent workflows in the sibling folders, plus guidance from M. Denolle given
in the session, into CSV files. [`main_session_steps.md`](main_session_steps.md) quotes the commands.

| File | Written by | Values from |
|---|---|---|
| `figure1_tasks.csv` | main session, steps 1 to 3 | datasets chosen by the session, one per application, after M. Denolle asked for training tasks beyond seismology, including ecology |
| `review/figure1_grades_v1_firstpass.csv` | main session, steps 1 and 3 (first pass), archived in step 5 | Claude's first pass: five datasets from recall, three from documentation read that day |
| `figure1_grades.csv` | step 5 (adoption) | [`../figure1_adversarial_review_2026-12-07/`](../figure1_adversarial_review_2026-12-07/) |
| `review/coder_agreement.json` | step 4 (kappa and agreement computed in the command) | first pass against reviewed grades |
| `review/GRADING_METHODS.md` | main session, written as a file on 7 December 2026 | the two coders above |
| `figure2_volumes.csv` | steps 6 to 9 | `docs/archive_readiness_2026-10-30/archives.json` (T1 to T3), [`../figure2_archive_volumes_2026-12-07/`](../figure2_archive_volumes_2026-12-07/) (T7), [`../figure2_volumes_and_simulations_2026-12-07/`](../figure2_volumes_and_simulations_2026-12-07/) (T4 to T6, T8) |
| `figure2_simulations.csv` | steps 7, 9 to 11 | [`../figure2_volumes_and_simulations_2026-12-07/`](../figure2_volumes_and_simulations_2026-12-07/) (The Well, ClimSim, OpenFWI, simulation archives), [`../physics_benchmark_alternatives_2026-12-07/`](../physics_benchmark_alternatives_2026-12-07/) (HEMEW-3D, SDL, CyberShake, the 20-benchmark mean) |
| `figure2_volume_sourcing.json`, `figure2_sourcing_round2.json` | the agent that ends each workflow | their workflows |
| `figure2_simulation_sources.json` | main session, 8 December 2026 | `physics_benchmarks.json` of the simulation benchmark screen, with two sentences removed |
| `figure2_audit_summary_unvalidated.json` | copied by the main session from `runs/ai_ready_audit_2026-12-07/screen/summary.json` | `analysis/scripts/ai_ready_audit_summary.py` (byte-identical to `docs/ai_ready_audit_2026-12-07/coding_summary.json`) |

On 8 December 2026 an agent of the release-preparation workflow replaced the run ids in the `source` columns of the two Figure 2
CSV files with citations of the committed sourcing JSON files. It changed no number.

Later edits that only moved labels (`label_pos`, `bytes_point`) or changed drawing code are not quoted.

## What a person checked

| Table | Check |
|---|---|
| `figure1_grades.csv` | adopted as a whole by M. Denolle on 7 December 2026; no per-cell check |
| `figure2_volumes.csv` | none recorded; the DAS upper end and the first river range are M. Denolle's estimates, given in the session |
| `figure2_simulations.csv` | none recorded |

## Rerun

These steps are records, not a pipeline. To rebuild the figures from the committed tables: `pixi run -e report commentary-figures-check`
and `pixi run -e report commentary-figures`.
