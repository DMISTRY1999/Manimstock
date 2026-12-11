"""Shared drawings, numbers and settings for Part I, Chapter 5 (flexible caisson skirts).
Guide pages for this chapter: 87-90 (guide lines 4827-4993). Thesis Sections 5.1-5.4, Eq. 5.1,
Tables 5.1-5.2, Fig. 5.1; it re-uses Section 2.6 (frame elements, Eqs 2.28-2.55) and the springs of
Chapter 3 (Eqs 3.11-3.25).

Everything a scene quotes a number from is coded here once:
  * Eq. 5.1 (Doherty et al. 2005): the blend K(J) between the surface footing K0 and the rigid caisson K_inf,
  * the relative skirt stiffness J = 2 (E_skirt / G_R) (d_skirt / D),
  * thin-ring section properties of the skirt,
  * a small 1D finite element model of a FLEXIBLE caisson ("our mini oxCaisson-LE"), built exactly the way the
    thesis describes (two-noded Timoshenko frame elements for the skirt, the Chapter 3 skirt springs along it,
    the Chapter 3 base springs lumped at the tip, a rigid lid at the top node). The thesis does not print this
    code; we wrote it for the course, and it reproduces thesis Table 5.1 to within about 1 %.

Everything is normalised: D = 1, G_R = 1, so stiffnesses come out as K_V/G_R D, K_M/G_R D^3, etc.
All "our calculation" numbers in the scenes and in notes/PartI_Ch05.md were computed with these functions.
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "common"))
sys.path.insert(0, str(HERE.parents[1] / "ch03"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403
from ch03_common import skirt_springs, base_springs, global_stiffness, k0s  # noqa: E402,F401

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 5 — Flexible caisson skirts"


class C5Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    """Small grey source line, e.g. src('thesis Eq. 5.1 · guide p. 88')."""
    return T(text, size=size, color=MUTED)


# ------------------------------------------------------------------ Eq. 5.1 and J
def J_rel(E_skirt, G_R, d_over_D):
    """Relative skirt stiffness, Eq. 5.1: J = 2 (E_skirt / G_R) (d_skirt / D). E and G in the same units."""
    return 2 * (E_skirt / G_R) * d_over_D


def blend_w(J, Jm, p):
    """Weight of the rigid limit in Eq. 5.1: w = (J/Jm)^p / (1 + (J/Jm)^p)."""
    r = (np.asarray(J, dtype=float) / Jm) ** p
    return r / (1 + r)


def K_eq51(J, K0, Kinf, Jm, p):
    """Eq. 5.1 (Doherty et al. 2005): K(J) = (K0 + (J/Jm)^p K_inf) / (1 + (J/Jm)^p) = (1-w) K0 + w K_inf."""
    w = blend_w(J, Jm, p)
    return (1 - w) * K0 + w * Kinf


# ------------------------------------------------------------------ the thin steel ring
def ring_props(D=8.0, d=0.03):
    """Exact annulus properties (thesis Section 2.6, guide p. 41) for mean diameter D and wall thickness d."""
    Ro, Ri = D / 2 + d / 2, D / 2 - d / 2
    A = np.pi * (Ro ** 2 - Ri ** 2)
    I = np.pi / 4 * (Ro ** 4 - Ri ** 4)
    return dict(A=A, I=I, J=2 * I, A_thin=np.pi * D * d, I_thin=np.pi / 8 * D ** 3 * d)


def skirt_to_soil(J, nus=0.25):
    """Axial, bending and torsional skirt stiffness divided by soil stiffness of matching units (thin ring):
    E A/(G_R D^2) = (pi/2) J,  E I/(G_R D^4) = (pi/16) J,  G_s J_s/(G_R D^4) = pi J / (16 (1 + nu_s))."""
    return dict(axial=np.pi / 2 * J, bending=np.pi / 16 * J, torsion=np.pi * J / (16 * (1 + nus)))


# ------------------------------------------------------------------ our mini flexible oxCaisson-LE
def _local(kh, kch, kcm, km, kv, kq):
    """Local spring matrix in the y-z plane, DOF order (s_y, s_z, theta_x, theta_z):
    p_y = k_h s_y + k_ch theta_x,  m_x = k_cm s_y + k_m theta_x,  p_z = k_v s_z,  q = k_q theta_z.
    (Consistent with thesis Eqs 3.4-3.9 and with s_y = S_y - z Theta_x of Eq. 2.3.)"""
    return np.array([[kh, 0, kch, 0], [0, kv, 0, 0], [kcm, 0, km, 0], [0, 0, 0, kq]], dtype=float)


def flex_model(nu, LD, J=75.0, dD=0.00375, nus=0.25, m=40, shift=0.0):
    """Assemble the 1D model of a caisson with a deformable skirt (thesis Section 5.2, frame elements of
    Section 2.6). D = 1, G_R = 1 (homogeneous soil), skirt E / G_R = J / (2 dD).

    shift : 0 = the thesis springs. shift = f moves a fraction f of the skirt's horizontal spring into the base
            springs, adjusted so that the RIGID-caisson stiffness (K_H, K_M, K_C) is exactly unchanged. It imitates
            springs "back-calculated" from global stiffness only (Section 5.4 of the thesis; our illustration).
    Returns (K, z): the global stiffness matrix (4 DOF per node, node 0 = the lid = RP) and the node depths."""
    s, b = skirt_springs(nu, LD), base_springs(nu, LD)
    E = J / (2 * dD)
    Gs = E / (2 * (1 + nus))
    rp = ring_props(D=1.0, d=dD)
    A, I, Js = rp["A"], rp["I"], rp["J"]
    kap = (1 + nus) / (2 + nus)                      # thin-walled tube (Hutchinson 2001), guide p. 41
    n = m + 1
    z = np.linspace(0, LD, n)
    Le = LD / m
    K = np.zeros((4 * n, 4 * n))
    gauss = [(0.5 - 0.5 / np.sqrt(3), 0.5), (0.5 + 0.5 / np.sqrt(3), 0.5)]
    for e in range(m):
        i, j = e, e + 1
        dofs = [4 * i + a for a in range(4)] + [4 * j + a for a in range(4)]
        ke = np.zeros((8, 8))
        bar = np.array([[1, -1], [-1, 1]])
        ke[np.ix_([1, 5], [1, 5])] += E * A / Le * bar         # stretching   (Eq. 2.30)
        ke[np.ix_([3, 7], [3, 7])] += Gs * Js / Le * bar        # twisting     (Eq. 2.31)
        ke[np.ix_([2, 6], [2, 6])] += E * I / Le * bar          # bending      (Eq. 2.32)
        Bg = np.zeros(8)                                        # shear strain ds_y/dz + theta_x (Eq. 2.33),
        Bg[0], Bg[4], Bg[2], Bg[6] = -1 / Le, 1 / Le, 0.5, 0.5  # one-point (reduced) integration: no locking
        ke += kap * Gs * A * Le * np.outer(Bg, Bg)
        for xi, w in gauss:                                     # skirt soil springs along the element
            zz = z[i] + xi * Le
            kh = s["h"] * (1 - shift)
            kl = _local(kh, s["chA"] * zz / LD + s["chB"], s["cm"], s["m"], s["v"], s["q"])
            Nm = np.zeros((4, 8))
            for d_ in range(4):
                Nm[d_, d_], Nm[d_, 4 + d_] = 1 - xi, xi
            ke += w * Le * Nm.T @ kl @ Nm
        K[np.ix_(dofs, dofs)] += ke
    # base springs lumped at the tip node; with shift > 0 they take over what the skirt gave up, so that the
    # rigid-caisson integrals of Eqs 3.4-3.9 are unchanged
    L = LD
    dh = shift * s["h"] * L
    dc = L * dh - shift * s["h"] * L ** 2 / 2
    dm = shift * s["h"] * L ** 3 / 3 - L ** 2 * dh + 2 * L * dc
    tip = [4 * (n - 1) + a for a in range(4)]
    K[np.ix_(tip, tip)] += _local(b["h"] + dh, b["ch"] + dc, b["cm"] + dc, b["m"] + dm, b["v"], b["q"])
    return K, z


def rigid_map(z):
    """Rigid body constraint (Eq. 2.3 / Eq. 2.52): every node follows RP. Columns: S_y, S_z, Theta_x, Theta_z."""
    R = np.zeros((4 * len(z), 4))
    for k, zz in enumerate(z):
        R[4 * k, 0], R[4 * k, 2] = 1, -zz
        R[4 * k + 1, 1] = R[4 * k + 2, 2] = R[4 * k + 3, 3] = 1
    return R


def global_K(nu, LD, J=75.0, rigid=False, **kw):
    """4x4 global stiffness at RP (order H, V, M, Q <-> S_y, S_z, Theta_x, Theta_z).
    rigid=True applies the rigid body constraint (Eqs 2.52-2.55); otherwise the skirt nodes are condensed out."""
    K, z = flex_model(nu, LD, J, **kw)
    if rigid:
        R = rigid_map(z)
        return R.T @ K @ R
    t, r = [0, 1, 2, 3], list(range(4, K.shape[0]))
    return K[np.ix_(t, t)] - K[np.ix_(t, r)] @ np.linalg.solve(K[np.ix_(r, r)], K[np.ix_(r, t)])


def global_stiffnesses(nu, LD, J=75.0, rigid=False, **kw):
    """The five normalised stiffnesses of the thesis: K_V/GD, K_Q/GD^3, K_H/GD, K_M/GD^3, K_C/GD^2."""
    Kg = global_K(nu, LD, J, rigid=rigid, **kw)
    return dict(KV=Kg[1, 1], KQ=Kg[3, 3], KH=Kg[0, 0], KM=Kg[2, 2], KC=0.5 * (Kg[0, 2] + Kg[2, 0]))


def deflected(nu, LD, J=75.0, load="H", **kw):
    """Displacements along the skirt when a unit load is applied at the lid (load = 'H', 'V', 'M' or 'Q').
    Returns z, the flexible profile, the rigid profile, both normalised by their own lid value."""
    K, z = flex_model(nu, LD, J, **kw)
    col = {"H": 0, "V": 1, "M": 2, "Q": 3}[load]
    comp = {"H": 0, "V": 1, "M": 2, "Q": 3}[load]
    F = np.zeros(K.shape[0])
    F[col] = 1.0
    u = np.linalg.solve(K, F)
    flex = u[comp::4]
    R = rigid_map(z)
    S = np.linalg.solve(R.T @ K @ R, np.eye(4)[col])
    rig = (R @ S)[comp::4]
    return z, flex / flex[0], rig / rig[0], flex[0], rig[0]


# ------------------------------------------------------------------ thesis tables
TABLE_51 = [  # thesis Table 5.1: L/D = 1, nu = 0.49, alpha = 0 (guide p. 89)
    ("K_V/G_R D", 6.39, 6.29, 1.55),
    ("K_H/G_R D", 6.34, 6.45, 1.8),
    ("K_M/G_R D³", 5.26, 5.25, 0.31),
    ("K_Q/G_R D³", 3.58, 3.63, 1.38),
    ("K_C/G_R D²", -3.19, -3.18, 0.26),
]
TABLE_52 = [  # thesis Table 5.2: avg diff and RMSPE (%), uniform soil and all profiles (guide p. 89)
    ("K_V", 1.07, 2.38, -2.37, 6.10),
    ("K_Q", 1.50, 1.64, 1.72, 2.60),
    ("K_H", 0.17, 3.82, 1.64, 7.69),
    ("K_M", 2.92, 3.61, -0.29, 4.79),
    ("K_C", 1.71, 7.09, 17.58, 24.20),
]


# ------------------------------------------------------------------ drawings
def skirt_line(top=(0, 2.0), L=3.6, color=STEEL, width=8, shape=None, amp=0.0, n=40):
    """The skirt drawn as a vertical line (the 1D model). shape(t) for t in [0,1] (0 = lid) bends it sideways
    by amp * shape(t); shape=None draws it straight."""
    x0, y0 = top
    pts = []
    for k in range(n + 1):
        t = k / n
        dx = amp * shape(t) if shape is not None else 0.0
        pts.append([x0 + dx, y0 - t * L, 0])
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([np.array(p) for p in pts])


def tube_section(D=2.6, L=3.0, t=0.05, top_y=1.6, color=STEEL, lid=0.1):
    """Side view of a thin-walled caisson: lid plus two thin skirt walls."""
    lidm = Rectangle(width=D + 2 * t, height=lid, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([0, top_y + lid / 2, 0])
    left = Rectangle(width=t, height=L, fill_color=color, fill_opacity=1, stroke_width=0
                     ).move_to([-D / 2, top_y - L / 2, 0])
    right = left.copy().move_to([D / 2, top_y - L / 2, 0])
    return VGroup(lidm, left, right)


def ground5(width=13.0, top=0.0, depth=4.4, x0=0.0):
    """Flat seabed with a soil block underneath."""
    blk = Rectangle(width=width, height=depth, fill_color=SOIL, fill_opacity=0.35, stroke_width=0
                    ).move_to([x0, top - depth / 2, 0])
    line = Line([x0 - width / 2, top, 0], [x0 + width / 2, top, 0], color=SOIL, stroke_width=4)
    return VGroup(blk, line)


def plot_axes(x_range, y_range, x_length=6.5, y_length=3.6, xlab="x", ylab="y", log_x=False):
    """Axes with labels; log_x draws log10 of x (x_range given in log10 units)."""
    ax = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20),
              x_axis_config=dict(include_numbers=not log_x), y_axis_config=dict(include_numbers=True))
    xl = MathTex(xlab, font_size=26, color=INK).next_to(ax.x_axis, DOWN, buff=0.35)
    yl = MathTex(ylab, font_size=26, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    g = VGroup(ax, xl, yl)
    if log_x:
        nums = VGroup(*[MathTex(f"10^{{{int(e)}}}", font_size=20, color=MUTED).next_to(ax.c2p(e, y_range[0]), DOWN,
                                                                                       buff=0.12)
                        for e in np.arange(x_range[0], x_range[1] + 0.01, 1)])
        g.add(nums)
    return g


def pushed(nu, LD, J=75.0, mode="slide", **kw):
    """Lid moved by a prescribed unit displacement, the other lid movements held at zero (as in the 3DFE
    tests of Table 3.1): mode 'slide' (S_y = 1), 'settle' (S_z = 1), 'tilt' (Theta_x = 1), 'twist' (Theta_z = 1).
    Returns z and the matching skirt movement along the depth (s_y, s_z, theta_x or theta_z); a rigid skirt
    would give exactly 1 everywhere (for 'tilt' compare theta_x)."""
    K, z = flex_model(nu, LD, J, **kw)
    c = {"slide": 0, "settle": 1, "tilt": 2, "twist": 3}[mode]
    t, r = [0, 1, 2, 3], list(range(4, K.shape[0]))
    ut = np.zeros(4)
    ut[c] = 1.0
    ur = np.linalg.solve(K[np.ix_(r, r)], -K[np.ix_(r, t)] @ ut)
    u = np.concatenate([ut, ur])
    return z, u[c::4]
