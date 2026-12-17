# Commentary figures

Rebuild everything (journal and 16:9 slide versions of Figures 1 and 2, plus the teaser; PDF, SVG, PNG at 300 dpi):

```sh
pixi run -e report commentary-figures            # into figures/out, with a DRAFT stamp
pixi run -e report commentary-figures -- --final # without the stamp
pixi run -e report commentary-figures-check      # validate inputs and rebuild from scratch in a temporary folder
```

Only matplotlib and numpy are needed; fonts are the DejaVu family shipped with matplotlib, so output is the same on any machine.

| File | Role |
|---|---|
| `make_figures.py` | Draws Figure 1 (rubric disks per curated training dataset: fill = share of the criterion's elements coded 1, from `data/rubric_elements/item_scores.csv`; `--percent` also draws the earlier percent version), Figure 2 (archive volume against AI readiness in percent, the average of A and B from `data/rubric_elements/dataset_scores.csv`; disk halves filled to A and B), the audit chart and the teaser; `--grades` sets the percent table for `--percent` |
| `icons.py` | Discipline and concept icons drawn as vectors: seismology, weather, radar, hydrology, oceanography, das (fiber optics), archive, datasets, model. Reuse with `ICONS[name](ax, x, y, size, color)` on equal-aspect axes |
| `data/figure1_tasks.csv` | The eight curated training datasets in Figure 1: application label, discipline, dataset, and `task_detail`, the use the dataset's own authors state (quotes and sources in `data/review/rubric_documentation_uses.csv`); one use among others, not a list of tasks |
| `data/rubric_elements/` | Figures 1 and 2 since 11 December 2026 (final encoding): `element_codes.csv` (30 datasets x 71 elements; A1.5 merged into A1.4 on 17 December 2026, removed codes in `review/element_codes_A1.5_merged_2026-12-17.csv`; each 1, 0, N/A or U, with quote, source, location and every intermediate code), `sources.csv` (729 sources with URL, version, access date), `item_scores.csv`, `dataset_scores.csv`, `criterion_means.csv`, and `review/` (structured agent outputs, distilled agent logs). Method: `data/review/GRADING_METHODS.md` and `workflows/rubric_elements_2026-12-11/`; `check_figures.py` recomputes the scores |
| `data/figure1_rubric.csv`, `data/figure2_rubric_simulations.csv` | Superseded on 11 December 2026; from 10 December 2026 Figures 1 and 2 used them: each dataset and criterion coded on the rubric's documentation scale 0, 1, 2, U, N/A for the use its authors state, with evidence (votes, and who changed a code and why) and source. Adequacy is not coded: the Commentary declares no use. Method: `data/review/GRADING_METHODS.md` and `workflows/rubric_documentation_2026-12-10/`; `compare_rubric.py` writes `data/review/rubric_vs_percent.json` |
| `data/figure1_grades.csv` | Earlier percent grades, kept for comparison and `--percent`; no figure is drawn from them: readiness per dataset and criterion (0, 25, 50, 75, 100, blank = not applicable) with the evidence for each grade. Adopted 2026-12-07 from the adversarial review; first-pass grades kept in `data/review/figure1_grades_v1_firstpass.csv`. How both coders worked and how they differ: `data/review/GRADING_METHODS.md` |
| `data/review/` | Review report, reviewed table, raw verdicts, coder agreement (`coder_agreement.json`) |
| `data/figure2_volumes.csv`, `data/figure2_simulations.csv` | Archive volumes (with status: sourced, lower bound, estimate) and simulation datasets for Figure 2. The `source` column names the publication and the committed JSON record behind each number; `rubric_id` links each plotted simulation to its codes (`curated` = mean of the 20 curated benchmarks); `readiness_percent` is the earlier percent score, no longer drawn; `label_pos` places labels (`callout:x:y` draws a leader) |
| `data/figure2_simulation_sources.json`, `data/figure2_sourcing_round2.json`, `data/figure2_volume_sourcing.json` | Evidence for Figure 2: per-dataset size, access, curation and B1 to B7 grades with quotes and URLs (`figure2_simulation_sources.json`, `simulations` in `figure2_sourcing_round2.json`); archive volume ranges per field (`fields` in `figure2_sourcing_round2.json`, and `figure2_volume_sourcing.json` for air quality) |
| `data/figure2_audit_summary_unvalidated.json` | Model coding of 184 AI-ready records; replace with design-weighted values after human validation |
| `check_figures.py` | Input validation and rebuild test |

Colors: teal `#00809A` = analysis readiness (A), ochre `#BB542F` = readiness for training (B), violet = simulations in Figure 2. Background is white (`#FFFFFF`, constant `PAPER` in `make_figures.py`); on white, teal and ochre have WCAG contrast ratios of 4.61 and 4.75 (computed 2026-12-08 from the hex values). The journal version of Figure 2 puts its legend below the plot, in two centered rows (observations, simulations, if curated; estimated range, at least); the slide version keeps its legend in a band above the plot. Figures, their PDF/SVG/PNG exports and the tables in `data/` are licensed CC BY 4.0 (`LICENSE` in this folder); the code is MIT like the rest of the repository.

The figures in `out/` were exported with `--final` (no DRAFT stamp); rerun with `--final` before replacing them.
