# Where each number in the Commentary comes from

This file maps every number and factual claim in `paper/jgrmlc_commentary/manuscript.tex` (the
JGR: Machine Learning and Computation Commentary "Assessing AI-readiness in Geosciences") to the
file and field that holds it. Line numbers refer to `paper/jgrmlc_commentary/manuscript.tex` as of commit 486bbf1; the edits of 10 December
2026 (abstract, lines 56, 76, 84, 88 and 109, affiliation order) moved no line. The values were read from the named files on 8 December 2026. Where the table
says "recomputed", the value was also recalculated from the raw counts in the file on that day.

The Commentary text lives on Overleaf and in `paper/`; this map sits in `docs/` so that the paper
folder stays a mirror of Overleaf.

## How each number was produced

| Code | Meaning |
|---|---|
| script | Computed by a script in `analysis/scripts/` from frozen API responses. The receipts carry the URL and SHA-256 of each response. |
| agent | Read from web pages or papers by AI agents (Claude Opus 5.5, `claude-opus-5-5`, Claude Code subagents or Workflow scripts). Each row carries a source URL or quote. No person has checked the rows one by one unless the row says so. |
| model | Coded by Claude Opus 5.5 (`claude-opus-5-5`, Message Batches API, batch `msgbatch_01NWVyvw6Aag4nG6csnzppCV`) under a published codebook; the prompt as sent is in [`workflows/model_prompts/ai_ready_audit_2026-12-07/`](../workflows/model_prompts/ai_ready_audit_2026-12-07/README.md). Not validated by a person; human validation of a stratified sample is pending. |
| agent, adopted | Coded by AI agents (Claude Opus 5.5, `claude-opus-5-5`), then adopted as a whole by M. Denolle on 7 December 2026. No one has rechecked the cells one by one. |
| none | No file in the repository holds this value. |

The Producer column names the script, or the folder in [`workflows/`](../workflows/README.md) that holds the agent
prompts, workflow script and main-session commands, that wrote the file in the File column.

## Abstract and key points (lines 43 to 51)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 50 | "with no shared definition of ready for which use" |  | Competing definitions are cited at line 56 (Weigel et al.; AWARE). The audit codes no shared definition |  | none |
| 50 | ML share of 2025 Earth and environmental articles | 5.2% | `docs/requery_2026-12-07/summary.json`, `ml_rates`, year 2025, `live_earth_env_percent` = 5.185 | `analysis/scripts/requery_check.py` | script |
| 50 | Same, all fields | 4.0% | same file and year, `live_all_percent` = 4.011 | `analysis/scripts/requery_check.py` | script |
| 50 | "a single job can read a petabyte" | more than 1.3 PB | `docs/archive_readiness_2026-10-30/archives.json`, row "US seismic archives combined ... Ni et al. 2025", `bytes`, `stated` (`checked_in_text`: false) | [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 50 | Curated training sets are small next to their archives | see Section 3.1 below |  |  |  |
| 50 | Records labeled AI-ready mostly state provenance, format and labels; few state distribution, noise or partitions | see Section 3.4 below |  |  | model |

The report that the abstract calls "a companion report" (`docs/report/ai_readiness_solid_earth.html`)
is dated 6 November 2026. It shows the frozen 2025 shares, 5.03% and 4.02%
(`docs/archive_readiness_2026-10-30/ml_share_abstract_2026-11-06.json`), not the re-query values
5.2% and 4.0% used in the Commentary.

## Section 1, A label without a definition (line 56)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 56 | Earth and environmental records carrying the label, 2025 | 30 | `docs/ai_ready_audit_2026-12-07/coding_summary.json`, `in_scope_by_year`, `"2025"` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model (scope is the model's call) |
| 56 | Same, 2026 | 119 | same field, `"2026"`. The year is the publication year from DataCite or OpenAlex; 2026 runs to the harvest date, 7 December 2026 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 56 | Records that name an intended use | 72% (133 of 184) | `docs/ai_ready_audit_2026-12-07/coding_summary.json`, `in_scope_all.names_use` (k 133, n 184, share 0.723) | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 56 | Records that state at least one of B1 to B7 in a checkable form | 40% (73 of 184) | same file, `in_scope_all.any_B_specific` (k 73, n 184, share 0.397) | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 56 | Agencies use the label in data strategies; archives use it for cloud migrations |  | `docs/archive_offerings_2026-12-07/offerings.json`, rows with `kind` `ai_ready_program_or_label` and `analysis_ready_cloud_copy` | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |

## Section 2, Two kinds of readiness (lines 62 to 66)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 62, 64 | Criteria A1 to A4 and B1 to B7 |  | `analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt` | authors | written by the authors |
| 64 | Eight curated training datasets in eight areas | 8 | `paper/jgrmlc_commentary/figures/data/figure1_tasks.csv` | [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent, adopted |
| 64 | No dataset reaches full readiness on any criterion | highest grade 75 | `paper/jgrmlc_commentary/figures/data/figure1_grades.csv`, `readiness_percent`: 47 cells at 50, 19 at 75, 15 at 25, 7 at 0, none at 100 (recomputed) | [Figure 1 review](../workflows/figure1_adversarial_review_2026-12-07/) | agent, adopted |
| 64 | Analysis readiness mostly partial | A1 to A4: 17 cells at 50, 11 at 75, 4 at 25 | `paper/jgrmlc_commentary/figures/data/figure1_grades.csv`, criteria A1 to A4 (recomputed) | [Figure 1 review](../workflows/figure1_adversarial_review_2026-12-07/) | agent, adopted |
| 64 | None of the eight defines a checkable domain partition; two define none | B7 at most 50; 0 for STEAD (T1) and Caravan (T4) | `paper/jgrmlc_commentary/figures/data/figure1_grades.csv`, criterion B7 (recomputed) | [Figure 1 review](../workflows/figure1_adversarial_review_2026-12-07/) | agent, adopted |
| 66 | A picker trained in one region fails out of domain |  | `docs/complexity_2026-10-30/ai_evidence.json`, row `ai-28` (Münchmeyer et al. 2022, read in full text) | [complexity tables](../workflows/complexity_2026-10-30/) | agent |

How the grades were coded: `paper/jgrmlc_commentary/figures/data/review/GRADING_METHODS.md`. The
same file recommends per-cell checking by a domain specialist before publication.

## Section 3.1, Observational data (line 72)

The shares come from `build/archive_readiness/archive_pairs.csv`, which
`analysis/scripts/archive_readiness_figures.py` writes from `docs/archive_readiness_2026-10-30/archives.json` and `docs/archive_readiness_2026-10-30/benchmarks.json` in
`docs/archive_readiness_2026-10-30/`. The archive volumes and benchmark sizes in those two files were
gathered by agents (see each row's `source_url`, `quote` and `checked_in_text`); the division is a script.

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 72 | ML share, 2025, Earth and environmental / all fields | 5.2% / 4.0% | as for line 50 | `analysis/scripts/requery_check.py` | script |
| 72 | Curated seismic benchmarks against US seismic archives | at most 0.19% of more than 1.3 PB | `build/archive_readiness/archive_pairs.csv`, row "Seismology: EarthScope, NCEDC, SCEDC", `share_percent`; table in `docs/archive_readiness_2026-10-30/README.md`, Finding 3 | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent volumes, script share |
| 72 | Sentinel benchmarks against the Sentinel archive | 0.07% of 91 PB | same, row "Sentinel missions: all, Copernicus" (`docs/archive_readiness_2026-10-30/archives.json` quote `checked_in_text`: false) | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent volumes, script share |
| 72 | SAR at ASF | at most 0.08% of more than 20 PB | same, row "SAR: all ASF holdings" (2023 secondary source) | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent volumes, script share |
| 72 | CMIP6 | below 0.001% | same, row "Climate projections: CMIP6", `share_percent` = 1.5e-5 | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent volumes, script share |
| 72 | No curated benchmark for GNSS or ocean observatories |  | same, rows "Geodesy: GNSS" and "Ocean observatory: OOI", no benchmark | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent (a negative search result) |
| 72 | DAS: four ML datasets, 680 GB | 4; 679.7 GB | `docs/archive_readiness_2026-10-30/benchmarks.json`, `datasets` with `discipline` das, sum of `bytes` (recomputed) | [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 72 | Largest open DAS collection, 2023 | about 90 TB | `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json` (quote "a total of ∼90 TB"); `docs/archive_offerings_2026-12-07/offerings.json`, PubDAS row | [archive offerings](../workflows/archive_offerings_2026-12-07/); [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/) | agent |
| 72 | DAS recorded in named experiments | at least 2 PB | `paper/jgrmlc_commentary/figures/data/figure2_volumes.csv`, row T6, `bytes_low` = 2.0e15; derivation in `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json`, `fields`, Fiber sensing record, `plot_basis` | [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/); [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |

## Section 3.2, Cloud archives (line 76)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 76 | EarthScope seismic data on AWS | 250+ TB | `docs/archive_offerings_2026-12-07/offerings.json`, EarthScope AWS Open Data row, `size_stated` | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |
| 76 | Date of that release | September 2026 | `references.bib`, entry `earthscope2026aws` (17 September 2026); `docs/archive_offerings_2026-12-07/offerings.json` keeps no date field | [archive offerings](../workflows/archive_offerings_2026-12-07/); [bibliography](../workflows/commentary_bibliography_2026-12-08/) | agent |
| 76 | NCEDC mirror on AWS | more than 184 TB | `docs/archive_offerings_2026-12-07/offerings.json`, NCEDC row, `size_stated` | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |
| 76 | ERA5 as analysis-ready Zarr |  | `docs/archive_offerings_2026-12-07/offerings.json`, ECMWF / Copernicus CDS ARCO ERA5 row; `docs/archive_readiness_2026-10-30/analysis_ready_copies.json` | [archive offerings](../workflows/archive_offerings_2026-12-07/); [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 76 | NSF NCAR serves the CESM2 Large Ensemble as Zarr, with a copy on AWS |  | `docs/archive_offerings_2026-12-07/offerings.json`, NSF NCAR GDEX row "CESM2 LENS Zarr subset (d010092), copy on AWS Open Data" | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |
| 76 | ECMWF training-ready ERA5 for Anemoi |  | `docs/archive_offerings_2026-12-07/offerings.json`, ECMWF row "Anemoi training-ready ERA5" | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |
| 76 | One study read more than 1.3 PB from 47,354 stations in the cloud | 1.3 PB; 47,354 | `docs/archive_readiness_2026-10-30/archives.json`, Ni et al. 2025 row, `stated` (`checked_in_text`: false); `docs/complexity_2026-10-30/dimensionality.json` | [archive tables](../workflows/archive_readiness_2026-10-30/); [complexity tables](../workflows/complexity_2026-10-30/) | agent |
| 76 | EarthScope download quota from 15 December 2026 | 1 TB per day with an account | `docs/archive_offerings_2026-12-07/offerings.json`, EarthScope quota row, `size_stated` | [archive offerings](../workflows/archive_offerings_2026-12-07/) | agent |

## Section 3.3, Simulations (line 80)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 80 | ML-surrogate articles per 100 simulation articles, 2023 to 2025: geophysics | 5.3 (88 of 1,665) | `docs/archive_readiness_2026-10-30/simulation_counts.json`, `simulation.subfield_surr_ml_2023_2025` over `subfield_sim_2023_2025`, subfield 1908 (recomputed) | `analysis/scripts/platform_readiness_counts.py` | script |
| 80 | Earth-surface processes | 1.9 (15 of 801) | same, subfield 1904 (recomputed) | `analysis/scripts/platform_readiness_counts.py` | script |
| 80 | Atmospheric science | 13.5 (125 of 924) | same, subfield 1902 (recomputed) | `analysis/scripts/platform_readiness_counts.py` | script |
| 80 | Physics | 32.0 (4,033 of 12,611) | same, `field_surr_ml_2023_2025` over `field_sim_2023_2025`, field 31 (recomputed) | `analysis/scripts/platform_readiness_counts.py` | script |
| 80 | ML-ready simulation corpora, solid earth | about 2.5 TB (2.48 TB) | `docs/archive_readiness_2026-10-30/simulation_corpora.json`, `rows` with `side` "ML-ready simulation corpus" and `domain` solid_earth: OpenFWI, HEMEW-3D, EQGNS, RuptureNet2D (recomputed) | [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 80 | Same, other fields | about 101 TB (101.5 TB) | same file, ML-ready rows with `domain` general_physics or atmosphere (recomputed) | [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 80 | One CyberShake study kept | 75 TB | `docs/archive_readiness_2026-10-30/simulation_corpora.json`, row "CyberShake Study 22.12, archived". `paper/jgrmlc_commentary/figures/data/figure2_simulations.csv` gives 74 TB for the same study | [archive tables](../workflows/archive_readiness_2026-10-30/); [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 80 | Curated benchmarks hold | 0.3 to 41 TB | `paper/jgrmlc_commentary/figures/data/figure2_simulations.csv`, `bytes_low`: HEMEW-3D 0.28 TB to ClimSim 41.2 TB | [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 80 | Curated benchmarks' training readiness | 54 to 63% | `paper/jgrmlc_commentary/figures/data/figure2_simulations.csv`, `readiness_percent`: OpenFWI 54.2, ClimSim 58.3, The Well and HEMEW-3D 62.5; grades in `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json`, `simulations` | [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/); [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 80 | Rupture scenario set (SDL) | 835 GB; 29% | `paper/jgrmlc_commentary/figures/data/figure2_simulations.csv`, SDL row, `bytes_low`, `readiness_percent` 29.2 | [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 80 | CyberShake products | 38% | same file, CyberShake row, `readiness_percent` 37.5 | [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 80 | One simulation family each, no domain partition |  | `paper/jgrmlc_commentary/figures/data/figure2_simulation_sources.json`, the SDL and CyberShake records | [simulation screen](../workflows/physics_benchmark_alternatives_2026-12-07/) | agent |
| 80 | Public simulation output | about 19 PB, mostly CMIP6 | `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json`, `fields`, Simulations record, `plot_basis` (18.6 PB) | [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/) | agent |
| 80 | Model output at ECMWF and NCAR | approaches an exabyte | same record (about 0.85 EB, rounded up to 1e18 B) | [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/) | agent |

The line ends with a TODO to re-freeze: the re-query of 7 December 2026 moved many OpenAlex field and
subfield counts (`docs/requery_2026-12-07/README.md`, agreement table).

## Section 3.4, What AI-ready claims document (line 84)

All values come from `docs/ai_ready_audit_2026-12-07/coding_summary.json`, written by
`analysis/scripts/ai_ready_audit_summary.py` from the model screen of `analysis/ai_readiness/readiness_audit.py`.
`validated` is false in that file. Every value is model coding, as the Commentary's own bracketed note says.

| Line | Claim | Value | Field | Producer | Code |
|---|---|---|---|---|---|
| 84 | Records audited | 253 | `rows` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | script (harvest and frame) |
| 84 | Earth or environmental | 184 | `in_scope.yes` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Retrieved | 7 December 2026 | `docs/ai_ready_audit_2026-12-07/summary.json`, `retrieved_utc` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | script |
| 84 | Provenance stated | 85% | `in_scope_all.criterion_stated_any.A1.share` = 0.853 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Structure stated | 77% | `criterion_stated_any.A4.share` = 0.772 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Labels mentioned | 65% | `criterion_stated_any.B5.share` = 0.652 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Distribution of samples: any / checkable | 27% / 4% | `criterion_stated_any.B2.share` = 0.272; `criterion_stated_specific.B2.share` = 0.043 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Noise: any / checkable | 13% / 3% | `B3`: 0.130 / 0.027 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Domain partition: any / checkable | 24% / 8% | `B7`: 0.239 / 0.076 | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Labels and domain partition, both checkable | 5% | `in_scope_all.B5_and_B7_specific.share` = 0.054 (10 of 184) | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |
| 84 | Counts per criterion are in the archive |  | `docs/ai_ready_audit_2026-12-07/README.md` (criterion table); `coding_summary.json`, `criterion_stated_any`, `criterion_stated_specific` | `analysis/scripts/ai_ready_audit_*.py`, `analysis/ai_readiness/readiness_audit.py` | model |

Validation design: `docs/ai_ready_audit_2026-12-07/validation_design.json` (40 records, 5 strata).

## Section 4, Opportunities (line 88)

| Line | Claim | Value | File and field | Producer | Code |
|---|---|---|---|---|---|
| 88 | Inference over a whole seismic archive exists |  | Ni et al. 2025; `docs/archive_readiness_2026-10-30/README.md`, Finding 3 | [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 88 | "we know of no training run of the same size" |  | Authors' statement; no search for training runs is recorded |  | none |
| 88 | DAS has no published archive volume |  | `build/archive_readiness/archive_pairs.csv`, row DAS, caveat | `analysis/scripts/archive_readiness_figures.py` on [archive tables](../workflows/archive_readiness_2026-10-30/) | agent |
| 88 | Regional pickers on teleseismic records: detection AUC at most 0.75, against 0.85 to 0.99 in domain | 0.75; 0.85 to 0.99 | `docs/complexity_2026-10-30/ai_evidence.json`, row `ai-28`, `value`, `baseline` | [complexity tables](../workflows/complexity_2026-10-30/) | agent (read in full text) |
| 88 | Nobody has measured the effective dimension of seismic, DAS or reanalysis data |  | `docs/complexity_2026-10-30/dimensionality.json`, rows `dim-05` (ERA5), `dim-12` (DAS), `dim-18` (broadband seismograms): "not found". The folder records a purposive search, not proof of absence | [complexity tables](../workflows/complexity_2026-10-30/) | agent |

## Section 5 and figures (lines 92 to 105)

| Line | Claim | File | Producer | Code |
|---|---|---|---|---|
| 92 | Rubric to start from | `analysis/instrument/` | authors | written by the authors |
| 97 | Figure 1 datasets and grades; three AI readers per dataset, a resolver and a calibration check | `paper/jgrmlc_commentary/figures/data/figure1_tasks.csv`, `paper/jgrmlc_commentary/figures/data/figure1_grades.csv`, `paper/jgrmlc_commentary/figures/data/review/GRADING_METHODS.md`, `paper/jgrmlc_commentary/figures/data/review/coder_agreement.json` | [figure tables](../workflows/commentary_figure_tables_2026-12-07/); [Figure 1 review](../workflows/figure1_adversarial_review_2026-12-07/) | agent, adopted |
| 104 | Figure 2 volumes, ranges and lower bounds | `paper/jgrmlc_commentary/figures/data/figure2_volumes.csv`, column `source`; `paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json`; `paper/jgrmlc_commentary/figures/data/figure2_volume_sourcing.json` (air quality) | [Figure 2 round 2](../workflows/figure2_volumes_and_simulations_2026-12-07/); [Figure 2 round 1](../workflows/figure2_archive_volumes_2026-12-07/); [figure tables](../workflows/commentary_figure_tables_2026-12-07/) | agent |
| 104 | Figure 2 training readiness: mean of B1 to B3 and B5 to B7 | computed in `paper/jgrmlc_commentary/figures/make_figures.py` from `paper/jgrmlc_commentary/figures/data/figure1_grades.csv`; simulations from `paper/jgrmlc_commentary/figures/data/figure2_simulations.csv`, `readiness_percent` | [Figure 1 review](../workflows/figure1_adversarial_review_2026-12-07/); [figure tables](../workflows/commentary_figure_tables_2026-12-07/); `make_figures.py` | agent, adopted; agent |

## Open Research and acknowledgments (lines 109 to 112)

| Line | Statement | What the repository holds |
|---|---|---|
| 109 | Frozen snapshots, query receipts, scripts for the measured numbers, and records of the agents that compiled the rest are in the archive | `docs/archive_offerings_2026-12-07/offerings.json`, the Figure 2 sourcing JSON files and the tables in `docs/complexity_2026-10-30/` and `docs/archive_readiness_2026-10-30/` were compiled by agents, not by a script; their prompts, workflow scripts and main-session commands are in [`workflows/`](../workflows/README.md). The other numbers come from scripts |
| 109 | The audit's coding prompt and aggregate counts are in the archive; the record-level coding stays private | `workflows/model_prompts/ai_ready_audit_2026-12-07/`; `docs/ai_ready_audit_2026-12-07/coding_summary.json`; `docs/ai_ready_audit_2026-12-07/README.md` says `frame.jsonl` and `screen/` stay private |
| 112 | Audit coded under the published codebook | `analysis/ai_readiness/readiness_audit_codebook_v0.1.md` |

## Values with no source in the repository

| Line | Claim |
|---|---|
| 50 | "with no shared definition of ready for which use" (authors' reading of the competing definitions cited at line 56) |
| 88 | "we know of no training run of the same size" (authors' statement; no search is recorded) |
