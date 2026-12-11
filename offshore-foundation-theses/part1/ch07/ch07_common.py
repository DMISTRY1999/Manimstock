"""Shared drawings, numbers and settings for Part I, Chapter 7 (finding failure envelopes numerically).
Guide pages 105-117 (guide lines 5719-6271). Thesis Sections 7.1-7.6, Definitions 7.1-7.4, Eq. 7.1,
Tables 7.1-7.2, Figs 7.1-7.12.

Everything a scene quotes a number from is coded here once:
  * level and sublevel sets (Definitions 7.1-7.2) with the guide's circle example,
  * the elastic start of a displacement probe for a rigid disc (guide p. 109 worked example),
  * Eq. 7.1, the sequential swipe directions,
  * Green's (1954) exact VH envelope of a strip footing and its point A (background, guide p. 112),
  * thesis Tables 7.1 and 7.2 and every number the guide works out from them,
  * a small "toy macro-element" (our own, for illustration): five elastic-perfectly plastic elements in parallel,
    each with the same normalised VH envelope but a different elastic stiffness ratio. Their total behaves like a
    foundation whose yielding is spread over the soil, so a probe has a curved load path and an abrupt swipe
    drifts inside the envelope, as described in the guide. It is NOT the thesis's finite element model; its
    paths are labelled "our calculation" on screen.
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 7 — Finding failure envelopes numerically"


class C7Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Definitions 7.1-7.2 (guide p. 106)
def f_circle(x1, x2):
    """The guide's illustration: f = x1^2 + x2^2 - 1 (0-level set: unit circle; 0-sublevel set: unit disc)."""
    return x1 ** 2 + x2 ** 2 - 1


# ------------------------------------------------------------------ elastic start of a probe (guide p. 109)
def disc_kV(nu):
    """Rigid disc on an elastic half-space: k_V ~ 2 G D / (1 - nu), in units of G D (background)."""
    return 2 / (1 - nu)


def disc_kH(nu):
    """Rigid disc: k_H ~ 4 G D / (2 - nu), in units of G D (background)."""
    return 4 / (2 - nu)


def probe_start(nu=0.49, V0=5.63, H0=1.02):
    """Initial direction of a 45-degree probe (dSy = dSz): dH/dV, then in normalised loads, and its angle to the
    V~ axis in degrees (guide p. 109)."""
    r = disc_kH(nu) / disc_kV(nu)
    rn = r * V0 / H0
    return r, rn, np.degrees(np.arctan(rn))


# ------------------------------------------------------------------ Eq. 7.1 (guide pp. 110-111)
def swipe_angles(m, psi_t=np.pi / 2):
    """Eq. 7.1: direction of swipe i (1..m) as its angle theta_i = i psi_t / m and tan(theta_i)."""
    th = np.array([i * psi_t / m for i in range(1, m + 1)])
    tn = np.array([np.inf if np.isclose(t, np.pi / 2) else np.tan(t) for t in th])
    return th, tn


def swipe_increment(i, m, length=0.1, psi_t=np.pi / 2):
    """Swipe i as a length times a unit direction: (dSz, dSy) in units of D."""
    th = i * psi_t / m
    return length * np.cos(th), length * np.sin(th)


# ------------------------------------------------------------------ Green (1954), background (guide p. 112)
def green_V(h):
    """Strip on uniform undrained clay: V/(B su) = 1 + pi - asin h + sqrt(1 - h^2), h = H/(B su) <= 1."""
    return 1 + np.pi - np.arcsin(h) + np.sqrt(1 - h ** 2)


def green_curve(n=200):
    """Green's envelope in normalised loads (V~ = V/V0, V0 = (2 + pi) B su; H~ = H/(B su)): from (1, 0) along
    the curve to point A (0.5, 1), then the flat line H~ = 1 to (0, 1)."""
    h = np.linspace(0, 1, n)
    v = green_V(h) / (2 + np.pi)
    curve = np.stack([v, h], 1)
    flat = np.array([[0.5 - 0.5 * k / 20, 1.0] for k in range(1, 21)])
    return np.vstack([curve, flat])


POINT_A = (0.5, 1.0)


# ------------------------------------------------------------------ thesis Tables 7.1 and 7.2 (guide pp. 114-115)
TABLE_71 = [  # foundation, method, V0/(A su), H0/(A su), M0/(A D su)
    ("Surface", "displacement probe", 5.63, 1.02, 0.714),
    ("Surface", "load probe LB", 5.45, 1.00, 0.667),
    ("Surface", "load probe UB", 5.77, 1.00, 0.715),
    ("Surface", "load probe average", 5.61, 1.00, 0.691),
    ("Caisson", "displacement probe", 13.12, 5.86, 3.64),
    ("Caisson", "load probe LB", 12.52, 5.52, 3.36),
    ("Caisson", "load probe UB", 13.68, 6.28, 3.96),
    ("Caisson", "load probe average", 13.10, 5.90, 3.66),
]

TABLE_72 = [  # foundation, method, probes, total time (h), time per probe (h)
    ("Surface", "displacement probe", 120, 68.6, 0.571),
    ("Surface", "single swipe", 22, 21.4, 0.971),
    ("Surface", "sequential swipe", 120, 25.5, 0.212),
    ("Surface", "load probe (FELA)", 120, 31.2, 0.260),
    ("Caisson", "displacement probe", 120, 152.8, 1.27),
    ("Caisson", "single swipe", 22, 23.0, 1.05),
    ("Caisson", "sequential swipe", 120, 59.5, 0.496),
    ("Caisson", "load probe (FELA)", 120, 22.3, 0.186),
]


def t71(found, method):
    for f, m, v, h, mm in TABLE_71:
        if f == found and m == method:
            return np.array([v, h, mm])
    raise KeyError((found, method))


def bound_gaps(found):
    """(UB - LB) / average, for V, H, M (guide p. 114)."""
    lb, ub, av = t71(found, "load probe LB"), t71(found, "load probe UB"), t71(found, "load probe average")
    return (ub - lb) / av


def fea_vs_fela(found):
    """(FEA - FELA average) / FELA average, for V, H, M."""
    fe, av = t71(found, "displacement probe"), t71(found, "load probe average")
    return (fe - av) / av


def skirt_gain():
    """Caisson / surface footing capacities per unit base area (FELA averages, guide p. 114)."""
    return t71("Caisson", "load probe average") / t71("Surface", "load probe average")


def probe_counts():
    """Where the 120 probes and 22 single-swipe increments come from (guide p. 113)."""
    return 9 + 9 + 17 + 5 * 17, 2 + 2 + 3 + 5 * 3


HM_LEVELS = (0.25, 0.5, 0.625, 0.75, 0.875)


# ------------------------------------------------------------------ the toy macro-element (our own illustration)
def env_H(V):
    """Normalised toy envelope (a parabola): |H~| = 4 V~ (1 - V~) for 0 <= V~ <= 1, corners at V~ = 0 and 1."""
    V = np.asarray(V, dtype=float)
    return np.where((V >= 0) & (V <= 1), 4 * V * (1 - V), 0.0)


_t = np.linspace(0, 2 * np.pi, 4001, endpoint=False)
CURVE = np.stack([(1 - np.cos(_t)) / 2, np.sign(np.sin(_t)) * np.sin(_t) ** 2], 1)


def _inside(P, c):
    V, H = P / c
    return -1e-12 <= V <= 1 + 1e-12 and abs(H) <= 4 * V * (1 - V) + 1e-9


def _project(Pt, c, kv, kh):
    """Closest point on the scaled envelope in the energy (K^-1) norm: the return map of an
    elastic-perfectly plastic element with associated flow."""
    if _inside(Pt, c):
        return Pt
    C = CURVE * c
    d = (C[:, 0] - Pt[0]) ** 2 / kv + (C[:, 1] - Pt[1]) ** 2 / kh
    return C[np.argmin(d)].copy()


class ToyFoundation:
    """Five elastic-perfectly plastic elements in parallel. Element j has capacity c_j (its envelope is the toy
    envelope scaled by c_j; the c_j add to 1) and stiffnesses kV_j, kH_j whose ratio differs from element to
    element, as different zones of soil are loaded differently. The total envelope is the toy envelope."""
    CAPS = np.array([0.10, 0.15, 0.20, 0.25, 0.30])

    def __init__(self, spread=10.0, k=400.0):
        ratio = np.geomspace(spread, 1 / spread, 5)
        self.c = self.CAPS
        self.kv = k * np.array([1.0, 0.8, 0.6, 0.5, 0.4]) * self.c
        self.kh = self.kv / ratio
        self.P = np.zeros((5, 2))

    def step(self, dSz, dSy):
        for j in range(5):
            Pt = self.P[j] + np.array([self.kv[j] * dSz, self.kh[j] * dSy])
            self.P[j] = _project(Pt, self.c[j], self.kv[j], self.kh[j])
        return self.P.sum(0)

    def push(self, angle, length, nsub):
        """Push along a direction at `angle` from the S_z axis; return the load path (V~, H~).
        The sub-steps grow geometrically (the first is about 1e-5 of the push), because the load changes
        fastest just after the direction changes."""
        w = np.geomspace(1.0, 2000.0, nsub)
        ds = length * w / w.sum()
        return np.array([self.step(d * np.cos(angle), d * np.sin(angle)) for d in ds])


def toy_probe(angle, length=1.0, nsub=200):
    """A displacement probe from zero load (our calculation): the (V~, H~) path."""
    M = ToyFoundation()
    return np.vstack([[0.0, 0.0], M.push(angle, length, nsub)])


def toy_swipe(m, psi_t=np.pi / 2, length=1.0, nsub=200):
    """A vertical push to failure, then an m-step sequential swipe of Eq. 7.1 (m = 1 is the single swipe).
    Returns (path, index where the swipe starts)."""
    M = ToyFoundation()
    first = M.push(0.0, length, nsub)
    rest = [M.push(i * psi_t / m, length, nsub) for i in range(1, m + 1)]
    return np.vstack([[0.0, 0.0], first] + rest), nsub + 1


def gap(P):
    """How far a state lies inside the toy envelope: the drop in H~ at the same V~."""
    return float(env_H(P[0]) - abs(P[1]))


def max_gap(m):
    path, k = toy_swipe(m)
    return max(gap(p) for p in path[k:])


def toy_normal(V):
    """Unit outward normal of the upper branch at V~ (for drawing normality)."""
    n = np.array([-(4 - 8 * V), 1.0])
    return n / np.linalg.norm(n)


# ------------------------------------------------------------------ drawing helpers
def load_axes(xr=(0, 1.2, 0.25), yr=(0, 1.2, 0.25), xl=4.6, yl=4.0, xlab=r"\tilde V", ylab=r"\tilde H",
              numbers=True):
    ax = Axes(x_range=xr, y_range=yr, x_length=xl, y_length=yl,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20),
              x_axis_config=dict(include_numbers=numbers), y_axis_config=dict(include_numbers=numbers))
    a = MathTex(xlab, font_size=30, color=INK).next_to(ax.x_axis, RIGHT, buff=0.15)
    b = MathTex(ylab, font_size=30, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, a, b)


def path_line(ax, pts, color=ACCENT, width=4):
    return VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(p[0], p[1]) for p in pts])


def toy_envelope(ax, color=INK, width=4, lower=False):
    v = np.linspace(0, 1, 200)
    up = VMobject(color=color, stroke_width=width).set_points_smoothly([ax.c2p(x, float(env_H(x))) for x in v])
    if not lower:
        return up
    lo = VMobject(color=color, stroke_width=width).set_points_smoothly([ax.c2p(x, -float(env_H(x))) for x in v])
    return VGroup(up, lo)


def footing_mini(D=2.0, top_y=0.0, color=STEEL, t=0.14):
    return Rectangle(width=D, height=t, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([0, top_y + t / 2, 0])


def caisson_mini(D=2.0, L=2.0, top_y=0.0, color=STEEL, t=0.06, lid=0.12):
    lidm = Rectangle(width=D + 2 * t, height=lid, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([0, top_y + lid / 2, 0])
    left = Rectangle(width=t, height=L, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([-D / 2, top_y - L / 2, 0])
    right = left.copy().move_to([D / 2, top_y - L / 2, 0])
    return VGroup(lidm, left, right)


def ground7(width=6.0, top=0.0, depth=3.0, x0=0.0):
    blk = Rectangle(width=width, height=depth, fill_color=SOIL, fill_opacity=0.35, stroke_width=0
                    ).move_to([x0, top - depth / 2, 0])
    line = Line([x0 - width / 2, top, 0], [x0 + width / 2, top, 0], color=SOIL, stroke_width=4)
    return VGroup(blk, line)
