# Prompt: AI evidence and Eos guidelines

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T13:44:23.249Z, finished 2026-10-30T13:56:43.577Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Read the sourcing protocol first and follow it exactly: <scratch>/research/PROTOCOL.md . Do not edit any repository files. Write output to <scratch>/research/ai_evidence.json (same top-level shape: retrieved, method, rows) plus a separate small file eos_guidelines.json (see part B).

Context: Marine Denolle (UW seismologist) is arguing that geoscience is complex along four axes (huge nominal data dimension with modest measured intrinsic dimension; few balance laws but empirical closures; heavy-tailed event sizes whose form is untested; outcomes driven by unobserved factors such as exposure and unmapped faults), and that this makes it suited for AI research while showing where the work remains. She needs SOURCED quantitative evidence of what AI/ML has achieved, and where it has failed, along each axis. Both successes and documented limitations are required; a one-sided list is not acceptable.

PART A. Rows with id prefix "ai-". Extra fields per row:
- "axis": one of "dimensionality", "closures", "tails", "unobserved"
- "evidence_type": "success" or "limitation"
- "task": e.g. "earthquake detection and phase picking", "global medium-range weather forecasting"
- "baseline": what the ML result is compared against (e.g. "ECMWF HRES", "standard STA/LTA catalog", "ETAS"), or null
- "metric": what the value measures (e.g. "factor more earthquakes than the standard catalog", "percent of verification targets where ML beat baseline")

Candidates to verify (do not assume any number; read it):
- dimensionality / representation: Ross et al. 2019 Science (QTM catalog, ~10x more earthquakes in southern California, template matching rather than deep learning, label it so); Mousavi et al. 2020 Nature Communications EQTransformer; Zhu & Beroza 2019 GJI PhaseNet; Lam et al. 2023 Science GraphCast (share of 1380 targets better than HRES); Bi et al. 2023 Nature Pangu-Weather; Price et al. 2025 Nature GenCast; a DAS deep-learning result (e.g. Zhu et al. 2023 PhaseNet-DAS, or van den Ende et al. 2021 self-supervised denoising) with a stated number; Rouet-Leduc et al. 2021 Nature Communications deep learning detecting low-amplitude InSAR deformation.
- closures: Rasp, Pritchard & Gentine 2018 PNAS (neural network subgrid convection); Kochkov et al. 2024 Nature NeuralGCM (hybrid); Rouet-Leduc et al. 2017 GRL lab-quake prediction from acoustic emission (stated R^2 or similar); any learned friction or rheology closure with a number.
- tails (include limitations): Mignan & Broccardo 2019 Nature (one-neuron logistic regression matches deep learning for aftershock patterns); studies showing ML weather models underestimate record-breaking extremes (e.g. Zhang et al. 2025 arXiv or PNAS "numerical models outperform AI weather forecasts of record-breaking extremes", verify exact title/authors); Watson 2022 ERL or similar on ML weather extremes; earthquake magnitude saturation in ML early-warning models if a sourced number exists.
- unobserved (include limitations): building footprint extraction from imagery (Sirko et al. 2021 Google Open Buildings counts; Microsoft global building footprints count); population/exposure mapping with ML; ML-based detection of previously unknown faults or seismicity revealing unmapped structures (e.g. Ross et al. 2019 seismicity lineations); a documented failure of ML under distribution shift in a geoscience setting with a number.

Aim for 18-26 rows, at least 6 limitations. Verify DOIs on Crossref.

PART B. Eos (AGU's magazine, eos.org) Opinion submission guidelines, current as of 2026-10-30: word limit, number of figures/references allowed, required elements (e.g. title length, summary/dek, author bio), whether references are hyperlinked rather than listed, and the submission route. Read the actual Eos author-guidelines page(s) (e.g. eos.org/submit-an-article or eos.org/author-guidelines). Write eos_guidelines.json as {"retrieved": "2026-10-30", "url": ..., "items": [{"item": ..., "value_text": ..., "quote": ..., "checked_in_text": bool}]}. If a limit is not stated, say "not found".

Reply with a short summary: row counts by axis and evidence_type, DOIs not confirmed, and the Eos limits found.
````
