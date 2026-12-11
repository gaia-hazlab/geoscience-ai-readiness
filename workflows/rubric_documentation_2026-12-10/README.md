# Rubric documentation coding, 10 December 2026

**Superseded on 11 December 2026** by the element coding in [`../rubric_elements_2026-12-11/`](../rubric_elements_2026-12-11/):
on this 0/1/2 scale nearly every cell was 1, so scores could not separate datasets. Its stated uses
(`review/rubric_documentation_uses.csv`) are still the uses the element coding codes against. No figure is drawn from
its codes.

Codes every dataset in Commentary Figures 1 and 2 on the documentation scale of the proposed rubric, for the use the
dataset's own authors state. Supersedes the first recode of the same day
([`../figure1_instrument_recode_2026-12-10/`](../figure1_instrument_recode_2026-12-10/)), which also coded adequacy for
a use the session had chosen.

| Item | Value |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/figure1_rubric.csv`, `figure2_rubric_simulations.csv`, `review/rubric_documentation_uses.csv`, `review/rubric_documentation_raw.json` |
| Date | 10 December 2026, about 20:10 to 20:30 US Pacific; 19.4 minutes |
| Model | Claude Opus 5.5 (`claude-opus-5-5`) for every agent |
| How it ran | Claude Code Workflow tool, script `rubric-documentation.js`, run `wf_97f055c8-27d`; `args` = `{repo: <repo>, datasets: args.json}`; 173 agents, none failed; 1,014 tool calls (web pages, repository files) |
| Inputs | `args.json`, written by `build_args.py` from the committed figure tables; the instrument `analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`; evidence already in the repository (Figure 1 adversarial review of 7 December; simulation screening records of 7 December); the datasets' public documentation, read live |
| Post-processing | `ingest.py` (writes the tables), with `overrides.csv` (2 cells, rule below) |

## What is coded

- **Datasets (29).** The 8 curated observational datasets of Figure 1, and the simulation datasets Figure 2 uses: 20
  curated benchmarks (16 records with `keep` true and `curated_for_ml` yes in `figure2_simulation_sources.json`, the 4
  records of `figure2_sourcing_round2.json`; WeatherBench 2 is one of them and is coded once, as Figure 1's T2) and the
  two uncurated releases plotted on their own (Geo-INQUIRE SDL rupture scenarios, CyberShake Study 22.12).
- **Criteria (11).** A1 to A4 (analysis readiness) and B1 to B7 (learning and generalization), as worded in the instrument.
- **Scale.** Documentation only: 0 an element the stated use requires is confirmed missing; 1 documented but
  incompletely, so another team could not check it from the public record alone; 2 another team can verify it from the
  public record; U the place it would be documented could not be reached or read; N/A the criterion does not apply to
  the stated use, with the reason. The instrument's second scale, adequacy for a declared use, is not coded: the
  Commentary declares no use for these datasets.
- **Use.** Each dataset is coded for the use its authors state (paper abstract or introduction, data card, README),
  recorded with a quote of at most 25 words and its source. This is one use among others. Another use changes which
  elements are required: for self-supervised pretraining, which needs only the data, labels (B5) would be N/A.

## Steps, per dataset (pipelined)

1. **Use.** One agent finds the primary use the authors state, the learning regime, a quote and source, any other uses
   they state, and whether the figure's label matches (`yes`, `partly`, `no`, `no label`).
2. **Code.** Three agents code all 11 criteria independently, each with one lens:
   - documentation auditor: find the exact statement that addresses each criterion; 0 if it is absent where it would be,
     U if it could not be looked for;
   - reproducer from another team: try to check each element from the public record (license, version, split files or
     rule, label procedure, manifest); 2 only if the check succeeds;
   - rubric literalist: check that each code answers exactly what the criterion asks, element by element.
   Coders see the repository's earlier evidence but are told to ignore its percent grades.
3. **Resolve.** One agent takes the code at least two coders give; if all three differ, the middle one (0 < 1 < 2), with
   U when the disagreement comes from evidence nobody could reach; a coder citing an uncontradicted source is followed.
   Votes are written at the start of each evidence field.
4. **Verify.** One skeptic tries to refute every resolved 0, 2, U and N/A by checking the public record: searching for
   an element coded missing, trying to verify an element coded verifiable, trying to reach evidence coded unreachable,
   testing the reason for N/A. It returns only codes it would change.
5. **Calibrate** (once, across all 29 datasets). One agent checks that the same documentary fact gets the same code in
   every row and lists the cells to change, with reasons.

Codes are applied in the order resolver, skeptic, calibration, override. Every changed cell's evidence says who changed
it, from what, and why.

## Changes after resolution

| Stage | Cells changed | Detail |
|---|---|---|
| Skeptic | 12 | 9 from 2 to 1 (a count, mapping or unit that does not check out), 3 from 0 to 1 (element found: GeoPlant A3, PDEArena A3, Caravan B7) |
| Calibration | 7 | GeoPlant B4 0 to N/A; PDEArena B3 0 to 1; STEAD B7 0 to 1; ClimateBench B7, U-FNO B6, The Well B5, SuperBench B5 2 to 1 |
| Override | 2 | STEAD B7 and Caravan B7 1 to 0 (rule below) |

**Override rule (main Claude Code session, 10 December 2026; not yet confirmed by the authors).** B7 is 0 when the
dataset's authors state no partition at all: no split files, no split rule, no split used in their own experiments.
Identifiers that would let a user build a split (STEAD `source_id` and `receiver_code`, Caravan `gauge_id`) are evidence
for B1 (independence), not a partition. In the run, the STEAD coders voted 0/0/0 and the calibration judge raised it to
1 by analogy with Caravan, whose 0 the skeptic had raised on the identifier argument; the judge named this revert as
the alternative. QuakeFlow DAS (a 90/10 split stated, no files) and PDEBench (a 90/10 split used in the paper, "no
recommendations for the data split") state a split and stay at 1.

## Agreement

| Measure | Figure 1 (88 cells) | Simulations (231 cells) | Source |
|---|---|---|---|
| Three coders unanimous before resolution | 78 | 171 | `rubric_documentation_raw.json`, `datasets[].codes` |
| Same code as the first recode of the same day | 77 of 88 | not coded before | `compare_rubric.py` → `review/rubric_vs_percent.json` |
| Same code as the 7 December percent grades mapped by meaning (0 to 0; 25, 50, 75 to 1; 100 to 2) | 81 of 88, kappa 0.66 | not compared | same |

The 11 differences from the first recode: 5 cells from 0 to N/A (B4, augmentation, for STEAD, WeatherBench 2,
AQ-Bench, Caravan, GeoPlant: the authors apply no augmentation and their stated use names none), 5 from 0 to 1, and 1
from 2 to 1 (AQ-Bench B6).

## What a person checked

Nothing cell by cell. The override rule was applied by the main session and is flagged for the authors. Every cell
carries its evidence and source for that check.

## Second run: Cook Inlet DAS (T9), 10 December 2026

Added at Marine Denolle's request after the first run, as a second offshore fiber dataset: the Zenodo release of
denoised Cook Inlet DAS earthquake waveforms and ELEP P and S picks (Shi 2024, 10.5281/zenodo.11642688, CC BY 4.0;
`CIDAS_picks.csv` 5.4 MB, `das_denoised.hdf5` 10.26 GB). Marine Denolle is a co-author of the release and of the paper
that produced it (Shi et al. 2025, JGR Solid Earth); at her request the caption does not mention it.

| Item | Value |
|---|---|
| Arguments | `args_cook_inlet.json` (one dataset), `reference` = `figure1_rubric.csv` and `figure2_rubric_simulations.csv` |
| Workflow run | `wf_c627d1cb-210`, 7 agents (stated use, 3 coders, resolver, skeptic, calibration judge) |
| Record | `review/rubric_documentation_raw_T9.json` |
| Stated use | released outputs of the Shi et al. 2025 workflow, so others can reproduce its denoising and picking; the picks are not described as training labels |
| Codes | A1 to A4 and B1 to B3, B5 to B7 at 1; B4 N/A |
| Three coders unanimous | 8 of 11 |
| Skeptic | B2 U to 1 |
| Calibration | no change |

Two options were added to `rubric-documentation.js` for this run, and leave the first run's prompts unchanged when
absent: a dataset may carry `papers` (publications about it, passed to every agent), and `args.reference` lists
repository tables already coded, which the calibration judge reads but may not change. `args_cook_inlet.json` states
that Xiao et al. 2026 (DeepSubDAS) reuse the Alaska picks as labels; the run did not confirm this, and no code depends
on it.

## Rerun

```
python build_args.py > args.json
# Claude Code Workflow tool: scriptPath rubric-documentation.js, args {"repo": "<absolute repo path>", "datasets": <args.json>}
python ingest.py <the run's returned result, saved as JSON>
# second run: args {"repo": ..., "datasets": <args_cook_inlet.json>, "reference": ["paper/jgrmlc_commentary/figures/data/figure1_rubric.csv", "paper/jgrmlc_commentary/figures/data/figure2_rubric_simulations.csv"]}
python ingest.py <first result>.json <second result>.json   # later runs are written to review/rubric_documentation_raw_<ids>.json
```

Agents read live web pages, so a rerun will not reproduce every code. `ingest.py` overwrites the four produced files.
