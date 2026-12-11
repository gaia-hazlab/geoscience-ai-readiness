#!/usr/bin/env python3
"""Build docs/rubric/index.html: the readiness rubric, how it is encoded, every coded element with its quote and source,
and a widget to reweight the rubric items and see how the scores move.

Usage: python analysis/scripts/build_rubric_page.py
Reads (committed): analysis/instrument/rubric_elements.csv and paper/jgrmlc_commentary/figures/data/rubric_elements/
{element_codes,sources,dataset_scores}.csv. Writes one self-contained HTML file (no external scripts or fonts); the
scores are recomputed in the browser from the element codes with the same rule as ingest.py.
"""
import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
OUT = ROOT / "docs/rubric/index.html"

NAMES = {"A1": "Provenance and permission", "A2": "Homogenization and physical comparability", "A3": "Quality and gaps",
         "A4": "Structure and metadata", "B1": "Diversity and independence", "B2": "Distribution", "B3": "Noise",
         "B4": "Augmentation", "B5": "Labels or learning structure", "B6": "Dimensionality", "B7": "Partitioning"}


def rows(p):
    return list(csv.DictReader(open(p)))


def main():
    elements = rows(ROOT / "analysis/instrument/rubric_elements.csv")
    codes = rows(D / "element_codes.csv")
    sources = rows(D / "sources.csv")
    scores = rows(D / "dataset_scores.csv")
    url = {(s["id"], s["source_id"]): s["url"] for s in sources}
    data = {
        "names": NAMES,
        "elements": [{k: e[k] for k in ("element_id", "criterion", "element", "applies_when")} for e in elements],
        "datasets": [{k: s[k] for k in ("id", "dataset", "figure", "curated")} for s in scores],
        "codes": [[c["id"], c["element_id"], c["code"], c["quote"], c["source_id"], url.get((c["id"], c["source_id"]), ""),
                   c["location"], c["note"]] for c in codes],
    }
    element_rows = "\n".join(
        f"<tr><td>{e['element_id']}</td><td>{html.escape(e['element'])}</td><td>{html.escape(e['applies_when'])}</td></tr>"
        for e in elements)
    page = TEMPLATE.replace("__DATA__", json.dumps(data, separators=(",", ":")).replace("</", "<\\/")) \
                   .replace("__ELEMENT_ROWS__", element_rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(scores)} datasets, {len(codes)} element codes")


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>A readiness rubric for geoscience data</title>
<style>
:root { --ink:#1f3a3d; --muted:#586663; --teal:#00809A; --ochre:#BB542F; --grid:#e4e6e4; --band:#f6f7f6; }
body { font-family: system-ui, -apple-system, "Segoe UI", sans-serif; color: var(--ink); max-width: 1080px; margin: 2rem auto; padding: 0 1rem; line-height: 1.5; }
h1 { font-family: Georgia, serif; font-weight: 500; font-size: 2rem; margin-bottom: .2rem; }
h2 { font-size: 1.25rem; margin-top: 2.2rem; border-bottom: 1px solid var(--grid); padding-bottom: .3rem; }
table { border-collapse: collapse; width: 100%; font-size: .92rem; }
th, td { text-align: left; padding: .35rem .5rem; border-bottom: 1px solid var(--grid); vertical-align: top; }
th { color: var(--muted); font-weight: 600; }
td.num { text-align: right; font-variant-numeric: tabular-nums; }
.a { color: var(--teal); font-weight: 600; } .b { color: var(--ochre); font-weight: 600; }
.sliders { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: .4rem 1.2rem; margin: .8rem 0; }
.sliders label { display: flex; justify-content: space-between; gap: .5rem; font-size: .9rem; }
.sliders input { width: 100%; }
.bar { display: inline-block; height: .7rem; border-radius: 2px; vertical-align: middle; }
button { font: inherit; padding: .25rem .7rem; border: 1px solid var(--grid); background: #fff; border-radius: 4px; cursor: pointer; }
details { margin: .2rem 0; } summary { cursor: pointer; }
.c1 { color: var(--ink); } .c0 { color: #a33; } .cna, .cu { color: var(--muted); }
.small { font-size: .85rem; color: var(--muted); }
</style>
</head>
<body>
<h1>A readiness rubric for geoscience data</h1>
<p class="small">Companion to Denolle et al., <i>JGR: Machine Learning and Computation</i> Commentary (in preparation).
Data, code and agent records: <a href="https://github.com/gaia-hazlab/geoscience-ai-readiness">github.com/gaia-hazlab/geoscience-ai-readiness</a>. CC BY 4.0.</p>

<p>The rubric asks two questions of a dataset. Is it ready for analysis (criteria A1 to A4)? Is it ready for training a
model for the use its authors state (criteria B1 to B7)? Each criterion is split into the elements its wording names,
72 in all, and each element is coded from the dataset's public documentation.</p>

<h2>How an element is coded</h2>
<table>
<tr><th>Code</th><th>Meaning</th><th>What is recorded</th></tr>
<tr><td>1</td><td>Stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters</td><td>verbatim quote, source, location</td></tr>
<tr><td>0</td><td>Not found, or mentioned only in general terms</td><td>where the coder looked</td></tr>
<tr><td>N/A</td><td>Does not apply to the stated use</td><td>the reason</td></tr>
<tr><td>U</td><td>The place where it would be documented could not be reached</td><td>the place</td></tr>
</table>
<p>A criterion's score is the share of its applicable elements coded 1 (N/A and U left out). A is the mean over A1 to
A4, B the mean over B1 to B7, and AI readiness the average of A and B. By default every criterion weighs the same;
the sliders below let you choose other weights.</p>

<h2>Scores, with your weights</h2>
<div class="sliders" id="sliders"></div>
<label>Weight of A against B: <input type="range" id="ab" min="0" max="100" value="50"> <span id="abv">50 / 50</span></label>
<button id="reset">Equal weights</button>
<table id="scores"><thead><tr><th>Dataset</th><th>Set</th><th class="num">A</th><th class="num">B</th><th class="num">AI readiness</th><th></th></tr></thead><tbody></tbody></table>
<p class="small">Set: observational datasets of Commentary Figure 1, curated simulation benchmarks, and uncurated simulation releases.</p>

<h2>Every coded element, with its evidence</h2>
<p>Open a dataset to read each element's code, the quote it rests on and where the quote is.</p>
<div id="evidence"></div>

<h2>The 72 elements</h2>
<table><tr><th>Element</th><th>What it asks for</th><th>Applies when</th></tr>
__ELEMENT_ROWS__
</table>

<script>
const DATA = __DATA__;
const CRITS = Object.keys(DATA.names);
const w = Object.fromEntries(CRITS.map(c => [c, 1]));
const byDs = {};
for (const [id, el, code] of DATA.codes) { (byDs[id] ??= {}); const c = el.split('.')[0]; (byDs[id][c] ??= []).push(code); }
const pct = cs => { const n1 = cs.filter(c => c === '1').length, n0 = cs.filter(c => c === '0').length; return n1 + n0 ? 100 * n1 / (n1 + n0) : null; };
function wmean(id, group) {
  let s = 0, ws = 0;
  for (const c of CRITS.filter(c => c[0] === group)) { const p = pct(byDs[id][c] || []); if (p !== null && w[c] > 0) { s += w[c] * p; ws += w[c]; } }
  return ws ? s / ws : null;
}
const setOf = d => d.figure === '1' ? 'observations' : (d.curated === 'yes' ? 'curated simulations' : 'uncurated simulations');
function render() {
  const ab = +document.getElementById('ab').value / 100;
  document.getElementById('abv').textContent = `${Math.round(ab * 100)} / ${Math.round((1 - ab) * 100)}`;
  const rows = DATA.datasets.map(d => { const a = wmean(d.id, 'A'), b = wmean(d.id, 'B');
    return { d, a, b, r: a === null || b === null ? null : ab * a + (1 - ab) * b }; }).sort((x, y) => (y.r ?? -1) - (x.r ?? -1));
  const f = v => v === null ? '' : v.toFixed(0) + '%';
  document.querySelector('#scores tbody').innerHTML = rows.map(({ d, a, b, r }) =>
    `<tr><td>${d.dataset}</td><td class="small">${setOf(d)}</td><td class="num a">${f(a)}</td><td class="num b">${f(b)}</td><td class="num"><b>${f(r)}</b></td>` +
    `<td><span class="bar" style="width:${(r ?? 0) * 1.6}px;background:${d.figure === '1' ? 'var(--ochre)' : '#6A4CE2'}"></span></td></tr>`).join('');
}
document.getElementById('sliders').innerHTML = CRITS.map(c =>
  `<label><span class="${c[0] === 'A' ? 'a' : 'b'}">${c}</span> ${DATA.names[c]} <input type="range" min="0" max="3" step="0.5" value="1" data-c="${c}"></label>`).join('');
document.querySelectorAll('#sliders input').forEach(i => i.addEventListener('input', e => { w[e.target.dataset.c] = +e.target.value; render(); }));
document.getElementById('ab').addEventListener('input', render);
document.getElementById('reset').addEventListener('click', () => { document.querySelectorAll('#sliders input').forEach(i => { i.value = 1; w[i.dataset.c] = 1; }); document.getElementById('ab').value = 50; render(); });
const esc = s => String(s ?? '').replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
const elName = Object.fromEntries(DATA.elements.map(e => [e.element_id, e.element]));
document.getElementById('evidence').innerHTML = DATA.datasets.map(d => {
  const rows = DATA.codes.filter(c => c[0] === d.id).map(([, el, code, quote, sid, url, loc, note]) =>
    `<tr><td>${el}</td><td>${esc(elName[el])}</td><td class="c${code === '1' ? '1' : code === '0' ? '0' : code === 'U' ? 'u' : 'na'}">${code}</td>` +
    `<td>${quote ? '“' + esc(quote) + '”' : ''} <span class="small">${esc(note)}</span></td>` +
    `<td class="small">${url ? `<a href="${esc(url)}">${esc(sid)}</a>` : esc(sid)} ${esc(loc)}</td></tr>`).join('');
  return `<details><summary>${esc(d.dataset)}</summary><table><tr><th>Element</th><th></th><th>Code</th><th>Evidence</th><th>Source</th></tr>${rows}</table></details>`;
}).join('');
render();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
