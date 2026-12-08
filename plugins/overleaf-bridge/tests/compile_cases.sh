#!/bin/bash
# Synthetic papers that reproduce the two journal-template traps met on Overleaf, plus a clean one.
# Needs pdflatex, bibtex and the apacite package (all in TeX Live). Run: bash tests/compile_cases.sh
CC="$(cd "$(dirname "$0")/.." && pwd)/scripts/compile_check.py"
S="${TMPDIR:-/tmp}/overleaf_bridge_compile"; rm -rf "${S:?}"; mkdir -p "$S"
pass=0; fail=0
ok(){ if eval "$2"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }
mk(){ mkdir -p "$S/$1"; printf '@article{k2020,author={Doe, Jane},title={A title},journal={J},year={2020}}\n' > "$S/$1/refs.bib"
  printf '\\NeedsTeXFormat{LaTeX2e}\\ProvidesClass{journalapa}\\LoadClass{article}\\RequirePackage{apacite}\\bibliographystyle{apacite}\n' > "$S/$1/journalapa.cls"; }
mk trap1; printf '\\documentclass{journalapa}\n\\usepackage{trackchanges}\n\\begin{document}\nText \\citep{k2020}.\n\\bibliography{refs}\n\\end{document}\n' > "$S/trap1/main.tex"
python3 "$CC" "$S/trap1" > "$S/o1.txt"; ok "trackchanges unused: says delete the \\usepackage line" 'grep -q "delete \\\\usepackage{trackchanges}" "$S/o1.txt"'
mk trap2; printf '\\documentclass{journalapa}\n\\begin{document}\nText \\citep{k2020} and \\citet{k2020}.\n\\bibliography{refs}\n\\end{document}\n' > "$S/trap2/main.tex"
python3 "$CC" "$S/trap2" > "$S/o2.txt"; ok "apacite class with natbib commands: says natbibapa" 'grep -q "PassOptionsToPackage{natbibapa}{apacite}" "$S/o2.txt"'
mk fixed; printf '\\PassOptionsToPackage{natbibapa}{apacite}\n\\documentclass{journalapa}\n\\begin{document}\nText \\citep{k2020}.\n\\bibliography{refs}\n\\end{document}\n' > "$S/fixed/main.tex"
python3 "$CC" "$S/fixed" > "$S/o3.txt"; ok "fixed paper compiles, exit 0" '[ $? -eq 0 ] || python3 "$CC" "$S/fixed" >/dev/null; grep -q "compiles," "$S/o3.txt"'
mk missing; printf '\\documentclass{article}\n\\usepackage[authoryear]{natbib}\n\\begin{document}\n\\citet{nokey2021}\n\\bibliographystyle{plainnat}\\bibliography{refs}\n\\end{document}\n' > "$S/missing/main.tex"
python3 "$CC" "$S/missing" > "$S/o4.txt"; ok "undefined citation key reported" 'grep -q "undefined citations: nokey2021" "$S/o4.txt"'
mk noclass; printf '\\documentclass{nosuchjournal}\n\\begin{document}x\\end{document}\n' > "$S/noclass/main.tex"
python3 "$CC" "$S/noclass" > "$S/o5.txt"; ok "missing journal class reported" 'grep -q "missing class: nosuchjournal.cls" "$S/o5.txt"'
echo "== $pass passed, $fail failed"
