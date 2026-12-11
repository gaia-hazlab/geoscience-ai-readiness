#!/usr/bin/env python3
"""Figures 1 and 2 of the JGR: Machine Learning and Computation Commentary.

Usage: python make_figures.py [--final]
Reads data/figure1_tasks.csv, the final element codes in data/rubric_elements/ (item_scores.csv for Figure 1,
dataset_scores.csv for Figure 2; encoding of 11 December 2026), data/figure2_volumes.csv, data/figure2_simulations.csv
and data/figure2_audit_summary_unvalidated.json (model coding of AI-ready records). The earlier tables
(figure1_grades.csv, figure1_rubric.csv, figure2_rubric_simulations.csv) are read only for the comparison figures.
Writes, for each figure, a journal version (6.5 in wide, no title: the caption carries it)
and a 16:9 slide version (title, source line, license), as PDF, SVG and PNG (300 dpi).
Without --final every export carries a DRAFT stamp.

Shared color system: teal = analysis readiness (criteria A1-A4); ochre = readiness for a
declared learning use (B1-B7). Both pass the dataviz palette checks on the paper surface
(validate_palette.js, light mode, surface #FCFBF7: CVD dE 15.4, normal-vision dE >= 15, contrast >= 3:1).
License for the figures: CC BY 4.0.
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Wedge
from matplotlib.patches import FancyArrowPatch
from matplotlib.transforms import blended_transform_factory

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from icons import ICONS  # noqa: E402  (vector icons drawn with matplotlib)

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
GRADES = HERE / "data/figure1_grades.csv"      # --grades overrides, for previews of a candidate table
TEAL, OCHRE = "#00809A", "#BB542F"
TEAL_LIGHT, OCHRE_LIGHT = "#A9D3DC", "#E9C2B2"
TEAL_BAND, OCHRE_BAND = "#EAF4F6", "#F8EDE8"
PAPER, INK, MUTED, GRID = "#FFFFFF", "#243C40", "#586663", "#DCE2DB"
LICENSE = "CC BY 4.0 · Denolle et al., JGR: Machine Learning and Computation (in preparation) · github.com/gaia-hazlab/geoscience-ai-readiness"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "svg.fonttype": "none", "pdf.fonttype": 42,
                     "figure.facecolor": PAPER, "axes.facecolor": PAPER, "text.color": INK,
                     "axes.edgecolor": GRID, "xtick.color": MUTED, "ytick.color": INK})


def save(fig, name, draft):
    if draft:
        fig.text(0.995, 0.995, "DRAFT", ha="right", va="top", fontsize=9, color="#B23A3A", fontweight="bold")
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=300, facecolor=PAPER, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


CRIT_NAMES = {"A1": "Provenance and permission", "A2": "Comparability", "A3": "Quality and gaps", "A4": "Structure and access",
              "B1": "Diversity and independence", "B2": "Distribution", "B3": "Noise", "B4": "Augmentation",
              "B5": "Labels", "B6": "Dimensionality and scale", "B7": "Domain partition"}
CRIT_SHORT = {"A1": "Source", "A2": "Units", "A3": "Gaps", "A4": "Format", "B1": "Diversity", "B2": "Balance",
              "B3": "Noise", "B4": "Augment", "B5": "Labels", "B6": "Scale", "B7": "Partition"}


def disk(ax, x, y, pct, color, r):
    """Readiness as the filled share of a disk, clockwise from twelve o'clock; blank percent = not applicable."""
    if pct is None:
        ax.plot([x - r * 0.6, x + r * 0.6], [y, y], color="#B8BCB9", lw=2.0, solid_capstyle="round", zorder=3)
        return
    ax.add_patch(Circle((x, y), r, facecolor=PAPER, edgecolor=color, lw=1.4, zorder=3))
    if pct >= 100:
        ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor=color, lw=1.4, zorder=4))
    elif pct > 0:
        ax.add_patch(Wedge((x, y), r, 90 - 3.6 * pct, 90, facecolor=color, edgecolor="none", zorder=4))


def figure1_percent(draft, slide, grades=None, name="figure1_percent"):
    """Figure 1 as percent disks. Default: the earlier five-step percent grades (data/figure1_grades.csv), kept for
    comparison (--percent). figure1() passes the element-level percents of the final encoding."""
    tasks = list(csv.DictReader(open(HERE / "data/figure1_tasks.csv")))
    if grades is None:
        grades = {(g["task_id"], g["criterion"]): (float(g["readiness_percent"]) if g["readiness_percent"] else None)
                  for g in csv.DictReader(open(GRADES))}
    tasks = [t for t in tasks if (t["task_id"], "A1") in grades]   # datasets added later have rubric codes only
    crit = list(CRIT_NAMES)
    # rows: applications trained on curated datasets; columns: criteria
    # Journal: printed at 6.5 in wide, so the smallest text is about 10 pt and row labels 14 pt.
    w, h, fs = (13.33, 7.5, 19) if slide else (6.5, 4.6, 14)
    x0, dx, rowh, r = (4.9, 1.30, 1.0, 0.42) if slide else (4.35, 1.0, 1.0, 0.43)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.02, 0.05, 0.96, 0.80] if slide else [0, 0, 1, 1])
    xs, x = {}, x0
    for c in crit:
        if c == "B1":
            x += 0.45
        xs[c] = x; x += dx
    top = 3.0                                          # room for the group titles, codes and rotated names
    ys = [top + k * rowh for k in range(len(tasks))]
    y_end = ys[-1] + rowh / 2
    ty = -0.35 if slide else 0.25                     # group titles; higher on the slide, where the rotated names are taller
    ax.set_xlim(0, x - dx / 2 + 0.25); ax.set_ylim(y_end + 1.0, ty - 0.35); ax.set_aspect("equal"); ax.axis("off")
    for c in crit:
        ink = TEAL if c.startswith("A") else OCHRE
        ax.text(xs[c], top - 0.78, c, fontsize=fs - 2, color=ink, fontweight="bold", ha="center", va="center")
        ax.text(xs[c] - 0.12, top - 1.2, CRIT_SHORT[c], fontsize=fs - 4, color=MUTED, ha="left", va="bottom",
                rotation=38, rotation_mode="anchor")
    ax.text(xs["A1"] - r, ty, "Analysis ready", fontsize=fs - 2, color=TEAL, fontweight="bold", va="center")
    ax.text(xs["B1"] - r, ty, "Ready for training", fontsize=fs - 2, color=OCHRE, fontweight="bold", va="center")
    for yy, t in zip(ys, tasks):
        ax.text(0.1, yy, t["application"], fontsize=fs, color=INK, va="center")
        for c in crit:
            disk(ax, xs[c], yy, grades[(t["task_id"], c)], TEAL if c.startswith("A") else OCHRE, r)
    ly = y_end + 0.55
    step = 2.0 if slide else 1.95
    for k, pct in enumerate((0, 25, 50, 75, 100)):
        cx = 0.4 + k * step
        disk(ax, cx, ly, pct, MUTED, r * 0.72)
        ax.text(cx + 0.42, ly, f"{pct}%", fontsize=fs - 4, color=MUTED, va="center")
    cx = 0.4 + 5 * step
    disk(ax, cx, ly, None, MUTED, r * 0.72)
    ax.text(cx + 0.42, ly, "not applicable", fontsize=fs - 4, color=MUTED, va="center")
    if slide:
        fig.text(0.02, 0.95, "Training readiness depends on the task", fontsize=26, fontfamily="DejaVu Serif", color=INK, va="top")
        fig.text(0.02, 0.012, ("Share of each rubric item's elements that the documentation states specifically. " if name == "figure1" else "Curated training datasets graded under the task-conditioned readiness rubric. ") + LICENSE, fontsize=9, color=MUTED)
    save(fig, f"{name}_slide" if slide else f"{name}_journal", draft)


RUBRIC = HERE / "data/figure1_rubric.csv"
DOC_LEVELS = ("0", "1", "2", "U", "N/A")
DOC_WORDS = {"0": "missing", "1": "incomplete", "2": "verifiable", "U": "unassessed", "N/A": "not applicable"}


def rubric_disk(ax, x, y, doc, color, r):
    """Documentation as the fill of a disk: 0 empty, 1 half, 2 full; U a dashed ring with a question mark; N/A a dash."""
    if doc == "N/A":
        ax.plot([x - r * 0.6, x + r * 0.6], [y, y], color="#B8BCB9", lw=2.0, solid_capstyle="round", zorder=3)
    elif doc == "U":
        ax.add_patch(Circle((x, y), r, facecolor=PAPER, edgecolor=color, lw=1.2, ls=(0, (2, 2)), zorder=3))
        ax.text(x, y, "?", ha="center", va="center", fontsize=r * 22, color=color, zorder=4)
    else:
        ax.add_patch(Circle((x, y), r, facecolor=PAPER, edgecolor=color, lw=1.4, zorder=3))
        if doc == "2":
            ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor=color, lw=1.4, zorder=4))
        elif doc == "1":
            ax.add_patch(Wedge((x, y), r, -90, 90, facecolor=color, edgecolor="none", zorder=4))


def read_rubric(path=None):
    rows = list(csv.DictReader(open(path or RUBRIC)))
    return {(g["task_id"], g["criterion"]): g["documentation"] for g in rows}


ELEMENTS = HERE / "data/rubric_elements"


def item_percents():
    """Final encoding (11 Dec 2026): per dataset and rubric item, the percent of applicable elements stated specifically
    (data/rubric_elements/item_scores.csv); None where no element applies."""
    return {(g["id"], g["criterion"]): (float(g["percent"]) if g["percent"] != "" else None)
            for g in csv.DictReader(open(ELEMENTS / "item_scores.csv"))}


def read_scores():
    """Final encoding: (A, B, AI readiness) in percent per dataset, and the ids of the 20 curated benchmarks
    (19 curated simulation sets plus WeatherBench 2, coded once as T2)."""
    scores, curated = {}, []
    for g in csv.DictReader(open(ELEMENTS / "dataset_scores.csv")):
        scores[g["id"]] = tuple(float(g[k]) for k in ("A_percent", "B_percent", "ai_readiness_percent"))
        if g["curated"] == "yes" or g["id"] == "T2":
            curated.append(g["id"])
    return scores, curated


def figure1(draft, slide):
    """Figure 1, final encoding: each disk is filled to the share of a rubric item's applicable elements that the
    dataset's documentation states specifically; a dash where no element applies to the stated use."""
    figure1_percent(draft, slide, grades=item_percents(), name="figure1")


def figure1_rubric3(draft, slide):
    """Figure 1 on the rubric's documentation scale: 0/1/2/U/N/A. Adequacy for a use is not shown: the Commentary
    declares no use for these datasets."""
    tasks = list(csv.DictReader(open(HERE / "data/figure1_tasks.csv")))
    cells = read_rubric()
    crit = list(CRIT_NAMES)
    w, h, fs = (13.33, 7.5, 19) if slide else (6.5, 4.8, 14)
    x0, dx, rowh, r = (4.9, 1.30, 1.0, 0.36) if slide else (4.35, 1.0, 1.0, 0.36)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.02, 0.05, 0.96, 0.80] if slide else [0, 0, 1, 1])
    xs, x = {}, x0
    for c in crit:
        if c == "B1":
            x += 0.45
        xs[c] = x; x += dx
    top = 3.0
    ys = [top + k * rowh for k in range(len(tasks))]
    y_end = ys[-1] + rowh / 2
    ty = -0.35 if slide else 0.25
    ax.set_xlim(0, x - dx / 2 + 0.25); ax.set_ylim(y_end + 1.6, ty - 0.35); ax.set_aspect("equal"); ax.axis("off")
    for c in crit:
        ink = TEAL if c.startswith("A") else OCHRE
        ax.text(xs[c], top - 0.78, c, fontsize=fs - 2, color=ink, fontweight="bold", ha="center", va="center")
        ax.text(xs[c] - 0.12, top - 1.2, CRIT_SHORT[c], fontsize=fs - 4, color=MUTED, ha="left", va="bottom",
                rotation=38, rotation_mode="anchor")
    ax.text(xs["A1"] - r, ty, "Analysis ready", fontsize=fs - 2, color=TEAL, fontweight="bold", va="center")
    ax.text(xs["B1"] - r, ty, "Ready for training", fontsize=fs - 2, color=OCHRE, fontweight="bold", va="center")
    for yy, t in zip(ys, tasks):
        ax.text(0.1, yy, t["application"], fontsize=fs, color=INK, va="center")
        for c in crit:
            rubric_disk(ax, xs[c], yy, cells[(t["task_id"], c)], TEAL if c.startswith("A") else OCHRE, r)
    # legend: documentation (fill)
    ly = y_end + 0.45
    ax.text(0.1, ly, "Documentation of the criterion", fontsize=fs - 4, color=INK, va="center", fontweight="bold")
    ly += 0.6
    doc_x = (0.45, 3.0, 6.35, 9.4, 12.75) if not slide else (0.45, 4.0, 8.0, 11.8, 16.0)
    for cx, d in zip(doc_x, DOC_LEVELS):
        rubric_disk(ax, cx, ly, d, MUTED, r * 0.75)
        ax.text(cx + 0.45, ly, DOC_WORDS[d] if d == "N/A" else f"{d} {DOC_WORDS[d]}", fontsize=fs - 5, color=MUTED, va="center")
    if slide:
        fig.text(0.02, 0.95, "Training readiness depends on the task", fontsize=26, fontfamily="DejaVu Serif", color=INK, va="top")
        fig.text(0.02, 0.012, "Documentation of curated training datasets, graded on the readiness rubric's scale. " + LICENSE, fontsize=9, color=MUTED)
    save(fig, "figure1_rubric3_slide" if slide else "figure1_rubric3_journal", draft)


def audit(draft, slide):
    summary = json.load(open(HERE / "data/figure2_audit_summary_unvalidated.json"))
    validated = bool(summary.get("validated"))       # the label follows the data, not the --final flag
    s = summary["in_scope_all"]
    crit = list(s["criterion_stated_any"])
    n = s["n"]
    names = {"A1": "Provenance and permission", "A2": "Comparability", "A3": "Quality and gaps", "A4": "Structure and access",
             "B1": "Diversity and independence", "B2": "Distribution", "B3": "Noise", "B4": "Augmentation",
             "B5": "Labels", "B6": "Dimensionality and scale", "B7": "Domain partition"}
    w, h = (13.33, 7.5) if slide else (6.5, 6.0)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.33 if slide else 0.47, 0.14 if slide else 0.12, 0.58 if slide else 0.44, 0.66 if slide else 0.82])
    fs = 16 if slide else 11
    ys, y = [], 0.0
    for i, c in enumerate(crit):
        if i == 4:
            y += 0.8          # gap between the two groups
        ys.append(y); y += 1
    for yy, c in zip(ys, crit):
        a = 100 * s["criterion_stated_any"][c]["share"]
        sp = 100 * s["criterion_stated_specific"][c]["share"]
        dark, light = (TEAL, TEAL_LIGHT) if c.startswith("A") else (OCHRE, OCHRE_LIGHT)
        ax.barh(yy, a, height=0.62, color=light, edgecolor=PAPER, linewidth=2, zorder=2)
        ax.barh(yy, sp, height=0.62, color=dark, edgecolor=PAPER, linewidth=2, zorder=3)
        ax.text(a + 1.2, yy, f"{a:.0f}%", va="center", ha="left", fontsize=fs - 1, color=INK)
        if sp >= (6 if slide else 11):
            ax.text(sp - 1.0, yy, f"{sp:.0f}%", va="center", ha="right", fontsize=fs - 2, color=PAPER, fontweight="bold", zorder=4)
        ax.text(-2, yy, f"{names[c]}  ", va="center", ha="right", fontsize=fs, color=INK)
        ax.text(0.012, yy, c, va="center", ha="left", fontsize=fs, color=dark, fontweight="bold",
                transform=blended_transform_factory(fig.transFigure, ax.transData))
    ax.set_ylim(ys[-1] + 0.6, -1.4)
    ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=fs - 1.5)
    ax.set_yticks([])
    ax.grid(axis="x", color=GRID, lw=0.6, zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="both", length=0)
    ax.text(0, -0.95, "Analysis readiness", fontsize=fs, color=TEAL, fontweight="bold", va="center")
    ax.text(0, ys[4] - 0.9, "Readiness for a learning use", fontsize=fs, color=OCHRE, fontweight="bold", va="center")
    # legend: both hues, light = mentioned, dark = stated so another team could check
    lx, ly = (0.33 if slide else 0.10), (0.06 if slide else 0.03)
    for k, (cols, lab) in enumerate((((TEAL_LIGHT, OCHRE_LIGHT), "mentioned"), ((TEAL, OCHRE), "stated so another team could check"))):
        x0 = lx + k * (0.18 if slide else 0.30)
        for j, col in enumerate(cols):
            fig.patches.append(FancyBboxPatch((x0 + j * 0.014, ly - 0.012), 0.011, 0.024, transform=fig.transFigure,
                                              boxstyle="round,pad=0,rounding_size=0.002", facecolor=col, edgecolor="none"))
        fig.text(x0 + 0.033, ly, lab, fontsize=fs - 2, color=MUTED, va="center")
    status = ("model coding validated on a stratified sample of 40" if validated
              else "model coding, not yet validated by a human coder")
    if slide:
        fig.text(0.02, 0.95, "“AI-ready” records describe the data, not how to test generalization",
                 fontsize=22, fontfamily="DejaVu Serif", color=INK, va="top")
        fig.text(0.02, 0.885, f"Share of {n} Earth and environmental records labeled AI-ready that state each criterion in their own text",
                 fontsize=13, color=MUTED, va="top")
        fig.text(0.02, 0.01, f"DataCite and OpenAlex, retrieved 7 December 2026; {status}. " + LICENSE, fontsize=9, color=MUTED)
    save(fig, "audit_slide" if slide else "audit_journal", draft)


TRAIN_CRIT = ("B1", "B2", "B3", "B4", "B5", "B6", "B7")


def training_score(codes, key):
    """Mean documentation code (0, 1, 2) over the B criteria that apply to the stated use; N/A and U are left out.
    A summary for placing a dataset on Figure 2: the cells themselves are in Figure 1 and the rubric tables."""
    vals = [int(codes[(key, c)]) for c in TRAIN_CRIT if codes.get((key, c)) in ("0", "1", "2")]
    return sum(vals) / len(vals) if vals else None


ANALYSIS_CRIT = ("A1", "A2", "A3", "A4")


def analysis_score(codes, key):
    """Mean documentation code (0, 1, 2) over A1 to A4; N/A and U are left out."""
    vals = [int(codes[(key, c)]) for c in ANALYSIS_CRIT if codes.get((key, c)) in ("0", "1", "2")]
    return sum(vals) / len(vals) if vals else None


def readiness(codes, key):
    """(A, B, AI readiness): the analysis and training means, and their average, each group weighted equally."""
    a, b = analysis_score(codes, key), training_score(codes, key)
    return a, b, (a + b) / 2


def split_disk(ax, x, y, a, b, color, r):
    """A disk in two halves filled from the bottom: left = analysis score A, right = training score B, in percent."""
    from matplotlib.patches import Rectangle
    ax.add_patch(Circle((x, y), r, facecolor=PAPER, edgecolor=color, lw=1.4, zorder=3))
    for frac, (t0, t1), x0 in ((a / 100, (90, 270), x - r), (b / 100, (-90, 90), x)):
        half = Wedge((x, y), r, t0, t1, facecolor="none", edgecolor="none")
        ax.add_patch(half)
        fill = Rectangle((x0, y - r), r, 2 * r * frac, facecolor=color, edgecolor="none", zorder=4)
        ax.add_patch(fill)
        fill.set_clip_path(half)
    ax.plot([x, x], [y - r, y + r], color=color, lw=0.9, zorder=5)


def read_codes():
    """Documentation codes of every dataset coded on the rubric, keyed (id, criterion), and the curated simulation ids."""
    codes = {(g["task_id"], g["criterion"]): g["documentation"] for g in csv.DictReader(open(HERE / "data/figure1_rubric.csv"))}
    curated = set()
    for g in csv.DictReader(open(HERE / "data/figure2_rubric_simulations.csv")):
        codes[(g["id"], g["criterion"])] = g["documentation"]
        if g["curated"] == "yes":
            curated.add(g["id"])
    return codes, sorted(curated)


VIOLET = "#6A4CE2"      # simulations; passes all-pairs CVD and contrast checks with TEAL and OCHRE on PAPER


def figure2(draft, slide):
    import math
    tasks = list(csv.DictReader(open(HERE / "data/figure1_tasks.csv")))
    sims = list(csv.DictReader(open(HERE / "data/figure2_simulations.csv")))
    scores, curated = read_scores()
    sim_score = {sm["rubric_id"]: scores[sm["rubric_id"]] for sm in sims if sm["rubric_id"] != "curated"}
    cur = [scores[i] for i in curated]          # simulation archives "if curated": mean of the curated benchmarks
    sim_score["curated"] = tuple(sum(v[k] for v in cur) / len(cur) for k in range(3))
    vols = {v["task_id"]: v for v in csv.DictReader(open(HERE / "data/figure2_volumes.csv"))}
    # Text sizes in points. Journal: printed at about 6.5 in wide (scale 0.93), so 12 pt prints near 11 pt.
    T = (dict(tick=16, label=15, legend=15, title=22, note=13) if slide else
         dict(tick=13, label=13, legend=12, title=15, note=10.5))
    fs = 26 if slide else 15
    w, h = (13.33, 7.5) if slide else (7.0, 5.4)
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.0, 0.06, 1.0, 0.80] if slide else [0.0, 0.0, 1.0, 1.0])
    lx = lambda b: math.log10(float(b)) - 12          # 0 = 1 TB ... 6 = 1 EB
    ymap = lambda m: (m - 40) / 10                     # y axis spans AI readiness 40% to 80%
    gx = -1.0                                          # column for fields whose volume is not sourced yet
    ax.set_xlim(gx - 2.3, 6.3); ax.set_ylim(-1.0, 4.95 if slide else 4.08); ax.set_aspect("equal"); ax.axis("off")
    for v in (40, 50, 60, 70, 80):
        ax.plot([-1, 6], [ymap(v), ymap(v)], color=GRID, lw=0.8, zorder=1)
        ax.text(-1.12, ymap(v), f"{v:g}%", ha="right", va="center", fontsize=T["tick"], color=MUTED)
    for k, lab in enumerate(("100 GB", "1 TB", "10 TB", "100 TB", "1 PB", "10 PB", "100 PB", "1 EB"), start=-1):
        ax.plot([k, k], [0, 4], color=GRID, lw=0.8, zorder=1)
        ax.text(k, -0.16, lab, ha="center", va="top", fontsize=T["tick"], color=MUTED)
    ax.text(2.5, -0.52, "Archive volume", ha="center", va="top", fontsize=T["title"], color=TEAL, fontweight="bold")
    ax.text(-1.55 if slide else -0.92, 4.72 if slide else 3.8, "AI readiness", ha="left", va="center",
            fontsize=T["title"], color=OCHRE, fontweight="bold")   # journal: inside the empty top of the plot
    r = 0.15
    placed, gutter, pts = [], [], []
    for t in tasks:
        a, b, score = scores[t["task_id"]]
        v = vols.get(t["task_id"], {})
        y = ymap(score) if score is not None else 0
        if v.get("bytes_low"):
            x0 = lx(v["bytes_low"]); x1 = lx(v["bytes_high"]) if v.get("bytes_high") else None
            xp = lx(v["bytes_point"]) if v.get("bytes_point") else ((x0 + x1) / 2 if x1 else x0)
            pts.append((xp, ymap(score), (a, b), v, t, x0, x1, OCHRE, v.get("label_pos", "above")))
        else:
            gutter.append((y, (a, b), t))
    for sm in sims:
        a, b, score = sim_score[sm["rubric_id"]]
        x0 = lx(sm["bytes_low"]); x1 = lx(sm["bytes_high"]) if sm.get("bytes_high") else None
        xp = lx(sm["bytes_point"]) if sm.get("bytes_point") else ((x0 + x1) / 2 if x1 else x0)
        pts.append((xp, ymap(score), (a, b),
                    {"status": "sim_unreleased" if sm["name"] == "Simulation archives" else "sim"}, {"application": sm["label"]}, x0, x1, VIOLET,
                    sm.get("label_pos", "above")))
    def label(x, y, text, color, where, arrow, x_end=None):
        gap = r + 0.08
        if where.startswith("callout"):   # "callout:tx:ty": text at (tx, ty) in axis units, joined to the disk by a leader
            _, tx, ty = where.split(":"); tx, ty = float(tx), float(ty)
            ax.plot([x, tx], [y + (r if ty > y else -r), ty - (0.06 if ty > y else -0.06)], color=MUTED, lw=0.7, zorder=2)
            ax.text(tx, ty, text, ha="center", va="bottom" if ty > y else "top", fontsize=T["label"], color=color)
            return
        spec = {"above": (x, y + gap, "center", "bottom"), "below": (x, y - gap, "center", "top"),
                "left": (x - gap, y, "right", "center"), "right": (x + gap + (0.5 if arrow else 0), y, "left", "center"),
                "end": ((x_end if x_end is not None else x) + 0.12, y, "left", "center")}[where]   # past the range bar
        ax.text(spec[0], spec[1], text, ha=spec[2], va=spec[3], fontsize=T["label"], color=color)
    for x, y, score, v, t, x0, x1, col, where in sorted(pts, key=lambda p: -p[1]):
        if x1:
            ax.plot([x0, x1], [y, y], color=TEAL if col == OCHRE else col, lw=5, alpha=0.35, solid_capstyle="round", zorder=2)
        split_disk(ax, x, y, *score, col, r)
        if v["status"] == "sim_unreleased":
            ax.add_patch(Circle((x, y), r + 0.05, facecolor="none", edgecolor=col, lw=1.2, ls=(0, (2, 2)), zorder=5))
        if v["status"].startswith("lower_bound"):
            ax.annotate("", xy=(x + 0.45, y), xytext=(x + r + 0.02, y), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
        if where != "hidden":   # "hidden": drawn at the same place as another dataset, which carries the label
            label(x, y, v.get("figure2_label") or t["application"], INK if col == OCHRE else col, where,
                  v["status"].startswith("lower_bound"), x1)
    if gutter:   # fields whose volume is not sourced yet sit in a labeled side column
        ax.text(gx - 0.5, 4.42, "volume\nnot sourced", ha="center", va="center", fontsize=T["note"], color=MUTED, linespacing=1.0)
        ax.plot([gx + 0.3, gx + 0.3], [0, 4], color=GRID, lw=1.0, ls=(0, (2, 3)))
    else:
        ax.set_xlim(-2.0, 6.3)
    last = None
    for y, score, t in sorted(gutter, key=lambda g: -g[0]):
        if last is not None and last - y < 0.45:
            y = last - 0.45
        last = y
        split_disk(ax, gx, y, *score, MUTED, r * 0.85)
        ax.text(gx - 0.25, y, t["application"], ha="right", va="center", fontsize=T["label"], color=MUTED)
    # legend row: observations, simulations, estimate range, lower bound
    if slide:     # legend in the band above the plot
        ly, ly2 = 4.72, 4.36
        x0, s1 = 2.75, 2.3
        x2, a2, c2 = -0.9, 2.6, 4.4
        for k, (col, lab) in enumerate(((OCHRE, "observations"), (VIOLET, "simulations"))):
            split_disk(ax, x0 + k * s1, ly, 75, 50, col, r * 0.7)
            ax.text(x0 + 0.2 + k * s1, ly, lab, va="center", fontsize=T["legend"], color=MUTED)
        ax.plot([x2, x2 + 0.4], [ly2, ly2], color=TEAL, lw=5, alpha=0.35, solid_capstyle="round")
        ax.text(x2 + 0.5, ly2, "estimated range", va="center", fontsize=T["legend"], color=MUTED)
        ax.annotate("", xy=(x2 + a2 + 0.35, ly2), xytext=(x2 + a2, ly2), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.4))
        ax.text(x2 + a2 + 0.42, ly2, "at least", va="center", fontsize=T["legend"], color=MUTED)
        ax.add_patch(Circle((x2 + c2 + 0.05, ly2), r * 0.75, facecolor="none", edgecolor=VIOLET, lw=1.2, ls=(0, (2, 2))))
        ax.text(x2 + c2 + 0.25, ly2, "if curated", va="center", fontsize=T["legend"], color=MUTED)
    else:         # journal: legend outside the plot, two centered rows under the axis title
        fig.canvas.draw()
        rend = fig.canvas.get_renderer()
        inv = ax.transData.inverted()
        def width(txt):   # text width in data units
            bb = txt.get_window_extent(rend)
            return inv.transform((bb.x1, 0))[0] - inv.transform((bb.x0, 0))[0]
        def glyph(kind, x, y):
            if kind in ("obs", "sim"):
                split_disk(ax, x + 0.15, y, 75, 50, OCHRE if kind == "obs" else VIOLET, r * 0.7)
            elif kind == "ab":
                split_disk(ax, x + 0.15, y, 100, 50, MUTED, r * 0.7)
            elif kind == "range":
                ax.plot([x, x + 0.3], [y, y], color=TEAL, lw=5, alpha=0.35, solid_capstyle="round")
            elif kind == "least":
                ax.annotate("", xy=(x + 0.35, y), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.4))
            else:
                ax.add_patch(Circle((x + 0.15, y), r * 0.75, facecolor="none", edgecolor=VIOLET, lw=1.2, ls=(0, (2, 2))))
        rows = ((-1.02, (("obs", "observations"), ("sim", "simulations"), ("curated", "if curated"))),
                (-1.34, (("ab", "fill: analysis (left), training (right)"), ("range", "estimated range"), ("least", "at least"))))
        gl, gap, cx = 0.42, 0.4, 2.5                      # glyph width, gap between entries, row center
        for y, items in rows:
            texts = [ax.text(0, y, lab, va="center", fontsize=T["legend"], color=MUTED) for _, lab in items]
            ws = [width(t) for t in texts]
            x = cx - (sum(ws) + gl * len(items) + gap * (len(items) - 1)) / 2
            for (kind, _), t, wd in zip(items, texts, ws):
                glyph(kind, x, y)
                t.set_x(x + gl)
                x += gl + wd + gap
        ax.set_ylim(-1.5, 4.08)
    if slide:
        fig.text(0.02, 0.97, "Where the data are, and how ready they are for AI", fontsize=30, fontfamily="DejaVu Serif",
                 color=INK, va="top")
        fig.text(0.02, 0.012, "Height = AI readiness, the mean of A (analysis, A1-A4) and B (training, B1-B7): the share of each rubric item's elements stated specifically.\n"
                 "Disk: left half filled to A, right half to B. " + LICENSE, fontsize=10, color=MUTED)
    save(fig, "figure2_slide" if slide else "figure2_journal", draft)


def teaser(draft):
    """Teaser: archives are analysis ready; curated datasets are ready for one training task; models are tested on
    generalization; deployment runs a trained model back over the archive. 16:9, reusable on slides and social posts."""
    fig = plt.figure(figsize=(13.33, 7.5))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.set_aspect("equal"); ax.axis("off")
    fig.text(0.5, 0.93, "Analysis ready is not AI ready", ha="center", va="top", fontsize=34, fontfamily="DejaVu Serif", color=INK)
    stations = ((2.9, "archive", TEAL, "Archives", "analysis ready: open, documented,\nreadable in the cloud"),
                (8.0, "datasets", OCHRE, "Curated datasets", "ready for one declared\ntraining task"),
                (13.1, "model", INK, "Trained models", "tested on how\nthey generalize"))
    yc = 5.15
    for x, icon, col, head, sub in stations:
        ax.add_patch(Circle((x, yc), 1.25, facecolor=PAPER, edgecolor=col, lw=2.5, zorder=3))
        ICONS[icon](ax, x, yc, 1.55, col)
        ax.text(x, yc - 1.55, head, ha="center", va="top", fontsize=20, fontweight="bold", color=col)
        ax.text(x, yc - 2.1, sub, ha="center", va="top", fontsize=14, color=MUTED, linespacing=1.25)
    for x0, x1 in ((4.25, 6.65), (9.35, 11.75)):
        ax.add_patch(FancyArrowPatch((x0, yc), (x1, yc), arrowstyle="-|>,head_length=10,head_width=6", lw=2.2, color=MUTED, zorder=2))
    ax.add_patch(FancyArrowPatch((13.1, yc + 1.35), (2.9, yc + 1.35), connectionstyle="arc3,rad=0.18",
                                 arrowstyle="-|>,head_length=10,head_width=6", lw=1.8, color=TEAL, ls=(0, (4, 3)), zorder=2))
    ax.text(8.0, 6.95, "deployment: run the trained model over the whole archive", ha="center", va="center", fontsize=13,
            color=TEAL, style="italic")
    names = (("seismology", "Seismology"), ("weather", "Weather"), ("radar", "Radar"), ("hydrology", "Hydrology"),
             ("oceanography", "Oceans"), ("das", "Fiber sensing"))
    for k, (icon, label) in enumerate(names):
        x = 3.0 + k * 2.0
        ICONS[icon](ax, x, 1.08, 0.7, OCHRE)
        ax.text(x, 0.52, label, ha="center", va="center", fontsize=11, color=MUTED)
    ax.plot([2.2, 13.8], [1.66, 1.66], color=GRID, lw=1.0)
    ax.text(8.0, 1.76, "readiness for training depends on the task, in every discipline", ha="center", va="bottom", fontsize=12, color=MUTED)
    fig.text(0.01, 0.01, "CC BY 4.0 · Denolle et al., JGR: Machine Learning and Computation (in preparation)", ha="left",
             va="bottom", fontsize=8, color=MUTED)
    save(fig, "teaser", draft)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--final", action="store_true", help="omit the DRAFT stamp")
    p.add_argument("--out", type=Path, default=OUT, help="output folder (default: figures/out)")
    p.add_argument("--grades", type=Path, default=GRADES, help="percent grade table for --percent (default: data/figure1_grades.csv)")
    p.add_argument("--percent", action="store_true", help="also draw the earlier five-step percent Figure 1 (figure1_percent_*)")
    args = p.parse_args()
    OUT, GRADES = args.out, args.grades
    for slide in (False, True):
        figure1(not args.final, slide)
        if args.percent:
            figure1_percent(not args.final, slide)
        figure2(not args.final, slide)
        audit(not args.final, slide)
    teaser(not args.final)
    print("\n".join(sorted(f.name for f in OUT.iterdir())))
