# Prompt: Unobserved drivers research

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T13:12:20.316Z, finished 2026-10-30T13:23:42.328Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Read the sourcing protocol first: <scratch>/research/PROTOCOL.md . Follow it exactly. Write output to <scratch>/research/unobserved_drivers.json . Do not edit any repository files.

Task: sourced figures on how much of what drives geohazard outcomes (deaths, losses, infrastructure damage) is unobserved or poorly observed. Only sourced numbers; "not found" rows are valid and informative. Use the id prefix "uo-".

Direction-specific fields per row:
- "category": one of "loss attribution (hazard vs exposure vs vulnerability)", "unmapped or unknown faults", "subsurface observation coverage", "exposure / building inventory gaps", "loss and event reporting gaps", "observation network coverage"
- "region": as stated (global, country, city)
- "outcome": what outcome the driver affects (fatalities, economic loss, insured loss, ground motion prediction, ...)

Items to look for (verify everything; do not assume any of these numbers exist):
1. Share of seismic (or other hazard) loss or loss uncertainty/variance attributed to exposure and vulnerability versus hazard. E.g. sensitivity or variance decomposition studies in seismic risk (Crowley, Silva, Bommer, Porter "sensitivity of loss estimates", GEM), flood risk studies attributing loss trends to exposure growth (IPCC SREX/AR5/AR6 statements; Bouwer 2011 BAMS; Jongman et al. 2014; Tanoue et al. 2016), or Swiss Re / Munich Re reports. Prefer peer-reviewed numbers.
2. Damaging or fatal earthquakes on faults not mapped beforehand: England & Jackson 2011 Nature Geoscience "Uncharted seismic risk"; studies of the Greendale fault (Darfield 2010), Kaikoura 2016 faults not in the NZ active fault database, 2023 Turkey ruptures vs mapped faults, USGS statement on fraction of California hazard from unmapped faults, global active fault database completeness (GEM GAF-DB, Styron & Pagani 2020).
3. Subsurface coverage: share of seafloor mapped at high resolution (Seabed 2030 / GEBCO latest figure with date), fraction of the land surface with seismic station within a given distance, depth of deepest borehole vs crust thickness, groundwater well coverage, fraction of US/global area with geologic mapping at 1:24,000 or comparable (USGS NCGMP).
4. Exposure and building-inventory gaps: OpenStreetMap building completeness (e.g. Herfort et al. 2023 Nature Communications on global urban building completeness), share of buildings informally constructed or non-engineered, number of countries with national building inventories (GEM exposure model papers, Yepes-Estrada et al. 2023), population exposure uncertainty.
5. Loss and event reporting gaps: EM-DAT missing economic loss values (share of records lacking damage estimates, e.g. Jones et al. 2022 or Delforge et al. 2023), underreporting of small disasters, landslide fatality underreporting (Froude & Petley 2018 NHESS).
6. Observation network coverage relevant to outcomes: e.g. share of global population or seismic hazard area within reach of strong-motion stations, global stream gauge decline (e.g. GRDC data availability), if a sourced figure exists.

Aim for about 18-25 rows across categories. For each, the value is the number as stated (percent, count, km), with units. In notes, state clearly what the number does NOT show (e.g. "share of seafloor mapped is not subsurface below the seafloor").
````
