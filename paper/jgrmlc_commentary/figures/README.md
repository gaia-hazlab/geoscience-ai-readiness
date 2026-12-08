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
| `make_figures.py` | Draws Figure 1 (readiness disks per curated training dataset), Figure 2 (archive volume against training readiness), the audit chart and the teaser; `--grades` renders from another grade table |
| `icons.py` | Discipline and concept icons drawn as vectors: seismology, weather, radar, hydrology, oceanography, das (fiber optics), archive, datasets, model. Reuse with `ICONS[name](ax, x, y, size, color)` on equal-aspect axes |
| `data/figure1_tasks.csv` | The eight curated training datasets in Figure 1: application label, discipline, dataset, training task |
| `data/figure1_grades.csv` | Readiness per dataset and criterion (0, 25, 50, 75, 100, blank = not applicable) with the evidence for each grade. Adopted 2026-12-07 from the adversarial review; first-pass grades kept in `data/review/figure1_grades_v1_firstpass.csv`. How both coders worked and how they differ: `data/review/GRADING_METHODS.md` |
| `data/review/` | Review report, reviewed table, raw verdicts, coder agreement (`coder_agreement.json`) |
| `data/figure2_volumes.csv`, `data/figure2_simulations.csv` | Archive volumes (with status: sourced, lower bound, estimate) and simulation datasets for Figure 2, each with its source |
| `data/figure2_audit_summary_unvalidated.json` | Model coding of 184 AI-ready records; replace with design-weighted values after human validation |
| `check_figures.py` | Input validation and rebuild test |

Colors: teal `#00809A` = analysis readiness (A), ochre `#BB542F` = readiness for training (B); the pair passes colorblind-separation and contrast checks on the paper surface `#FCFBF7`. Figures are CC BY 4.0.
