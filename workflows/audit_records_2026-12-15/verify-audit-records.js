export const meta = {
  name: 'verify-audit-records-bib',
  description: 'Check audit-record citations against registries and landing pages',
  phases: [{ title: 'Check' }],
}
const SCHEMA = {
  type: 'object',
  properties: {
    entries: { type: 'array', items: { type: 'object', properties: {
      record_id: { type: 'string' },
      same_work: { type: 'boolean', description: 'the DOI/URL resolves to the work with the audited title' },
      problems: { type: 'array', items: { type: 'string' }, description: 'concrete errors in author list, title, year, venue/publisher, type, DOI/URL, or the citation string; empty if none' },
      corrected_fields: { type: 'string', description: 'BibTeX field = value lines that would fix it, from the registry or landing page only; empty if none' },
      checked_against: { type: 'string', description: 'URL(s) actually fetched' },
    }, required: ['record_id', 'same_work', 'problems', 'corrected_fields', 'checked_against'] } },
  },
  required: ['entries'],
}
const F = args.file
const chunks = [
  { label: 'openalex', sel: 'the 10 entries of the "openalex" array', how: 'These entries have no DOI; they were built from the OpenAlex work record. Fetch https://api.openalex.org/works/<W id> and the landing page (primary_location.landing_page_url) and check authors, title, year, venue and the URL. Also check whether a DOI exists (Crossref search by title) that should have been used.' },
]
for (let i = 0; i < 30; i += 10) chunks.push({ label: `sample${i / 10 + 1}`, sel: `entries ${i} to ${i + 9} (0-based) of the "sample" array`, how: 'These entries came from doi.org content negotiation. Fetch the registry record (https://api.crossref.org/works/<doi> or https://api.datacite.org/dois/<doi>) and, if reachable, the landing page. Check that the DOI resolves to the work with the audited title, and that authors, title, year, venue and type in the BibTeX and the APA citation are right.' })
const out = await parallel(chunks.map(c => () => agent(
  `Verify bibliography entries for a public list of records audited in a study of datasets and papers labeled "AI-ready". Read the JSON file ${F} with the Read tool and take ${c.sel}. ${c.how}\nBe skeptical: report any concrete error. Do not invent fields; corrections must come from what you fetched. Do not send any e-mail address or key in requests.`,
  { label: c.label, phase: 'Check', schema: SCHEMA }).then(r => r && ({ chunk: c.label, ...r }))))
return out.filter(Boolean)
