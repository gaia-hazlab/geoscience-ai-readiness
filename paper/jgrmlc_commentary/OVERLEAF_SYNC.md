# Keeping Overleaf and GitHub in step

Overleaf gives every project its own git remote (`https://git.overleaf.com/<project id>`). The
script `scripts/overleaf_sync.sh` pushes and pulls this folder, `paper/jgrmlc_commentary/`, to and
from that remote with `git subtree`, so co-authors edit on Overleaf while GitHub keeps the history.
No second GitHub repository is needed. Overleaf's Git integration needs a paid or institutional
Overleaf plan and an Overleaf git authentication token (Account settings, Git integration).

Everything in this folder is public once pushed to GitHub, because this repository is public.
That includes whatever colleagues write on Overleaf, after the next `pull` and `git push`.
Keep reviewer replies, embargoed numbers and private comments out of the Overleaf project, or
do not push those commits to GitHub until they can be public.

## One-time setup

1. Create a new, blank Overleaf project. Copy its id from the URL (`overleaf.com/project/<id>`).
2. Add the remote and tell git which user name to send:

   ```sh
   git remote add overleaf https://git.overleaf.com/<id>
   git config credential.https://git.overleaf.com.username git
   ```

   Git asks for a password the first time: paste the Overleaf git token. On macOS,
   `git config --global credential.helper osxkeychain` stores it in the Keychain so you are not
   asked again. Never put the token in the remote URL, where it is saved in plain text.
3. Add AGU's class file. `manuscript.tex` uses `agujournal2019.cls`, which is not in this
   repository. Put `agujournal2019.cls` (from AGU's LaTeX template) in this folder and commit it.
4. Send the folder: `scripts/overleaf_sync.sh init`. The script refuses if the Overleaf project
   already has commits; Overleaf's blank project usually has none. If it does, either run
   `scripts/overleaf_sync.sh pull` first, or overwrite it with
   `OVERLEAF_FORCE_INIT=yes scripts/overleaf_sync.sh init`.
5. In Overleaf, open Menu and set the main document to `manuscript.tex`.

The script asks the remote for its default branch (`master` on older projects, possibly `main`
on newer ones). Set `OVERLEAF_BRANCH` to override.

## Day to day

```sh
scripts/overleaf_sync.sh pull   # bring Overleaf edits into GitHub (needs a clean working tree)
# ... edit, rebuild figures, commit ...
scripts/overleaf_sync.sh push   # send committed changes in this folder to Overleaf
```

Pull before every push. `push` sends commits only; uncommitted edits stay local. If both sides
changed the same lines, `pull` stops with a merge conflict in this folder: resolve it like any
git conflict and commit. Overleaf records every edit as its own commit, so `pull` squashes
them into one commit on GitHub.

## Which file is the master copy

Once colleagues edit on Overleaf, `manuscript.tex` is the master. Do not run `build.sh` again:
it regenerates `manuscript.tex` from `manuscript.md` and would overwrite their edits. Figures stay
under GitHub's control: rebuild them with `pixi run -e report commentary-figures`, commit, then
push; Overleaf picks up the new PDFs from `figures/out/`.

## What stays out of Zenodo

`.gitattributes` marks the manuscript text (`manuscript.md`, `manuscript.tex`, `references.bib`,
`agu-template.tex`, `build.sh` and any AGU class or style files) as `export-ignore`. These files
are not in the GitHub source archive that Zenodo deposits for each release, nor in
`scripts/build_release.py` packages or `SHA256SUMS.txt`. The figure code, the figure data and the
grading records in `figures/` are in the release, so the figures can be rebuilt and checked.
The whole folder is still visible in the public GitHub repository.
