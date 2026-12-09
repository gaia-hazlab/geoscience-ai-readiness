# Harvest for the audit of records labeled AI-ready, 7 December 2026

Public summary of the harvest step in the gitignored run folder
`runs/ai_ready_audit_2026-12-07/`. Retrieved 2026-12-07T22:31:44+00:00
(`summary.json`, `retrieved_utc`).

Command (from the usage block of `analysis/scripts/ai_ready_audit_harvest.py`):

    python analysis/scripts/ai_ready_audit_harvest.py --out runs/ai_ready_audit_2026-12-07

The harvest uses the AI-ready phrases and the six geoscience discipline clauses of
`analysis/scripts/platform_readiness_counts.py`, so its population matches the counts in
`docs/archive_readiness_2026-10-30/platform_counts.json`. The script reads
`OPENALEX_API_KEY` when set and never writes it to a receipt.

| File | Content | Source in the run folder |
|---|---|---|
| `summary.json` | query strings, API totals and harvested counts per source and discipline | `summary.json`, copied unchanged |
| `receipts.json` | name, URL, HTTP status, SHA256 and retrieval time of each of the 21 requests | `receipts.json`, without the `file` field; no URL carried a key, token or e-mail parameter |
| `coding_summary.json` | counts and shares (with 95% intervals) from the model coding of the audit frame against criteria A1 to B7 | `screen/summary.json`, written by `analysis/scripts/ai_ready_audit_summary.py` from the model screen (`analysis/ai_readiness/readiness_audit.py`); copied unchanged (aggregates only) |
| `validation_design.json` | seed, strata and the 40 sampled record ids of the blind human validation | `screen/validation_design.json`, written by `analysis/scripts/ai_ready_audit_validation_sheet.py`; copied unchanged |
| `screen/manifest.json`, `screen/batch.json`, `screen/collect_manifest.json` | model (`claude-opus-5-5`), effort, prompt hash, batch id `msgbatch_01NWVyvw6Aag4nG6csnzppCV`, statuses, cost ($2.307) and SHA-256 of the model screen; no record text | the same files of `screen/`, written by `analysis/ai_readiness/readiness_audit.py`; copied unchanged on 9 December 2026. The prompt as sent is in `workflows/model_prompts/ai_ready_audit_2026-12-07/` |

## Harvest counts

| Source | Scope | API total | Harvested |
|---|---|---|---|
| DataCite | seismology | 14 | 14 |
| DataCite | geodesy_sar | 7 | 7 |
| DataCite | optical_remote_sensing | 89 | 89 |
| DataCite | weather_climate | 83 | 83 |
| DataCite | hydrology | 16 | 16 |
| DataCite | ocean | 11 | 11 |
| DataCite | unique records across disciplines | | 181 |
| OpenAlex | AI-ready phrase AND any geoscience clause | 2830 | 2830 |

All values from `summary.json`.

## Model coding (not yet validated by a person)

The frame holds 253 records; the model coded 184 as in scope (the record concerns
Earth or environmental observations, measurements, reanalyses or simulations;
`analysis/ai_readiness/readiness_audit_codebook_v0.1.md`), 51 as out of scope and
18 as unclear (`coding_summary.json`, `in_scope`). For the 184 in-scope
records, how many state each criterion at all, and how many state it specifically enough for
another team to check (`criterion_stated_any`, `criterion_stated_specific`; intervals in the file):

| Criterion | Stated | Stated specifically |
|---|---|---|
| A1 | 157 (85%) | 37 (20%) |
| A2 | 121 (66%) | 27 (15%) |
| A3 | 71 (39%) | 15 (8%) |
| A4 | 142 (77%) | 40 (22%) |
| B1 | 100 (54%) | 44 (24%) |
| B2 | 50 (27%) | 8 (4%) |
| B3 | 24 (13%) | 5 (3%) |
| B4 | 7 (4%) | 0 (0%) |
| B5 | 120 (65%) | 41 (22%) |
| B6 | 98 (53%) | 35 (19%) |
| B7 | 44 (24%) | 14 (8%) |

Validation: 40 records drawn in 5 strata with seed `ai-ready-audit-validation-2026-12-07`
(`validation_design.json`). Until a person codes them blind and the agreement is computed,
every number above is model output.

## Not published

The harvested records (`datacite_records.jsonl`, `openalex_works.jsonl`), the raw
responses (`raw/`), the audit frame (`frame.jsonl`, from `analysis/scripts/ai_ready_audit_frame.py`)
and the model screen with its validation sheet (`screen/screen.jsonl`, `requests.jsonl`, `pilot.jsonl`, `validation_sheet.csv`) stay private. They hold
per-record text from third parties and draft codings.

The model coding of what each record states against the codebook criteria is
unvalidated. It stays so until the blind human validation sheet is returned and
compared with the model codes. The shares above are reported as model coding only.
