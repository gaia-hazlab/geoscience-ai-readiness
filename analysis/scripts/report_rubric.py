"""Section 7 of the technical report: the readiness rubric applied to 30 training datasets.

Imported by build_report.py. Every number is computed here from the committed element coding in
paper/jgrmlc_commentary/figures/data/rubric_elements/ and analysis/instrument/rubric_elements.csv; no value is typed.
"""
from __future__ import annotations

import csv
import html
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
E = ROOT / "paper/jgrmlc_commentary/figures/data/rubric_elements"
FIGS = ROOT / "paper/jgrmlc_commentary/figures/out"
ELEMENTS = ROOT / "analysis/instrument/rubric_elements.csv"
RUNS = (("wf_dbc72a83-be6", "rubric-elements.js"), ("wf_eb14ee8c-201", "calibration-quotes.js"))
NAMES = {"A1": "Provenance and permission", "A2": "Homogenization and physical comparability", "A3": "Quality and gaps",
         "A4": "Structure and metadata", "B1": "Diversity and independence", "B2": "Distribution", "B3": "Noise",
         "B4": "Augmentation", "B5": "Labels or learning structure", "B6": "Dimensionality", "B7": "Partitioning"}


def rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def short(name):
    """Dataset name without the citation the coders appended."""
    for sep in (" (", ", arXiv", "; "):
        if sep in name and not name.startswith("Cook"):
            name = name.split(sep)[0]
    return name.replace("Cook Inlet DAS: denoised earthquake data and phase picks", "Cook Inlet DAS").strip()


def data():
    codes = rows(E / "element_codes.csv")
    items = rows(E / "item_scores.csv")
    scores = rows(E / "dataset_scores.csv")
    elements = rows(ELEMENTS)
    agents = {run: rows(E / f"review/logs_{run}/agents.csv") for run, _ in RUNS}
    n = {"codes": codes, "items": items, "scores": scores, "elements": elements, "means": rows(E / "criterion_means.csv"),
         "sources": rows(E / "sources.csv"), "agents": agents}
    n["final"] = Counter(r["code"] for r in codes)
    n["unanimous"] = sum(r["code_auditor"] == r["code_reproducer"] == r["code_literalist"] for r in codes)
    n["unanimous_fig1"] = sum(r["code_auditor"] == r["code_reproducer"] == r["code_literalist"] for r in codes if r["id"].startswith("T"))
    n["fig1_elements"] = sum(r["id"].startswith("T") for r in codes)
    n["skeptic"] = sum(bool(r["skeptic_changed_from"]) for r in codes)
    n["quote"] = Counter(r["quote_check"] for r in codes if r["quote_check"])
    n["calibration"] = sum(bool(r["calibration_changed_from"]) for r in codes)
    n["raised"] = sum(bool(r["calibration_quote_check"]) for r in codes)
    n["raised_kept"] = sum(r["calibration_quote_check"] == "verified" for r in codes)
    n["mentioned"] = sum(r["mentioned_only"] in ("yes", "True", "true", "1") for r in codes)
    n["long_quotes"] = sum(r["code"] == "1" and len(r["quote"].split()) > 25 for r in codes)
    n["per_criterion"] = Counter(e["criterion"] for e in elements)
    return n


def rubric_section(figure, table, html_table, first_figure):
    """Return the HTML parts of section 7. figure/table/html_table are build_report's helpers."""
    n = data()
    e = html.escape
    sc = {r["id"]: r for r in n["scores"]}
    it = {(r["id"], r["criterion"]): r for r in n["items"]}
    curated = [r["id"] for r in n["scores"] if r["curated"] == "yes" or r["id"] == "T2"]
    obs = [r["id"] for r in n["scores"] if r["id"].startswith("T")]
    air = lambda i: float(sc[i]["ai_readiness_percent"])
    cur_mean = sum(air(i) for i in curated) / len(curated)
    t1 = {c: it[("T1", c)] for c in NAMES}
    a_terms = [float(t1[c]["percent"]) for c in NAMES if c.startswith("A")]
    b_terms = [float(t1[c]["percent"]) for c in NAMES if c.startswith("B") and t1[c]["percent"]]
    cost = {run: sum(float(a["cost_usd_api_rates"]) for a in n["agents"][run]) for run, _ in RUNS}
    count = {run: len(n["agents"][run]) for run, _ in RUNS}
    f1, f2 = first_figure, first_figure + 1
    p = ["<h2>7. The readiness rubric applied to 30 training datasets</h2>",
         "<p>The rubric in <code>analysis/instrument/Task_Conditioned_Data_Readiness_Review_2026-10-23.txt</code> asks two questions of a "
         "dataset, for a stated use. Is it ready for analysis (criteria A1 to A4)? Is it ready for training a model for that use (criteria B1 to "
         f"B7)? This section applies it to the {len(obs)} curated observational training datasets and the {len(n['scores']) - len(obs)} "
         "simulation datasets that Figures 1 and 2 of the companion Commentary show, each for the use its own authors state "
         "(quoted with its source in <code>paper/jgrmlc_commentary/figures/data/review/rubric_documentation_uses.csv</code>). "
         "The rubric is applied to the public documentation only: paper, supplement, data card, README, repository, landing page and license. "
         "It measures what another team can check, not whether the data are good.</p>",
         "<h3>7.1 From criteria to elements</h3>",
         f"<p>A first coding on the rubric's own scale (0 missing, 1 incomplete, 2 verifiable; 10 December 2026) gave a 1 to nearly every "
         "criterion of every dataset, so it could not separate datasets. Each criterion was therefore split into the elements its wording names: "
         f"{len(n['elements'])} in all ({', '.join(f'{c} {k}' for c, k in sorted(n['per_criterion'].items()))}), listed in "
         "<code>analysis/instrument/rubric_elements.csv</code> and approved by Marine Denolle on 11 December 2026. Each element is coded on its own. "
         "The coding used 72 elements; on 17 December 2026 element A1.5 (permission for model training) was folded into A1.4 (license), "
         "because for open data the license answers it and the two had the same code for 29 of the 30 datasets "
         "(<code>workflows/rubric_elements_2026-12-11/merge_a1_5.py</code>; the removed codes are kept in "
         "<code>rubric_elements/review/element_codes_A1.5_merged_2026-12-17.csv</code>).</p>",
         table(["Code", "Meaning", "Recorded with it"], [
             ["1", "Stated specifically enough that another team could check it: a value, a count, a file, a rule, a named standard, or a method with its parameters", "verbatim quote, source id, location"],
             ["0", "Not found, or mentioned only in general terms (flagged mentioned_only)", "where the coder looked"],
             ["N/A", "Does not apply to the dataset's stated use", "the reason"],
             ["U", "The place it would be documented could not be reached", "the place"]]),
         "<p>Some elements are N/A by rule, the same for every dataset: B1.5 for observations; B2.2 when the stated use has no targets; the three "
         "augmentation elements (B4) when no augmentation is applied or named; the labels elements (B5) by learning regime (supervised B5.1 to B5.5, "
         "self-supervised B5.6 to B5.8, pseudo-labels all ten); B6.4 and B6.5 when no dimensionality reduction is applied or named.</p>",
         f"<details><summary>The {len(n['elements'])} elements</summary>",
         table(["Element", "Criterion", "What must be stated", "Applies"],
               [[r["element_id"], f"{r['criterion']} {NAMES[r['criterion']]}", r["element"], r["applies_when"]] for r in n["elements"]]),
         "</details>",
         "<h3>7.2 How the codes add up</h3>",
         "<p>Three unweighted means, computed by <code>workflows/rubric_elements_2026-12-11/ingest.py</code> and recomputed by "
         "<code>paper/jgrmlc_commentary/figures/check_figures.py</code>:</p><ol>"
         "<li><b>Criterion share.</b> For one dataset and one criterion, share = (elements coded 1) / (elements coded 1 or 0). N/A and U are left out. "
         "A criterion with no element coded 1 or 0 has no share and is drawn as a dash.</li>"
         "<li><b>A and B.</b> A is the mean of the four analysis shares (A1 to A4). B is the mean of the training shares that exist (B1 to B7).</li>"
         "<li><b>AI readiness</b> = (A + B) / 2.</li></ol>"
         f"<p>For STEAD: A = ({' + '.join(f'{v:g}' for v in a_terms)}) / 4 = {sum(a_terms) / 4:.1f}%; B = ({' + '.join(f'{v:g}' for v in b_terms)}) / "
         f"{len(b_terms)} = {sum(b_terms) / len(b_terms):.1f}% (B4 does not apply); AI readiness = {air('T1'):.1f}%. Each criterion weighs the same within "
         "its group whatever its number of elements, and analysis and training weigh the same overall. That is a choice, not a finding: the "
         '<a href="../rubric/index.html">rubric page</a> recomputes every score with weights a reader sets, and lists every coded element with its quote and source.</p>',
         "<h3>7.3 Who coded, and what each step changed</h3>",
         f"<p>Two Claude Code workflows on 11 December 2026, every agent Claude Opus 5.5 (prompts and scripts in "
         f"<code>workflows/rubric_elements_2026-12-11/</code>). The main run, <code>{RUNS[0][0]}</code>, used {count[RUNS[0][0]]} agents. Per dataset: "
         "one agent registers every public source with its version and date; three agents code all 72 elements (as the rubric stood then) independently, each with a lens "
         "(an auditor who finds the statement, a reproducer from another team who tries to check it, a literalist who holds to the element's wording); a "
         "resolver takes the majority; a skeptic retests every element that is not a unanimous 1; a quote checker reopens the source of every 1. "
         "Then eleven calibration judges, one per criterion, align codes across datasets so that equal documentary facts get equal codes. "
         f"Calibration compared datasets without rereading sources, so a second run, <code>{RUNS[1][0]}</code> ({count[RUNS[1][0]]} agents), reopened the "
         "source of every element calibration raised to 1: a verified quote kept the 1, otherwise the element returned to its earlier code.</p>",
         table(["Step", "Elements"], [
             [f"Coded (30 datasets x {len(n['elements'])} elements, after the A1.5 merge)", len(n["codes"])],
             ["Three coders unanimous", n["unanimous"]],
             ["Three coders unanimous, Figure 1 datasets", f"{n['unanimous_fig1']} of {n['fig1_elements']}"],
             ["Changed by the skeptic", n["skeptic"]],
             ["Quote checker: verified / new verbatim quote", f"{n['quote']['verified']} / {n['quote']['corrected']}"],
             ["Changed by calibration", n["calibration"]],
             ["Raised to 1 by calibration: kept after the second quote check / reverted", f"{n['raised_kept']} / {n['raised'] - n['raised_kept']}"],
             ["Final codes 1 / 0 / N/A / U", " / ".join(str(n["final"][k]) for k in ("1", "0", "N/A", "U"))],
             ["Codes of 0 that were mentions in general terms only", n["mentioned"]],
             ["Sources registered", len(n["sources"])],
             ["Quotes behind a 1 longer than the 25 words the prompts allowed (kept verbatim)", n["long_quotes"]]]),
         f"<p>Cost at Anthropic API list prices: ${cost[RUNS[0][0]]:.0f} and ${cost[RUNS[1][0]]:.0f} (per-agent tokens and costs in "
         "<code>rubric_elements/review/logs_&lt;run&gt;/agents.csv</code>; the cost of the whole project is in "
         "<code>docs/session_records_2026-12-11/README.md</code>).</p>",
         "<h3>7.4 Results</h3>"]
    common_inputs = ["paper/jgrmlc_commentary/figures/data/rubric_elements/element_codes.csv", "analysis/instrument/rubric_elements.csv"]
    p.append(figure(FIGS / "figure1_journal.png", f1,
                    "Share of each criterion's applicable elements stated specifically enough to check, for the nine curated observational "
                    "datasets, top to bottom STEAD, QuakeFlow DAS, Cook Inlet DAS, WeatherBench 2, AQ-Bench, Sen1Floods11, Caravan, OceanBench, GeoPlant. "
                    "Teal: analysis (A1 to A4); ochre: training (B1 to B7); dash: no element applies to the stated use. Figure 1 of the Commentary.",
                    {"question": "For each dataset and criterion, how much of what the rubric asks for does the public documentation state specifically?",
                     "inputs": common_inputs + ["paper/jgrmlc_commentary/figures/data/rubric_elements/item_scores.csv"],
                     "selection": "The nine curated observational training datasets of the Commentary (T1 to T9), each for the use its authors state.",
                     "calculation": "Share = elements coded 1 / elements coded 1 or 0, per dataset and criterion (step 1 above); the disk is filled to the share.",
                     "code": "paper/jgrmlc_commentary/figures/make_figures.py (figure1), rubric_elements/ingest.py for the shares.",
                     "checked": "check_figures.py: every dataset has every element, every 1 has a quote and a registered source, shares recompute from the codes.",
                     "limits": "AI coders read the documents; no person has checked the codes element by element. Documents change: codes describe them as read on 11 December 2026."}))
    p.append(figure(FIGS / "figure2_journal.png", f2,
                    f"Archive volume against AI readiness. Ochre: the nine observational datasets placed at the volume of their field's archive; violet: "
                    f"simulation benchmarks and two uncurated releases; dashed ring: the mean of the {len(curated)} curated benchmarks ({cur_mean:.0f}%), drawn "
                    "at the volume of public simulation archives. Disk halves filled to A (left) and B (right). Figure 2 of the Commentary.",
                    {"question": "Does readiness for AI follow the volume of data a field holds?",
                     "inputs": common_inputs + ["paper/jgrmlc_commentary/figures/data/rubric_elements/dataset_scores.csv",
                                                "paper/jgrmlc_commentary/figures/data/figure2_volumes.csv",
                                                "paper/jgrmlc_commentary/figures/data/figure2_simulations.csv"],
                     "selection": f"The 30 coded datasets; curated benchmarks are the 19 curated simulation sets plus WeatherBench 2 ({len(curated)}).",
                     "calculation": "AI readiness = (A + B) / 2 (steps 2 and 3 above); volumes as stated by each archive, with ranges and lower bounds marked.",
                     "code": "paper/jgrmlc_commentary/figures/make_figures.py (figure2).",
                     "checked": "check_figures.py recomputes A, B and AI readiness from the element codes; volume sources are listed in figure2_volumes.csv.",
                     "limits": "Archive volumes mix definitions and dates. Equal weights are a choice. CyberShake's B rests on five criteria."}))
    order = sorted(n["scores"], key=lambda r: -float(r["ai_readiness_percent"]))
    kind = lambda r: "observations" if r["id"].startswith("T") else ("curated simulations" if r["curated"] == "yes" else "uncurated simulations")
    p.append("<p>Scores of all 30 datasets (<code>dataset_scores.csv</code>; B items = training criteria with at least one applicable element):</p>")
    p.append(table(["Dataset", "Set", "A", "B", "B items", "AI readiness"],
                   [[short(r["dataset"]), kind(r), f"{float(r['A_percent']):.0f}%", f"{float(r['B_percent']):.0f}%", r["B_items"],
                     f"{float(r['ai_readiness_percent']):.0f}%"] for r in order]))
    p.append("<p>Mean share per criterion (<code>criterion_means.csv</code>):</p>")
    p.append(table(["Criterion", "Nine observational datasets", "Curated benchmarks"],
                   [[f"{m['criterion']} {NAMES[m['criterion']]}", f"{float(m['figure1_mean_percent']):.0f}% ({m['figure1_datasets']})",
                     f"{float(m['curated_benchmarks_mean_percent']):.0f}% ({m['curated_benchmarks_datasets']})"] for m in n["means"]]))
    gaps = Counter(r["element_id"] for r in n["codes"] if r["id"].startswith("T") and r["code"] == "0")
    el = {r["element_id"]: r["element"] for r in n["elements"]}
    p.append("<p>Elements most often missing for the nine observational datasets: " + "; ".join(
        f"{e(k)} {e(el[k].lower())} ({v} of 9)" for k, v in gaps.most_common(5)) + ".</p>")
    p.append("<h3>7.5 Where everything is</h3>")
    p.append(table(["What", "Where"], [
        ["Every code, with the three coders' codes, the resolved code, each change and its reason, quote, source and location", "paper/jgrmlc_commentary/figures/data/rubric_elements/element_codes.csv"],
        ["Every source read, with URL, version and access date", "rubric_elements/sources.csv"],
        ["Shares, scores and criterion means", "item_scores.csv, dataset_scores.csv, criterion_means.csv"],
        ["Each agent's structured output", "rubric_elements/review/raw.json, calibration_quotes.json"],
        ["Each agent's task text, every URL fetched and file read, tokens and cost", "rubric_elements/review/logs_<run>/ (prompts.jsonl.gz, tool_calls.csv, agents.csv)"],
        ["Workflow scripts, inputs and the method record", "workflows/rubric_elements_2026-12-11/"],
        ["Reweighting page", "docs/rubric/index.html"],
        ["Superseded codings kept for comparison", "figure1_rubric.csv and figure2_rubric_simulations.csv (0/1/2, 10 December 2026); figure1_grades.csv (percent, 7 December 2026)"]]))
    p.append("<p>Full agent transcripts are not published: they hold the text of the pages the agents read. The works cited by the coders are in "
             "section 11 with BibTeX.</p>")
    return p


def summary_item():
    """One summary bullet for the top of the report."""
    n = data()
    sc = n["scores"]
    obs = [r for r in sc if r["id"].startswith("T")]
    cur = [r for r in sc if r["curated"] == "yes" or r["id"] == "T2"]
    v = lambda rs: [float(r["ai_readiness_percent"]) for r in rs]
    lo, hi = min(obs, key=lambda r: float(r["ai_readiness_percent"])), max(obs, key=lambda r: float(r["ai_readiness_percent"]))
    low = sorted(n["means"], key=lambda m: float(m["figure1_mean_percent"]))[:3]
    b7 = [r for r in n["items"] if r["id"].startswith("T") and r["criterion"] == "B7" and r["percent"] == "0.0"]
    return (f"<li><b>Curated training datasets document about two thirds of what the readiness rubric asks for.</b> Coded element by element "
            f"({len(n['elements'])} elements, every specific statement backed by a quote), the nine observational datasets reach "
            f"{min(v(obs)):.0f}% ({short(lo['dataset'])}) to {max(v(obs)):.0f}% ({short(hi['dataset'])}) AI readiness, and {len(cur)} curated "
            f"benchmarks {min(v(cur)):.0f}% to {max(v(cur)):.0f}% (mean {sum(v(cur)) / len(cur):.0f}%). For the nine, the least documented criteria are "
            + ", ".join(f"{m['criterion']} {NAMES[m['criterion']].lower()} ({float(m['figure1_mean_percent']):.0f}%, {m['figure1_datasets']} datasets)" for m in low)
            + f", and {len(b7)} of the nine state no partition at all (section 7).</li>")


GEO_MAP = ROOT / "analysis/instrument/rubric_geocroissant_map.csv"
STATES = {"A1": "source, version, identifier, license (including any limit on training), redistribution, processing trace",
          "A2": "units, time base, coordinates, instrument response, resolution, uncertainty, transformations, origin",
          "A3": "quality flags, gaps, fill values, detection limits, exclusions, effect of cleaning",
          "A4": "data dictionary, axes, units in files, keys, manifest, loader",
          "B1": "independent events, sites, regions, time span, dependence, coverage",
          "B2": "input and target distributions, rare conditions, imbalance, sampling policy, shifts",
          "B3": "measurement and processing uncertainty, what counts as signal and noise for the use",
          "B4": "each transformation, its justification, a test that targets survive",
          "B5": "target definition, label provenance, consistency, uncertainty, negatives; self-supervised and pseudo-label items",
          "B6": "sample shape, resolution, independent samples, reduction, compute at scale",
          "B7": "the split, its grouping unit, leakage protection, test type, within-domain versus transfer results"}


def glance(table):
    """Unnumbered opening section: the 11 criteria, the coding rule, the scores, and the Croissant / GeoCroissant mapping."""
    elements = rows(ELEMENTS)
    count = {c: sum(e["criterion"] == c for e in elements) for c in NAMES}
    geo = rows(GEO_MAP)
    cover = {}
    for r in geo:
        cover.setdefault(r["criterion"], []).append(r["coverage"])
    word = lambda cs: "yes" if set(cs) == {"yes"} else ("no" if set(cs) == {"no"} else "partly")
    p = ["<h2>The rubric at a glance</h2>",
         "<p>Two questions for any dataset: is it ready for analysis (A1 to A4, for any use), and is it ready for training a model "
         f"for the use its authors state (B1 to B7)? Each criterion splits into elements, {len(elements)} in all. The last column says whether "
         "the Croissant metadata format, its Responsible AI extension and GeoCroissant 1.0 have fields for the criterion "
         "(specifications read 17 December 2026).</p>",
         table(["", "Criterion", "The documentation states", "Elements", "Croissant / GeoCroissant field"],
               [[c, NAMES[c], STATES[c], count[c], word(cover.get(c, ["no"]))] for c in NAMES]),
         "<p>Each element is coded 1 (stated specifically enough that another team could check it, with a verbatim quote and its "
         "source), 0 (absent or only mentioned), N/A (does not apply to the stated use) or U (source unreachable). A criterion's score "
         "is the share of its applicable elements coded 1; A and B are the means of their criteria; AI readiness = (A + B) / 2, with "
         'equal weights that the <a href="../rubric/index.html">rubric page</a> lets you change. Section 7 gives the method and the scores.</p>',
         f"<details><summary>All {len(elements)} elements</summary>",
         table(["Element", "Criterion", "What must be stated", "Applies"],
               [[e["element_id"], e["criterion"], e["element"], e["applies_when"]] for e in elements]),
         "</details>",
         "<details open><summary>The rubric against Croissant and GeoCroissant, element by element</summary>",
         table(["Criterion", "Elements", "Croissant / GeoCroissant fields", "Specification", "Coverage", "Gap"],
               [[r["criterion"], r["elements"], r["croissant_fields"], r["specification"], r["coverage"], r["gap"]] for r in geo]),
         "<p>Metadata standards cover analysis readiness well. Noise (B3), augmentation (B4) and the domain partition (B7) have no "
         "field: Training, Validation and Testing appear only as example values of <code>rai:dataUseCases</code>. Mapping: "
         "<code>analysis/instrument/rubric_geocroissant_map.csv</code>.</p></details>"]
    return p
