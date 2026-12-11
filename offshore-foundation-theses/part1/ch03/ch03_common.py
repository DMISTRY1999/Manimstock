"""Shared drawings, numbers and settings for Part I, Chapter 3 (linear elastic soil: oxCaisson-LE).

Guide pages for this chapter: 50-65 (guide lines 2433-3513). Thesis Sections 3.1-3.4, Eqs 3.1-3.30,
Definitions 3.1-3.2, Tables 3.1-3.5, Figs 3.1-3.12.

The fitted formulas (Eqs 3.11-3.25) are coded here once, so every scene that quotes a number
computes it from the same place. All "worked here" numbers in the scenes were re-computed with these
functions (see the notes, notes/PartI_Ch03.md).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 3 — Linear elastic soil: oxCaisson-LE"


class C3Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    """Small grey source line, e.g. src('thesis Eq. 3.1 · guide p. 51')."""
    return T(text, size=size, color=MUTED)


def eq_label(num, size=22, color=MUTED):
    """'(3.1)'-style equation number."""
    return T(f"({num})", size=size, color=color)


def matrix_tex(rows, size=34, color=INK, h_buff=0.75, v_buff=0.6):
    """A Manim Matrix of LaTeX strings."""
    m = Matrix(rows, h_buff=h_buff, v_buff=v_buff,
               element_to_mobject=lambda s: MathTex(s, font_size=size, color=color))
    m.get_brackets().set_color(color)
    return m


# ------------------------------------------------------------------ the fitted formulas (thesis Eqs 3.11-3.25)
def h1(a, nu, x):
    """Eq. 3.11: (a1 + a2 nu) * (1 - (a3 + a4 nu) x / ((a5 + a6 nu) x + 1)), x = L/D."""
    a1, a2, a3, a4, a5, a6 = a
    return (a1 + a2 * nu) * (1 - (a3 + a4 * nu) * x / ((a5 + a6 * nu) * x + 1))


def h2(k0, a, nu, x):
    """Eq. 3.18: k0 * (1 - (a1 + a2 nu) x / ((a3 + a4 nu) x + 1))."""
    a1, a2, a3, a4 = a
    return k0 * (1 - (a1 + a2 * nu) * x / ((a3 + a4 * nu) * x + 1))


def h3(k0, a, nu, x):
    """Eq. 3.19: k0 + (a1 + a2 / (1 - nu)) * (1 - 1 / (a3 x + 1))."""
    a1, a2, a3 = a
    return k0 + (a1 + a2 / (1 - nu)) * (1 - 1 / (a3 * x + 1))


SKIRT = {  # Eqs 3.12-3.17 (normalised: v, h by G; q, m by G D^2; ch, cm by G D)
    "v": (10.8, 14.4, 4.2, 5.2, 5, 5.8),
    "q": (10.7, 0, 10.4, 0, 14.9, 0),
    "h": (23.3, 7.6, 10.5, -8.9, 12.2, -10.5),
    "chA": (-170, -20, 360, -470, 387, -500),   # slope A of k_ch = A z/L + B
    "chB": (51, -8.7, 71, -80.4, 80.5, -87),     # intercept B
    "m": (3.8, 1.6, 9.55, -3, 13.4, -6.8),
    "cm": (-2.4, 8.8, 21, -27.4, 21, -26.5),
}


def k0s(nu):
    """Thesis Table 3.3: rigid circular surface footing on an elastic half-space."""
    return dict(v=2 * np.log(3 - 4 * nu) / (1 - 2 * nu), h=4 / (2 - nu), m=1 / (3 * (1 - nu)), q=2 / 3,
                c=0.185 / (1 - nu) - 0.37)


def skirt_springs(nu, x):
    return {k: h1(a, nu, x) for k, a in SKIRT.items()}


def base_springs(nu, x):
    k0 = k0s(nu)
    return dict(v=h2(k0["v"], (5, -5.5, 9, -9.5), nu, x),
                q=h2(k0["q"], (12.2, 0, 28.2, 0), nu, x),
                h=h2(k0["h"], (5.3, 6.7, 9.6, 8.4), nu, x),
                ch=h3(k0["c"], (-0.9, -0.02, 2.7), nu, x),
                m=h3(k0["m"], (0.01, -0.15, 12), nu, x),
                cm=h3(k0["c"], (0.52, -0.314, 25.7), nu, x))


def global_stiffness(nu, x):
    """Eqs 3.4-3.9 with D = 1, L = x: constant skirt springs except the linear k_ch.
    Returns KV/GD, KQ/GD^3, KH/GD, KM/GD^3, KCH/GD^2, KCM/GD^2 and KC = average."""
    s, b, L = skirt_springs(nu, x), base_springs(nu, x), x
    A, B = s["chA"], s["chB"]
    int_ch = L * (A / 2 + B)            # integral of (A z/L + B) dz over 0..L
    int_zch = L ** 2 * (A / 3 + B / 2)  # integral of z (A z/L + B) dz
    KV = s["v"] * L + b["v"]
    KQ = s["q"] * L + b["q"]
    KH = s["h"] * L + b["h"]
    KM = (s["h"] * L ** 3 / 3 + s["m"] * L - int_zch - s["cm"] * L ** 2 / 2
          + b["h"] * L ** 2 + b["m"] - (b["ch"] + b["cm"]) * L)
    KCH = int_ch - s["h"] * L ** 2 / 2 + b["ch"] - b["h"] * L
    KCM = s["cm"] * L - s["h"] * L ** 2 / 2 + b["cm"] - b["h"] * L
    return dict(KV=KV, KQ=KQ, KH=KH, KM=KM, KCH=KCH, KCM=KCM, KC=(KCH + KCM) / 2)


# ------------------------------------------------------------------ drawings
def ground(width=13.0, top=0.0, depth=4.4, x0=0.0):
    """Flat seabed with a soil block underneath."""
    soil = Rectangle(width=width, height=depth, fill_color=SOIL_DARK, fill_opacity=0.55, stroke_width=0)
    soil.move_to([x0, top - depth / 2, 0])
    line = Line([x0 - width / 2, top, 0], [x0 + width / 2, top, 0], color=SOIL, stroke_width=4)
    return VGroup(soil, line)


def ring_stack(top=(0, 2.0, 0), L=3.6, n=9, D=2.0, color=STEEL):
    """A caisson cut into horizontal rings (the 3DFE soil rings of guide p. 57), drawn as ellipses."""
    t = np.array(top, dtype=float)
    rings = VGroup()
    for y in np.linspace(0.2, L, n):
        rings.add(Ellipse(width=D, height=0.3 * D * 0.5, color=color, stroke_width=2).move_to(t + DOWN * y))
    sl = Line(t + LEFT * D / 2, t + LEFT * D / 2 + DOWN * L, color=color, stroke_width=4)
    sr = Line(t + RIGHT * D / 2, t + RIGHT * D / 2 + DOWN * L, color=color, stroke_width=4)
    lid = Ellipse(width=D, height=0.3 * D * 0.5, color=color, fill_color=color, fill_opacity=0.35, stroke_width=3)
    lid.move_to(t)
    return VGroup(lid, sl, sr, rings)


def spring_column(top=(0, 2.0, 0), L=3.6, n=7, w=1.4, color=STEEL, base=True, kh_color=GOLD):
    """Side view of the Winkler caisson: a rigid line with horizontal springs on both sides and a base spring.
    Returns VGroup(axis, slices, springs, base_spring, rp)."""
    t = np.array(top, dtype=float)
    axis = Line(t, t + DOWN * L, color=GOLD, stroke_width=3)
    ys = np.linspace(0.3, L - 0.2, n)
    slices = VGroup(*[Line(t + DOWN * y + LEFT * w / 2, t + DOWN * y + RIGHT * w / 2, color=color, stroke_width=5)
                      for y in ys])
    springs = VGroup()
    for y in ys:
        springs.add(spring(t + DOWN * y + RIGHT * w / 2, t + DOWN * y + RIGHT * (w / 2 + 0.9), coils=4,
                           width=0.08, color=kh_color))
        springs.add(spring(t + DOWN * y + LEFT * w / 2, t + DOWN * y + LEFT * (w / 2 + 0.9), coils=4,
                           width=0.08, color=kh_color))
    bs = VGroup()
    if base:
        bs.add(spring(t + DOWN * L, t + DOWN * (L + 0.8), coils=4, width=0.13, color=ORANGE))
        bs.add(Line(t + DOWN * (L + 0.8) + LEFT * 0.35, t + DOWN * (L + 0.8) + RIGHT * 0.35, color=ORANGE,
                    stroke_width=4))
    rp = Dot(t, color=GOLD, radius=0.08)
    return VGroup(axis, slices, springs, bs, rp)


def fit_axes(x_range=(0, 2.0, 0.5), y_range=(0, 15, 5), x_length=6.0, y_length=3.6, xlab="L/D", ylab="k"):
    """Axes for plotting a spring against L/D."""
    ax = Axes(x_range=list(x_range), y_range=list(y_range), x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=22),
              x_axis_config=dict(numbers_to_include=np.arange(x_range[0], x_range[1] + 1e-9, x_range[2])),
              y_axis_config=dict(numbers_to_include=np.arange(y_range[0], y_range[1] + 1e-9, y_range[2])))
    xl = Tex_(xlab, size=28, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.35)
    yl = Tex_(ylab, size=28, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, xl, yl)
