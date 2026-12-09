# DAS topic-frame harvest and abstract screen, 29 October 2026

Frozen outputs of the distributed acoustic sensing (DAS) topic-frame harvest of 29 October 2026 (OpenAlex works typed
article or review, 2020 to 2025, whose title or abstract contains "distributed acoustic sensing"; 1,423 works) and of the
abstract-level model screen run on it the same day. The model labels are not validated by a person. `MANIFEST.json`
holds the SHA-256 of every file below and of the full `works.jsonl`, which is not committed because it carries abstracts.
This README is not listed in `MANIFEST.json`.

## Producers

| File | Written by |
|---|---|
| `harvest_config.json`, `harvest_manifest.json` | `analysis/literature_study/literature_study.py harvest` with `analysis/literature_study/config.das_topic.json` (as `frozen_config.json` and `manifest.json` of the run folder `runs/das_topic_2026-10-29/`, gitignored) |
| `works_index.jsonl` | `analysis/scripts/build_works_index.py`, from the gitignored `runs/das_topic_2026-10-29/works.jsonl` |
| `screen_semantic.jsonl`, `summary.json`, `summary.csv`, `collect_manifest.json`, `prepare_manifest.json`, `batch.json`, `validation_design.json` | `analysis/ai_readiness/semantic_screen.py` (`prepare`, `submit`, `collect`, `aggregate`; pixi tasks `das-screen-*` in the `semantic` environment) |

On 30 October 2026 these files were copied unchanged from the run folder, and `works_index.jsonl` was written by the same
projection that `analysis/scripts/build_works_index.py` now holds. On 9 December 2026 that script, run on the private
`works.jsonl` (SHA-256 `23e760cc…52bd`, as in `MANIFEST.json`) with output to a scratch folder, produced a file
byte-identical to `works_index.jsonl` (1,423 rows).

## Wording change of 9 December 2026

On 9 December 2026 one value in `harvest_config.json` was reworded: the opening clause of `frame.definition`, which
named the DAS adoption quantity by its label in an internal planning document, now reads "Topic frame for the DAS adoption
measurement:", the wording already used in `analysis/literature_study/config.das_topic.json`. Nothing else in the file and no other
file in this folder changed, apart from the `harvest_config.json` hash in `MANIFEST.json`. The `config_sha256` recorded in `harvest_manifest.json`
(`412cb37c…a9b9`) is the harvester's fingerprint of the configuration as it ran, with the original wording; it no
longer matches a fingerprint computed from the reworded file. The query itself (phrase, years, types) is unchanged.
