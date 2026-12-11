"""Chapter 3 calculations: the thesis's fine-tuned material laws, damage-state strains,
the damage envelope of a fibre section, and the new damage index.

Everything here follows the equations of Chapter 3 of the thesis (Chandra 2025). Where the
thesis's text extraction garbled an equation, the form used is the standard published model
the thesis names, and it was checked against the numbers the thesis prints in Table 3.1
(see check_table_3_1()). Units: N, mm, MPa (= N/mm2), strains in mm/mm.

Main entry points
-----------------
ro_alpha(fu_fy)                    Eq 3.1.1, the Ramberg-Osgood exponent
ro_strain(f, fy, fu_fy)            Eq 3.1 / 3.2, strain from stress
buckling_stress(...)               Eqs 3.3 to 3.6, the buckling-stress iteration (with history)
dhakal_maekawa(...)                Eq 3.7, post-buckling branch
reinhardt(eps, fck)                Eq 3.8, concrete in tension
carreira_chu(eps, fcp)             Eq 3.9, unconfined concrete
mander(eps, fcp, fccp, fck)        Eq 3.10, confined concrete
mander_fccp(fcp, fl)               Eq 3.10.4, confined strength from confining stress
damage_strains(...)                Eqs 3.11 to 3.15, strain of each damage state
plastic_hinge_length(...)          Eq 3.16 (Ning and Li 2016)
FibreSection / damage_envelope()   Section 3.3, the damage envelope
UDIN tables, di_history()          Section 3.4, Eq 3.18
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

ES = 200_000.0      # MPa, elastic modulus of reinforcement
EP = 0.002          # strain at 0.2% proof stress
E_SHT = 6_000.0     # MPa, strain-hardening modulus of ties (3% of Es)
EPS_FRACTURE = 0.05


# ----------------------------------------------------------------------------- steel
def ro_alpha(fu_fy: float) -> float:
    """Eq 3.1.1: Ramberg-Osgood exponent from the strength ratio fu/fy.
    alpha = 24.6181 - 9.65414 (fu/fy) + 0.0109621 exp[19.0647 - 10.1039 (fu/fy)];
    fu/fy = 1.25 gives 19.3817, as the thesis states."""
    return 24.6181 - 9.65414 * fu_fy + 0.0109621 * math.exp(19.0647 - 10.1039 * fu_fy)


def ro_strain(f, fy=500.0, fu_fy=1.25):
    """Eq 3.1 (tension) and 3.2 (compression up to buckling): eps = f/Es + eps_p (f/fy)^alpha."""
    f = np.asarray(f, float)
    return f / ES + EP * (np.abs(f) / fy) ** ro_alpha(fu_fy) * np.sign(f)


def ro_stress(eps, fy=500.0, fu_fy=1.25):
    """Inverse of ro_strain by bisection (vectorised), capped at fu."""
    eps = np.asarray(eps, float)
    s = np.sign(eps)
    e = np.abs(eps)
    lo = np.zeros_like(e)
    hi = np.full_like(e, fy * fu_fy)
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        big = ro_strain(mid, fy, fu_fy) > e
        hi = np.where(big, mid, hi)
        lo = np.where(big, lo, mid)
    return s * 0.5 * (lo + hi)


def tangent_modulus(f, fy=500.0, fu_fy=1.25):
    """Eq 3.6.1: EtL = [1/Es + (alpha eps_p / f)(f/fy)^alpha]^-1."""
    a = ro_alpha(fu_fy)
    return 1.0 / (1.0 / ES + a * EP / f * (f / fy) ** a)


def reduced_modulus_round(Et: float, E: float = ES) -> float:
    """Double-modulus (Engesser-von Karman) reduced modulus of a round bar.

    The bending neutral axis shifts until the loading side (tangent modulus Et) and the
    unloading side (elastic E) balance: Et Q_load = E Q_unload. Then
    Er = (Et I_load + E I_unload) / I. Eqs 3.6 to 3.6.3 are the closed form of this
    balance for a circle, written with the angle theta that locates the neutral axis."""
    y = np.linspace(-1, 1, 4001)
    w = 2 * np.sqrt(np.clip(1 - y ** 2, 0, None))
    dy = y[1] - y[0]

    def g(c):
        q1 = np.sum(((y - c) * w)[y > c]) * dy
        q2 = np.sum(((c - y) * w)[y < c]) * dy
        return Et * q1 - E * q2

    lo, hi = -0.999, 0.999
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    c = 0.5 * (lo + hi)
    i1 = np.sum((((y - c) ** 2) * w)[y > c]) * dy
    i2 = np.sum((((y - c) ** 2) * w)[y < c]) * dy
    return (Et * i1 + E * i2) / (math.pi / 4)


def cc_factor(gamma_bar: float) -> float:
    """Slenderness multiplying factor Cc as a function of the tie stiffness parameter.

    Fig 3.2 (adapted by the thesis from Russo 1988) is a chart; its data are not in the text,
    so this is a smooth stand-in with the same trend: Cc grows from small values when the ties
    are soft (the bar buckles over several tie spacings) towards about 4 when they are stiff
    (the bar is held fixed at every tie). ILLUSTRATIVE, used only for the teaching demo."""
    x = math.log10(max(gamma_bar, 1e-3))
    return 0.15 + 3.75 / (1 + math.exp(-1.6 * (x - 1.7)))


def buckling_stress(phi_L=25.0, phi_T=12.0, Sv=125.0, Sh_max=200.0, fy=500.0, fu_fy=1.25,
                    n_hist=10):
    """Steps 1 to 7 of Section 3.1.1.2: find the buckling stress fb and reduced modulus ErL.

    Step 1: gamma = E_shT A_T / S_h,max (a tie leg acting as an axial spring).
    Step 2: start with ErL = Es.
    Step 3: gamma_bar = gamma Sv^3 / (ErL I_L)                                   (Eq 3.4)
    Step 4: Cc from Fig 3.2 (here cc_factor), slenderness lam = Sv / (sqrt(Cc) phi_L)
    Step 5: fb = pi^2 ErL [(1/4)(sqrt(Cc) phi_L / Sv)]^2 = pi^2 ErL / (16 lam^2)    (Eq 3.5)
    Step 6: new ErL from the tangent modulus at fb (Eqs 3.6 to 3.6.3)
    Step 7: repeat until ErL and fb agree.
    The converged point is where the Eq 3.5 curve and the Eq 3.6 curve cross (Fig 3.4), so
    it is found here by bisection on that crossing; `hist` holds the first few passes of the
    plain step-by-step iteration, for drawing.
    Returns (fb, ErL, Cc, hist)."""
    A_T = math.pi * phi_T ** 2 / 4
    I_L = math.pi * phi_L ** 4 / 64
    gamma = E_SHT * A_T / Sh_max

    def fb_from_Er(Er):                      # Eqs 3.4 and 3.5
        Cc = cc_factor(gamma * Sv ** 3 / (Er * I_L))
        return math.pi ** 2 * Er * Cc * phi_L ** 2 / (16 * Sv ** 2), Cc

    def Er_from_fb(fb):                      # Eq 3.6
        return reduced_modulus_round(tangent_modulus(fb, fy, fu_fy))

    lo, hi = 0.3 * fy, 0.999 * fy * fu_fy
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if fb_from_Er(Er_from_fb(mid))[0] > mid:
            lo = mid
        else:
            hi = mid
    fb = 0.5 * (lo + hi)
    Er = Er_from_fb(fb)
    Cc = fb_from_Er(Er)[1]
    hist, E_i = [], ES
    for _ in range(n_hist):
        f_i = min(fb_from_Er(E_i)[0], 0.999 * fy * fu_fy)
        hist.append((E_i, f_i))
        E_i = 0.7 * E_i + 0.3 * Er_from_fb(f_i)
    return fb, Er, Cc, hist


def fb_curves(phi_L=25.0, phi_T=12.0, Sv=125.0, Sh_max=200.0, fy=500.0, fu_fy=1.25):
    """The two curves of Fig 3.4 as (ErL array, fb by Eq 3.5) and (ErL by Eq 3.6, fb array)."""
    A_T = math.pi * phi_T ** 2 / 4
    I_L = math.pi * phi_L ** 4 / 64
    gamma = E_SHT * A_T / Sh_max
    Ers = np.geomspace(1_000, 200_000, 160)   # log-spaced: Fig 3.4 is drawn on a log ErL axis
    fa = [math.pi ** 2 * E * cc_factor(gamma * Sv ** 3 / (E * I_L)) * phi_L ** 2 / (16 * Sv ** 2) for E in Ers]
    fbs = np.linspace(0.6 * fy, 0.995 * fy * fu_fy, 80)
    eb = [reduced_modulus_round(tangent_modulus(f, fy, fu_fy)) for f in fbs]
    return (Ers, np.array(fa)), (np.array(eb), fbs)


def fb_vs_slenderness(lams, fy=500.0, fu_fy=1.25):
    """Fig 3.3: buckling stress against lam = (1/sqrt(Cc))(Sv/phi_L), elastic (Euler with Es)
    or inelastic (reduced modulus at fb), whichever is lower."""
    out = []
    for lam in lams:
        lo, hi = 1.0, 0.999 * fy * fu_fy
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            E = reduced_modulus_round(tangent_modulus(mid, fy, fu_fy)) if mid > 0.4 * fy else ES
            if math.pi ** 2 * E / (16 * lam ** 2) > mid:
                lo = mid
            else:
                hi = mid
        out.append(0.5 * (lo + hi))
    return np.array(out)


def dhakal_maekawa(eps, fb, eps_b, fy=500.0, fu_fy=1.25, Sv=125.0, phi_L=25.0):
    """Eq 3.7, post-buckling compression branch (strains positive in compression).

    eps* / eps_y  = 55 - 2.3 sqrt(fy/100) (Sv/phi_L),   kept within [7, eps_u/eps_y]   (3.7.1)
    f* / f*_st    = 1.1 - 0.016 sqrt(fy/100) (Sv/phi_L)                                (3.7.2)
    eps_b..eps*:  f = f_st [1 - (1 - f*/f*_st)(eps - eps_b)/(eps* - eps_b)]
    beyond eps*:  f = f* - 0.02 Es (eps - eps*), not below 0.2 fy."""
    eps = np.asarray(eps, float)
    eps_y = EP + fy / ES                                   # Eq 3.14
    k = math.sqrt(fy / 100) * Sv / phi_L
    eps_u = float(ro_strain(fy * fu_fy * 0.9999, fy, fu_fy))
    r_eps = min(max(55 - 2.3 * k, 7.0), eps_u / eps_y)
    e_star = r_eps * eps_y
    r_f = 1.1 - 0.016 * k
    fst = ro_stress(eps, fy, fu_fy)
    fst_star = float(ro_stress(e_star, fy, fu_fy))
    f_star = r_f * fst_star
    pre = ro_stress(eps, fy, fu_fy)
    mid = fst * (1 - (1 - r_f) * (eps - eps_b) / (e_star - eps_b))
    post = np.maximum(f_star - 0.02 * ES * (eps - e_star), 0.2 * fy)
    f = np.where(eps <= eps_b, np.minimum(pre, fb), np.where(eps <= e_star, mid, post))
    return f, e_star, f_star


# --------------------------------------------------------------------------- concrete
def ec_irc(fck: float) -> float:
    """Eq 3.8.4: Ec = 22,000 [(fck + 10)/12.5]^0.3 MPa (IRC 112, fck = cube strength)."""
    return 22_000 * ((fck + 10) / 12.5) ** 0.3


def reinhardt(eps, fck=35.0, c=0.318):
    """Eq 3.8: linear to ft = 0.259 fck^(2/3) at eps_ctp = ft/Ec, then
    ft [1 - ((eps - eps_ctp)/(eps_ctu - eps_ctp))^c] down to zero at eps_ctu = 4 eps_ctp."""
    Ec = ec_irc(fck)
    ft = 0.259 * fck ** (2 / 3)
    e1 = ft / Ec
    e2 = 4 * e1
    eps = np.asarray(eps, float)
    x = np.clip((eps - e1) / (e2 - e1), 0, 1)
    f = np.where(eps <= e1, Ec * eps, ft * (1 - x ** c))
    return np.where(eps < 0, 0.0, f)


def cc_peak_strain(fcp):
    """Eq 3.9.2: eps_cp = (0.71 fcp + 168) x 1e-5, fcp in MPa."""
    return (0.71 * fcp + 168) * 1e-5


def carreira_chu(eps, fcp=23.45):
    """Eq 3.9: f = fcp beta x / (beta - 1 + x^beta), x = eps/eps_cp, beta = (fcp/32.4)^3 + 1.55."""
    beta = (fcp / 32.4) ** 3 + 1.55
    x = np.clip(np.asarray(eps, float), 0, None) / cc_peak_strain(fcp)
    return fcp * beta * x / (beta - 1 + x ** beta)


def mander_fccp(fcp, fl):
    """Eq 3.10.4: fccp = fcp [-1.254 + 2.254 sqrt(1 + 7.94 fl/fcp) - 2 fl/fcp]."""
    r = fl / fcp
    return fcp * (-1.254 + 2.254 * math.sqrt(1 + 7.94 * r) - 2 * r)


def mander(eps, fcp, fccp, fck):
    """Eq 3.10: f = fccp x r / (r - 1 + x^r), x = eps/eps_ccp,
    eps_ccp = eps_cp [1 + 5 (fccp/fcp - 1)], r = Ec / (Ec - fccp/eps_ccp)."""
    eccp = cc_peak_strain(fcp) * (1 + 5 * (fccp / fcp - 1))
    Ec = ec_irc(fck)
    r = Ec / (Ec - fccp / eccp)
    x = np.clip(np.asarray(eps, float), 0, None) / eccp
    return fccp * x * r / (r - 1 + x ** r)


def kent_park_ecu(fcp):
    """Eq 3.12: spalling strain eps_cu = (3 + 0.29 fcp) / (145 fcp - 1000), fcp in MPa
    (the Kent-Park strain at 50% of peak on the falling branch)."""
    return (3 + 0.29 * fcp) / (145 * fcp - 1000)


def rect_confinement(Bcx, Bcy, nsx, nsy, ncx, ncy, Shx, Shy, Sv, phi_T, nL, phi_L, fyT):
    """Eqs 3.10.5a to 3.10.5e: effective confining stresses fMx, fMy for a rectangular core.
    K3r = [1 - (ncx Shx^2 + ncy Shy^2)/(6 Bcx Bcy)] (1 - Sv/2Bcx)(1 - Sv/2Bcy) / (1 - rho_L,core)."""
    A_T = math.pi * phi_T ** 2 / 4
    A_L = math.pi * phi_L ** 2 / 4
    rho_cc = nL * A_L / (Bcx * Bcy)
    K = ((1 - (ncx * Shx ** 2 + ncy * Shy ** 2) / (6 * Bcx * Bcy))
         * (1 - Sv / (2 * Bcx)) * (1 - Sv / (2 * Bcy)) / (1 - rho_cc))
    rx = nsx * A_T / (Sv * Bcy)
    ry = nsy * A_T / (Sv * Bcx)
    return K, K * rx * fyT, K * ry * fyT


@dataclass
class DamageStrains:
    eps_ctp: float   # cracking, Eq 3.11
    eps_y: float     # yielding, Eq 3.14
    eps_cu: float    # spalling, Eq 3.12
    eps_b: float     # buckling, Eq 3.15
    eps_ccu: float   # crushing, Eq 3.13
    eps_f: float     # fracture (0.05)
    fb: float
    fccp: float


def damage_strains(fck=35.0, fy=500.0, fu_fy=1.25, fccp=None, fb=None):
    """Eqs 3.11 to 3.15 with fcp = 0.67 fck."""
    fcp = 0.67 * fck
    ft = 0.259 * fck ** (2 / 3)
    eps_ctp = ft / ec_irc(fck)
    eps_y = EP + fy / ES
    eps_cu = kent_park_ecu(fcp)
    fccp = fccp or 1.4 * fcp
    eps_ccu = eps_cu * (1 + 5 * (fccp / fcp - 1))         # Eq 3.13, Zahn-Park-Priestley
    fb = fb or 1.08 * fy
    eps_b = float(ro_strain(fb, fy, fu_fy))                # Eq 3.15
    return DamageStrains(eps_ctp, eps_y, eps_cu, eps_b, eps_ccu, EPS_FRACTURE, fb, fccp)


def check_table_3_1():
    """Recompute some Table 3.1 entries from the equations (returns rows of
    (specimen, quantity, thesis value, computed value))."""
    spec = {  # name: fcp, fy, fu/fy, fb, fccp
        "GillS3": (21.4, 375, 1.695, 538.34, 32.58),
        "Ghee81U3": (23.6, 427, 1.25, 455.75, 37.13),
        "Tanaka90U9": (26.9, 432, 1.25, 485.41, 40.0),
        "BaeS17-3UT": (43.4, 496.42, 1.28, 539.80, 60.11),
    }
    thesis = {
        "GillS3": dict(eps_y=0.00387, eps_b=0.04335, eps_cp=0.00183, eps_cu=0.00438, eps_ccu=0.01581, ft=2.61),
        "Ghee81U3": dict(eps_y=0.00413, eps_b=0.00935, eps_cp=0.00185, eps_cu=0.00406, eps_ccu=0.01571, ft=2.78),
        "Tanaka90U9": dict(eps_y=0.00416, eps_b=0.02158, eps_cp=0.00187, eps_cu=0.00372, eps_ccu=0.01278, ft=3.03),
        "BaeS17-3UT": dict(eps_y=0.00448, eps_b=0.01122, eps_cp=0.00199, eps_cu=0.00294, eps_ccu=0.00861, ft=4.18),
    }
    rows = []
    for k, (fcp, fy, r, fb, fccp) in spec.items():
        fck = fcp / 0.67
        ecu = kent_park_ecu(fcp)
        calc = dict(eps_y=EP + fy / ES, eps_b=float(ro_strain(fb, fy, r)), eps_cp=cc_peak_strain(fcp),
                    eps_cu=ecu, eps_ccu=ecu * (1 + 5 * (fccp / fcp - 1)), ft=0.259 * fck ** (2 / 3))
        for q in calc:
            rows.append((k, q, thesis[k][q], calc[q]))
    return rows


def plastic_hinge_length(H, d, phi_L, P_over_Pc):
    """Eq 3.16 (Ning and Li 2016): Lp = (0.042 + 0.072 P/Pc) H + 0.298 d + 6.407 phi_L."""
    return (0.042 + 0.072 * P_over_Pc) * H + 0.298 * d + 6.407 * phi_L


# --------------------------------------------------------------------- fibre section
@dataclass
class FibreSection:
    """Square RC section discretised into concrete fibres (cover and core) and bars."""
    B: float = 1300.0
    cover: float = 50.0
    n_side_bars: int = 32           # bars along each face (corners counted once)
    phi_L: float = 25.0
    fck: float = 35.0
    fy: float = 500.0
    fu_fy: float = 1.25
    n_grid: int = 44
    fccp: float = 0.0
    fb: float = 0.0
    strains: DamageStrains = field(init=False)

    def __post_init__(self):
        B, c = self.B, self.cover
        h = B / self.n_grid
        g = (np.arange(self.n_grid) + 0.5) * h - B / 2
        X, Y = np.meshgrid(g, g)
        self.cx, self.cy = X.ravel(), Y.ravel()
        self.ca = np.full(self.cx.size, h * h)
        core_half = B / 2 - c
        self.is_core = (np.abs(self.cx) < core_half) & (np.abs(self.cy) < core_half)
        # bars on the perimeter of the core
        n = self.n_side_bars
        t = np.linspace(-core_half, core_half, n)
        bx = np.concatenate([t, t, np.full(n - 2, -core_half), np.full(n - 2, core_half)])
        by = np.concatenate([np.full(n, -core_half), np.full(n, core_half), t[1:-1], t[1:-1]])
        self.sx, self.sy = bx, by
        self.sa = np.full(bx.size, math.pi * self.phi_L ** 2 / 4)
        self.fcp = 0.67 * self.fck
        if not self.fccp:
            self.fccp = 1.45 * self.fcp
        if not self.fb:
            self.fb = 1.06 * self.fy
        self.strains = damage_strains(self.fck, self.fy, self.fu_fy, self.fccp, self.fb)
        self.Ag = B * B

    # material laws used for the section (compression positive for concrete, tension
    # positive for steel inside steel_stress; the section works with compression positive)
    def conc_stress(self, e):
        s = self.strains
        cover = carreira_chu(e, self.fcp)
        cover = np.where(e > s.eps_cu * 1.6, 0.0, cover)          # spalled cover carries nothing
        core = mander(e, self.fcp, self.fccp, self.fck)
        comp = np.where(self.is_core, core, cover)
        tens = -reinhardt(-e, self.fck)
        return np.where(e >= 0, comp, tens)

    def steel_stress(self, e):
        """e positive = compression."""
        s = self.strains
        t = -ro_stress(np.clip(-e, 0, None), self.fy, self.fu_fy)
        c = np.minimum(ro_stress(np.clip(e, 0, None), self.fy, self.fu_fy), self.fb)
        c = np.where(e > s.eps_b, np.maximum(self.fb * (1 - (e - s.eps_b) / 0.04), 0.2 * self.fy), c)
        t = np.where(-e > s.eps_f, 0.0, t)
        return np.where(e >= 0, c, t)

    def axial(self, e0, phi, th):
        """Axial force (N, compression positive) for centroid strain e0 and curvature phi
        bending about the axis perpendicular to direction th (compression on the -th side)."""
        u = np.cos(th) * self.cx + np.sin(th) * self.cy
        us = np.cos(th) * self.sx + np.sin(th) * self.sy
        ec = e0 - phi * u
        es = e0 - phi * us
        return np.sum(self.conc_stress(ec) * self.ca) + np.sum(self.steel_stress(es) * self.sa), ec, es

    def solve_e0(self, P, phi, th):
        lo, hi = -0.045, 0.03   # lower end stays below the fracture strain, so every bar still pulls
        flo = self.axial(lo, phi, th)[0] - P
        fhi = self.axial(hi, phi, th)[0] - P
        if flo > 0 or fhi < 0:
            return None
        for _ in range(45):
            mid = 0.5 * (lo + hi)
            fm = self.axial(mid, phi, th)[0] - P
            if fm > 0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    def state_measures(self, P, phi, th):
        """Governing strain of each damage state at (P, phi, th), or None if P can't be held."""
        e0 = self.solve_e0(P, phi, th)
        if e0 is None:
            return None
        _, ec, es = self.axial(e0, phi, th)
        cover = ~self.is_core
        return {
            "C": float(np.max(-ec)),                  # concrete tension
            "Y": float(np.max(-es)),                  # bar tension
            "S": float(np.max(ec[cover])),            # cover compression
            "B": float(np.max(es)),                   # bar compression
            "Cr": float(np.max(ec[self.is_core])),    # core compression
            "F": float(np.max(-es)),                  # bar tension (fracture)
        }


STATE_ORDER = ["C", "Y", "S", "B", "Cr", "F"]
STATE_NAMES = {"C": "cracking", "Y": "yielding", "S": "spalling", "B": "buckling",
               "Cr": "crushing", "F": "fracture"}
STATE_VALUE = {"C": 1, "Y": 3, "S": 6, "B": 12, "Cr": 14, "F": 21}


def limit_of(sec: FibreSection, k: str) -> float:
    s = sec.strains
    return {"C": s.eps_ctp, "Y": s.eps_y, "S": s.eps_cu, "B": s.eps_b, "Cr": s.eps_ccu, "F": s.eps_f}[k]


def curvature_to_disp(phi, H, Lp, phi_ref):
    """Cantilever tip displacement: elastic up to phi_ref (phi H^2/3), then a plastic
    hinge of length Lp at the base rotates by (phi - phi_ref) Lp."""
    if phi <= phi_ref:
        return phi * H ** 2 / 3
    return phi_ref * H ** 2 / 3 + (phi - phi_ref) * Lp * (H - Lp / 2)


def damage_envelope(sec: FibreSection, H=10_000.0, p_ratios=None, angles_deg=None, phi_max=1.2e-4):
    """Section 3.3.1 on a fibre section: for each axial load and direction, push the
    curvature up and record the tip displacement at which each damage strain is first reached.

    Returns {p_ratio: {state: [(angle_deg, displacement_mm or None), ...]}} with angles 0 to 90
    (mirror for the full circle; the section is bi-symmetric)."""
    p_ratios = p_ratios if p_ratios is not None else [-0.28, -0.15, -0.05, 0.05, 0.15, 0.28]
    angles_deg = angles_deg if angles_deg is not None else list(range(0, 91, 5))
    phi_ref = 2.1 * sec.strains.eps_y / sec.B
    out = {}
    for pr in p_ratios:
        P = pr * sec.fck * sec.Ag
        Lp = plastic_hinge_length(H, sec.B, sec.phi_L, max(pr, 0) / 0.67)
        res = {k: [] for k in STATE_ORDER}
        for a in angles_deg:
            th = math.radians(a)
            phis = np.geomspace(2e-8, phi_max, 140)
            prev = None
            found = {}
            for phi in phis:
                m = sec.state_measures(P, phi, th)
                if m is None:
                    break
                for k in STATE_ORDER:
                    if k in found:
                        continue
                    if m[k] >= limit_of(sec, k):
                        # interpolate between previous and this curvature
                        if prev is not None and prev[1][k] < limit_of(sec, k):
                            p0, m0 = prev
                            w = (limit_of(sec, k) - m0[k]) / (m[k] - m0[k])
                            phik = p0 + w * (phi - p0)
                        else:
                            phik = phi
                        found[k] = curvature_to_disp(phik, H, Lp, phi_ref)
                prev = (phi, m)
                if len(found) == len(STATE_ORDER):
                    break
            for k in STATE_ORDER:
                res[k].append((a, found.get(k)))
        out[pr] = res
    return out


# --------------------------------------------------------------- damage identification
DAMAGE_SCENARIOS = [  # (label, UDIN, QDI) as in Table 3.2
    ("ND", 0, "None"),
    ("C", 1, "Slight"), ("C+Y", 4, "Slight"),
    ("S", 6, "Moderate"), ("C+S", 7, "Moderate"), ("C+Y+S", 10, "Moderate"),
    ("S+B", 18, "Extensive"), ("C+S+B", 19, "Extensive"), ("S+Cr", 20, "Extensive"),
    ("C+S+Cr", 21, "Extensive"), ("C+Y+S+B", 22, "Extensive"), ("C+Y+S+Cr", 24, "Extensive"),
    ("C+Y+F", 25, "Collapse"), ("C+Y+S+F", 31, "Collapse"), ("S+Cr+B", 32, "Collapse"),
    ("C+S+Cr+B", 33, "Collapse"), ("C+Y+S+Cr+B", 36, "Collapse"), ("C+Y+S+B+F", 43, "Collapse"),
    ("C+Y+S+Cr+F", 45, "Collapse"),
]

# Table 3.3: damage sequence number -> sequence of UDINs.
# Three rows as printed in the thesis break the rule that each step adds exactly one damage state:
#   DSN 25 printed 1-7-10-24-43 (24 -> 43 drops crushing), DSN 29 printed 1-7-19-24-36 and
#   DSN 30 printed 1-7-19-24-45 (19 -> 24 swaps buckling for yielding + crushing).
# The one-step rule (valid_routes below) gives exactly 64 routes, and these three are the ones
# missing from the printed table, so they are used here: 1-7-10-24-36, 1-7-21-24-36, 1-7-21-24-45.
DSN_PRINTED_TYPOS = {25: "1-7-10-24-36", 29: "1-7-21-24-36", 30: "1-7-21-24-45"}
DSN_TABLE = {
    1: "1", 2: "1-4", 3: "1-7", 4: "1-4-10", 5: "1-4-25", 6: "1-7-10", 7: "1-7-19", 8: "1-7-21",
    9: "1-4-10-22", 10: "1-4-10-24", 11: "1-4-10-31", 12: "1-7-10-22", 13: "1-7-10-24",
    14: "1-7-10-31", 15: "1-7-19-22", 16: "1-7-19-33", 17: "1-7-21-24", 18: "1-7-21-33",
    19: "1-4-10-22-36", 20: "1-4-10-22-43", 21: "1-4-10-24-36", 22: "1-4-10-24-45",
    23: "1-7-10-22-36", 24: "1-7-10-22-43", 25: "1-7-10-24-36", 26: "1-7-10-24-45",
    27: "1-7-19-22-36", 28: "1-7-19-22-43", 29: "1-7-21-24-36", 30: "1-7-21-24-45", 31: "6",
    32: "6-7", 33: "6-18", 34: "6-20", 35: "6-7-10", 36: "6-7-19", 37: "6-7-21", 38: "6-18-19",
    39: "6-18-32", 40: "6-20-21", 41: "6-20-32", 42: "6-7-10-22", 43: "6-7-10-24", 44: "6-7-10-31",
    45: "6-7-19-22", 46: "6-7-19-33", 47: "6-7-21-24", 48: "6-7-21-33", 49: "6-18-19-22",
    50: "6-18-19-33", 51: "6-20-21-24", 52: "6-20-21-33", 53: "6-7-10-22-36", 54: "6-7-10-22-43",
    55: "6-7-10-24-36", 56: "6-7-10-24-45", 57: "6-7-19-22-36", 58: "6-7-19-22-43",
    59: "6-7-21-24-36", 60: "6-7-21-24-45", 61: "6-18-19-22-36", 62: "6-18-19-22-43",
    63: "6-20-21-24-36", 64: "6-20-21-24-45",
}


def valid_routes():
    """All damage sequences (Fig 3.15) built from Table 3.2 by adding one state at a time,
    starting from cracking (1) or spalling alone (6), and stopping at collapse.
    Returns (routes, successor map). The thesis counts 64."""
    lab = {u: set(l.split("+")) for l, u, q in DAMAGE_SCENARIOS if u}
    coll = {u for l, u, q in DAMAGE_SCENARIOS if q == "Collapse"}
    succ = {u: sorted(v for v in lab if lab[u] < lab[v] and len(lab[v] - lab[u]) == 1)
            for u in lab if u not in coll}

    def walk(u, pre=()):
        out = [pre + (u,)]
        for v in succ.get(u, []):
            out += walk(v, pre + (u,))
        return out
    return walk(1) + walk(6), succ


def qdi(udin: float) -> str:
    """Qualitative Damage Identifier of a UDIN or DI (Table 3.2 ranges)."""
    if udin < 1:
        return "None"
    if udin < 5:
        return "Slight"
    if udin < 11:
        return "Moderate"
    if udin < 25:
        return "Extensive"
    return "Collapse"


def is_collapse(states: set) -> bool:
    """Theoretical collapse: fracture, or both crushing and buckling (in either order)."""
    return "F" in states or ("Cr" in states and "B" in states)


def di_history(path, env_slice, order=None):
    """Eq 3.18 along a displacement path at one axial-load slice.

    path: array of (dx, dy) in mm.  env_slice: {state: [(angle, disp)...]} for 0..90 deg.
    DI_i = max(DI_{i-1}, UDIN_i + (|d_i| - |d_PDS|)/(|d_SDS| - |d_PDS|)) while UDIN_i < 25,
    and DI_i = UDIN_i once UDIN_i >= 25. PDS/SDS = envelope of the preceding/succeeding damage
    state along the direction of d_i (preceding = the last state attained so far, in the
    envelope order at that direction; succeeding = the next one outward)."""
    def env_r(state, ang):
        a = abs(math.degrees(ang)) % 180
        a = 180 - a if a > 90 else a
        pts = [(x, d) for x, d in env_slice[state] if d is not None]
        if not pts:
            return math.inf
        xs, ds = zip(*pts)
        return float(np.interp(a, xs, ds))

    attained: list[str] = []
    di = 0.0
    out = []
    for dx, dy in path:
        r = math.hypot(dx, dy)
        ang = math.atan2(dy, dx)
        radii = {k: env_r(k, ang) for k in STATE_ORDER}
        for k in sorted(STATE_ORDER, key=lambda s: radii[s]):
            if r >= radii[k] and k not in attained:
                attained.append(k)
        udin = sum(STATE_VALUE[k] for k in attained)
        if is_collapse(set(attained)):
            di = max(di, float(udin))
        else:
            ordered = sorted(STATE_ORDER, key=lambda s: radii[s])
            inner = [k for k in ordered if k in attained]
            outer = [k for k in ordered if k not in attained]
            r_pds = radii[inner[-1]] if inner else 0.0
            r_sds = radii[outer[0]] if outer else r_pds + 1.0
            frac = 0.0 if r <= r_pds else min((r - r_pds) / max(r_sds - r_pds, 1e-9), 0.999)
            di = max(di, udin + frac)
        out.append((di, udin, list(attained)))
    return out
