# Check of the audit-record citations (15 December 2026)

| | |
|---|---|
| Checked | the citations in `docs/ai_ready_audit_2026-12-07/records.csv` and `records.bib`, written by `analysis/scripts/ai_ready_audit_records.py` |
| Produced | `round1_entries.json`, `round2_entries.json` (the entries as checked), `round1_results.json`, `round2_results.json` (each agent's verdict, problems, proposed fields and the URLs it fetched), `logs_wf_fe3c2f86-abd/`, `logs_wf_ffd7c4fe-aa5/` (task text, tool calls, tokens, cost per agent); the corrections taken from them are `docs/ai_ready_audit_2026-12-07/records_overrides.csv` |
| Model | `claude-opus-5-5`, Claude Code Workflow tool, session `b0820dc0`; round 1 run `wf_fe3c2f86-abd` (4 agents, about $4), round 2 run `wf_ffd7c4fe-aa5` (3 agents, about $2), at API list prices |
| What a person checked | nothing yet |

## Round 1

`verify-audit-records.js` (args `{file}`, the path of `round1_entries.json`): one agent took all 10 entries built
from OpenAlex (no DOI) and checked them against the OpenAlex record and the repository page, and searched Crossref
for a DOI; three agents took 30 DOI entries drawn with seed `audit-records-2026-12-15` and checked each against
the Crossref or DataCite record and the landing page.

All 40 entries resolved to the work the audit read. 29 had at least one problem. The systematic ones were fixed in
the script for every record: article numbers missing from content-negotiation BibTeX (now taken from the Crossref
record), Copernicus meeting abstracts shown only as "Copernicus GmbH" (venue now read from the DOI), preprints
named after the DOI registrant (server now named), empty author names from Crossref records that tag an affiliation
as an author (dropped), HTML entities and unescaped characters. The record-specific ones, mostly the type, venue and
authors of the 10 OpenAlex works, went into `records_overrides.csv`, each row with the page it came from.

## Round 2

`verify-audit-records-round2.js` (args `{file}`, the path of `round2_entries.json`): 30 DOI entries not checked
in round 1, drawn with seed `audit-records-round2-2026-12-15` after the round-1 fixes, three agents.

All 30 resolved to the audited work. 13 carried a note: 6 that a Zenodo concept DOI was cited (the audit frame
holds the concept DOI, so it is kept) or that a spelling is the registry's own (kept as registered); 2 a
renderer error (hyphenated given names gave one initial, fixed); 2 a missing type tag (now taken from the
registry's citation); 3 a wrong type, venue or author list in the registry record (three overrides). A fourth
override fixes the same split surname in a sibling record found by search.

## What stays as registered

Spellings, years and publishers are the registry's even where a landing page differs (for example a placeholder
author "First A. Engell" in an IEEE record, or a publisher "Pacific Northwest National Laboratory 2"). Concept
DOIs are kept because they are what the audit frame recorded. 173 of the 253 records (the DOI records outside both
samples) were not checked by an agent beyond the systematic fixes.
