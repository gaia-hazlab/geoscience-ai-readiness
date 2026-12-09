# Sources and license boundaries

- The software in this repository is MIT (`LICENSE`). Sixteen files in `analysis/ai_readiness/` were copied
  from Denolle-Lab/metascience-and-AI at commit `dc19d45b0bfd2eb98ffb8ad4bbd26f2e87f2ba6f` under the same
  MIT notice. Fifteen still match the hashes in `data/provenance/ai_readiness_source_hashes.json` (checked
  9 December 2026); the README copied with them has since been rewritten.
- The integration snapshot in `analysis/metascience/` keeps its original `LICENSE` and file
  manifest (`SOURCE_MANIFEST.json`). That license separates MIT software in `tools/` from CC BY 4.0
  seminar content, with exclusions for third-party papers. Keep those attributions and boundaries for the
  prose and codebooks that come with it.
- The scripts in `analysis/scripts/keyword_series/` and the October 2026 need sample in
  `data/openalex_keyword_series/2026-10-21/` were prepared for this project under the MIT notice. The
  sample's titles and abstracts were retrieved from OpenAlex, which distributes its metadata under CC0
  (below); the abstract text may remain under its publishers' terms.
- The Commentary figures, their exports and the tables in `paper/jgrmlc_commentary/figures/` are
  CC BY 4.0 (`paper/jgrmlc_commentary/figures/LICENSE`).
- The readiness instrument in `analysis/instrument/` adapts Marine Denolle's MLGeo lecture on AI-ready data,
  dated October 23, 2026. It is a task-conditioned research instrument, not a validated field-wide
  scale. The lecture's third-party references keep their own rights.
- Frozen OpenAlex responses and public bibliographic metadata keep OpenAlex's CC0 terms, separately from
  the software license: https://github.com/ourresearch/openalex-docs/blob/main/license.md
- DataCite and Hugging Face responses summarized in `docs/` are public metadata under their providers'
  terms. Quotes from archive pages and papers in `docs/` and `paper/jgrmlc_commentary/figures/data/` are
  short, attributed with a source URL, and remain under the original sources' terms. No full articles
  or PDFs are included.
- NumPy, Matplotlib, python-docx, nbformat, nbclient, ipykernel and the Anthropic SDK are external
  dependencies, not vendored. Each opt-in workflow needs only its own components.

No license here grants rights to private datasets, licensed full texts or other third-party material
that a user later retrieves with the optional tools.
