# Check of the Commentary's sentences on two related preprints (14 December 2026)

| | |
|---|---|
| Checked | four draft sentences for Section 1 of the Commentary that place the rubric against Weigel et al. (arXiv 2611.27313v1) and Kuznetsov et al. (arXiv 2611.25209v1) |
| Produced | `results.json` (each agent's verdict per claim, with a verbatim quote and location, and what the paper does say about distribution, noise, labels, partitioning and generalization), `logs_wf_56c07420-001/` (task text, tool calls, tokens, cost per agent) |
| Model | `claude-opus-5-5`, Claude Code Workflow tool, session `b0820dc0`, run `wf_56c07420-001`, 4 agents, about $3 at API list prices |
| What a person checked | nothing yet; the Commentary prose is M. Denolle's |

## Steps

`verify-preprint-framing.js` (args `{sentences, rubric}`, both as given in the task text in `logs_wf_56c07420-001/prompts.jsonl.gz`):
two agents per paper read the whole paper (HTML, and the PDF where the HTML did not render the appendix tables), one
testing each claim literally and one searching the full text for anything on sample distribution, noise, labels,
data partitioning, out-of-domain tests or generalization that would refute the draft.

## What changed in the draft

- "rather than score datasets" (Weigel et al.) was wrong: they intend criterion-by-criterion self-assessment and advise
  only against one aggregate score.
- Uncertainty and a register of known artefacts are in AWARE too, not only in Weigel et al.
- The 8% of 4,041 data papers is Giner-Miguelez et al. (2025), cited by Kuznetsov et al.; it was read in the original
  (PMC11730645: 8.14%, *Scientific Data* and *Data in Brief*, all fields).
- The claim that neither framework has a criterion for partitioning held in both papers; Weigel et al. mention
  pre-split sets once, as a bias source to document (Appendix A, Q-1.2).
