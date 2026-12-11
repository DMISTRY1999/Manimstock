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

# Narration voice. deb chose "Voice A" on Dec 11: Kokoro "bf_lily", a cheerful,
# lively, soft British female voice, with British English phonemes. Change it with
# the environment variables below, or edit voice/voice_settings.json (shared with
# the offshore series). See voice/README.md.
_VS_FILE = Path(os.environ.get("LECTURE_VOICE_SETTINGS",
                               "/mnt/project-files/manim-theses/voice/voice_settings.json"))
if not _VS_FILE.exists():   # fall back to the copy kept in the repo
    _VS_FILE = Path(__file__).with_name("voice_settings.json")
_VS = {"voice": "bf_lily", "lang": "en-gb", "speed": 1.0,
       "pause_clause": 0.28, "pause_sentence": 0.65, "pause_question": 0.85, "tail": 0.35}
if _VS_FILE.exists():
    try:
        _VS.update(json.loads(_VS_FILE.read_text()))
    except Exception:
        pass
VOICE = os.environ.get("LECTURE_VOICE", _VS["voice"])
LANG = os.environ.get("LECTURE_LANG", _VS["lang"] if VOICE[:1] == "b" else "en-us")
SPEED = float(os.environ.get("LECTURE_SPEED", _VS["speed"]))
# Pauses (seconds) so the narration breathes instead of running on in one breath:
PAUSE_CLAUSE = float(_VS["pause_clause"])      # after a comma, semicolon or colon
PAUSE_SENTENCE = float(_VS["pause_sentence"])  # after a full stop or exclamation mark
PAUSE_QUESTION = float(_VS["pause_question"])  # after a question, before its answer
TAIL = float(_VS["tail"])                      # silence at the end of each say()
CACHE = Path(os.environ.get("LECTURE_TTS_CACHE", "/home/claude/tts_cache"))
CACHE.mkdir(parents=True, exist_ok=True)
SILENT = os.environ.get("LECTURE_SILENT") == "1"   # fast layout previews

_kokoro = None


def split_for_breath(text: str) -> list[tuple[str, float]]:
    """Split narration into (chunk, pause after it) pairs.

    Sentences end at . ! ? and clauses at , ; : (only when followed by a space, so
    numbers like 7,928 stay whole). Very short clauses (under 4 words) are merged
    with the next one, because a two-word chunk sounds choppy.
    """
    out: list[tuple[str, float]] = []
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    for s in sentences:
        end = PAUSE_QUESTION if s.rstrip().endswith("?") else PAUSE_SENTENCE
        parts = [p for p in re.split(r"(?<=[,;:])\s+", s) if p]
        merged: list[str] = []
        buf = ""
        for p in parts:
            buf = f"{buf} {p}".strip()
            if len(buf.split()) >= 4:
                merged.append(buf)
                buf = ""
        if buf:
            if merged and len(buf.split()) < 3:
                merged[-1] = f"{merged[-1]} {buf}"
            else:
                merged.append(buf)
        for i, m in enumerate(merged):
            out.append((m, end if i == len(merged) - 1 else PAUSE_CLAUSE))
    return out


def _trim(x: np.ndarray, sr: int, thr: float = 0.01) -> np.ndarray:
    """Cut the model's own leading/trailing silence so our pauses are exact."""
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(0.02 * sr))
    b = min(len(x), idx[-1] + int(0.06 * sr))
    return x[a:b]


def _tts(text: str) -> tuple[str, float]:
    """Return (wav path, duration in seconds) for a narration line.

    The line is spoken chunk by chunk (see split_for_breath) with short silences
    between clauses and longer ones between sentences.
    """
    tag = f"{VOICE}|{LANG}|{SPEED}|{PAUSE_CLAUSE}|{PAUSE_SENTENCE}|{PAUSE_QUESTION}|{TAIL}|v2"
    key = hashlib.sha1(f"{tag}|{text}".encode()).hexdigest()[:16]
    path = CACHE / f"{key}.wav"
    if not path.exists():
        global _kokoro
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            _kd = os.environ.get("KOKORO_DIR", "/opt/kokoro")
            _kokoro = Kokoro(f"{_kd}/kokoro-v1.0.onnx", f"{_kd}/voices-v1.0.bin")
        import soundfile as sf
        pieces = []
        sr = 24000
        chunks = split_for_breath(text)
        for i, (chunk, pause) in enumerate(chunks):
            samples, sr = _kokoro.create(chunk, voice=VOICE, speed=SPEED, lang=LANG)
            pieces.append(_trim(samples, sr))
            gap = pause if i < len(chunks) - 1 else TAIL
            pieces.append(np.zeros(int(gap * sr), dtype=samples.dtype))
        sf.write(str(path), np.concatenate(pieces), sr)
    with wave.open(str(path)) as w:
        dur = w.getnframes() / w.getframerate()
    return str(path), dur


def _estimate(text: str) -> float:
    """Rough spoken length for silent previews, pauses included."""
    pauses = sum(p for _, p in split_for_breath(text)) + TAIL
    return max(1.5, len(text.split()) / 2.7 * (1.05 / SPEED) + pauses)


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
