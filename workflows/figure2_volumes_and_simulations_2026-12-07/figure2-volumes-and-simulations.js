export const meta = {
  name: 'figure2-volumes-and-simulations',
  description: 'Source archive volumes for ecology, sea level, rivers and DAS, and grade curated simulation datasets, with adversarial checks',
  phases: [
    { title: 'Find', detail: 'finders per field, two search angles each' },
    { title: 'Grade', detail: 'three-lens grading of curated simulation datasets' },
    { title: 'Verify', detail: 'skeptic per field and per dataset' },
    { title: 'Write', detail: 'save results to disk' },
  ],
}
const OUT = '<repo>/paper/jgrmlc_commentary/figures/data/figure2_sourcing_round2.json'
const FIELDS = [
  { app: 'Ecology', ask: 'the stored volume (bytes) of archives that feed vegetation, agriculture and forestry machine learning: the USDA NASS Cropland Data Layer and USDA NAIP aerial imagery archive; USGS Landsat Collection 2; Copernicus Sentinel-2; NASA GEDI; ESA Climate Change Initiative biomass and land cover; Harmonized Landsat Sentinel (HLS). Give each archive separately with its date; the plot will use the largest well-sourced one or a stated combined total, outside the United States as well as inside.' },
  { app: 'Sea level', ask: 'the stored volume (bytes) of sea-level archives at NOAA (NCEI and NOAA STAR altimetry, the NOAA Laboratory for Satellite Altimetry, tide-gauge archives) and at European agencies (Copernicus Marine Service sea level products, EUMETSAT Sentinel-3 and Sentinel-6 altimetry, AVISO+ / CNES). Give each archive separately with its date.' },
  { app: 'Rivers', ask: 'the stored volume (bytes) of river and surface-water archives: SWOT hydrology products (NASA PO.DAAC and CNES Hydroweb), USGS NWIS / Water Data for the Nation, the Global Runoff Data Centre, Copernicus Global Flood Awareness System (GloFAS) reanalysis, and satellite surface-water products such as the JRC Global Surface Water. The author expects a total similar to the flood (SAR) archives, about 10 to 20 PB; test that.' },
  { app: 'Fiber sensing', ask: 'the total volume (bytes) of distributed acoustic sensing (DAS) data recorded by the research community, public or not: per-experiment volumes reported in papers and data reports (for example Ridgecrest, Long Valley, SAFOD, OOI Regional Cabled Array, Svalbard, FORGE, PoroTomo, telecom dark-fiber campaigns), and any survey or review that totals them. The author estimates 1 to 10 PB recorded; test that.' },
  { app: 'Simulations', ask: 'the stored or managed volume (bytes) of large geoscience and physics simulation archives that are mostly not public as training data: CMIP6 on ESGF (published), CyberShake studies at SCEC, the Johns Hopkins Turbulence Database, DOE exascale climate or E3SM output, ECMWF and NCAR model output archives, seismic wavefield simulation archives (for example AxiSEM/Instaseis databases). Give each separately with its date and whether it is public.' },
]
const ANGLES = [
  'Search the operators own pages, annual reports, data management plans and news releases.',
  'Search peer-reviewed papers, data descriptor articles and conference abstracts that state the size.',
]
const SIMS = [
  { name: 'The Well', src: 'Ohana et al. 2024, NeurIPS Datasets and Benchmarks, arXiv:2412.00568; https://polymathic-ai.org/the_well/' },
  { name: 'PDEBench', src: 'Takamoto et al. 2022, NeurIPS Datasets and Benchmarks, arXiv:2210.07182' },
  { name: 'ClimSim', src: 'Yu et al. 2023, NeurIPS Datasets and Benchmarks, arXiv:2306.08754' },
  { name: 'OpenFWI', src: 'Deng et al. 2022, NeurIPS Datasets and Benchmarks, arXiv:2111.02926' },
]
const RUBRIC = `Training criteria and scale. B1 diversity and independence (independent events, sites, simulation families or parameter settings, not rows); B2 distribution (inputs, targets, rare regimes, imbalance, sampling of the parameter space); B3 noise (numerical error, resolution limits, what is signal); B5 labels or learning structure (defined targets, provenance); B6 dimensionality (sample shape, resolution, independent samples, compute at scale); B7 partitioning (grouped splits, held-out parameter regimes or physics, transfer tests reported separately). Scale: 0 not addressed, 25 mentioned, 50 partly, 75 mostly with minor gaps, 100 fully and checkable. NA only with a reason.`
const CAND = { type: 'object', properties: { candidates: { type: 'array', items: { type: 'object', properties: {
  archive: { type: 'string' }, bytes: { type: 'number' }, stated: { type: 'string' }, as_of: { type: 'string' }, public: { type: 'string' },
  source_url: { type: 'string' }, quote: { type: 'string' }, read_in_source: { type: 'boolean' } },
  required: ['archive', 'bytes', 'stated', 'as_of', 'public', 'source_url', 'quote', 'read_in_source'] } }, notes: { type: 'string' } },
  required: ['candidates', 'notes'] }
const FIELD_VERDICT = { type: 'object', properties: {
  application: { type: 'string' },
  kept: { type: 'array', items: { type: 'object', properties: {
    archive: { type: 'string' }, bytes: { type: 'number' }, stated: { type: 'string' }, as_of: { type: 'string' }, public: { type: 'string' },
    source_url: { type: 'string' }, quote: { type: 'string' }, read_in_source: { type: 'boolean' } },
    required: ['archive', 'bytes', 'stated', 'as_of', 'public', 'source_url', 'quote', 'read_in_source'] } },
  plot_low_bytes: { type: 'number' }, plot_high_bytes: { type: 'number' },
  plot_basis: { type: 'string', description: 'how the range for the plot follows from the kept archives' },
  author_estimate_check: { type: 'string', description: 'whether the evidence supports, contradicts or cannot test the author estimate, if one was given' },
  refutations: { type: 'string' }, confidence: { type: 'string', enum: ['high', 'medium', 'low'] } },
  required: ['application', 'kept', 'plot_low_bytes', 'plot_high_bytes', 'plot_basis', 'author_estimate_check', 'refutations', 'confidence'] }
const GRADE = { type: 'object', properties: { sources_read: { type: 'array', items: { type: 'string' } },
  grades: { type: 'array', items: { type: 'object', properties: { criterion: { type: 'string' }, percent: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] },
  evidence: { type: 'string' }, source: { type: 'string' } }, required: ['criterion', 'percent', 'evidence', 'source'] } } },
  required: ['sources_read', 'grades'] }
const SIM_FINAL = { type: 'object', properties: { dataset: { type: 'string' }, bytes: { type: 'number' },
  grades: { type: 'array', items: { type: 'object', properties: { criterion: { type: 'string' }, percent: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] },
  votes: { type: 'string' }, evidence: { type: 'string' }, source: { type: 'string' } }, required: ['criterion', 'percent', 'votes', 'evidence', 'source'] } },
  summary: { type: 'string' } }, required: ['dataset', 'bytes', 'grades', 'summary'] }
const LENSES = ['documentation auditor: grade only what the paper and repository state', 'practitioner: look for known leakage, missing regimes and criticism in later papers', 'rubric literalist: check each grade against the criterion wording']

const fieldsP = pipeline(FIELDS,
  f => parallel(ANGLES.map((a, i) => () => agent(`Find ${f.ask}\n${a}\nOpen each page and copy numbers exactly with dates. Never convert record counts into bytes; never invent a URL. Empty list if nothing is stated.`,
    { label: `find:${f.app}:${i}`, phase: 'Find', schema: CAND }))),
  (found, f) => agent(`You are a skeptic for the ${f.app} archive volumes. Open the cited pages and try to REFUTE each candidate (wrong number, unit, archive, date, projection instead of holdings, quote not on page). Keep only survivors. Then give a low and high byte range for a log-scale plot of how much ${f.app} data exists, explaining the basis, and state whether the evidence supports the author estimate given in the task.\nTask: ${f.ask}\nCandidates: ${JSON.stringify(found.filter(Boolean))}`,
    { label: `verify:${f.app}`, phase: 'Verify', schema: FIELD_VERDICT }))
const simsP = pipeline(SIMS,
  s => parallel(LENSES.map((l, i) => () => agent(`You are a ${l}. Grade the curated simulation dataset ${s.name} (${s.src}) for training machine-learning models, on B1, B2, B3, B5, B6, B7. Open the paper and repository yourself. Default to lower grades when evidence is missing; never invent facts or URLs.\n${RUBRIC}`,
    { label: `grade:${s.name}:${i}`, phase: 'Grade', schema: GRADE }))),
  (gs, s) => agent(`Resolve three independent gradings of ${s.name} into one grade per criterion: change from the median only with quoted evidence; record each lens's grade in votes. Also give the dataset size in bytes as stated by its authors.\n${RUBRIC}\nGradings: ${JSON.stringify(gs.filter(Boolean))}`,
    { label: `resolve:${s.name}`, phase: 'Verify', schema: SIM_FINAL }))
const [fields, sims] = await Promise.all([fieldsP, simsP])
phase('Write')
const result = { fields: fields.filter(Boolean), simulations: sims.filter(Boolean) }
await agent(`Write the JSON below to ${OUT} (create folders if needed), read it back, confirm it is non-empty, return the path.\n${JSON.stringify(result, null, 1)}`, { label: 'write', phase: 'Write' })
return result
