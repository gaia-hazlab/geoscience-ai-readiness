# Prompt: Research simulation archives and ML corpora

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T12:17:59.908Z, finished 2026-10-30T12:25:24.114Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Goal: a sourced table comparing (a) the volume of physics-simulation output that geoscience communities archive with (b) the volume of simulation data packaged as ML-ready corpora for surrogate modeling, emulators and scientific ML. It goes into a technical report that measures the AI readiness of the geosciences from a solid-earth perspective, so solid-earth rows matter most. Today is 2026-10-30. Accuracy and sourcing matter more than coverage.

Rows to look for (add clearly major ones you find):
Solid earth, simulation archives or databases:
- SCEC CyberShake (total data volume of runs or study archives), SCEC Broadband Platform if a volume is stated.
- Precomputed global or regional wavefield / Green's function databases: Instaseis/AxiSEM databases served by IRIS/EarthScope Syngine, any stated total.
- Large earthquake rupture or ground-motion simulation sets (for example from Frontier/Summit allocations, EQSIM, SW4 runs) if a volume is stated.
Solid earth, ML-ready simulation corpora:
- OpenFWI (and its size), any seismic wavefield ML datasets (for example wave-equation or Green's function datasets on Hugging Face or Zenodo), RuptureNet2D or similar rupture-simulation training sets, geodynamics or reservoir simulation ML datasets.
General scientific computing, ML-ready simulation corpora (for comparison):
- The Well (Polymathic AI), PDEBench, AirfRANS, any large CFD or plasma ML corpus, ClimSim (already have 41.2 TB; include only if you find a different figure).
Climate model archives already covered (CMIP6 16 PB distinct); skip them.

For each row return: name, side ("simulation archive" or "ML-ready simulation corpus"), domain (solid earth, general physics/engineering, ocean/atmosphere), what simulation code or study it comes from, size value and unit as stated, sample or run count if stated, year or as-of date, host, exact source URL, verbatim supporting quote of at most 15 words for the size, and whether the quote was read in the source text or from a search snippet. If no byte size is stated, give counts and write "not stated"; do not estimate bytes. Do not create accounts, sign in, or download dataset files; landing pages, READMEs, papers and API metadata are fine.

Return a JSON array (fields: name, side, domain, derived_from, size_value, size_unit, samples, as_of, host, source_url, quote, checked_in_text, notes) and a short note on gaps and weak figures. Keep the report under 800 words plus the JSON.
````
