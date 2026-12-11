export const meta = {
  name: 'figure1-instrument-recode',
  description: 'Recode the 88 Figure 1 cells on the instrument scale (documentation 0/1/2/U/N/A, adequacy S/C/N/U) with blind adversarial coders, resolvers and a calibration judge',
  phases: [{ title: 'Code' }, { title: 'Resolve' }, { title: 'Calibrate' }],
}
const REPO = '<repo>'
const F = REPO + '/paper/jgrmlc_commentary/figures/data'
const DATASETS = [
  { id: 'T1', name: 'STEAD', task: 'Phase picking' },
  { id: 'T6', name: 'QuakeFlow DAS', task: 'Earthquake detection on fiber-optic cables' },
  { id: 'T2', name: 'WeatherBench 2 (ERA5)', task: 'Medium-range forecasting' },
  { id: 'T7', name: 'AQ-Bench', task: 'Ozone metrics at stations from site conditions' },
  { id: 'T3', name: 'Sen1Floods11', task: 'Flood mapping' },
  { id: 'T4', name: 'Caravan', task: 'Streamflow in ungauged basins' },
  { id: 'T5', name: 'OceanBench', task: 'Sea-surface height from sparse altimetry' },
  { id: 'T8', name: 'GeoPlant (GeoLifeCLEF 2024)', task: 'Plant species distribution in Europe' },
]
const SCALE = `Read the instrument first: ${REPO}/analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt (criteria A1-A4, B1-B7, and the scales). Code every one of the 11 criteria for the named dataset AND its declared task, on the instrument's two separate scales:
- documentation: "0" = a required element is confirmed missing; "1" = incomplete; "2" = another team can verify it; "U" = unassessed or insufficient evidence; "N/A" = inapplicable, reason required.
- adequacy for THIS task: "S" supported; "C" conditional; "N" not supported; "U" unresolved; "N/A" only when documentation is N/A.
A documented limitation can score documentation 2 and still make the use N. Do not sum. Judge only from the dataset's own public documentation (paper, data card, README, repository, DOI landing page) and evidence recorded in the repository; never invent a fact, quote or URL; quote at most 25 words.
Evidence already gathered (use it, but do NOT copy the old percent grades or their scale; you are coding on a different scale, blind to the old numbers' mapping): ${F}/review/figure1_adversarial_review.md (section for this dataset), ${F}/review/figure1_review_raw.json (resolved_grades entry for this dataset: evidence and sources), ${F}/figure1_grades.csv basis column. You may open the dataset's own public documentation on the web (WebFetch) to confirm or fill gaps; record the URL. Do not edit any file.`
const CELLS = { type: 'object', properties: { cells: { type: 'array', items: { type: 'object', properties: {
  criterion: { type: 'string', enum: ['A1','A2','A3','A4','B1','B2','B3','B4','B5','B6','B7'] },
  documentation: { type: 'string', enum: ['0','1','2','U','N/A'] },
  adequacy: { type: 'string', enum: ['S','C','N','U','N/A'] },
  evidence: { type: 'string', description: 'one or two sentences; quotes under 25 words' },
  source: { type: 'string', description: 'URL or repo file and section' } },
  required: ['criterion','documentation','adequacy','evidence','source'] } } }, required: ['cells'] }
const LENSES = [
  ['documentation', 'Documentation auditor: for each criterion find the exact statement in the documentation that supports the code; without one, documentation is at most 1 or U.'],
  ['task', `Task-adequacy assessor: think as a practitioner training a model for the declared task; judge whether the documented properties support that task (e.g. a random split cannot support a transfer claim; labels made by an automatic picker need error checks). Look for known problems in later literature.`],
  ['literal', 'Rubric literalist: check each code answers exactly what the instrument criterion asks; N/A only with a reason; U when evidence is insufficient rather than guessing 0 or 1.'],
]
const results = await pipeline(DATASETS,
  d => parallel(LENSES.map(([k, lens]) => () => agent(`${SCALE}\n\nDataset ${d.name} (task id ${d.id}); declared task: ${d.task}.\nYour lens: ${lens}\nReturn exactly 11 cells, one per criterion.`, { label: `code:${d.id}:${k}`, phase: 'Code', schema: CELLS }))),
  (codes, d) => agent(`${SCALE}\n\nResolve the codes of three independent coders for ${d.name} (task: ${d.task}). Rules per criterion and per scale: take the code at least two coders agree on; if all three differ, take the middle one for documentation (order 0<1<2; U beats a guess when evidence is missing) and the more cautious for adequacy (N<C<S; U if evidence is missing), unless one coder cites a source the others do not contradict, in which case follow that source. Record the votes in evidence (e.g. "votes doc 1/1/2, adequacy C/C/N"). Coders:\n${JSON.stringify(codes.filter(Boolean).map(c => c.cells))}`, { label: `resolve:${d.id}`, phase: 'Resolve', schema: CELLS }).then(r => ({ id: d.id, name: d.name, task: d.task, resolved: r, coders: codes }))
)
const ok = results.filter(Boolean)
const CAL = { type: 'object', properties: { changes: { type: 'array', items: { type: 'object', properties: { task_id: { type: 'string' }, criterion: { type: 'string' }, documentation: { type: 'string' }, adequacy: { type: 'string' }, reason: { type: 'string' } }, required: ['task_id','criterion','documentation','adequacy','reason'] } }, notes: { type: 'string' } }, required: ['changes','notes'] }
const cal = await agent(`${SCALE}\n\nCalibration judge across all eight datasets: check that the same evidence receives the same code everywhere (e.g. an unversioned dataset updated in place gets the same A1 documentation code in every row; augmentation not addressed is documentation 0 with adequacy decided by whether the task needs it, not N/A without a reason; a random split for a task that claims transfer is B7 adequacy N). List only cells to change, with reasons. Resolved tables:\n${JSON.stringify(ok.map(r => ({ id: r.id, name: r.name, task: r.task, cells: r.resolved && r.resolved.cells })))}`, { label: 'calibrate', phase: 'Calibrate', schema: CAL })
return { datasets: ok, calibration: cal }