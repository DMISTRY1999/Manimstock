"""Drawing helpers for Chapter 5: risk maps on the (rhoL, rhoT) design plane.

    risk_map(ax, zone, P, ...)      coloured cells of the empirical risk surface (Eq 5.2)
    band_map(ax, zone, P, cat)      cells coloured by verdict: above Rco,MA / in the band / below Rco,T
    level_curve(ax, zone, P, lvl)   the line where R_emp = lvl (found column by column)
    wire3d(zone, P, yaw, ...)       a hand-projected 3D wireframe of the surface (no ThreeDScene needed)
    risk_color(r)                   the colour scale used everywhere (log scale, 0.02 % to 10 %)

The plane is rhoL 1 to 4 % across and rhoT 0.2 to 1.2 % up, like the thesis's design charts.
"""
import math

import numpy as np
from manim import (DOWN, LEFT, RIGHT, UP, Dot, Line, Polygon, Rectangle, Text, VGroup, VMobject,
                   interpolate_color, ManimColor)

from common.lecture import ACCENT, BLUE_C, GREEN_C, INK, MUTED, RED_C
from common.design import RCO_MA, RCO_T, r_emp

L_RANGE = (1.0, 4.0)
T_RANGE = (0.2, 1.2)
_STOPS = ["#2b5c8a", "#4ea8de", "#64c987", "#f2b134", "#ef6f6c", "#b23a48"]


def risk_color(r, lo=0.02, hi=10.0):
    """Colour for a risk value r (%), on a log scale from lo to hi."""
    x = (math.log10(max(min(r, hi), lo)) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    x = min(max(x, 0.0), 1.0) * (len(_STOPS) - 1)
    k = min(int(x), len(_STOPS) - 2)
    return interpolate_color(ManimColor(_STOPS[k]), ManimColor(_STOPS[k + 1]), x - k)


def _cells(ax, nL, nT, Lr, Tr):
    dL = (Lr[1] - Lr[0]) / nL
    dT = (Tr[1] - Tr[0]) / nT
    for i in range(nL):
        for j in range(nT):
            L = Lr[0] + (i + 0.5) * dL
            T = Tr[0] + (j + 0.5) * dT
            p0 = ax.c2p(L - dL / 2, T - dT / 2)
            p1 = ax.c2p(L + dL / 2, T + dT / 2)
            yield L, T, p0, p1


def risk_map(ax, zone="VI", P=0.05, nL=30, nT=25, Lr=L_RANGE, Tr=T_RANGE, opacity=0.9):
    g = VGroup()
    for L, T, p0, p1 in _cells(ax, nL, nT, Lr, Tr):
        r = float(r_emp(L, T, zone, P))
        g.add(Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0,
                        fill_color=risk_color(r), fill_opacity=opacity).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]))
    return g


def band_map(ax, zone="VI", P=0.05, cat="Normal", nL=30, nT=25, Lr=L_RANGE, Tr=T_RANGE, margin=1.0):
    """Green where Rco,T <= R <= margin*Rco,MA, faint red above, faint blue below."""
    g = VGroup()
    hi, lo = margin * RCO_MA[cat], RCO_T[cat]
    for L, T, p0, p1 in _cells(ax, nL, nT, Lr, Tr):
        r = float(r_emp(L, T, zone, P))
        if r > hi:
            col, op = RED_C, 0.22
        elif r < lo:
            col, op = BLUE_C, 0.30
        else:
            col, op = GREEN_C, 0.85
        g.add(Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0,
                        fill_color=col, fill_opacity=op).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]))
    return g


def level_points(zone, P, lvl, Lr=L_RANGE, Tr=T_RANGE, n=120):
    """(L, T) points where R_emp crosses lvl, scanning T upward in each column."""
    pts = []
    Ts = np.linspace(Tr[0], Tr[1], 400)
    for L in np.linspace(Lr[0], Lr[1], n):
        R = r_emp(L, Ts, zone, P) - lvl
        s = np.sign(R)
        idx = np.where(np.diff(s) != 0)[0]
        for k in idx:
            t = Ts[k] - R[k] * (Ts[k + 1] - Ts[k]) / (R[k + 1] - R[k])
            pts.append((float(L), float(t)))
    return pts


def level_curve(ax, zone, P, lvl, color=ACCENT, width=4, **kw):
    """Polyline through the crossing points (split where neighbours jump apart)."""
    pts = level_points(zone, P, lvl, **kw)
    g = VGroup()
    if not pts:
        return g
    run = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - run[-1][0]) < 0.05 and abs(p[1] - run[-1][1]) < 0.08:
            run.append(p)
        else:
            if len(run) > 1:
                g.add(VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([ax.c2p(*q) for q in run]))
            run = [p]
    if len(run) > 1:
        g.add(VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([ax.c2p(*q) for q in run]))
    return g


def color_bar(x, y, h=4.0, w=0.3, size=16, ticks=(0.05, 0.1, 0.3, 1, 3, 10)):
    """A vertical log colour bar for risk_color, bottom-left corner at (x, y)."""
    g = VGroup()
    n = 40
    for k in range(n):
        lo = 10 ** (math.log10(0.02) + (math.log10(10) - math.log10(0.02)) * k / n)
        g.add(Rectangle(width=w, height=h / n, stroke_width=0, fill_color=risk_color(lo), fill_opacity=1)
              .move_to([x + w / 2, y + h * (k + 0.5) / n, 0]))
    for t in ticks:
        f = (math.log10(t) - math.log10(0.02)) / (math.log10(10) - math.log10(0.02))
        g.add(Text(f"{t:g}%", font_size=size, color=MUTED).move_to([x + w + 0.42, y + h * f, 0]))
    return g


def wire3d(zone="VI", P=0.05, yaw=0.6, pitch=0.5, scale=1.0, n=13, rmax=4.0, log=False, color=None):
    """A wireframe of R_emp over the plane, projected by hand.
    x: rhoL (1 to 4 %), y: rhoT (0.2 to 1.2 %), z: risk (%) clipped at rmax.
    Returns a VGroup centred near the origin; colour of each segment follows risk_color."""
    Ls = np.linspace(1, 4, n)
    Ts = np.linspace(0.2, 1.2, n)

    def proj(L, T, R):
        u = (L - 2.5) / 1.5 * 2.6                     # -2.6 .. 2.6
        v = (T - 0.7) / 0.5 * 2.6
        z = (math.log10(max(R, 0.01)) + 2) / 3 * 3.0 if log else min(R, rmax) / rmax * 3.0
        X = u * math.cos(yaw) - v * math.sin(yaw)
        Yd = u * math.sin(yaw) + v * math.cos(yaw)
        return np.array([X * scale, (z * math.cos(pitch) + Yd * math.sin(pitch) - 1.2) * scale, 0])

    g = VGroup()
    R = np.array([[float(r_emp(L, T, zone, P)) for T in Ts] for L in Ls])
    for i in range(n):
        for j in range(n):
            for di, dj in ((1, 0), (0, 1)):
                a, b = i + di, j + dj
                if a < n and b < n:
                    c = color or risk_color((R[i, j] + R[a, b]) / 2)
                    g.add(Line(proj(Ls[i], Ts[j], R[i, j]), proj(Ls[a], Ts[b], R[a, b]), stroke_width=2, color=c))
    # floor frame and axis names
    corners = [proj(1, 0.2, 0), proj(4, 0.2, 0), proj(4, 1.2, 0), proj(1, 1.2, 0)]
    g.add(Polygon(*corners, stroke_color=MUTED, stroke_width=1.5, fill_opacity=0))
    g.add(Text("ρL 1 → 4 %", font_size=18, color=MUTED).move_to((corners[0] + corners[1]) / 2 + DOWN * 0.3))
    g.add(Text("ρT 0.2 → 1.2 %", font_size=18, color=MUTED).move_to((corners[1] + corners[2]) / 2 + RIGHT * 0.9))
    return g
