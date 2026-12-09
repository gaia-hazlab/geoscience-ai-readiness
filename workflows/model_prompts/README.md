# workflows/model_prompts/

The prompts this repository's code sends to Claude through the API to extract information from publications and dataset
records, written out as sent, with the model and request parameters of each run. Every file except the README files is
written by `analysis/scripts/export_model_prompts.py`, which imports the repository's own prompt builders and writes their
output (nothing is retyped). `export_model_prompts.py --check` (pixi task `prompts-check`, part of `pixi run all` and CI) fails if a committed file differs from what the code renders
or if a prompt hash no longer recomputes to the value recorded by the run.

```sh
PYTHONPATH=analysis python analysis/scripts/export_model_prompts.py          # rewrite the files
PYTHONPATH=analysis python analysis/scripts/export_model_prompts.py --check  # compare only
```

Both run offline in the default environment; neither needs the API client or credentials.

| Folder | What the model extracts | Model | Sent | Records | Used in | Human check |
|---|---|---|---|---|---|---|
| [`das_semantic_screen_2026-10-29/`](das_semantic_screen_2026-10-29/) | AI role, method and measurement families, DAS use, from title and abstract | `claude-opus-5-5` | Message Batches, 29 Oct 2026 (retest 6 Nov 2026, same prompt) | 1,264 of 1,423 works (159 without abstract) | technical report | pending (130-abstract sample) |
| [`ai_ready_audit_2026-12-07/`](ai_ready_audit_2026-12-07/) | scope and criteria A1 to B7 stated by records labeled AI-ready, from title and description or abstract | `claude-opus-5-5` | Message Batches, 7 Dec 2026 | 253 | Commentary section 3.4 | pending (40-record sample) |
| [`metascience_paper_coding/`](metascience_paper_coding/) | inquiry, readiness and advance coding of full papers | `claude-opus-5-5` (code constant) | never sent from this repository | 0 | nothing | not applicable |

The model of the two runs is the `model` field the API returned on every row that was sent (all 1,264 DAS rows with an abstract, all 253 audit rows), not only the requested one; the 159 DAS rows never sent store the requested model. The
request bodies stored in the gitignored run folders were compared on 9 December 2026 with what the current code builds
from the private inputs: all 1,264 + 1,264 + 253 bodies are equal, user text included.

The per-record examples are rendered from a synthetic test fixture and say so: the real abstracts and dataset
descriptions are third-party text and are not in the repository.

Analyses run by Claude Code agents (subagents and Workflow scripts that read web pages and documents) are recorded in
the other folders of [`workflows/`](../README.md), with their prompts as sent.
