# Audit of records labeled AI-ready, 7 December 2026

What the prompt extracts: from the title and description (DataCite dataset) or abstract (OpenAlex work) of one record that
calls itself AI-ready or ML-ready, whether it concerns Earth or environmental data (`in_scope`), the kind of unit, what the
AI-ready phrase refers to, whether a use is named, a grade of 0, 1 or 2 for each of criteria A1 to A4 and B1 to B7,
whether the claim reduces to analysis readiness, a confidence and a rationale. The codebook is
`analysis/ai_readiness/readiness_audit_codebook_v0.1.md`; it is part of the system prompt.

| Item | Value |
|---|---|
| Model | `claude-opus-5-5` (Claude Opus 5.5) |
| How the model is known | the request body sets it (`DEFAULT_MODEL`, `analysis/ai_readiness/readiness_audit.py:28`); `docs/ai_ready_audit_2026-12-07/screen/manifest.json` and `batch.json` record it; all 253 rows of the private `screen.jsonl` and all 5 pilot rows store `model: claude-opus-5-5`, taken from the `model` field the API returned (`to_row`) |
| API | Message Batches for the frame; Messages (synchronous) for a 5-record pilot (3 datasets, 2 publications); same request body |
| Request parameters | `request_parameters.json`: `max_tokens` 8000 (fixed in `prepare`), `output_config.effort` medium, `output_config.format` JSON schema (`output_schema.json`), system block with `cache_control` ephemeral, user content as a plain string; no temperature, thinking, tools or tool_choice |
| Records | 253 records in the audit frame, built by `analysis/scripts/ai_ready_audit_frame.py` from 181 DataCite datasets and 2,830 OpenAlex works harvested on 7 December 2026 (`docs/ai_ready_audit_2026-12-07/summary.json`) |
| Result | 253 labeled (`screen/collect_manifest.json`); the model coded 184 in scope, 51 out, 18 unclear (`coding_summary.json`) |
| Batch | `msgbatch_01NWVyvw6Aag4nG6csnzppCV`, submitted 2026-12-07 22:53 UTC, collected 22:59 UTC, $2.307 |
| Prompt hash | `21894a4438ab2c8372df9b1bb44e12f146fffbe417bcc72482103b7b34174698` |
| Human validation | pending: 40 records in 5 strata drawn (`docs/ai_ready_audit_2026-12-07/validation_design.json`, seed `ai-ready-audit-validation-2026-12-07`), not coded |

## Files

| File | Content |
|---|---|
| `system_prompt.txt` | the system text, exactly as sent: fixed preamble, the codebook, then the output JSON schema |
| `user_prompt_template_dataset.txt` | the user turn for a record of unit `dataset`, with `{source}`, `{title}` and `{text}` as placeholders |
| `user_prompt_template_publication.txt` | the same for unit `publication` (the text is labeled `Abstract`) |
| `user_prompt_example_fixture.txt` | EXAMPLE, not a real record: the user turn rendered from the first row of the synthetic test fixture `analysis/ai_readiness/tests/fixtures/works.jsonl`, projected as an OpenAlex publication. The real frame stays private because descriptions and abstracts are third-party text |
| `output_schema.json` | the JSON schema sent as `output_config.format.schema` (also printed at the end of the system text) |
| `request_parameters.json` | the request body with the long texts replaced by file names, the API used, parameters not set, the prompt hash, and file:line of every builder |

The templates are rendered by running `prepare` (`analysis/ai_readiness/readiness_audit.py:167-183`) on placeholder
records in a temporary folder. An empty record text is sent as `[none]`; the frame cuts each text at 4,000 characters.

Checked on 9 December 2026 against the gitignored run folder (read only): every one of the 253 request bodies stored in
`runs/ai_ready_audit_2026-12-07/screen/requests.jsonl` equals what the current code builds from the private
`frame.jsonl`, user text included.

## Receipts in the repository

`docs/ai_ready_audit_2026-12-07/screen/`: `manifest.json` (model, effort, prompt hash, 253 requests), `batch.json` (batch
id) and `collect_manifest.json` (statuses, cost, SHA-256 of the private `screen.jsonl`), copied unchanged from the run
folder on 9 December 2026. They hold no record text; `manifest.json` names the frame by its repository-relative path.

## Reproduce the hash

```sh
PYTHONPATH=analysis python -c "from ai_readiness import readiness_audit as a; print(a.prompt_sha256('claude-opus-5-5', 'medium'))"
```

The hash is the SHA-256 of the system text, the model and the effort (`prompt_sha256`,
`analysis/ai_readiness/readiness_audit.py:67-69`); the schema is inside the system text. The 5 pilot rows carry the same
hash. Two of them are marked `rationale_too_long` because the parser then enforced a rationale length; the parser was
relaxed before the batch, and the prompt did not change.

## Outputs and use

Aggregates: `docs/ai_ready_audit_2026-12-07/coding_summary.json` (by `analysis/scripts/ai_ready_audit_summary.py`) and
its copy `paper/jgrmlc_commentary/figures/data/figure2_audit_summary_unvalidated.json`. The Commentary uses them in
section 3.4 and the abstract; its AI-use statement names Claude Opus 5.5. The per-record codes stay private.

Generated by `analysis/scripts/export_model_prompts.py` (all files except this README).
