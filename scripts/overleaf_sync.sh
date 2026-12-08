#!/usr/bin/env bash
# Sync paper/jgrmlc_commentary/ with an Overleaf project through Overleaf's own git remote,
# using git subtree. No second GitHub repository is involved. This script lives outside the
# synced folder so that it is never copied into the Overleaf project.
#
# One-time setup (see paper/jgrmlc_commentary/OVERLEAF_SYNC.md):
#   git remote add overleaf https://git.overleaf.com/<OVERLEAF_PROJECT_ID>
#   git config credential.https://git.overleaf.com.username git   # password = your Overleaf git token
#
# Usage, from anywhere in the repository:
#   scripts/overleaf_sync.sh pull    # bring colleagues' Overleaf edits into this folder
#   scripts/overleaf_sync.sh push    # send this folder's commits to Overleaf
#   scripts/overleaf_sync.sh init    # first push into a new, empty Overleaf project
# Always pull before you push.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
PREFIX=paper/jgrmlc_commentary
REMOTE=${OVERLEAF_REMOTE:-overleaf}

git remote get-url "$REMOTE" >/dev/null 2>&1 || {
  echo "No git remote named '$REMOTE'. Add it: git remote add $REMOTE https://git.overleaf.com/<project id>" >&2; exit 1; }

# Overleaf's default branch has been "master"; newer projects may use "main". Ask the remote.
if [ -n "${OVERLEAF_BRANCH:-}" ]; then
  BRANCH=$OVERLEAF_BRANCH
else
  BRANCH=$(git ls-remote --symref "$REMOTE" HEAD | awk '/^ref:/ {sub("refs/heads/", "", $2); print $2; exit}')
  BRANCH=${BRANCH:-master}
fi

case "${1:-}" in
  pull)
    # subtree pull merges into the working tree, so it needs a clean tree.
    git diff --quiet && git diff --cached --quiet || { echo "Commit or stash local changes first." >&2; exit 1; }
    git subtree pull --prefix="$PREFIX" "$REMOTE" "$BRANCH" --squash -m "Sync $PREFIX from Overleaf"
    ;;
  push)
    # --rejoin records the split so later pushes do not rewrite history Overleaf already has.
    git subtree push --prefix="$PREFIX" "$REMOTE" "$BRANCH" --rejoin
    ;;
  init)
    # Refuse to overwrite a project that already has commits, unless told to.
    if git ls-remote --exit-code --heads "$REMOTE" "$BRANCH" >/dev/null 2>&1 && [ "${OVERLEAF_FORCE_INIT:-}" != "yes" ]; then
      echo "The Overleaf project already has a '$BRANCH' branch. init would overwrite it." >&2
      echo "Use 'pull' to merge it instead, or rerun with OVERLEAF_FORCE_INIT=yes to overwrite." >&2
      exit 1
    fi
    SPLIT=$(git subtree split --prefix="$PREFIX" --rejoin)
    test -n "$SPLIT" || { echo "git subtree split returned nothing; nothing pushed." >&2; exit 1; }
    git push --force "$REMOTE" "$SPLIT:refs/heads/$BRANCH"
    git ls-remote --heads "$REMOTE" "$BRANCH"
    ;;
  *)
    echo "usage: $0 pull|push|init" >&2; exit 2 ;;
esac
git log -1 --oneline
