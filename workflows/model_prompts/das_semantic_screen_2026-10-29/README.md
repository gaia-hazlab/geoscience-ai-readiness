# DAS abstract screen, 29 October 2026 (and its retest of 6 November 2026)

What the prompt extracts: from the title and abstract of one paper in the distributed acoustic sensing (DAS) topic frame,
the role of AI (`ai_role`), AI method families, measurement families, whether DAS data were used (`das_used`), whether
the data were simulated only, a confidence and a rationale of at most 40 words. The codebook is
`analysis/ai_readiness/semantic_screen_codebook_v0.1.md` (version 0.1.0); it is part of the system prompt.

| Item | Value |
|---|---|
| Model | `claude-opus-5-5` (Claude Opus 5.5) |
| How the model is known | the request body sets it (`DEFAULT_MODEL`, `analysis/ai_readiness/semantic_screen.py:43`); the 1,264 sent rows of `screen_semantic.jsonl` store `model: claude-opus-5-5` from the `model` field the API returned (`message_to_row`), so it is the model that answered; the 159 rows never sent (no abstract) store the requested model (`collect()`, `semantic_screen.py:391-392`) |
| API | Message Batches for the full run; Messages (synchronous) for the 5-abstract pilot; same request body |
| Request parameters | `request_parameters.json`: `max_tokens` 8000, `output_config.effort` medium, `output_config.format` JSON schema (`output_schema.json`), system block with `cache_control` ephemeral; no temperature, thinking, tools or tool_choice; no server-side fallback |
| Records | 1,423 OpenAlex works (article or review, 2020 to 2025, title or abstract matches "distributed acoustic sensing"), harvested 29 October 2026; 1,264 sent (works with an abstract), 159 never sent and kept `unclear` |
| Result | 1,262 labeled, 2 `rationale_too_long_or_missing` (`collect_manifest.json`, `statuses`) |
| Pilot | 5 abstracts, 5 valid labels, $0.046 (`docs/semantic_scan_workflow_2026-10-29.md`, table "Pilot") |
| Prompt hash | `fea5a7ace5f4c907777f65c098a1504b003934299ef8efb8fa13199f29ba16cf` |
| Human validation | pending: 130-abstract blind sample drawn (`validation_design.json`, seed `das-validation-2026-10-29`), not coded |

## Files

| File | Content |
|---|---|
| `system_prompt.txt` | the system text, exactly as sent: fixed preamble, the codebook, then the output JSON schema |
| `user_prompt_template.txt` | the user turn with `{title}` and `{abstract}` as placeholders; the abstract is rebuilt from the OpenAlex inverted index (`core.reconstruct_abstract`) |
| `user_prompt_example_fixture.txt` | EXAMPLE, not a real record: the user turn rendered from the first row of the synthetic test fixture `analysis/ai_readiness/tests/fixtures/works.jsonl`. No real abstract is committed: the harvested `works.jsonl` stays private because the abstracts are third-party text |
| `output_schema.json` | the JSON schema sent as `output_config.format.schema` (the same schema is also printed at the end of the system text) |
| `request_parameters.json` | the request body with the long texts replaced by file names, the API used, parameters not set, the prompt hash, and file:line of every builder |

## Runs that sent this prompt

| Run | Batch id | Submitted (UTC) | Cost | Receipts in the repository |
|---|---|---|---|---|
| Main screen | `msgbatch_01HdBu5onQdhwxu6adW2ZjqL` | 2026-10-29 21:02 | $4.4849 | `data/semantic_screen/das_topic_2026-10-29/`: `prepare_manifest.json`, `batch.json`, `collect_manifest.json`, `summary.json`, `MANIFEST.json` |
| Retest (same requests resubmitted) | `msgbatch_01K4bnZbSjUVPqLqgAyxp174` | 2026-11-06 12:39 | $4.4573 | `docs/das_screen_checks_2026-11-06/second_batch/` (`prepare_manifest.json`, `batch.json`, `collect_manifest.json`, copied unchanged from the gitignored run folder on 9 December 2026) and the `second_batch` block of `docs/das_screen_checks_2026-11-06/checks.json` |

The retest used the same model, parameters and prompt hash, so it has no folder of its own. Its agreement with the main
screen (99.6% on `ai_role`, kappa 0.99; 98.8% on `das_used`, kappa 0.95; 1,260 papers compared) is in
`docs/das_screen_checks_2026-11-06/checks.json`, `retest`, computed offline by `analysis/scripts/das_screen_checks.py`.

Checked on 9 December 2026 against the gitignored run folders (read only): every request body stored in
`runs/das_topic_2026-10-29/semantic/requests.jsonl` and `runs/das_retest_2026-11-06/semantic/requests.jsonl` (1,264 each)
equals the body that the current `build_requests` produces from the private `works.jsonl`, user text included.

## Reproduce the hash

```sh
PYTHONPATH=analysis python -c "from ai_readiness import semantic_screen as s; print(s.prompt_sha256('claude-opus-5-5', 'medium'))"
```

The hash is the SHA-256 of the system text, the output schema, the model and the effort
(`prompt_sha256`, `analysis/ai_readiness/semantic_screen.py:104-108`). `tests/test_model_prompts.py` checks that it
recomputes to the value in the receipts above.

## Outputs and use

Labels: `data/semantic_screen/das_topic_2026-10-29/screen_semantic.jsonl`; per-year shares in `summary.json` and
`summary.csv`. The technical report (`docs/report/ai_readiness_solid_earth.html`, built by
`analysis/scripts/build_report.py`) uses them; the Commentary uses no number from this screen.

Generated by `analysis/scripts/export_model_prompts.py` (all files except this README).
