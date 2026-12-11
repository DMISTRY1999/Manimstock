"""Reusable drawings: springs, seabed, caissons, turbines, foundations, grains."""
from __future__ import annotations

import numpy as np
from manim import *  # noqa: F401,F403

from lecture import (ACCENT, BG, GOLD, GREEN, INK, MUTED, ORANGE, PURPLE, RED, SEA, SOIL,
                     SOIL_DARK, STEEL, WATER, T)


def spring(start, end, coils=6, width=0.18, color=GOLD, stroke_width=3, lead=0.15):
    """Zig-zag spring between two points."""
    start, end = np.array(start, dtype=float), np.array(end, dtype=float)
    d = end - start
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0], 0.0])
    lead_len = min(lead, L * 0.2)
    pts = [start, start + u * lead_len]
    m = coils * 2
    body = L - 2 * lead_len
    for i in range(1, m):
        s = lead_len + body * i / m
        side = width * (1 if i % 2 else -1)
        pts.append(start + u * s + n * side)
    pts += [end - u * lead_len, end]
    return VMobject(color=color, stroke_width=stroke_width).set_points_as_corners(pts)


def dashpot_free_ground(width=1.0, color=MUTED):
    """Hatched ground symbol (fixed support)."""
    base = Line(LEFT * width / 2, RIGHT * width / 2, color=color, stroke_width=3)
    hatches = VGroup(*[Line(ORIGIN, DL * 0.15, color=color, stroke_width=2).move_to(
        base.get_start() + RIGHT * (0.08 + i * width / 7) + DOWN * 0.06) for i in range(7)])
    return VGroup(base, hatches)


def sea_and_seabed(width=14.2, sea_top=1.0, seabed=-1.0, bottom=-2.6, show_sea=True):
    g = VGroup()
    if show_sea:
        sea = Rectangle(width=width, height=sea_top - seabed, fill_color=SEA, fill_opacity=0.35,
                        stroke_width=0).move_to([0, (sea_top + seabed) / 2, 0])
        wave = FunctionGraph(lambda x: sea_top + 0.05 * np.sin(3 * x), x_range=[-width / 2, width / 2],
                             color=WATER, stroke_width=2)
        g.add(sea, wave)
    soil = Rectangle(width=width, height=seabed - bottom, fill_color=SOIL_DARK, fill_opacity=0.85,
                     stroke_width=0).move_to([0, (seabed + bottom) / 2, 0])
    line = Line([-width / 2, seabed, 0], [width / 2, seabed, 0], color=SOIL, stroke_width=3)
    g.add(soil, line)
    return g


def caisson_section(D=2.0, L=1.6, t=0.06, lid=0.12, color=STEEL, plug=True, top_y=0.0):
    """2D cross-section of a suction caisson. Lid top at top_y, skirt tip at top_y - lid - L."""
    lid_m = Rectangle(width=D + t, height=lid, fill_color=color, fill_opacity=1, stroke_width=0)
    lid_m.move_to([0, top_y - lid / 2, 0])
    left = Rectangle(width=t, height=L, fill_color=color, fill_opacity=1, stroke_width=0)
    right = left.copy()
    left.move_to([-D / 2, top_y - lid - L / 2, 0])
    right.move_to([D / 2, top_y - lid - L / 2, 0])
    g = VGroup(lid_m, left, right)
    if plug:
        p = Rectangle(width=D - t, height=L, fill_color=SOIL, fill_opacity=0.9, stroke_width=0)
        p.move_to([0, top_y - lid - L / 2, 0])
        g.add_to_back(p)
    return g


def turbine(scale=1.0, hub=(0, 2.0), tower_base=(0, -0.5), rotor_r=1.2, color=INK):
    """Simple wind turbine: tower, nacelle, three-blade rotor (rotor returned separately)."""
    hub = np.array([hub[0], hub[1], 0.0])
    base = np.array([tower_base[0], tower_base[1], 0.0])
    tower = Polygon(base + LEFT * 0.09, base + RIGHT * 0.09, hub + RIGHT * 0.05 + DOWN * 0.05,
                    hub + LEFT * 0.05 + DOWN * 0.05, fill_color=color, fill_opacity=1, stroke_width=0)
    nacelle = RoundedRectangle(width=0.45, height=0.16, corner_radius=0.05, fill_color=color,
                               fill_opacity=1, stroke_width=0).move_to(hub + RIGHT * 0.12)
    blades = VGroup()
    for k in range(3):
        b = Polygon(ORIGIN, UP * rotor_r + RIGHT * 0.05, UP * rotor_r * 0.25 + RIGHT * 0.09,
                    fill_color=color, fill_opacity=1, stroke_width=0)
        b.rotate(k * TAU / 3, about_point=ORIGIN)
        blades.add(b)
    blades.add(Dot(ORIGIN, radius=0.06, color=color))
    blades.move_to(hub, aligned_edge=ORIGIN)
    blades.shift(hub - blades[-1].get_center())
    return VGroup(tower, nacelle), blades


def monopile(top=(0, 0.6), seabed=-1.0, embed=1.6, d=0.35, color=GOLD):
    x, y = top
    pile = Rectangle(width=d, height=y - (seabed - embed), fill_color=color, fill_opacity=0.9,
                     stroke_width=0)
    pile.move_to([x, (y + seabed - embed) / 2, 0])
    return pile


def jacket(base_y=-1.0, top_y=0.8, half_base=1.0, half_top=0.45, color=STEEL, caissons=True,
           caisson_D=0.7, caisson_L=0.5):
    """Two-legged view of a jacket with (optional) suction caissons at the feet."""
    lb, rb = np.array([-half_base, base_y + 0.1, 0]), np.array([half_base, base_y + 0.1, 0])
    lt, rt = np.array([-half_top, top_y, 0]), np.array([half_top, top_y, 0])
    g = VGroup(Line(lb, lt, color=color, stroke_width=5), Line(rb, rt, color=color, stroke_width=5))
    n = 3
    for i in range(n):
        a0, a1 = i / n, (i + 1) / n
        p0l, p1l = lb + (lt - lb) * a0, lb + (lt - lb) * a1
        p0r, p1r = rb + (rt - rb) * a0, rb + (rt - rb) * a1
        g.add(Line(p0l, p1r, color=color, stroke_width=2), Line(p0r, p1l, color=color, stroke_width=2))
        g.add(Line(p1l, p1r, color=color, stroke_width=2))
    deck = Rectangle(width=2 * half_top + 0.3, height=0.12, fill_color=color, fill_opacity=1,
                     stroke_width=0).move_to([0, top_y + 0.06, 0])
    g.add(deck)
    feet = VGroup()
    if caissons:
        for x in (-half_base, half_base):
            c = caisson_section(D=caisson_D, L=caisson_L, t=0.04, lid=0.06, color=color, plug=False,
                                top_y=base_y + 0.1)
            c.shift(RIGHT * x)
            feet.add(c)
    g.add(feet)
    return g


def gravity_base(base_y=-1.0, top_y=0.8, color=STEEL):
    cone = Polygon([-1.0, base_y, 0], [1.0, base_y, 0], [0.25, base_y + 0.8, 0], [-0.25, base_y + 0.8, 0],
                   fill_color="#78909C", fill_opacity=1, stroke_width=0)
    shaft = Rectangle(width=0.3, height=top_y - base_y - 0.8, fill_color="#78909C", fill_opacity=1,
                      stroke_width=0).move_to([0, (top_y + base_y + 0.8) / 2, 0])
    return VGroup(cone, shaft)


def grain_column(n_cols=5, n_rows=6, r=0.16, origin=ORIGIN, color="#C8A165"):
    g = VGroup()
    for i in range(n_rows):
        for j in range(n_cols):
            off = r if i % 2 else 0
            c = Circle(radius=r * 0.95, fill_color=color, fill_opacity=1, stroke_color="#6D4C41",
                       stroke_width=1.5)
            c.move_to(origin + np.array([j * 2 * r + off, -i * 1.75 * r, 0]))
            g.add(c)
    return g


def arrow_label(arrow, text, direction=UP, size=24, color=INK, buff=0.1):
    return T(text, size=size, color=color).next_to(arrow, direction, buff=buff)


def curly_arrow(center, radius=0.35, start=-PI / 3, angle=4 * PI / 3, color=GOLD, stroke_width=4):
    a = Arc(radius=radius, start_angle=start, angle=angle, color=color, stroke_width=stroke_width,
            arc_center=center)
    a.add_tip(tip_length=0.15)
    return a
