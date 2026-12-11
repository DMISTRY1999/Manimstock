"""Chapter 5 maths and data: category-wise uniform risk-based design.

Everything a Chapter 5 scene shows as a number comes from here, so a change in one place
changes every scene. Sections follow the thesis:

5.1     Design procedure: risk bounds by bridge category, Eq 5.1 (re-uses Chapter 4's
        hazard and fragility from common/risk.py)
5.1.1   The 15 code-designed study piers (Tables 5.1 to 5.3) with live checks of the printed
        ratios, and their collapse risks (Table 5.4)
5.2     Parametric study (Table 5.5), empirical risk surface (Eq 5.2, Tables 5.6, 5.23 to 5.27),
        normalised gradient (Eq 5.3), average sensitivities (Eqs 5.4, 5.5), steepest descent
        (Eq 5.6) and the revision factor (Eq 5.7)
5.2.2   Prescribed minimum transverse steel (Tables 5.7 to 5.22)
5.4     IRC 112 minimum confining steel (Eq 5.8)

Reading Eq 5.2. The printed equation is garbled in the text copy. Its token order
("A B C D E" then "L T, L, T") and a numerical check both point to

        R_emp = A * exp(B * rhoL * rhoT  +  C * rhoL  +  D * rhoT  +  E)      (rho in %, R in %)

Evidence: with Table 5.6 (zone VI, P = 0.05) this gives 0.41 % at rhoL 2.0, rhoT 0.6, where the
thesis's analysis gives 0.40 %, and every pair in Table 5.7's P = 0.05 row lands on one level
curve (about 0.63 to 0.65 %). The other readings tried (E outside the exponential, B on rhoL
alone, ratios as fractions) give values of 3 % to 10 %, which cannot be right.
See ch05_design/README.md for the remaining small differences.
"""
import math

import numpy as np

from common.risk import ZONE_K, hazard_prob, risk_integral, fragility, prob_in_years  # noqa: F401

ZONES = ["II", "III", "IV", "V", "VI"]
CATEGORIES = ["Normal", "Important", "Critical"]

# ----------------------------------------------------------------------------
# 5.1  Risk bounds (Section 5.3: medians of the code limits in Section 2.3; target = 50 %)
# ----------------------------------------------------------------------------
RCO_MA = {"Normal": 0.75, "Important": 0.28, "Critical": 0.08}      # % in 50 years
RCO_T = {"Normal": 0.38, "Important": 0.14, "Critical": 0.04}       # printed, = 50 % rounded
DESIGN_RP = {"Normal": 475, "Important": 975, "Critical": 2475}     # design return period, years


def verdict(risk, cat):
    """'high' above Rco,MA, 'low' below Rco,T (over-designed), 'ok' in the band."""
    if risk > RCO_MA[cat]:
        return "high"
    if risk < RCO_T[cat]:
        return "low"
    return "ok"


# ----------------------------------------------------------------------------
# 5.1.1  The 15 study piers (Tables 5.1 to 5.3). All: fck 35, fy 500, H 10 m, square,
#        ties Y12 @ 125 c/c with the same leg count both ways.
# ----------------------------------------------------------------------------
_B = {"II": 1600, "III": 1600, "IV": 1700, "V": 1900, "VI": 2200}          # mm
_W = {"II": 7463, "III": 7463, "IV": 7496, "V": 7569, "VI": 7694}          # kN
_LEGS = {"II": 9, "III": 9, "IV": 9, "V": 10, "VI": 11}
_P_PRINT = {"II": 0.08, "III": 0.08, "IV": 0.07, "V": 0.06, "VI": 0.05}
_T_PRINT = {"II": 0.51, "III": 0.51, "IV": 0.48, "V": 0.48, "VI": 0.45}
_BARS = {  # (count, diameter mm, printed rhoL %)
    "Normal":    {"II": (74, 25, 1.4), "III": (74, 25, 1.4), "IV": (52, 28, 1.1), "V": (58, 32, 1.3), "VI": (88, 32, 1.5)},
    "Important": {"II": (74, 25, 1.4), "III": (74, 25, 1.4), "IV": (62, 28, 1.3), "V": (78, 32, 1.7), "VI": (114, 32, 1.9)},
    "Critical":  {"II": (74, 25, 1.4), "III": (74, 25, 1.4), "IV": (86, 28, 1.8), "V": (104, 32, 2.3), "VI": (150, 32, 2.5)},
}
PIERS = {(c, z): dict(B=_B[z], W=_W[z], legs=_LEGS[z], n=_BARS[c][z][0], dia=_BARS[c][z][1],
                      rhoL=_BARS[c][z][2], rhoT=_T_PRINT[z], P=_P_PRINT[z])
         for c in CATEGORIES for z in ZONES}


def bar_area(d):
    """Area of one bar of diameter d (mm), in mm^2."""
    return math.pi * d * d / 4.0


def rho_l(n, d, B):
    """Longitudinal steel ratio nL AL / Ag, in %."""
    return 100.0 * n * bar_area(d) / (B * B)


def axial_ratio(W_kN, B_mm, fck=35.0):
    """Axial stress ratio P = W / (fck Ag)."""
    return W_kN * 1e3 / (fck * B_mm * B_mm)


def rho_t(legs, width_mm, s=125.0, d=12.0):
    """Transverse steel ratio ns AT / (Bc Sv), in %.  The printed values of Tables 5.1 to 5.3
    come out when width_mm is the full pier width B (not a core width); see the README."""
    return 100.0 * legs * bar_area(d) / (width_mm * s)


# Table 5.4: collapse risk in 50 years (%), code-designed piers
TABLE_54 = {
    "Normal":    {"II": 0.06, "III": 0.32, "IV": 1.01, "V": 0.78, "VI": 1.06},
    "Important": {"II": 0.06, "III": 0.32, "IV": 0.67, "V": 0.94, "VI": 0.64},
    "Critical":  {"II": 0.06, "III": 0.32, "IV": 0.52, "V": 0.41, "VI": 0.40},
}

# N-VI worked example (Section 5.1.1.2): analytical risks after each revision
NVI_STEPS = [((1.5, 0.45), 1.06), ((2.0, 0.45), 0.81), ((2.5, 0.45), 0.67), ((2.0, 0.60), 0.40),
             ((1.8, 0.55), 0.40), ((1.5, 0.57), 0.73)]

# ----------------------------------------------------------------------------
# 5.2  Parametric study and the empirical surface
# ----------------------------------------------------------------------------
P_LEVELS = [0.02, 0.05, 0.10, 0.15]                # Table 5.5
L_LEVELS = [1.0, 2.0, 3.0, 4.0]                    # %
T_LEVELS = [0.2, 0.4, 0.6, 0.8]                    # %
N_ANALYSES = 122820                                # printed "1,22,820" (Indian grouping)

# Tables 5.23 to 5.27 (zone VI is also Table 5.6): P -> (A, B, C, D, E, R2)
EMP = {
    "II":  {0.02: (99.8482, -0.4101, -2.3941, -1.1532, -5.8590, 0.7406),
            0.05: (59.8709, 1.0913, -1.1727, -4.4473, -4.4112, 0.8957),
            0.10: (39.8993, -0.3994, -0.1979, -2.9162, -3.7715, 0.6046),
            0.15: (74.9668, 3.0639, -1.6584, -11.8112, -0.3559, 0.9237)},
    "III": {0.02: (0.1949, 1.1912, -2.1056, -2.5212, 1.2632, 0.7534),
            0.05: (359.9468, 1.2535, -1.2109, -4.6869, -4.9353, 0.8944),
            0.10: (1.6552, -0.3166, -0.2170, -2.9999, 0.6236, 0.6190),
            0.15: (60.8953, 2.8719, -1.5639, -11.2411, 0.8240, 0.9166)},
    "IV":  {0.02: (0.4427, -1.3579, -2.3138, -0.4663, 0.0692, 0.5869),
            0.05: (279.9400, 2.4392, -1.9076, -11.2888, -2.1106, 0.9752),
            0.10: (60.5809, -2.4049, 0.1410, -2.4805, -1.6838, 0.5073),
            0.15: (7.2501, -2.9323, -0.7244, -10.0899, 4.6354, 0.9614)},
    "V":   {0.02: (99.8668, -0.8600, -2.2910, -0.8067, -4.0256, 0.6078),
            0.05: (19.5042, 2.5331, -1.8686, -10.9593, 1.6969, 0.9696),
            0.10: (657.4572, -1.6151, -0.03660, -2.5061, -3.0650, 0.6211),
            0.15: (144.4171, 2.3072, -1.3065, -10.9517, 1.9461, 0.9144)},
    "VI":  {0.02: (1.7515, 1.3500, -2.9462, -3.0090, 2.2256, 0.6078),
            0.05: (6.4575, 1.6521, -1.5402, -8.4534, 3.4243, 0.9520),
            0.10: (173.7451, -0.5846, -0.2190, -2.5622, -0.8400, 0.7872),
            0.15: (113.0802, 0.3397, -0.4966, -4.0236, 0.7643, 0.7752)},
}
NF_L, NF_T = 1.0, 0.2            # normalisation factors (Eqs 5.3.1, 5.3.2)


def r_emp(L, T, zone="VI", P=0.05):
    """Eq 5.2: empirical collapse risk in 50 years (%) at rhoL = L %, rhoT = T %."""
    A, B, C, D, E, _ = EMP[zone][P]
    L = np.asarray(L, float)
    T = np.asarray(T, float)
    return A * np.exp(B * L * T + C * L + D * T + E)


def grad_norm(L, T, zone="VI", P=0.05):
    """Eq 5.3 without the minus sign: (dR/d rhoL^N, dR/d rhoT^N), rho^N = rho / NF."""
    A, B, C, D, E, _ = EMP[zone][P]
    R = r_emp(L, T, zone, P)
    return R * (B * T + C) * NF_L, R * (B * L + D) * NF_T


def unit_descent(L, T, zone="VI", P=0.05):
    """Eq 5.6: unit vector of steepest descent in the normalised plane."""
    gl, gt = grad_norm(L, T, zone, P)
    n = math.hypot(gl, gt)
    return -gl / n, -gt / n


def revision_factor(L, T, zone="VI", P=0.05):
    """Eq 5.7: RF = rhoL,rev / rhoT,rev = (NF_L / NF_T) * (dR/drhoL^N) / (dR/drhoT^N)."""
    gl, gt = grad_norm(L, T, zone, P)
    return (NF_L / NF_T) * gl / gt


def sensitivities(L0, L1, T0, T1, zone="VI", P=0.05, n=200):
    """Eqs 5.4, 5.5: average (positive) slope of the falling surface over the box
    rhoL in [L0, L1], rhoT in [T0, T1], in normalised units."""
    Ls = np.linspace(L0, L1, n)
    Ts = np.linspace(T0, T1, n)
    LL, TT = np.meshgrid(Ls, Ts)
    gl, gt = grad_norm(LL, TT, zone, P)
    return float(-gl.mean()), float(-gt.mean())


NVI_PRINTED = dict(SL=0.24, ST=0.49, RF=3.25, unit_point=(1.50, 2.25))


def r2_stats():
    """(g) of the conclusions: median and coefficient of variation of the 20 R^2 values."""
    v = np.array([EMP[z][p][5] for z in ZONES for p in P_LEVELS])
    return float(np.median(v)), float(v.std(ddof=1) / v.mean())


# ----------------------------------------------------------------------------
# 5.2.2 / 5.3  Prescribed minimum transverse steel, Tables 5.7 (= 5.12) to 5.22
#        rhoT,min in % for rhoL = 1.0, 1.2, ..., 4.0 %.  None = the thesis's '-'
#        (would need more than 1.2 %, so do not start a design there).
# ----------------------------------------------------------------------------
L_GRID = [round(1.0 + 0.2 * k, 1) for k in range(16)]
TMIN = {
    # Table 5.8: Normal, zone II
    ("Normal", "II"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.15: [0.31, 0.30, 0.28, 0.25, 0.23, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
    },
    # Table 5.9: Normal, zone III
    ("Normal", "III"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.41, 0.39, 0.37, 0.35, 0.33, 0.31, 0.30, 0.28, 0.27, 0.25, 0.23, 0.22, 0.21, 0.20, 0.20, 0.20],
        0.15: [0.46, 0.45, 0.44, 0.43, 0.42, 0.41, 0.39, 0.37, 0.35, 0.31, 0.26, 0.20, 0.20, 0.20, 0.20, 0.20],
    },
    # Table 5.10: Normal, zone IV
    ("Normal", "IV"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.23, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.49, 0.46, 0.43, 0.40, 0.37, 0.35, 0.33, 0.31, 0.29, 0.28, 0.26, 0.24, 0.23, 0.22, 0.20, 0.20],
        0.15: [0.62, 0.57, 0.52, 0.49, 0.46, 0.43, 0.41, 0.39, 0.37, 0.35, 0.34, 0.33, 0.31, 0.30, 0.29, 0.28],
    },
    # Table 5.11: Normal, zone V
    ("Normal", "V"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.39, 0.36, 0.34, 0.31, 0.27, 0.23, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.93, 0.86, 0.80, 0.75, 0.70, 0.66, 0.63, 0.59, 0.56, 0.54, 0.51, 0.49, 0.47, 0.45, 0.43, 0.42],
        0.15: [0.70, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.78, 0.80, 0.83, 0.86, 0.89, 0.94, 1.01, 1.10, None],
    },
    # Table 5.12: Normal, zone VI
    ("Normal", "VI"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.62, 0.60, 0.58, 0.56, 0.54, 0.52, 0.49, 0.46, 0.42, 0.37, 0.32, 0.26, 0.20, 0.20, 0.20, 0.20],
        0.10: [None, None, None, None, None, 1.16, 1.11, 1.07, 1.03, 0.99, 0.95, 0.92, 0.88, 0.85, 0.82, 0.79],
        0.15: [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None],
    },
    # Table 5.13: Important, zone II
    ("Important", "II"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.35, 0.33, 0.31, 0.29, 0.27, 0.26, 0.24, 0.23, 0.21, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.15: [0.43, 0.42, 0.41, 0.40, 0.38, 0.37, 0.34, 0.32, 0.28, 0.23, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
    },
    # Table 5.14: Important, zone III
    ("Important", "III"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.34, 0.29, 0.24, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.71, 0.68, 0.66, 0.63, 0.61, 0.59, 0.56, 0.54, 0.52, 0.50, 0.48, 0.47, 0.45, 0.43, 0.41, 0.40],
        0.15: [0.57, 0.58, 0.58, 0.58, 0.59, 0.59, 0.59, 0.60, 0.61, 0.62, 0.64, 0.67, 0.71, 0.82, 0.53, 0.20],
    },
    # Table 5.15: Important, zone IV
    ("Important", "IV"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.34, 0.32, 0.29, 0.26, 0.22, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.82, 0.75, 0.69, 0.64, 0.60, 0.57, 0.54, 0.51, 0.48, 0.46, 0.44, 0.42, 0.41, 0.39, 0.38, 0.37],
        0.15: [0.56, 0.53, 0.50, 0.47, 0.44, 0.41, 0.39, 0.37, 0.35, 0.33, 0.31, 0.29, 0.28, 0.26, 0.25, 0.24],
    },
    # Table 5.16: Important, zone V
    ("Important", "V"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.50, 0.49, 0.47, 0.45, 0.43, 0.40, 0.37, 0.33, 0.28, 0.23, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [1.17, 1.08, 1.01, 0.94, 0.89, 0.83, 0.79, 0.75, 0.71, 0.68, 0.65, 0.62, 0.59, 0.57, 0.55, 0.53],
        0.15: [0.82, 0.83, 0.85, 0.86, 0.88, 0.91, 0.93, 0.96, 1.00, 1.05, 1.10, 1.17, None, None, None, None],
    },
    # Table 5.17: Important, zone VI
    ("Important", "VI"): {
        0.02: [0.77, 0.49, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.76, 0.75, 0.74, 0.73, 0.72, 0.71, 0.69, 0.67, 0.65, 0.63, 0.60, 0.57, 0.52, 0.47, 0.40, 0.31],
        0.10: [None, None, None, None, None, None, None, None, None, None, 1.18, 1.14, 1.10, 1.06, 1.03, 1.00],
        0.15: [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None],
    },
    # Table 5.18: Critical, zone II
    ("Critical", "II"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.36, 0.31, 0.25, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [0.73, 0.70, 0.67, 0.64, 0.62, 0.59, 0.57, 0.55, 0.53, 0.51, 0.49, 0.47, 0.45, 0.43, 0.42, 0.40],
        0.15: [0.57, 0.57, 0.58, 0.58, 0.58, 0.59, 0.59, 0.60, 0.61, 0.62, 0.64, 0.67, 0.73, 0.87, 0.51, 0.20],
    },
    # Table 5.19: Critical, zone III
    ("Critical", "III"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.71, 0.69, 0.66, 0.63, 0.60, 0.56, 0.51, 0.44, 0.34, 0.21, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [1.09, 1.05, 1.02, 0.99, 0.96, 0.93, 0.90, 0.88, 0.85, 0.83, 0.80, 0.78, 0.75, 0.73, 0.71, 0.69],
        0.15: [0.72, 0.74, 0.75, 0.77, 0.79, 0.82, 0.85, 0.89, 0.94, 1.01, 1.12, None, None, None, None, None],
    },
    # Table 5.20: Critical, zone IV
    ("Critical", "IV"): {
        0.02: [0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.49, 0.47, 0.45, 0.43, 0.40, 0.37, 0.34, 0.30, 0.25, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.10: [1.07, 0.98, 0.91, 0.84, 0.79, 0.74, 0.70, 0.66, 0.63, 0.60, 0.57, 0.55, 0.52, 0.50, 0.49, 0.47],
        0.15: [0.66, 0.62, 0.58, 0.55, 0.52, 0.49, 0.47, 0.44, 0.42, 0.40, 0.38, 0.36, 0.34, 0.32, 0.31, 0.29],
    },
    # Table 5.21: Critical, zone V
    ("Critical", "V"): {
        0.02: [0.59, 0.28, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.65, 0.65, 0.64, 0.63, 0.62, 0.61, 0.60, 0.59, 0.57, 0.55, 0.52, 0.48, 0.43, 0.34, 0.20, 0.20],
        0.10: [None, None, None, 1.19, 1.12, 1.05, 1.00, 0.94, 0.90, 0.85, 0.82, 0.78, 0.75, 0.72, 0.69, 0.67],
        0.15: [0.96, 0.98, 1.01, 1.04, 1.07, 1.10, 1.15, 1.20, None, None, None, None, None, None, None, None],
    },
    # Table 5.22: Critical, zone VI
    ("Critical", "VI"): {
        0.02: [None, None, None, 0.90, 0.30, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20],
        0.05: [0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.96, 0.96, 0.96, 0.96, 0.97, 0.97, 0.98, 0.98],
        0.10: [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None],
        0.15: [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None],
    },
}


def tmin(cat, zone, P, L):
    """Table look-up with linear interpolation along rhoL (None where the table says '-')."""
    row = TMIN[(cat, zone)][P]
    if L <= L_GRID[0]:
        return row[0]
    for k in range(15):
        if L_GRID[k] <= L <= L_GRID[k + 1]:
            a, b = row[k], row[k + 1]
            if a is None or b is None:
                return None
            f = (L - L_GRID[k]) / 0.2
            return a + f * (b - a)
    return row[-1]


# ----------------------------------------------------------------------------
# 5.4  IRC 112 Cl 17.2.1.2 (Eq 5.8 and Annexure A, Eq A26)
# ----------------------------------------------------------------------------
def irc_tmin(P, L, fck=35.0, fy=500.0, ag_over_ac=1.1):
    """Minimum confining steel ratio in %, for axial stress ratio P and rhoL = L %.
    rhoT,min = (0.45 fck / 0.87 fy) * max{0.37 (Ag/Ac) P + 0.13 (0.87 fy / 0.45 fck)(rhoL - 0.01); 0.12}
    Ag/Ac (gross over core area) is about 1.1 for these piers; the result barely depends on it."""
    fcd, fyd = 0.45 * fck, 0.87 * fy
    w = max(0.37 * ag_over_ac * P + 0.13 * (fyd / fcd) * (L / 100.0 - 0.01), 0.12)
    return 100.0 * w * fcd / fyd
