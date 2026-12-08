"""Vector icons for the Commentary figures, drawn with matplotlib so they rebuild anywhere.

Each icon is centred at (cx, cy) with width about `s` data units, in one color. Use them on axes
with an equal aspect ratio. Works whether the y axis is inverted or not.
Icons: seismology, weather, radar, hydrology, oceanography, das, archive, datasets, model.
"""
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

PAPER = "#FFFFFF"


def _frame(ax, cx, cy, s):
    sign = -1 if ax.yaxis_inverted() else 1
    return (lambda dx: cx + dx * s), (lambda dy: cy + sign * dy * s), sign


def seismology(ax, cx, cy, s, color, lw=1.8):
    X, Y, _ = _frame(ax, cx, cy, s)
    x = np.linspace(-0.5, 0.5, 400)
    env = np.where(x < -0.22, 0.06, np.exp(-(x + 0.22) * 4.0))
    y = 0.36 * env * np.sin(2 * np.pi * 13 * x)
    ax.plot(X(x), Y(y), color=color, lw=lw, solid_capstyle="round", zorder=5)


def weather(ax, cx, cy, s, color, lw=None):
    X, Y, _ = _frame(ax, cx, cy, s)
    for dx, dy, r in ((-0.2, -0.04, 0.17), (0.03, 0.09, 0.23), (0.23, -0.04, 0.16)):
        ax.add_patch(Circle((X(dx), Y(dy)), r * s, facecolor=color, edgecolor="none", zorder=5))
    ax.add_patch(Polygon([(X(-0.37), Y(-0.21)), (X(0.39), Y(-0.21)), (X(0.39), Y(-0.04)), (X(-0.37), Y(-0.04))],
                         closed=True, facecolor=color, edgecolor="none", zorder=5))


def radar(ax, cx, cy, s, color, lw=1.6):
    X, Y, _ = _frame(ax, cx, cy, s)
    ax.add_patch(Polygon([(X(0), Y(0.12)), (X(-0.32), Y(-0.42)), (X(0.32), Y(-0.42))], closed=True,
                         facecolor=color, alpha=0.22, edgecolor="none", zorder=4))
    for dx0, dx1 in ((-0.44, -0.12), (0.12, 0.44)):
        ax.add_patch(Polygon([(X(dx0), Y(0.17)), (X(dx1), Y(0.17)), (X(dx1), Y(0.27)), (X(dx0), Y(0.27))], closed=True,
                             facecolor=color, edgecolor="none", zorder=5))
    ax.add_patch(Polygon([(X(-0.09), Y(0.11)), (X(0.09), Y(0.11)), (X(0.09), Y(0.33)), (X(-0.09), Y(0.33))], closed=True,
                         facecolor=color, edgecolor="none", zorder=6))
    ax.plot([X(-0.45), X(0.45)], [Y(-0.44), Y(-0.44)], color=color, lw=lw, solid_capstyle="round", zorder=5)


def hydrology(ax, cx, cy, s, color, lw=None):
    X, Y, _ = _frame(ax, cx, cy, s)
    r, c0, tip = 0.27, -0.12, 0.45
    half = np.arccos(r / (tip - c0))                       # tangent points from the tip to the circle
    t = np.linspace(np.pi / 2 - half, np.pi / 2 + half - 2 * np.pi, 80)   # clockwise round the bottom
    pts = [(X(0), Y(tip))] + [(X(r * np.cos(a)), Y(c0 + r * np.sin(a))) for a in t]
    ax.add_patch(Polygon(pts, closed=True, facecolor=color, edgecolor="none", zorder=5))


def oceanography(ax, cx, cy, s, color, lw=2.0):
    X, Y, _ = _frame(ax, cx, cy, s)
    x = np.linspace(-0.45, 0.45, 200)
    for y0 in (0.14, -0.14):
        ax.plot(X(x), Y(y0 + 0.09 * np.sin(2 * np.pi * 1.6 * x + (0 if y0 > 0 else 1.2))), color=color, lw=lw,
                solid_capstyle="round", zorder=5)


def das(ax, cx, cy, s, color, lw=1.6):
    """Fiber-optic bundle: strands fan out from one cable, each ending in a point of light."""
    X, Y, _ = _frame(ax, cx, cy, s)
    ax.plot([X(0), X(0)], [Y(-0.48), Y(-0.18)], color=color, lw=lw * 2.4, solid_capstyle="round", zorder=5)  # cable
    t = np.linspace(0, 1, 40)
    for ex, ey in ((-0.36, 0.22), (-0.2, 0.36), (0.0, 0.42), (0.2, 0.36), (0.36, 0.22)):
        # quadratic curve from the cable top, through a control point above it, to the strand tip
        x = (1 - t) ** 2 * 0 + 2 * (1 - t) * t * (ex * 0.15) + t ** 2 * ex
        y = (1 - t) ** 2 * -0.18 + 2 * (1 - t) * t * 0.12 + t ** 2 * ey
        ax.plot(X(x), Y(y), color=color, lw=lw, solid_capstyle="round", zorder=5)
        ax.add_patch(Circle((X(ex), Y(ey)), 0.065 * s, facecolor=color, edgecolor=PAPER, lw=0.8, zorder=6))
        ax.add_patch(Circle((X(ex), Y(ey)), 0.13 * s, facecolor=color, alpha=0.18, edgecolor="none", zorder=4))


def archive(ax, cx, cy, s, color, lw=1.8):
    """Database cylinder: the archive."""
    X, Y, sign = _frame(ax, cx, cy, s)
    w, h = 0.72 * s, 0.2 * s
    for dy in (0.3, 0.02, -0.26):
        e = Ellipse((X(0), Y(dy)), w, h, facecolor=PAPER if dy == 0.3 else "none", edgecolor=color, lw=lw, zorder=5)
        if dy != 0.3:
            e.set_clip_on(True)
        ax.add_patch(e)
    for dx in (-0.36, 0.36):
        ax.plot([X(dx), X(dx)], [Y(0.3), Y(-0.26)], color=color, lw=lw, zorder=5)


def datasets(ax, cx, cy, s, color, lw=None):
    """Stack of cards: curated datasets."""
    X, Y, _ = _frame(ax, cx, cy, s)
    for k, (dx, dy) in enumerate(((0.1, 0.12), (0.0, 0.0), (-0.1, -0.12))):
        x0, y0 = X(dx - 0.28), min(Y(dy - 0.2), Y(dy + 0.2))
        ax.add_patch(FancyBboxPatch((x0, y0), 0.56 * s, 0.4 * s, boxstyle=f"round,pad=0,rounding_size={0.06 * s}",
                                    facecolor=color if k == 2 else PAPER, edgecolor=color, lw=1.6, zorder=5 + k))


def model(ax, cx, cy, s, color, lw=1.4):
    """Small network: a trained model."""
    X, Y, _ = _frame(ax, cx, cy, s)
    left = [(-0.32, y) for y in (0.3, 0.0, -0.3)]
    mid = [(0.0, y) for y in (0.18, -0.18)]
    right = [(0.32, 0.0)]
    for a, b in ((left, mid), (mid, right)):
        for p in a:
            for q in b:
                ax.plot([X(p[0]), X(q[0])], [Y(p[1]), Y(q[1])], color=color, lw=lw, alpha=0.6, zorder=4)
    for p in left + mid + right:
        ax.add_patch(Circle((X(p[0]), Y(p[1])), 0.085 * s, facecolor=color, edgecolor=PAPER, lw=1.2, zorder=5))


ICONS = {"seismology": seismology, "weather": weather, "radar": radar, "hydrology": hydrology,
         "oceanography": oceanography, "das": das, "archive": archive, "datasets": datasets, "model": model}
