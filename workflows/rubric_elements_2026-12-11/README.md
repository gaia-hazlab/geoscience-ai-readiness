# Rubric elements: the final encoding of the 30 Commentary datasets (11 December 2026)

| | |
|---|---|
| Produced | `paper/jgrmlc_commentary/figures/data/rubric_elements/`: `element_codes.csv` (30 datasets x 72 elements), `sources.csv`, `item_scores.csv`, `dataset_scores.csv`, `criterion_means.csv`, `review/raw.json`, `review/calibration_quotes.json`, and per run `review/logs_wf_dbc72a83-be6/` and `review/logs_wf_eb14ee8c-201/` (`agents.csv`, `tool_calls.csv`, `prompts.jsonl.gz`) |
| Supersedes | `workflows/rubric_documentation_2026-12-10/` (three-level 0/1/2 code per criterion), kept as the record of the earlier scale |
| Approved | M. Denolle, 11 December 2026: the element list, binary element codes, equal weights of rubric items; declared the final encoding |
| Model | `claude-opus-5-5` for every agent, Claude Code Workflow tool, session `b0820dc0` |
| Run | `wf_dbc72a83-be6`, started 2026-12-11 14:16 UTC |
| What a person checked | the element list (approved before the run); no code is checked by a person cell by cell |

## Why the encoding changed

On the 0/1/2 scale of 10 December, 89 of the 99 Figure 1 cells were coded 1 ("incomplete"): almost every dataset
documents part of each criterion. Any mean of those codes sits near 1, so scores could not separate datasets. Coding the
elements each criterion asks for, one by one, keeps the information the three-level code discarded.

## The rubric

The instrument is `analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt` (criteria A1 to A4,
analysis readiness; B1 to B7, learning and generalization). `analysis/instrument/rubric_elements.csv` splits each
criterion into the elements its own wording names: 72 elements (A1 7, A2 8, A3 6, A4 6, B1 8, B2 8, B3 4, B4 3, B5 10,
B6 6, B7 6). One element was worded with the instrument's "reproducible loader or partial read" (A4.6); none was added
from outside the instrument.

**Change of 17 December 2026.** A1.5 (permission for model training) was folded into A1.4, now "Access terms or
license, including any limit on model training or redistribution" (decision of M. Denolle: for open data the license
answers it; the two had the same code for 29 of 30 datasets). `merge_a1_5.py` removed A1.5 from the element list and
the codes (the 30 rows are kept in `rubric_elements/review/element_codes_A1.5_merged_2026-12-17.csv`) and rescored; no
element was recoded. The rubric has 71 elements; AI readiness moved by at most 1.2 points. The counts below describe
the run of 11 December, with 72 elements.

## How a partial grade is encoded

Each element of each dataset gets one code, for the use the dataset's own authors state
(`paper/jgrmlc_commentary/figures/data/review/rubric_documentation_uses.csv`, recorded 10 December 2026):

| Code | Meaning | Required record |
|---|---|---|
| 1 | Stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters | verbatim quote (25 words at most), source id, location |
| 0 | Not found in any source checked, or mentioned only in general terms; `mentioned_only` marks the second case | where the coder looked |
| N/A | Does not apply to the stated use | the reason; fixed cases below |
| U | The place where it would be documented could not be reached | the place |

Fixed N/A cases: B1.5 (simulation families) for observations; B2.2 (target distribution) without targets; B4.1 to B4.3
when no augmentation is applied or named in the stated use; B5 elements outside the stated learning regime (supervised
B5.1 to B5.5, self-supervised B5.6 to B5.8, pseudo-labels all ten); B6.4 and B6.5 when no dimensionality reduction is
applied or named.

Scores:

- rubric item percent = elements coded 1 / elements coded 1 or 0 (N/A and U are left out; U is counted and reported);
- A = mean of the A1 to A4 percents; B = mean of the B1 to B7 percents that exist; items weigh equally whatever their
  number of elements;
- AI readiness = (A + B) / 2;
- a rubric item's readiness across datasets = mean of its percents over those datasets (`criterion_means.csv`).

## Protocol (`rubric-elements.js`)

Per dataset, in a pipeline (datasets do not wait for one another):

1. **Sources**: one agent builds the source registry: every public document a coder should read (paper, supplement,
   data card, README, landing page, license, repository files, issues), each opened and recorded with URL, version or
   date, and how far it was read.
2. **Code**: three agents code all 72 elements independently, each with a lens: auditor (finds the statement),
   reproducer (tries to check it), literalist (matches the element's exact wording). Each may register extra sources.
3. **Resolve**: one agent takes the majority code per element, with the votes recorded; on a three-way split it reads
   the sources itself.
4. **Verify**: a skeptic tests every element that is not a unanimous 1 (all 0, N/A, U and split votes) against the
   sources and returns only the codes it would change.
5. **Quotes**: a quote checker opens the cited source of every element coded 1 and returns verified, corrected (new
   verbatim quote and location), absent (code becomes 0) or unreachable (code becomes U).

Then, across all datasets, 11 calibration judges (one per rubric item) make equal documentary facts get equal codes and
list changes with reasons naming the datasets compared. 221 agents in all.

Last, `calibration-quotes.js` (run `wf_eb14ee8c-201`, 15 agents, one per dataset) opens the source for each of the
22 elements that calibration raised to 1, because the calibration judges compared datasets and did not reread
documents. A verified quote keeps the 1 with that quote; a quote not found reverts the element to its code before
calibration. Result: 20 verified, 2 reverted (T6 B2.5 and S17 A3.5, both back to 0). Arguments:
`calibration_quotes_args.json`; output: `review/calibration_quotes.json`.

### What each step changed (counted from `element_codes.csv`)

| Step | Elements |
|---|---|
| Coded, 30 datasets x 72 elements | 2160 |
| Three coders unanimous | 1896 |
| Changed by the skeptic | 21 |
| Quote checker: verified / corrected quote | 1116 / 12 |
| Changed by calibration (of which raised to 1) | 69 (22) |
| Calibration raises kept after the quote check / reverted | 20 / 2 |
| Final codes 1 / 0 / N/A / U | 1124 / 659 / 373 / 4 |
| Codes of 0 flagged as mentioned only in general terms | 294 |
| Sources registered | 729 |
| Quotes behind a 1 longer than the 25-word limit set in the prompts (longest 35) | 48 |

`ingest.py` applies the steps in that order and keeps every intermediate code in `element_codes.csv`
(`code_auditor`, `code_reproducer`, `code_literalist`, `code_resolved`, `skeptic_changed_from`, `quote_check`,
`code_before_calibration`, `calibration_changed_from`, `calibration_reason`), so that every change is traceable. It
flags any element coded 1 without a quote or with a source missing from the registry.

## Provenance kept

| What | Where |
|---|---|
| Every prompt, verbatim | `rubric-elements.js`; `calibration-quotes.js`; the exact task text each agent received in `review/logs_<run>/prompts.jsonl.gz` |
| Inputs | `run_args.json` (written by `python build_args.py --run <repo> <scratch>`; the local paths in it and in `args.json` are replaced by `<repo>` and `<scratch>`), `args.json` (full dataset records), `analysis/instrument/rubric_elements.csv`, the stated-uses table |
| Every agent's structured output | `review/raw.json` (main run), `review/calibration_quotes.json` (quote check) |
| What each agent opened | `review/logs_<run>/tool_calls.csv`: every URL fetched, search run, file read and shell command, with time |
| Tokens, time and cost per agent | `review/logs_<run>/agents.csv`; main run `wf_dbc72a83-be6` 221 agents, 3078 tool calls, about $270 at API list prices; quote check `wf_eb14ee8c-201` 15 agents, 105 tool calls, about $6 |
| Sources, with versions and access date | `sources.csv` |
| The full transcripts | not committed (they hold the full text of the pages read); they stay in the Claude Code session folder `subagents/workflows/wf_dbc72a83-be6/` and `wf_eb14ee8c-201/` on M. Denolle's machine |

One input was corrected before the run: the dataset record for Cook Inlet DAS had stated that Xiao et al. 2026
(DeepSubDAS) reuse its picks as labels; that was never confirmed, and `build_args.py` rewords it as unconfirmed.

## Limits

All coders are AI models reading public documents; their agreement is agreement between AI procedures, not
inter-rater reliability between people. "Specific enough to check" still takes judgement at the margin; the quote
requirement and the quote checker make each 1 auditable, and the calibration judges align the margin across datasets.
Quote length: the prompts capped quotes at 25 words; 48 of the 1124 quotes behind a 1 run longer (up to 35 words) and
were kept verbatim rather than cut. Sources change: codes describe the documents as read on 11 December 2026, with the versions in `sources.csv`.

## Rerun

```
python build_args.py > args.json
python build_args.py --run <absolute repo path> <scratch folder> > run_args.json
# Claude Code Workflow tool: scriptPath rubric-elements.js, args = contents of run_args.json
# Claude Code Workflow tool: scriptPath calibration-quotes.js, args = contents of calibration_quotes_args.json
python ingest.py <rubric-elements output file> <calibration-quotes output file>
python ../distill_agent_transcripts.py <session folder>/subagents/workflows/<run id> \
  ../../paper/jgrmlc_commentary/figures/data/rubric_elements/review/logs_<run id>/ --prompts
```
