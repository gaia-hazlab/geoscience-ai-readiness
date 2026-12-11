export const meta = {
  name: 'rubric-documentation',
  description: 'Code the Commentary Figure 1 and Figure 2 datasets on the rubric documentation scale (0/1/2/U/N/A) for the use their authors state: use finder, three blind coders, resolver, skeptic, calibration judge',
  phases: [{ title: 'Use' }, { title: 'Code' }, { title: 'Resolve' }, { title: 'Verify' }, { title: 'Calibrate' }],
}
// args: { repo: '<absolute path of the repository>', datasets: [contents of args.json] }
const REPO = args.repo
const INSTRUMENT = `${REPO}/analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt`
const CRITS = ['A1', 'A2', 'A3', 'A4', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7']

const RULES = `Instrument: ${INSTRUMENT}. Read it first: criteria A1-A4 (analysis readiness) and B1-B7 (learning and generalization).
You code ONE scale only, documentation, for the dataset and the use its own authors state (given below):
- "0": an element this use requires is confirmed missing (you looked where it would be and it is not there);
- "1": the element is documented but incompletely: another team could not check it from the public record alone;
- "2": another team can verify it from the public record (paper, data card, README, repository, landing page, files);
- "U": unassessed or insufficient evidence: you could not reach or read the place it would be documented;
- "N/A": the criterion does not apply to this use; give the reason (e.g. no labels exist because the stated use is self-supervised).
Do not judge whether the dataset is adequate or good for the use; judge only how the criterion is documented. Do not sum codes.
Judge from the dataset's own public documentation and from evidence already recorded in the repository. Never invent a fact, quote or URL; quote at most 25 words; record the URL or repository file and section for every code.
Repository evidence lists earlier percent grades (0-100). Ignore those numbers and their scale; use only the facts and sources around them. You may open the dataset's public documentation on the web to confirm or fill gaps. Do not edit any file.`

const USE = { type: 'object', properties: {
  use: { type: 'string', description: 'the use the authors state, in a short phrase: inputs, output or learning objective' },
  learning_regime: { type: 'string', description: 'supervised, self-supervised, emulation or surrogate, forecasting, other: as stated' },
  quote: { type: 'string', description: 'the authors\' words stating it, at most 25 words' },
  source: { type: 'string', description: 'URL and section' },
  other_uses_stated: { type: 'string', description: 'other uses the authors state, or "none"' },
  label_matches: { type: 'string', enum: ['yes', 'partly', 'no', 'no label'], description: 'whether the figure label (if given) matches a use the authors state' },
}, required: ['use', 'learning_regime', 'quote', 'source', 'other_uses_stated', 'label_matches'] }

const CELLS = { type: 'object', properties: { cells: { type: 'array', minItems: 11, maxItems: 11, items: { type: 'object', properties: {
  criterion: { type: 'string', enum: CRITS },
  documentation: { type: 'string', enum: ['0', '1', '2', 'U', 'N/A'] },
  evidence: { type: 'string', description: 'one or two sentences; quotes under 25 words; for N/A the reason' },
  source: { type: 'string', description: 'URL or repository file and section' } },
  required: ['criterion', 'documentation', 'evidence', 'source'] } } }, required: ['cells'] }

const LENSES = [
  ['auditor', 'Documentation auditor: for each criterion find the exact statement in the documentation that addresses it. Without one, code 0 if you looked where it would be and it is absent, U if you could not look.'],
  ['reproducer', 'Reproducer from another team: for each criterion try to check the element yourself from the public record (open the license, the version or DOI, the split files or split rule, the label procedure, the file manifest). Code 2 only if you could check it.'],
  ['literalist', 'Rubric literalist: check that each code answers exactly what the instrument criterion asks for, element by element; 1 when some required elements are present and others are not; N/A only with a reason tied to the stated use; U rather than a guess.'],
]

function describe(d) {
  const ev = d.evidence.map(e => `${REPO}/${e}`).join('; ')
  return `Dataset: ${d.name} (id ${d.id}; Commentary Figure ${d.figure}${d.curated ? `; curated for machine learning: ${d.curated}` : ''}).` +
    (d.use_label ? ` Figure label for its use: "${d.use_label}".` : '') +
    (d.source_url ? ` Landing page: ${d.source_url}.` : '') +
    (d.papers ? ` Publications about it: ${d.papers}.` : '') +
    (ev ? ` Repository evidence: ${ev}.` : ' No repository evidence exists yet: work from the public record.')
}

const results = await pipeline(args.datasets,
  d => agent(`${RULES}\n\n${describe(d)}\n\nStep 1 only: find the use this dataset's own authors state for it (paper abstract or introduction, data card, README). Report the primary stated use, the learning regime, a quote and source, and any other uses they state. If the figure label does not match a stated use, say so in label_matches. Do not code criteria yet.`,
    { label: `use:${d.id}`, phase: 'Use', schema: USE }),
  (use, d) => parallel(LENSES.map(([k, lens]) => () => agent(`${RULES}\n\n${describe(d)}\nStated use to code against: ${JSON.stringify(use)}\nYour lens: ${lens}\nReturn exactly 11 cells, one per criterion A1-A4, B1-B7.`,
    { label: `code:${d.id}:${k}`, phase: 'Code', schema: CELLS }))).then(codes => ({ use, codes })),
  (r, d) => agent(`${RULES}\n\n${describe(d)}\nStated use: ${JSON.stringify(r.use)}\n\nResolve the documentation codes of three independent coders, criterion by criterion: take the code at least two coders give. If all three differ, take the middle one in the order 0 < 1 < 2, except that U wins when the disagreement comes from evidence nobody could reach; follow a coder who cites a source the others do not contradict. Start each evidence field with the votes, e.g. "votes 1/1/2;". Coders:\n${JSON.stringify(r.codes.filter(Boolean).map(c => c.cells))}`,
    { label: `resolve:${d.id}`, phase: 'Resolve', schema: CELLS }).then(res => ({ ...r, resolved: res })),
  (r, d) => {
    const targets = (r.resolved && r.resolved.cells || []).filter(c => ['0', '2', 'U', 'N/A'].includes(c.documentation))
    if (!targets.length) return { ...r, verify: { cells: [] } }
    return agent(`${RULES}\n\n${describe(d)}\nStated use: ${JSON.stringify(r.use)}\n\nSkeptic. Try to refute each code below by checking the public record yourself. A 0 claims the element is confirmed missing: search for it (paper, supplement, README, data card, repository files, issues). A 2 claims another team can verify it: try to verify it and look for what is missing. A U claims the evidence could not be reached: try to reach it. An N/A claims the criterion does not apply to the stated use: test the reason. Return a cell only for codes you would change, with the new code, your evidence and source; return an empty list if all survive.\nCodes to test:\n${JSON.stringify(targets)}`,
      { label: `verify:${d.id}`, phase: 'Verify', schema: { type: 'object', properties: { cells: { type: 'array', items: CELLS.properties.cells.items } }, required: ['cells'] } })
      .then(v => ({ ...r, verify: v }))
  },
)

// pipeline() keeps item order and puts null where an item failed
const ok = results.map((r, i) => r ? { id: args.datasets[i].id, name: args.datasets[i].name, figure: args.datasets[i].figure,
  curated: args.datasets[i].curated || '', ...r } : null).filter(Boolean)
const missing = args.datasets.filter(d => !ok.find(o => o.id === d.id)).map(d => d.id)
if (missing.length) log(`no result for ${missing.join(', ')}`)

const merged = ok.map(r => {
  const cells = (r.resolved && r.resolved.cells || []).map(c => {
    const ch = (r.verify && r.verify.cells || []).find(v => v.criterion === c.criterion)
    return ch ? { ...ch, evidence: `skeptic changed ${c.documentation} to ${ch.documentation}: ${ch.evidence}`, before_verify: c.documentation } : c
  })
  return { id: r.id, name: r.name, use: r.use && r.use.use, cells }
})

const CAL = { type: 'object', properties: { changes: { type: 'array', items: { type: 'object', properties: {
  id: { type: 'string' }, criterion: { type: 'string', enum: CRITS }, documentation: { type: 'string', enum: ['0', '1', '2', 'U', 'N/A'] }, reason: { type: 'string' } },
  required: ['id', 'criterion', 'documentation', 'reason'] } }, notes: { type: 'string' } }, required: ['changes', 'notes'] }
phase('Calibrate')
// args.reference (optional): repository files holding datasets already coded and calibrated in an earlier run. The judge
// reads them for consistency but changes only the cells of this run's datasets.
const REF = args.reference ? `\nDatasets already coded and calibrated in an earlier run of this protocol, for reference only (read them; do not change them): ${args.reference.map(f => `${REPO}/${f}`).join('; ')}. List changes only for the datasets in the resolved tables below, so that the same documentary fact gets the same code as in the reference.` : ''
const cal = await agent(`${RULES}${REF}\n\nCalibration judge across all ${merged.length} datasets. Check that the same documentary fact receives the same code everywhere: for example, a dataset updated in place without versions gets the same A1 code in every row; augmentation not addressed is 0, or N/A only with a reason tied to the stated use; a split described in words but with no split files or rule another team can rerun is 1, not 2. List only the cells to change, with reasons. Resolved tables:\n${JSON.stringify(merged)}`,
  { label: 'calibrate', phase: 'Calibrate', schema: CAL })
return { datasets: ok, merged, calibration: cal, missing }
