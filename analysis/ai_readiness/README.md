# ai_readiness

Python package installed by this repository (`pyproject.toml`, `pixi.toml`). It holds the two model-coded
steps behind the deliverables, the offline functions they share, and the `ai-readiness` command for
importing, sampling, annotating and reporting on existing literature records.

| File | Role |
|---|---|
| `semantic_screen.py` | Screens title and abstract of each work with the Claude API: AI role, AI method families, measurement families, whether the analysis uses DAS. Produced `data/semantic_screen/das_topic_2026-10-29/` |
| `semantic_screen_codebook_v0.1.md` | Codebook of the screen. Its text is part of the prompt (hash `fea5a7ace5f4`), so editing it changes the hash |
| `modality_codebook_v0.1.json` | Measurement families and the rules for counting them, used by the semantic screen (see below) |
| `readiness_audit.py` | Codes what a record labeled AI-ready states against criteria A1 to A4 and B1 to B7. Produced the model coding summarized in `docs/ai_ready_audit_2026-12-07/` |
| `readiness_audit_codebook_v0.1.md` | Codebook of the audit |
| `core.py` | Offline functions: DOI normalization, deduplication, abstract reconstruction, keyword screen, stratified sampling, reviewed-evidence reports with design weights |
| `__main__.py`, `adapter.py` | The `ai-readiness` command: import existing OpenAlex/DOI/corpus metadata, bind an existing DOI selection or Nature random draw to exact IDs, attach a design, sample a verified frame, write blank annotation templates, report reviewed counts, queue local PDF and coding evidence (`bridge`), compare two cohorts only behind recorded gates |
| `plot_report.py` | Plots a reviewed report; refuses empty or unreviewed templates |
| `annotation.schema.json` | JSON Schema of one human annotation record |
| `cohort_protocol.example.json`, `endpoint_protocol.example.json` | Example comparability and endpoint protocols for `compare` and `report --endpoint-protocol` |
| `tests/` | Offline tests with synthetic fixtures |

## Modality codebook

`modality_codebook_v0.1.json` (dated 21 October 2026) defines the physical measurement families, such
as `seismic_elastic` and `geodetic_position_displacement`, and the rules for counting them: families
come from the inputs a paper actually analyzes, not from introductory mentions, platforms or alternative
transforms of the same signal. The DAS semantic screen labels measurement families with these definitions,
and `tests/test_semantic_screen.py` checks that the screen's schema lists the same families.

The file sat at `protocols/modality_codebook_v0.1.json` until 9 December 2026, when it moved here. The
screen's codebook, `semantic_screen_codebook_v0.1.md`, still names it by that original path. That text is
part of the prompt behind hash `fea5a7ace5f4`, which the report cites, so it is left unedited: correcting
the path would change the hash. Read `protocols/modality_codebook_v0.1.json` in the codebook as this file.

The file's `status` field still reads `draft_not_executed`: it was written for a full-text study that was
never run. That study's protocol and allocation config were removed on 8 December 2026 and are in release
0.5.0 on Zenodo (https://doi.org/10.5281/zenodo.24990507).

## Evidence status

Both model-coded steps are screening evidence. Every row records model, prompt hash, usage and cost. A
missing abstract or a failed answer is `unclear`, never negative. Neither output is validated by a person
yet.

## Credentials and cost

The default environment never imports the API client. `pilot` and `submit` spend money: they need
`--execute`, the `anthropic` package (pixi environment `semantic`, or `pip install '.[semantic]'`) and an
existing `ANTHROPIC_API_KEY` or `ant auth login` profile. Nothing here creates a key.

## Semantic screen

```sh
export PYTHONPATH=analysis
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
python analysis/scripts/ai_ready_audit_harvest.py --out runs/ai_ready_audit_<date>
python analysis/scripts/ai_ready_audit_frame.py runs/ai_ready_audit_<date>
python -m ai_readiness.readiness_audit prepare --frame runs/ai_ready_audit_<date>/frame.jsonl --out runs/ai_ready_audit_<date>/screen
python -m ai_readiness.readiness_audit pilot --out runs/ai_ready_audit_<date>/screen --limit 5 --execute
python -m ai_readiness.readiness_audit submit --out runs/ai_ready_audit_<date>/screen --execute
python -m ai_readiness.readiness_audit collect --out runs/ai_ready_audit_<date>/screen
python analysis/scripts/ai_ready_audit_summary.py runs/ai_ready_audit_<date>/screen
python analysis/scripts/ai_ready_audit_validation_sheet.py runs/ai_ready_audit_<date>/screen --n 40 --n-out-of-scope 6 --seed <seed>
```

The codebook codes one record's own text: scope, what the AI-ready phrase is attached to, whether a use
is named, how far each criterion is stated (0, 1 or 2), and whether the claim reduces to analysis
readiness. The validation sheet holds record text only, never the model labels.

## Study toolkit (`ai-readiness` command)

The semantic screen and the AI-ready audit above produced committed data. The toolkit below did not: it is kept as
the importing, sampling and annotation tool of the wider study (see `docs/provenance.md`), and `pixi run all` checks
that its command still starts.

```sh
ai-readiness --help                    # or: PYTHONPATH=analysis python -m ai_readiness --help
ai-readiness import --input works.jsonl --out runs/x/records.jsonl --cohort earth --ontology earth_measurement_families
ai-readiness screen --input runs/x/records.jsonl --out runs/x/screened.jsonl
ai-readiness template --input runs/x/screened.jsonl --out runs/x/annotations.jsonl
ai-readiness report --input runs/x/annotations.jsonl --out runs/x/report.json
python -m ai_readiness.plot_report runs/x/report.json --outprefix build/study/readiness
```

Every subcommand is offline: it reads records already on disk and never retrieves anything. Each refuses
to overwrite an existing output. `screen` flags candidate mentions only, `template` leaves every
actual-use label unknown, and `report` counts reviewed annotations. With a bound sampling design it also
gives weighted estimates. `sample` refuses anything but a verified complete frame. The retrieval and
model-coding clients that feed it are in `analysis/metascience/`. No reviewed real-data
result is included.

## Offline checks

```sh
PYTHONPATH=analysis python -m unittest discover -s analysis/ai_readiness/tests -v
```

No credentials, network requests or model jobs are needed. The tests use synthetic fixtures and fake
API clients.

## Origin

`core.py`, `__init__.py`, the command-line study toolkit (`__main__.py`, `adapter.py`, `plot_report.py`,
the example protocols and the annotation schema) and the tests with their fixture were imported from
Denolle-Lab/metascience-and-AI at commit `dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f` (hashes in
`data/provenance/ai_readiness_source_hashes.json`). The toolkit files were removed on 8 December 2026 and
restored unchanged on 9 December 2026. The package sat in `tools/ai_readiness/` until 9 December
2026, when it moved to `analysis/ai_readiness/`.
