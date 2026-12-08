# Keeping Overleaf and GitHub in step

`scripts/overleaf_sync.py` syncs this folder, `paper/jgrmlc_commentary/`, with an Overleaf
project through Overleaf's own git remote. No second GitHub repository is needed. Overleaf's Git
integration needs a paid or institutional plan and an Overleaf git token (Account settings,
Git integration; the token starts with `olp_`).

The same script, generalized to any folder, ships in the `gaia-overleaf-bridge` Claude Code plugin
(gaia-hazlab/gaia-skills), which `.claude/settings.json` installs for this repository with an
`overleaf-publisher` agent and compile and bibliography checks. This copy stays as the one the
commands below use.

Everything in this folder is public once pushed to GitHub, including what colleagues write on
Overleaf. Keep reviewer replies and private comments out of the Overleaf project.

## Setup, once

```sh
git remote add overleaf https://git.overleaf.com/<project id>
git config credential.https://git.overleaf.com.username git
git config --global credential.helper osxkeychain
python3 scripts/overleaf_sync.py check      # asks for the password once: paste the olp_ token
python3 scripts/overleaf_sync.py sync       # sends this folder; replaces the blank project's main.tex
```

Then on Overleaf: upload `agujournal2019.cls` (from AGU's template), set Menu, Main document to
`manuscript.tex`, and run `sync` again to bring the class file into the repository.

## Day to day

Commit your changes, then `python3 scripts/overleaf_sync.py sync`. It merges both sides:
colleagues' Overleaf edits arrive here as a commit, and your committed changes go to Overleaf.
If the same lines changed on both sides, it stops and changes nothing; undo one of the two edits,
commit, and sync again.

How it works: a private clone of the Overleaf project lives in `.git/overleaf/`. Git merges
your committed files and Overleaf's edits since the last sync (three-way), copies the result
here, and pushes it to Overleaf as an ordinary push. Overleaf refuses force pushes, and
`git subtree` cannot merge Overleaf's history safely, which is why the earlier script was dropped.

Once colleagues edit on Overleaf, `manuscript.tex` is the master copy. Do not run `build.sh`
again: it regenerates `manuscript.tex` from `manuscript.md` and would overwrite their edits.
Figures stay under GitHub's control: `pixi run -e report commentary-figures`, commit, sync.

## What stays out of Zenodo

`.gitattributes` marks the manuscript text (`manuscript.md`, `manuscript.tex`, `references.bib`,
`agu-template.tex`, `build.sh`, AGU class and style files) as `export-ignore`: they are not in the
GitHub source archive Zenodo deposits, nor in `scripts/build_release.py` packages or
`SHA256SUMS.txt`. Figure code, figure data and grading records in `figures/` are in the release.
