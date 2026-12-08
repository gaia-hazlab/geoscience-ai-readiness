# Lessons from taking a JGR: Machine Learning and Computation Commentary from GitHub to Overleaf

Each entry: what happened, why, and what the plugin now does. Source: the geoscience-ai-readiness
repository, December 2026 (branch claude/jgrmlc-commentary-2026-12-07). "Verified" means the
behavior was reproduced in a scratch repository or by compiling, not only read.

## Sync

| What happened | Cause | What to do (and what the scripts do) |
|---|---|---|
| `fatal: Authentication failed` | Overleaf git needs user name `git` and a git token (`olp_...`), not the account password; the token must come from the account that owns the project, and that account needs Git integration (paid or institutional plan). | Make a new token with the copy button; check Menu, Sync, Git on the project. The scripts never touch the token. |
| `! [remote rejected] ... (forced push prohibited)` | Overleaf refuses force pushes and non-fast-forward pushes. A first push that replaces the blank project's history is a force push. | Push on top of Overleaf's history. `overleaf_sync.py` always pushes a fast-forward. Verified. |
| `git subtree pull --squash` replaced the whole paper folder with Overleaf's `main.tex` | Subtree treats the Overleaf history as the folder's content; the paper's history and Overleaf's are unrelated. | Do not use git subtree with Overleaf. Verified in a scratch repository. |
| `git subtree pull` without squash: `refusing to merge unrelated histories` | Same cause. | Same. |
| `git subtree push --rejoin` with a dirty tree: `working tree has modifications. Cannot add` after part of the work was done | `--rejoin` makes a merge commit. | The sync script refuses a dirty folder before doing anything. |
| Failed `init` left a stray "Split ..." merge commit on the local branch | `subtree split --rejoin` runs before the push that then fails. | Remove it before pushing to GitHub (it was local only). |
| Independent review of the first Python version reproduced 6 ways to lose edits | Sync point stored in a file, not derived from history: a branch switch, a reset, a second computer, a fresh clone, a branch without the folder, or a rejected push made old files look like new local edits; `.gitignore` matches made Overleaf files vanish; a case-only rename blocked later syncs. | The sync point is the newest Overleaf commit whose files equal the folder at an ancestor of HEAD. Overleaf files are force-added; removals are staged explicitly; the push happens before the local commit; a folder missing on the branch is refused. 24 scenarios in `tests/sync_scenarios.sh`. |
| Blank project already held an uploaded class file | People upload the journal class before the first sync. | First sync keeps Overleaf-only files, drops the untouched starter `main.tex`, refuses when a file differs on both sides. Rehearsed on copies of the real repository and project before running. |
| The private clone did not see the credential user name set in the main repository | `git config` in one repository does not apply in another. | The script passes the repository's `credential.*` settings to every clone, fetch and push. |

## Compile

| What happened | Cause | Fix |
|---|---|---|
| `LaTeX Error: File 'trackchanges.sty' not found` on Overleaf | AGU's template zip ships `trackchanges.sty`; TeX Live does not have it. The manuscript loaded it without using it. | Delete the `\usepackage` line (or upload the file if `\added`, `\deleted`, `\replaced` are used). `compile_check.py` says which. |
| After that: `Undefined control sequence` at every `\citep`/`\citet`; BibTeX "found no \citation commands" | `agujournal2019.cls` loads `apacite`, not natbib; pandoc `--natbib` writes natbib commands. | `\PassOptionsToPackage{natbibapa}{apacite}` on the line before `\documentclass`, in the `.tex` and in the pandoc template. |
| Local compile used a stub class and passed while Overleaf failed | The stub did not load apacite. | Compile with the journal's real class before trusting a local pass. |
| A test copy made with `git archive` lacked the manuscript | `.gitattributes` export-ignore (used to keep the paper out of the Zenodo release) also applies to `git archive`. | Copy tracked files with `git ls-files`, not `git archive`, when testing. |

## Bibliography

| What happened | Fix |
|---|---|
| Hand-written entries had wrong or missing fields | Fetch every DOI and arXiv record from its registry (doi.org content negotiation), check title, authors, venue, year against the registry, then against the claim in the text. 32 entries done this way compiled with 0 BibTeX warnings. |
| Crossref BibTeX arrives on one line, with `month=Sept` (invalid), a `dx.doi.org` url, raw Unicode | `fetch_bibtex.py` parses fields, writes `month = sep`, a `https://doi.org/` url, LaTeX accents (`{\c{c}}`, `{\"u}`), `--` page ranges. |
| arXiv `eprint` without a version resolves to the newest version | Pin the version that was read (`eprint = {2306.08754v4}`) when the content changed between versions. |
| News pages: registry-style corporate author where the page has a byline | Read the page; use the byline. |
| A cited dataset's DOI resolved to a different host than the text said | Report what the DOI resolves to; correct the text, not the entry. |

## Figures

| What happened | Fix |
|---|---|
| Criterion names printed at 6 pt on a 6.5 in column; large empty areas | Draw at the printed width; smallest text 10 pt, labels 13 to 14 pt; enlarge markers to fill cells; rotate column names that are wider than a column. |
| Every font increase created new label collisions | Keep label positions in the data table (`label_pos`), add positions when needed (for example past the end of a range bar), render and look after each change. |
| A legend band above the plot wasted a tenth of the height | Put the legend in empty plot area for the journal version. |
| Slide and journal versions share code; fixing one broke the other | Render and inspect both after every change. |

## Release hygiene (when the repository is also archived, e.g. on Zenodo)

- Mark manuscript text `export-ignore` in `.gitattributes` if the paper must stay out of the
  archive; make the packaging and checksum scripts honor the same attribute.
- Never put proposal text or other private material in the synced folder or in committed data.
