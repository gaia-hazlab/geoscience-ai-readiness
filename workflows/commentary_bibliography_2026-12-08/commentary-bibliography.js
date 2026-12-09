export const meta = {
  name: 'commentary-bibliography',
  description: 'Fetch authoritative BibTeX for every Commentary reference and verify each against its source',
  phases: [
    { title: 'Fetch', detail: 'one agent per reference fetches BibTeX from doi.org, DataCite or arXiv' },
    { title: 'Verify', detail: 'a skeptic checks each entry matches the intended work' },
  ],
}
const REFS = args
const ENTRY = { type: 'object', properties: {
  key: { type: 'string' }, bibtex: { type: 'string', description: 'one complete BibTeX entry using exactly the requested key' },
  identifier: { type: 'string' }, fetched_from: { type: 'string' }, title_on_record: { type: 'string' }, first_author: { type: 'string' }, year: { type: 'string' },
  ok: { type: 'boolean' }, note: { type: 'string' } }, required: ['key', 'bibtex', 'identifier', 'fetched_from', 'title_on_record', 'first_author', 'year', 'ok', 'note'] }
const CHECK = { type: 'object', properties: { key: { type: 'string' }, correct: { type: 'boolean' }, problems: { type: 'string' }, fixed_bibtex: { type: 'string', description: 'corrected entry if needed, else the same entry' } },
  required: ['key', 'correct', 'problems', 'fixed_bibtex'] }

const out = await pipeline(REFS,
  r => agent(`Produce one authoritative BibTeX entry with key "${r.key}" for: ${r.what}. Starting identifier: ${r.id}.
Method, in order: (1) if it has a DOI, run curl -sL -H "Accept: application/x-bibtex" https://doi.org/<DOI> (works for CrossRef and DataCite DOIs) and confirm the DOI resolves to this work; (2) for arXiv, use https://arxiv.org/bibtex/<id> or the arXiv abstract page, and if the work has since been published in a journal or proceedings with a DOI, prefer that version and add eprint/archivePrefix fields; (3) for web pages with no DOI, write a @misc entry with author or organization, title, year, url and note = "Accessed 2026-12-07". If the starting identifier is wrong or doubtful, search for the correct one and say so in note. Never invent authors, pages, volumes or DOIs: leave a field out rather than guess. Keep full author lists as the registry returns them. Replace the key the registry returns with "${r.key}". Protect capitalization of acronyms and proper nouns with braces in the title. Use plain ASCII or LaTeX accents, no raw unicode.`,
    { label: `fetch:${r.key}`, phase: 'Fetch', schema: ENTRY }),
  (e, r) => agent(`You are a skeptic checking a bibliography entry for a JGR: Machine Learning and Computation paper. The paper cites it for: ${r.what}. Entry:\n${e ? e.bibtex : '(missing)'}\nOpen the DOI, arXiv or URL yourself. Check: it is the intended work; authors, year, title, venue, volume, pages and DOI match the record; the key is exactly "${r.key}"; the entry is syntactically valid BibTeX (balanced braces, commas, one entry). Fix anything wrong and return the corrected entry; never invent missing fields.`,
    { label: `verify:${r.key}`, phase: 'Verify', schema: CHECK }).then(c => ({ key: r.key, what: r.what, fetched: e, check: c }))
)
return out.filter(Boolean)
