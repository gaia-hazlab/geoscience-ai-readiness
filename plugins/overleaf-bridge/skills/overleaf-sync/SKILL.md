---
name: overleaf-sync
description: Set up or run the two-way sync between one folder of a git repository and an Overleaf project, over Overleaf's own git remote. Use when asked to connect a repository to Overleaf, push a paper to Overleaf, bring co-authors' Overleaf edits back, or when an Overleaf push fails ("forced push prohibited", "Authentication failed", "unrelated histories").
argument-hint: "[configure <project id> <folder> | check | sync]"
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/overleaf_sync.py" *)
---

Script: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/overleaf_sync.py" <command>` from inside the repository.

| Command | Does |
|---|---|
| `configure --project <id or URL> --prefix <folder>` | adds remote `overleaf`, sets git user name `git` for git.overleaf.com, records the folder in git config `overleaf.prefix` |
| `check` | read only: remote, credentials accepted, branch (`master` or `main`), number of files, document class present |
| `sync` | three-way merge of the folder's committed files and Overleaf's edits since the last sync, push to Overleaf (fast-forward), commit the merged files here |
| `sync --replace-overleaf` | first sync only: allow replacing Overleaf files that differ from the folder's |

Steps the person does themselves: create the blank Overleaf project; generate the git token
(Overleaf Account settings, Git integration; starts with `olp_`); type it at git's password prompt
the first time (`check` triggers it); upload the journal class on Overleaf if it is not in the
folder; set Menu, Main document. Never handle the token yourself.

Rules: commit before `sync` (it uses committed files only and refuses a dirty folder). Never use
`git push overleaf`, `git pull overleaf` or `git subtree` on this remote. If `sync` reports a
conflict, nothing was changed on either side: make the two versions of the named lines agree,
commit, sync again. If the push is refused because someone edited Overleaf during the run, run
`sync` again.

Error meanings and fixes: `${CLAUDE_PLUGIN_ROOT}/reference/LESSONS.md`, section "Sync".
Tests: `bash "${CLAUDE_PLUGIN_ROOT}/tests/sync_scenarios.sh"` (24 scenarios against a local
stand-in that refuses force pushes like Overleaf).
