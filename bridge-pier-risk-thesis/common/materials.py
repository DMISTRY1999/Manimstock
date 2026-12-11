"""Material laws and small analyses used to draw the Chapter 2 constitutive-law and
analysis figures (thesis Sections 2.5.1 to 2.5.5).

The thesis shows these curves as figures without printing the formulas. The functions
here use the standard forms from the original papers, so the shapes on screen are real
calculations, not hand-drawn sketches. Units: MPa and mm/mm unless a docstring says
"normalised".

Contents
  ramberg_osgood_strain   monotonic steel (Ramberg and Osgood 1943)
  menegotto_pinto         cyclic steel, Giuffre-Menegotto-Pinto form (1973), normalised
  hognestad, kent_park,   unconfined concrete in compression
  carreira_chu
  mander_confined         confined concrete (Mander, Priestley and Park 1988)
  tension_law             four concrete-in-tension laws (Brittle, Linear, Hordijk, Reinhardt)
  moment_curvature        fibre-section M-phi of a square pier (used for Fig 2.31)
  elastoplastic_sdof      nonlinear SDOF response history (used for the NRHA demo)
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import brentq


# ----------------------------------------------------------------------------- steel
def ramberg_osgood_strain(sig, E=200_000.0, fy=500.0, n=10.0):
    """Ramberg-Osgood: strain = elastic part + 0.002 (sigma/fy)^n."""
    return sig / E + 0.002 * (np.abs(sig) / fy) ** n * np.sign(sig)


def menegotto_pinto(strains, b=0.01, R0=20.0, a1=18.5, a2=0.15, unload_soft=0.0):
    """Cyclic steel stress for a strain history, in normalised units (E = fy = eps_y = 1).

    sigma* = b eps* + (1 - b) eps* / (1 + |eps*|^R)^(1/R),  eps* = (eps - eps_r)/(eps_0 - eps_r)
    R = R0 - a1 xi / (a2 + xi) shrinks with the plastic excursion xi, which rounds the
    curve after each reversal (the Bauschinger effect).
    unload_soft > 0 lowers the unloading modulus as plastic strain grows: a simple
    stand-in for the Dodd-Restrepo idea, used only to show the difference on screen.
    """
    E = 1.0
    direction = 1
    er, sr = 0.0, 0.0
    e0, s0 = 1.0, 1.0
    R = R0
    prev_e, prev_s = 0.0, 0.0
    out = []
    ep_acc = 0.0
    for e in strains:
        d = np.sign(e - prev_e) if e != prev_e else direction
        if d != direction and d != 0:
            # reversal at the previous point
            xi = abs(prev_e - e0)
            R = max(R0 - a1 * xi / (a2 + xi), 1.5)
            er, sr = prev_e, prev_s
            ep_acc += abs(prev_e - prev_s)
            Eu = E * (1.0 - unload_soft * min(1.0, ep_acc / 8.0))
            # asymptote: line of slope Eu through the reversal point meets the hardening
            # line of slope bE through (d, d) (kinematic shift of the yield asymptote)
            e0 = (d * (1 - b) - sr + Eu * er) / (Eu - b * E)
            s0 = sr + Eu * (e0 - er)
            direction = d
        es = (e - er) / (e0 - er) if e0 != er else 0.0
        ss = b * es + (1 - b) * es / (1 + abs(es) ** R) ** (1 / R)
        s = ss * (s0 - sr) + sr
        out.append(s)
        prev_e, prev_s = e, s
    return np.array(out)


def strain_history(amps=(2, 4, 6), n=120):
    """Symmetric cycles of growing amplitude, starting from zero (normalised strain)."""
    pts = [0.0]
    for a in amps:
        pts += [a, -a]
    pts.append(0.0)
    path = []
    for p, q in zip(pts[:-1], pts[1:]):
        path += list(np.linspace(p, q, n, endpoint=False))
    path.append(pts[-1])
    return np.array(path)


# --------------------------------------------------------------- concrete, compression
def hognestad(eps, fc=40.0):
    """Parabola to fc at eps0 = 2fc/Ec, then a straight line to 0.85fc at 0.0038."""
    Ec = 5000 * np.sqrt(fc)
    e0 = 2 * fc / Ec
    eps = np.asarray(eps, float)
    up = fc * (2 * eps / e0 - (eps / e0) ** 2)
    down = fc * (1 - 0.15 * (eps - e0) / (0.0038 - e0))
    return np.where(eps <= e0, up, np.where(eps <= 0.0038, down, np.nan))


def kent_park_eps50(fc):
    """Strain at 50% of peak on the falling branch, Kent and Park (1971), unconfined.
    SI form of (3 + 0.002 f'c) / (f'c - 1000) in psi: (3 + 0.29 fc) / (145 fc - 1000), fc in MPa."""
    return (3 + 0.29 * fc) / (145 * fc - 1000)


def kent_park_ult(fc):
    """Strain where the Kent-Park falling branch reaches 20% of the peak."""
    Z = 0.5 / (kent_park_eps50(fc) - 0.002)
    return 0.002 + 0.8 / Z


def kent_park(eps, fc=40.0):
    e0 = 0.002
    e50 = kent_park_eps50(fc)
    Z = 0.5 / (e50 - e0)
    eps = np.asarray(eps, float)
    up = fc * (2 * eps / e0 - (eps / e0) ** 2)
    down = fc * (1 - Z * (eps - e0))
    eu = e0 + 0.8 / Z            # down to 20% of peak
    return np.where(eps <= e0, up, np.where(eps <= eu, down, np.nan))


def carreira_chu(eps, fc=40.0, eu=None):
    """Carreira and Chu (1985), Popovics-type single expression."""
    e0 = (0.71 * fc + 168) * 1e-5
    beta = (fc / 32.4) ** 3 + 1.55
    x = np.asarray(eps, float) / e0
    f = fc * beta * x / (beta - 1 + x ** beta)
    if eu is not None:
        f = np.where(np.asarray(eps) <= eu, f, np.nan)
    return f


def carreira_chu_peak_strain(fc):
    return (0.71 * fc + 168) * 1e-5


def mander_confined(fco=40.0, s=100.0, db_h=12.0, dc=500.0, fyh=415.0, ke=0.75, esu=0.09):
    """Mander-Priestley-Park confined concrete for a square column core.

    Returns (strain array, stress array, fcc, eps_cc, eps_cu).
    Lateral pressure fl' = 0.5 ke rho_s fyh, peak fcc = K fco with
    K = -1.254 + 2.254 sqrt(1 + 7.94 fl'/fco) - 2 fl'/fco, eps_cc = 0.002 (1 + 5 (K - 1)).
    Ultimate strain eps_cu = 0.004 + 1.4 rho_s fyh esu / fcc (hoop fracture, energy balance).
    """
    Ab = np.pi * db_h ** 2 / 4
    rho_s = 4 * Ab / (s * dc)
    fl = 0.5 * ke * rho_s * fyh
    r_ = fl / fco
    K = -1.254 + 2.254 * np.sqrt(1 + 7.94 * r_) - 2 * r_
    fcc = K * fco
    ecc = 0.002 * (1 + 5 * (K - 1))
    Ec = 5000 * np.sqrt(fco)
    Esec = fcc / ecc
    r = Ec / (Ec - Esec)
    ecu = 0.004 + 1.4 * rho_s * fyh * esu / fcc
    eps = np.linspace(1e-6, ecu, 300)
    x = eps / ecc
    f = fcc * x * r / (r - 1 + x ** r)
    return eps, f, fcc, ecc, ecu


# ------------------------------------------------------------------ concrete, tension
def tension_law(eps, kind, fc=40.0, eu_mult=12.0):
    """Concrete in tension. Linear up to ft = 0.7 sqrt(fc) at eps_cr, then:
    Brittle: drops to zero; Linear: straight line to zero at eu = eu_mult * eps_cr;
    Hordijk: [1 + (3x)^3] e^(-6.93x) - x (1 + 27) e^(-6.93);
    Reinhardt: 1 - x^0.31 (x = post-peak strain over its ultimate value)."""
    Ec = 5000 * np.sqrt(fc)
    ft = 0.7 * np.sqrt(fc)
    ecr = ft / Ec
    eu = eu_mult * ecr
    eps = np.asarray(eps, float)
    x = np.clip((eps - ecr) / (eu - ecr), 0, 1)
    if kind == "Brittle":
        post = np.zeros_like(x)
    elif kind == "Linear":
        post = 1 - x
    elif kind == "Hordijk":
        post = (1 + (3 * x) ** 3) * np.exp(-6.93 * x) - x * 28 * np.exp(-6.93)
    else:  # Reinhardt
        post = 1 - x ** 0.31
    f = np.where(eps <= ecr, Ec * eps, ft * post)
    return np.where(eps < 0, 0.0, f)


def moment_curvature(kind, b=2000.0, h=2000.0, fc=40.0, rho=0.01, fy=500.0, Es=200_000.0,
                     axial_ratio=0.05, phis=None, nfib=200):
    """Fibre M-phi of a square pier section (Fig 2.31). Compression positive for
    concrete (Hognestad, extended flat), tension from tension_law(kind). Steel is
    elastic-perfectly plastic, spread in 10 layers. Returns (phi [1/mm], M [kNm])."""
    if phis is None:
        phis = np.linspace(1e-9, 1.6e-6, 120)
    y = (np.arange(nfib) + 0.5) / nfib * h - h / 2          # fibre centroids, + = top
    Af = b * h / nfib
    ys = np.linspace(-h / 2 + 75, h / 2 - 75, 10)
    As = rho * b * h / 10
    P = axial_ratio * fc * b * h
    Ec = 5000 * np.sqrt(fc)
    e0 = 2 * fc / Ec

    def conc(e):           # e > 0 compression
        comp = np.where(e <= e0, fc * (2 * e / e0 - (e / e0) ** 2), fc)
        ten = -tension_law(-e, kind, fc)
        return np.where(e >= 0, comp, ten)

    def forces(ec, phi):   # ec = strain at centroid (compression +), phi rotates top into compression
        e = ec + phi * y
        es = ec + phi * ys
        sc = conc(e)
        ss = np.clip(Es * es, -fy, fy)
        N = np.sum(sc * Af) + np.sum(ss * As)
        M = np.sum(sc * Af * y) + np.sum(ss * As * ys)
        return N, M

    Ms = []
    for phi in phis:
        g = lambda ec: forces(ec, phi)[0] - P
        ec = brentq(g, -0.01, 0.01)
        Ms.append(forces(ec, phi)[1] / 1e6)   # kNm
    return phis, np.array(Ms)


# ------------------------------------------------------------------ dynamics
def elastoplastic_sdof(ag, dt, T=0.8, xi=0.05, fy=0.35, alpha=0.03, sub=10):
    """Bilinear SDOF (unit mass) under ground acceleration ag (in g-like units).
    Central difference with sub-steps. Returns (u, fs) at the record time steps."""
    wn = 2 * np.pi / T
    k = wn ** 2
    c = 2 * xi * wn
    h = dt / sub
    uy = fy / k
    u = v = 0.0
    up = 0.0                     # plastic offset of the elastic branch
    U, F = [], []
    for i in range(len(ag) - 1):
        for j in range(sub):
            a_g = ag[i] + (ag[i + 1] - ag[i]) * j / sub
            fe = k * (u - up)
            # bilinear: elastic trial, capped by the hardening envelope
            fs = fe
            env_hi = fy + alpha * k * (u - uy)
            env_lo = -fy + alpha * k * (u + uy)
            if fs > env_hi:
                fs = env_hi
                up = u - fs / k
            elif fs < env_lo:
                fs = env_lo
                up = u - fs / k
            acc = -a_g - c * v - fs
            v += acc * h
            u += v * h
        U.append(u)
        F.append(fs)
    U.append(u)
    F.append(fs)
    return np.array(U), np.array(F)
