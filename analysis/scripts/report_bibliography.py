"""Render docs/bibliography_2026-12-11/references.bib for section 12 of the technical report.

Imported by build_report.py. Each entry becomes 'Authors (year). Title. Venue. link', followed by where the report or
the rubric coding cited it (entries.csv) and a collapsible BibTeX block. The BibTeX file itself is linked for download.
"""
from __future__ import annotations

import csv
import html
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BIB = ROOT / "docs/bibliography_2026-12-11"
ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "c": "\u0327", "v": "\u030c", "=": "\u0304", "u": "\u0306", ".": "\u0307", "H": "\u030b", "r": "\u030a"}
LETTERS = {r"\ae": "æ", r"\o": "ø", r"\O": "Ø", r"\ss": "ß", r"\aa": "å", r"\AA": "Å", r"\i": "ı", r"\l": "ł", r"\L": "Ł", r"\oe": "œ", r"\&": "&", r"\#": "#", r"\%": "%", r"\_": "_", r"\$": "$"}


MATH = {r"\beta": "β", r"\alpha": "α", r"\equiv": "≡", r"\frac12": "1/2", r"\sim": "~", r"\times": "×", "$": ""}


def detex(s):
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\{?\\(['`^\"])\{?\\i\}?\}?", lambda m: unicodedata.normalize("NFC", "i" + ACCENTS[m.group(1)]), s)
    s = re.sub(r"\\frac\s*\{?(\w)\}?\s*\{?(\w)\}?", r"\1/\2", s)
    for k, v in MATH.items():
        s = s.replace(k + " ", v + " ").replace(k, v)
    s = re.sub(r"\{?\\([`'^\"~=.]|[cvuHr](?=[\s{]))\s*\{?([A-Za-z])\}?\}?", lambda m: unicodedata.normalize("NFC", m.group(2) + ACCENTS[m.group(1)]), s)
    for k, v in LETTERS.items():
        s = re.sub(re.escape(k) + (r"(?![A-Za-z])\s?" if k[1:].isalpha() else ""), v, s)
    s = re.sub(r"\\(emph|textit|textbf|mathrm|text)\{([^}]*)\}", r"\2", s)
    s = re.sub(r"_\{?(\d)\}?", lambda m: "₀₁₂₃₄₅₆₇₈₉"[int(m.group(1))], s)
    s = s.replace("--", "–").replace("{", "").replace("}", "").replace("~", " ")
    return re.sub(r"\s+", " ", s).strip()


def fields(entry):
    out, i = {}, 0
    for m in re.finditer(r"(\w+)\s*=\s*", entry):
        if m.start() < i:
            continue
        j = m.end()
        if j < len(entry) and entry[j] == "{":
            depth, k = 0, j
            while k < len(entry):
                depth += {"{": 1, "}": -1}.get(entry[k], 0)
                if depth == 0:
                    break
                k += 1
            out[m.group(1).lower()] = entry[j + 1:k]
            i = k
        else:
            v = re.match(r"[^,\n}]+", entry[j:])
            out[m.group(1).lower()] = v.group(0).strip() if v else ""
            i = j
    return out


def authors(raw):
    names = [a.strip() for a in re.split(r"\s+and\s+", raw) if a.strip()]
    surname = lambda a: detex(a.split(",")[0] if "," in a else (a if a.startswith("{") else a.split()[-1]))
    s = [surname(a) for a in names]
    if not s:
        return ""
    if len(s) > 3:
        return f"{s[0]} et al."
    return s[0] if len(s) == 1 else ", ".join(s[:-1]) + " and " + s[-1]


def entries():
    text = (BIB / "references.bib").read_text()
    cited = {r["key"]: r for r in csv.DictReader(open(BIB / "entries.csv"))}
    out = []
    for block in re.split(r"\n(?=@)", text):
        m = re.match(r"@(\w+)\{([^,]+),", block.strip())
        if not m:
            continue
        f = fields(block[block.index(",") + 1:])
        out.append({"key": m.group(2), "type": m.group(1).lower(), "f": f, "bib": block.strip(), "row": cited.get(m.group(2), {})})
    return out


def render():
    e = html.escape
    items = entries()
    sort_name = lambda it: unicodedata.normalize("NFKD", authors(it["f"].get("author", "")) or detex(it["f"].get("organization", ""))).lower()
    items.sort(key=lambda it: (sort_name(it), it["f"].get("year", "")))
    p = [f"<h3>Works analyzed ({len(items)}), with BibTeX</h3>",
         "<p>Every paper, preprint, dataset, software release, report and web source that the tables of this report and the rubric coding of "
         "section 7 analyzed, one entry per work. Agents resolved each entry from the DOI registries (Crossref, DataCite), arXiv or the page "
         "itself, and a second agent checked it against the registry record; the method, the candidates and both agents' outputs are in "
         "<code>workflows/report_bibliography_2026-12-11/</code> and <code>docs/bibliography_2026-12-11/</code>. "
         '<a href="../bibliography_2026-12-11/references.bib" download>Download all entries as BibTeX</a>.</p><ol class="refs">']
    for it in items:
        f = it["f"]
        who = authors(f.get("author", "")) or detex(f.get("organization", "")) or "Anonymous"
        year = f.get("year", "") or "n.d."
        venue = detex(f.get("journal") or f.get("booktitle") or f.get("publisher") or f.get("institution") or "")
        doi = f.get("doi", "")
        url = ("https://doi.org/" + doi) if doi else detex(f.get("url") or f.get("howpublished") or "")
        where = it["row"].get("cited_by", "")
        p.append(f"<li>{e(who)} ({e(year)}). {e(detex(f.get('title', '')))}." + (f" <i>{e(venue)}</i>." if venue else "")
                 + (f" <a href=\"{e(url, quote=True)}\">{e(('doi:' + doi) if doi else url.split('://', 1)[-1])}</a>" if url else "")
                 + (f' <span class="meta">Cited by: {e(where)}.</span>' if where else "")
                 + f'<details><summary>BibTeX</summary><pre class="bib">{e(it["bib"])}</pre></details></li>')
    p.append("</ol>")
    return p


AUDIT = ROOT / "docs/ai_ready_audit_2026-12-07"


def render_audit_records():
    """The records of the audit of records labeled AI-ready (docs/ai_ready_audit_2026-12-07/records.csv)."""
    e = html.escape
    path = AUDIT / "records.csv"
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    groups = [("yes", "In scope"), ("no", "Out of scope"), ("unclear", "Scope unclear")]
    n = {k: sum(r["in_scope"] == k for r in rows) for k, _ in groups}
    p = [f"<h3>Records of the audit of AI-ready labels ({len(rows)}; {n['yes']} in scope)</h3>",
         f"<p>Every record in the frame of the 7 December 2026 audit of records labeled AI-ready (DataCite datasets and OpenAlex works whose "
         f"title or description carries the label and a geoscience term), from which the Commentary's audit numbers are computed: "
         f"{n['yes']} records the model screen coded in scope, {n['no']} out of scope and {n['unclear']} unclear. "
         "Citations are the registration agency's own record, taken by DOI content negotiation, or the OpenAlex work record for the "
         "10 works without a DOI. The list gives the in-scope label only; the per-criterion codes stay unpublished until the blind "
         "human validation is done. Method and counts: <code>docs/ai_ready_audit_2026-12-07/README.md</code>. "
         '<a href="../ai_ready_audit_2026-12-07/records.csv" download>Download the list (CSV)</a> · '
         '<a href="../ai_ready_audit_2026-12-07/records.bib" download>Download all entries as BibTeX</a>.</p>']
    for key, name in groups:
        sel = sorted((r for r in rows if r["in_scope"] == key), key=lambda r: unicodedata.normalize("NFKD", r["citation"]).lower())
        p.append(f"<details{' open' if key == 'yes' else ''}><summary>{name}: {len(sel)} records</summary><ol class=\"refs\">")
        for r in sel:
            link = ("https://doi.org/" + r["doi"]) if r["doi"] else r["url"]
            p.append(f"<li>{e(r['citation'])} <span class=\"meta\">{e(r['unit'])}, {e(r['source'])}"
                     + (f", <a href=\"{e(link, quote=True)}\">{e(('doi:' + r['doi']) if r['doi'] else link)}</a>" if link else "")
                     + "</span></li>")
        p.append("</ol></details>")
    return p
