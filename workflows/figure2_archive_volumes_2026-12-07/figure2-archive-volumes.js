export const meta = {
  name: 'figure2-archive-volumes',
  description: 'Source and adversarially verify archive volumes for air quality, rivers, sea level, ecology and fiber sensing',
  phases: [
    { title: 'Find', detail: 'two finders per field search different ways' },
    { title: 'Verify', detail: 'a skeptic tries to refute the best candidate' },
    { title: 'Write', detail: 'save results to disk' },
  ],
}

const OUT = '<repo>/paper/jgrmlc_commentary/figures/data/figure2_volume_sourcing.json'
const FIELDS = [
  { app: 'Air quality', ask: 'the total stored volume (bytes) of the main public archives of in-situ air-quality observations used to train ML models: the TOAR database (Tropospheric Ozone Assessment Report, TOAR-II), OpenAQ, the European EEA air quality e-reporting database (AirBase), or the US EPA AQS. Prefer a single global archive figure.' },
  { app: 'Rivers', ask: 'the total stored volume (bytes) of national or global streamflow gauge archives: USGS NWIS / Water Data for the Nation (including instantaneous values), the Global Runoff Data Centre (GRDC), or similar. Station counts alone are not enough; we need bytes or an explicit size.' },
  { app: 'Sea level', ask: 'the total stored volume (bytes) of the satellite altimetry and sea-level archives: Copernicus Marine (CMEMS) sea level products, AVISO+, NASA PO.DAAC altimetry holdings, or SWOT data volume to date.' },
  { app: 'Ecology', ask: 'the total stored volume (bytes) of the main biodiversity occurrence and vegetation-plot archives that feed species-distribution training data: GBIF (occurrence store or full export size), the European Vegetation Archive (EVA), sPlot, or eBird. Record counts are useful context but we need bytes if stated.' },
  { app: 'Fiber sensing', ask: 'the total volume (bytes) of openly available distributed acoustic sensing (DAS) data: PubDAS (University of Michigan), the OOI Regional Cabled Array DAS experiments, the DOE Geothermal Data Repository (FORGE, PoroTomo) DAS sets, SCEDC Ridgecrest DAS, the EarthScope DAS holdings if any, or published community inventories of open DAS data. We currently estimate about 120 TB as a lower bound; check it.' },
]
const ANGLES = [
  'Search the archive operators own pages, annual reports, data management plans and news releases.',
  'Search the peer-reviewed literature and conference abstracts (for example data descriptor papers, ESSD, Scientific Data, AGU/EGU abstracts) that state the archive size.',
]
const CAND = {
  type: 'object',
  properties: {
    candidates: { type: 'array', items: { type: 'object', properties: {
      archive: { type: 'string' }, bytes: { type: 'number' }, stated: { type: 'string' }, as_of: { type: 'string' },
      source_url: { type: 'string' }, quote: { type: 'string', description: 'at most 25 words, verbatim from the page' },
      read_in_source: { type: 'boolean', description: 'true only if you opened the page and saw the number' } },
      required: ['archive', 'bytes', 'stated', 'as_of', 'source_url', 'quote', 'read_in_source'] } },
    notes: { type: 'string' },
  },
  required: ['candidates', 'notes'],
}
const VERDICT = {
  type: 'object',
  properties: {
    application: { type: 'string' },
    chosen: { type: 'object', properties: {
      archive: { type: 'string' }, bytes: { type: 'number' }, stated: { type: 'string' }, as_of: { type: 'string' },
      source_url: { type: 'string' }, quote: { type: 'string' }, read_in_source: { type: 'boolean' },
      status: { type: 'string', enum: ['sourced', 'lower_bound', 'estimate', 'not_found'] } },
      required: ['archive', 'bytes', 'stated', 'as_of', 'source_url', 'quote', 'read_in_source', 'status'] },
    refutations: { type: 'string', description: 'what the skeptic checked and what failed' },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
  },
  required: ['application', 'chosen', 'refutations', 'confidence'],
}

const results = await pipeline(
  FIELDS,
  f => parallel(ANGLES.map((a, i) => () => agent(
    `Find ${f.ask}\n${a}\nOpen each page and copy the number exactly as stated, with its date. Never estimate or convert record counts into bytes; never invent a URL. If nothing is stated, return an empty candidates list and say what you checked.`,
    { label: `find:${f.app}:${i}`, phase: 'Find', schema: CAND }))),
  (found, f) => agent(
    `You are a skeptic. Candidates below claim a stored data volume for the ${f.app} archives used for machine learning. Open the cited pages yourself and try to REFUTE each: wrong number, wrong unit, wrong archive, out of date, a projection rather than holdings, or a quote that is not on the page. Then choose the single best-supported figure for a log-scale plot of archive size, or status not_found with bytes 0 if none survives. Use status lower_bound when the figure covers only part of the field's open archives, estimate when it is approximate.\nCandidates (JSON): ${JSON.stringify(found.filter(Boolean))}`,
    { label: `verify:${f.app}`, phase: 'Verify', schema: VERDICT })
)
const good = results.filter(Boolean)
phase('Write')
await agent(`Write the JSON below to ${OUT} (create folders if needed), read it back to confirm it is non-empty, and return the path.\n${JSON.stringify(good, null, 1)}`, { label: 'write', phase: 'Write' })
return good
