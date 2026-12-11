"""Shared drawings and settings for Part I, Chapter 2 (the Winkler model behind oxCaisson).

Guide pages for this chapter: 25-49 (guide lines 806-2432). Thesis Sections 2.1-2.6, Eqs 2.1-2.55,
Figs 2.1-2.4 and Algorithm 1.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 2 — The Winkler model behind oxCaisson"


class C2Base(Lecture):
    PART = PART
    CHAPTER = CHAP


def src(text, size=18):
    """Small grey source line, e.g. src('thesis Eq. 2.3 · guide p. 29')."""
    return T(text, size=size, color=MUTED)


def eq_label(num, size=22, color=MUTED):
    """'(2.3)'-style equation number."""
    return T(f"({num})", size=size, color=color)


def caisson_3d(center=ORIGIN, D=2.4, L=2.2, color=STEEL, plug=True):
    """A caisson drawn in a simple oblique view: lid ellipse, two skirt lines, tip ellipse.
    Returns VGroup(lid_top, lid_side_l, lid_side_r, skirt_l, skirt_r, tip, plug_fill, rp_dot)."""
    c = np.array(center, dtype=float)
    r = D / 2
    e = 0.28 * r
    lid = Ellipse(width=D, height=2 * e, color=color, stroke_width=3, fill_color=color, fill_opacity=0.35).move_to(c)
    lid_th = 0.14
    lid_b = Ellipse(width=D, height=2 * e, color=color, stroke_width=2).move_to(c + DOWN * lid_th)
    sl = Line(c + LEFT * r, c + LEFT * r + DOWN * L, color=color, stroke_width=4)
    sr = Line(c + RIGHT * r, c + RIGHT * r + DOWN * L, color=color, stroke_width=4)
    tip = DashedVMobject(Ellipse(width=D, height=2 * e, color=color, stroke_width=2).move_to(c + DOWN * L), num_dashes=30)
    plug_fill = Polygon(c + LEFT * r + DOWN * lid_th, c + RIGHT * r + DOWN * lid_th, c + RIGHT * r + DOWN * L,
                        c + LEFT * r + DOWN * L, stroke_width=0, fill_color=SOIL, fill_opacity=0.35 if plug else 0)
    rp = Dot(c + DOWN * lid_th, color=GOLD, radius=0.07)
    return VGroup(lid, lid_b, sl, sr, tip, plug_fill, rp)


def axes_triad(origin=ORIGIN, length=0.9, z_down=True, labels=("x", "y", "z")):
    """x to the right, y drawn into the page (oblique), z pointing DOWN (thesis Fig. 2.1)."""
    o = np.array(origin, dtype=float)
    ax = Arrow(o, o + RIGHT * length, buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.2)
    ay = Arrow(o, o + (UR * 0.55) * length, buff=0, color=GREEN, stroke_width=4, max_tip_length_to_length_ratio=0.25)
    az = Arrow(o, o + (DOWN if z_down else UP) * length, buff=0, color=ACCENT, stroke_width=4,
               max_tip_length_to_length_ratio=0.2)
    lx = Tex_(labels[0], size=30, color=RED).next_to(ax.get_end(), RIGHT, buff=0.08)
    ly = Tex_(labels[1], size=30, color=GREEN).next_to(ay.get_end(), UR, buff=0.04)
    lz = Tex_(labels[2], size=30, color=ACCENT).next_to(az.get_end(), DOWN, buff=0.08)
    return VGroup(ax, ay, az, lx, ly, lz)


def slice_stack(top=(0, 2.0, 0), L=4.0, n=8, w=1.6, color=STEEL, springs=True, base=True):
    """Thesis Fig. 2.3 idea: the caisson as a vertical line of rigid slices, each held by springs,
    plus a base spring at the tip. Returns VGroup(axis, slices, springs_left, springs_right, base_spring, rp)."""
    t = np.array(top, dtype=float)
    axis = Line(t, t + DOWN * L, color=GOLD, stroke_width=3)
    ys = np.linspace(0.25, L - 0.25, n)
    slices = VGroup(*[Line(t + DOWN * y + LEFT * w / 2, t + DOWN * y + RIGHT * w / 2, color=color, stroke_width=5)
                      for y in ys])
    sl = VGroup()
    sr = VGroup()
    if springs:
        for y in ys:
            sl.add(spring(t + DOWN * y + LEFT * w / 2, t + DOWN * y + LEFT * (w / 2 + 1.0), coils=4, width=0.09))
            sr.add(spring(t + DOWN * y + RIGHT * w / 2, t + DOWN * y + RIGHT * (w / 2 + 1.0), coils=4, width=0.09))
    bs = VGroup()
    if base:
        bs = VGroup(spring(t + DOWN * L, t + DOWN * (L + 0.9), coils=4, width=0.14, color=ORANGE))
        bs.add(Line(t + DOWN * (L + 0.9) + LEFT * 0.35, t + DOWN * (L + 0.9) + RIGHT * 0.35, color=ORANGE, stroke_width=4))
    rp = Dot(t, color=GOLD, radius=0.09)
    return VGroup(axis, slices, sl, sr, bs, rp)


def matrix_tex(rows, size=34, color=INK, h_buff=0.75, v_buff=0.6):
    """A Manim Matrix of LaTeX strings."""
    m = Matrix(rows, h_buff=h_buff, v_buff=v_buff, element_to_mobject=lambda s: MathTex(s, font_size=size, color=color))
    m.get_brackets().set_color(color)
    return m
