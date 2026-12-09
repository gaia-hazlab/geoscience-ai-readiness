version: readiness-audit-0.1
# Codebook: what a self-described "AI-ready" geoscience record documents

You read one record: a dataset description (from DataCite) or a publication title and abstract (from OpenAlex). The record uses a phrase such as "AI-ready", "ML-ready" or "machine-learning-ready". You code what the text itself states. You never infer what a separate README, paper or website might contain. Text you cannot see is not evidence.

## Fields

**in_scope** (yes / no / unclear). yes when the record concerns Earth or environmental observations, measurements, reanalyses or simulations: solid earth, atmosphere, ocean, cryosphere, hydrology, land surface, ecosystems observed from sensors, natural hazards. no for biomedical, laboratory organisms, purely urban or industrial imagery, agriculture photographs taken at plant scale, or any record where geoscience terms appear only in passing. unclear when the text is too short to tell.

**unit_kind**. dataset (a data release), data_paper (a publication whose main contribution is a dataset), method_paper (a publication whose main contribution is a model or method that uses or produces a dataset), other (perspective, workshop report, software, catalog entry).

**ai_ready_refers_to**. What the record's AI-ready phrase is attached to, as a list from: format_or_storage (file formats, cloud storage, chunking, Zarr, COG, tensors), metadata_or_standards (FAIR, metadata schemas, STAC, Croissant, documentation templates), preprocessing_or_harmonization (cleaning, regridding, normalization, co-registration, quality control), labels_or_targets (annotations, targets, ground truth supplied), splits_or_benchmark (train, validation or test splits, baselines, evaluation protocol), access_or_tools (loaders, APIs, notebooks, libraries), unstated (the phrase appears without any property attached). Choose every one that applies to what the text attaches to the phrase or presents as making the data AI-ready.

**names_use** (yes / no). yes when the text declares an intended learning task or use: a target variable, a prediction or detection task, a model class it is meant to train, or an application such as early warning or downscaling. A generic "for machine learning applications" is no.

**criteria**. For each criterion, code how far the text states it: 0 = not stated in the text; 1 = mentioned without the detail another team would need; 2 = stated with enough specifics that another team could check it (numbers, named procedures, explicit lists). Code from the text only. A record that says nothing about a criterion gets 0, even if the data might satisfy it.

- A1 Provenance and permission: source, version or retrieval date, citation, license or permitted use, processing lineage.
- A2 Homogenization and physical comparability: units, time base, reference frame, instrument response or changes, transformations between sources, observed versus simulated versus derived origin.
- A3 Quality and gaps: quality flags, missing data, gaps, censoring, detection limits, exclusions and their causes.
- A4 Structure and metadata: variables, axes, dimensions, file layout, sample manifest, loader or reading instructions.
- B1 Diversity and independence: counts of independent events, sites, stations, regions, years or simulation families (not only rows, files or bytes); dependence between samples; coverage relative to the intended population.
- B2 Distribution: distributions of inputs or targets, class balance or imbalance, rare conditions, reference population or sampling policy, known shifts.
- B3 Noise: instrument or processing uncertainty, label noise, separation of noise from signal for the task.
- B4 Augmentation: transformations, masking or perturbations used to enlarge training data, and their physical justification.
- B5 Labels or learning structure: what the targets are, how labels were produced (manual, catalog, model, pseudo-label), label consistency or uncertainty, negatives; for self-supervised use, pairing or context design.
- B6 Dimensionality: sample shape, native resolution, number of independent samples relative to features, compute or throughput at the tested scale.
- B7 Partitioning: train, validation and test splits, how they are grouped (by event, station, region, time), leakage protection, transfer tests.

**reduces_to_analysis_ready** (yes / no / unclear). yes when every property the text offers in support of "AI-ready" falls under A1 to A4 (provenance, harmonization, quality, structure, format, access). no when the text supports the claim with at least one B property coded 1 or 2. unclear when the text gives too little to decide.

**confidence** (high / medium / low) and **rationale** (at most 40 words, naming the phrases that drove the codes).
