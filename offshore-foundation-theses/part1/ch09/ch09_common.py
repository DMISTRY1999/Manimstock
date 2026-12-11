"""Shared numbers, formulas and drawing helpers for Part I, Chapter 9 (clay: yield surfaces and oxCaisson-LEPP).
Guide pages 143-179 (guide lines 7636-9958). Thesis Sections 9.1-9.2, Definitions 9.1-9.5, Theorem 9.6,
Eqs 9.1-9.30, Tables 9.1-9.5, Figs 9.1-9.25.

Everything a scene quotes is coded here once, so that a change made here reaches every scene:
  * the published footing formulas (Eqs 9.1, 9.2, 9.4) and caisson formulas (Eqs 9.15-9.18) with the guide's
    worked numbers,
  * the new footing envelopes f4 and f6 (Eqs 9.5-9.6) and their x-y component forms (Eqs 9.12-9.13),
  * thesis Tables 9.1-9.3 (validation) and the analytical torsion and sliding capacities (Appendix A.3-A.4),
  * the spring capacities (Eqs 9.19-9.26), the spring yield surface (Eqs 9.27 and 9.30) with Tables 9.4-9.5,
  * the L/D blends (Eqs 9.28-9.29), the diagonal reaches and the guide's worked example of Eq. 9.30.

Nothing here repeats a finite element analysis: the thesis's 3DFE numbers are taken from its tables and text.
Where the course computes something itself (a section of a formula, a blend weight, a gradient) the scene says
"worked here" or "our calculation".
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 9 — Clay: yield surfaces and oxCaisson-LEPP"


class C9Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Tresca vs von Mises (background, guide p. 144)
def tresca_hexagon(r=1.0):
    """Tresca in the deviatoric (pi) plane: a regular hexagon with circumradius r (corners at 0, 60, ... deg)."""
    return [(r * np.cos(k * np.pi / 3 + np.pi / 2), r * np.sin(k * np.pi / 3 + np.pi / 2)) for k in range(6)]


def vm_matched_shear_radius(r=1.0):
    """von Mises matched in pure shear = circle inscribed in the Tresca hexagon: radius r*cos(30 deg)."""
    return r * np.cos(np.pi / 6)


TRIAXIAL_RATIO = 2 / np.sqrt(3)   # Tresca/von Mises strength in triaxial compression (2 su vs sqrt(3) su)


# ------------------------------------------------------------------ published footing formulas (guide pp. 145-148)
def eq91(V, H, M):
    """Eq. 9.1, Taiebat & Carter (2000)."""
    return V ** 2 + (M * (1 - 0.3 * H * np.sign(M))) ** 2 + abs(H ** 3) - 1


def eq91_M_at(H, same_sign=True):
    """Moment capacity at V = 0 for a given H (guide p. 145 worked example: 1.10 and 0.81 at H = 0.5)."""
    rest = np.sqrt(1 - abs(H) ** 3)
    return rest / (1 - 0.3 * abs(H)) if same_sign else rest / (1 + 0.3 * abs(H))


def eq92_params(V):
    a = 2.13 if V <= 0.5 else 1.63
    b = -0.26 if V <= 0.5 else -0.05
    return a, b


def xi_92(V):
    """Eq. 9.2 shrink factors (guide p. 146): xi_H = 1 - V^4.69, xi_M = 1 - V^2.12."""
    return 1 - V ** 4.69, 1 - V ** 2.12


def eq92(V, H, M):
    """Eq. 9.2, Vulpe et al. (2014); returns nan where it is not a real number (M < 0)."""
    a, b = eq92_params(V)
    xh, xm = xi_92(V)
    if M < 0:
        return np.nan
    return abs(H / xh) ** a + (M / xm) ** a + 2 * b * H * M / (xh * xm) - 1


def eq94_ab(V, H):
    """Eq. 9.4 shape parameters, written out with the switch 1 + sgn(H) (guide p. 148)."""
    s = 1 + np.sign(H)
    a = 2.1 + 0.2 * s - (1.1 - 0.1 * s) * V + (2.4 - 1.8 * s) * V ** 2
    b = 0.5 + 0.1 * s - 0.1 * V - 0.6 * V ** 2
    return a, b


def eq94_M_at(H):
    """Moment capacity of Eq. 9.4 at V = Q = 0 (guide p. 148: 1.06 for H = +0.5, 0.78 for H = -0.5)."""
    a, b = eq94_ab(0.0, H)
    return ((1 - H ** 2) / (1 - b * H)) ** (1 / a)


# ------------------------------------------------------------------ 3DFE settings and validation (guide pp. 148-151)
FE_FOOTING = dict(mesh_diam="6D", mesh_depth="2.5D", nu=0.49, E_over_su=1000 * np.sqrt(3), element="C3D8H")
TABLE_91 = {  # Q0/(A D su), V0/(A su), H0/(A su), M0/(A D su)
    "3DFE": (0.344, 5.63, 1.04, 0.73),
    "3D FELA (LB)": (None, 5.45, 1.00, 0.667),
    "3D FELA (UB)": (None, 5.77, 1.00, 0.715),
    "3D FELA (average)": (None, 5.61, 1.00, 0.691),
    "Analytical": (1 / 3, None, 1.0, None),
}
V0_SMOOTH_TRESCA = 5.69   # Shield (1955)
V0_ROUGH_TRESCA = 6.05    # Eason & Shield (1960)

TABLE_92 = {"f4": 114.46, "f6": 86.26}

TABLE_93 = {  # (L/D, method): Q0, V0, H0, M0 in units of A D su or A su
    ("3DFE", 0.5): (1.39, 10.09, 4.94, 1.64),
    ("Fu et al. (2017)", 0.5): (None, 10.51, 4.47, 1.6),
    ("Vulpe (2015)", 0.5): (None, 10.69, 4.17, 1.48),
    ("Analytical", 0.5): (4 / 3, None, None, None),
    ("3DFE", 1): (2.42, 13.12, 5.92, 3.71),
    ("3D FELA (LB)", 1): (None, 12.52, 5.52, 3.36),
    ("3D FELA (UB)", 1): (None, 13.68, 6.28, 3.96),
    ("3D FELA (average)", 1): (None, 13.10, 5.90, 3.66),
    ("Analytical", 1): (7 / 3, None, None, None),
}


def q0_caisson(LD):
    """Appendix A.4: Q0/(A D su) = 2 L/D + 1/3 (skirt su*pi*L*D^2/2 plus base su*pi*D^3/12)."""
    return 2 * LD + 1 / 3


# ------------------------------------------------------------------ the new footing envelopes (guide pp. 152-157)
F4_95 = dict(hm1=-0.36, hm2=0.9, hm3=-1.43, vh=0.4, vm=1.64, qh=2.61, qm=0.33, vhm=0.84, qhm=-0.84)
F4_912 = dict(hm1=-0.35, hm2=0.89, hm3=-1.43, vh=0.4, vm=1.66, qh=2.6, qm=0.34, vhm=0.82, qhm=-0.85)


def f4_footing(Q, V, H, M, cosA=1.0, c=F4_95):
    """Eq. 9.5 (c = F4_95) or Eq. 9.12 written with |H|, |M| and cos(alpha) (c = F4_912)."""
    X = H * M * cosA
    return (H ** 4 + M ** 4 + V ** 4 + Q ** 4 - 1
            + c["hm1"] * H ** 2 * X + c["hm2"] * X ** 2 + c["hm3"] * M ** 2 * X
            + c["vh"] * H ** 2 * V ** 2 + c["vm"] * M ** 2 * V ** 2
            + c["qh"] * H ** 2 * Q ** 2 + c["qm"] * M ** 2 * Q ** 2
            + c["vhm"] * X * V ** 2 + c["qhm"] * X * Q ** 2)


def f4_components(Q, V, Hx, Hy, Mx, My, c=F4_912):
    """Eq. 9.12: f4 in x-y components (uses H^2 = Hx^2 + Hy^2, M^2 = Mx^2 + My^2, X = Hy Mx - Hx My)."""
    H2, M2, X = Hx ** 2 + Hy ** 2, Mx ** 2 + My ** 2, Hy * Mx - Hx * My
    return (H2 ** 2 + M2 ** 2 + V ** 4 + Q ** 4 - 1
            + c["hm1"] * H2 * X + c["hm2"] * X ** 2 + c["hm3"] * M2 * X
            + c["vh"] * H2 * V ** 2 + c["vm"] * M2 * V ** 2 + c["qh"] * H2 * Q ** 2 + c["qm"] * M2 * Q ** 2
            + c["vhm"] * X * V ** 2 + c["qhm"] * X * Q ** 2)


# Eq. 9.6 / 9.13 (degree 6): coefficient name -> (Eq. 9.6 value, Eq. 9.13 value)
F6_TERMS = {
    "X H^4": (-0.33, -0.33), "X^2 H^2": (1.22, 1.19), "X^3": (-2.17, -2.22), "X^2 M^2": (2.34, 2.43),
    "X M^4": (-1.86, -1.87), "H^2 V^4": (1.97, 1.97), "H^4 V^2": (0.03, 0.03), "M^4 V^2": (0.84, 0.92),
    "M^2 V^4": (4.72, 4.41), "H^4 Q^2": (4.56, 4.55), "H^2 Q^4": (3.47, 3.61), "M^4 Q^2": (1.65, 1.61),
    "M^2 Q^4": (0.16, 0.2), "X H^2 V^2": (0.34, 0.32), "H^2 M^2 V^2": (1.1, 1.03), "X M^2 V^2": (0.29, 0.33),
    "X V^4": (1.52, 1.46), "X H^2 Q^2": (-1.92, -1.63), "H^2 M^2 Q^2": (4.62, 4.47), "X M^2 Q^2": (-4.53, -4.53),
    "X Q^4": (-0.58, -0.51), "V^4 Q^2": (0.55, 0.62), "V^2 Q^4": (0.12, 0.04), "H^2 V^2 Q^2": (0.46, 0.4),
    "M^2 V^2 Q^2": (0.67, 0.77), "X V^2 Q^2": (1.75, 1.45),
}


def f6_footing(Q, V, H, M, cosA=1.0, which=0):
    """Eq. 9.6 (which = 0) or the Eq. 9.13 values (which = 1), written with |H|, |M| and cos(alpha)."""
    X = H * M * cosA
    H2, M2, V2, Q2 = H * H, M * M, V * V, Q * Q
    t = {"X H^4": X * H2 ** 2, "X^2 H^2": X ** 2 * H2, "X^3": X ** 3, "X^2 M^2": X ** 2 * M2, "X M^4": X * M2 ** 2,
         "H^2 V^4": H2 * V2 ** 2, "H^4 V^2": H2 ** 2 * V2, "M^4 V^2": M2 ** 2 * V2, "M^2 V^4": M2 * V2 ** 2,
         "H^4 Q^2": H2 ** 2 * Q2, "H^2 Q^4": H2 * Q2 ** 2, "M^4 Q^2": M2 ** 2 * Q2, "M^2 Q^4": M2 * Q2 ** 2,
         "X H^2 V^2": X * H2 * V2, "H^2 M^2 V^2": H2 * M2 * V2, "X M^2 V^2": X * M2 * V2, "X V^4": X * V2 ** 2,
         "X H^2 Q^2": X * H2 * Q2, "H^2 M^2 Q^2": H2 * M2 * Q2, "X M^2 Q^2": X * M2 * Q2, "X Q^4": X * Q2 ** 2,
         "V^4 Q^2": V2 ** 2 * Q2, "V^2 Q^4": V2 * Q2 ** 2, "H^2 V^2 Q^2": H2 * V2 * Q2,
         "M^2 V^2 Q^2": M2 * V2 * Q2, "X V^2 Q^2": X * V2 * Q2}
    return H2 ** 3 + M2 ** 3 + V2 ** 3 + Q2 ** 3 - 1 + sum(F6_TERMS[k][which] * t[k] for k in t)


def root_along(fun, lo=0.0, hi=4.0, n=70):
    """Smallest t in [lo, hi] with fun(t) = 0, by bisection, given fun(lo) < 0 < fun(hi)."""
    for _ in range(n):
        mid = (lo + hi) / 2
        if fun(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def f4_M_at(H, sign=+1, Q=0.0, V=0.0, cosA=1.0):
    """Moment on the Eq. 9.5 envelope for given H (guide p. 153: +1.16, -0.80 at H = 0.5; +-0.98 at alpha = pi/2)."""
    return sign * root_along(lambda m: f4_footing(Q, V, H, sign * m, cosA))


def f4_capacity_under_Q(Q=0.5):
    """Pure H and pure M capacities at a torque Q (guide p. 153: 0.83 H0 and 0.96 M0 at Q = 0.5)."""
    h = root_along(lambda x: f4_footing(Q, 0.0, x, 0.0))
    m = root_along(lambda x: f4_footing(Q, 0.0, 0.0, x))
    return h, m


def section_HM(fun, n=240, rmax=4.0):
    """Points (H, M) on the 0-level set of fun(H, M), found ray by ray from the origin (fun(0, 0) < 0)."""
    pts = []
    for th in np.linspace(0, 2 * np.pi, n):
        c, s = np.cos(th), np.sin(th)
        f = lambda t: fun(t * c, t * s)
        if f(rmax) < 0 or np.isnan(f(rmax)):
            pts.append((np.nan, np.nan))
            continue
        r = root_along(f, 0.0, rmax)
        pts.append((r * c, r * s))
    return np.array(pts)


def interaction(Hx, Hy, Mx, My):
    """Eq. 9.11: H_i M_j cos(alpha_HM') = Hy Mx - Hx My (normalised)."""
    return Hy * Mx - Hx * My


# ------------------------------------------------------------------ settlement and speed numbers (guide pp. 157-158)
FOOTING_CHECK = dict(Sz_3dfe=0.00635, Sz_lepp=0.0108, t_lepp=14, t_lepp_explicit=15, t_3dfe=1.7 * 3600)
CAISSON_CHECK = dict(Sz_3dfe=0.00279, Sz_lepp=0.00259, t_lepp=2.3 * 60, t_lepp_explicit=10.5 * 60,
                     t_3dfe=58.1 * 60, elements=11)


# ------------------------------------------------------------------ published caisson formulas (guide pp. 159-161)
def eq915_ab(LD):
    return 1.3 + 1.05 * LD - 0.55 * LD ** 2, 0.15 - 1.45 * LD + 0.67 * LD ** 2


def eq915_xi(V):
    return 1 - 0.217 * V + 1.009 * V ** 2 - 1.792 * V ** 3, 1 - 0.112 * V + 0.535 * V ** 2 - 1.423 * V ** 3


def eq916_s(LD, kD_sum, V):
    """Hung & Kim (2014): s = a b c (guide p. 160: 2.34 for L/D = 2, kD/sum = 1, V = 0.9)."""
    a = 0.304 * LD ** 0.33
    b = max(5.58 * kD_sum ** -0.049, 5.0)
    c = 0.94 + 0.2 * V ** 2.4
    return a * b * c, (a, b, c)


EQ917 = {0: (1.63, -0.05), 0.1: (1.89, -0.16), 0.25: (2.1, -0.44), 0.5: (1.83, -0.66)}


def eq918_n3(LD):
    return 1.84 - 0.21 * LD ** -1.98


def eq918_xi(V):
    return (1 - V) ** 0.17


# ------------------------------------------------------------------ spring capacities, Eqs 9.19-9.26 (guide p. 163)
def sat(c0, c1, lam, LD):
    """The saturating form c0 + c1 (1 - exp(-lam L/D))."""
    return c0 + c1 * (1 - np.exp(-lam * LD))


def spring_caps(LD):
    """Normalised spring capacities: skirt per metre in units of A_skirt su (A_skirt D su for m, q), base in units
    of A_base su (A_base D su)."""
    return dict(v_skirt=1.0, h_skirt=sat(1.73, 1.11, 0.75, LD), m_skirt=sat(0.337, -0.171, 1.32, LD), q_skirt=0.5,
                v_base=sat(5.63, 3.8, 2.19, LD), h_base=sat(1.0, 0.41, 2.56, LD), m_base=0.73, q_base=1 / 3)


def V0_from_springs(LD):
    """Skirt friction pi D L su = 4 (L/D) A su, plus the base capacity (guide p. 164)."""
    return spring_caps(LD)["v_base"] + 4 * LD


def Q0_from_springs(LD):
    return spring_caps(LD)["q_base"] + 0.5 * 4 * LD


def example_caisson(D=10.0, L=5.0, su=30.0):
    """Guide p. 173 table: spring capacities in kN and kNm for D = 10 m, L = 5 m, su = 30 kPa."""
    LD = L / D
    c = spring_caps(LD)
    As, Ab = np.pi * D, np.pi * D ** 2 / 4
    return dict(v_skirt=c["v_skirt"] * As * su, h_skirt=c["h_skirt"] * As * su, m_skirt=c["m_skirt"] * As * D * su,
                q_skirt=c["q_skirt"] * As * D * su, v_base=c["v_base"] * Ab * su, h_base=c["h_base"] * Ab * su,
                m_base=c["m_base"] * Ab * D * su, q_base=c["q_base"] * Ab * D * su, A_skirt=As, A_base=Ab)


# ------------------------------------------------------------------ spring yield surfaces, Eqs 9.27-9.30
TERMS_927 = ["h²(hm cos α)", "(hm cos α)²", "m²(hm cos α)", "h²v²", "(hm cos α)v²", "m²v²", "h²q²",
             "(hm cos α)q²", "m²q²", "v²q²"]
TABLE_94 = {  # skirt, a1..a10
    0.25: [-1.11, 0.76, -0.76, 1.38, -2.14, 5.83, 0.28, -0.57, 1.35, 2.34],
    0.5: [-0.97, 0.87, -1.26, 1.43, -3.44, 5.69, 0.37, -1.17, 1.72, 2.14],
    1: [-1.1, 1.4, -1.8, 1.22, -4.05, 5.36, 0.29, -0.95, 1.44, 2.3],
    2: [-1.59, 2.15, -2.16, 0.59, -3.21, 4.43, 0.12, -0.68, 1.55, 3.76],
}
TABLE_95 = {  # base, a1..a10
    0: [-0.35, 0.89, -1.43, 0.4, 0.82, 1.66, 2.6, -0.85, 0.341, 0],
    0.25: [-0.26, 2.23, -0.99, 0.44, 0.32, 0.69, 2.68, -0.62, 0.77, 0],
    0.5: [-0.7, 2.61, -1.07, 0.73, 0.55, 1.27, 2.76, -0.84, 0.71, 0],
    1: [-1.32, 2.87, -1.38, 1.17, 1.82, 2, 2.83, -1.23, 0.59, 0],
    2: [-1.74, 3.6, -1.25, 0.76, 1.44, 1.96, 3.22, -1.41, 0.4, 0],
}


def eq930(q, v, hx, hy, mx, my, a):
    """Eq. 9.30: the spring yield function in x-y components with coefficients a = [a1..a10]."""
    H2, M2, X = hx * hx + hy * hy, mx * mx + my * my, hy * mx - hx * my
    T = [H2 * X, X * X, M2 * X, H2 * v * v, X * v * v, M2 * v * v, H2 * q * q, X * q * q, M2 * q * q, v * v * q * q]
    return H2 ** 2 + M2 ** 2 + v ** 4 + q ** 4 - 1 + sum(ak * tk for ak, tk in zip(a, T))


def eq930_terms(q, v, hx, hy, mx, my, a):
    """Pure part and the ten interaction terms, for the guide's worked example (p. 173)."""
    H2, M2, X = hx * hx + hy * hy, mx * mx + my * my, hy * mx - hx * my
    T = [H2 * X, X * X, M2 * X, H2 * v * v, X * v * v, M2 * v * v, H2 * q * q, X * q * q, M2 * q * q, v * v * q * q]
    pure = H2 ** 2 + M2 ** 2 + v ** 4 + q ** 4
    return pure, [ak * tk for ak, tk in zip(a, T)], (H2, M2, X)


def eq930_grad(r, a, eps=1e-6):
    """Gradient of Eq. 9.30 with respect to (hx, hy, mx, my, v, q), by central differences."""
    def f(z):
        hx, hy, mx, my, v, q = z
        return eq930(q, v, hx, hy, mx, my, a)
    r = np.array(r, dtype=float)
    g = np.zeros(6)
    for i in range(6):
        d = np.zeros(6)
        d[i] = eps
        g[i] = (f(r + d) - f(r - d)) / (2 * eps)
    return g


def eq927_hm(h, m, a, cosA=1.0, v=0.0, q=0.0):
    """Eq. 9.27 with resultant h and m and the angle alpha_hm' (for drawing hm sections)."""
    return _eq927(h, m, a, cosA, v, q)


def _eq927(h, m, a, cosA, v, q):
    X = h * m * cosA
    H2, M2 = h * h, m * m
    T = [H2 * X, X * X, M2 * X, H2 * v * v, X * v * v, M2 * v * v, H2 * q * q, X * q * q, M2 * q * q, v * v * q * q]
    return H2 ** 2 + M2 ** 2 + v ** 4 + q ** 4 - 1 + sum(ak * tk for ak, tk in zip(a, T))


def w_skirt(LD):
    return np.exp(-2 * LD ** 2)


def w_base(LD):
    return np.exp(-100 * LD)


def blend(LD, which="skirt"):
    """Eqs 9.28-9.29 as averaged coefficients (guide p. 169): skirt Sets 1 and 4, base Sets 1 and 3."""
    if which == "skirt":
        w, a0, a1 = w_skirt(LD), TABLE_94[0.25], TABLE_94[2]
    else:
        w, a0, a1 = w_base(LD), TABLE_95[0], TABLE_95[0.5]
    return [w * x + (1 - w) * y for x, y in zip(a0, a1)]


def diag_reach(a):
    """Reach of the hm section (v = q = 0, alpha = 0) along h = m (t+) and h = -m (t-) (guide p. 170)."""
    a1, a2, a3 = a[0], a[1], a[2]
    return (2 + a1 + a2 + a3) ** -0.25, (2 - a1 + a2 - a3) ** -0.25


# the guide's worked example of Eq. 9.30 (p. 173): blended skirt at L/D = 0.5
EX930 = dict(hx=0.4, hy=0.3, mx=0.3, my=0.0, v=0.2, q=0.1)


def ex930():
    a = blend(0.5, "skirt")
    e = EX930
    pure, terms, blocks = eq930_terms(e["q"], e["v"], e["hx"], e["hy"], e["mx"], e["my"], a)
    p = pure + sum(terms)
    r = [e["hx"], e["hy"], e["mx"], e["my"], e["v"], e["q"]]
    g = eq930_grad(r, a)
    return dict(a=a, pure=pure, terms=terms, blocks=blocks, p=p, f=p - 1, lam=p ** -0.25, grad=g,
                euler=float(np.dot(r, g)))


def rotated_f(angle_deg=37.0):
    """Turn both vectors (h and m) through the same angle and re-evaluate Eq. 9.30 (guide: unchanged)."""
    a = blend(0.5, "skirt")
    e = EX930
    c, s = np.cos(np.radians(angle_deg)), np.sin(np.radians(angle_deg))
    hx, hy = c * e["hx"] - s * e["hy"], s * e["hx"] + c * e["hy"]
    mx, my = c * e["mx"] - s * e["my"], s * e["mx"] + c * e["my"]
    return eq930(e["q"], e["v"], hx, hy, mx, my, a)


# load share during the caisson swipe (guide p. 175)
LOAD_SHARE = dict(V_applied=0.25 * 10.09, base_frac=0.31, skirt_frac=0.01, base_avg=0.30, skirt_avg=0.06)
AVG_V_SKIRT = {0: 0, 0.25: 0.06, 0.5: 0.24, 0.75: 0.59}
AVG_V_BASE = {0: 0, 0.25: 0.30, 0.5: 0.56, 0.75: 0.79}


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
    """Smooth closed curve through the finite points of pts (rows with nan are skipped)."""
    p = [ax.c2p(x, y) for x, y in pts if np.isfinite(x) and np.isfinite(y)]
    m = VMobject(color=color, stroke_width=width)
    m.set_points_smoothly(p + ([p[0]] if closed else []))
    return m


def segments_from_points(ax, pts, color=ACCENT, width=4):
    """Open polyline pieces through the finite points (breaks where the formula is undefined)."""
    grp, cur = VGroup(), []
    for x, y in list(pts) + [(np.nan, np.nan)]:
        if np.isfinite(x) and np.isfinite(y):
            cur.append(ax.c2p(x, y))
        else:
            if len(cur) > 2:
                m = VMobject(color=color, stroke_width=width)
                m.set_points_as_corners(cur)
                grp.add(m)
            cur = []
    return grp


def curve(ax, xs, ys, color=ACCENT, width=4):
    m = VMobject(color=color, stroke_width=width)
    m.set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
    return m
