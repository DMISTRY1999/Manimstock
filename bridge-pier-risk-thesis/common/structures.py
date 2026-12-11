"""Reusable drawings, signals and tables for the bridge-pier lecture series (Chapter 2 onwards)."""
from __future__ import annotations

import numpy as np
from manim import *  # noqa: F401,F403
from scipy.stats import norm

from .lecture import ACCENT, BLUE_C, CONCRETE, GREEN_C, INK, MUTED, PURPLE_C, RED_C  # noqa: F401


# ----------------------------------------------------------------------------
# Backbone, bent column
def pier_backbone(d, dy=1.0, vy=1.0, dp=3.0, vp=1.18, dc=6.0, vc=0.85):
    """Smooth illustrative pushover backbone V(d) of an RC pier."""
    d = float(d)
    if d <= dy:
        return vy * (1.6 * d / dy - 0.6 * (d / dy) ** 2) if d < dy else vy
    if d <= dp:
        s = (d - dy) / (dp - dy)
        return vy + (vp - vy) * (2 * s - s * s)
    s = (d - dp) / (dc - dp)
    return vp - (vp - vc) * s ** 1.6


def bent_column(base, h, w, tip, color=CONCRETE):
    n = 24
    left, right = [], []
    for i in range(n + 1):
        s = i / n
        dx = tip * (3 * s**2 - s**3) / 2
        left.append(base + np.array([dx - w / 2, s * h, 0]))
        right.append(base + np.array([dx + w / 2, s * h, 0]))
    return Polygon(*(left + right[::-1]), stroke_color=INK, fill_color=color, fill_opacity=0.85,
                   stroke_width=2)


def bridge_elevation(n_spans=3, span=2.6, h=1.8, deck_t=0.22, pier_w=0.26, color=CONCRETE):
    """Simple side elevation: deck segments on single piers. Returns (group, deck_list, pier_list)."""
    decks, piers = VGroup(), VGroup()
    x0 = -n_spans * span / 2
    for i in range(n_spans):
        d = Rectangle(width=span - 0.06, height=deck_t, fill_color=color, fill_opacity=0.9,
                      stroke_color=INK, stroke_width=1.5).move_to([x0 + (i + 0.5) * span, h + deck_t / 2, 0])
        decks.add(d)
    for i in range(1, n_spans):
        p = Rectangle(width=pier_w, height=h, fill_color=color, fill_opacity=0.85, stroke_color=INK,
                      stroke_width=1.5).move_to([x0 + i * span, h / 2, 0])
        piers.add(p)
    abut = VGroup(*[Polygon([x, 0, 0], [x + s * 0.6, 0, 0], [x + s * 0.6, h, 0], [x, h, 0],
                            fill_color=MUTED, fill_opacity=0.5, stroke_width=1)
                    for x, s in [(x0, -1), (-x0, 1)]])
    gl = Line([x0 - 0.8, 0, 0], [-x0 + 0.8, 0, 0], color=MUTED)
    return VGroup(gl, abut, piers, decks), decks, piers


# ----------------------------------------------------------------------------
# Signals and SDOF response
def sdof_response(p_func, Tn=1.0, xi=0.0, t_end=6.0, dt=0.002):
    """RK4 integration of u'' + 2 xi wn u' + wn^2 u = wn^2 p(t) (p = static displacement)."""
    wn = 2 * np.pi / Tn
    t = np.arange(0, t_end + dt, dt)
    u = np.zeros_like(t)
    v = x = 0.0

    def acc(tt, xx, vv):
        return wn**2 * (p_func(tt) - xx) - 2 * xi * wn * vv
    for i in range(1, len(t)):
        tt = t[i - 1]
        k1x, k1v = v, acc(tt, x, v)
        k2x, k2v = v + dt / 2 * k1v, acc(tt + dt / 2, x + dt / 2 * k1x, v + dt / 2 * k1v)
        k3x, k3v = v + dt / 2 * k2v, acc(tt + dt / 2, x + dt / 2 * k2x, v + dt / 2 * k2v)
        k4x, k4v = v + dt * k3v, acc(tt + dt, x + dt * k3x, v + dt * k3v)
        x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        u[i] = x
    return t, u


def eq_envelope(t, t1=2.0, t2=8.0, c=0.35):
    return np.where(t < t1, (t / t1) ** 2, np.where(t < t2, 1.0, np.exp(-c * (t - t2))))


def ground_motion(t, seed=1, fmin=0.3, fmax=8.0, n=80, t1=2.0, t2=8.0, c=0.35):
    """Synthetic accelerogram (normalised to peak 1): modulated sum of random sinusoids."""
    rng = np.random.default_rng(seed)
    w = np.zeros_like(t)
    for _ in range(n):
        f = rng.uniform(fmin, fmax)
        w += rng.normal(0, 1) * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi))
    a = eq_envelope(t, t1, t2, c) * w
    return a / np.max(np.abs(a))


def sdof_peak_acc(ag, dt, T, xi=0.05):
    """Peak pseudo-acceleration of a linear SDOF (Newmark average acceleration)."""
    wn = 2 * np.pi / T
    m, c, k = 1.0, 2 * xi * wn, wn**2
    gamma, beta = 0.5, 0.25
    u = v = 0.0
    a = -ag[0]
    kh = k + gamma / (beta * dt) * c + m / (beta * dt * dt)
    A = m / (beta * dt) + gamma / beta * c
    B = m / (2 * beta) + dt * (gamma / (2 * beta) - 1) * c
    umax = 0.0
    for i in range(len(ag) - 1):
        dp = -(ag[i + 1] - ag[i]) + A * v + B * a
        du = dp / kh
        dv = gamma / (beta * dt) * du - gamma / beta * v + dt * (1 - gamma / (2 * beta)) * a
        da = du / (beta * dt * dt) - v / (beta * dt) - a / (2 * beta)
        u += du
        v += dv
        a += da
        umax = max(umax, abs(u))
    return wn**2 * umax


def response_spectrum(ag, dt, periods, xi=0.05):
    return np.array([sdof_peak_acc(ag, dt, T, xi) for T in periods])


# ----------------------------------------------------------------------------
# Probability helpers
def lognorm_cdf(x, median, beta):
    x = np.maximum(np.asarray(x, dtype=float), 1e-12)
    return norm.cdf(np.log(x / median) / beta)


def lognorm_pdf(x, median, beta):
    x = np.maximum(np.asarray(x, dtype=float), 1e-12)
    return norm.pdf(np.log(x / median) / beta) / (x * beta)


# ----------------------------------------------------------------------------
# Tables
def table(rows, col_w=None, size=20, header_color=ACCENT, row_h=None, line_color=MUTED,
          colors=None, align="center"):
    """Simple table of Text cells. rows: list of lists of strings (first row = header).
    colors: optional dict {(r, c): color}. Returns VGroup(grid, cells) with .cells[r][c]."""
    colors = colors or {}
    cells = []
    for r, row in enumerate(rows):
        cr = []
        for c, s in enumerate(row):
            col = colors.get((r, c), header_color if r == 0 else INK)
            if str(s) == "":
                # empty cell: an invisible anchor, so .cells[r][c] still has a position
                t = Dot(radius=0.01).set_opacity(0)
            else:
                t = Text(str(s), font_size=size, color=col, weight=BOLD if r == 0 else NORMAL,
                         line_spacing=0.8)
            cr.append(t)
        cells.append(cr)
    ncol = max(len(r) for r in rows)
    if col_w is None:
        col_w = [max(cells[r][c].width for r in range(len(rows)) if c < len(cells[r])) + 0.35
                 for c in range(ncol)]
    hs = [max(t.height for t in cr) + 0.25 for cr in cells]
    if row_h:
        hs = [max(h, row_h) for h in hs]
    W, H = sum(col_w), sum(hs)
    grid = VGroup()
    y = H / 2
    for r, cr in enumerate(cells):
        x = -W / 2
        for c, t in enumerate(cr):
            if t.width > col_w[c] - 0.15:
                t.scale_to_fit_width(col_w[c] - 0.15)
            cx = x + col_w[c] / 2
            if align == "left" and c == 0:
                t.move_to([x + 0.1 + t.width / 2, y - hs[r] / 2, 0])
            else:
                t.move_to([cx, y - hs[r] / 2, 0])
            x += col_w[c]
        y -= hs[r]
        grid.add(Line([-W / 2, y, 0], [W / 2, y, 0], color=line_color, stroke_width=1 if r else 2))
    grid.add(Line([-W / 2, H / 2, 0], [W / 2, H / 2, 0], color=line_color, stroke_width=2))
    tab = VGroup(grid, VGroup(*[VGroup(*cr) for cr in cells]))
    tab.cells = cells
    return tab
