# Sourcing protocol for the geoscience complexity tables (retrieved 2026-10-30)

You are collecting sourced numbers for a research proposal by Marine Denolle (UW seismologist).
The rule that matters most: NO INVENTED NUMBERS. A value that you cannot find stated in a source
is recorded as null with value_text "not found". Never estimate, interpolate, convert units in
your head, or fill from memory without marking it.

## Tools
- Load web tools first: ToolSearch with query "select:WebSearch,WebFetch".
- Keyless public APIs are fine (Crossref https://api.crossref.org/works/<doi>, OpenAlex
  https://api.openalex.org/works/doi:<doi>, Semantic Scholar graph API without a key, arXiv).
  Use curl via Bash if handy. Never create accounts or API keys. Do not use sort=id on OpenAlex.
- Prefer open-access full text (arXiv, publisher OA pages, author PDFs, USGS pubs) so the quote
  can be checked. Abstracts count as reading the source.

## Row schema (every row, JSON)
{
  "id": "<prefix>-NN",
  "item": "observable / dataset / coupled system / driver",
  "quantity": "what the value measures, in words",
  "value": number or null,            // single representative value as STATED (null if a range only or not found)
  "value_min": number or null,        // range ends as STATED
  "value_max": number or null,
  "value_text": "the value exactly as the source states it, or 'not found'",
  "units": "dimensionless | percent | km^2 | ...",
  "source": "First author et al. (year), Journal/Publisher",
  "doi": "10.xxxx/... or null",
  "url": "landing page or PDF URL you actually read",
  "as_of": "publication year or YYYY-MM, or the data date if the source states one",
  "quote": "verbatim snippet <= 25 words containing the number, copied from text you fetched; null if none",
  "where_read": "full text | abstract | landing page | search snippet | not read",
  "checked_in_text": true only if you fetched the page and saw the quote with the number in it; search-snippet-only or memory = false,
  "notes": "caveats, sample, region, method; anything a skeptical reviewer would ask"
  ... plus the direction-specific fields in your task
}

## Hygiene
- DOIs: confirm every DOI resolves (Crossref API returns the right title). If you cannot confirm, set doi null and say so in notes.
- Quotes: short (<= 25 words), verbatim, from the fetched text. Do not reproduce long passages.
- If two sources disagree, keep both as separate rows.
- 10 to 20 good rows beats 40 weak ones. Record "not found" rows for items the task names that you could not source; they are informative.
- Write the final JSON (an object with keys "retrieved": "2026-10-30", "method": "...", "rows": [...]) to the output path in your task, then reply with a short summary: row count, how many checked_in_text true, items not found, and any DOI you could not confirm.
