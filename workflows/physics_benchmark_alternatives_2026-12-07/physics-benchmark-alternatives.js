export const meta = {
  name: 'physics-benchmark-alternatives',
  description: 'Find physics and geoscience simulation benchmarks beyond The Well and PDEBench, verify sizes and grade training readiness adversarially',
  phases: [
    { title: 'Sweep', detail: 'four finders search different families of simulation benchmarks' },
    { title: 'Verify', detail: 'one skeptic per candidate checks size and public status, then grades B criteria' },
    { title: 'Write', detail: 'save results to the gitignored run folder' },
  ],
}
const OUT = '<repo>/runs/figure2_simulations_2026-12-07/physics_benchmarks.json'
const SKIP = ['The Well', 'PDEBench', 'ClimSim', 'OpenFWI']
const FAMILIES = [
  { key: 'ml-physics', text: 'Machine-learning benchmark datasets of physics simulations published at NeurIPS Datasets and Benchmarks, ICLR or in Scientific Data since 2021: PDE and fluid benchmarks (for example PDEArena, CFDBench, APEBench, PINNacle, BLASTNet 2.0, AirfRANS, DrivAerNet++, WaveBench, Polymathic multiple-physics pretraining data, CAMELS).' },
  { key: 'solid-earth', text: 'Solid-earth and seismology simulation datasets and benchmarks: the UCSD/Scripps Simulation Data Lake [name of a group lead removed] (doi:10.82554/sdl-266.264 and related deposits), the Quakeworx gateway reference problems and scenario datasets, SCEC dynamic rupture code verification benchmarks (TPV problems) and SEAS earthquake-cycle benchmarks, CyberShake data products, HEMEW-3D, Instaseis/Syngine databases, RuptureNet2D, EQGNS, synthetic seismogram sets in SeisBench.' },
  { key: 'turbulence-climate', text: 'Turbulence and geophysical-fluid simulation databases and climate/ocean emulation datasets: the Johns Hopkins Turbulence Database, BLASTNet, ocean model emulation sets (for example Samudra, OM4 data), climate emulation benchmarks (ClimateBench, ClimateSet), ensemble archives released for ML (for example LENS2 subsets), WeatherBench-style simulation sets.' },
  { key: 'hazard-other', text: 'Simulation datasets for other geohazards and environmental systems released for machine learning: tsunami scenario databases (for example Cascadia tsunami scenarios, NOAA SIFT propagation database), landslide and debris-flow runout simulations, wildfire spread simulations, flood inundation model outputs, groundwater and reservoir simulation benchmarks (for example SPE10, CO2 storage benchmarks, PDEBench-like porous media sets).' },
]
const LIST = { type: 'object', properties: { items: { type: 'array', items: { type: 'object', properties: {
  name: { type: 'string' }, domain: { type: 'string' }, physics: { type: 'string' }, url: { type: 'string' }, stated_size: { type: 'string' },
  public: { type: 'string', enum: ['yes', 'partly', 'no', 'unknown'] }, curated_for_ml: { type: 'string', enum: ['yes', 'partly', 'no'] } },
  required: ['name', 'domain', 'physics', 'url', 'stated_size', 'public', 'curated_for_ml'] } } }, required: ['items'] }
const VERIFIED = { type: 'object', properties: {
  name: { type: 'string' }, domain: { type: 'string' }, physics: { type: 'string' }, keep: { type: 'boolean' }, reason: { type: 'string' },
  bytes: { type: 'number' }, stated: { type: 'string' }, source_url: { type: 'string' }, quote: { type: 'string' }, read_in_source: { type: 'boolean' },
  public: { type: 'string', enum: ['yes', 'partly', 'no', 'unknown'] }, curated_for_ml: { type: 'string', enum: ['yes', 'partly', 'no'] },
  grades: { type: 'array', items: { type: 'object', properties: { criterion: { type: 'string' }, percent: { type: 'string', enum: ['0', '25', '50', '75', '100', 'NA'] }, evidence: { type: 'string' } }, required: ['criterion', 'percent', 'evidence'] } } },
  required: ['name', 'domain', 'physics', 'keep', 'reason', 'bytes', 'stated', 'source_url', 'quote', 'read_in_source', 'public', 'curated_for_ml', 'grades'] }
const RUBRIC = 'Grade B1 diversity and independence (independent simulation families, parameter settings, geometries; not snapshot counts), B2 distribution (coverage of the parameter or physical design space, rare regimes), B3 noise (numerical error, resolution, solver differences), B5 labels or learning structure (defined inputs and targets, provenance), B6 dimensionality (sample shape, resolution, independent samples), B7 partitioning (splits held out by parameter regime, geometry or physics; transfer tests). Scale: 0 not addressed, 25 mentioned, 50 partly, 75 mostly, 100 fully and checkable. Grade only from the dataset paper and repository; default lower when evidence is missing.'

phase('Sweep')
const lists = await parallel(FAMILIES.map(f => () => agent(
  `Find simulation datasets in this family that a geoscience machine-learning reader could train on: ${f.text}\nFor each, give the stated total size exactly as the authors or host state it, whether it is public, and whether it is packaged for machine learning (loaders, splits, targets). Open each page; never invent sizes or URLs. Skip ${SKIP.join(', ')}. Aim for the 6 to 10 most relevant.`,
  { label: `sweep:${f.key}`, phase: 'Sweep', schema: LIST })))
const seen = new Set(), items = []
for (const l of lists.filter(Boolean)) for (const it of l.items) {
  const k = it.name.toLowerCase().replace(/[^a-z0-9]/g, '')
  if (!seen.has(k) && !SKIP.some(s => k.includes(s.toLowerCase().replace(/[^a-z0-9]/g, '')))) { seen.add(k); items.push(it) }
}
log(`${items.length} unique candidates after dedup`)
const verified = await parallel(items.map(it => () => agent(
  `You are a skeptic. Candidate simulation dataset: ${JSON.stringify(it)}\nOpen its page and paper yourself. Try to refute the stated size (wrong unit, a subset, a projection, not on the page) and the public and curated-for-ML labels. Set keep=false if it is not a simulation dataset, not usable for training, or its size cannot be established. Give bytes as a number (0 if unknown) with the exact quote. Then grade it:\n${RUBRIC}`,
  { label: `verify:${it.name}`, phase: 'Verify', schema: VERIFIED })))
const kept = verified.filter(Boolean)
phase('Write')
await agent(`Write the JSON below to ${OUT} (create folders if needed), read it back, confirm it is non-empty, return the path.\n${JSON.stringify(kept, null, 1)}`, { label: 'write', phase: 'Write' })
return { n_candidates: items.length, kept: kept.filter(v => v.keep).length, results: kept }
