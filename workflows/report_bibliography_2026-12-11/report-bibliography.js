export const meta = {
  name: 'report-bibliography',
  description: 'Resolve a verified BibTeX entry for every paper, preprint and dataset analyzed in the report and the rubric coding, then adversarially check each entry',
  phases: [{ title: 'Resolve', detail: 'one agent per batch of 20 candidates: identify the work, find DOI, fetch BibTeX' }, { title: 'Verify', detail: 'one skeptic per batch rechecks every entry against registry metadata' }],
}
const ENTRY = {
  type: 'object',
  properties: {
    key: { type: 'string', description: 'BibTeX key: lowercase first-author family name + year + first significant title word, e.g. mousavi2019stead' },
    kind: { type: 'string', enum: ['article', 'preprint', 'dataset', 'software', 'report', 'book_or_chapter', 'conference', 'thesis', 'web_resource'] },
    doi: { type: 'string', description: 'bare DOI (10.xxx/...) or empty' },
    bibtex: { type: 'string', description: 'complete BibTeX entry, using exactly the key above' },
    method: { type: 'string', enum: ['doi_content_negotiation', 'arxiv_bibtex', 'datacite', 'constructed_from_page'] },
    covers: { type: 'array', items: { type: 'integer' }, description: 'candidate n values this entry stands for' },
    note: { type: 'string' },
  },
  required: ['key', 'kind', 'doi', 'bibtex', 'method', 'covers', 'note'],
}
const RESOLVE = {
  type: 'object',
  properties: {
    entries: { type: 'array', items: ENTRY },
    skipped: { type: 'array', items: { type: 'object', properties: { n: { type: 'integer' }, reason: { type: 'string' } }, required: ['n', 'reason'] } },
  },
  required: ['entries', 'skipped'],
}
const VERIFY = {
  type: 'object',
  properties: {
    checks: { type: 'array', items: { type: 'object', properties: {
      key: { type: 'string' },
      verdict: { type: 'string', enum: ['correct', 'fixed', 'wrong_work_unfixable'] },
      bibtex: { type: 'string', description: 'the corrected full entry when fixed, else the entry unchanged' },
      doi: { type: 'string' },
      evidence: { type: 'string', description: 'what registry record was compared: title, first author, year, container as found' },
    }, required: ['key', 'verdict', 'bibtex', 'doi', 'evidence'] } },
  },
  required: ['checks'],
}
const N = 16
const ids = Array.from({ length: N }, (_, k) => String(k).padStart(2, '0'))
const scratch = args.scratch  // folder holding batch_00.json ... batch_15.json (written by make_batches.py)
const res = await pipeline(ids,
  id => agent(`You build a bibliography for a public technical report on the AI readiness of geoscience data (repository ${args.repo}). Read the JSON list in ${scratch}/batch_${id}.json. Each item is one source that the report or a rubric-coding run analyzed: fields n (its number), origin, where (which report row or which dataset and source id cites it), citation (free text as recorded) and url (the address that was read).

For each item:
1. Identify the citable work. Papers, preprints, supplements, data deposits, software releases, technical reports and theses are citable works. A supplement belongs to its paper (cover it with the paper's entry). A PMC copy, publisher HTML, or a PDF on GitHub of a published paper is the paper. If an arXiv preprint and its published version are both the same work, make one entry for the published version and add eprint and archivePrefix fields for the arXiv id. Several items can share one entry: list all their n in covers.
2. Find the DOI when one exists: from the url or citation, else search Crossref (https://api.crossref.org/works?query.bibliographic=...&rows=3), DataCite (https://api.datacite.org/dois?query=...), or arXiv. Accept a DOI only when title and first author match the citation.
3. Get the BibTeX: for a DOI run curl -sL -H "Accept: application/x-bibtex" https://doi.org/<doi> ; for an arXiv-only preprint fetch https://arxiv.org/bibtex/<arxiv id>. Replace the returned key with yours, keep the fields, add url when missing, and fix obvious encoding damage (HTML entities, mangled accents; protect acronyms in titles with braces, e.g. {STEAD}).
4. For an archive, portal, documentation site or landing page with no DOI (e.g. a data center front page, an archive's statement of holdings), make an @misc entry with author or organization, title, year of the statement if known, howpublished = {\\url{...}}, and note = {Accessed 2026-12-11} (or the date recorded in the citation). method = constructed_from_page. Do not invent authors, years or DOIs: leave a field out when you cannot confirm it.
5. Skip an item only when it is not a work at all (a search query, a GitHub issue thread, a bare file inside a repository whose repository has its own entry) and say why; when an issue thread or repository file belongs to a dataset that has a paper or deposit entry, skip it with reason "covered by <key>" only if that entry is in this batch, otherwise give the repository or deposit an entry.

Keys: lowercase family name of the first author (or organization short name) + year + first significant title word, ASCII only, e.g. mousavi2019stead, zhu2023seismic, earthscope2025data. Return every item of the batch either in some entry's covers or in skipped.`,
    { label: `resolve:${id}`, phase: 'Resolve', schema: RESOLVE }),
  (r, id) => {
    if (!r || !r.entries.length) return { id, resolved: r, verify: null }
    const listing = r.entries.map(e => `--- key ${e.key} (doi: ${e.doi || 'none'}; method ${e.method}; covers ${e.covers.join(',')})\n${e.bibtex}`).join('\n')
    return agent(`You are a skeptical bibliography checker. Another agent built the BibTeX entries below from the sources in ${scratch}/batch_${id}.json (each item has n, citation and url; covers lists which items an entry stands for). Assume each entry may be wrong: wrong paper with a similar title, wrong year (preprint vs published), truncated or wrong author list, wrong journal, wrong DOI, or a constructed entry with invented details.

For every entry: if it has a DOI, fetch the registry record (https://api.crossref.org/works/<doi>, and if Crossref has nothing https://api.datacite.org/dois/<doi>) and compare title, first author, year, container and type with the entry and with the cited items. If it is an arXiv entry, compare with https://export.arxiv.org/api/query?id_list=<id>. If constructed from a page, open the url and confirm the organization and title; remove any field you cannot confirm. Check that the entry really is the work the covered items cite. Fix anything wrong and return the corrected full entry (same key unless the year or author changed, then rebuild the key by the same rule). verdict wrong_work_unfixable only if no correct citable work can be identified.

Entries:
${listing}`, { label: `verify:${id}`, phase: 'Verify', schema: VERIFY }).then(v => ({ id, resolved: r, verify: v }))
  })
return { batches: res }
