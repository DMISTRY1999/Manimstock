"""Shared numbers, formulas and drawing helpers for Part I, Chapter 10 (case study: sizing a caisson by optimisation).
Guide pages 180-186 (guide lines 9959-10239). Thesis Sections 10.1-10.4, Eqs 10.1-10.3, Table 10.1, Figs 10.1-10.8.

What is here:
  * thesis Table 10.1 (London Array design loads) and the guide's worked ratios,
  * the Cowden clay inputs: the stiffness-degradation fit (Eq. 6.8 with eps_ref = 0.00031, kappa = 0.77) and
    ROUGH profiles of G0 and su read from thesis Fig. 10.1 by the guide (marked as rough readings),
  * Eq. 10.1 (steel volume) and the reported optima, with the guide's checks,
  * the guide's rough installation-suction estimate (an illustration, not the thesis's Houlsby & Byrne calculation),
  * a MADE-UP smooth "distance to failure" surface and rotation surface with the same trends as thesis Figs 10.4-10.6.
    They are only for drawing contours and running a demonstration optimiser; the thesis's own contours come from
    oxCaisson runs we do not repeat. Every scene that uses them says "illustration".
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 10 — Case study: sizing a caisson by optimisation"


class C10Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Table 10.1 (guide p. 181)
LOADS = dict(SLS=dict(H=5.33, M=219.0), ULS=dict(H=7.20, M=295.65))   # MN and MNm at ground level
ULS_SLS_RATIO = LOADS["ULS"]["M"] / LOADS["SLS"]["M"]                  # 1.35 exactly
LEVER_SLS = LOADS["SLS"]["M"] / LOADS["SLS"]["H"]                      # ~41.1 m
LEVER_ULS = LOADS["ULS"]["M"] / LOADS["ULS"]["H"]                      # ~41.1 m
SITE = dict(water=25.0, turbine_MW=3.6, monopile_D=5.7, monopile_embed=40.0)

# ------------------------------------------------------------------ Cowden clay (guide pp. 181-182)
EPS_REF = 0.00031
KAPPA = 0.77


def G_ratio(eps_q, eps_ref=EPS_REF, kappa=KAPPA):
    """Eq. 6.8: G/G0 = 1 / (1 + (eps_q/eps_ref)^kappa)."""
    return 1.0 / (1.0 + (np.asarray(eps_q) / eps_ref) ** kappa)


# ROUGH readings of thesis Fig. 10.1 given in words by the guide (p. 181); piecewise-linear between them.
SU_PTS = [(0.0, 50.0), (2.0, 165.0), (4.5, 110.0), (14.0, 165.0), (30.0, 165.0)]   # depth (m), su (kPa)
G0_PTS = [(0.0, 15.0), (14.0, 245.0), (30.0, 245.0)]                                # depth (m), G0 (MPa)


def su_at(z):
    zs, vs = zip(*SU_PTS)
    return np.interp(z, zs, vs)


def G0_at(z):
    zs, vs = zip(*G0_PTS)
    return np.interp(z, zs, vs)


def su_avg(L, n=400):
    """Average of the rough su profile over the skirt length (guide's rough check uses ~128 and ~121 kPa)."""
    z = np.linspace(0, L, n)
    return float(np.trapezoid(su_at(z), z) / L) if hasattr(np, "trapezoid") else float(np.trapz(su_at(z), z) / L)


# ------------------------------------------------------------------ Eq. 10.1 (guide p. 182)
D_SKIRT_RATIO = 0.005    # Houlsby, Kelly, Huxtable & Byrne (2005)
D_LID_RATIO = 0.05


def steel_volume(D, LD):
    """Eq. 10.1: Vol = pi D^3 (0.004975 L/D + 0.0125)  (m^3)."""
    return np.pi * np.asarray(D) ** 3 * ((D_SKIRT_RATIO - D_SKIRT_RATIO ** 2) * np.asarray(LD) + D_LID_RATIO / 4)


def lid_share(LD):
    return 0.0125 / (0.004975 * LD + 0.0125)


# ------------------------------------------------------------------ reported results (guide pp. 184-185)
START = (12.0, 1.0)
BOUNDS = dict(lb=(6.0, 0.0), ub=(18.0, 2.0))
GRAPHICAL = dict(D=6.7, LD=2.0, vol=21.2)
SOLVER = dict(D=6.4, LD=2.0, vol=18.5, trials=11, minutes=13)
INSTALL = dict(D=11.2, LD=0.74, vol=71.4, dULS=0.9996, theta=0.22, suction=349.9)
SUCTION_LIMIT = 350.0          # kPa (about 250 water + 100 atmospheric)
SUCTION_OPT_NO_INSTALL = 962.0
GRID_D = [6, 8, 10, 12, 14, 16, 18]
GRID_LD = [0, 0.25, 0.5, 1, 1.5, 2]
TIMES = dict(dULS_min=14, thetaNLE_min=6, thetaLEPP_min=7)


def rough_suction(D, LD, V=3000.0, alpha=0.5):
    """Guide p. 185 rough check (illustration): s = 2 alpha su_avg pi D L / A - V/A, with A = pi D^2/4 (kPa, kN)."""
    L = D * LD
    A = np.pi * D ** 2 / 4
    sbar = su_avg(L) if L > 0 else su_at(0.0)
    return 2 * alpha * sbar * np.pi * D * L / A - V / A


# ------------------------------------------------------------------ a MADE-UP surface with the thesis's trends
# d(D, L/D) = c * D^-a / (1 + b L/D), fitted so that d = 10 at (6, 0) and d = 1 at both reported optima.
def _fit_toy():
    from scipy.optimize import fsolve

    def eqs(p):
        c, a, b = p
        return [np.log(c) - a * np.log(6.0) - np.log(10.0),
                np.log(c) - a * np.log(6.4) - np.log(1 + 2.0 * b),
                np.log(c) - a * np.log(11.2) - np.log(1 + 0.74 * b)]
    return fsolve(eqs, [140.0, 1.5, 4.0])


TOY_C, TOY_A, TOY_B = _fit_toy()


def toy_dULS(D, LD):
    return TOY_C * np.asarray(D, float) ** (-TOY_A) / (1 + TOY_B * np.asarray(LD, float))


def toy_theta(D, LD):
    """Made-up rotation (deg): 0.5 deg where toy dULS = 1.6, so SLS is slack on the ULS boundary (as in the thesis)."""
    return 0.5 * (toy_dULS(D, LD) / 1.6) ** 1.3


def toy_suction(D, LD):
    return rough_suction(D, LD)


def toy_optimise(install=False):
    """Run SciPy's SLSQP (a gradient-based solver like fmincon) on the MADE-UP surface; returns the iterates."""
    from scipy.optimize import minimize
    path = [np.array(START)]
    cons = [dict(type="ineq", fun=lambda x: 1 - toy_dULS(x[0], x[1])),
            dict(type="ineq", fun=lambda x: 0.5 - toy_theta(x[0], x[1]))]
    if install:
        cons.append(dict(type="ineq", fun=lambda x: (SUCTION_LIMIT - toy_suction(x[0], x[1])) / 100))
    res = minimize(lambda x: steel_volume(x[0], x[1]), np.array(START), method="SLSQP",
                   bounds=[(6, 18), (0, 2)], constraints=cons, callback=lambda xk: path.append(np.array(xk)),
                   options=dict(maxiter=60, ftol=1e-9))
    return res, path


# ------------------------------------------------------------------ drawing helpers
def design_axes(xl=7.2, yl=4.4, numbers=True):
    """D (m) across, L/D up: the design space of Eq. 10.2 (bounds 6-18 m and 0-2)."""
    ax = Axes(x_range=[6, 18, 2], y_range=[0, 2, 0.5], x_length=xl, y_length=yl,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20,
                               include_numbers=numbers,
                               decimal_number_config=dict(num_decimal_places=1, color=MUTED)))
    a = MathTex(r"D\ (\mathrm{m})", font_size=28, color=INK).next_to(ax.x_axis, DOWN, buff=0.45)
    b = MathTex(r"L/D", font_size=28, color=INK).next_to(ax.y_axis, LEFT, buff=0.45)
    return VGroup(ax, a, b)


def contour_line(ax, fun, level, color=ACCENT, width=3, n=120):
    """Contour fun(D, L/D) = level, traced by solving for D at each L/D (fun decreasing in D)."""
    from scipy.optimize import brentq
    pts = []
    for ld in np.linspace(0, 2, n):
        g = lambda d: fun(d, ld) - level
        try:
            if g(6.0) * g(18.0) < 0:
                pts.append(ax.c2p(brentq(g, 6.0, 18.0), ld))
        except ValueError:
            pass
    m = VMobject(color=color, stroke_width=width)
    if len(pts) > 2:
        m.set_points_smoothly(pts)
    return m


def vol_contour(ax, vol, color=GOLD, width=2.5, n=120):
    """Contour of Eq. 10.1 (exact): D = (vol / (pi (0.004975 L/D + 0.0125)))^(1/3)."""
    pts = []
    for ld in np.linspace(0, 2, n):
        d = (vol / (np.pi * (0.004975 * ld + 0.0125))) ** (1 / 3)
        if 6 <= d <= 18:
            pts.append(ax.c2p(d, ld))
    m = VMobject(color=color, stroke_width=width)
    if len(pts) > 2:
        m.set_points_smoothly(pts)
    return m


def feasible_region(ax, fun, level=1.0, color=GREEN, opacity=0.18, n=80):
    """Filled region where fun(D, L/D) <= level (to the right of the contour), inside the bounds."""
    from scipy.optimize import brentq
    left = []
    for ld in np.linspace(0, 2, n):
        g = lambda d: fun(d, ld) - level
        if g(6.0) <= 0:
            left.append(ax.c2p(6.0, ld))
        elif g(18.0) > 0:
            left.append(ax.c2p(18.0, ld))
        else:
            left.append(ax.c2p(brentq(g, 6.0, 18.0), ld))
    poly = left + [ax.c2p(18, 2), ax.c2p(18, 0)]
    return Polygon(*poly, stroke_width=0, fill_color=color, fill_opacity=opacity)


def curve(ax, xs, ys, color=ACCENT, width=4):
    m = VMobject(color=color, stroke_width=width)
    m.set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
    return m
