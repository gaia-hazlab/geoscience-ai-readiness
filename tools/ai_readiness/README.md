# ai_readiness

Python package installed by this repository (`pyproject.toml`, `pixi.toml`). It holds the two model-coded
steps behind the deliverables and the offline functions they share.

| File | Role |
|---|---|
| `semantic_screen.py` | Screens title and abstract of each work with the Claude API: AI role, AI method families, measurement families, whether the analysis uses DAS. Produced `data/semantic_screen/das_topic_2026-10-29/` |
| `semantic_screen_codebook_v0.1.md` | Codebook of the screen. Its text is part of the prompt (hash `fea5a7ace5f4`), so editing it changes the hash |
| `readiness_audit.py` | Codes what a record labeled AI-ready states against criteria A1 to A4 and B1 to B7. Produced the model coding summarized in `docs/ai_ready_audit_2026-12-07/` |
| `readiness_audit_codebook_v0.1.md` | Codebook of the audit |
| `core.py` | Offline functions: DOI normalization, deduplication, abstract reconstruction, keyword screen, stratified sampling, reviewed-evidence reports with design weights |
| `tests/` | Offline tests with synthetic fixtures |

Both model-coded steps are screening evidence. Every row records model, prompt hash, usage and cost. A
missing abstract or a failed answer is `unclear`, never negative. Neither output is validated by a person
yet.

## Credentials and cost

The default environment never imports the API client. `pilot` and `submit` spend money: they need
`--execute`, the `anthropic` package (pixi environment `semantic`, or `pip install '.[semantic]'`) and an
existing `ANTHROPIC_API_KEY` or `ant auth login` profile. Nothing here creates a key.

## Semantic screen

```sh
export PYTHONPATH=tools
python -m ai_readiness.semantic_screen prepare --works runs/das/works.jsonl --out runs/das/semantic
python -m ai_readiness.semantic_screen pilot --out runs/das/semantic --limit 5 --execute
python -m ai_readiness.semantic_screen submit --out runs/das/semantic --execute --max-usd 40
python -m ai_readiness.semantic_screen collect --out runs/das/semantic
python -m ai_readiness.semantic_screen aggregate --out runs/das/semantic
```

`prepare` is offline. It writes one Message Batch request per work with an abstract, a
`missing_abstract.jsonl` list, and a manifest with a token and cost estimate (`--count-tokens` measures a
sample with the free endpoint). `pilot` screens a few abstracts synchronously so the labels can be read
before a batch. `collect` writes `screen_semantic.jsonl` with one row per work and a receipt with totals.
`aggregate` writes per-year counts and shares with Wilson intervals. The denominators are rows with a
label other than unclear, and the unclear, unlabeled and missing-abstract counts stand beside each share.
The pixi tasks `das-screen-*` run these steps on the DAS corpus.

Validate before any figure:

```sh
python -m ai_readiness.semantic_screen validation-sample --out runs/das/semantic --n-per-stratum 8
# two coders fill the human_* fields in copies of validation_template.jsonl, then adjudicate
python -m ai_readiness.semantic_screen validate --out runs/das/semantic --human coded_adjudicated.jsonl --human2 coder_b.jsonl
python -m ai_readiness.semantic_screen aggregate --out runs/das/semantic_v --validation runs/das/semantic/validation_metrics.json
python -m ai_readiness.semantic_screen plot --out runs/das/semantic_v --outprefix runs/das/figures/das_ai
```

The template is blind: coders see title and abstract only. `validate` reports per-class precision,
recall, percent agreement and Cohen's kappa against the human coding, and inter-coder agreement when two
files are given. `plot` refuses without validation metrics unless `--draft`, which watermarks the figure.
The DAS run is documented in `docs/semantic_scan_workflow_2026-10-29.md`.

## AI-ready audit

```sh
python scripts/ai_ready_audit_harvest.py --out runs/ai_ready_audit_<date>
python scripts/ai_ready_audit_frame.py runs/ai_ready_audit_<date>
python -m ai_readiness.readiness_audit prepare --frame runs/ai_ready_audit_<date>/frame.jsonl --out runs/ai_ready_audit_<date>/screen
python -m ai_readiness.readiness_audit pilot --out runs/ai_ready_audit_<date>/screen --limit 5 --execute
python -m ai_readiness.readiness_audit submit --out runs/ai_ready_audit_<date>/screen --execute
python -m ai_readiness.readiness_audit collect --out runs/ai_ready_audit_<date>/screen
python scripts/ai_ready_audit_summary.py runs/ai_ready_audit_<date>/screen
python scripts/ai_ready_audit_validation_sheet.py runs/ai_ready_audit_<date>/screen --n 40 --n-out-of-scope 6 --seed <seed>
```

The codebook codes one record's own text: scope, what the AI-ready phrase is attached to, whether a use
is named, how far each criterion is stated (0, 1 or 2), and whether the claim reduces to analysis
readiness. The validation sheet holds record text only, never the model labels.

## Offline checks

```sh
PYTHONPATH=tools python -m unittest discover -s tools/ai_readiness/tests -v
```

No credentials, network requests or model jobs are needed. The tests use synthetic fixtures and fake
API clients.

## Origin

`core.py` and its tests were imported from Denolle-Lab/metascience-and-AI at commit
`dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f` (hashes in `provenance/ai_readiness_source_hashes.json`). The
command-line study toolkit that came with them (adapter, `ai-readiness` command, plot script, example
protocols, annotation schema) was removed on 8 December 2026 and is in release 0.5.0 on Zenodo
(https://doi.org/10.5281/zenodo.24990507).
