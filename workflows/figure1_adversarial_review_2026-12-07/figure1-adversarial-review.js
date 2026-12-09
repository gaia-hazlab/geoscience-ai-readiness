export const meta = {
  name: 'figure1-adversarial-review',
  description: 'Adversarially review the 88 readiness grades behind Commentary Figure 1 against each dataset\'s own documentation',
  phases: [
    { title: 'Refute', detail: 'three skeptics per dataset, each with a different lens, try to refute every grade' },
    { title: 'Resolve', detail: 'one synthesizer per dataset resolves the three verdicts per criterion' },
    { title: 'Calibrate', detail: 'one judge checks that equal evidence gets equal grades across datasets' },
    { title: 'Write', detail: 'write the report and the reviewed grade table to disk' },
  ],
}

const DATASETS = args
const OUT_DIR = '<repo>/paper/jgrmlc_commentary/figures/data/review'

const RUBRIC = `Rubric (task-conditioned readiness review). A = analysis readiness; B = readiness for training on the declared task.
A1 Provenance and permission: source, version or retrieval date, citation, permitted access, learning use and redistribution; derived records traced to processing.
A2 Homogenization and physical comparability: units, time base, reference frame, instrument response and changes; transformations and observed/simulated/derived origin documented.
A3 Quality and gaps: quality flags, gaps, sentinels, censoring, detection limits, exclusions and their causes; whether cleaning or selection changes the population.
A4 Structure and metadata: readable variables, axes, units, relationships, sample manifests, a reproducible loader.
B1 Diversity and independence: counts of independent events, sites, regions, years or simulation families (not only rows or bytes); dependence and exclusions; coverage against the intended population.
B2 Distribution: inputs and targets, rare conditions, imbalance, missing modalities; reference population, sampling policy, known shifts.
B3 Noise: instrument and processing uncertainty versus physical variability; label noise; what is signal for this task.
B4 Augmentation: transformations, masking or perturbations justified by measurement physics and task semantics.
B5 Labels or learning structure: defined targets, label provenance, consistency, uncertainty, suitable negatives (or, for self-supervised use, context and pairing design).
B6 Dimensionality: sample axes, shape, native resolution, independent samples relative to features, compute or throughput at the tested scale.
B7 Partitioning: independent groups, protection of final tests from tuning and leakage, tests matched to claims (spatial, temporal or physical transfer), within-domain and transfer results reported separately.

Grade scale (readiness percent for one criterion, one curated dataset, its named application), judged from the dataset's own documentation (paper, data card, README, repository):
0 = not addressed; 25 = mentioned without detail; 50 = partly documented or partly satisfied; 75 = mostly, minor gaps; 100 = fully, another team could check it.
NA = the criterion does not apply to this dataset and task; it must be justified.`

const LENSES = [
  { key: 'documentation', text: 'You are a DOCUMENTATION AUDITOR. Read the primary sources yourself (open paper full text, data card, README, repository, data DOI landing page). For each criterion, find the exact statement that supports or contradicts the grade. Grade only what is documented: if you cannot find the statement, the grade is too high.' },
  { key: 'practitioner', text: 'You are a PRACTITIONER who has trained models on this dataset. Search the literature and issue trackers for known problems: label errors, duplicated or overlapping samples, leakage between splits, regional or sensor bias, papers that re-split or criticize the dataset, missing metadata. Use them to argue each grade is too high, or too low where the dataset does better than the basis says.' },
  { key: 'rubric', text: 'You are a RUBRIC LITERALIST. Apply the criterion definitions and the grade scale strictly. Check whether the stated basis actually answers what the criterion asks (for example, B1 is about independent units, not row counts; B7 needs grouped splits and transfer tests matched to the claim; NA needs a reason). Read the sources to check the facts the basis relies on.' },
]

const SKEPTIC = {
  type: 'object',
  properties: {
    sources_read: { type: 'array', items: { type: 'string' }, description: 'URLs or DOIs actually opened and read' },
    criteria: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          criterion: { type: 'string' },
          verdict: { type: 'string', enum: ['uphold', 'raise', 'lower', 'set_NA', 'cannot_verify'] },
          proposed: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] },
          evidence: { type: 'string', description: 'at most 25 words quoted or closely paraphrased from the source, or why none was found' },
          source: { type: 'string' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
        },
        required: ['criterion', 'verdict', 'proposed', 'evidence', 'source', 'confidence'],
      },
    },
    notes: { type: 'string' },
  },
  required: ['sources_read', 'criteria', 'notes'],
}

const RESOLVED = {
  type: 'object',
  properties: {
    task_id: { type: 'string' },
    dataset: { type: 'string' },
    criteria: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          criterion: { type: 'string' },
          original: { type: 'string' },
          final: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] },
          changed: { type: 'boolean' },
          votes: { type: 'string', description: 'the three skeptics verdicts and proposals, e.g. documentation lower 50; practitioner uphold 75; rubric lower 50' },
          evidence: { type: 'string' },
          source: { type: 'string' },
          dissent: { type: 'string' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
        },
        required: ['criterion', 'original', 'final', 'changed', 'votes', 'evidence', 'source', 'dissent', 'confidence'],
      },
    },
    summary: { type: 'string' },
  },
  required: ['task_id', 'dataset', 'criteria', 'summary'],
}

const CALIB = {
  type: 'object',
  properties: {
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          task_id: { type: 'string' },
          criterion: { type: 'string' },
          current_final: { type: 'string' },
          suggested: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] },
          reason: { type: 'string' },
        },
        required: ['task_id', 'criterion', 'current_final', 'suggested', 'reason'],
      },
    },
    summary: { type: 'string' },
  },
  required: ['issues', 'summary'],
}

function datasetBlock(d) {
  const rows = d.grades.map(g => `${g.criterion}: ${g.percent}  (basis: ${g.basis})`).join('\n')
  return `Dataset: ${d.dataset}\nApplication shown in the figure: ${d.application}\nTraining task: ${d.task}\nStarting sources: ${d.sources.join(' | ')}\nCurrent grades:\n${rows}`
}

phase('Refute')
const resolved = await pipeline(
  DATASETS,
  d => parallel(LENSES.map(lens => () => agent(
    `${lens.text}\n\nYour job is adversarial: try to REFUTE each of the 11 grades below for this curated training dataset. Default to "lower" or "cannot_verify" when you cannot find evidence; never invent a fact, a quote or a URL. If a source cannot be opened, say so and mark cannot_verify. Return one entry for every criterion A1 to B7.\n\n${RUBRIC}\n\n${datasetBlock(d)}`,
    { label: `${lens.key}:${d.application}`, phase: 'Refute', schema: SKEPTIC }
  ))),
  (votes, d) => {
    const ok = votes.filter(Boolean)
    if (ok.length < 3) log(`${d.application}: only ${ok.length} of 3 skeptics returned`)
    return agent(
      `Resolve three independent adversarial reviews of the readiness grades for one curated training dataset. For each criterion A1 to B7, decide the final grade on the evidence, not by averaging: a change needs at least two skeptics agreeing on its direction, or one skeptic with a quoted source that the others did not contradict. Keep the original grade when the reviews are split without evidence. Record every skeptic's verdict and proposal in "votes", the strongest evidence and its source, and any dissent. Mark changed=true only if final differs from original.\n\n${RUBRIC}\n\n${datasetBlock(d)}\n\nReviews (JSON):\n${JSON.stringify(ok.map((v, i) => ({ lens: LENSES[i] ? LENSES[i].key : 'unknown', ...v })))}`,
      { label: `resolve:${d.application}`, phase: 'Resolve', schema: RESOLVED }
    )
  }
)
const good = resolved.filter(Boolean)
if (good.length < DATASETS.length) log(`only ${good.length} of ${DATASETS.length} datasets resolved`)

phase('Calibrate')
const calib = await agent(
  `You are a calibration judge across datasets. Below are the resolved readiness grades for ${good.length} curated training datasets from different geoscience fields. Check that the same kind of evidence receives the same grade in every row (for example, a spatially grouped split with a held-out region should get the same B7 grade wherever it appears; "not addressed" must be 0 everywhere; NA must be used consistently). List each inconsistency with a suggested grade and a reason. Do not change grades for any other reason.\n\n${RUBRIC}\n\nResolved grades (JSON):\n${JSON.stringify(good)}`,
  { label: 'calibration', phase: 'Calibrate', schema: CALIB }
)

phase('Write')
const report = await agent(
  `Write the outputs of an adversarial review to disk. Create the folder ${OUT_DIR} if needed, then write three files:\n1. ${OUT_DIR}/figure1_review_raw.json: the resolved grades and the calibration result, exactly as given below.\n2. ${OUT_DIR}/figure1_grades_reviewed.csv with header task_id,criterion,original_percent,reviewed_percent,changed,calibration_note,evidence,source,confidence (one row per dataset and criterion; reviewed_percent applies the calibration judge's suggestion only where it gave one; write NA as an empty field; quote fields that contain commas).\n3. ${OUT_DIR}/figure1_adversarial_review.md: a short report for the paper's author. Start with the number of grades upheld, raised and lowered, then a table per dataset of changed grades only (criterion, original, reviewed, evidence, source), then the calibration issues, then any criterion marked cannot_verify by two or more skeptics, then sources that could not be opened. Plain prose, numbers in tables, no em-dashes. State at the top that grades were reviewed by AI agents reading public documentation on 7 December 2026 and still need a domain expert's sign-off.\nDo not modify any other file. After writing, read each file back and confirm it is non-empty. Return a three-line summary: counts upheld/raised/lowered, number of calibration issues, and the three file paths.\n\nResolved grades (JSON):\n${JSON.stringify(good)}\n\nCalibration (JSON):\n${JSON.stringify(calib)}`,
  { label: 'write-report', phase: 'Write' }
)

return { report, resolved: good, calibration: calib }
