"""
Chapter 4 maths: hazard, target spectra, ground-motion scale factors, lognormal
statistics, the confidence-level check and the fragility fit (MSA + binomial MLE).

Everything here is plain numpy/scipy so the scenes can recompute the thesis's
numbers on screen, and so you can play with them in a notebook:

    from common.risk import *
    is1893_horizontal(0.488, pga=0.6)    # -> 1.2295 g  (Table 4.4 prints 1.2303)
    confidence(0.4762)                   # -> 78.7 %    (Table 4.16)

Equation numbers refer to Chapter 4 of the thesis (Chandra 2025).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm, binom

G = 9.81

# ----------------------------------------------------------------------------
# 4.1  Hazard function (Eq 4.2, same as Eq 2.8 in Chapter 2)
# ----------------------------------------------------------------------------
ZONE_K = {"II": 0.42, "III": 0.42, "IV": 0.26, "V": 0.26, "VI": 0.26}


def hazard_prob(im_ratio, zone="VI", years=50.0):
    """Probability that IM exceeds im within `years`, where im_ratio = im / im_2475."""
    k = ZONE_K[zone]
    return 1.0 - np.exp(-(years / 2475.0) * np.asarray(im_ratio, float) ** (-1.0 / k))


def prob_in_years(return_period, years=50.0):
    """Poisson: chance of at least one event of a given return period within `years`."""
    return 1.0 - math.exp(-years / return_period)


# ----------------------------------------------------------------------------
# 4.2.1  Study pier (Table 4.1) and its natural periods (Eqs 4.3 to 4.5)
# ----------------------------------------------------------------------------
PIER_41 = dict(fck=35.0, fy=500.0, H=10.0, Bx=2.0, By=2.5, W=7245.0,
               bars="116 Y32 (1.86%)", ties="13L (x), 11L (y), Y12 @ 125",
               T1x=0.488, T1y=0.398, T1z=0.042,
               cap_x=686.0, cap_y=492.0, cap_z_ten=432.0, cap_z_comp=46.0)


def ec_irc112(fck):
    """Eq 4.3.2: initial tangent modulus of concrete, MPa."""
    return 22000.0 * ((fck + 10.0) / 12.5) ** 0.3   # fck is the cube strength; (fck+10)/12.5 = fcm/10


def flexural_period(W_kN, H_m, E_MPa, I_m4, cracked=0.75):
    """Cantilever with the weight lumped at the top, bending only (no shear term).

    Eq 4.3 adds a shear-deformation factor on top of this; that factor's printed
    form did not survive the thesis text extraction, so the scenes show this
    flexure-only value and the thesis's final period side by side.
    """
    m = W_kN * 1000.0 / G
    k = 3.0 * E_MPa * 1e6 * cracked * I_m4 / H_m ** 3
    return 2.0 * math.pi * math.sqrt(m / k)


def vertical_period(W_kN, H_m, E_MPa, A_m2):
    """Eq 4.5: axial spring EA/H with the weight on top.  0.042 s for the Table 4.1 pier,
    as the thesis prints (with Ec from Eq 4.3.2)."""
    m = W_kN * 1000.0 / G
    k = E_MPa * 1e6 * A_m2 / H_m
    return 2.0 * math.pi * math.sqrt(m / k)


# ----------------------------------------------------------------------------
# 4.2.3  Draft IS 1893 (Part 1) 2023 target spectra (Fig 4.5, Table 4.4)
# ----------------------------------------------------------------------------
# Return period -> horizontal PGA (g) in zone VI, read from Table 4.4
PGA_H = {73: 0.30, 975: 0.60, 4975: 0.9375}
VERT_RATIO = 0.8  # Table 4.4: vertical PGA = 0.8 x horizontal


def is1893_horizontal(T, pga):
    """Horizontal 5%-damped spectrum with corner periods 0.01, 0.1, 0.4 and 6 s.

    Shape checked against Table 4.4: plateau 2.5 PGA from 0.1 to 0.4 s, then
    2.5 PGA x 0.4/T up to 6 s, then 1/T^2.  Linear ramp from PGA at 0.01 s.
    """
    T = np.asarray(T, float)
    out = np.where(T <= 0.01, pga, 0.0)
    ramp = (T > 0.01) & (T <= 0.1)
    out = np.where(ramp, pga + (2.5 * pga - pga) * (T - 0.01) / 0.09, out)
    out = np.where((T > 0.1) & (T <= 0.4), 2.5 * pga, out)
    out = np.where((T > 0.4) & (T <= 6.0), 2.5 * pga * 0.4 / np.maximum(T, 1e-9), out)
    out = np.where(T > 6.0, 2.5 * pga * 0.4 * 6.0 / np.maximum(T, 1e-9) ** 2, out)
    return out


def is1893_vertical(T, pga_h):
    """Vertical spectrum, corner periods 0.01, 0.1, 0.15, 0.4 and 6 s.

    The ramp from 0.01 to 0.1 s is checked against Table 4.4 (SA(0.042 s) =
    0.736 g at 975 years).  Beyond 0.15 s the decay is this lecture's sketch:
    1/T to 0.4 s, then flatter.  It doesn't change any number the thesis prints.
    """
    p = VERT_RATIO * pga_h
    T = np.asarray(T, float)
    out = np.where(T <= 0.01, p, 0.0)
    out = np.where((T > 0.01) & (T <= 0.1), p + 1.5 * p * (T - 0.01) / 0.09, out)
    out = np.where((T > 0.1) & (T <= 0.15), 2.5 * p, out)
    out = np.where((T > 0.15) & (T <= 0.4), 2.5 * p * 0.15 / np.maximum(T, 1e-9), out)
    out = np.where(T > 0.4, 2.5 * p * 0.15 / 0.4 * (0.4 / np.maximum(T, 1e-9)) ** 1.5, out)
    return out


def table_44():
    """Recompute Table 4.4 from the spectra.  Returns {(row, column, TR): value}."""
    t = {}
    P = PIER_41
    for tr, pga in PGA_H.items():
        t[("PGA", "x", tr)] = pga
        t[("PGA", "y", tr)] = pga
        t[("PGA", "z", tr)] = VERT_RATIO * pga
        t[("SA(T1)", "x", tr)] = float(is1893_horizontal(P["T1x"], pga))
        t[("SA(T1)", "y", tr)] = float(is1893_horizontal(P["T1y"], pga))
        t[("SA(T1)", "z", tr)] = float(is1893_vertical(P["T1z"], pga))
    return t


TABLE_44_PRINTED = {
    "PGA": {"x": (0.3000, 0.6000, 0.9375), "y": (0.3000, 0.6000, 0.9375), "z": (0.2400, 0.4800, 0.7500)},
    "SA(T1)": {"x": (0.6151, 1.2303, 1.9223), "y": (0.7500, 1.5000, 2.3438), "z": (0.3680, 0.7360, 1.1500)},
}

# ----------------------------------------------------------------------------
# 4.2.4  Scale factors (Eqs 4.6 to 4.21)
# ----------------------------------------------------------------------------
# One record's intensity measures, one entry per component: im = {"x": .., "y": .., "z": ..}
# Target: tgt = {"h": .., "v": ..}.  For strategy 3 the entries are arrays over periods.


def sf_minimum(im, tgt, use_z=True):
    """Approach A: fit each component on its own, then keep the smallest SF.

    For a single value (PGA or SA(T1)) the fit is just target / record (Eqs 4.6, 4.7, 4.12,
    4.13). For a period range (Eqs 4.16, 4.17) each component gets its own least-squares SF
    over the range, and the smallest of those wins, so the strongest component rules.
    """
    r = [sf_least_squares([(im["x"], tgt["h"])]), sf_least_squares([(im["y"], tgt["h"])])]
    if use_z:
        r.append(sf_least_squares([(im["z"], tgt["v"])]))
    return float(min(r))


def sf_least_squares(pairs):
    """argmin over SF of sum (SF a - t)^2  ->  SF = sum(a t) / sum(a^2).

    `pairs` is a list of (a, t) array pairs: record values a, target values t.
    """
    num = sum(float(np.sum(np.atleast_1d(a) * np.atleast_1d(t))) for a, t in pairs)
    den = sum(float(np.sum(np.atleast_1d(a) ** 2)) for a, t in pairs)
    return num / den


def sf_summation(im, tgt, use_z=True):
    """Approach B: residuals of x and y squared separately, then added (plus z)."""
    pairs = [(im["x"], tgt["h"]), (im["y"], tgt["h"])]
    if use_z:
        pairs.append((im["z"], tgt["v"]))
    return sf_least_squares(pairs)


def sf_average(im, tgt, use_z=True):
    """Approach C: average x and y first, then one squared residual (plus z)."""
    avg = 0.5 * (np.atleast_1d(im["x"]) + np.atleast_1d(im["y"]))
    pairs = [(avg, tgt["h"])]
    if use_z:
        pairs.append((im["z"], tgt["v"]))
    return sf_least_squares(pairs)


APPROACH = {"A": sf_minimum, "B": sf_summation, "C": sf_average}
METHODS = [f"{s}{a}{v}" for s in "123" for a in ("AB" if s == "2" else "ABC") for v in "ab"]
assert len(METHODS) == 16


def scale_factor(method, im, tgt):
    """method like '3Cb': strategy digit (only for the label), approach letter, a/b."""
    return APPROACH[method[1]](im, tgt, use_z=(method[2] == "a"))


# ----------------------------------------------------------------------------
# 4.2.5  Lognormal statistics and the confidence level (Eqs 4.22 to 4.26)
# ----------------------------------------------------------------------------
def lognormal_stats(edp):
    """Eqs 4.22-4.24: median, sigma of ln, 84th percentile."""
    ln = np.log(np.asarray(edp, float))
    med = float(np.exp(ln.mean()))
    sig = float(ln.std(ddof=1))
    return med, sig, med * math.exp(sig)


def n_required(sigma, X):
    """Eq 4.25: records needed for the median within the X% confidence band."""
    return 4.0 * sigma ** 2 / (1.0 - 0.01 * X) ** 2


def confidence(sigma, n=20):
    """Eq 4.26: X = 100 - 200 sigma / sqrt(n)  (= 100 - 44.721 sigma for n = 20)."""
    return 100.0 - 200.0 * sigma / math.sqrt(n)


def sigma_combined(sx, sy, sz):
    """Figs 4.15-4.20: the three component sigmas added as a vector, sqrt(sx^2 + sy^2 + sz^2)."""
    return math.sqrt(sx * sx + sy * sy + sz * sz)


def efficiency_label(X):
    if X <= 0:
        return "insufficient"
    if X > 80:
        return "H"
    if X >= 70:
        return "M"
    if X >= 60:
        return "L"
    return "Inefficient"


# Tables 4.12 / 4.13: 84th percentile drift (%), columns x73 x975 x4975 y73 y975 y4975 z73 z975 z4975
TDM_DRIFT = (0.5247, 1.0488, 1.6417, 0.4510, 0.8991, 1.3918, 0.0035, 0.0070, 0.0132)
DRIFT_FAR = {
    "1Aa": (0.6708, 1.0496, 2.1931, 0.5189, 1.0198, 1.7565, 0.0182, 0.0527, 0.1268),
    "1Ab": (0.6999, 1.1819, 3.0379, 0.5266, 1.1147, 2.5124, 0.0188, 0.0606, 0.1990),
    "1Ba": (0.7563, 1.3389, 3.3797, 0.6139, 1.2615, 2.6293, 0.0245, 0.0714, 0.2181),
    "1Bb": (0.7589, 1.3751, 3.4363, 0.5805, 1.2539, 2.7700, 0.0232, 0.0744, 0.2148),
    "1Ca": (0.7826, 1.5920, 3.8250, 0.6625, 1.3343, 2.8011, 0.0274, 0.0960, 0.2941),
    "1Cb": (0.7714, 1.4309, 3.7615, 0.6000, 1.2855, 2.8293, 0.0248, 0.0782, 0.2473),
    "2Aa": (0.7308, 1.4931, 2.5753, 0.5492, 1.2887, 2.1882, 0.0215, 0.0768, 0.1521),
    "2Ab": (0.7633, 1.6102, 3.1531, 0.5527, 1.3682, 2.5446, 0.0224, 0.0870, 0.1851),
    "2Ba": (0.8202, 1.7598, 3.7262, 0.7346, 1.5746, 2.8643, 0.0318, 0.1053, 0.2491),
    "2Bb": (0.8468, 2.2439, 3.8560, 0.7601, 1.8919, 2.9095, 0.0326, 0.1320, 0.2562),
    "3Aa": (0.7087, 1.4696, 2.5162, 0.5110, 1.2651, 2.1863, 0.0200, 0.0743, 0.1558),
    "3Ab": (0.7109, 1.5326, 3.0885, 0.4973, 1.3084, 2.5369, 0.0202, 0.0803, 0.1894),
    "3Ba": (0.7391, 1.5948, 3.5088, 0.5400, 1.3627, 2.7109, 0.0236, 0.0849, 0.2289),
    "3Bb": (0.7515, 1.6506, 4.0861, 0.5358, 1.4134, 3.0501, 0.0232, 0.0910, 0.2701),
    "3Ca": (0.7671, 1.6308, 3.5510, 0.5980, 1.4352, 2.8021, 0.0253, 0.0893, 0.2337),
    "3Cb": (0.7610, 1.6976, 4.0896, 0.5546, 1.4454, 3.1652, 0.0242, 0.0929, 0.2705),
}
DRIFT_NEAR = {
    "1Aa": (0.6447, 2.3262, 4.3578, 0.4268, 1.5644, 3.2180, 0.0119, 0.1118, 0.2630),
    "1Ab": (0.6709, 2.6289, 5.5152, 0.4531, 1.6612, 4.2010, 0.0153, 0.1364, 0.3636),
    "1Ba": (0.7750, 3.1537, 4.9277, 0.5184, 2.2092, 3.9206, 0.0174, 0.1939, 0.3244),
    "1Bb": (0.7664, 2.9457, 5.5292, 0.5001, 1.8108, 4.1940, 0.0191, 0.1546, 0.3721),
    "1Ca": (0.8185, 3.4126, 5.0765, 0.5475, 2.2005, 4.0526, 0.0191, 0.1929, 0.3316),
    "1Cb": (0.7955, 3.0483, 5.5757, 0.5118, 2.2485, 4.2460, 0.0205, 0.1812, 0.3758),
    "2Aa": (0.8261, 3.0201, 5.0643, 0.6117, 2.1193, 3.8519, 0.0227, 0.1521, 0.3418),
    "2Ab": (0.8345, 3.4305, 7.2401, 0.6725, 2.3743, 5.5125, 0.0287, 0.1925, 0.4828),
    "2Ba": (1.2219, 3.8971, 6.3992, 0.8989, 2.7945, 4.8391, 0.0443, 0.2597, 0.4500),
    "2Bb": (1.3026, 4.5140, 8.1945, 0.9491, 3.1370, 5.9883, 0.0483, 0.2723, 0.6028),
    "3Aa": (0.6905, 2.4389, 4.6868, 0.4699, 1.6621, 3.4171, 0.0129, 0.1121, 0.2973),
    "3Ab": (0.6634, 2.6575, 6.6170, 0.4981, 1.7585, 4.8227, 0.0162, 0.1365, 0.4478),
    "3Ba": (0.8110, 3.2031, 5.7267, 0.5723, 2.1920, 4.7817, 0.0186, 0.1747, 0.4334),
    "3Bb": (0.7589, 3.3473, 6.7506, 0.5464, 2.2362, 4.8085, 0.0208, 0.1896, 0.4893),
    "3Ca": (0.8692, 3.3494, 6.2497, 0.6186, 2.3247, 4.8841, 0.0214, 0.1838, 0.4537),
    "3Cb": (0.8078, 3.6037, 7.6156, 0.5578, 2.3117, 5.0214, 0.0233, 0.1992, 0.5592),
}

SCENARIOS = [("far", 73), ("far", 975), ("far", 4975), ("near", 73), ("near", 975), ("near", 4975)]
# Table 4.15: winners and their sigma, per component and combined
TABLE_415 = {
    "x": [("3Cb", 0.4762), ("3Cb", 0.6433), ("1Aa", 0.7281), ("3Ab", 0.2766), ("3Ab", 0.6923), ("3Cb", 0.7484)],
    "y": [("3Cb", 0.3789), ("3Cb", 0.5288), ("1Aa", 0.6521), ("3Ab", 0.3895), ("3Ab", 0.7079), ("3Cb", 0.6086)],
    "z": [("3Cb", 0.5685), ("3Cb", 0.7782), ("1Aa", 0.9676), ("3Ab", 0.3905), ("3Ab", 0.8014), ("3Cb", 0.8580)],
    "combined": [("3Cb", 0.8328), ("3Cb", 1.1397), ("1Aa", 1.3818), ("3Ab", 0.6170), ("3Ab", 1.2738), ("3Cb", 1.2910)],
}
# Table 4.14: least sigma for each component taken on its own
TABLE_414 = {
    "x": [("3Cb", 0.4762), ("1Ba", 0.5708), ("1Aa", 0.7281), ("3Ab", 0.2766), ("3Ab", 0.6923), ("3Cb", 0.7484)],
    "y": [("3Cb", 0.3789), ("3Cb", 0.5288), ("1Aa", 0.6521), ("3Cb", 0.3528), ("3Cb", 0.6964), ("3Cb", 0.6086)],
    "z": [("1Ab", 0.4944), ("3Cb", 0.7782), ("2Bb", 0.9600), ("1Aa", 0.2548), ("3Ab", 0.8014), ("3Cb", 0.8580)],
}
# Table 4.16 as printed (confidence %, efficiency)
TABLE_416 = {
    "x": ["78.7 (M)", "71.2 (M)", "67.4 (L)", "87.6 (H)", "69.0 (L)", "66.5 (L)"],
    "y": ["83.1 (H)", "76.3 (M)", "70.8 (M)", "82.6 (H)", "68.3 (L)", "72.8 (M)"],
    "z": ["74.6 (M)", "65.2 (L)", "Inefficient", "82.5 (H)", "64.2 (L)", "61.6 (L)"],
}
# Table 4.17: top five of each scenario (the thesis lists all 16)
TABLE_417_TOP = [
    [("3Cb", 0.8327), ("3Bb", 0.8653), ("3Ab", 0.9006), ("3Ba", 0.9359), ("3Ca", 0.9676)],
    [("3Cb", 1.1397), ("1Aa", 1.1672), ("1Ab", 1.1698), ("1Ba", 1.1766), ("1Cb", 1.1955)],
    [("1Aa", 1.3818), ("2Bb", 1.4020), ("2Ba", 1.4289), ("3Aa", 1.4689), ("3Ab", 1.4768)],
    [("3Ab", 0.6170), ("3Cb", 0.6575), ("3Bb", 0.6677), ("1Ab", 0.7570), ("1Bb", 0.7822)],
    [("3Ab", 1.2738), ("3Cb", 1.3277), ("3Bb", 1.3550), ("2Ab", 1.5226), ("2Bb", 1.6453)],
    [("3Cb", 1.2909), ("3Bb", 1.3168), ("2Bb", 1.4104), ("3Ab", 1.4332), ("1Cb", 1.6285)],
]
# where 3Cb sits in each scenario of Table 4.17 (1 = best), read from the full table
RANK_3CB = [1, 1, 10, 2, 2, 1]


# ----------------------------------------------------------------------------
# 4.3  Fragility: Eq 4.27 (observed), Eq 4.28 (binomial MLE)
# ----------------------------------------------------------------------------
def fragility(im, theta, beta):
    """Lognormal CDF: P(DS >= ds | IM = im)."""
    im = np.maximum(np.asarray(im, float), 1e-12)
    return norm.cdf(np.log(im / theta) / beta)


def fit_fragility(im, x, n):
    """Eq 4.28: maximise prod C(n,x) F^x (1-F)^(n-x) over (theta, beta).

    im, x, n are arrays (one entry per stripe, or per record with n = 1 for MSA
    with a unique IM per record, as in 4.3.1.2).  Returns (theta, beta).
    """
    im, x, n = (np.asarray(v, float) for v in (im, x, n))

    def nll(p):
        th, be = math.exp(p[0]), math.exp(p[1])
        F = np.clip(fragility(im, th, be), 1e-12, 1 - 1e-12)
        return -np.sum(binom.logpmf(x, n, F))

    start = [math.log(np.median(im)), math.log(0.5)]
    res = minimize(nll, start, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9, "maxiter": 4000})
    return math.exp(res.x[0]), math.exp(res.x[1])


def geo_mean_sa(sa_x, sa_y):
    """Eq 4.29: SA_av = sqrt(SA_x * SA_y)."""
    return np.sqrt(np.asarray(sa_x, float) * np.asarray(sa_y, float))


# Figs 4.24 to 4.27 as printed: (T1, Teff, theta, beta)
EFFICIENT_IM = {
    0.22: dict(Teff=0.0, theta=4.297, beta=0.279, im="PGA"),
    0.88: dict(Teff=1.85, theta=0.381, beta=0.261, im="SAav(1.85 s)", beta_at_0p1=1.266, theta_at_0p1=1.212),
    1.57: dict(Teff=3.13, theta=0.066, beta=0.482, im="SAav(3.13 s)"),
}


def risk_integral(theta, beta, zone="VI", years=50.0, im2475=1.0, n=4000):
    """Eq 4.1 numerically: sum of fragility x |d hazard|, IM in units of im_2475."""
    ims = np.geomspace(1e-3, 50.0, n) * im2475
    lam = hazard_prob(ims / im2475, zone, years)
    dlam = -np.diff(lam)
    mid = np.sqrt(ims[1:] * ims[:-1])
    return float(np.sum(fragility(mid, theta, beta) * dlam))


# ----------------------------------------------------------------------------
# 4.2.2  Tables 4.2 and 4.3: the 40 records (code, earthquake, year, station, Mw, R in km)
# ----------------------------------------------------------------------------
RECORDS_FAR = [
    ("EF01", "San Fernando, USA", 1971, "Castaic - Old Ridge Route", 6.61, 22.6),
    ("EF02", "Tabas, Iran", 1978, "Boshrooyeh", 7.35, 28.8),
    ("EF03", "Imperial Valley, USA", 1979, "Delta", 6.53, 22.0),
    ("EF04", "Montenegro, Yugoslavia", 1979, "Veliki Ston-F-Ka Soli", 7.10, 104.8),
    ("EF05", "Irpinia, Italy", 1980, "Mercato San Severino", 6.90, 29.8),
    ("EF06", "Morgan Hill", 1984, "Corralitos", 6.19, 23.2),
    ("EF07", "Whittier Narrows-01", 1987, "Tarzana - Cedar Hill", 5.99, 41.2),
    ("EF08", "Loma Prieta, USA", 1989, "UCSC Lick Observatory", 6.93, 18.4),
    ("EF09", "Big Bear-01", 1992, "Big Bear Lake - Civic Center", 6.46, 38.3),
    ("EF10", "Northridge, USA", 1994, "LA - Obregon Park", 6.69, 37.4),
    ("EF11", "Kobe, Japan", 1995, "Shin-Osaka", 6.90, 19.2),
    ("EF12", "Chamoli, India", 1999, "Gopeshwar", 6.60, 17.3),
    ("EF13", "Chi-Chi, Taiwan", 1999, "CHY041", 7.62, 19.8),
    ("EF14", "Tottori, Japan", 2000, "OKY004", 6.61, 19.7),
    ("EF15", "Bhuj, India", 2001, "Ahmedabad", 7.60, 239.0),
    ("EF16", "Iwate, Japan", 2008, "AKTH04", 6.90, 17.9),
    ("EF17", "Christchurch, New Zealand", 2011, "SWNC", 6.20, 25.5),
    ("EF18", "Sikkim, India", 2011, "Siliguri", 6.90, 101.0),
    ("EF19", "Nepal-India", 2015, "Kanti Path", 7.80, 59.9),
    ("EF20", "Turkey-Syria", 2023, "3125", 7.80, 142.4),
]
RECORDS_NEAR = [
    ("EN01", "San Fernando, USA", 1971, "Pacoima Dam (upper left)", 6.61, 1.8),
    ("EN02", "Tabas, Iran", 1978, "Tabas", 7.35, 2.1),
    ("EN03", "Imperial Valley, USA", 1979, "El Centro Array #5", 6.53, 4.0),
    ("EN04", "Imperial Valley, USA", 1979, "El Centro Array #6", 6.53, 1.4),
    ("EN05", "Morgan Hill, USA", 1984, "Coyote Lake Dam (SW abutment)", 6.19, 0.5),
    ("EN06", "Loma Prieta, USA", 1989, "Corralitos", 6.93, 3.8),
    ("EN07", "Loma Prieta, USA", 1989, "LGPC", 6.93, 3.9),
    ("EN08", "Loma Prieta, USA", 1989, "Los Gatos - Lexington Dam", 6.93, 5.0),
    ("EN09", "Cape Mendocino, USA", 1992, "Cape Mendocino", 7.01, 7.0),
    ("EN10", "Erzican, Turkey", 1992, "Erzincan", 6.69, 4.4),
    ("EN11", "Landers, USA", 1992, "Lucerne", 7.28, 2.2),
    ("EN12", "Northridge, USA", 1994, "Pacoima Dam (upper left)", 6.69, 7.0),
    ("EN13", "Northridge, USA", 1994, "Rinaldi Receiving Station", 6.69, 6.5),
    ("EN14", "Northridge, USA", 1994, "Sylmar - Converter Station", 6.69, 5.4),
    ("EN15", "Kobe, Japan", 1995, "Takarazuka", 6.90, 0.3),
    ("EN16", "Chi-Chi, Taiwan", 1999, "TCU052", 7.62, 0.7),
    ("EN17", "Chi-Chi, Taiwan", 1999, "TCU068", 7.62, 0.3),
    ("EN18", "Chi-Chi, Taiwan", 1999, "TCU129", 7.62, 1.8),
    ("EN19", "Denali, Alaska", 2002, "TAPS Pump Station #10", 7.90, 2.7),
    ("EN20", "Turkey-Syria", 2023, "2708", 7.80, 5.2),
]
METHOD_ORDER = ["1Aa", "1Ab", "1Ba", "1Bb", "1Ca", "1Cb", "2Aa", "2Ab", "2Ba", "2Bb",
                "3Aa", "3Ab", "3Ba", "3Bb", "3Ca", "3Cb"]
# Table 4.7 (far-fault, 975 years): scale factors, one row per record, columns in METHOD_ORDER
SF_FAR_975 = {
    "EF01": (1.9, 1.9, 2.1, 2.0, 2.2, 2.0, 1.9, 1.9, 2.2, 2.3, 2.2, 2.2, 2.3, 2.3, 2.5, 2.3),
    "EF02": (5.7, 5.7, 6.2, 6.2, 6.2, 6.3, 4.2, 4.2, 5.3, 5.2, 4.8, 4.8, 5.2, 5.0, 5.5, 5.1),
    "EF07": (13.9, 13.9, 15.5, 14.6, 16.3, 14.6, 10.3, 10.3, 11.7, 11.3, 9.3, 9.3, 10.8, 10.3, 11.5, 10.6),
    "EF14": (0.7, 0.7, 0.9, 0.8, 1.0, 0.9, 2.2, 2.2, 1.8, 3.7, 2.4, 2.4, 2.8, 2.8, 2.9, 2.9),
    "EF16": (0.2, 0.2, 0.3, 0.3, 0.3, 0.3, 0.4, 0.4, 0.7, 0.8, 0.5, 0.5, 0.5, 0.6, 0.6, 0.6),
    "EF20": (0.4, 0.5, 0.5, 0.6, 0.5, 0.6, 0.3, 1.2, 1.2, 1.5, 0.3, 1.0, 0.5, 1.2, 0.4, 1.2),
}

# Table 4.17 in full: per scenario (SCENARIOS order), all 16 methods best first, combined sigma
TABLE_417 = [
    [('3Cb', 0.8327), ('3Bb', 0.8653), ('3Ab', 0.9006), ('3Ba', 0.9359), ('3Ca', 0.9676), ('2Bb', 0.9894), ('2Ab', 1.0277), ('2Ba', 1.0392), ('3Aa', 1.0626), ('1Ab', 1.0696), ('1Bb', 1.0858), ('1Cb', 1.0875), ('1Ba', 1.1154), ('1Aa', 1.1242), ('1Ca', 1.1318), ('2Aa', 1.1596)],
    [('3Cb', 1.1397), ('1Aa', 1.1672), ('1Ab', 1.1698), ('1Ba', 1.1766), ('1Cb', 1.1955), ('1Bb', 1.2008), ('3Bb', 1.2049), ('3Ba', 1.2418), ('3Ca', 1.2473), ('3Ab', 1.2532), ('2Ba', 1.317), ('2Ab', 1.3621), ('1Ca', 1.3641), ('3Aa', 1.3647), ('2Aa', 1.4323), ('2Bb', 1.4592)],
    [('1Aa', 1.3818), ('2Bb', 1.402), ('2Ba', 1.4289), ('3Aa', 1.4689), ('3Ab', 1.4768), ('2Aa', 1.4842), ('2Ab', 1.4915), ('3Ca', 1.4916), ('3Ba', 1.5123), ('3Cb', 1.5293), ('3Bb', 1.5812), ('1Ba', 1.5961), ('1Bb', 1.6382), ('1Ab', 1.6837), ('1Cb', 1.6868), ('1Ca', 1.7026)],
    [('3Ab', 0.617), ('3Cb', 0.6575), ('3Bb', 0.6677), ('1Ab', 0.757), ('1Bb', 0.7822), ('1Cb', 0.8053), ('1Aa', 0.8862), ('1Ba', 0.8977), ('3Ba', 0.9465), ('2Ab', 0.9562), ('1Ca', 0.9725), ('3Aa', 0.9989), ('3Ca', 1.0454), ('2Aa', 1.2686), ('2Bb', 1.3884), ('2Ba', 1.4351)],
    [('3Ab', 1.2738), ('3Cb', 1.3277), ('3Bb', 1.355), ('2Ab', 1.5226), ('2Bb', 1.6453), ('3Ba', 1.6803), ('1Bb', 1.6889), ('1Ab', 1.7129), ('1Cb', 1.7686), ('3Ca', 1.7698), ('3Aa', 1.7729), ('1Aa', 1.8098), ('2Ba', 1.8959), ('1Ca', 1.9475), ('1Ba', 1.948), ('2Aa', 1.9788)],
    [('3Cb', 1.2909), ('3Bb', 1.3168), ('2Bb', 1.4104), ('3Ab', 1.4332), ('1Cb', 1.6285), ('1Bb', 1.6683), ('2Ab', 1.7094), ('1Ba', 1.7343), ('1Ca', 1.7381), ('3Ba', 1.7544), ('2Ba', 1.8116), ('3Ca', 1.8319), ('1Ab', 1.832), ('3Aa', 1.8593), ('1Aa', 1.8894), ('2Aa', 1.9102)],
]
