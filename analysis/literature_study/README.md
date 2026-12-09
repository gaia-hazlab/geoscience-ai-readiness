# OpenAlex harvester (standalone)

`literature_study.py` (version 0.3.0, standard library only) harvested the DAS corpus behind the
semantic screen in `data/semantic_screen/das_topic_2026-10-29/`. The report and notebook 01 name these
paths. The folder was `standalone/` until 9 December 2026.

| File | Role |
|---|---|
| `literature_study.py` | `harvest` (dry run by default; `--execute` sends OpenAlex metadata requests), plus offline `screen`, `sample`, `template` and `report` steps |
| `config.das_topic.json` | The DAS topic frame: articles and reviews with "distributed acoustic sensing" in title or abstract, 2020 to 2025 |
| `config.example.json` | A journal frame with unresolved source IDs; used by the `dry-run` pixi task |
| `annotation.schema.json` | JSON Schema of one human annotation record written by `template` and read by `report`: eligibility, measurement families, actual AI use, fusion labels, each positive label with a source locator and a short evidence excerpt. The CLI enforces the key evidence and label rules; full schema validation needs an external validator |
| `tests/` | Offline tests with synthetic fixtures |

## Topic frame

`frame.kind: "topic"` harvests every work whose title or abstract matches a quoted phrase, one query per
year, with the listed `types`. `config.das_topic.json` uses the same filter as the frozen counts in
`data/openalex/2026-10-21/`. A topic frame is a query-conditioned corpus, not a journal census: the
manifest and the sample design are labeled `frame_kind: topic`, the phrase may name a measurement but is
refused when it contains AI or ML terms, and the sampler stratifies a topic frame by year and AI screen
only.

```sh
python analysis/literature_study/literature_study.py harvest --config analysis/literature_study/config.das_topic.json --dry-run
pixi run -e semantic das-harvest     # network; writes runs/das_topic_2026-10-29/
```

## Retrieval

Retrieval is opt-in (`--execute`) and bounded by `--max-pages`, a total per invocation. Repeat the
command to resume; a changed config needs a new output folder. OpenAlex limits `per_page` to 100, and
cursor paging beyond the first page needs an existing key in `OPENALEX_API_KEY`. The program never
creates a key, writes public URLs without credentials, and stops when a page needs a key it does not have.

Each run stores the raw response envelopes, timestamps, public query URLs, SHA-256 hashes, the frozen
configuration, cursor checkpoints and the deduplicated works. Requests are spaced by one second by
default, with bounded retries for HTTP 429 and transient errors and `Retry-After` handling. A page is
saved before its checkpoint advances, so an interruption can repeat a page without duplicating records.
A resumed run is not a point-in-time snapshot: finish it promptly and record the acquisition window.

## Offline steps

`screen` is a keyword screen and does not count actual use. `sample` draws a stratified random sample,
negatives included, and refuses incomplete frames. `template` writes blank records for human review, and
`report` summarizes reviewed records only. Fill the annotation records against `annotation.schema.json`. Neither deliverable used these four steps; the tests cover them.

```sh
python -m unittest discover -s analysis/literature_study/tests -v
```

OpenAlex documentation used: [searching](https://help.openalex.org/api/searching/),
[paging](https://help.openalex.org/api/paging/),
[authentication](https://help.openalex.org/api/authentication/),
[works attributes](https://help.openalex.org/data/works/attributes/). Read on 21 October 2026; check
again before a new harvest.
