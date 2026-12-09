# Prompt: Power-law exponents research

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T13:12:20.292Z, finished 2026-10-30T13:24:19.494Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Read the sourcing protocol first: <scratch>/research/PROTOCOL.md . Follow it exactly. Write output to <scratch>/research/power_laws.json . Do not edit any repository files.

Task: a sourced table of geoscience observables described by power-law (heavy-tailed) distributions or scaling laws, with exponents, and whether the power-law claim was tested against alternatives (lognormal, stretched exponential, truncated/tapered power law). Clauset, Shalizi & Newman (2009, SIAM Review, doi 10.1137/070710111, arXiv 0706.1062) is the standard caveat; its Table 6.1/6.2 tested 24 data sets including earthquake intensities, forest-fire areas, solar flares, and non-geoscience sets (word frequencies, city populations, citations, web hits, etc.). Rows from Clauset 2009 are high value: both for the geoscience sets it tested (exponent alpha and the verdict versus lognormal/exponential/stretched exponential/truncated power law) and for 3-5 non-geoscience comparison rows. Read its arXiv full text.

Use the id prefix "pl-". Row id order: geoscience first, then comparison. Direction-specific fields per row:
- "domain": "geoscience" or "comparison"
- "relation": one of "frequency-size distribution", "temporal decay", "geometric scaling", "other"
- "symbol": the exponent symbol as the source uses it (b, p, alpha, beta, h, D, ...)
- "convention": exactly what the exponent describes, e.g. "cumulative magnitude-frequency, log10 N(>=M) = a - bM", "PDF exponent alpha, p(x) ~ x^-alpha", "CCDF exponent", "Omori-Utsu rate n(t) ~ (c+t)^-p", "Hack's law L ~ A^h". Exponents with different conventions are NOT comparable; record the convention so we never mix them. Do not convert between conventions yourself.
- "tested_vs_alternatives": one of "tested, power law favored", "tested, alternative favored or not distinguishable", "tested, mixed", "not tested in this source", "not stated"
- "alternative_test": short text: which alternatives, which method (e.g. likelihood ratio, Vuong), outcome, or null.

Items to cover (geoscience): Gutenberg-Richter b-value (global and regional; a review such as Kagan, or El-Isa & Eaton 2014 review); seismic moment distribution exponent beta (Kagan, tapered Pareto); Omori-Utsu p (Utsu, Ogata & Matsu'ura 1995 review "The centenary of the Omori formula"); landslide area or volume frequency (Malamud et al. 2004 ESPL, Stark & Hovius 2001 which explicitly fit double-Pareto, Guzzetti et al. 2002); rockfall volumes; flood peak discharge (Malamud & Turcotte 2006, or a test of power law vs GEV); fault length distribution (Bonnet et al. 2001 Rev. Geophys. review of fracture scaling); river networks: Hack's law exponent h (Rigon et al. 1996, Hack 1957) and drainage-area distribution exponent; volcanic eruption sizes (Deligne et al. 2010; Pyle; Simkin & Siebert VEI frequency); wildfire burned area (Malamud et al. 1998 Science; Clauset 2009 test); tsunami run-up or tropical cyclone power dissipation if a source exists; island/coastline fractal dimension (Mandelbrot 1967) as "geometric scaling"; any explicit test of power law vs lognormal for a geoscience variable beyond Clauset (e.g. for landslides, wildfires, or earthquake moments with tapered Pareto by Kagan). Comparison: 3-5 non-geoscience rows from Clauset 2009 Table (word frequency, city populations, citations, etc.) with alpha and verdict.

Also add one summary row (id "pl-summary-clauset") if Clauset 2009 states how many of its 24 data sets were consistent with a power law: the count as stated.

Aim for about 20-25 rows. Every exponent must come from text you read; if a classic value is only known from memory and you cannot find the text, record checked_in_text false and say so.
````
