"""Chapter 6, part A: the opening quote, the eight-question hook, 6.0 Overview and 6.1 Summary.

C6S00  Opening: the Cornell-Krawinkler quote, the "denouement" paragraph, the eight questions
       this video promises to answer, and the road we travelled (Chapters 1 to 5)
C6S01  6.0 Overview: risk can't be zero, what each bridge category must survive, why uniform
       risk across a country helps planning, and the scope sentence decoded word by word
C6S02  6.1 (1) Damage: material laws, six damage states, the damage envelope, verification,
       and use in performance-based design
C6S03  6.1 (2) Risk: the five-step risk chain, the risk integral evaluated live, the 16 scaling
       methods and the efficient intensity measure
C6S04  6.1 (3) Design: the three knobs, the loop, the parametric study, the two shortcuts, the
       IRC check and the recommendations

What is illustrative: the "1,000 Normal bridges" planning example in C6S01 and the fragility
medians fed to the risk integral in C6S03 only show how the ideas behave. Every other number is
the thesis's own or computed from it in common/design.py, common/damage.py and common/risk.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from common.damage import STATE_ORDER, STATE_NAMES, STATE_VALUE  # noqa: E402
from common.risk import hazard_prob, fragility, risk_integral, METHOD_ORDER  # noqa: E402
from ch03_damage.plotting import plot_axes  # noqa: E402

ORANGE_C = "#ff9f43"
CAT_COL = {"Normal": BLUE_C, "Important": ORANGE_C, "Critical": RED_C}
STATE_COL = {"C": BLUE_C, "Y": GREEN_C, "S": ACCENT, "B": PURPLE_C, "Cr": RED_C, "F": ORANGE_C}

# The eight questions the chapter promises to answer (paid off in C6S11)
QUESTIONS = [
    "How many different ways can a pier get damaged, step by step?",
    "Does the up-and-down shaking really matter?",
    "Which of 16 ways to scale an earthquake wins?",
    "How do you measure 'how strong' a quake is, for a stiff pier and a flexible one?",
    "Do piers designed by today's Indian codes have uniform risk?",
    "Is the IRC rule for ties too much, or too little?",
    "Of the three design knobs, which one matters most?",
    "So what axial stress ratio should a pier in zone VI have?",
]


def chapter_road(n=6, width=12.0, y=0.0, labels=None, active=None):
    """A road with one station per chapter. Returns (group, stations)."""
    road = Line([-width / 2, y, 0], [width / 2, y, 0], color=MUTED, stroke_width=6)
    stations = VGroup()
    for i in range(n):
        x = -width / 2 + width * (i + 0.5) / n
        col = ACCENT if active is not None and i == active else BLUE_C
        dot = Circle(radius=0.28, color=col, fill_color=BG, fill_opacity=1, stroke_width=4).move_to([x, y, 0])
        num = Text(str(i + 1), font_size=24, color=col, weight=BOLD).move_to(dot)
        g = VGroup(dot, num)
        if labels:
            lab = Text(labels[i], font_size=18, color=INK, line_spacing=0.8)
            if lab.width > width / n - 0.15:
                lab.scale_to_fit_width(width / n - 0.15)
            lab.next_to(dot, DOWN if i % 2 == 0 else UP, buff=0.3)
            g.add(lab)
        stations.add(g)
    return VGroup(road, stations), stations


# =============================================================================
class C6S00_Opening(LectureScene):
    def construct(self):
        t1 = Text("Chapter 6", font_size=34, color=ACCENT)
        t2 = Text("Summary and Concluding Remarks", font_size=52, weight=BOLD)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.3).shift(UP * 1.0)
        self.say("And here we are. Chapter Six! The last one. We've climbed through material laws, damage envelopes, "
                 "sixteen ways to scale an earthquake, fragility curves, risk integrals, and a whole design procedure. "
                 "Now we get to stand at the top and look back at the view.")
        self.play(FadeIn(t1, shift=DOWN * 0.3), Write(t2))
        self.sync()
        self.play(grp.animate.scale(0.6).to_edge(UP, buff=0.4))
        q = para("“The final challenge is not in predicting performance or estimating losses; it is in contributing "
                 "effectively to the reduction of losses and the improvement of safety. We must never forget this.”",
                 size=30, width=11.0)
        who = Text("C. Allin Cornell and Helmut Krawinkler", font_size=26, color=ACCENT).next_to(q, DOWN, buff=0.4)
        VGroup(q, who).move_to(DOWN * 0.3)
        self.say("The chapter opens with two giants of earthquake engineering, Allin Cornell and Helmut Krawinkler. "
                 "The final challenge is not in predicting performance, or estimating losses. It is in actually "
                 "reducing losses, and improving safety. We must never forget this.")
        self.play(FadeIn(q), run_time=2)
        self.play(FadeIn(who))
        self.sync()
        self.say("And that's a gentle little warning, isn't it? It's so easy to fall in love with the method. "
                 "The beautiful integral, the clever scaling trick. But nobody's life is saved by an integral. "
                 "It's saved by a pier that stays standing.")
        self.wait(0.5)
        self.sync()
        self.clear_all()

        hd = self.headline("The dénouement")
        self.play(FadeIn(hd))
        steps = VGroup(*[box_label(t, c, 24, w=3.6, h=0.9) for t, c in (
            ("assess the hazard", RED_C), ("quantify the demand", ORANGE_C), ("evaluate performance", BLUE_C))]
                       ).arrange(RIGHT, buff=0.5).shift(UP * 0.9)
        arrows = VGroup(*[Arrow(steps[i].get_right(), steps[i + 1].get_left(), buff=0.08, color=MUTED)
                          for i in range(2)])
        goal = box_label("a safer built environment", GREEN_C, 32, w=7.0, h=1.0, fill=0.25).shift(DOWN * 1.4)
        down = Arrow(steps[1].get_bottom(), goal.get_top(), buff=0.15, color=GREEN_C, stroke_width=6)
        self.say("Then a short paragraph with a lovely French word in it: the dénouement, the bit at the end of a "
                 "story where all the threads are tied up. Earthquakes are a unique and complicated kind of load. "
                 "So engineers keep doing three things, with ever more accuracy: assess the hazard, quantify the "
                 "demand, and evaluate how the structure performs.")
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in steps], lag_ratio=0.4), Create(arrows))
        self.sync()
        self.say("That's how earthquake engineering grew into its own specialised branch, with very sophisticated "
                 "tools. But the thesis says: don't get lost in the details. The whole point is this. A safer built "
                 "environment.")
        self.play(GrowArrow(down), FadeIn(goal, scale=0.9))
        self.sync()
        self.clear_all()

        # ---------------------------------------------------------- the hook
        hd = self.headline("Eight questions. By the end, you'll answer them all.", color=ACCENT)
        self.play(FadeIn(hd))
        cards = VGroup()
        for i, qq in enumerate(QUESTIONS):
            num = Text(f"{i + 1}", font_size=26, color=BG, weight=BOLD)
            dot = Circle(radius=0.24, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            num.move_to(dot)
            t = Text(qq, font_size=21, color=INK)
            if t.width > 5.2:
                t = para(qq, size=21, width=5.2)
            cards.add(VGroup(VGroup(dot, num), t).arrange(RIGHT, buff=0.2))
        col1 = VGroup(*cards[:4]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        col2 = VGroup(*cards[4:]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        VGroup(col1, col2).arrange(RIGHT, buff=0.6, aligned_edge=UP).next_to(hd, DOWN, buff=0.55)
        self.say("Okay, here's my challenge for you. Eight questions. Right now, some of them might feel a bit fuzzy. "
                 "By the end of this video, you'll be able to answer every single one, in a sentence. Ready?")
        self.sync()
        for i, c in enumerate(cards):
            self.say(QUESTIONS[i])
            self.play(FadeIn(c, shift=RIGHT * 0.2), run_time=0.6)
            self.sync(0.25)
        self.say("Hold on to those. We'll come back for them at the very end. No peeking!")
        self.play(Indicate(hd, color=ACCENT))
        self.sync()
        self.clear_all()

        # ---------------------------------------------------------- the road so far
        hd = self.headline("The road we travelled")
        self.play(FadeIn(hd))
        labels = ["Introduction", "Literature", "Damage", "Risk", "Design", "Summary"]
        road, st = chapter_road(labels=labels, active=5, y=0.6)
        self.play(Create(road[0]))
        notes = ["why risk, not just strength", "what others have done", "six damage states, the envelope",
                 "hazard × fragility = risk", "a pier that hits its risk band", "the view from the top"]
        self.say("Let's walk the road once more. Chapter One asked why we should design for risk and not just "
                 "strength. Chapter Two toured everything other researchers had done. Chapter Three built the damage "
                 "machinery: six damage states and the damage envelope. Chapter Four turned shaking into a risk "
                 "number. Chapter Five used that number to design a pier. And Chapter Six, today, is the view from "
                 "the top.")
        per = max(0.5, self.left() / 6 * 0.8)
        for i in range(6):
            self.play(FadeIn(st[i], scale=0.8), run_time=min(0.8, per))
            n = para(notes[i], size=20, width=1.95, color=MUTED)
            n.next_to(st[i], UP if i % 2 == 0 else DOWN, buff=0.25)
            self.play(FadeIn(n), run_time=0.3)
            self.wait(max(0, per - 1.1))
        self.sync()
        plan = VGroup(*[Text(t, font_size=24, color=c) for t, c in (
            ("6.0  Overview", INK), ("6.1  Summary", INK), ("6.2  Conclusions", ACCENT), ("6.3  Recommendations", GREEN_C),
            ("6.4  Limitations", RED_C), ("6.5  Future research", PURPLE_C))]).arrange_in_grid(2, 3, buff=(0.8, 0.25))
        plan.to_edge(DOWN, buff=0.35)
        self.say("And the chapter itself has six little parts. An overview. A summary of what was done. The "
                 "conclusions, which are what was found. Recommendations. Then the honest bit: limitations. And "
                 "finally, where research should go next. Let's go!")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in plan], lag_ratio=0.25))
        self.sync()
        self.clear_all()
        self.objectives(
            ["Summarise the damage method: six states, one envelope, one index",
             "Summarise the risk chain: hazard, records, scaling, fragility, risk",
             "Summarise the design procedure: three knobs, a band, two shortcuts",
             "State the main conclusions and the recommendations for Indian bridges",
             "Explain the limitations, and where research goes next"],
            "This last lecture pulls the whole thesis together. By the end of it, you should be able to do these five "
            "things, which is really the whole thesis in your own words.")


# =============================================================================
class C6S01_Overview(LectureScene):
    def construct(self):
        self.section_title("6.0", "Overview", "why uniform risk, and exactly what was designed")
        self.clear_all()
        self.set_corner("6.0  Overview")

        hd = self.headline("Risk can never be zero")
        self.play(FadeIn(hd))
        ax, lab = plot_axes((0, 10, 2), (0, 1, 0.2), 7.0, 3.8, "money and effort", "risk", size=22, numbers=False)
        VGroup(ax, lab).shift(LEFT * 2.0 + DOWN * 0.4)
        cur = ax.plot(lambda x: 0.92 * np.exp(-0.45 * x) + 0.04, x_range=[0, 10], color=PURPLE_C, stroke_width=5)
        floor = DashedLine(ax.c2p(0, 0.04), ax.c2p(10, 0.04), color=RED_C)
        fl = Text("never reaches zero", font_size=22, color=RED_C).next_to(ax.c2p(10, 0.04), RIGHT, buff=0.2)
        self.say("First sentence of the overview, and it's a big one. Earthquake risk can never be fully eliminated. "
                 "Pour in more concrete, more steel, more money, and the risk keeps falling. But it never touches "
                 "zero. There's always a bigger earthquake out there, however rare.")
        self.play(Create(ax), FadeIn(lab))
        self.play(Create(cur), run_time=2)
        self.play(Create(floor), FadeIn(fl))
        self.sync()
        acc = ax.c2p(4.2, 0.92 * np.exp(-0.45 * 4.2) + 0.04)
        star = Star(n=5, outer_radius=0.2, color=ACCENT, fill_opacity=1).move_to(acc)
        fac = VGroup(Text("“acceptable” depends on:", font_size=24, color=ACCENT),
                     *[bullet_text(t, size=22) for t in ("what society will tolerate", "the economy",
                                                         "past losses", "what the structure is for")]
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        self.say("So we don't aim for zero. We aim for acceptable. And acceptable is, in the thesis's own word, "
                 "subjective. It depends on what society will put up with, on the economy, on what's been lost "
                 "before, and on what the structure is for.")
        self.play(FadeIn(star, scale=0.5))
        self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in fac], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        hd = self.headline("But one thing is universal")
        self.play(FadeIn(hd))
        cols = VGroup()
        for cat, job in (("Normal", "at least: nobody dies"), ("Important", "stay usable after the quake"),
                         ("Critical", "keep working, no matter what")):
            b = Rectangle(width=3.2, height=0.25, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=1)
            p1 = Rectangle(width=0.22, height=1.2, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=1)
            p1.next_to(b, DOWN, buff=0).shift(LEFT * 0.9)
            p2 = p1.copy().shift(RIGHT * 1.8)
            br = VGroup(b, p1, p2)
            name = Text(cat, font_size=28, color=CAT_COL[cat], weight=BOLD).next_to(br, UP, buff=0.3)
            j = Text(job, font_size=22, color=INK).next_to(br, DOWN, buff=0.35)
            r = Text(f"Rco,MA = {RCO_MA[cat]:.2f} % in 50 yr", font_size=22, color=CAT_COL[cat]).next_to(j, DOWN, buff=0.25)
            cols.add(VGroup(name, br, j, r))
        cols.arrange(RIGHT, buff=0.8).shift(DOWN * 0.2)
        self.say("But here's the thing everyone agrees on. A more important bridge should behave better. A normal "
                 "bridge must, at the very least, not kill anyone. Higher categories have to do more: keep working "
                 "after the earthquake, so ambulances, supplies and the economy can keep moving.")
        self.play(LaggedStart(*[FadeIn(c[:3], shift=UP * 0.2) for c in cols], lag_ratio=0.35))
        self.sync()
        self.say("Which is exactly why Chapter Five gave each category its own ceiling on collapse risk. Point seven "
                 "five percent in fifty years for Normal. Point two eight for Important. Just point zero eight for "
                 "Critical. Nearly ten times stricter.")
        self.play(LaggedStart(*[FadeIn(c[3]) for c in cols], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        # ------------------------------------------------- why uniform helps planning
        hd = self.headline("Why “uniform” risk, across a whole country?")
        self.play(FadeIn(hd))
        ax, lab = plot_axes((0, 5, 1), (0, 1.2, 0.2), 6.0, 4.2, "", "risk, % in 50 yr", size=20, xticks=[])
        VGroup(ax, lab).shift(LEFT * 3.4 + DOWN * 0.5)
        bars = VGroup()
        for i, z in enumerate(ZONES):
            v = TABLE_54["Normal"][z]
            x = i + 0.5
            bar = Rectangle(width=0.8 * ax.x_length / 5, height=max(0.02, ax.c2p(0, v)[1] - ax.c2p(0, 0)[1]),
                            fill_color=BLUE_C, fill_opacity=0.75, stroke_width=0)
            bar.move_to(ax.c2p(x, 0), aligned_edge=DOWN)
            t = Text(f"{v:.2f}", font_size=18, color=INK).next_to(bar, UP, buff=0.08)
            zl = Text(f"zone {z}", font_size=18, color=MUTED).next_to(ax.c2p(x, 0), DOWN, buff=0.15)
            bars.add(VGroup(bar, t, zl))
        band = Rectangle(width=ax.x_length, height=ax.c2p(0, RCO_MA["Normal"])[1] - ax.c2p(0, RCO_T["Normal"])[1],
                         fill_color=GREEN_C, fill_opacity=0.18, stroke_width=0).move_to(
            ax.c2p(2.5, (RCO_MA["Normal"] + RCO_T["Normal"]) / 2))
        bl = Text("the Normal band", font_size=18, color=GREEN_C).next_to(band.get_corner(UL), UR, buff=0.05).shift(DOWN * 0.3 + RIGHT * 0.05)
        self.say("Now, why does the thesis insist on uniform risk, the same risk everywhere in the country? Look at "
                 "the Normal bridges from Table five point four, designed by today's codes. Zone two: point zero six "
                 "percent. Zone six: one point zero six percent. Same category, same codes, nearly eighteen times "
                 "the risk.")
        self.play(Create(ax), FadeIn(lab))
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.2))
        self.play(FadeIn(band), FadeIn(bl))
        self.sync()
        n_lo = 1000 * TABLE_54["Normal"]["II"] / 100
        n_hi = 1000 * TABLE_54["Normal"]["VI"] / 100
        n_u = 1000 * RCO_MA["Normal"] / 100
        calc = VGroup(Text("Picture 1,000 Normal bridges (illustrative)", font_size=22, color=ACCENT),
                      Text(f"today: {n_lo:.1f} to {n_hi:.1f} expected collapses", font_size=22),
                      Text("in 50 years, depending on the zone", font_size=22),
                      Text(f"uniform: at most {n_u:.1f}, anywhere", font_size=22, color=GREEN_C),
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.4).shift(UP * 1.0)
        self.say(f"Here's why that matters, with a little made-up example. Picture a thousand Normal bridges. With "
                 f"today's spread, you'd expect anything from about {n_lo:.1f} to about {n_hi:.0f} collapses in fifty "
                 f"years, depending on where they are. With uniform risk, you know the answer anywhere: at most "
                 f"{n_u:.1f}.")
        self.play(LaggedStart(*[FadeIn(c) for c in calc], lag_ratio=0.3))
        self.sync()
        plan = para("Same risk everywhere → you can predict the consequences → better preparedness, and "
                    "smarter use of rescue and repair resources after the event.", size=22, width=4.8, color=MUTED
                    ).next_to(calc, DOWN, buff=0.4).align_to(calc, LEFT)
        self.say("And that's the planning payoff. If the risk is the same everywhere, you can predict what an "
                 "earthquake will do to your bridge network. You know how many repair crews to train, where to "
                 "stock materials, and how to share out help after the event.")
        self.play(FadeIn(plan))
        self.sync()
        self.clear_all()

        # ------------------------------------------------- the scope sentence, decoded
        hd = self.headline("One long sentence, five ideas")
        self.play(FadeIn(hd))
        sent = para("“... design procedure for single-curvature, flexure-governing, concentrically loaded, "
                    "single-column RC bridge piers, involving Tri-NRHA.”", size=26, width=12.0, color=MUTED
                    ).next_to(hd, DOWN, buff=0.35)
        self.say("The overview ends with one long sentence that says exactly what was designed. It's a mouthful. "
                 "Single curvature, flexure governing, concentrically loaded, single column R C bridge piers, "
                 "involving tri directional nonlinear response history analysis. Let's unpack it, one phrase at a "
                 "time.")
        self.play(FadeIn(sent))
        self.sync()
        icons = VGroup()

        # 1 single curvature: cantilever bending one way
        base = Line(LEFT * 0.6, RIGHT * 0.6, color=MUTED)
        col = VMobject(color=CONCRETE, stroke_width=10)
        col.set_points_smoothly([[0, 0, 0], [0.08, 0.6, 0], [0.3, 1.2, 0], [0.6, 1.7, 0]])
        i1 = VGroup(base, col)
        # 2 flexure-governing: bending crack at the base, not a diagonal shear crack
        p2 = Rectangle(width=0.45, height=1.7, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).shift(UP * 0.85)
        cr = VGroup(*[Line([-0.22, 0.15 + 0.18 * k, 0], [-0.02, 0.15 + 0.18 * k, 0], color=RED_C, stroke_width=3)
                      for k in range(3)])
        i2 = VGroup(Line(LEFT * 0.6, RIGHT * 0.6, color=MUTED), p2, cr)
        # 3 concentric: deck load through the centre
        p3 = Rectangle(width=0.45, height=1.4, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).shift(UP * 0.7)
        d3 = Rectangle(width=1.3, height=0.18, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=1).next_to(p3, UP, buff=0)
        a3 = Arrow(UP * 2.4, UP * 1.6, buff=0, color=ACCENT, stroke_width=5)
        i3 = VGroup(Line(LEFT * 0.6, RIGHT * 0.6, color=MUTED), p3, d3, a3)
        # 4 single column RC
        p4 = Rectangle(width=0.5, height=1.7, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).shift(UP * 0.85)
        bars4 = VGroup(*[Line([x, 0.05, 0], [x, 1.65, 0], color=ACCENT, stroke_width=2) for x in (-0.17, 0.17)])
        i4 = VGroup(Line(LEFT * 0.6, RIGHT * 0.6, color=MUTED), p4, bars4)
        # 5 Tri-NRHA: three arrows x, y, z
        o = ORIGIN + UP * 0.6
        i5 = VGroup(Arrow(o, o + RIGHT * 1.0, buff=0, color=BLUE_C), Arrow(o, o + UR * 0.6, buff=0, color=GREEN_C),
                    Arrow(o, o + UP * 1.0, buff=0, color=RED_C), Text("x  y  z", font_size=18, color=MUTED).next_to(o, DOWN, buff=0.2))
        texts = [("single-curvature", "bends one way only: a cantilever fixed at the base, free at the top"),
                 ("flexure-governing", "it fails by bending, not by shear; shear failure is designed out"),
                 ("concentrically loaded", "the deck sits right on the centre: no built-in eccentric moment"),
                 ("single-column RC", "one reinforced-concrete column per support"),
                 ("Tri-NRHA", "shaken in all three directions at once, nonlinear, step by step in time")]
        rows = VGroup()
        for ic, (a, b) in zip((i1, i2, i3, i4, i5), texts):
            ic.scale_to_fit_height(0.75)
            ta = Text(a, font_size=22, color=ACCENT, weight=BOLD)
            tb = Text(b, font_size=20, color=INK)
            rows.add(VGroup(ic, VGroup(ta, tb).arrange(DOWN, aligned_edge=LEFT, buff=0.06)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(sent, DOWN, buff=0.35)
        if rows.height > 5.0:
            rows.scale_to_fit_height(5.0).next_to(sent, DOWN, buff=0.3)
        says = ["Single curvature: the pier bends one way only, like a diving board standing on end. Fixed at the "
                "base, free at the top.",
                "Flexure governing: it fails by bending, those horizontal cracks at the base, and not by a brittle "
                "diagonal shear crack. Shear failure is designed out.",
                "Concentrically loaded: the deck sits right on the centre line, so there's no moment built in before "
                "the earthquake even starts.",
                "Single column R C: one reinforced concrete column holding up each support.",
                "And Tri N R H A: the pier is shaken in all three directions at once, left right, front back, and up "
                "down, with its full nonlinear behaviour, one tiny time step after another."]
        for r, s in zip(rows, says):
            self.say(s)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.sync(0.3)
        self.say("Keep that list in your pocket. When we get to the limitations later, every one of these words "
                 "turns out to be a fence around what the results can be used for.")
        self.wait(0.5)
        self.sync()
        self.clear_all()


# =============================================================================
class C6S02_SummaryDamage(LectureScene):
    def construct(self):
        self.section_title("6.1 (1)", "Summary: finding and measuring damage", "what Chapter 3 built")
        self.clear_all()
        self.set_corner("6.1 (1)  Damage")

        hd = self.headline("Three key elements, three chapters")
        self.play(FadeIn(hd))
        el = VGroup(*[box_label(t, c, 26, w=3.8, h=1.3) for t, c in (
            ("(1) identify and\nquantify damage", BLUE_C), ("(2) evaluate\nrisk", PURPLE_C),
            ("(3) category-wise\nuniform-risk design", GREEN_C))]).arrange(RIGHT, buff=0.4).shift(UP * 0.4)
        chs = VGroup(*[Text(t, font_size=22, color=MUTED).next_to(el[i], DOWN, buff=0.3)
                       for i, t in enumerate(("Chapter 3", "Chapter 4", "Chapter 5"))])
        self.say("Section six point one, the summary, says the whole thesis rests on three key elements. One: find "
                 "and measure structural damage. Two: evaluate risk. Three: design for uniform risk, category by "
                 "category. And they map neatly onto Chapters Three, Four and Five.")
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.2) for e in el], lag_ratio=0.3))
        self.play(FadeIn(chs))
        self.sync()
        self.play(el[1:].animate.set_opacity(0.25), chs[1:].animate.set_opacity(0.25), Indicate(el[0], color=BLUE_C))
        self.say("Let's start with the first one, damage.")
        self.sync()
        self.clear_all()

        # (a) material laws -> six states
        hd = self.headline("(a) Material laws, tuned for two jobs")
        self.play(FadeIn(hd))
        jobs = VGroup(box_label("(i) run the nonlinear analysis of the pier", BLUE_C, 24, w=6.0, h=0.8),
                      box_label("(ii) spot six damage states from strains", ACCENT, 24, w=6.0, h=0.8)
                      ).arrange(DOWN, buff=0.3).to_edge(LEFT, buff=0.6).shift(UP * 1.2)
        self.say("Part a. Existing material laws for concrete and steel were picked, and then fine tuned, for two "
                 "jobs at once. One, to run the nonlinear analysis of the pier. Two, to spot damage, straight from "
                 "the strains.")
        self.play(FadeIn(jobs[0], shift=RIGHT * 0.2))
        self.play(FadeIn(jobs[1], shift=RIGHT * 0.2))
        self.sync()
        what = {"C": "concrete cracks in tension", "Y": "bars yield in tension", "S": "cover concrete spalls off",
                "B": "bars buckle in compression", "Cr": "core concrete crushes", "F": "bars snap in tension"}
        rows = VGroup()
        x0 = jobs.get_left()[0] + 0.2
        y0 = jobs.get_bottom()[1] - 0.6
        for i, k in enumerate(STATE_ORDER):
            y = y0 - 0.55 * i
            dot = Circle(radius=0.16, fill_color=STATE_COL[k], fill_opacity=1, stroke_width=0).move_to([x0, y, 0])
            n = Text(STATE_NAMES[k], font_size=26, color=STATE_COL[k], weight=BOLD)
            n.move_to([x0 + 0.35, y, 0], aligned_edge=LEFT)
            w = Text(what[k], font_size=24, color=INK).move_to([x0 + 2.5, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(dot, n, w))
        pr = pier(height=4.2, width=1.0).to_edge(RIGHT, buff=1.6).shift(DOWN * 0.3)
        gr = Line(pr.get_bottom() + LEFT * 1.2, pr.get_bottom() + RIGHT * 1.2, color=MUTED)
        self.say("The six phenomenological damage states. Phenomenological is just a fancy word for: things you can "
                 "actually see happen. Cracking. Yielding. Spalling. Buckling. Crushing. And fracture.")
        self.play(FadeIn(pr), Create(gr))
        marks = VGroup()
        y0 = pr.get_bottom()[1]
        for i, (r, k) in enumerate(zip(rows, STATE_ORDER)):
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            m = Dot(pr.get_center() + DOWN * (pr.height / 2 - 0.3 - 0.35 * i) + (LEFT if i % 2 else RIGHT) * 0.25,
                    radius=0.12, color=STATE_COL[k])
            marks.add(m)
            self.play(FadeIn(m, scale=2), run_time=0.3)
        self.sync()
        self.why("Why strains, and not drift?",
                 ["a strain is what the material itself feels, and what makes it crack, buckle or snap",
                  "the drift at which a bar buckles shifts with axial load, size and direction",
                  "so a strain limit works for any pier; a drift limit only for the one it was tuned on"],
                 a_say="Because a strain is what the material actually feels. It's what makes concrete crack and bars "
                       "buckle. The drift at which a bar buckles moves around with the axial load, the size of the "
                       "section, the direction of shaking. So a strain limit travels from pier to pier. A drift limit "
                       "only fits the pier it was tuned on.")
        self.clear_all()

        # (b) the damage envelope
        hd = self.headline("(b) The damage envelope")
        self.play(FadeIn(hd))
        plane = NumberPlane(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=6.0, y_length=4.5,
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.15}).shift(LEFT * 3.0 + DOWN * 0.15)
        xl = Text("top displacement, x", font_size=18, color=MUTED).next_to(plane, DOWN, buff=0.1)
        yl = Text("y", font_size=18, color=MUTED).next_to(plane, LEFT, buff=0.1)
        rings = VGroup()
        radii = {"C": 0.25, "Y": 0.6, "S": 1.15, "B": 1.75, "Cr": 2.05, "F": 2.55}
        for k in STATE_ORDER:
            r0 = radii[k]
            curve_pts = [plane.c2p(r0 * (1 + 0.12 * np.cos(4 * t)) * np.cos(t), r0 * (1 + 0.12 * np.cos(4 * t)) * np.sin(t) * 0.95)
                         for t in np.linspace(0, 2 * np.pi, 120)]
            ring = VMobject(color=STATE_COL[k], stroke_width=3).set_points_smoothly(curve_pts)
            rings.add(ring)
        self.say("Part b is the star of Chapter Three: the damage envelope. Look down on the top of the pier from "
                 "above. Push it in any direction. For every direction, there's a distance at which it cracks, a "
                 "distance at which bars yield, and so on. Join those distances up all the way round, and you get a "
                 "ring for each damage state.")
        self.play(Create(plane), FadeIn(xl), FadeIn(yl))
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), run_time=3)
        self.sync()
        path = VMobject(color=INK, stroke_width=2.5)
        pts = [plane.c2p(0, 0)]
        rng = np.random.default_rng(3)
        x, y = 0.0, 0.0
        for k in range(60):
            amp = 0.3 + 1.8 * (k / 60)
            x = amp * np.sin(0.9 * k) + rng.normal(0, 0.1)
            y = 0.7 * amp * np.sin(0.63 * k + 0.4) + rng.normal(0, 0.1)
            pts.append(plane.c2p(x, y))
        path.set_points_smoothly(pts)
        steps = VGroup(Text("1. which rings did the path cross?", font_size=22, color=ACCENT),
                       Text("    → the damage sequence", font_size=22),
                       Text("2. how far past the last one?", font_size=22, color=ACCENT),
                       Text("    → how severe (Damage Index)", font_size=22),
                       Text("3. checked against test piers", font_size=22, color=GREEN_C),
                       Text("    from the literature", font_size=22)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        self.say("Now run an earthquake. The top of the pier wanders around this plane. The method does two things. "
                 "First, it reads which rings the path has crossed, and in what order. That's the damage sequence. "
                 "Then it measures how far past the last ring it went. That's the severity. And the whole thing was "
                 "checked against real test piers from the literature.")
        self.play(Create(path), run_time=4)
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.25))
        self.sync()
        uses = VGroup(*[box_label(t, c, 22, w=3.6, h=0.7) for t, c in (
            ("design", BLUE_C), ("performance evaluation", PURPLE_C), ("post-quake inspection", GREEN_C))]
                      ).arrange(DOWN, buff=0.2).to_edge(RIGHT, buff=0.5).to_edge(DOWN, buff=0.3)
        self.say("And the beauty of it: one method, three uses. At the design stage, when evaluating an existing "
                 "pier, and after an earthquake, on site, with a clipboard. We'll see exactly how in the conclusions.")
        uses.next_to(steps, DOWN, buff=0.35).align_to(steps, LEFT)
        if uses.get_bottom()[1] < -3.7:
            self.play(steps.animate.shift(UP * (-3.7 - uses.get_bottom()[1])), run_time=0.4)
            uses.next_to(steps, DOWN, buff=0.35).align_to(steps, LEFT)
        self.play(LaggedStart(*[FadeIn(u, shift=UP * 0.2) for u in uses], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        hd = self.headline("(c) And then: plugged into performance-based design")
        self.play(FadeIn(hd))
        chain = VGroup(*[box_label(t, c, 22, w=2.9, h=1.1) for t, c in (
            ("set a target:\n“no worse than Moderate”", ACCENT), ("analyse the pier\nunder the design quake", BLUE_C),
            ("read the damage\nfrom the envelope", PURPLE_C), ("meets target?\nyes: done", GREEN_C))]
                       ).arrange(RIGHT, buff=0.35)
        chain.scale_to_fit_width(min(chain.width, 12.8))
        arr = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.05, color=MUTED) for i in range(3)])
        back = CurvedArrow(chain[3].get_bottom() + DOWN * 0.1, chain[1].get_bottom() + DOWN * 0.1, angle=-TAU / 6, color=RED_C)
        bl = Text("no: revise and repeat", font_size=20, color=RED_C).next_to(back, DOWN, buff=0.1)
        self.say("Part c. The damage method was then dropped into a performance based design loop. Pick a target, "
                 "like: no worse than moderate damage. Analyse the pier under the design earthquake. Read off the "
                 "damage from the envelope. Happy? Done. Not happy? Revise and go again.")
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in chain], lag_ratio=0.3), Create(arr))
        self.play(Create(back), FadeIn(bl))
        self.sync()
        self.clear_all()


# =============================================================================
class C6S03_SummaryRisk(LectureScene):
    def construct(self):
        self.section_title("6.1 (2)", "Summary: evaluating risk", "what Chapter 4 built")
        self.clear_all()
        self.set_corner("6.1 (2)  Risk")

        hd = self.headline("(a) The risk chain, in five steps")
        self.play(FadeIn(hd))
        names = [("(i) performance\nin damage\nstates", BLUE_C), ("(ii) the\nhazard\nfunction", RED_C),
                 ("(iii) fragility\nby Multiple\nStripe Analysis", PURPLE_C), ("(iv) the\nefficient\nintensity measure", ACCENT),
                 ("(v) the risk", GREEN_C)]
        boxes = VGroup(*[box_label(t, c, 22, w=2.4, h=1.6) for t, c in names]).arrange(RIGHT, buff=0.22).shift(UP * 0.4)
        arr = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.02, color=MUTED, max_tip_length_to_length_ratio=0.4)
                       for i in range(4)])
        self.say("Element two, risk. The summary lists a systematic chain of five steps. One: describe how the pier "
                 "performs, in terms of damage states. Two: get the hazard function, how often each level of shaking "
                 "turns up. Three: build the fragility curve, using multiple stripe analysis. Four: find the "
                 "efficient intensity measure. And five: the risk itself.")
        for b, a in zip(boxes, list(arr) + [None]):
            self.play(FadeIn(b, shift=RIGHT * 0.15), run_time=0.6)
            if a is not None:
                self.play(GrowArrow(a), run_time=0.3)
        self.sync()
        typo = Text("Printed numbering: (i), (ii), (iii), (iii), (iv), and (a), (b), (b). Five steps, two items: "
                    "we number them (i) to (v).", font_size=18, color=MUTED).to_edge(DOWN, buff=0.4)
        if typo.width > 12.6:
            typo.scale_to_fit_width(12.6)
        self.say("Little detective note. In the printed list, the number three appears twice, and so does the letter "
                 "b. It's clearly five steps, so I've numbered them one to five.")
        self.play(FadeIn(typo))
        self.sync()
        self.clear_all()

        # live risk integral
        hd = self.headline("Step (v), live: fragility × hazard, added up")
        self.play(FadeIn(hd))
        ax, lab = plot_axes((0, 3, 0.5), (0, 1, 0.2), 6.2, 3.6, "IM / IM2475", "probability", size=20)
        VGroup(ax, lab).shift(LEFT * 3.0 + DOWN * 0.3)
        th = ValueTracker(1.5)
        frag = always_redraw(lambda: ax.plot(lambda x: float(fragility(max(x, 1e-3), th.get_value(), 0.5)),
                                             x_range=[0.01, 3, 0.01], color=PURPLE_C, stroke_width=4))
        haz = ax.plot(lambda x: float(hazard_prob(max(x, 0.05), "VI")) if x > 0.05 else 1.0, x_range=[0.12, 3, 0.01],
                      color=RED_C, stroke_width=3)
        leg = VGroup(Text("fragility (median θ, β = 0.5)", font_size=18, color=PURPLE_C),
                     Text("zone VI hazard, 50 years", font_size=18, color=RED_C)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(ax, UP, buff=0.05).align_to(ax, RIGHT)
        rv = always_redraw(lambda: VGroup(
            Text(f"θ = {th.get_value():.2f} × IM2475", font_size=26, color=PURPLE_C),
            Text(f"risk = {100 * risk_integral(th.get_value(), 0.5, 'VI', n=800):.2f} % in 50 yr", font_size=30, color=ACCENT)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.6).shift(UP * 0.5))
        note = Text("illustrative fragility medians", font_size=18, color=MUTED).to_edge(DOWN, buff=0.35).shift(RIGHT * 3)
        self.say("Here's step five come alive. The red curve is the zone six hazard: the chance, in fifty years, of "
                 "shaking stronger than a given level. The purple curve is the fragility: the chance of collapse if "
                 "that shaking happens. Multiply one by the slope of the other, add it all up, and out pops the risk.")
        self.play(Create(ax), FadeIn(lab), Create(haz), FadeIn(leg))
        self.add(frag, rv)
        self.play(FadeIn(note))
        self.sync()
        self.say("Now watch what happens when I make the pier stronger, sliding the fragility to the right.")
        self.play(th.animate.set_value(2.5), run_time=3)
        self.say("The risk falls fast. And weaker?")
        self.play(th.animate.set_value(0.8), run_time=3)
        self.say("It shoots up. That one number is what the whole design chapter steers.")
        self.play(th.animate.set_value(1.5), run_time=2)
        self.sync()
        self.remove(frag, rv)
        self.clear_all()

        # 16 methods + efficient IM
        hd = self.headline("(b) 16 ways to scale a three-component earthquake")
        self.play(FadeIn(hd))
        grid = VGroup(*[box_label(m, ACCENT if m == "3Cb" else BLUE_C, 24, w=1.3, h=0.65, fill=0.3 if m == "3Cb" else 0.08)
                        for m in METHOD_ORDER]).arrange_in_grid(2, 8, buff=0.15).shift(UP * 0.6)
        key = VGroup(Text("1, 2, 3  = what to match: PGA, SA(T1), or SA over a range of periods", font_size=22),
                     Text("A, B, C  = how to combine the components: minimum, summation, average", font_size=22),
                     Text("a, b  = use x, y and z to find the factor, or only x and y", font_size=22)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(grid, DOWN, buff=0.5)
        self.say("Item b. Tri N R H A needs earthquake records scaled to a target, but a record has three components. "
                 "So the thesis proposed sixteen scaling methods, and raced them against each other with full "
                 "three dimensional analyses. Quick reminder of the names: the number says what you match, the "
                 "capital letter how you combine the components, and the little letter whether the vertical joins "
                 "in.")
        self.play(LaggedStart(*[FadeIn(g, scale=0.8) for g in grid], lag_ratio=0.05))
        self.play(FadeIn(key))
        self.sync()
        self.say("One of them is glowing already. Hold that thought, it's a conclusion.")
        self.play(Indicate(grid[METHOD_ORDER.index("3Cb")], color=ACCENT, scale_factor=1.3))
        self.sync()
        self.clear_all()

        hd = self.headline("(b, again) The efficient intensity measure")
        self.play(FadeIn(hd))
        sc = VGroup()
        for i, (lbl, beta, c) in enumerate((("a so-so IM: wide scatter", 0.7, RED_C), ("an efficient IM: tight", 0.28, GREEN_C))):
            ax2, _ = plot_axes((0, 2, 0.5), (0, 2, 0.5), 4.6, 3.2, "IM", "response", size=18, numbers=False)
            rng = np.random.default_rng(7 + i)
            xs = rng.uniform(0.15, 1.85, 40)
            dots = VGroup(*[Dot(ax2.c2p(x, min(1.95, x * np.exp(rng.normal(0, beta)))), radius=0.045, color=c) for x in xs])
            line = ax2.plot(lambda x: x, x_range=[0, 1.95], color=INK, stroke_width=2)
            t = Text(lbl, font_size=22, color=c).next_to(ax2, DOWN, buff=0.45)
            sc.add(VGroup(ax2, _, dots, line, t))
        sc.arrange(RIGHT, buff=1.0).shift(DOWN * 0.2)
        self.say("And the second b, the printed list has two of them, is the efficient intensity measure. "
                 "Intensity measure is just the number you use to say how strong an earthquake is. Efficient means: "
                 "if you know that number, you can predict the pier's response with little scatter. Less scatter, "
                 "fewer analyses, a sharper fragility curve. The answer depends on the pier's period, and that's "
                 "another conclusion coming up.")
        self.play(FadeIn(sc[0]))
        self.play(FadeIn(sc[1]))
        self.sync()
        self.clear_all()


# =============================================================================
class C6S04_SummaryDesign(LectureScene):
    def construct(self):
        self.section_title("6.1 (3)", "Summary: uniform-risk design", "what Chapter 5 built")
        self.clear_all()
        self.set_corner("6.1 (3)  Design")

        hd = self.headline("(a) Three knobs, one loop")
        self.play(FadeIn(hd))
        knobs = VGroup()
        for sym, name, c in (("P", "axial stress ratio", ORANGE_C), ("ρL", "longitudinal steel", BLUE_C),
                             ("ρT", "transverse steel", GREEN_C)):
            dial = Circle(radius=0.55, color=c, stroke_width=4)
            ptr = Line(dial.get_center(), dial.get_center() + UP * 0.45, color=c, stroke_width=5)
            s = MathTex(sym.replace("ρ", r"\rho_").replace("L", "L").replace("T", "T") if "ρ" in sym else "P",
                        font_size=36, color=c).next_to(dial, UP, buff=0.15)
            n = Text(name, font_size=20, color=INK).next_to(dial, DOWN, buff=0.2)
            knobs.add(VGroup(dial, ptr, s, n))
        knobs.arrange(RIGHT, buff=1.4).shift(UP * 1.3)
        band = VGroup(Text("Rco,T  ≤  Rco,pier  ≤  Rco,MA", font_size=30, color=ACCENT),
                      Text("turn the knobs until the risk", font_size=22, color=MUTED),
                      Text("lands inside the band", font_size=22, color=MUTED)
                      ).arrange(DOWN, buff=0.15).shift(DOWN * 0.55)
        self.say("Element three, the design. Three knobs. P, the axial stress ratio: how hard the deck's weight "
                 "squeezes the concrete. Rho L, the longitudinal steel. Rho T, the transverse steel, the ties. Turn "
                 "the knobs, re-check the risk, turn again, until it lands in the band. Above the target, below the "
                 "maximum acceptable.")
        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.2) for k in knobs], lag_ratio=0.25))
        self.play(*[Rotate(k[1], angle=-PI / 3 * (i + 1), about_point=k[0].get_center()) for i, k in enumerate(knobs)], run_time=1.5)
        self.play(FadeIn(band))
        self.sync()
        cost = Text("Each turn = dozens of three-component nonlinear analyses. Days of computing.", font_size=24, color=RED_C
                    ).to_edge(DOWN, buff=0.9)
        goal = Text("So: needs to be none, or minimal, iterations.", font_size=26, color=GREEN_C).next_to(cost, DOWN, buff=0.2)
        self.say("But there's a catch. Every turn of a knob means another full round of three component nonlinear "
                 "analyses. That's days of computer time. For this to be usable by a real engineer, the iterations "
                 "need to be none, or very few.")
        self.play(FadeIn(cost))
        self.play(FadeIn(goal))
        self.sync()
        self.clear_all()

        hd = self.headline("So the study learned how each knob moves the risk")
        self.play(FadeIn(hd))
        nums = VGroup(*[VGroup(Text(a, font_size=60, color=c, weight=BOLD), Text(b, font_size=22, color=MUTED)).arrange(DOWN, buff=0.15)
                        for a, b, c in (("64", "piers per zone\n(4 × 4 × 4 levels)", BLUE_C),
                                        ("5", "zones, II to VI", ORANGE_C),
                                        ("1,22,820", "nonlinear analyses\n(1.2 lakh)", ACCENT))]).arrange(RIGHT, buff=1.0).shift(UP * 0.4)
        self.say("So, a parametric study. Four levels of each knob makes sixty four piers. Do it in all five zones. "
                 "And that took one lakh, twenty two thousand, eight hundred and twenty nonlinear analyses. A "
                 "seriously big computer job.")
        self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in nums], lag_ratio=0.35))
        self.sync()
        sh = VGroup(box_label("analytical shortcut:\nsteepest descent on Eq 5.2", PURPLE_C, 22, w=5.2, h=1.1),
                    box_label("prescriptive shortcut:\nread ρT,min from a table", GREEN_C, 22, w=5.2, h=1.1)
                    ).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.7)
        self.say("Out of that came a smooth formula for risk, Equation five point two, and two shortcuts. The "
                 "analytical one: walk downhill on the risk surface by steepest descent, so each revision is a good "
                 "one. And the prescriptive one: just look up the minimum ties in a table, and often start inside "
                 "the band with no iterations at all.")
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sh], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        hd = self.headline("(b) and (c): check the code, then write the guide")
        self.play(FadeIn(hd))
        left = VGroup(Text("(b) IRC 112's minimum ties", font_size=26, color=ACCENT, weight=BOLD),
                      para("Compare the code's ρT,min (Eq 5.8) with what each zone and category really needs.",
                           size=26, width=5.6)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        right = VGroup(Text("(c) Indian design recommendations", font_size=26, color=GREEN_C, weight=BOLD),
                       para("Starting values of P, ρL and ρT for every zone and category: Tables 5.8 to 5.22.",
                            size=26, width=5.6)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        VGroup(left, right).arrange(RIGHT, buff=0.8, aligned_edge=UP).shift(UP * 0.5)
        self.say("Then two more items. Part b: hold the current Indian code's rule for minimum ties up against the "
                 "risk based answer. Is it enough? Part c: turn everything into recommendations for Indian bridges. "
                 "A ready to use starting point for every zone and category.")
        self.play(FadeIn(left, shift=RIGHT * 0.2))
        self.play(FadeIn(right, shift=LEFT * 0.2))
        self.sync()
        fence = Text("for single-curvature, flexure-governing, concentrically loaded single-column RC piers",
                     font_size=20, color=MUTED).to_edge(DOWN, buff=0.7)
        if fence.width > 12.6:
            fence.scale_to_fit_width(12.6)
        self.say("And notice, the recommendations carry that same long fence we unpacked earlier. Single curvature, "
                 "flexure governing, concentrically loaded, single column piers. That's the summary done. Now the "
                 "exciting part. What did all of this actually find?")
        self.play(FadeIn(fence))
        self.sync()
        self.recap(["Damage: six states, one envelope, three uses",
                    "Risk: five-step chain, 16 scaling methods, efficient IM",
                    "Design: three knobs, a band, two shortcuts, a code check, a guide"],
                   "Quick recap of the summary. Damage: six states, one envelope, three uses. Risk: a five step "
                   "chain, sixteen scaling methods, an efficient intensity measure. Design: three knobs, a band, two "
                   "shortcuts, a code check and a guide.")
