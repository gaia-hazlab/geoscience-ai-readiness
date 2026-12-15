export const meta = {
  name: 'verify-preprint-framing',
  description: 'Adversarially check draft sentences about two arXiv preprints against their full text',
  phases: [{ title: 'Refute' }],
}
const SENTENCES = args.sentences
const RUBRIC = args.rubric
const PAPERS = [
  { key: 'weigel', url: 'https://arxiv.org/html/2611.27313v1', name: 'Weigel et al. 2026, A Framework for AI-Ready Data in Earth and Environmental Science (arXiv 2611.27313v1)' },
  { key: 'kuznetsov', url: 'https://arxiv.org/html/2611.25209v1', name: 'Kuznetsov et al. 2026, From FAIR to AWARE: Data Readiness for Agentic AI in the Earth Sciences (arXiv 2611.25209v1)' },
]
const SCHEMA = {
  type: 'object',
  properties: {
    claims: { type: 'array', items: { type: 'object', properties: {
      claim: { type: 'string' },
      verdict: { type: 'string', enum: ['supported', 'overstated', 'wrong', 'not_about_this_paper'] },
      evidence_quote: { type: 'string', description: 'verbatim quote from the paper, under 40 words, with section/table id' },
      fix: { type: 'string', description: 'minimal rewording that would make it accurate, or empty' },
    }, required: ['claim', 'verdict', 'evidence_quote', 'fix'] } },
    missed_overlap: { type: 'string', description: 'anything in the paper that DOES address distribution/representativeness, noise, labels, data partitioning / train-val-test splits, out-of-domain testing or generalization, with verbatim quotes and locations; say NONE if nothing' },
    read_completely: { type: 'boolean', description: 'true only if you read the whole paper including appendices/supplement (use WebFetch offset to page through)' },
  },
  required: ['claims', 'missed_overlap', 'read_completely'],
}
const lenses = [
  'Check every claim literally and try to REFUTE it: wrong counts, wrong group names, wrong acronym expansion, misattributed positions. Default to "overstated" if the paper is more nuanced than the sentence.',
  'Focus on the claim that the paper does NOT address how samples are distributed relative to the intended use, or how data are partitioned (train/validation/test, out-of-domain tests) to test generalization. Search the ENTIRE text, tables and appendices for split, partition, train, test, validation, hold-out, representative, distribution, shift, generalis/generaliz, bias, sampling, benchmark, labels, targets. Try hard to find counterevidence.',
]
const tasks = []
for (const p of PAPERS) for (let i = 0; i < lenses.length; i++) tasks.push({ p, i })
const out = await parallel(tasks.map(t => () => agent(
  `You are verifying draft sentences for a journal Commentary against the paper ${t.p.name}. Read the paper at ${t.p.url} with WebFetch; it is long, so page through ALL of it using the offset parameter until the end (including appendices). Only judge claims that concern THIS paper; mark claims about the other paper as not_about_this_paper.\n\nLens: ${lenses[t.i]}\n\nDraft sentences:\n${SENTENCES}\n\nFor context, the Commentary's own rubric (A = analysis readiness, B = readiness for training):\n${RUBRIC}\n\nReturn every factual claim in the sentences about this paper with a verdict and a verbatim quote. Quotes must be copied exactly from the paper.`,
  { label: `${t.p.key}:lens${t.i + 1}`, phase: 'Refute', schema: SCHEMA })
  .then(r => r && ({ paper: t.p.key, lens: t.i + 1, ...r }))))
return out.filter(Boolean)
