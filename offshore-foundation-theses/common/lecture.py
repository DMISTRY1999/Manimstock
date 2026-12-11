"""
Shared toolkit for the thesis lecture videos (Manim Community Edition 0.19+).

Every lecture scene inherits from `Lecture`. The main tools are:

  self.header(part, chapter, section)   top bar showing where we are
  self.say(text, *anims)                on-screen narration caption, spoken aloud when a voice is
                                        set (see common/voice.py), optionally playing animations
                                        while it is shown
  self.why(question, answer_lines)      the "But why? / But how?" interactive card:
                                        question -> pause-and-think timer -> reasoned answer
  self.tag(kind)                        label saying who is speaking (THESIS, BACKGROUND, ...)
  self.box(kind, title, body)           the four boxes of the guide (idea / reasoning / example / caution)
  self.section(number, title)           full-screen section divider
  self.hook(question, lines)            cold-open puzzle at the start of a scene
  self.matters(text)                    "why this matters for a real offshore foundation" card
  self.recap(points, next_up)           quick recap with ticks, then a "coming up next" teaser
  self.clear_stage()                    fade out everything except the header

Narration is also logged (scene, time, text) to $LECTURE_LOG so a full script / subtitles
can be produced with tools/export_script.py.
"""
from __future__ import annotations

import json
import os
import re
import textwrap

from manim import *  # noqa: F401,F403

import voice   # noqa: E402  spoken narration (off unless LECTURE_VOICE is set)

# ----------------------------------------------------------------------------- style
BG = "#0E1117"
INK = "#E8EAED"
MUTED = "#9AA0A6"
ACCENT = "#4FC3F7"      # sky blue: main accent
GOLD = "#FFCA28"        # highlights, worked examples
GREEN = "#66BB6A"       # reasoning / correct
RED = "#EF5350"         # caution / wrong
PURPLE = "#B39DDB"      # background knowledge
ORANGE = "#FFA726"
STEEL = "#B0BEC5"
SOIL = "#8D6E63"
SOIL_DARK = "#5D4037"
WATER = "#1E88E5"
SEA = "#0D47A1"

FONT = "Inter"
config.background_color = BG

TAGS = {
    "thesis": ("FROM THE THESIS", ACCENT),
    "background": ("BACKGROUND (textbook, added to help you)", PURPLE),
    "worked": ("WORKED HERE (from the thesis's numbers)", GOLD),
    "illustration": ("ILLUSTRATION (made-up numbers)", ORANGE),
    "interpretation": ("INTERPRETATION", GREEN),
    "derivation": ("DERIVATION (worked here)", GREEN),
}

BOXES = {
    "idea": ("In plain words", ACCENT),
    "reason": ("Why it works", GREEN),
    "example": ("Worked example", GOLD),
    "caution": ("Watch out", RED),
}

CAPTION_CHARS = 92      # characters per caption line
CAPTION_LINES = 3       # max lines per caption chunk
WPS = 2.6               # reading speed (words per second) ~ 156 words per minute
MIN_HOLD = 2.2

# Lines that open a WHY? card and lead into its answer (picked by the question, so a re-render
# gives the same line). They are spoken, so keep them short and lively.
WHY_PROMPTS = [
    "Ooh, here's a good one. {q} Have a think before I spill the beans.",
    "Your turn! Pause the video if you like. {q}",
    "Here's a puzzle for you. {q} Try to crack it before the answer pops up.",
    "Don't peek! Think about this first. {q}",
    "Hmm, think about this one. {q} What's your guess?",
    "Quick challenge. {q} Got an idea? Hold on to it.",
]
ANSWER_LEADS = [
    "Ready? Here's how it works.",
    "Okay, let's crack it, step by step.",
    "Got a guess? Let's check it.",
    "Right, here's the reasoning.",
    "Time for the big reveal.",
    "Let's see if you were right.",
]
VOICE_GAP = 0.15        # extra hold after each spoken caption chunk (s); the voice file ends with its own pause


def T(text, size=30, color=INK, weight=NORMAL, **kw):
    """Plain text in the lecture font."""
    return Text(text, font=FONT, font_size=size, color=color, weight=weight, **kw)


def M(text, size=30, color=INK, **kw):
    """Pango markup text (allows <b>, <i>, <span foreground=...>)."""
    return MarkupText(text, font=FONT, font_size=size, color=color, **kw)


def Tex_(*s, size=40, color=INK, **kw):
    return MathTex(*s, font_size=size, color=color, **kw)


def para(text, width_chars=60, size=28, color=INK, line_spacing=0.9, align=LEFT, markup=True):
    """Wrapped paragraph as a VGroup of lines (supports **bold** and ==highlight==)."""
    lines = _wrap_markup(text, width_chars)
    mobs = [M(l, size=size, color=color) if markup else T(l, size=size, color=color) for l in lines]
    g = VGroup(*mobs).arrange(DOWN, aligned_edge=align, buff=0.12 * line_spacing * size / 28 + 0.05)
    return g


def bullets(items, width_chars=55, size=28, color=INK, bullet="•", buff=0.22, bullet_color=ACCENT):
    rows = []
    for it in items:
        p = para(it, width_chars=width_chars, size=size, color=color)
        b = M(f'<span foreground="{bullet_color}">{bullet}</span>', size=size)
        b.next_to(p[0], LEFT, buff=0.18)
        rows.append(VGroup(b, p))
    return VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=buff)


# ----------------------------------------------------------------------------- markup helpers
def _md_to_pango(s: str) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", rf'<span foreground="{GOLD}"><b>\1</b></span>', s)
    s = re.sub(r"==(.+?)==", rf'<span foreground="{ACCENT}"><b>\1</b></span>', s)
    return s


def _wrap_markup(text: str, width: int):
    """Wrap text containing **..** / ==..== markers; keep markers balanced per line."""
    raw = textwrap.wrap(text, width=width, break_long_words=False) or [""]
    out = []
    open_b = open_h = False
    for line in raw:
        l = line
        if open_b:
            l = "**" + l
        if open_h:
            l = "==" + l
        nb = l.count("**")
        nh = l.count("==")
        open_b = nb % 2 == 1
        open_h = nh % 2 == 1
        if open_b:
            l = l + "**"
        if open_h:
            l = l + "=="
        out.append(_md_to_pango(l))
    return out


def _plain(s: str) -> str:
    return s.replace("**", "").replace("==", "")


def _split_chunks(text: str):
    """Split a narration paragraph into caption chunks of <= CAPTION_LINES lines."""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9“\"(])", text.strip())
    chunks, cur = [], ""
    for s in sentences:
        trial = (cur + " " + s).strip()
        if len(textwrap.wrap(_plain(trial), CAPTION_CHARS)) <= CAPTION_LINES:
            cur = trial
        else:
            if cur:
                chunks.append(cur)
            # a very long single sentence: hard split by words
            while len(textwrap.wrap(_plain(s), CAPTION_CHARS)) > CAPTION_LINES:
                words = s.split()
                n = len(words) // 2
                chunks.append(" ".join(words[:n]))
                s = " ".join(words[n:])
            cur = s
    if cur:
        chunks.append(cur)
    return chunks


def read_time(text: str) -> float:
    words = len(_plain(text).split())
    return max(MIN_HOLD, words / WPS + 0.6)


# ----------------------------------------------------------------------------- the base scene
class Lecture(Scene):
    PART = ""
    CHAPTER = ""
    SECTION = ""

    def setup(self):
        self.caption = None
        self.hdr = None
        self.current_tag = None
        self._log_path = os.environ.get("LECTURE_LOG")
        if self.SECTION:
            self.header(self.SECTION)

    # ---------------------------------------------------------------- logging
    def _log(self, kind, text):
        if not self._log_path:
            return
        try:
            t = float(self.renderer.time)
        except Exception:
            t = 0.0
        with open(self._log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"scene": type(self).__name__, "t": round(t, 2),
                                "kind": kind, "text": _plain(text)}) + "\n")

    # ---------------------------------------------------------------- header
    def header(self, section: str):
        left = T(f"{self.PART}  ·  {self.CHAPTER}", size=18, color=MUTED)
        right = T(section, size=18, color=ACCENT, weight=MEDIUM)
        left.to_corner(UL, buff=0.25)
        room = 14.2 - 0.5 - left.width - 0.6
        if right.width > room:
            right.scale_to_fit_width(room)
        right.to_corner(UR, buff=0.25)
        line = Line(LEFT * 7.1, RIGHT * 7.1, stroke_width=1, color="#2A2F3A").shift(UP * 3.55)
        new = VGroup(left, right, line)
        if self.hdr is None:
            self.add(new)
        else:
            self.play(FadeOut(self.hdr), FadeIn(new), run_time=0.6)
        self.hdr = new

    # ---------------------------------------------------------------- captions
    def _caption_mob(self, chunk: str):
        lines = _wrap_markup(chunk, CAPTION_CHARS)
        txt = VGroup(*[M(l, size=22, color=INK) for l in lines]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        if txt.width > 13.4:
            txt.scale_to_fit_width(13.4)
        h = max(1.25, txt.height + 0.38)          # grow the box for a three-line caption
        cy = -4.0 + h / 2
        txt.move_to(UP * cy).to_edge(LEFT, buff=0.55).shift(UP * 0.04)
        bg = Rectangle(width=14.3, height=h, fill_color="#05070A", fill_opacity=0.88,
                       stroke_width=0).move_to(UP * cy)
        bar = Rectangle(width=0.08, height=h - 0.25, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        bar.move_to(bg.get_left() + RIGHT * 0.2)
        return VGroup(bg, bar, txt)

    def say(self, text: str, *anims, run_time: float | None = None, hold: float = 0.0, keep=False):
        """Show narration as captions. Animations (if any) play during the first chunk."""
        self._log("say", text)
        chunks = _split_chunks(text)
        for i, ch in enumerate(chunks):
            cap = self._caption_mob(ch)
            self._log("cap", ch)                 # one subtitle line per caption chunk
            voice_len = self._speak(ch)          # 0.0 when captions only
            if self.caption is None:
                self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.35)
            else:
                self.play(FadeOut(self.caption, run_time=0.2), FadeIn(cap, run_time=0.3), run_time=0.35)
            self.caption = cap
            # hold the caption for reading time, or until the voice has finished (+ a breath)
            dur = max(read_time(ch), voice_len - 0.35 + VOICE_GAP) + (hold if i == len(chunks) - 1 else 0)
            if i == 0 and anims:
                rt = run_time if run_time is not None else min(max(1.2, dur * 0.6), 4.0)
                self.play(*anims, run_time=rt)
                dur -= rt
            self._hold(max(dur, 0.25))
        if not keep:
            pass

    def _hold(self, dur):
        """Hold the current caption for `dur` seconds while a thin bar under it fills up, so the
        screen is never completely still and the viewer can see how long this line lasts."""
        if self.caption is None or dur < 1.0:
            self.wait(dur)
            return
        bg = self.caption[0]
        start = bg.get_corner(DL) + RIGHT * 0.3 + UP * 0.07
        end = bg.get_corner(DR) + LEFT * 0.3 + UP * 0.07
        bar = Line(start, end, stroke_width=2.5, color=ACCENT, stroke_opacity=0.55)
        self.play(Create(bar), run_time=dur, rate_func=linear)
        self.caption.add(bar)

    def _speak(self, text: str) -> float:
        """Start the spoken version of `text` now (if a voice is on); return its length in s."""
        if not voice.ENABLED:
            return 0.0
        path, dur = voice.speak(text)
        self.add_sound(path)
        return dur

    def unsay(self):
        if self.caption is not None:
            self.play(FadeOut(self.caption), run_time=0.3)
            self.caption = None

    # ---------------------------------------------------------------- tags & boxes
    def tag(self, kind: str | None):
        """Small label at top-right of the stage saying whose statement this is."""
        anims = []
        if self.current_tag is not None:
            anims.append(FadeOut(self.current_tag))
            self.current_tag = None
        if kind:
            label, col = TAGS[kind]
            t = T(label, size=16, color=col, weight=BOLD)
            r = SurroundingRectangle(t, buff=0.1, corner_radius=0.08, color=col, stroke_width=1.5)
            g = VGroup(r, t).move_to(UP * 3.15 + RIGHT * (7.0 - r.width / 2 - 0.15))
            anims.append(FadeIn(g))
            self.current_tag = g
        if anims:
            self.play(*anims, run_time=0.4)

    def box(self, kind: str, body: str, width_chars=62, size=26, title: str | None = None):
        """Build (not play) one of the four guide boxes."""
        name, col = BOXES[kind]
        head = T(title or name, size=24, color=col, weight=BOLD)
        txt = para(body, width_chars=width_chars, size=size)
        content = VGroup(head, txt).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        rect = SurroundingRectangle(content, buff=0.3, corner_radius=0.15, color=col,
                                    stroke_width=2, fill_color=col, fill_opacity=0.08)
        return VGroup(rect, content)

    # ---------------------------------------------------------------- sections
    def section(self, number: str, title: str, subtitle: str = ""):
        self.clear_stage(keep_header=False)
        n = T(number, size=30, color=ACCENT, weight=BOLD)
        t = T(title, size=50, color=INK, weight=BOLD)
        if t.width > 12.5:
            t.scale_to_fit_width(12.5)
        g = VGroup(n, t)
        if subtitle:
            s = T(subtitle, size=26, color=MUTED)
            if s.width > 12.5:
                s.scale_to_fit_width(12.5)
            g.add(s)
        g.arrange(DOWN, buff=0.35)
        line = Line(LEFT * 3, RIGHT * 3, color=ACCENT, stroke_width=3).next_to(g, DOWN, buff=0.4)
        self._log("section", f"{number} {title}")
        spoken_len = self._speak(f"{number}. {title}.")
        self.play(FadeIn(n, shift=DOWN * 0.2), Write(t), run_time=1.4)
        anims = [Create(line)]
        if subtitle:
            anims.append(FadeIn(g[2]))
        self.play(*anims, run_time=0.8)
        self.wait(max(1.6, spoken_len - 2.2 + 0.5))
        self.play(FadeOut(VGroup(g, line)), run_time=0.6)
        self.header(title)

    # ---------------------------------------------------------------- why / how cards
    def why(self, question: str, answer: list[str], kind: str = "WHY?", think: float = 5.0,
            narration: list[str] | None = None, answer_size=26):
        """Interactive reasoning card.

        question  : the question, shown large
        answer    : list of reasoning steps (strings, **bold** allowed), revealed one by one
        narration : optional list of captions, one per answer step (defaults to the step text)
        """
        self.clear_stage()
        badge_t = T(kind, size=30, color=BG, weight=BOLD)
        badge = VGroup(RoundedRectangle(width=badge_t.width + 0.5, height=0.7, corner_radius=0.15,
                                        fill_color=GOLD, fill_opacity=1, stroke_width=0), badge_t)
        q = para(question, width_chars=62, size=32, color=INK)
        top = VGroup(badge, q).arrange(RIGHT, buff=0.4, aligned_edge=UP).to_edge(UP, buff=0.75)
        if top.width > 13:
            top.scale_to_fit_width(13)
        self._log("why", question)
        self.play(FadeIn(badge, scale=1.3), Write(q), run_time=1.5)
        # caption + think timer
        k = sum(map(ord, question)) % len(WHY_PROMPTS)
        self.say(WHY_PROMPTS[k].format(q=question))
        ring = Circle(radius=0.45, color="#333A46", stroke_width=6)
        arc = Arc(radius=0.45, start_angle=PI / 2, angle=-TAU, color=GOLD, stroke_width=6)
        lab = T("think", size=18, color=MUTED)
        timer = VGroup(ring, lab).move_to(ORIGIN + DOWN * 0.3)
        arc.move_to(ring)
        self.play(FadeIn(timer), run_time=0.3)
        self.play(Create(arc), run_time=think, rate_func=linear)
        self.play(FadeOut(VGroup(timer, arc)), run_time=0.3)
        # answer
        a_head = T("The answer", size=26, color=GREEN, weight=BOLD)
        steps = VGroup()
        for i, a in enumerate(answer):
            num = T(f"{i + 1}", size=22, color=BG, weight=BOLD)
            dot = VGroup(Circle(radius=0.2, fill_color=GREEN, fill_opacity=1, stroke_width=0), num)
            p = para(a, width_chars=82, size=answer_size)
            dot.next_to(p[0], LEFT, buff=0.25)
            steps.add(VGroup(dot, p))
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        body = VGroup(a_head, steps).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        body.next_to(top, DOWN, buff=0.45).align_to(top, LEFT)
        room = (top.get_bottom()[1] - 0.4) + 2.6
        if body.height > room:
            body.scale_to_fit_height(room)
            body.next_to(top, DOWN, buff=0.4).align_to(top, LEFT)
        max_w = 6.9 - top.get_left()[0]
        if body.width > max_w:
            body.scale_to_fit_width(max_w)
            body.next_to(top, DOWN, buff=0.4).align_to(top, LEFT)
        self.play(FadeIn(a_head), run_time=0.4)
        self.say(ANSWER_LEADS[k % len(ANSWER_LEADS)])
        narr = narration or answer
        for i, s in enumerate(steps):
            self.say(narr[i] if i < len(narr) else answer[i], FadeIn(s, shift=RIGHT * 0.2), run_time=0.8)
        self.wait(1.0)

    # ---------------------------------------------------------------- hooks, recaps, why-it-matters
    def hook(self, question: str, lines: list[str]):
        """Cold open for a scene: a big puzzle question that the scene then answers.

        question : shown large in the middle of the screen
        lines    : spoken lines (captions) that tease the puzzle; the first plays as the question appears
        """
        self.clear_stage()
        mark = T("?", size=150, color=GOLD, weight=BOLD).shift(UP * 1.2)
        ring = Circle(radius=1.05, color=GOLD, stroke_width=4).move_to(mark)
        q = para(question, width_chars=44, size=38, color=INK, align=ORIGIN)
        if q.width > 12.5:
            q.scale_to_fit_width(12.5)
        q.next_to(ring, DOWN, buff=0.45)
        self.play(SpinInFromNothing(mark), Create(ring), run_time=1.0)
        self.say(lines[0], Write(q), run_time=min(2.5, 0.5 + 0.04 * len(question)))
        for ln in lines[1:]:
            self.say(ln, Indicate(mark, color=ACCENT, scale_factor=1.15), run_time=0.8)
        self.play(FadeOut(VGroup(mark, ring, q), shift=UP * 0.3), run_time=0.6)
        self.unsay()

    def matters(self, text: str, title: str = "Why this matters for a real offshore foundation"):
        """A short 'so what?' card linking the idea to an actual wind-farm foundation."""
        self.clear_stage()
        icon = self._mini_turbine().scale(0.9).to_edge(LEFT, buff=0.9).shift(DOWN * 0.2)
        head = T(title, size=30, color=GREEN, weight=BOLD)
        if head.width > 9.6:
            head.scale_to_fit_width(9.6)
        body = para(text, width_chars=50, size=28, color=INK)
        card = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if card.height > 4.8:
            card.scale_to_fit_height(4.8)
        card.next_to(icon, RIGHT, buff=0.8)
        if card.get_right()[0] > 6.9:
            card.shift(LEFT * (card.get_right()[0] - 6.9))
        rect = SurroundingRectangle(card, buff=0.35, corner_radius=0.15, color=GREEN, stroke_width=2,
                                    fill_color=GREEN, fill_opacity=0.07)
        blades = icon[-1]
        self.play(FadeIn(icon, shift=UP * 0.3), Create(rect), FadeIn(head), run_time=0.9)
        self.say(text, FadeIn(body, shift=RIGHT * 0.2),
                 Rotate(blades, angle=-2 * TAU, about_point=blades.get_center()), run_time=3.0)
        self.clear_stage()

    def _mini_turbine(self):
        sea = Line(LEFT * 1.4, RIGHT * 1.4, color=ACCENT, stroke_width=3).shift(DOWN * 1.2)
        bed = Line(LEFT * 1.4, RIGHT * 1.4, color="#8D6E63", stroke_width=4).shift(DOWN * 2.2)
        legs = VGroup(Line([-0.7, -2.2, 0], [-0.25, -0.6, 0]), Line([0.7, -2.2, 0], [0.25, -0.6, 0]),
                      Line([-0.55, -1.7, 0], [0.55, -1.7, 0]), Line([-0.4, -1.15, 0], [0.4, -1.15, 0]))
        legs.set_stroke(INK, 3)
        feet = VGroup(*[Rectangle(width=0.36, height=0.3, color=GOLD, stroke_width=2.5).move_to([x, -2.25, 0])
                        for x in (-0.7, 0.7)])
        tower = Line([0, -0.6, 0], [0, 1.4, 0], stroke_width=5, color=INK)
        hub = Dot([0, 1.4, 0], radius=0.08, color=INK)
        blades = VGroup(*[Line([0, 1.4, 0], [0, 1.4, 0] + 1.0 * np.array([np.cos(a), np.sin(a), 0]),
                               stroke_width=4, color=INK) for a in (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)],
                        hub)
        return VGroup(sea, bed, legs, feet, tower, blades)

    def recap(self, points: list[str], next_up: str | None = None):
        """Quick recap of the scene (ticks appear one by one), then a teaser for what comes next."""
        self.clear_stage()
        title = T("Quick recap", size=36, color=GOLD, weight=BOLD).to_edge(UP, buff=0.75).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(title, shift=RIGHT * 0.3), run_time=0.5)
        rows = VGroup()
        for p in points:
            tick = T("✓", size=30, color=GREEN, weight=BOLD)
            txt = para(p, width_chars=64, size=26, color=INK)
            rows.add(VGroup(tick, txt).arrange(RIGHT, buff=0.3, aligned_edge=UP))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(title, DOWN, buff=0.45).align_to(title, LEFT)
        if rows.height > 4.4:
            rows.scale_to_fit_height(4.4).next_to(title, DOWN, buff=0.4).align_to(title, LEFT)
        for p, r in zip(points, rows):
            self.say(p, FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        if next_up:
            self.play(FadeOut(VGroup(title, rows)), run_time=0.5)
            self.unsay()
            lab = T("Coming up next", size=28, color=ACCENT, weight=BOLD)
            arrow = Arrow(LEFT * 1.2, RIGHT * 1.2, color=ACCENT, stroke_width=6)
            nxt = para(next_up, width_chars=46, size=32, color=INK, align=ORIGIN)
            grp = VGroup(lab, arrow, nxt).arrange(DOWN, buff=0.35).move_to(UP * 0.4)
            if grp.height > 5:
                grp.scale_to_fit_height(5)
            self.play(FadeIn(lab), GrowArrow(arrow), run_time=0.6)
            self.say(next_up, FadeIn(nxt, shift=UP * 0.2), arrow.animate.shift(RIGHT * 0.4), run_time=1.2)
        self.clear_stage()

    # ---------------------------------------------------------------- utilities
    def clear_stage(self, keep_header=True, run_time=0.6):
        keep = set()
        if keep_header and self.hdr is not None:
            keep.add(self.hdr)
        mobs = [m for m in self.mobjects if m not in keep]
        self.caption = None
        self.current_tag = None
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)
        if not keep_header:
            self.hdr = None

    def stage_title(self, text, color=INK, size=36):
        t = T(text, size=size, color=color, weight=BOLD)
        if t.width > 9.8:
            t.scale_to_fit_width(9.8)
        # left-aligned so it never runs into the source tag at the top right
        t.to_edge(UP, buff=0.7).to_edge(LEFT, buff=0.6)
        return t


def table(rows, col_widths, header_color=ACCENT, size=20, row_h=None, line_color="#3A4150",
          width_chars=None):
    """Simple table from a list of rows (first row = header). Cells may contain **bold**.
    col_widths in scene units; text in each cell is wrapped to fit."""
    cells = []
    for r, row in enumerate(rows):
        rc = []
        for c, cell in enumerate(row):
            chars = max(6, int(col_widths[c] * 10.5 * 20 / size))
            col = header_color if r == 0 else INK
            p = para(cell, width_chars=chars, size=size, color=col)
            # shrink the wrap width until the cell really fits inside its column
            while p.width > col_widths[c] - 0.3 and chars > 6:
                chars -= 2
                p = para(cell, width_chars=chars, size=size, color=col)
            if p.width > col_widths[c] - 0.3:
                p.scale_to_fit_width(col_widths[c] - 0.3)
            rc.append(p)
        cells.append(rc)
    heights = [max(p.height for p in rc) + 0.3 for rc in cells]
    total_w = sum(col_widths)
    g = VGroup()
    y = 0
    for r, rc in enumerate(cells):
        x = -total_w / 2
        for c, p in enumerate(rc):
            p.move_to([x + 0.15, y - heights[r] / 2, 0], aligned_edge=LEFT)
            g.add(p)
            x += col_widths[c]
        y -= heights[r]
        g.add(Line([-total_w / 2, y, 0], [total_w / 2, y, 0], stroke_width=1,
                   color=header_color if r == 0 else line_color))
    top = Line([-total_w / 2, 0, 0], [total_w / 2, 0, 0], stroke_width=2, color=header_color)
    g.add(top)
    g.move_to(ORIGIN)
    return g
