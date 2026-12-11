"""Shared drawings, numbers and settings for Part I, Chapter 4 (soil whose stiffness changes with depth).
Guide pages for this chapter: 66-86 (guide lines 3514-4826). Thesis Sections 4.1-4.2, Eqs 4.1-4.43,
Definitions 4.1-4.2, Propositions 1a, 1b, 2a, 2b, Tables 4.1-4.5, Figs 4.1-4.19.

Every formula that a scene quotes a number from is coded here once:
  * the Boussinesq centreline stresses and the Mayne & Poulos weight (Eq. 4.3, Eq. 4.15),
  * the Gao et al. influence function I0 and its weight (Eq. 4.4, Eqs 4.25-4.26),
  * the depth profile G = G_R (2z/D)^alpha (Eq. 4.27),
  * the Weibull and uniform weights (Eqs 4.35-4.36) with the calibrated constants of Tables 4.2 and 4.3
    (Eqs 4.38, 4.39, 4.41),
  * the equivalent moduli G_eq^base, G_eq^skirt and the factor eta^skirt (Eqs 4.33, 4.34, 4.43).
All "worked here" numbers in the scenes were re-computed with these functions (see notes/PartI_Ch04.md).
"""
import sys
from pathlib import Path
import numpy as np
from scipy import integrate

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 4 — Soil whose stiffness changes with depth"


class C4Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    """Small grey source line, e.g. src('thesis Eq. 4.3 · guide p. 69')."""
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ surface footing formulas (Eqs 4.2-4.4)
def kv_smooth(nu):
    """Eq. 4.2 normalised: K_V / (G D) = 2 / (1 - nu)."""
    return 2 / (1 - nu)


def kv_rough(nu):
    """Spence (1968), thesis Table 3.3: K_V / (G D) = 2 ln(3 - 4 nu) / (1 - 2 nu)."""
    return 2 * np.log(3 - 4 * nu) / (1 - 2 * nu)


def sig_z(zt):
    """Normalised vertical stress below the centre of a uniform circular load (Boussinesq), zt = z/D."""
    zt = np.maximum(zt, 1e-12)
    return 1 - 1 / (1 + (0.5 / zt) ** 2) ** 1.5


def sig_r(zt, nu):
    """Normalised radial stress below the centre (Poulos & Davis 1974), as written in Eq. 4.3."""
    zt = np.maximum(zt, 1e-12)
    q = (0.5 / zt) ** 2 + 1
    return 0.5 + nu - (1 + nu) / q ** 0.5 + 0.5 / q ** 1.5


def w_mayne(zt, nu):
    """Eq. 4.15: Mayne & Poulos weight (sigma_z - 2 nu sigma_r) / (1 - nu^2); it integrates to 1."""
    return (sig_z(zt) - 2 * nu * sig_r(zt, nu)) / (1 - nu ** 2)


def I0(zt, nu):
    """Eq. 4.4: Gao et al. (1992) influence function; rises from 0 at the surface to 1 at depth."""
    t = 2 * np.maximum(zt, 1e-12)
    return 2 / np.pi * np.arctan(t) + ((1 - 2 * nu) * t * np.log((1 + t * t) / (t * t)) - t / (1 + t * t)) / (
        2 * np.pi * (1 - nu))


def w_gao(zt, nu, h=1e-5):
    """Eq. 4.26 (with the guide's correction, d/d z-tilde): the Gao et al. weight dI0/dz~."""
    return (I0(zt + h, nu) - I0(np.maximum(zt - h, 1e-9), nu)) / (zt + h - np.maximum(zt - h, 1e-9))


def G_mayne(G, nu, zmax=200.0):
    """Eq. 4.3: weighted harmonic mean of a profile G(zt)."""
    val = integrate.quad(lambda z: w_mayne(z, nu) / G(z), 1e-9, zmax, limit=400)[0]
    return 1 / val


def G_gao(G, nu, zmax=200.0):
    """Eq. 4.4: weighted arithmetic mean of a profile G(zt)."""
    return integrate.quad(lambda z: G(z) * w_gao(z, nu), 1e-6, zmax, limit=400)[0]


# ------------------------------------------------------------------ the depth profile (Eq. 4.27)
def G_profile(zt, alpha, GR=1.0):
    """Eq. 4.27: G = G_R (2 z / D)^alpha, with zt = z/D; G_R is the value at z = D/2."""
    return GR * (2 * np.maximum(zt, 0.0)) ** alpha


# ------------------------------------------------------------------ the modulus weighting method (Eqs 4.33-4.43)
TABLE_42 = {  # thesis Table 4.2: a1..a6 of Eqs 4.38-4.39 for each base spring
    "v": (0.265, 0.489, 27.3, 5, 0.711, 0.914),
    "q": (0.459, 0.076, 0, 0, 0.069, 0.346),
    "h": (0.269, 0.237, -0.049, 0.988, 0.558, 0.68),
    "m": (0.388, 0.144, 5.10, 4.34, 0.122, 0.549),
    "c": (0.197, 0.19, -0.37, 1, 0, 0),
}
TABLE_43 = {  # thesis Table 4.3: a1..a3 of Eq. 4.41 for each skirt spring
    "v": (2.28, 0.272, 0.720),
    "q": (1.18, 0, 0.877),
    "h": (1.77, 0, 0.791),
    "m": (1.44, 0.23, 0.8),
}


def kappa_hat(spring, LD):
    """Eq. 4.38: Weibull shape. 1 + a1 at a surface footing, practically 1 for any real skirt."""
    a1 = TABLE_42[spring][0]
    return 1 + a1 * np.exp(-1000 * LD)


def lambda_hat(spring, nu, LD):
    """Eq. 4.39: Weibull scale (in diameters)."""
    _, a2, a3, a4, a5, a6 = TABLE_42[spring]
    return a2 + a3 * nu ** a4 + a5 * LD ** a6


def b_hat(spring, nu, LD):
    """Eq. 4.41: end of the uniform skirt weight (in diameters)."""
    a1, a2, a3 = TABLE_43[spring]
    return (a1 + a2 * nu) * LD ** a3


def w_weibull(zt, kappa, lam, LD):
    """Eq. 4.35: Weibull weight below the base, zero above it."""
    x = np.maximum(zt - LD, 0.0)
    w = kappa / lam * (x / lam) ** (kappa - 1) * np.exp(-(x / lam) ** kappa)
    return np.where(zt >= LD, w, 0.0)


def w_uniform(zt, b):
    """Eq. 4.36: uniform weight 1/b from the surface to b."""
    return np.where((zt >= 0) & (zt <= b), 1 / b, 0.0)


def G_base_eq(spring, nu, LD, alpha, GR=1.0, depth=30.0):
    """Eq. 4.33 with the fitted Weibull weight; integrated to 30 D below the base (guide p. 81)."""
    k, lam = kappa_hat(spring, LD), lambda_hat(spring, nu, LD)
    f = lambda z: w_weibull(z, k, lam, LD) / G_profile(z, alpha, GR)  # noqa: E731
    lo = LD if LD > 0 else 1e-9
    return 1 / integrate.quad(f, lo, LD + depth, limit=400)[0]


def G_skirt_eq(spring, nu, LD, alpha, GR=1.0):
    """Eq. 4.34 with the uniform weight: for Eq. 4.27, G_R (2b)^alpha / (1 + alpha)."""
    b = b_hat(spring, nu, LD)
    return GR * (2 * b) ** alpha / (1 + alpha)


def eta_skirt(spring, nu, LD, alpha):
    """Eq. 4.43: eta = G_eq^skirt / G_sk; for Eq. 4.27 this is (b D / L)^alpha (worked in the guide, p. 84)."""
    Gsk = (2 * LD) ** alpha / (1 + alpha)   # average of G_R (2 z/D)^alpha over 0..L, with G_R = 1
    return G_skirt_eq(spring, nu, LD, alpha) / Gsk


# ------------------------------------------------------------------ drawings
def soil_column(x=0.0, top=2.6, depth=5.6, width=2.2, alpha=0.5, n=14, label=True):
    """A soil column whose colour gets darker where G is larger (G = (2z/D)^alpha, depth drawn as 0..2.8 D)."""
    g = VGroup()
    h = depth / n
    Gs = [G_profile((i + 0.5) / n * 2.8, alpha) for i in range(n)]
    Gmax = max(Gs)
    for i, Gi in enumerate(Gs):
        op = 0.15 + 0.75 * Gi / Gmax
        r = Rectangle(width=width, height=h, stroke_width=0, fill_color=SOIL, fill_opacity=op)
        r.move_to([x, top - (i + 0.5) * h, 0])
        g.add(r)
    g.add(Line([x - width / 2, top, 0], [x + width / 2, top, 0], color=SOIL, stroke_width=4))
    return g


def ground(width=8.0, top=0.0, depth=2.8, x0=0.0):
    """A plain block of uniform soil whose surface is at y = top, centred on x0."""
    r = Rectangle(width=width, height=depth, stroke_width=0, fill_color=SOIL, fill_opacity=0.35)
    r.move_to([x0, top - depth / 2, 0])
    return VGroup(r, Line([x0 - width / 2, top, 0], [x0 + width / 2, top, 0], color=SOIL, stroke_width=4))


def layer_stack(x, top, heights, Gs, width=2.4, Gmax=None, labels=True, size=22):
    """Horizontal soil layers with their G written inside; darker = stiffer."""
    Gmax = Gmax or max(Gs)
    g = VGroup()
    y = top
    for hgt, Gi in zip(heights, Gs):
        r = Rectangle(width=width, height=hgt, stroke_color=SOIL, stroke_width=1.5, fill_color=SOIL,
                      fill_opacity=0.15 + 0.7 * Gi / Gmax).move_to([x, y - hgt / 2, 0])
        g.add(r)
        if labels:
            g.add(T(f"G = {Gi:g}", size=size, color=INK).move_to(r))
        y -= hgt
    return g


def series_springs(start, n=3, length=3.0, colors=None, widths=None):
    """n springs end to end (vertical, going down): they share the force, their flexibilities add."""
    s = np.array(start, dtype=float)
    seg = length / n
    g = VGroup()
    for i in range(n):
        c = (colors or [GOLD] * n)[i]
        w = (widths or [0.18] * n)[i]
        g.add(spring(s + DOWN * i * seg, s + DOWN * (i + 1) * seg, coils=4, width=w, color=c))
        g.add(Dot(s + DOWN * (i + 1) * seg, radius=0.05, color=MUTED))
    return g


def parallel_springs(start, n=3, length=2.4, gap=0.7, colors=None, widths=None):
    """n springs side by side between two plates: they share the displacement, their stiffnesses add."""
    s = np.array(start, dtype=float)
    span = gap * (n - 1)
    top = Line(s + LEFT * (span / 2 + 0.3), s + RIGHT * (span / 2 + 0.3), color=INK, stroke_width=5)
    bot = Line(s + DOWN * length + LEFT * (span / 2 + 0.3), s + DOWN * length + RIGHT * (span / 2 + 0.3),
               color=INK, stroke_width=5)
    g = VGroup(top, bot)
    for i in range(n):
        c = (colors or [GOLD] * n)[i]
        w = (widths or [0.15] * n)[i]
        x = -span / 2 + i * gap
        g.add(spring(s + RIGHT * x, s + RIGHT * x + DOWN * length, coils=4, width=w, color=c))
    return g


def weight_axes(x_range=(0, 3, 1), y_range=(0, 1.5, 0.5), x_length=5.0, y_length=3.2, xlab=r"\tilde z = z/D",
                ylab=r"w"):
    """Axes for a weight function against normalised depth."""
    ax = Axes(x_range=list(x_range), y_range=list(y_range), x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=22),
              x_axis_config=dict(numbers_to_include=np.arange(x_range[0], x_range[1] + 1e-9, x_range[2])),
              y_axis_config=dict(numbers_to_include=np.arange(y_range[0], y_range[1] + 1e-9, y_range[2])))
    xl = Tex_(xlab, size=26, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.35)
    yl = Tex_(ylab, size=26, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, xl, yl)
