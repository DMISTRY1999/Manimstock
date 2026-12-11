"""Shared drawings, numbers and settings for Part I, Chapter 6 (small-strain, non-linear elastic soil:
oxCaisson-NLE). Guide pages 91-104 (guide lines 4994-5718). Thesis Sections 6.1-6.4, Definitions 6.1-6.2,
Eqs 6.1-6.14, Tables 6.1-6.3, Figs 6.1-6.11, Appendix A.2.

Everything a scene quotes a number from is coded here once:
  * the stiffness degradation laws (Eq. 6.1 Hardin & Drnevich, Eq. 6.2 Darendeli, Eq. 6.8 3D form),
  * Bransby's power law and the p-y scaling (Eqs 6.3-6.5),
  * the stress and strain invariants (Eqs 6.6-6.7) and the triaxial / simple-shear conversions (App. A.2),
  * the equivalent deviatoric strain (Definition 6.2) and the non-linear spring (Eqs 6.9-6.12),
  * the fitted scaling factors beta (Eqs 6.13-6.14 with Tables 6.2-6.3),
  * a small "mini oxCaisson-NLE" (our own, for illustration): the Chapter 3 springs of a rigid caisson, each
    softened with Eq. 6.10, giving global load-displacement curves. The thesis's own validation (Fig. 6.11) is
    against 3DFE; our curves are NOT thesis results and are labelled "our calculation" on screen.

All numbers in the scenes and in notes/PartI_Ch06.md come from these functions.
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
sys.path.insert(0, str(HERE.parents[1] / "ch03"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403
from ch03_common import skirt_springs, base_springs, global_stiffness, h1, SKIRT  # noqa: E402,F401

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 6 — Non-linear elastic soil: oxCaisson-NLE"


class C6Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    """Small grey source line under a figure."""
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Eqs 6.1, 6.2, 6.8: stiffness degradation
def deg(x, kappa=1.0):
    """G/G0 = 1 / (1 + x^kappa), x = strain / reference strain (Eq. 6.2; kappa = 1 is Eq. 6.1; Eq. 6.8 in 3D)."""
    x = np.abs(np.asarray(x, dtype=float))
    return 1.0 / (1.0 + x ** kappa)


def G_ratio(strain, ref, kappa=1.0):
    return deg(np.asarray(strain, dtype=float) / ref, kappa)


def tau_over_G0ref(x, kappa=1.0):
    """Normalised stress tau/(G0 gamma_ref) = x / (1 + x^kappa) (worked here from Eq. 6.2)."""
    x = np.asarray(x, dtype=float)
    return x / (1 + x ** kappa)


def tangent_ratio(x, kappa=1.0):
    """Tangent modulus over G0: d tau / d gamma / G0 = (1 + (1 - kappa) x^kappa) / (1 + x^kappa)^2."""
    x = np.asarray(x, dtype=float)
    return (1 + (1 - kappa) * x ** kappa) / (1 + x ** kappa) ** 2


def log_slope(x, kappa):
    """d(G/G0)/d(ln x) = -kappa x^kappa / (1 + x^kappa)^2; equals -kappa/4 at x = 1 (worked here)."""
    return -kappa * x ** kappa / (1 + x ** kappa) ** 2


# ------------------------------------------------------------------ Eqs 6.3-6.5: Bransby's power law and p-y
def bransby_q(eps, a, b):
    """Eq. 6.3: q = a eps_q^b."""
    return a * np.asarray(eps, dtype=float) ** b


def py_from_lab(y_over_D, a, b, beta):
    """Eq. 6.5: p/D = a (y/D / beta)^b (Bransby's convention: y/D = beta eps_q)."""
    return a * (np.asarray(y_over_D, dtype=float) / beta) ** b


# ------------------------------------------------------------------ Eqs 6.6-6.7 and Appendix A.2
def deviator(t):
    t = np.asarray(t, dtype=float)
    return t - np.trace(t) / 3 * np.eye(3)


def von_mises(sig):
    """Eq. 6.6: q = sqrt(3 J2), J2 = s_ij s_ij / 2."""
    s = deviator(sig)
    return np.sqrt(3 * 0.5 * np.sum(s * s))


def eps_q(eps):
    """Eq. 6.7: eps_q = sqrt(4 J2e / 3), J2e = e_ij e_ij / 2 (tensor strains, eps_xy = gamma_xy / 2)."""
    e = deviator(eps)
    return np.sqrt(4 / 3 * 0.5 * np.sum(e * e))


def eps_q_triaxial(ea, er):
    return 2 / 3 * abs(ea - er)


def eps_q_simple_shear(gamma):
    return abs(gamma) / np.sqrt(3)


def rotate_strain(eps, angle):
    """Strain tensor seen in axes turned by angle (radians) about z."""
    c, s = np.cos(angle), np.sin(angle)
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    return R.T @ np.asarray(eps, dtype=float) @ R


# ------------------------------------------------------------------ Eqs 6.13-6.14 with Tables 6.2-6.3
TABLE_62 = {  # Eq. 6.13: (a1, a2, a3), (a4, a5, a6), (a7, a8, a9)
    ("v", "skirt"): ((0.066, 0.072, 0.032), (0.158, 0.252, 0.82), (7.63, -1.17, -6.16)),
    ("q", "skirt"): ((0.367, 0, 0.424), (0.141, 0, 1.25), (3.04, 0, 6.01)),
    ("h", "skirt"): ((0.038, -0.028, 0.116), (-0.125, 0.316, 1.22), (2.13, 1.03, 2.21)),
    ("v", "base"): ((0.092, -0.041, 0.1), (0.062, -0.076, 0.351), (5.99, 5.40, -4.04)),
    ("q", "base"): ((0.371, 0, 0.271), (0.228, 0, 0.379), (8.97, 0, 5.03)),
    ("h", "base"): ((0.04, 0.007, 0.35), (-0.035, 0.238, 0.762), (2.96, 2.09, 4.85)),
}
TABLE_63 = {  # Eq. 6.14: a1..a6
    ("m", "skirt"): (0.402, 0.005, 0.379, 0.13, 0.007, -0.05),
    ("m", "base"): (0.323, -0.157, 0.142, 0.265, 0.22, 0.33),
}
BETA_C = 1000.0   # coupling springs (guide p. 99)


def beta1(a, nu, kappa, x):
    """Eq. 6.13: (a1 + a2 nu + a3 k) + (a4 + a5 nu + a6 k) / ((a7 + a8 nu + a9 k) x + 1)."""
    (a1, a2, a3), (a4, a5, a6), (a7, a8, a9) = a
    return (a1 + a2 * nu + a3 * kappa) + (a4 + a5 * nu + a6 * kappa) / ((a7 + a8 * nu + a9 * kappa) * x + 1)


def beta2(a, nu, kappa, x):
    """Eq. 6.14: (a1 + a2 nu + a3 k) + (a4 + a5 nu + a6 k) x."""
    a1, a2, a3, a4, a5, a6 = a
    return (a1 + a2 * nu + a3 * kappa) + (a4 + a5 * nu + a6 * kappa) * x


def beta(mode, where, nu, kappa, x):
    """Scaling factor for spring `mode` (v, q, h, m) on the skirt or the base. x = L/D."""
    if mode == "m":
        return beta2(TABLE_63[(mode, where)], nu, kappa, x)
    return beta1(TABLE_62[(mode, where)], nu, kappa, x)


def half_stiffness_disp(eref, b):
    """Normalised displacement (or rotation) at which a spring keeps half its stiffness: eps_ref / beta."""
    return eref / b


# ------------------------------------------------------------------ Definition 6.2 and Eqs 6.9-6.12
def eps_eq(b, disp_norm):
    return b * np.abs(disp_norm)


def chi_ratio(b, disp_norm, eref, kappa):
    """Eq. 6.9: chi / chi_LE = 1 / (1 + (eps_eq / eps_ref)^kappa)."""
    return deg(eps_eq(b, disp_norm) / eref, kappa)


def kv_skirt_LE(nu, x):
    """Eq. 6.11 (= Eq. 3.12 with G = G0), normalised by G0."""
    return h1(SKIRT["v"], nu, x)


# ------------------------------------------------------------------ our mini oxCaisson-NLE (illustration)
def nle_vertical(s_over_D, nu=0.2, x=0.5, eref=0.0005, kappa=0.7):
    """Rigid caisson, pure settlement s (D = 1, G0 = 1). Every skirt slice and the base settle by s, so
    V = k_v^skirt(s) L s + k_v^base(s) s, each spring softened with Eq. 6.10. Returns V/(G0 D^2)."""
    s = np.asarray(s_over_D, dtype=float)
    sk, bs = skirt_springs(nu, x), base_springs(nu, x)
    out = bs["v"] * chi_ratio(beta("v", "base", nu, kappa, x), s, eref, kappa) * s
    if x > 0:
        out = out + sk["v"] * x * chi_ratio(beta("v", "skirt", nu, kappa, x), s, eref, kappa) * s
    return out


def nle_torsion(theta, nu=0.2, x=0.5, eref=0.0005, kappa=0.7):
    """Rigid caisson, pure twist theta. T/(G0 D^3) = k_q^skirt(theta) L theta + k_q^base(theta) theta."""
    th = np.asarray(theta, dtype=float)
    sk, bs = skirt_springs(nu, x), base_springs(nu, x)
    out = bs["q"] * chi_ratio(beta("q", "base", nu, kappa, x), th, eref, kappa) * th
    if x > 0:
        out = out + sk["q"] * x * chi_ratio(beta("q", "skirt", nu, kappa, x), th, eref, kappa) * th
    return out


def nle_lateral(S, nu=0.2, x=0.5, eref=0.0005, kappa=0.7, coupling=True):
    """Rigid caisson, pure lateral translation S with no rotation (thesis Table 3.1 boundary conditions).
    Returns (H/(G0 D^2), M/(G0 D^3)) at the reference point. Every slice moves by S. The coupling springs use
    beta_c = 1000 (so they vanish almost at once) unless coupling=False, which drops them entirely."""
    S = np.asarray(S, dtype=float)
    sk, bs = skirt_springs(nu, x), base_springs(nu, x)
    L = x
    fh_s = chi_ratio(beta("h", "skirt", nu, kappa, x), S, eref, kappa) if L > 0 else 0
    fh_b = chi_ratio(beta("h", "base", nu, kappa, x), S, eref, kappa)
    fc = chi_ratio(BETA_C, S, eref, kappa) if coupling else 0 * S
    H = sk["h"] * L * fh_s * S + bs["h"] * fh_b * S
    int_ch = L * (sk["chA"] / 2 + sk["chB"])
    M = (-sk["h"] * L ** 2 / 2 * fh_s + int_ch * fc - bs["h"] * L * fh_b + bs["ch"] * fc) * S
    return H, M


def nle_rotation(theta, nu=0.2, x=0.5, eref=0.0005, kappa=0.7, n=200, with_H=False):
    """Rigid caisson, pure rotation theta about the lid centre with no lid translation (thesis Table 3.1). A skirt
    slice at depth z moves sideways by -z theta, so its h spring softens with its own displacement z theta
    (numerical integral); the base h spring softens with L theta; the m springs with theta. The coupling springs
    use beta_c = 1000 with theta as their displacement measure (our choice: the guide does not say which
    displacement the coupling springs use). At theta -> 0 this returns exactly the Chapter 3 K_M (and K_CM).
    Returns M/(G0 D^3), or (M, H/(G0 D^2)) with with_H=True."""
    th = np.atleast_1d(np.asarray(theta, dtype=float))
    sk, bs = skirt_springs(nu, x), base_springs(nu, x)
    L = x
    bh_s, bm_s = beta("h", "skirt", nu, kappa, x), beta("m", "skirt", nu, kappa, x)
    bh_b, bm_b = beta("h", "base", nu, kappa, x), beta("m", "base", nu, kappa, x)
    A, B = sk["chA"], sk["chB"]
    Ms, Hs = [], []
    for t in th:
        fc = float(chi_ratio(BETA_C, t, eref, kappa))
        M = H = 0.0
        if L > 0:
            z = (np.arange(n) + 0.5) / n * L
            dz = L / n
            fh = chi_ratio(bh_s, z * t, eref, kappa)
            M += np.sum(sk["h"] * fh * z ** 2) * dz * t
            H += -np.sum(sk["h"] * fh * z) * dz * t
            M += sk["m"] * L * float(chi_ratio(bm_s, t, eref, kappa)) * t
            int_zch = np.sum(z * (A * z / L + B)) * dz
            M += (-int_zch - sk["cm"] * L ** 2 / 2) * fc * t
            H += sk["cm"] * L * fc * t
        fhb = float(chi_ratio(bh_b, L * t, eref, kappa))
        M += bs["h"] * fhb * L ** 2 * t - bs["h"] * 0 + bs["m"] * float(chi_ratio(bm_b, t, eref, kappa)) * t
        M += -(bs["ch"] + bs["cm"]) * L * fc * t
        H += -bs["h"] * fhb * L * t + bs["cm"] * fc * t
        Ms.append(M)
        Hs.append(H)
    Ms, Hs = np.array(Ms), np.array(Hs)
    if np.ndim(theta) == 0:
        Ms, Hs = Ms[0], Hs[0]
    return (Ms, Hs) if with_H else Ms


def linear_lateral(nu=0.2, x=0.5):
    g = global_stiffness(nu, x)
    return g["KH"], g["KM"]


# ------------------------------------------------------------------ drawings
def log_axes(x_range, y_range=(0, 1.0, 0.25), x_length=7.5, y_length=3.8, xlab="x", ylab="y", y_numbers=True):
    """Axes whose x is log10 of the quantity (x_range in log10 units), with 10^e labels."""
    ax = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20),
              x_axis_config=dict(include_numbers=False), y_axis_config=dict(include_numbers=y_numbers))
    nums = VGroup(*[MathTex(f"10^{{{int(e)}}}", font_size=20, color=MUTED).next_to(ax.c2p(e, y_range[0]), DOWN,
                                                                                   buff=0.12)
                    for e in np.arange(x_range[0], x_range[1] + 0.01, 1)])
    xl = MathTex(xlab, font_size=26, color=INK).next_to(nums, DOWN, buff=0.15)
    yl = MathTex(ylab, font_size=26, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, nums, xl, yl)


def lin_axes(x_range, y_range, x_length=6.5, y_length=3.8, xlab="x", ylab="y", x_numbers=True, y_numbers=True):
    ax = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20),
              x_axis_config=dict(include_numbers=x_numbers), y_axis_config=dict(include_numbers=y_numbers))
    xl = MathTex(xlab, font_size=26, color=INK).next_to(ax.x_axis, DOWN, buff=0.4)
    yl = MathTex(ylab, font_size=26, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, xl, yl)


def deg_curve(ax, kappa, lo=-3, hi=3, color=ACCENT, xscale=0.0, width=4):
    """G/G0 against log10(x) on log axes; xscale shifts the curve by log10(beta) (sliding the curve)."""
    return ax.plot(lambda e: float(deg(10 ** (e - xscale), kappa)), x_range=[lo, hi, 0.02], color=color,
                   stroke_width=width)


def strain_ranges_bar(width=11.0, y=0.0):
    """A horizontal log strain axis 1e-7 .. 1e-1 with the three ranges of Definition 6.1 coloured."""
    lo, hi = -7, -1
    def X(e):
        return -width / 2 + (e - lo) / (hi - lo) * width
    parts = VGroup(
        Rectangle(width=X(-6) - X(lo), height=0.5, fill_color=GREEN, fill_opacity=0.5, stroke_width=0
                  ).move_to([(X(lo) + X(-6)) / 2, y, 0]),
        Rectangle(width=X(-3) - X(-6), height=0.5, fill_color=GOLD, fill_opacity=0.5, stroke_width=0
                  ).move_to([(X(-6) + X(-3)) / 2, y, 0]),
        Rectangle(width=X(hi) - X(-3), height=0.5, fill_color=RED, fill_opacity=0.45, stroke_width=0
                  ).move_to([(X(-3) + X(hi)) / 2, y, 0]),
    )
    ticks = VGroup(*[VGroup(Line([X(e), y - 0.3, 0], [X(e), y + 0.3, 0], color=INK, stroke_width=2),
                            MathTex(f"10^{{{e}}}", font_size=22, color=INK).move_to([X(e), y - 0.55, 0]))
                     for e in range(lo, hi + 1)])
    labs = VGroup(T("linear elastic", size=20).move_to([(X(lo) + X(-6)) / 2, y + 0.55, 0]),
                  T("small strain: stiffness falls most", size=20).move_to([(X(-6) + X(-3)) / 2, y + 0.55, 0]),
                  T("towards failure", size=20).move_to([(X(-3) + X(hi)) / 2, y + 0.55, 0]))
    return VGroup(parts, ticks, labs), X


def soil_cube(size=1.6, color=SOIL, center=ORIGIN):
    """A square soil element (2D view)."""
    return Square(side_length=size, fill_color=color, fill_opacity=0.5, stroke_color=INK, stroke_width=2
                  ).move_to(center)


def caisson_mini(D=2.0, L=1.0, top_y=0.6, color=STEEL, t=0.06, lid=0.1):
    lidm = Rectangle(width=D + 2 * t, height=lid, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([0, top_y + lid / 2, 0])
    left = Rectangle(width=t, height=L, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([-D / 2, top_y - L / 2, 0])
    right = left.copy().move_to([D / 2, top_y - L / 2, 0])
    return VGroup(lidm, left, right)


def ground6(width=13.0, top=0.0, depth=4.0, x0=0.0):
    blk = Rectangle(width=width, height=depth, fill_color=SOIL, fill_opacity=0.35, stroke_width=0
                    ).move_to([x0, top - depth / 2, 0])
    line = Line([x0 - width / 2, top, 0], [x0 + width / 2, top, 0], color=SOIL, stroke_width=4)
    return VGroup(blk, line)
