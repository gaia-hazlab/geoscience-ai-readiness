#!/usr/bin/env bash
# Sync paper/jgrmlc_commentary/ with an Overleaf project through Overleaf's own git remote,
# using git subtree. No second GitHub repository is involved.
#
# One-time setup (see OVERLEAF_SYNC.md):
#   git remote add overleaf https://git.overleaf.com/<OVERLEAF_PROJECT_ID>
#   git config credential.https://git.overleaf.com.username git   # password = your Overleaf git token
#
# Usage, from anywhere in the repository:
#   paper/jgrmlc_commentary/overleaf_sync.sh pull    # bring colleagues' Overleaf edits into this folder
#   paper/jgrmlc_commentary/overleaf_sync.sh push    # send this folder's commits to Overleaf
#   paper/jgrmlc_commentary/overleaf_sync.sh init    # first push into a new, empty Overleaf project
# Always pull before you push. Commit local changes first; subtree refuses a dirty tree.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
PREFIX=paper/jgrmlc_commentary
REMOTE=${OVERLEAF_REMOTE:-overleaf}
BRANCH=${OVERLEAF_BRANCH:-master}          # Overleaf projects use the branch "master"

git remote get-url "$REMOTE" >/dev/null 2>&1 || {
  echo "No git remote named '$REMOTE'. Add it: git remote add $REMOTE https://git.overleaf.com/<project id>" >&2; exit 1; }
git diff --quiet && git diff --cached --quiet || { echo "Commit or stash local changes first." >&2; exit 1; }

case "${1:-}" in
  pull)
    git subtree pull --prefix="$PREFIX" "$REMOTE" "$BRANCH" --squash -m "Sync $PREFIX from Overleaf"
    ;;
  push)
    git subtree push --prefix="$PREFIX" "$REMOTE" "$BRANCH"
    ;;
  init)
    # The Overleaf project must be new and empty, or hold nothing you want to keep: this overwrites it.
    git push "$REMOTE" "$(git subtree split --prefix="$PREFIX"):refs/heads/$BRANCH" --force
    ;;
  *)
    echo "usage: $0 pull|push|init" >&2; exit 2 ;;
esac
git log -1 --oneline
