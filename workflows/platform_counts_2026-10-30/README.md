# Platform and simulation counts, 30 October 2026

| Item | Value |
|---|---|
| Produced | `docs/archive_readiness_2026-10-30/platform_counts.json`, `platform_receipts.json`, `simulation_counts.json`, `simulation_receipts.json` |
| Read by | `analysis/scripts/archive_readiness_figures.py`, `analysis/scripts/build_report.py`, `analysis/scripts/ml_share_abstract_counts.py`, `analysis/scripts/requery_check.py` (frozen counts to compare with a live re-query), notebooks 02 and 03 |
| Producer | `analysis/scripts/platform_readiness_counts.py` (no model), two runs, then a copy into `docs/` |
| Network | Keyless DataCite, Hugging Face and OpenAlex requests; 93 in the first run, 9 in the second |

## Commands

Run by the main Claude Code session from the repository root, as recorded in the session log. Commands are
quoted as run, in the folder layout of that date; the script is now `analysis/scripts/platform_readiness_counts.py`. `runs/` is gitignored; the
raw responses stay there, and each receipt holds the URL, HTTP status and SHA-256 of one response.

| Time (UTC) | Command | Wrote |
|---|---|---|
| 2026-10-30 11:48 | `pixi run python scripts/platform_readiness_counts.py --out runs/platform_counts_2026-10-30` | `runs/platform_counts_2026-10-30/counts.json`, `receipts.json`, `raw/` (93 responses) |
| 2026-10-30 11:57 | `cp runs/platform_counts_2026-10-30/counts.json docs/archive_readiness_2026-10-30/platform_counts.json` | |
| | `cp runs/platform_counts_2026-10-30/receipts.json docs/archive_readiness_2026-10-30/platform_receipts.json` | |
| 2026-10-30 12:18 | `pixi run python scripts/platform_readiness_counts.py --out runs/platform_counts_2026-10-30_simulation --skip datacite --skip hf --skip openalex` | `runs/platform_counts_2026-10-30_simulation/counts.json`, `receipts.json`, `raw/` (9 responses) |
| 2026-10-30 12:18 | `cp runs/platform_counts_2026-10-30_simulation/counts.json docs/archive_readiness_2026-10-30/simulation_counts.json` | |
| | `cp runs/platform_counts_2026-10-30_simulation/receipts.json docs/archive_readiness_2026-10-30/simulation_receipts.json` | |

The step from the run folders to `docs/` is a copy under a new name, nothing more. On 9 December 2026 the four committed files
were compared with the run outputs still on the machine that ran them: all four SHA-256 are equal.

| Committed file | Run output | SHA-256 (both) |
|---|---|---|
| `platform_counts.json` | `runs/platform_counts_2026-10-30/counts.json` | `8b03aae5…d698` |
| `platform_receipts.json` | `runs/platform_counts_2026-10-30/receipts.json` | `aa479243…6e3b` |
| `simulation_counts.json` | `runs/platform_counts_2026-10-30_simulation/counts.json` | `cf86a584…553d` |
| `simulation_receipts.json` | `runs/platform_counts_2026-10-30_simulation/receipts.json` | `ec9b2a87…87d8` |

## Script version

The first run used the script before its simulation block existed; the session added `collect_simulation` (and the `SIM`
and `SURR_ML` clauses) at 12:18 and ran it at once, so the second run skipped the three blocks of the first. That is why
`platform_counts.json` has no `simulation` key and its `queries` lack `simulation` and `surrogate_ml`. The session log shows
no other edit to the script between its creation (11:48) and commit 4e96800, so the second run used the script as committed
there and the first run the same code without the simulation block. Later commits (53d1bf0, 188b6e1, 1a5ecc5) removed
an unused variable, added the optional `OPENALEX_API_KEY` (never written to a receipt) and removed a contact address from
the User-Agent.

## Rerun

Both runs query live services, so a rerun gives new counts, not these bytes. With the current script, one run covers all
four blocks; to keep the committed file layout, run it twice into new dated folders:

    python analysis/scripts/platform_readiness_counts.py --out runs/platform_counts_YYYY-MM-DD --skip simulation
    python analysis/scripts/platform_readiness_counts.py --out runs/platform_counts_YYYY-MM-DD_simulation --skip datacite --skip hf --skip openalex

The first of these writes `simulation` and `surrogate_ml` into `queries`, which the 30 October file lacks. Copy the outputs
into a new dated folder under `docs/`, not over the frozen files. `analysis/scripts/requery_check.py` is the maintained way to compare
live counts with these.
