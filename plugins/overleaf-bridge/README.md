# overleaf-bridge

A Claude Code plugin that takes a paper kept in a git repository to a compiling Overleaf project
and keeps the two in step.

| Part | What it is |
|---|---|
| `agents/overleaf-publisher.md` | Agent: folder, compile, bibliography, sync, figures, in that order |
| `skills/overleaf-sync/` | `/overleaf-bridge:overleaf-sync`: configure, check, sync |
| `skills/paper-compile/` | `/overleaf-bridge:paper-compile`: compile check and verified BibTeX |
| `scripts/overleaf_sync.py` | Three-way sync over Overleaf's git remote; never force-pushes; sync point derived from history |
| `scripts/compile_check.py` | Compiles a scratch copy (pdflatex, bibtex), explains each failure with its fix |
| `scripts/fetch_bibtex.py` | BibTeX from doi.org for DOIs and arXiv ids, normalized; `--check` for cited vs present keys |
| `reference/LESSONS.md` | Every failure met so far, its cause and fix |
| `tests/` | `sync_scenarios.sh` (24 scenarios), `compile_cases.sh` (5 cases) |
| `EVAL_PLAN.md` | How the agent is to be evaluated |

Requirements: git 2.25 or later, Python 3.9 or later, TeX Live (for `compile_check.py`), an
Overleaf plan with Git integration. No Python packages beyond the standard library.

## Install

```sh
claude --plugin-dir /path/to/overleaf-bridge          # try it without installing
claude plugin validate /path/to/overleaf-bridge       # check the manifest and files
# or, inside Claude Code:
/plugin marketplace add /path/to/overleaf-bridge
/plugin install overleaf-bridge@overleaf-bridge-marketplace
```

## Use

In a repository whose paper sits in, say, `paper/`:

```sh
python3 scripts/overleaf_sync.py configure --project <overleaf id> --prefix paper
python3 scripts/overleaf_sync.py check     # you type the olp_ token once
git commit ... && python3 scripts/overleaf_sync.py sync
```

or ask Claude: "put paper/ on Overleaf project <id>". The token never passes through Claude.
