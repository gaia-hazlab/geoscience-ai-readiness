export const meta = {
  name: 'rubric-elements',
  description: 'Element-level recode of the 30 Commentary datasets on the 72 rubric elements (1 specific / 0 absent or general / N/A / U), every code tied to a verbatim quote in a registered source',
  phases: [{ title: 'Sources' }, { title: 'Code' }, { title: 'Resolve' }, { title: 'Verify' }, { title: 'Quotes' }, { title: 'Calibrate' }],
}
// args: { repo, run_date, scratch, element_ids: [72 ids], datasets: [{id, figure, name, curated, regime, source_url, papers, evidence}] }
// (run_args from build_args.py; the elements and stated uses are read by the agents from the committed CSVs)
// Final encoding of the rubric, approved by M. Denolle on 11 December 2026: element codes are binary, each rubric item
// scores elements coded 1 / applicable elements, and items weigh equally. This script changes no file.
const REPO = args.repo
const INSTRUMENT = `${REPO}/analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`
const ELEMENTS_FILE = `${REPO}/analysis/instrument/rubric_elements.csv`
const IDS = args.element_ids
const CRITS = [...new Set(IDS.map(e => e.split('.')[0]))]
const USES = `${REPO}/paper/jgrmlc_commentary/figures/data/review/rubric_documentation_uses.csv`

const RULES = `You are coding public dataset documentation for a peer-reviewed study of AI readiness in the geosciences. Every code you give will be stored with its quote and source and checked by other agents and by people.
Rubric: ${INSTRUMENT} (criteria A1-A4 analysis readiness, B1-B7 learning and generalization). Its 72 elements are in ${ELEMENTS_FILE} (columns element_id, criterion, element, applies_when): read that file first and code exactly those elements.

Code each element for the dataset and the use its own authors state (given below), with exactly one of:
- "1": stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters. Give a VERBATIM quote (copied, at most 25 words) and its exact location (section, page, table, line, file name or field list) in a registered source.
- "0": not found in any source you checked, OR mentioned only in general terms without the specific value, rule or file ("data were quality controlled"). Set mentioned_only true in the second case. Say where you looked.
- "N/A": the element does not apply to the stated use; give the reason. Fixed cases: B1.5 for observational data; B2.2 when the use has no targets; B4.1-B4.3 when no augmentation is applied or named in the stated use; B5 elements outside the stated learning regime (supervised: B5.1-B5.5; self-supervised: B5.6-B5.8; pseudo-labels: all of B5.1-B5.10); B6.4-B6.5 when no dimensionality reduction is applied or named.
- "U": the place where it would be documented could not be reached or read (paywall, dead link, file too large to inspect); name the place.
Judge documentation only, never quality or adequacy. Never invent a fact, quote, location or URL: a quote must be text that appears in the source. Prefer the dataset's own documentation (paper, data card, README, landing page, repository files, license) over third-party pages; cite a third-party page only if the dataset's authors point to it.
Repository evidence from the 10 December 2026 coding is on a different scale (0/1/2 per criterion): use its facts and sources as leads, never its codes. Do not edit or create any file in the repository. If you must download something, use only ${args.scratch} and never a file over 50 MB; prefer reading landing pages, READMEs, file listings and headers.`

const SOURCE_KINDS = ['paper', 'supplement', 'preprint', 'data_card', 'readme', 'landing_page', 'license', 'repository_file', 'issue_or_discussion', 'documentation_site', 'data_file_or_header', 'other']
const SOURCE = { type: 'object', properties: {
  source_id: { type: 'string', description: 'short id, e.g. P1 for the main paper, R1 for the README; new sources added by a coder start with its lens initial, e.g. a-3' },
  kind: { type: 'string', enum: SOURCE_KINDS },
  citation: { type: 'string', description: 'authors, year, title, venue; or repository and path' },
  url: { type: 'string', description: 'URL or DOI link actually opened' },
  version: { type: 'string', description: 'version, release, commit, file date or last-modified date if shown; else "not shown"' },
  reached: { type: 'string', enum: ['full', 'partial', 'no'] },
  note: { type: 'string', description: 'what was read (sections, pages) or why it could not be reached' } },
  required: ['source_id', 'kind', 'citation', 'url', 'version', 'reached', 'note'] }
const SOURCES = { type: 'object', properties: { sources: { type: 'array', items: SOURCE }, notes: { type: 'string' } }, required: ['sources', 'notes'] }

const ELEMENT = { type: 'object', properties: {
  element_id: { type: 'string', enum: IDS },
  code: { type: 'string', enum: ['1', '0', 'N/A', 'U'] },
  mentioned_only: { type: 'boolean', description: 'true when coded 0 because the element is only mentioned in general terms' },
  quote: { type: 'string', description: 'verbatim, at most 25 words; empty for 0 not mentioned, N/A, U' },
  source_id: { type: 'string', description: 'id of a registered source; empty if none' },
  location: { type: 'string', description: 'section, page, table, line or file where the quote is; for 0, where you looked' },
  note: { type: 'string', description: 'one sentence: what is specific or missing; the reason for N/A or U' } },
  required: ['element_id', 'code', 'mentioned_only', 'quote', 'source_id', 'location', 'note'] }
const CODED = { type: 'object', properties: {
  elements: { type: 'array', minItems: 72, maxItems: 72, items: ELEMENT },
  new_sources: { type: 'array', items: SOURCE, description: 'sources you used that are not in the registry' } },
  required: ['elements', 'new_sources'] }

const LENSES = [
  ['auditor', 'a', 'Documentation auditor: for each element find the exact statement in the documentation that addresses it. Read the main paper and the data card or README in full before coding.'],
  ['reproducer', 'r', 'Reproducer from another team: for each element try to check it yourself from the public record (open the license, the DOI or version, the split files or split rule, the label procedure, the file manifest or headers). Code 1 only if the statement is specific enough that you could check it.'],
  ['literalist', 'l', 'Rubric literalist: check that each code answers exactly what the element asks for, no more; a general mention is 0 with mentioned_only true; N/A only for the fixed cases or a reason tied to the stated use; U rather than a guess.'],
]

function describe(d) {
  const ev = (d.evidence || []).map(e => `${REPO}/${e}`).join('; ')
  return `Dataset: ${d.name} (id ${d.id}; Commentary Figure ${d.figure}${d.curated ? `; curated for machine learning: ${d.curated}` : ''}).` +
    (d.source_url ? ` Landing page: ${d.source_url}.` : '') +
    (d.papers ? ` Publications about it: ${d.papers}.` : '') +
    `\nStated use: the row with id ${d.id} in ${USES} (recorded on 10 December 2026 from the authors' own words; columns use, learning_regime, quote, source). Learning regime: ${d.regime}.` +
    (ev ? `\nRepository evidence (leads only): ${ev}.` : '')
}
const reg = s => JSON.stringify((s && s.sources) || [])

const results = await pipeline(args.datasets,
  d => agent(`${RULES}\n\n${describe(d)}\n\nStep 1, source registry only (do not code elements). List every public source that documents this dataset and that a coder should read: the main paper (and supplement), preprint if the paper is unreachable, data card, README, landing page, license file, documentation site, repository files that define variables, splits or labels, and relevant issues. Open each one and record whether you reached it in full, partly or not, its version or date, and what it covers. Use ids P1, P2 for papers, D1 data card, R1 README, L1 landing page, X1 license, F1.. repository files, I1.. issues, W1.. documentation pages, O1.. other.`,
    { label: `sources:${d.id}`, phase: 'Sources', schema: SOURCES }),
  (src, d) => parallel(LENSES.map(([k, ini, lens]) => () => agent(`${RULES}\n\n${describe(d)}\nSource registry (read these; add any other source you use to new_sources with ids starting "${ini}-"): ${reg(src)}\nYour lens: ${lens}\nReturn exactly 72 elements, one per element id, in order.`,
    { label: `code:${d.id}:${k}`, phase: 'Code', schema: CODED }))).then(codes => ({ sources: src, codes })),
  (r, d) => agent(`${RULES}\n\n${describe(d)}\nSource registry: ${reg(r.sources)}\n\nResolver. Three independent coders coded the 72 elements. For each element take the code at least two coders give, with the quote, source and location of a coder who gave that code (prefer the most specific verbatim quote). If all three differ, open the sources yourself and decide; say so in the note. Start every note with the votes in the order auditor/reproducer/literalist, e.g. "votes 1/1/0;". Return the final source list: the registry plus every coder source that a resolved element cites (keep their ids).\nCoders (auditor, reproducer, literalist):\n${JSON.stringify(r.codes.map(c => c || { elements: [], new_sources: [] }))}`,
    { label: `resolve:${d.id}`, phase: 'Resolve', schema: { type: 'object', properties: { elements: CODED.properties.elements, sources: { type: 'array', items: SOURCE } }, required: ['elements', 'sources'] } })
    .then(res => ({ ...r, resolved: res })),
  (r, d) => {
    const els = (r.resolved && r.resolved.elements) || []
    const split = e => !/^votes (\S+)\/\1\/\1;/.test(e.note || '')
    const targets = els.filter(e => e.code !== '1' || split(e))
    return agent(`${RULES}\n\n${describe(d)}\nSources: ${JSON.stringify((r.resolved && r.resolved.sources) || [])}\n\nSkeptic. Try to refute each code below by checking the sources yourself. A 0 claims the element is absent or only general: search for a specific statement (paper body, supplement, README, data card, repository files, issues). A 1 with split votes claims a specific statement exists: check that it is specific enough for another team to check. An N/A claims the element does not apply to the stated use: test the reason against the fixed cases. A U claims the place could not be reached: try to reach it. Return an element only if you would change its code, with the full new element (verbatim quote, source_id, location, note starting "skeptic:"); add any new source to new_sources with ids starting "s-". Return empty lists if all survive.\nCodes to test:\n${JSON.stringify(targets)}`,
      { label: `verify:${d.id}`, phase: 'Verify', schema: { type: 'object', properties: { elements: { type: 'array', items: ELEMENT }, new_sources: { type: 'array', items: SOURCE } }, required: ['elements', 'new_sources'] } })
      .then(v => ({ ...r, verify: v }))
  },
  (r, d) => {
    const els = ((r.resolved && r.resolved.elements) || []).map(e => ((r.verify && r.verify.elements) || []).find(v => v.element_id === e.element_id) || e)
    const ones = els.filter(e => e.code === '1')
    const sources = [...((r.resolved && r.resolved.sources) || []), ...((r.verify && r.verify.new_sources) || [])]
    return agent(`${RULES}\n\n${describe(d)}\nSources: ${JSON.stringify(sources)}\n\nQuote checker. For every element below (all coded 1), open the cited source at the cited location and check that the quote appears there verbatim and states the element specifically. Return one check per element: "verified" (verbatim at that location), "corrected" (the fact is stated specifically but the quote or location was wrong: give the correct verbatim quote, source_id and location), "absent" (the source is reachable and no specific statement of the element is in it or any other listed source), or "unreachable" (the source could not be opened now). Never accept a paraphrase as verbatim.\nElements:\n${JSON.stringify(ones)}`,
      { label: `quotes:${d.id}`, phase: 'Quotes', schema: { type: 'object', properties: { checks: { type: 'array', items: { type: 'object', properties: {
        element_id: { type: 'string', enum: IDS }, result: { type: 'string', enum: ['verified', 'corrected', 'absent', 'unreachable'] },
        quote: { type: 'string' }, source_id: { type: 'string' }, location: { type: 'string' }, note: { type: 'string' } },
        required: ['element_id', 'result', 'quote', 'source_id', 'location', 'note'] } } }, required: ['checks'] } })
      .then(q => ({ ...r, final_before_calibration: els, sources, quotes: q }))
  },
)

const ok = results.map((r, i) => r ? { id: args.datasets[i].id, name: args.datasets[i].name, figure: args.datasets[i].figure,
  curated: args.datasets[i].curated || '', regime: args.datasets[i].regime, ...r } : null).filter(Boolean)
const missing = args.datasets.filter(d => !ok.find(o => o.id === d.id)).map(d => d.id)
if (missing.length) log(`no result for ${missing.join(', ')}`)

// Codes after the quote check: absent -> 0, unreachable -> U, corrected -> new quote; the calibration judges see these.
function afterQuotes(r) {
  const checks = (r.quotes && r.quotes.checks) || []
  return (r.final_before_calibration || []).map(e => {
    const q = checks.find(c => c.element_id === e.element_id)
    if (!q || q.result === 'verified') return { ...e, quote_check: q ? 'verified' : (e.code === '1' ? 'missing' : '') }
    if (q.result === 'corrected') return { ...e, quote: q.quote, source_id: q.source_id, location: q.location, quote_check: 'corrected' }
    if (q.result === 'absent') return { ...e, code: '0', mentioned_only: false, quote: '', note: `quote check: ${q.note}`, quote_check: 'absent' }
    return { ...e, code: 'U', note: `quote check: ${q.note}`, quote_check: 'unreachable' }
  })
}
const table = ok.map(r => ({ id: r.id, name: r.name, regime: r.regime, elements: afterQuotes(r) }))

phase('Calibrate')
const CAL = { type: 'object', properties: { changes: { type: 'array', items: { type: 'object', properties: {
  id: { type: 'string' }, element_id: { type: 'string', enum: IDS }, code: { type: 'string', enum: ['1', '0', 'N/A', 'U'] }, reason: { type: 'string' } },
  required: ['id', 'element_id', 'code', 'reason'] } }, notes: { type: 'string' } }, required: ['changes', 'notes'] }
const calibration = await parallel(CRITS.map(c => () => {
  const rows = table.map(t => ({ id: t.id, name: t.name, regime: t.regime,
    elements: t.elements.filter(e => e.element_id.startsWith(c + '.')).map(e => ({ element_id: e.element_id, code: e.code, mentioned_only: e.mentioned_only, quote: e.quote, location: e.location, note: (e.note || '').slice(0, 300) })) }))
  return agent(`${RULES}\n\nCalibration judge for criterion ${c} across all ${table.length} datasets. Check that the same documentary fact receives the same code in every dataset: for example, a version shown only as a last-update date is coded the same way everywhere; a split described in words with a rule another team can rerun is 1 everywhere; N/A follows the fixed cases. Change a code only when two datasets with equivalent evidence received different codes, or when a code contradicts its own quote or note. List only the changes, with reasons naming the datasets compared.\n${JSON.stringify(rows)}`,
    { label: `calibrate:${c}`, phase: 'Calibrate', schema: CAL })
}))
return { run_date: args.run_date, datasets: ok, table, calibration: CRITS.map((c, i) => ({ criterion: c, ...(calibration[i] || { changes: [], notes: 'no result' }) })), missing }
