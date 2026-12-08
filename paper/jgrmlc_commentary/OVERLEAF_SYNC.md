# Keeping Overleaf and GitHub in step

Overleaf gives every project its own git remote (`https://git.overleaf.com/<project id>`). This
repository pushes and pulls the `paper/jgrmlc_commentary/` folder to and from that remote with
`git subtree`, so co-authors edit on Overleaf while GitHub keeps the history. No second GitHub
repository is needed. This uses Overleaf's Git integration, which needs a paid or institutional
Overleaf plan and an Overleaf git authentication token (Account settings, Git integration).

## One-time setup

1. Create a new, blank Overleaf project. Copy its id from the URL (`overleaf.com/project/<id>`).
2. Add the remote and tell git to use your token:

   ```sh
   git remote add overleaf https://git.overleaf.com/<id>
   git config credential.https://git.overleaf.com.username git
   ```

   Git asks for a password the first time: paste the Overleaf git token.
3. Add AGU's class file. `manuscript.tex` uses `agujournal2019.cls`, which is not in this
   repository. Put `agujournal2019.cls` (from AGU's LaTeX template) in this folder and commit it.
4. Send the folder: `paper/jgrmlc_commentary/overleaf_sync.sh init`. This overwrites the
   blank project.
5. In Overleaf, open Menu and set the main document to `manuscript.tex`.

## Day to day

```sh
paper/jgrmlc_commentary/overleaf_sync.sh pull   # bring Overleaf edits into GitHub
# ... edit, rebuild figures, commit ...
paper/jgrmlc_commentary/overleaf_sync.sh push   # send commits to Overleaf
```

Pull before every push. Commit first: the script refuses a dirty working tree. If both sides
changed the same lines, `pull` stops with a merge conflict in this folder; resolve it like any
git conflict and commit.

## Which file is the master copy

Once colleagues edit on Overleaf, `manuscript.tex` is the master. Do not run `build.sh` again:
it regenerates `manuscript.tex` from `manuscript.md` and would overwrite their edits. Figures stay
under GitHub's control: rebuild them with `pixi run -e report commentary-figures`, commit, then
push; Overleaf picks up the new PDFs from `figures/out/`.

## What stays out of Zenodo

`.gitattributes` marks `paper/` as `export-ignore`, so the Commentary is not in the GitHub source
archive that Zenodo deposits for each release, nor in `scripts/build_release.py` packages. The
folder is still in the public GitHub repository.
