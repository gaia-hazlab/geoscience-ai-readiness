# Prompt: Coupled PDE counts research

Sent to one Claude Code subagent (general-purpose, background). Started 2026-10-30T13:12:20.307Z, finished 2026-10-30T13:26:09.294Z (UTC). Model: claude-opus-5-5. Text below is the prompt as sent, quoted from the session record; only local paths were replaced by `<scratch>`.

````text
Read the sourcing protocol first: <scratch>/research/PROTOCOL.md . Follow it, with the adaptation below. Write output to <scratch>/research/coupled_pdes.json . Do not edit any repository files.

Task: the minimal number of coupled PDEs and state variables needed to model canonical coupled geoscience systems, counted from governing equations as written in a cited textbook, review or community benchmark paper. Use the id prefix "pde-".

COUNTING RULE (apply identically to every row; this is what makes counts comparable):
1. Take the minimal model as written in ONE cited source (a textbook chapter, review paper or benchmark specification such as the SCEC/USGS SEAS benchmark BP1, Erickson et al. 2020 SRL; Biot as in Wang 2000 "Theory of Linear Poroelasticity" or Segall 2010; McKenzie 1984 J. Petrology for magma migration; Iverson 2000 Water Resources Research for landslide-hydrology; a glacier-ocean coupling such as a plume/ice-shelf model (e.g. Jenkins 1991, Holland & Jenkins 1999 three-equation melt parameterization) or a coupled ice sheet-ocean model description; a coupled atmosphere-ocean GCM's primitive equations from a textbook such as Vallis "Atmospheric and Oceanic Fluid Dynamics" or a model description paper).
2. "balance_equations_vector": count each conservation/balance law once, with a vector equation (momentum) counted as ONE equation.
3. "balance_equations_scalar_3d": the same with vector equations expanded into their scalar components in 3D (so 3D momentum = 3). If the source's minimal model is 2D or 1D, say so in "spatial_dims" and expand in that dimensionality, recording it.
4. "ode_state_variables": state variables evolved by ODEs at each point (e.g. rate-and-state theta; slip on a fault), counted separately from PDEs.
5. "field_unknowns": list of the primary unknown fields (e.g. ["displacement u (vector)", "pore pressure p"]).
6. "constitutive_closures": list of constitutive or closure relations (friction law, Darcy's law, equation of state, melting-point relation). These are NOT counted as PDEs, but list them, because they carry much of the complexity.
7. "coupling_terms": short text naming the two-way coupling terms (e.g. "effective stress sigma - alpha p I in momentum; volumetric strain rate in fluid mass balance").
8. "value" = balance_equations_scalar_3d; "units" = "scalar PDEs". Also fill value_text with how you reached the count, e.g. "momentum (3) + fluid mass (1) = 4".
9. "count_derived_by": "read from source" if the source itself states a count of equations or unknowns, otherwise "counted by agent from equations as written". The latter is expected for most rows. "checked_in_text" means you saw the equations (or the stated count) in text you fetched; "quote" can quote the sentence introducing the equations or stating the number of unknowns.

Systems (one row each, more if two standard minimal forms exist, e.g. quasi-dynamic vs fully dynamic earthquake cycle): earthquake cycle with rate-and-state friction (SEAS BP1 is ideal because it fully specifies the problem); Biot poroelasticity (quasi-static); thermo-poro-elasticity if a standard source exists; magma dynamics / two-phase melt migration (McKenzie 1984); magma chamber/conduit flow if a standard minimal model exists; glacier-ocean (ice flow full Stokes + heat, plus ocean boundary layer three-equation melt); landslide-hydrology (Iverson 2000 Richards-equation pore pressure plus infinite slope stability: note the slope stability is algebraic); coupled atmosphere-ocean (primitive equations: atmosphere momentum (horizontal 2 + hydrostatic), continuity, thermodynamic, moisture; ocean momentum, continuity, temperature, salinity, plus sea ice if part of the minimal coupled model; state the choice). Comparison rows (mark item with "(comparison)"): incompressible Navier-Stokes, Maxwell's equations, ideal MHD, from a standard source.

Also add a "notes" caveat per row on what the minimal model leaves out (e.g. SEAS BP1 is 2D antiplane, single fault, no fluids). Aim for 10-14 rows. Never pad a count; if a source does not show the equations, record what you could verify and set checked_in_text false.
````
