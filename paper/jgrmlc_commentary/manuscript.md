---
title: "Analysis Ready Is Not AI Ready: Taking Stock of the Geosciences"
author:
  - name: "Marine A. Denolle"
    affil: 1
    orcid: "0000-0002-1610-2250"
  - name: "Nicoleta C. Cristea"
    affil: 2
    orcid: "0000-0002-9091-0280"
  - name: "Alice-Agnes Gabriel"
    affil: 3
    orcid: "0000-0003-0112-8412"
  - name: "Scott Henderson"
    affil: 1
    orcid: "0000-0003-0624-4965"
  - name: "Vikram Iyer"
    affil: 4
    orcid: "0000-0002-3025-7953"
  - name: "Bradley P. Lipovsky"
    affil: 1
    orcid: "0000-0003-4940-0745"
  - name: "Zia Mehrabi"
    affil: 5
    orcid: "0000-0001-9574-0420"
  - name: "David J. Mencin"
    affil: 6
    orcid: "0000-0001-9984-6724"
affiliation:
  - id: 1
    name: "Department of Earth and Space Sciences, University of Washington, Seattle, WA 98195, USA"
  - id: 2
    name: "Department of Civil and Environmental Engineering, University of Washington, Seattle, WA 98195, USA"
  - id: 3
    name: "Institute of Geophysics and Planetary Physics, Scripps Institution of Oceanography, University of California San Diego, La Jolla, CA 92093, USA"
  - id: 4
    name: "Paul G. Allen School of Computer Science and Engineering, University of Washington, Seattle, WA 98195, USA"
  - id: 5
    name: "Department of Environmental Studies and Better Planet Laboratory, University of Colorado Boulder, Boulder, CO 80309, USA"
  - id: 6
    name: "EarthScope Consortium, Washington, DC, USA"
corresponding:
  name: "Marine A. Denolle"
  email: "mdenolle@uw.edu"
keypoints:
  - "Geoscience archives now serve whole records in the cloud; that is analysis readiness, and it is the archives' job"
  - "Readiness for machine learning depends on the intended use, so no dataset has a single readiness score"
  - "Records labeled AI-ready rarely state distribution, noise or domain partitions; the community needs a shared rubric"
abstract: |
  DRAFT. "AI-ready" now appears on geoscience datasets, papers and agency plans, yet nobody says ready for which use. We take stock of the community along four dimensions: observational data, cloud archives, simulations, and what dataset records claim. Machine learning appears in 5.2% of 2025 Earth and environmental articles, against 4.0% across all fields, so interest is not what holds us back. National archives now serve whole records in cloud object storage; a single job can read a petabyte. Curated training sets stay small next to the archives they come from, and the solid-earth community rarely publishes its simulations as training data. Records labeled AI-ready mostly describe provenance, format and labels. Few state how samples are distributed, what counts as noise, or how to partition the data into the domain a model learns from and the domain it must generalize to. We argue for separating analysis readiness, which archives provide, from readiness for a declared learning task, which falls to those who build and use training sets, and we propose a shared rubric that grades documentation and adequacy separately for each use. The measurements sit in a companion report.
openresearch: |
  The companion technical report, all frozen snapshots, query receipts and the scripts that compute every number in this Commentary are archived at Zenodo as version 0.5.0 [@denolle2026report], https://doi.org/10.5281/zenodo.24990507, and developed at https://github.com/gaia-hazlab/geoscience-ai-readiness. The audit of AI-ready records uses DataCite and OpenAlex metadata retrieved on 7 December 2026; its frame and model coding are in the same archive, and the human validation of a stratified sample will be added when complete.
acknowledgments: |
  DRAFT. TODO funding. Use of AI tools: Claude (Anthropic, model Opus 5.5) was used to retrieve and tabulate public metadata, to code the audit records under the published codebook (human validation of a stratified sample is planned), to grade the curated datasets in Figure 1 through an adversarial multi-agent review of their public documentation, and to draft parts of the text. The authors checked every number against its source and take responsibility for the content.
---

<!--
Length budget (AGU Commentary: at most 6 publication units, PU = words/500 + figures + tables).
Two figures = 2 PU, so at most about 2,000 words including abstract, captions and in-text citations.
Abstract 200 | 1 Introduction 250 | 2 Two kinds of readiness 350 | 3 Four dimensions 750 | 4 Opportunities 250 | 5 A shared rubric 200 | captions 150.
Sources for every number: docs/report/ai_readiness_solid_earth.html, docs/requery_2026-12-07, docs/archive_offerings_2026-12-07,
docs/ai_ready_audit_2026-12-07 (unvalidated until the 40-record human coding is done).
-->

# A label without a definition

DRAFT. In 2026 the label "AI-ready" spread through geoscience. Agencies promise it in their data strategies and archives use it to describe cloud migrations; dataset authors now put it in titles. In our audit (Section 3.4), Earth and environmental records carrying the label went from 30 in 2025 to 119 in 2026. None of them came with a definition a reviewer could check. The debate has started elsewhere [@weigel2026framework; @kuznetsov2026aware], and we think geoscience should take part in it with its own evidence.

Here we take stock along four dimensions: observational data, cloud archives, simulations, and what AI-ready claims actually document. The measurements are in a companion report [@denolle2026report]. This Commentary makes one distinction and asks the community for one step.

# Two kinds of readiness

DRAFT. Analysis readiness makes data interpretable and usable: provenance and permission, homogenized units and reference frames, documented quality and gaps, and a structure a program can read (criteria A1 to A4 in Figure 1). Archives own this layer, and most now deliver it.

Readiness for model training adds evidence about learning and generalization: how many independent events, sites or years a curated dataset contains, how samples are distributed, what counts as noise for the task, how labels were made, and how the data are partitioned to test the claim (criteria B1 to B7). We call this a domain partition rather than a data split, to make the choice explicit: which domain the training and validation data represent, and which domain the test leaves, whether statistically (distance from the training distribution), in space and time (new places or periods) or physically (new event sizes, processes or physics). A random hold-out measures performance within the domain; generalization claims need an out-of-domain test stated in advance. Archives serve a different activity, deploying trained models over whole records, and for that analysis readiness and scale are what count. Training needs a curated dataset that documents B1 to B7 for its task. Figure 1 grades curated training datasets in eight areas, from earthquakes and fiber sensing to weather, air quality, floods, rivers, sea level and ecology. No dataset reaches full readiness on any criterion. Analysis readiness is mostly partial, because licenses, versions and processing steps are missing or inconsistent, and readiness for training is weakest where generalization is tested: none of the eight defines a domain partition another team could check without caveats, and two define none at all.

Each disk is one judgement, for one criterion and one application. We do not add them up: a dataset can score well on ten criteria and still fail the one its task depends on, as a picker trained in one region fails on its domain partition when it is meant for another.

# Four dimensions

## Observational data

DRAFT. Interest is not the bottleneck. In 2025, 5.2% of Earth and environmental articles with an abstract mentioned machine learning, against 4.0% across all fields (OpenAlex, queried 7 December 2026; @priem2022openalex). Curated training sets, by contrast, hold a sliver of their sources. They cover at most 0.19% of the more than 1.3 PB in US seismic archives [@ni2025seismica] and 0.07% of the 91 PB Sentinel archive. For synthetic aperture radar at the Alaska Satellite Facility the figure is at most 0.08% of more than 20 PB, and for the sixth Coupled Model Intercomparison Project [CMIP6, @eyring2016cmip6] it is below 0.001%. We found no curated benchmark for Global Navigation Satellite System (GNSS) data or for ocean observatories. Distributed acoustic sensing (DAS) has four machine-learning datasets, 680 GB in total [e.g., @zhu2023phasenetdas], and no archive holds more than a small part of what has been recorded: the largest open collection held about 90 TB in 2023 [@spica2023pubdas], against at least 2 PB recorded in named experiments (Figure 2). These shares matter when a supervised task needs labeled events; when the task is to mine the whole archive, what matters is whether a job can reach it.

## Cloud archives

DRAFT. Archives now serve whole records in object storage. EarthScope opened 250+ TB of seismic data on AWS in September 2026 [@earthscope2026aws]; NCEDC mirrors more than 184 TB [@ncedc2024aws]; ERA5 [@hersbach2020era5] is available as analysis-ready Zarr; NSF NCAR lists 15 cloud-optimized datasets; ECMWF released a training-ready ERA5 for its Anemoi framework [@ecmwf2025anemoi]. One study read more than 1.3 PB of continuous seismic data from 47,354 stations without moving it out of the cloud [@ni2025seismica]. With download quotas in place (1 TB per day with an EarthScope account from 15 December 2026), reading in the cloud is the only practical way to a whole record. We see this as analysis readiness done well, and it is the archives' job.

## Simulations

DRAFT. Simulation output is a training resource the solid-earth community rarely publishes. Among simulation articles from 2023 to 2025, those using machine-learning surrogates numbered 5.3 per 100 in geophysics and 1.9 in Earth-surface science, against 13.5 in atmospheric science and 32 in physics. Machine-learning-ready simulation corpora in solid earth total about 2.5 TB, against about 101 TB in other fields, while a single CyberShake study kept 75 TB [@callaghan2024cybershake]. Curated physics and climate benchmarks such as The Well [@ohana2024thewell], ClimSim [@yu2023climsim], OpenFWI [@deng2022openfwi], PDEBench [@takamoto2022pdebench] and HEMEW-3D [@lehmann2024hemew] hold 0.3 to 41 TB and are about as ready for training as the best observational sets (Figure 2). Geoscience simulation releases are published but not curated: an 835 GB set of dynamic rupture scenarios [@madden2026sdl] and the CyberShake products score 29% and 38%, with one simulation family each and no domain partition, against 54 to 63% for the curated benchmarks. Public simulation output totals about 19 PB, mostly CMIP6, while model output held at ECMWF and NCAR approaches an exabyte: if even part of it were curated to the same standard, simulations would be the largest training resource in the geosciences. [TODO: re-freeze; the 7 December re-query moved several field counts.]

## What AI-ready claims document

DRAFT. We audited 253 records that call themselves AI-ready or ML-ready (DataCite datasets and OpenAlex works, retrieved 7 December 2026); 184 concern Earth or environmental data. We coded each record from its own text against the eleven criteria (audit chart in the companion report). [Numbers below are from the model coding; replace with design-weighted values after the 40-record human validation.] Most records state provenance (85%) and structure (77%), and most mention labels (65%). Few state the distribution of samples (27%; 4% in a form another team could check), noise (13%; 3%), or a domain partition (24%; 8%). Only 5% state both labels and a domain partition in a checkable form. The label usually means analysis-ready data with labels attached; the evidence that decides generalization is missing from the record.

# Opportunities

DRAFT. Whole-record cloud access opens archive-scale self-supervised pretraining in seismology. Inference at that scale exists; we found no training run of the same size. Solid-earth simulation output, kept for hazard studies, could become training data if published with its design space. DAS needs a home and a published volume. Transfer tests should be reported separately from in-domain scores; pickers trained on regional data reach a detection AUC of at most 0.75 on teleseismic records, against 0.85 to 0.99 in their own domain [@munchmeyer2022picker]. Nobody has yet measured the effective dimension of seismic, DAS or reanalysis data, which would tell us how much data a model needs.

# Toward a shared rubric

DRAFT. Archives should keep doing what they do well, serving open data that any job can read in the cloud. Readiness for learning is a claim about a use, and whoever makes the claim should document it. We ask four things. Dataset authors: declare the use and report criteria B1 to B7 beside the data. Editors and reviewers: ask "ready for which use?" Funders: tie AI-ready deliverables to a declared use. The community: co-design and test a rubric, starting from the instrument in our companion report, at meetings and through worked reviews.

```{=latex}
\begin{figure}
\centering
\includegraphics[width=\textwidth]{figures/out/figure1_journal.pdf}
\caption{Readiness for training depends on the task. Each disk shows how ready a curated training dataset is for one criterion: analysis readiness (A1 to A4, teal) and readiness for training (B1 to B7, ochre). Datasets, top to bottom: STEAD \citep{mousavi2019stead}, QuakeFlow DAS \citep{zhu2023phasenetdas}, WeatherBench 2 \citep{rasp2024weatherbench2}, AQ-Bench \citep{betancourt2021aqbench}, Sen1Floods11 \citep{bonafilia2020sen1floods11}, Caravan \citep{kratzert2023caravan}, OceanBench \citep{johnson2023oceanbench} and GeoPlant \citep{picek2024geoplant}. Grades were coded from each dataset's public documentation by an adversarial review (three independent AI readers per dataset, a resolver and a calibration check across datasets) and accepted by the authors; the coding protocol and its comparison with a first-pass coder are in the companion archive.}
\label{fig:rubric}
\end{figure}

\begin{figure}
\centering
\includegraphics[width=\textwidth]{figures/out/figure2_journal.pdf}
\caption{Where the data are and how ready they are for training. Horizontal position: volume of the archives behind each field (log scale), with a bar for estimated ranges and an arrow for lower bounds. Disk fill and vertical position: training readiness of the field's curated dataset, the mean of criteria B1 to B3 and B5 to B7 from Figure 1. Ochre: observations; violet: curated simulation benchmarks, and simulation archives drawn at the readiness those benchmarks reach (dashed ring: potential if curated). Volume sources include \citet{usda2024naip}, \citet{esa2025sentinel2}, \citet{nasa2024swot}, \citet{eumetsat2024altimetry}, \citet{schultz2017toar} and \citet{spica2023pubdas}; all are listed in the companion archive.}
\label{fig:potential}
\end{figure}
```
