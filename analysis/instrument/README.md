# Task-conditioned readiness instrument

Unchanged October 23 rubric and builder adapted from Marine Denolle's MLGeo lecture:
https://geo-smart.github.io/mlgeo-book/slides/2026/lec10_ai_ready_data.html

A research review instrument, not a validated psychometric scale or a field-wide
result. Documentation and task adequacy are separate; unknown and not applicable
are explicit. Review the declared dataset version, scientific use, learning
objective, evaluation and deployment. Do not sum a universal score. Self-supervised
pretraining, supervised target quality and pseudo-label self-training differ.
Community maturity is a separate evidence profile.

`rubric_elements.csv` splits criteria A1 to B7 into the 71 elements their wording names (written by hand from the TXT form,
approved by M. Denolle on 11 December 2026 with 72 elements; on 17 December 2026 A1.5, permission for model training, was
folded into A1.4, the license, by `workflows/rubric_elements_2026-12-11/merge_a1_5.py`). It is the element list the Commentary's Figures 1 and 2 are coded on
(`workflows/rubric_elements_2026-12-11/`) and the list `analysis/scripts/build_rubric_page.py` shows. Keep its path: the
committed agent logs cite it.

Run the builder with `pixi run instrument`, or install the root `instrument` extra (`pip install '.[instrument]'`). It writes the dated DOCX
and TXT beside itself, overwriting example files; work on copies when annotating.
The Word form was previously rendered and reviewed. No private completed form is
included. The lecture is acknowledged; third-party works it references retain
their own rights.
