# Report bibliography: BibTeX for every work analyzed (11 December 2026)

| | |
|---|---|
| Produced | `docs/bibliography_2026-12-11/references.bib` (253 entries), `entries.csv` (key, kind, DOI, method, verdict, which candidates each entry covers and where they were cited), `raw.json` (both agents' outputs, local paths replaced), `logs_wf_e4c90cae-03a/` (task text, tool calls, tokens, cost per agent) |
| Used by | section 12 of the technical report (`analysis/scripts/report_bibliography.py`) |
| Model | `claude-opus-5-5` for every agent, Claude Code Workflow tool, session `b0820dc0`, run `wf_e4c90cae-03a`, 32 agents, about $19 at API list prices |
| What a person checked | nothing yet; each entry was checked by a second agent against the registry record or the page |

## Steps

1. `make_batches.py SCRATCH` collects 318 candidates: every paper and data source behind the report's tables
   (`build_report.reference_lists()`), and every paper, preprint, supplement, or DOI-bearing landing page, data card or
   documentation page in `paper/jgrmlc_commentary/figures/data/rubric_elements/sources.csv`. It writes
   `candidates.json` here and 16 batch files of 20 to SCRATCH.
2. `report-bibliography.js` (args `{repo, scratch}`), per batch in a pipeline: a resolver agent identifies each
   citable work (a supplement or PMC copy is its paper; a preprint and its published version are one entry with the
   arXiv id as eprint), finds the DOI on Crossref, DataCite or arXiv, takes BibTeX by DOI content negotiation or from
   arXiv, or builds an `@misc` entry from the page with no invented fields. A skeptic agent then refetches each
   registry record and compares title, authors, year, venue and type, fixing what is wrong.
3. `ingest_bibliography.py` takes the skeptic's version of each entry, merges entries across batches by DOI, gives
   colliding keys suffixes, normalizes types for standard BibTeX styles, checks that every candidate is covered, and
   writes `references.bib` and `entries.csv`.

Result: 253 entries (165 by DOI content negotiation, 41 from DataCite, 21 from arXiv, 44 built from the page before
merging); 38 corrected by the skeptic; 1 candidate skipped (a report row with no source); none dropped. All entries
compile with BibTeX (`plainnat`); 6 web pages have no year because none could be confirmed.

## Rerun

```
python workflows/report_bibliography_2026-12-11/make_batches.py <scratch>
# Claude Code Workflow tool: scriptPath report-bibliography.js, args {"repo": "<repo>", "scratch": "<scratch>"}
python workflows/report_bibliography_2026-12-11/ingest_bibliography.py <workflow output file>
```
