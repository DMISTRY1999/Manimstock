"""Shared helpers for the bridge-pier thesis lecture series.

Every scene in the series derives from LectureScene. It adds:
  * say(text)    -> synthesises narration (Kokoro TTS, cached), adds it as a
                    sound + subcaption, and remembers when the speech ends.
  * sync()       -> waits until the current narration has finished.
  * why(q, a)    -> the "but why? ... the reason is ..." question/answer cards.
  * section_title / headline / note helpers so every chapter looks the same.

Narration text is also written to a JSON log next to the media folder, so the
plain-text narration script for each chapter can be rebuilt from the code.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import wave
from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403

# ----------------------------------------------------------------------------
# Look and feel
# ----------------------------------------------------------------------------
BG = "#0f1117"
INK = "#e8e6e3"
MUTED = "#9aa0a6"
ACCENT = "#f2b134"      # amber: key ideas
BLUE_C = "#4ea8de"      # structure / capacity
RED_C = "#ef6f6c"       # demand / danger
GREEN_C = "#64c987"     # safe / ok
PURPLE_C = "#b48ead"    # probability / risk
CONCRETE = "#8d99ae"

config.background_color = BG
Text.set_default(font="Inter")

# Narration audio (voice, pauses, engine) lives in narration.py and
# voice_settings.json. See voice/README.md to change the voice.
from common.narration import SETTINGS as VOICE_SETTINGS, speak as _tts, estimate as _estimate  # noqa: E402
TAIL = float(VOICE_SETTINGS["tail"])
SILENT = os.environ.get("LECTURE_SILENT") == "1"   # fast layout previews


class LectureScene(Scene):
    """Base scene with narration and teaching helpers."""

    chapter_tag = ""

    def setup(self):
        self._speech_end = 0.0
        self._log = []
        self.corner = None

    # ---------------------------------------------------------------- voice
    def say(self, text: str) -> float:
        text = re.sub(r"\s+", " ", text).strip()
        now = self.renderer.time
        if now < self._speech_end:            # never overlap two lines
            self.wait(self._speech_end - now)
            now = self.renderer.time
        if SILENT:
            dur = _estimate(text)
        else:
            path, dur = _tts(text)
            self.add_sound(path)
        self.add_subcaption(text, duration=max(dur - TAIL, 0.5))
        self._speech_end = now + dur
        self._log.append(text)
        return dur

    def sync(self, pad: float = 0.15):
        remaining = self._speech_end - self.renderer.time
        if remaining > 0:
            self.wait(remaining + pad)
        elif pad > 0:
            self.wait(pad)

    def left(self) -> float:
        """Seconds of the current narration still to play."""
        return max(0.0, self._speech_end - self.renderer.time)

    def tear_down(self):
        out = Path(config.media_dir) / "narration"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{type(self).__name__}.json").write_text(json.dumps(self._log, indent=1))
        super().tear_down()

    # -------------------------------------------------------------- visuals
    def clear_all(self, run_time=0.8):
        mobs = [m for m in self.mobjects if m is not self.corner]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def set_corner(self, text: str):
        lab = Text(text, font_size=15, color=MUTED).to_corner(DL, buff=0.12)
        if self.corner is None:
            self.corner = lab
            self.play(FadeIn(lab), run_time=0.4)
        else:
            self.play(Transform(self.corner, lab), run_time=0.4)

    def section_title(self, number: str, title: str, subtitle: str = ""):
        self.clear_all()
        num = Text(number, font_size=34, color=ACCENT)
        ttl = Text(title, font_size=44, color=INK, weight=BOLD)
        grp = VGroup(num, ttl).arrange(DOWN, buff=0.35)
        if ttl.width > 12.5:
            ttl.scale_to_fit_width(12.5)
        if subtitle:
            sub = Text(subtitle, font_size=24, color=MUTED)
            if sub.width > 12:
                sub.scale_to_fit_width(12)
            grp.add(sub)
            grp.arrange(DOWN, buff=0.35)
        line = Line(LEFT * 3, RIGHT * 3, color=ACCENT).next_to(grp, DOWN, buff=0.4)
        self.play(FadeIn(num, shift=DOWN * 0.3), Write(ttl), run_time=1.2)
        if subtitle:
            self.play(FadeIn(grp[-1]), Create(line), run_time=0.8)
        else:
            self.play(Create(line), run_time=0.6)
        self.set_corner(f"{number}  {title}")
        return VGroup(grp, line)

    def headline(self, text: str, color=INK, size=34):
        t = Text(text, font_size=size, color=color, weight=BOLD)
        if t.width > 12.5:
            t.scale_to_fit_width(12.5)
        t.to_edge(UP, buff=0.55)
        return t

    def recap(self, items: list[str], say_text: str):
        """A quick 'recap' card: short bullet points, spoken in one breath-friendly line."""
        self.clear_all()
        hd = Text("Recap: what we covered", font_size=36, color=ACCENT, weight=BOLD).to_edge(UP, buff=0.8)
        pts = VGroup(*[bullet_text(t, size=28) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if pts.width > 12:
            pts.scale_to_fit_width(12)
        self.play(FadeIn(hd, shift=DOWN * 0.2))
        self.say(say_text)
        per = max(0.5, self.left() / max(1, len(items)) * 0.8)
        for p in pts:
            self.play(FadeIn(p, shift=RIGHT * 0.3), run_time=min(0.8, per))
            self.wait(max(0, per - 0.8))
        self.sync()
        self.clear_all()

    def why(self, question: str, answer: str | list[str], q_say: str | None = None,
            a_say: str | None = None, pos=ORIGIN, width=11.0, dim=True, keep=False):
        """Show a 'But why?' card, then the reasoning card underneath it."""
        q = Text(question, font_size=30, color=ACCENT, weight=BOLD)
        if q.width > width - 0.6:
            q.scale_to_fit_width(width - 0.6)
        tag = Text("BUT WHY?", font_size=20, color=BG, weight=BOLD)
        tagbox = SurroundingRectangle(tag, color=ACCENT, fill_color=ACCENT, fill_opacity=1,
                                      buff=0.08, corner_radius=0.05)
        tg = VGroup(tagbox, tag)
        if isinstance(answer, str):
            answer = [answer]
        lines = VGroup(*[bullet_text(a, size=24) for a in answer]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18)
        if lines.width > width - 0.6:
            lines.scale_to_fit_width(width - 0.6)
        body = VGroup(q, lines).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        box = RoundedRectangle(width=max(body.width + 0.7, 6), height=body.height + 0.8,
                               corner_radius=0.15, stroke_color=ACCENT, fill_color="#1b1f2a",
                               fill_opacity=0.95)
        body.move_to(box)
        tg.next_to(box.get_corner(UL), UR, buff=0).shift(DOWN * 0.18 + RIGHT * 0.2)
        card = VGroup(box, tg, body).move_to(pos)
        veil = None
        if dim and len([m for m in self.mobjects if m is not self.corner]) > 0:
            veil = FullScreenRectangle(fill_color=BG, fill_opacity=0.82, stroke_width=0)
            self.play(FadeIn(veil), run_time=0.5)
        self.play(FadeIn(box), FadeIn(tg), Write(q), run_time=1.0)
        self.say(q_say or question)
        self.sync(0.9)   # a real beat before the answer
        self.say(a_say or " ".join(answer))
        per = max(0.6, self.left() / max(1, len(lines)) * 0.7)
        for ln in lines:
            self.play(FadeIn(ln, shift=RIGHT * 0.2), run_time=min(1.2, per))
            self.wait(max(0, per - 1.2))
        self.sync()
        if veil is not None and not keep:
            self.play(FadeOut(card), FadeOut(veil), run_time=0.6)
        return card


    # ------------------------------------------------------- lecture structure
    # deb asked (Dec 11) for the explanation to feel like a university lecture.
    # These four helpers give every chapter the same lecture rhythm:
    #   objectives() at the start, board() for line-by-line derivations,
    #   example_badge() for worked examples, check() for a pause-and-think
    #   question, and recap() (above) at the end.

    def objectives(self, items: list[str], say_text: str,
                   heading: str = "Learning objectives"):
        """'By the end of this lecture you should be able to ...' card."""
        self.clear_all()
        hd = Text(heading, font_size=38, color=ACCENT, weight=BOLD).to_edge(UP, buff=0.7)
        sub = Text("By the end of this lecture you should be able to:", font_size=26,
                   color=MUTED).next_to(hd, DOWN, buff=0.3)
        pts = VGroup(*[bullet_text(f"{t}", size=27, bullet=f"{i + 1}.")
                       for i, t in enumerate(items)]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        if pts.width > 12:
            pts.scale_to_fit_width(12)
        if pts.height > 4.6:
            pts.scale_to_fit_height(4.6)
        pts.next_to(sub, DOWN, buff=0.45)
        self.play(FadeIn(hd, shift=DOWN * 0.2), FadeIn(sub))
        self.say(say_text)
        per = max(0.5, self.left() / max(1, len(items)) * 0.85)
        for p in pts:
            self.play(FadeIn(p, shift=RIGHT * 0.3), run_time=min(0.8, per))
            self.wait(max(0, per - 0.8))
        self.sync(0.4)
        self.clear_all()

    def check(self, question: str, answer: str | list[str], q_say: str | None = None,
              a_say: str | None = None, think: float = 3.0, options: list[str] | None = None):
        """'Check your understanding': ask, give the class a few seconds, then answer.

        A thin bar runs down while the viewer thinks (pause the video for longer).
        Clears the screen before and after.
        """
        self.clear_all()
        tag = Text("CHECK YOUR UNDERSTANDING", font_size=22, color=BG, weight=BOLD)
        tagbox = SurroundingRectangle(tag, color=GREEN_C, fill_color=GREEN_C, fill_opacity=1,
                                      buff=0.1, corner_radius=0.05)
        tg = VGroup(tagbox, tag).to_edge(UP, buff=0.7)
        q = para(question, size=32, color=INK, width=11.5).next_to(tg, DOWN, buff=0.5)
        parts = [tg, q]
        opts = VGroup()
        if options:
            opts = VGroup(*[bullet_text(o, size=27, bullet=f"({chr(97 + i)})")
                            for i, o in enumerate(options)]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            if opts.width > 11.5:
                opts.scale_to_fit_width(11.5)
            opts.next_to(q, DOWN, buff=0.4).align_to(q, LEFT)
        self.play(FadeIn(tg, shift=DOWN * 0.2), FadeIn(q), run_time=0.8)
        if options:
            self.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.2) for o in opts], lag_ratio=0.25),
                      run_time=1.0)
        self.say(q_say or question)
        self.sync(0.3)
        low = (opts if options else q).get_bottom()[1]
        bar = Line(LEFT * 3, RIGHT * 3, color=GREEN_C, stroke_width=6).move_to([0, low - 0.45, 0])
        hint = Text("pause the video and try it", font_size=20, color=MUTED).next_to(bar, DOWN, buff=0.15)
        self.play(Create(bar), FadeIn(hint), run_time=0.4)
        self.play(bar.animate.scale(0.001), run_time=think, rate_func=linear)
        self.play(FadeOut(bar), FadeOut(hint), run_time=0.3)
        if isinstance(answer, str):
            answer = [answer]
        ans = VGroup(*[bullet_text(a, size=26, color=GREEN_C if i == 0 else INK)
                       for i, a in enumerate(answer)]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        if ans.width > 11.5:
            ans.scale_to_fit_width(11.5)
        ans.next_to(opts if options else q, DOWN, buff=0.55).align_to(q, LEFT)
        if ans.get_bottom()[1] < -3.6:
            ans.shift(UP * (-3.6 - ans.get_bottom()[1]))
        self.say(a_say or " ".join(answer))
        per = max(0.6, self.left() / max(1, len(ans)) * 0.7)
        for a in ans:
            self.play(FadeIn(a, shift=RIGHT * 0.2), run_time=min(1.0, per))
            self.wait(max(0, per - 1.0))
        self.sync(0.5)
        self.clear_all()

    def example_badge(self, title: str = "Worked example"):
        """Small amber badge in the top-left corner that marks a worked example."""
        t = Text(title.upper(), font_size=20, color=BG, weight=BOLD)
        b = SurroundingRectangle(t, color=ACCENT, fill_color=ACCENT, fill_opacity=1,
                                 buff=0.08, corner_radius=0.05)
        g = VGroup(b, t).to_corner(UL, buff=0.35)
        self.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.5)
        return g

    def board(self, lines: list, says: list[str], pos=ORIGIN, buff=0.35, width=12.0,
              keep=True):
        """Write a derivation on the 'board' one line at a time, one spoken line each.

        `lines` are Mobjects (MathTex, Text, ...) or strings (turned into MathTex).
        Returns the VGroup so the scene can box or transform the result.
        """
        mobs = VGroup(*[MathTex(l, color=INK, font_size=46) if isinstance(l, str) else l
                        for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=buff)
        if mobs.width > width:
            mobs.scale_to_fit_width(width)
        if mobs.height > 6.0:
            mobs.scale_to_fit_height(6.0)
        mobs.move_to(pos)
        for m, txt in zip(mobs, says):
            self.say(txt)
            self.play(Write(m), run_time=min(1.6, max(0.6, self.left() * 0.5)))
            self.sync(0.25)
        if not keep:
            self.play(FadeOut(mobs))
        return mobs


def bullet_text(text: str, size=26, color=INK, bullet="•"):
    dot = Text(bullet, font_size=size, color=ACCENT)
    t = Text(text, font_size=size, color=color)
    return VGroup(dot, t).arrange(RIGHT, buff=0.18, aligned_edge=UP)


def para(text: str, size=26, color=INK, width=11.5, line_spacing=0.9):
    """Word-wrapped paragraph."""
    words = text.split()
    lines, cur = [], ""
    probe_scale = size / 26
    max_chars = int(width / (0.155 * probe_scale))
    for w in words:
        if len(cur) + len(w) + 1 > max_chars and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    g = VGroup(*[Text(l, font_size=size, color=color) for l in lines]).arrange(
        DOWN, aligned_edge=LEFT, buff=0.12 * line_spacing)
    if g.width > width:
        g.scale_to_fit_width(width)
    return g


def box_label(text, color=BLUE_C, size=24, w=None, h=None, fill=0.15):
    t = Text(text, font_size=size, color=INK)
    # with a fixed box size, shrink the text so it never spills over the border
    if w and t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    if h and t.height > h - 0.2:
        t.scale_to_fit_height(h - 0.2)
    r = RoundedRectangle(width=w or t.width + 0.5, height=h or t.height + 0.4,
                         corner_radius=0.1, stroke_color=color, fill_color=color,
                         fill_opacity=fill)
    t.move_to(r)
    return VGroup(r, t)


def eq(tex, color=INK, size=40):
    return MathTex(tex, color=color, font_size=size)


# ----------------------------------------------------------------------------
# Structural drawing helpers
# ----------------------------------------------------------------------------
def ground(width=6, y=0, color=MUTED):
    line = Line(LEFT * width / 2, RIGHT * width / 2, color=color).shift(UP * y)
    hatch = VGroup(*[Line(ORIGIN, DL * 0.25, color=color, stroke_width=2).move_to(
        line.point_from_proportion(i / 14) + DOWN * 0.12) for i in range(15)])
    return VGroup(line, hatch)


def pier(height=3.0, width=0.45, color=CONCRETE):
    col = Rectangle(width=width, height=height, stroke_color=INK, fill_color=color,
                    fill_opacity=0.85, stroke_width=2)
    return col


def backbone_points(dy=1.0, vy=1.0, dp=2.0, vp=1.25, dc=4.0, vc=0.95):
    """Piecewise-linear force-displacement backbone (yield, peak, capacity)."""
    return [(0, 0), (dy, vy), (dp, vp), (dc, vc)]


def backbone_curve(axes, pts, color=BLUE_C, smooth=True, width=4):
    if not smooth:
        return axes.plot_line_graph([p[0] for p in pts], [p[1] for p in pts],
                                    line_color=color, add_vertex_dots=False,
                                    stroke_width=width)
    xs = np.array([p[0] for p in pts], dtype=float)
    ys = np.array([p[1] for p in pts], dtype=float)

    def f(x):
        return float(np.interp(x, xs, ys))
    return axes.plot(f, x_range=[0, xs[-1], 0.01], color=color, stroke_width=width)
