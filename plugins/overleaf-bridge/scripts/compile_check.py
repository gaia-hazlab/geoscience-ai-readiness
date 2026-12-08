#!/usr/bin/env python3
"""Compile a LaTeX paper folder in a scratch copy and explain what will break on Overleaf.

    compile_check.py <folder> [--main manuscript.tex] [--json] [--keep]

Runs pdflatex, bibtex, pdflatex, pdflatex on a copy of the folder (the folder itself is never
written), then reads the .log and .blg files and reports, with a suggested fix for each:
missing class or style files (and whether TeX Live has them, which is what Overleaf runs),
undefined citations and references, BibTeX errors and warnings, and known traps such as a class
that loads apacite while the text uses natbib's \\citep/\\citet. Exit code 0 when the PDF was
written with no errors and no undefined citations, 1 otherwise, 2 when no TeX engine is found.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Files that journals ship inside their template zip, not in TeX Live; Overleaf will not have them
# unless they are uploaded. Value: commands that show the package is actually used.
TEMPLATE_ONLY = {
    "trackchanges.sty": [r"\added", r"\deleted", r"\replaced", r"\note", r"\annote"],
}


def run(cmd, cwd, timeout=180):
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                              stdin=subprocess.DEVNULL, errors="replace")
    except subprocess.TimeoutExpired:
        return None


def find_main(folder, main):
    if main:
        p = folder / main
        if not p.is_file():
            sys.exit(f"{main} not found in {folder}")
        return p.name
    cands = [p for p in sorted(folder.glob("*.tex"))
             if re.search(r"^\s*\\documentclass", p.read_text(errors="ignore"), re.M)
             and "\\begin{document}" in p.read_text(errors="ignore")]
    for pref in ("main.tex", "manuscript.tex", "paper.tex"):
        for p in cands:
            if p.name == pref:
                return p.name
    if len(cands) == 1:
        return cands[0].name
    sys.exit("Cannot tell which .tex is the main document" + (f" among {[p.name for p in cands]}" if cands else "")
             + "; pass --main.")


def kpse(name):
    if not shutil.which("kpsewhich"):
        return None
    r = run(["kpsewhich", name], ".")
    return (r.stdout.strip() or None) if r else None


def diagnose(work, main, src_text):
    stem = Path(main).stem
    log = (work / f"{stem}.log").read_text(errors="replace") if (work / f"{stem}.log").exists() else ""
    blg = (work / f"{stem}.blg").read_text(errors="replace") if (work / f"{stem}.blg").exists() else ""
    issues = []

    def add(kind, detail, fix):
        if not any(i["kind"] == kind and i["detail"] == detail for i in issues):
            issues.append({"kind": kind, "detail": detail, "fix": fix})

    for name in re.findall(r"File `([^']+)' not found", log):
        in_tex = kpse(name)
        if name.endswith(".cls"):
            add("missing class", name, f"Put {name} (from the journal's LaTeX template) in the folder; on Overleaf, upload it."
                if not in_tex else f"{name} is in local TeX but was not found; check the \\documentclass name.")
        elif name in TEMPLATE_ONLY:
            used = [c for c in TEMPLATE_ONLY[name] if c + "{" in src_text]
            add("missing package", name,
                (f"{name} ships only inside the journal template, not in TeX Live. " +
                 (f"The text uses {', '.join(used)}: upload {name} with the paper."
                  if used else f"Nothing in the text uses it: delete \\usepackage{{{Path(name).stem}}}.")))
        else:
            add("missing package", name, f"{name} is not in TeX Live here" + ("" if in_tex is None else " (kpsewhich found it: check the name)")
                + ". Upload it with the paper, or remove the \\usepackage line if unused.")

    undefined_cs = re.findall(r"! Undefined control sequence\.\s*\nl\.\d+ .*?(\\[A-Za-z@]+)\s*\n", log)
    loads_apacite = ("apacite" in log) or ("apacite" in src_text)
    for cs in sorted(set(undefined_cs)):
        if cs in (r"\citep", r"\citet", r"\citealp", r"\citeauthor") and loads_apacite:
            add("citation commands", cs,
                "The class loads apacite, which does not define natbib's \\citep/\\citet. Add "
                "\\PassOptionsToPackage{natbibapa}{apacite} on the line before \\documentclass.")
        else:
            add("undefined command", cs, f"{cs} is not defined: load the package that provides it or fix the spelling.")

    cites = sorted(set(re.findall(r"Citation `([^']+)' (?:on page \d+ )?undefined", log)))
    if cites:
        add("undefined citations", ", ".join(cites),
            "These keys are not in the .bib file (or BibTeX did not run): add them, or fix the key spelling.")
    refs = sorted(set(re.findall(r"Reference `([^']+)' on page \d+ undefined", log)))
    if refs:
        add("undefined references", ", ".join(refs), "Add the missing \\label or fix the \\ref name.")
    if "I found no \\citation commands" in blg:
        add("bibtex", "no \\citation commands",
            "BibTeX saw no citations: the citation commands failed in LaTeX (see the issues above) or the text cites nothing.")
    m = re.search(r"I couldn't open style file (\S+)", blg)
    if m:
        add("bibtex", m.group(1), f"Bibliography style {m.group(1)} is missing: upload the .bst or pick a style TeX Live has.")
    for w in re.findall(r"^Warning--(.*)$", blg, re.M):
        add("bibtex warning", w.strip(), "Fix the .bib entry named in the warning.")
    for e in re.findall(r"^! (?!Undefined control sequence)(.*)$", log, re.M):
        if "Emergency stop" in e or "==> Fatal error" in e or re.search(r"File `[^']+' not found", e):
            continue
        add("latex error", e.strip(), "See the line reported in the log.")
    pages = re.search(r"Output written on \S+ \((\d+) pages?", log)
    return issues, (int(pages.group(1)) if pages else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--main", help="main .tex file name (default: detected)")
    ap.add_argument("--json", action="store_true", help="machine-readable report")
    ap.add_argument("--keep", action="store_true", help="keep the scratch build folder and print its path")
    a = ap.parse_args()
    folder = Path(a.folder).resolve()
    if not folder.is_dir():
        sys.exit(f"{folder} is not a folder")
    if not shutil.which("pdflatex"):
        print("pdflatex not found: install TeX Live (or MacTeX) to check compilation locally.", file=sys.stderr)
        return 2
    main_tex = find_main(folder, a.main)
    tmp = Path(tempfile.mkdtemp(prefix="compile_check_"))
    work = tmp / "paper"
    shutil.copytree(folder, work, ignore=shutil.ignore_patterns(".git", "*.aux", "*.bbl", "*.blg", "*.log", "*.out"))
    stem = Path(main_tex).stem
    src_text = "\n".join(p.read_text(errors="ignore") for p in work.rglob("*.tex"))
    steps = [["pdflatex", "-interaction=nonstopmode", "-file-line-error", main_tex]]
    if re.search(r"\\bibliography\{", src_text):
        steps.append(["bibtex", stem])
    steps += [["pdflatex", "-interaction=nonstopmode", main_tex]] * 2
    timed_out = False
    for cmd in steps:
        if run(cmd, work) is None:
            timed_out = True
            break
    issues, pages = diagnose(work, main_tex, src_text)
    if timed_out:
        issues.append({"kind": "timeout", "detail": " ".join(steps[0]), "fix": "LaTeX did not finish in 180 s; look for a loop or a prompt."})
    ok = pages > 0 and not any(i["kind"] in ("missing class", "missing package", "citation commands", "undefined command",
                                             "undefined citations", "latex error", "timeout") for i in issues)
    report = {"folder": str(folder), "main": main_tex, "pdf_pages": pages, "ok": ok, "issues": issues}
    if a.keep:
        report["build_dir"] = str(work)
    else:
        shutil.rmtree(tmp, ignore_errors=True)
    if a.json:
        print(json.dumps(report, indent=1))
    else:
        print(f"{main_tex}: {'compiles' if ok else 'does not compile cleanly'}" + (f", {pages} pages" if pages else ", no PDF"))
        for i in issues:
            print(f"- {i['kind']}: {i['detail']}\n  fix: {i['fix']}")
        if a.keep:
            print(f"build folder: {work}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
