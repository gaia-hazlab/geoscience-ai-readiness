# data/

Frozen snapshots, each pinned by its own manifest, and the repository's provenance manifests.

| Folder | Content | Pinned by |
|---|---|---|
| `openalex/2026-10-21/` | OpenAlex DAS counts and all-article denominators, 2020 to 2025 | `manifest.json` |
| `openalex_keyword_series/2026-10-21/` | OpenAlex keyword series, need queries, twenty-work need sample and its coding ([README](openalex_keyword_series/2026-10-21/README.md)) | `MANIFEST.json` |
| `semantic_screen/das_topic_2026-10-29/` | DAS topic-frame harvest records and the abstract-level semantic screen ([README](semantic_screen/das_topic_2026-10-29/README.md)) | `MANIFEST.json` |
| `provenance/` | Release validation receipt of 6 November 2026, source manifest of the files copied in at 0.3.0, hashes of the `ai_readiness` files imported from metascience-and-AI | `SHA256SUMS.txt` |

`pixi run -e report requery-offline` checks the snapshot hashes; `pixi run verify` checks every release
file against `SHA256SUMS.txt`. What each file is and which code reads it: [docs/provenance.md](../docs/provenance.md).

## Paths before 9 December 2026

On 9 December 2026 the code folders moved under `analysis/` and `provenance/` moved here. Manifests,
receipts and config copies written before that date name the old paths. They are hash-pinned, so they
were not edited. Read old paths with this table:

| Path before 9 December 2026 | Path from 9 December 2026 |
|---|---|
| `scripts/` | `analysis/scripts/` |
| `tools/ai_readiness/` | `analysis/ai_readiness/` |
| `standalone/` | `analysis/literature_study/` |
| `integration/metascience_support/` | `analysis/metascience/` |
| `instrument/` | `analysis/instrument/` |
| `notebooks/` | `analysis/notebooks/` |
| `protocols/modality_codebook_v0.1.json` | `analysis/ai_readiness/modality_codebook_v0.1.json` |
| `protocols/README.md` | folded into `analysis/ai_readiness/README.md` |
| `provenance/` | `data/provenance/` |
