"""Plot helpers for Chapter 3: the Chapter 2 axes (ch02_literature/scenes_d.py) plus tick numbers.

Chapter 3 plots real computed curves, so the axes carry numbers. Use

    ax, labels = plot_axes(x_range, y_range, x_length, y_length, "x label", "y label", size)

exactly like the Chapter 2 helper. Pass numbers=False for a schematic plot, or xticks/yticks
as a list of (value, "text") pairs to place custom tick labels (for example on a log axis).
"""
import math

from manim import DOWN, LEFT, Text, VGroup
from ch02_literature.scenes_d import plot_axes as _plot_axes, curve, legend  # noqa: F401
from common.lecture import MUTED


def _fmt(v, step):
    if step >= 1:
        return f"{v:.0f}"
    d = max(0, math.ceil(-math.log10(step) - 1e-9))
    return f"{v:.{d}f}"


def plot_axes(xr, yr, xl, yl, xlab, ylab, size=20, numbers=True, xticks=None, yticks=None, tick_size=None):
    ax, labels = _plot_axes(xr, yr, xl, yl, xlab, ylab, size)
    if not numbers:
        return ax, labels
    ts = tick_size or max(14, size - 4)
    nums = VGroup()
    xt = xticks if xticks is not None else [(v, _fmt(v, xr[2])) for v in _range(xr)]
    yt = yticks if yticks is not None else [(v, _fmt(v, yr[2])) for v in _range(yr)]
    for v, s in xt:
        if v == xr[0] and yr[0] == 0 and xr[0] == 0:
            continue
        nums.add(Text(s, font_size=ts, color=MUTED).next_to(ax.c2p(v, yr[0]), DOWN, buff=0.1))
    for v, s in yt:
        nums.add(Text(s, font_size=ts, color=MUTED).next_to(ax.c2p(xr[0], v), LEFT, buff=0.1))
    # the x label sits under the right end of the axis: lift it clear of the last tick number
    if xlab and len(labels):
        labels[0].shift(DOWN * 0.28)
    labels.add(nums)
    return ax, labels


def _range(r):
    a, b, s = r[0], r[1], r[2]
    n = int(round((b - a) / s))
    return [a + i * s for i in range(n + 1)]
