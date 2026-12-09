#!/usr/bin/env bash
# Convert manuscript.md to manuscript.tex for Overleaf (AGU agujournal2019 class).
# Once colleagues edit on Overleaf, the .tex there is the master copy; do not rebuild over it.
set -euo pipefail
cd "$(dirname "$0")"
pandoc manuscript.md \
  --from markdown \
  --to latex \
  --template agu-template.tex \
  --natbib \
  --wrap=none \
  --output manuscript.tex
test -s manuscript.tex
grep -c '\\section' manuscript.tex | xargs echo "sections:"
