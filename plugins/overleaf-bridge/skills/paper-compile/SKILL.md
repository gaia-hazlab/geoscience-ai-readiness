---
name: paper-compile
description: Check that a LaTeX paper folder compiles the way Overleaf will compile it, explain each failure with its fix, and build or verify its bibliography from DOI and arXiv registries. Use before the first push to Overleaf, when Overleaf shows a compile error, when citations print as "?", or when asked for a bibliography with correct references.
argument-hint: "<paper folder>"
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compile_check.py" *), Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/fetch_bibtex.py" *)
---

1. Compile a scratch copy and read the logs:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/compile_check.py" <folder>` (add `--main <file>.tex` if
   several files have `\documentclass`; `--json` for a machine report; `--keep` to inspect the
   build). The folder itself is never written. Exit 0 means a PDF with no errors and no
   undefined citations.
2. Apply the fix printed under each issue. The two journal-template traps it knows:
   - `trackchanges.sty` (and similar) ships only inside a journal's template zip, not in TeX Live:
     delete the `\usepackage` line if nothing uses its commands, otherwise upload the file.
   - A class that loads `apacite` (AGU's `agujournal2019`) does not define natbib's `\citep` and
     `\citet`, which pandoc `--natbib` writes: add `\PassOptionsToPackage{natbibapa}{apacite}` on
     the line before `\documentclass`. If the `.tex` is generated from a pandoc template, fix the
     template too.
3. Bibliography:
   - `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/fetch_bibtex.py" --check <folder>/<refs>.bib` lists
     cited-but-missing and unused keys.
   - `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/fetch_bibtex.py" key=doi:10.xxxx/yyy key2=arXiv:2401.01234 --out <refs>.bib`
     fetches each record from its registry, sets the key, writes accents as LaTeX, normalizes
     month and pages, and prints title, first author and year. Confirm each against the claim it
     supports in the text. Prefer the published version over the preprint when both exist.
   - Write web pages and reports without a DOI by hand from the page (author or organization,
     title, date, URL, access date). Never invent a field.
4. Rerun step 1 until it prints `compiles`, then report pages and any remaining BibTeX warnings.

Details and the full list of failures met so far: `${CLAUDE_PLUGIN_ROOT}/reference/LESSONS.md`.
Tests: `bash "${CLAUDE_PLUGIN_ROOT}/tests/compile_cases.sh"`.
