"""Shared drawings, numbers and settings for Part I, Chapter 8 (a recipe for convex failure envelopes).
Guide pages 118-142 (guide lines 6272-7635). Thesis Sections 8.1-8.8, Definitions 8.1-8.7, Eqs 8.1-8.27,
Tables 8.1-8.6, Figs 8.1-8.6.

Everything a scene quotes a number from is coded here once, so that a change made here reaches every scene:
  * Model A (Eqs 8.2, 8.5) and Model B (Eqs 8.3, 8.4) with the best-fit constants,
  * the Hessian eigenvalue of Model A (Eq. 8.10) and its roots,
  * the HM-based formula (Eqs 8.6, 8.11) and the guide's complex-valued example,
  * the small SOS examples the guide works out (Gram matrices, the 0 <= a <= 6 range, the three-row fit),
  * the degree-4 and degree-6 homogeneous forms f4 and f6 (Eqs 8.24-8.25) with thesis Tables 8.1-8.6,
  * the two certificates, Eqs 8.26 and 8.27, as lists of squares that the code expands and checks.

Nothing here solves a semidefinite program: the thesis's coefficients are taken from its tables. Where the course
computes something itself (an eigenvalue plot, a capacity along a ray, a check of a certificate) the scene says
"worked here" or "our calculation".
"""
import sys
from itertools import product
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 8 — A recipe for convex failure envelopes"


class C8Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Model A (Eqs 8.2 and 8.5), guide pp. 120-121
def modelA_82(V, H, M=0.0):
    """Eq. 8.2: f = H^2 + M^2 - 16 V^2 (1 - V)^2 (normalised loads)."""
    return H ** 2 + M ** 2 - 16 * V ** 2 * (1 - V) ** 2


def modelA_85(V, H, M=0.0):
    """Eq. 8.5: f = sqrt(H^2 + M^2) - 4 V (1 - V)."""
    return np.sqrt(H ** 2 + M ** 2) - 4 * V * (1 - V)


def cigar_radius(V):
    """Radius of Model A's H-M cross-section at V: 4 V (1 - V) (guide p. 120)."""
    return 4 * V * (1 - V)


def modelA_eig(V):
    """Eq. 8.10: the third Hessian eigenvalue of Eq. 8.2, -32 (6 V^2 - 6 V + 1)."""
    return -32 * (6 * V ** 2 - 6 * V + 1)


A_ROOTS = ((3 - np.sqrt(3)) / 6, (3 + np.sqrt(3)) / 6)   # 0.2113, 0.7887 (guide p. 126)

# ------------------------------------------------------------------ Model B (Eqs 8.3 and 8.4), guide pp. 120-121
MB = dict(e1=0.518, e2=1.18, b1=0.764, b2=0.882)


def beta_bar(b1=MB["b1"], b2=MB["b2"]):
    """Scaling constant of Eq. 8.3: (b1+b2)^(b1+b2) / (b1^b1 b2^b2) = 3.116."""
    return (b1 + b2) ** (b1 + b2) / (b1 ** b1 * b2 ** b2)


def v_star(b1=MB["b1"], b2=MB["b2"]):
    """Where Model B's widest section sits: b1 / (b1 + b2) = 0.464."""
    return b1 / (b1 + b2)


def modelB_ebar(V):
    return MB["e1"] + MB["e2"] * V * (V - 1)


def modelB_radius(V):
    """Model B with M = 0: H = sqrt(beta_bar^2 V^(2 b1) (1-V)^(2 b2)) = beta_bar V^b1 (1-V)^b2."""
    V = np.clip(V, 0, 1)
    return beta_bar() * V ** MB["b1"] * (1 - V) ** MB["b2"]


def modelB_HM(V, n=240):
    """Model B's H-M cross-section at V (a tilted ellipse): points (H, M) with H^2 + M^2 - 2 e H M = r^2."""
    e = modelB_ebar(V)
    r = modelB_radius(V)
    th = np.linspace(0, 2 * np.pi, n)
    u = np.c_[np.cos(th), np.sin(th)]
    q = u[:, 0] ** 2 + u[:, 1] ** 2 - 2 * e * u[:, 0] * u[:, 1]
    t = r / np.sqrt(q)
    return u * t[:, None]


# ------------------------------------------------------------------ HM-based (Eqs 8.6, 8.11), guide pp. 121, 127
def hm_based_811(V, H, M):
    """Eq. 8.11 (Eq. 8.6 for V > 0.5): complex for M < 0 or V < 0, singular at V = 1. Returns a complex number."""
    V = complex(V)
    Hs = H / (1 - V ** 4.69)
    Ms = complex(M) / (1 - V ** 2.12)
    return abs(Hs) ** 1.63 + Ms ** 1.63 - 0.1 * Hs * Ms - 1


def guide_complex_example():
    """V = 0.6, M = -0.1: 1 - 0.6^2.12 = 0.661, M* = -0.151, (M*)^1.63 = 0.018 - 0.042 i (guide p. 127)."""
    d = 1 - 0.6 ** 2.12
    ms = -0.1 / d
    return d, ms, complex(ms) ** 1.63


# ------------------------------------------------------------------ small SOS examples (guide pp. 124, 129-130, 134)
def psd_2x2(a, b, c):
    """A 2x2 symmetric matrix [[a, b], [b, c]] is PSD exactly when a >= 0, c >= 0 and ac - b^2 >= 0."""
    return a >= 0 and c >= 0 and a * c - b * b >= 0


def quartic_a_range():
    """f = x1^4 + a x1^2 x2^2 + x2^4 is SOS-convex exactly when 0 <= a <= 6 (guide p. 130)."""
    return 0.0, 6.0


def three_row_fit(rows=((0.9, 0.5), (0.5, 0.9), (0.8, 0.8))):
    """Least-squares a for f = x1^4 + a x1^2 x2^2 + x2^4 = 1 (guide p. 134): a = 0.753, residuals -0.129, -0.129,
    +0.128, f_obj = 0.0495."""
    p = np.array([x ** 4 + y ** 4 for x, y in rows])
    q = np.array([x * x * y * y for x, y in rows])
    a = np.sum(q * (1 - p)) / np.sum(q * q)
    res = p + a * q - 1
    return a, res, float(np.sum(res ** 2))


def diag_reach(a):
    """Distance from the centroid to x1^4 + a x1^2 x2^2 + x2^4 = 1 along x1 = x2: t = (2 + a)^(-1/4)."""
    return (2 + a) ** -0.25


# ------------------------------------------------------------------ f4 and f6 (Eqs 8.24-8.25), Tables 8.1-8.6
F4_MONOS = [(0, 4, 0), (0, 3, 1), (0, 2, 2), (0, 1, 3), (0, 0, 4), (1, 3, 0), (1, 2, 1), (1, 1, 2), (1, 0, 3),
            (2, 2, 0), (2, 1, 1), (2, 0, 2), (3, 1, 0), (3, 0, 1), (4, 0, 0)]   # exponents of (V, H, M) for a1..a15
F6_MONOS = [(0, 6, 0), (0, 5, 1), (0, 4, 2), (0, 3, 3), (0, 2, 4), (0, 1, 5), (0, 0, 6),
            (1, 5, 0), (1, 4, 1), (1, 3, 2), (1, 2, 3), (1, 1, 4), (1, 0, 5),
            (2, 4, 0), (2, 3, 1), (2, 2, 2), (2, 1, 3), (2, 0, 4),
            (3, 3, 0), (3, 2, 1), (3, 1, 2), (3, 0, 3),
            (4, 2, 0), (4, 1, 1), (4, 0, 2), (5, 1, 0), (5, 0, 1), (6, 0, 0)]   # a1..a28

TABLE_81 = {"Surface": dict(a2=-0.36, a3=0.9, a4=-1.43, a10=0.4, a11=0.84, a12=1.64),
            "Caisson": dict(a2=3.55, a3=5.12, a4=3.51, a10=1.72, a11=3.59, a12=2.07)}
TABLE_82 = {"Surface": dict(a2=-0.33, a3=1.22, a4=-2.17, a5=2.34, a6=-1.86, a14=0.03, a15=0.34, a16=1.1,
                            a17=0.29, a18=0.84, a23=1.97, a24=1.52, a25=4.72),
            "Caisson": dict(a2=5.18, a3=11.9, a4=15.45, a5=11.96, a6=5.2, a14=2.72, a15=10.86, a16=17.27,
                            a17=13.23, a18=4.21, a23=2.13, a24=2.93, a25=1.04)}
TABLE_83 = {"Surface": (36.96, 31.05), "Caisson": (20.3, 20.35)}
TABLE_84 = dict(a2=-0.86, a3=2, a4=-0.86, a10=3.48, a11=-2.93, a12=3.48)
TABLE_85 = dict(a2=-1.35, a3=3.59, a4=-2.74, a5=3.59, a6=-1.35, a14=3.56, a15=-4.94, a16=8.94, a17=-4.94,
                a18=3.56, a23=7.37, a24=-6.59, a25=7.37)
TABLE_86 = (8.23, 11.22)
MODELB_CENTROID = (0.5, 0.0, 0.0)
MODELB_REACH = (0.5, 0.995, 0.995)


def f4_coeffs(tab):
    """Full a1..a15 list of f4 after Steps 3-4 (a1 = a5 = a15 = 1, odd terms 0) with a table's values."""
    a = np.zeros(15)
    a[[0, 4, 14]] = 1.0
    for k, v in tab.items():
        a[int(k[1:]) - 1] = v
    return a


def f6_coeffs(tab):
    a = np.zeros(28)
    a[[0, 6, 27]] = 1.0
    for k, v in tab.items():
        a[int(k[1:]) - 1] = v
    return a


def poly_eval(coeffs, monos, V, H, M):
    V, H, M = (np.asarray(x, float) for x in (V, H, M))
    out = np.zeros(np.broadcast(V, H, M).shape)
    for c, (i, j, k) in zip(coeffs, monos):
        if c:
            out = out + c * V ** i * H ** j * M ** k
    return out


def f4(tab, V, H, M):
    return poly_eval(f4_coeffs(tab), F4_MONOS, V, H, M)


def f6(tab, V, H, M):
    return poly_eval(f6_coeffs(tab), F6_MONOS, V, H, M)


def ray_reach(fun, direction, deg):
    """Homogeneous f of degree deg: along unit direction u the envelope f = 1 is at t = f(u)^(-1/deg)."""
    u = np.asarray(direction, float)
    u = u / np.linalg.norm(u)
    return fun(*u) ** (-1.0 / deg)


def hm_section(fun, V, deg, n=360):
    """Points (H, M) of the section f(V, H, M) = 1 at fixed V, found ray by ray from (H, M) = 0 by bisection."""
    pts = []
    for th in np.linspace(0, 2 * np.pi, n):
        c, s = np.cos(th), np.sin(th)
        lo, hi = 0.0, 4.0
        if fun(V, 0.0, 0.0) >= 1:
            pts.append((0.0, 0.0))
            continue
        for _ in range(60):
            mid = (lo + hi) / 2
            if fun(V, mid * c, mid * s) < 1:
                lo = mid
            else:
                hi = mid
        pts.append((lo * c, lo * s))
    return np.array(pts)


def vh_section(fun, n=241):
    """Section f(V, H, 0) = 1 in the V-H plane, as (V, H) points, ray by ray from the centroid."""
    pts = []
    for th in np.linspace(0, 2 * np.pi, n):
        c, s = np.cos(th), np.sin(th)
        lo, hi = 0.0, 4.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if fun(mid * c, mid * s, 0.0) < 1:
                lo = mid
            else:
                hi = mid
        pts.append((lo * c, lo * s))
    return np.array(pts)


def h_at_v(tab, Vbar):
    """f4 = 1 with M = 0: H^4 + a10 V^2 H^2 + V^4 - 1 = 0, a quadratic in H^2 (guide p. 136)."""
    a10 = tab["a10"]
    b = a10 * Vbar ** 2
    c = Vbar ** 4 - 1
    h2 = (-b + np.sqrt(b * b - 4 * c)) / 2
    return np.sqrt(h2)


def hm_diagonals(tab):
    """f4 at V = 0 along H = M = t and H = -M = t: brackets (2 + a2 + a3 + a4), (2 - a2 + a3 - a4) and reaches
    bracket^(-1/4) (guide p. 136)."""
    p = 2 + tab["a2"] + tab["a3"] + tab["a4"]
    m = 2 - tab["a2"] + tab["a3"] - tab["a4"]
    return p, m, p ** -0.25, m ** -0.25


def modelB_vs_f4(Vt):
    """Horizontal capacity (M = 0) at normalised V~: Model B, and f4 / f6 of Tables 8.4-8.5 mapped back through the
    centroid [0.5, 0, 0] and reach [0.5, 0.995, 0.995] (guide p. 138: 0.838 / 0.737, f4 0.788, f6 0.809)."""
    Vb = (Vt - 0.5) / 0.5
    hb4 = ray_reach_fixedV(lambda V, H, M: f4(TABLE_84, V, H, M), Vb)
    hb6 = ray_reach_fixedV(lambda V, H, M: f6(TABLE_85, V, H, M), Vb)
    return float(modelB_radius(Vt)), 0.995 * hb4, 0.995 * hb6


def ray_reach_fixedV(fun, Vb):
    lo, hi = 0.0, 3.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if fun(Vb, mid, 0.0) < 1:
            lo = mid
        else:
            hi = mid
    return lo


# ------------------------------------------------------------------ certificates (Eqs 8.26, 8.27), guide pp. 139-140
# Eq. 8.26: s^T Hess(f4) s as nine squares, variables x = (V, M, H), s = (V1, M1, H1).
# Each square is a dict {(x index, s index): coefficient} with index 0 = V, 1 = M, 2 = H.
EQ826 = [
    {(0, 0): -3.2753, (1, 1): -3.0429, (1, 2): 0.9482, (2, 1): 0.9482, (2, 2): -3.0429},
    {(0, 1): -2.0892, (0, 2): 2.0892, (1, 0): -2.0892, (2, 0): 2.0892},
    {(0, 1): -1.1810, (0, 2): -1.1810, (1, 0): -1.1810, (2, 0): -1.1810},
    {(1, 1): 1.5231, (2, 2): -1.5231},
    {(1, 2): -1.2962, (2, 1): 1.2962},
    {(0, 0): 0.1446, (1, 1): 0.2929, (1, 2): 1.1897, (2, 1): 1.1896, (2, 2): 0.2929},
    {(0, 1): 0.7876, (0, 2): 0.7875, (1, 0): -0.7876, (2, 0): -0.7875},
    {(0, 1): 0.7618, (0, 2): -0.7619, (1, 0): -0.7618, (2, 0): 0.7619},
    {(0, 0): 1.1186, (1, 1): -0.5788, (1, 2): 0.0746, (2, 1): 0.0745, (2, 2): -0.5788},
]
# Eq. 8.27: f4 itself as six squares of quadratics; keys are exponents of (V, H, M).
EQ827 = [
    {(1, 1, 0): 1.4695, (1, 0, 1): -1.4695},
    {(0, 2, 0): -0.4415, (0, 1, 1): 1.3770, (0, 0, 2): -0.4415, (2, 0, 0): -0.3958},
    {(1, 1, 0): 1.0047, (1, 0, 1): 1.0047},
    {(0, 2, 0): 0.7205, (0, 0, 2): -0.7205},
    {(0, 2, 0): 0.1189, (0, 1, 1): 0.3311, (0, 0, 2): 0.1189, (2, 0, 0): 0.8867},
    {(0, 2, 0): -0.5214, (0, 1, 1): -0.2656, (0, 0, 2): -0.5214, (2, 0, 0): 0.2390},
]


def eq827_expand():
    """Expand Eq. 8.27 into monomial coefficients {(i, j, k): c} for V^i H^j M^k."""
    out = {}
    for sq in EQ827:
        for (e1, c1), (e2, c2) in product(sq.items(), sq.items()):
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0.0) + c1 * c2
    return out


def hess_f4(tab, V, H, M):
    """Hessian of f4 in the order (V, M, H), by central differences of the exact polynomial (for checks)."""
    def f(x):
        return float(f4(tab, x[0], x[2], x[1]))
    x0 = np.array([V, M, H], float)
    h = 1e-4
    Hm = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            ei, ej = np.eye(3)[i] * h, np.eye(3)[j] * h
            Hm[i, j] = (f(x0 + ei + ej) - f(x0 + ei - ej) - f(x0 - ei + ej) + f(x0 - ei - ej)) / (4 * h * h)
    return Hm


def eq826_value(x, s):
    """Right side of Eq. 8.26 at a point x = (V, M, H) and direction s = (V1, M1, H1)."""
    tot = 0.0
    for sq in EQ826:
        g = sum(c * x[i] * s[j] for (i, j), c in sq.items())
        tot += g * g
    return tot


def euler_check(fun, point, deg):
    """x . grad f = deg * f for a homogeneous f (guide p. 137); returns both sides."""
    x = np.asarray(point, float)
    h = 1e-6
    g = np.array([(fun(*(x + h * e)) - fun(*(x - h * e))) / (2 * h) for e in np.eye(3)])
    return float(x @ g), deg * float(fun(*x))


def n_monomials(d, n):
    """Number of monomials of degree d in n variables: C(d + n - 1, n - 1)."""
    from math import comb
    return comb(d + n - 1, n - 1)


# ------------------------------------------------------------------ drawing helpers
def plane_axes(xr=(-1.4, 1.4, 0.5), yr=(-1.4, 1.4, 0.5), xl=5.6, yl=5.6, xlab="x", ylab="y", numbers=True):
    ax = Axes(x_range=list(xr), y_range=list(yr), x_length=xl, y_length=yl,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20,
                               include_numbers=numbers, decimal_number_config=dict(num_decimal_places=1,
                                                                                    color=MUTED)))
    a = MathTex(xlab, font_size=32, color=INK).next_to(ax.x_axis, RIGHT, buff=0.15)
    b = MathTex(ylab, font_size=32, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, a, b)


def poly_from_points(ax, pts, color=ACCENT, width=4, closed=True):
    p = [ax.c2p(x, y) for x, y in pts]
    m = VMobject(color=color, stroke_width=width)
    m.set_points_smoothly(p + ([p[0]] if closed else []))
    return m


def cigar_outline(ax, radius_fn, n=161, color=ACCENT, width=4):
    """V-H outline of a 'cigar' for V in [0, 1] (both signs of H)."""
    V = np.linspace(0, 1, n)
    r = radius_fn(V)
    up = [ax.c2p(v, h) for v, h in zip(V, r)]
    dn = [ax.c2p(v, -h) for v, h in zip(V[::-1], r[::-1])]
    m = VMobject(color=color, stroke_width=width)
    m.set_points_as_corners(up + dn + [up[0]])
    return m


def curve(ax, xs, ys, color=ACCENT, width=4):
    """Polyline through (xs, ys) in axis coordinates (a VMobject, safe to Create)."""
    m = VMobject(color=color, stroke_width=width)
    m.set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
    return m
