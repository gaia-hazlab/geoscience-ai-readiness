export const meta = {
  name: 'rubric-calibration-quotes',
  description: 'Quote-check the elements that the calibration judges raised to 1 in rubric-elements.js: keep the 1 only with a verified verbatim quote, else revert to the code before calibration',
  phases: [{ title: 'Quotes' }],
}
// args: { repo, scratch, datasets: [{ id, elements: [element ids raised to 1 by calibration] }] }
// Why: in run wf_dbc72a83-be6 the calibration judges raised 22 elements to 1 by analogy with other datasets; those codes
// never went through the quote checker, and 5 had no quote. Every 1 must rest on a verified verbatim quote.
const D = `${args.repo}/paper/jgrmlc_commentary/figures/data/rubric_elements`
const RULE = `Rubric elements: ${args.repo}/analysis/instrument/rubric_elements.csv. A code 1 means the element is stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters. Never invent a quote, location or URL; a quote is text copied verbatim (at most 25 words) from the source. Judge documentation only. Do not edit or create any repository file; download only into ${args.scratch}, never a file over 50 MB.`
const CHECK = { type: 'object', properties: { checks: { type: 'array', items: { type: 'object', properties: {
  element_id: { type: 'string' },
  result: { type: 'string', enum: ['verified', 'not_found', 'unreachable'] },
  quote: { type: 'string', description: 'verbatim quote that states the element specifically; empty unless verified' },
  source_id: { type: 'string', description: 'a source id from sources.csv for this dataset, or a new id starting "c-" with its URL in note' },
  location: { type: 'string' },
  note: { type: 'string', description: 'one sentence: why it is or is not specific; for a new source, its citation and URL' } },
  required: ['element_id', 'result', 'quote', 'source_id', 'location', 'note'] } } }, required: ['checks'] }

const results = await parallel(args.datasets.map(d => () => agent(`${RULE}

Dataset ${d.id}. Its sources are the rows with id ${d.id} in ${D}/sources.csv; its element codes are the rows with id ${d.id} in ${D}/element_codes.csv (columns quote, source_id, location, note, code_before_calibration, calibration_changed_from, calibration_reason).
A calibration judge raised these elements to 1 by comparing this dataset with others: ${d.elements.join(', ')}. For each, read its row and the judge's reason, then open the dataset's own sources and look for a statement of the element itself. Return "verified" only with a verbatim quote and exact location that state the element specifically for THIS dataset (an analogy with another dataset is not evidence). Return "not_found" if the sources are reachable and no such statement exists, "unreachable" if the place could not be opened now.`,
  { label: `calq:${d.id}`, phase: 'Quotes', schema: CHECK })))
return { checks: args.datasets.map((d, i) => ({ id: d.id, ...(results[i] || { checks: [] }) })) }
