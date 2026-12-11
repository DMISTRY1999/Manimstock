"""Chapter 5, part A: the idea, the risk bounds, the three design knobs, the procedure, Eq 5.1
and the 15 piers designed by today's Indian codes.

C5S00  Opening: the Deierlein quote, the hook (15 code-designed piers: how many pass?), road map
C5S01  5.0 The two bounds: maximum acceptable risk Rco,MA and target risk Rco,T, by category
C5S02  5.0 The three design parameters P, rhoL, rhoT, computed live on the N-VI pier section
C5S03  5.1 The design procedure, Steps 1 to 8 (Fig 5.1), each step traced back to its chapter
C5S04  5.1 Step 7: Eq 5.1 with 5.1.1 and 5.1.2, evaluated live on an illustrative fragility
C5S05  5.1.1.1 The 15 study piers (Tables 5.1 to 5.3): every printed ratio recomputed from the bars

What is illustrative here: the fragility medians in C5S04 (0.8 to 2.5 times the 2,475-year
shaking, beta 0.5) only show how Eq 5.1 behaves; the thesis does not print the fitted curves of
its piers. Everything else is the thesis's own numbers or computed from them in common/design.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"
CAT_COL = {"Normal": BLUE_C, "Important": ORANGE_C, "Critical": RED_C}


def pier_section(B=2.2, n_side=23, legs=11, scale=1.0, color=CONCRETE):
    """Square pier cross-section: concrete, a hoop, bars round the edge, tie legs both ways."""
    s = B * scale
    sq = Square(side_length=s, stroke_color=color, fill_color=color, fill_opacity=0.25)
    c = 0.08 * scale * 2.2 / B * B / 2.2 * 1.0 + 0.1 * s / 2.2
    hoop = Square(side_length=s - 2 * c, stroke_color=GREEN_C, stroke_width=3)
    bars = VGroup()
    inner = s / 2 - c - 0.04
    for k in range(n_side):
        t = -inner + 2 * inner * k / (n_side - 1)
        for p in ([t, inner, 0], [t, -inner, 0], [inner, t, 0], [-inner, t, 0]):
            bars.add(Dot(p, radius=0.035 * scale + 0.01, color=ACCENT))
    ties = VGroup()
    for k in range(1, legs - 1):
        t = -inner + 2 * inner * k / (legs - 1)
        ties.add(Line([t, -inner, 0], [t, inner, 0], stroke_width=1.5, color=GREEN_C, stroke_opacity=0.6))
        ties.add(Line([-inner, t, 0], [inner, t, 0], stroke_width=1.5, color=GREEN_C, stroke_opacity=0.6))
    return VGroup(sq, ties, hoop, bars)


# =============================================================================
class C5S00_Opening(LectureScene):
    def construct(self):
        t1 = Text("Chapter 5", font_size=34, color=ACCENT)
        t2 = Text("Category-wise Uniform Risk-Based Design", font_size=50, weight=BOLD)
        if t2.width > 12.8:
            t2.scale_to_fit_width(12.8)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.3).shift(UP * 1.0)
        self.say("Welcome to Chapter Five, the big payoff! Four chapters of tools: a damage index, collapse states, "
                 "the best way to scale earthquakes, a fragility curve, a risk number. Now we finally use all of it "
                 "to do the thing engineers actually get paid for. To design a pier.")
        self.play(FadeIn(t1, shift=DOWN * 0.3), Write(t2))
        self.sync()
        self.play(grp.animate.scale(0.6).to_edge(UP, buff=0.4))
        q = para("“Risk-based design allows us to speak the language of stakeholders: not just forces and stresses, "
                 "but dollars, downtime, and lives.”", size=32, width=11.0)
        who = Text("Gregory G. Deierlein", font_size=26, color=ACCENT).next_to(q, DOWN, buff=0.4)
        VGroup(q, who).move_to(DOWN * 0.3)
        self.say("The chapter opens with a line from Gregory Deierlein, from Stanford. Risk-based design lets us speak "
                 "the language of stakeholders. Not just forces and stresses, but dollars, downtime, and lives. "
                 "Think about it. A minister, a bridge owner, a mayor. They don't care about kilonewtons. They care about: "
                 "what is the chance this bridge falls down?")
        self.play(FadeIn(q), run_time=2)
        self.play(FadeIn(who))
        self.sync()
        self.clear_all()

        hd = self.headline("A little experiment, before we start")
        self.play(FadeIn(hd))
        grid = VGroup()
        for i, c in enumerate(CATEGORIES):
            for j, z in enumerate(ZONES):
                b = RoundedRectangle(width=1.7, height=0.9, corner_radius=0.1, stroke_color=CAT_COL[c],
                                     fill_color=CAT_COL[c], fill_opacity=0.15)
                b.move_to([-3.0 + 1.95 * j, 0.9 - 1.15 * i, 0])
                grid.add(VGroup(b, Text("?", font_size=34, color=INK).move_to(b)))
        rl = VGroup(*[Text(c, font_size=24, color=CAT_COL[c]).move_to([-5.4, 0.9 - 1.15 * i, 0]) for i, c in enumerate(CATEGORIES)])
        cl = VGroup(*[Text(f"zone {z}", font_size=22, color=MUTED).move_to([-3.0 + 1.95 * j, 1.75, 0]) for j, z in enumerate(ZONES)])
        self.say("Here's the experiment. The thesis takes fifteen bridge piers. Three kinds of bridge: Normal, Important "
                 "and Critical. Five earthquake zones of India, from the calm zone two to the brand new, fiercest zone "
                 "six. Every single pier is designed exactly by the book, following today's Indian bridge codes.")
        self.play(FadeIn(rl), FadeIn(cl))
        self.play(LaggedStart(*[FadeIn(g, scale=0.8) for g in grid], lag_ratio=0.06))
        self.sync()
        guess = Text("How many of the 15 meet a sensible collapse-risk limit?", font_size=30, color=ACCENT).shift(DOWN * 2.6)
        self.say("Then it asks one simple question. How many of these fifteen, all perfectly legal designs, actually "
                 "meet a sensible limit on the chance of collapse? Take a guess. Twelve? Ten? Keep your number in "
                 "your head. The answer arrives in a few minutes, and it's a bit of a shock.")
        self.play(Write(guess))
        self.sync()
        self.clear_all()

        hd = self.headline("The road map of Chapter 5")
        self.play(FadeIn(hd))
        steps = [("5.0", "the goal: risk between a floor and a ceiling, for each bridge category", ACCENT),
                 ("5.1", "the design procedure, Steps 1 to 8, and the 15 code-designed piers", BLUE_C),
                 ("5.2", "64 more piers, 1,22,820 analyses: a formula for risk", GREEN_C),
                 ("5.2.1", "follow the slope: gradients, steepest descent, a revision factor", PURPLE_C),
                 ("5.2.2", "design charts and tables, so you rarely need a second try", ORANGE_C),
                 ("5.3, 5.4", "ready-to-use recommendations for India, and a check on IRC 112", RED_C)]
        rows = VGroup()
        for n, txt, c in steps:
            rows.add(VGroup(Text(n, font_size=24, color=c, weight=BOLD), Text(txt, font_size=24, color=INK)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.3)
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        self.say("Here's where we're going. First, the goal: keep the risk between a floor and a ceiling, set separately "
                 "for each category of bridge. Then the design procedure, eight steps, and those fifteen piers. Then "
                 "sixty-four more piers and one lakh, twenty-two thousand, eight hundred and twenty analyses, which give "
                 "us a formula for risk. Then some lovely calculus: follow the slope downhill to fix a design fast. Then "
                 "charts and tables, so most designs pass first time. And finally, recommendations for India, and an "
                 "honest look at what the current code gets right and wrong.")
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.7)
        self.sync()
        self.clear_all()
        self.objectives(
            ["Explain the risk band: a ceiling and a floor for each bridge category",
             "Name the three design knobs, P, rho L and rho T, and what each one controls",
             "Run the design loop, and see why each lap is expensive",
             "Use Eq 5.2 to estimate risk, and its gradient to choose a revision",
             "Use the design charts and tables to start close to uniform risk",
             "Judge today's IRC rule for ties, Eq 5.8, against risk"],
            "Here's what you'll be able to do by the end of this lecture. Six things, and the last few are the ones "
            "a practising engineer can use on Monday morning.")


# =============================================================================
class C5S01_RiskBounds(LectureScene):
    def construct(self):
        self.section_title("5.0", "A floor and a ceiling for risk", "why uniform risk needs two limits, not one")
        self.clear_all()
        self.set_corner("5.0  Overview")
        hd = self.headline("What the old way promises, and what it doesn't")
        self.play(FadeIn(hd))
        self.say("Remember the big idea from Chapter Two? Today's codes give you uniform hazard. Every Normal bridge is "
                 "designed for the shaking that comes back, on average, once in four hundred and seventy-five years. "
                 "Every Important bridge for nine hundred and seventy-five years. Every Critical bridge for two thousand, "
                 "four hundred and seventy-five years.")
        rows = VGroup()
        for k, c in enumerate(CATEGORIES):
            rp = DESIGN_RP[c]
            p50 = 100 * prob_in_years(rp)
            rows.add(VGroup(Text(c, font_size=28, color=CAT_COL[c], weight=BOLD),
                            Text(f"designed for the {rp:,}-year shaking", font_size=26),
                            Text(f"≈ {p50:.0f}% chance of being exceeded in 50 years", font_size=24, color=MUTED))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(UP * 0.6)
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
        self.sync()
        self.say("Using the Poisson model from Chapter Two, those return periods mean about a ten percent, five percent and "
                 "two percent chance that the design shaking is beaten within fifty years. But here's the catch. Same "
                 "hazard does not mean same risk. Two bridges designed for the same shaking can have completely "
                 "different chances of falling down, because one has more hidden strength, or a different shape of hazard "
                 "curve in its zone.")
        catch = Text("uniform hazard  ≠  uniform risk", font_size=40, color=ACCENT).shift(DOWN * 1.9)
        self.play(Write(catch))
        self.sync()
        self.clear_all()

        hd = self.headline("The new promise: keep the risk inside a band")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 3, 1], [0, 1.0, 0.25], 6.0, 4.3, "", "collapse risk in 50 years (%)", 20,
                             xticks=[(0.5 + k, c) for k, c in enumerate(CATEGORIES)],
                             yticks=[(v, f"{v:.2f}") for v in (0, 0.25, 0.5, 0.75, 1.0)])
        VGroup(ax, labs).shift(LEFT * 2.6 + DOWN * 0.05)
        self.play(Create(ax), FadeIn(labs))
        bands = VGroup()
        for k, c in enumerate(CATEGORIES):
            lo, hi = RCO_T[c], RCO_MA[c]
            r = Rectangle(width=ax.c2p(0.8, 0)[0] - ax.c2p(0.2, 0)[0], height=ax.c2p(0, hi)[1] - ax.c2p(0, lo)[1],
                          stroke_color=CAT_COL[c], fill_color=CAT_COL[c], fill_opacity=0.35)
            r.move_to([ax.c2p(0.5 + k, 0)[0], (ax.c2p(0, hi)[1] + ax.c2p(0, lo)[1]) / 2, 0])
            t1 = Text(f"{lo:.2f} to {hi:.2f} %", font_size=18, color=INK).next_to(r, UP, buff=0.08)
            bands.add(VGroup(r, t1))
        side = VGroup(
            MathTex(r"R_{co,T}\ \le\ R_{co,pier}\ \le\ R_{co,MA}", font_size=40, color=ACCENT),
            Text("ceiling Rco,MA: maximum acceptable risk", font_size=22),
            Text("floor Rco,T: target risk = 50% of the ceiling", font_size=22),
            Text("ceilings = medians of the code limits", font_size=22, color=MUTED),
            Text("collected in Section 2.3", font_size=22, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.4).shift(UP * 0.4)
        self.say("So Chapter Five makes a different promise. For each category of bridge, there's a ceiling: the maximum "
                 "acceptable collapse risk, R c o, M A. And there's a floor: the target risk, R c o, T. Your pier's risk "
                 "must land between the two.")
        self.play(Write(side[0]))
        self.sync()
        self.say("For Normal bridges the ceiling is zero point seven five percent in fifty years. For Important bridges, "
                 "zero point two eight. For Critical bridges, just zero point zero eight percent. Where do these numbers "
                 "come from? They're the medians of all the acceptable limits that different codes around the world "
                 "suggest, the ones we collected in Section Two point three. And the floor is simply half the ceiling.")
        for b in bands:
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s) for s in side[1:]], lag_ratio=0.3))
        self.sync()
        note = para("Footnote 2 of the thesis: today's codes define the categories but give no values for either "
                    "limit, so these medians are a demonstration, not a ruling.", size=20, color=MUTED, width=12.4)
        note.to_edge(DOWN, buff=0.35)
        self.say("And a fair warning from the thesis's own footnote. Today's codes define the bridge categories, but they "
                 "give no numbers for these limits at all, because they don't do risk-based design yet. So the author "
                 "is clear: the point here is not to settle what the right limit is. That's a job for future codes, "
                 "perhaps by studying bridges that collapsed or survived in past earthquakes. The point is a method that "
                 "delivers whatever limit you choose, uniformly.")
        self.play(FadeIn(note))
        self.sync()

        self.why("Why a floor? Isn't lower risk always better?",
                 ["a pier far below the floor is over-designed: extra steel and concrete nobody needed",
                  "uniform risk means every bridge of a class is about equally safe, not some far safer at random",
                  "and the floor gives the designer a margin to aim for, not just a wall to stay under"],
                 a_say="Lower risk sounds lovely, but it costs money. A pier far below the floor is over-designed: steel "
                       "and concrete that nobody needed, money that could have strengthened a weaker bridge somewhere "
                       "else. Uniform risk means every bridge in a class is about equally safe, not some of them far "
                       "safer by accident. And the floor gives the designer a comfortable target zone to aim at.")
        self.clear_all()

        hd = self.headline("Scope: which piers does this chapter cover?")
        self.play(FadeIn(hd))
        sc = VGroup(
            box_label("single column\nsingle curvature", BLUE_C, 26, w=3.9, h=1.6),
            box_label("flexure\ngoverns", GREEN_C, 26, w=3.9, h=1.6),
            box_label("concentric load\nsquare solid section", ORANGE_C, 26, w=3.9, h=1.6),
        ).arrange(RIGHT, buff=0.3).shift(UP * 0.2)
        self.say("One more thing before we dive in: the scope. The chapter handles single-column piers bending in single "
                 "curvature, like a flagpole, where bending, not shear, governs. The deck sits right on the centre, "
                 "and the section is a solid square. That covers a huge number of real highway bridges, and it keeps "
                 "the story clean.")
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sc], lag_ratio=0.3))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S02_DesignKnobs(LectureScene):
    def construct(self):
        self.section_title("5.0", "Three knobs on every pier", "axial stress ratio, longitudinal steel, transverse steel")
        self.clear_all()
        self.set_corner("5.0  Design parameters")
        hd = self.headline("The N-VI pier: a Normal bridge in zone VI (Table 5.1)")
        self.play(FadeIn(hd))
        p = PIERS[("Normal", "VI")]
        sec = pier_section(2.2, 23, 11, scale=1.75).shift(LEFT * 3.8 + DOWN * 0.4)
        dim = VGroup(
            DoubleArrow(sec[0].get_corner(DL) + DOWN * 0.3, sec[0].get_corner(DR) + DOWN * 0.3, buff=0, color=MUTED, stroke_width=2, tip_length=0.15),
            Text("B = 2,200 mm", font_size=20, color=MUTED).next_to(sec[0], DOWN, buff=0.45))
        self.say("Meet our hero for the chapter: the N-V-I pier, a Normal bridge in earthquake zone six. Square, two "
                 "point two metres wide. Ten metres tall. It carries a twenty metre box-girder deck with three lanes "
                 "of traffic. Its seismic weight is seven thousand, six hundred and ninety-four kilonewtons.")
        self.play(FadeIn(sec[0]), FadeIn(dim))
        facts = VGroup(
            Text("fck = 35 MPa, fy = 500 MPa", font_size=22, color=MUTED),
            Text("H = 10 m, W = 7,694 kN", font_size=22, color=MUTED),
            Text(f"bars: {p['n']} Y{p['dia']}", font_size=22, color=ACCENT),
            Text(f"ties: {p['legs']} legs each way, Y12 @ 125 mm", font_size=22, color=GREEN_C),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.6).shift(UP * 1.6)
        self.play(FadeIn(facts[:2]))
        self.sync()
        self.say("Inside, eighty-eight bars of thirty-two millimetres run up the pier, and ties with eleven legs each "
                 "way hold everything together, every hundred and twenty-five millimetres. Chapter Five says all of "
                 "this boils down to just three numbers. Three knobs a designer can turn.")
        self.play(LaggedStart(Create(sec[2]), FadeIn(sec[3]), Create(sec[1]), lag_ratio=0.3), FadeIn(facts[2:]))
        self.sync()

        # knob 1
        k1 = VGroup(MathTex(r"P=\frac{W}{f_{ck}A_g}", font_size=40, color=BLUE_C),
                    MathTex(r"=\frac{7{,}694\ \text{kN}}{35\ \text{MPa}\times 2.2^2\ \text{m}^2}", font_size=32),
                    MathTex(rf"={axial_ratio(p['W'], p['B']):.4f}\ \approx\ {p['P']:.2f}", font_size=36, color=BLUE_C)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        k1.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.6)
        self.say("Knob one: the axial stress ratio, P. The weight it carries, divided by the concrete strength times the "
                 "area. Seven thousand six hundred and ninety-four kilonewtons, over thirty-five megapascals times two "
                 "point two squared. That's about zero point zero four five, which the thesis rounds to zero point zero "
                 "five. It tells you how hard the column is being squeezed, compared with what it could take. A fat, "
                 "stocky pier has a small P. A slim pier carrying the same deck has a big P.")
        self.play(Write(k1[0]))
        self.play(FadeIn(k1[1]))
        self.play(Write(k1[2]))
        self.sync()
        self.play(FadeOut(k1))

        k2 = VGroup(MathTex(r"\rho_L=\frac{n_L A_L}{A_g}", font_size=40, color=ACCENT),
                    MathTex(r"=\frac{88\times \pi\,32^2/4}{2200^2}", font_size=32),
                    MathTex(rf"={rho_l(p['n'], p['dia'], p['B']):.2f}\%\ \approx\ {p['rhoL']}\%", font_size=36, color=ACCENT)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        k2.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.6)
        self.say("Knob two: the longitudinal reinforcement ratio, rho L. All the vertical steel, divided by the gross area. "
                 "Eighty-eight bars, each pi times thirty-two squared over four, divided by two thousand two hundred "
                 "squared. One point four six percent, printed as one point five. These are the bars that stretch and "
                 "squash as the pier sways. They give it its bending strength.")
        self.play(Indicate(sec[3], color=ACCENT), Write(k2[0]))
        self.play(FadeIn(k2[1]))
        self.play(Write(k2[2]))
        self.sync()
        self.play(FadeOut(k2))

        k3 = VGroup(MathTex(r"\rho_T=\frac{n_s A_T}{B_c S_v}", font_size=40, color=GREEN_C),
                    MathTex(r"=\frac{11\times 113\ \text{mm}^2}{2200\times 125}", font_size=32),
                    MathTex(rf"={rho_t(p['legs'], p['B']):.2f}\%", font_size=36, color=GREEN_C)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        k3.to_edge(RIGHT, buff=0.5).shift(DOWN * 0.6)
        self.say("Knob three: the transverse reinforcement ratio, rho T. The area of the tie legs crossing the section, "
                 "over the width times the spacing. Eleven legs of twelve millimetre bar, a hundred and thirteen square "
                 "millimetres each, over two thousand two hundred times a hundred and twenty-five. Zero point four five "
                 "percent, exactly as printed. These ties squeeze the core concrete, so it can crush gracefully, and "
                 "they stop the vertical bars from buckling outwards.")
        self.play(Indicate(sec[1], color=GREEN_C), Write(k3[0]))
        self.play(FadeIn(k3[1]))
        self.play(Write(k3[2]))
        self.sync()
        tiny = para("Detective note: the printed ρT values of Tables 5.1 to 5.3 all come out when the full width B is used "
                    "for Bc, not the slightly smaller core width.", size=20, color=MUTED, width=6.4)
        tiny.to_edge(RIGHT, buff=0.4).to_edge(DOWN, buff=0.45)
        self.say("A tiny detective note for you. I checked all fifteen piers. The printed transverse ratios come out "
                 "exactly when you use the full width of the pier, not the slightly smaller core width inside the cover. "
                 "It's a small difference, about five percent, but now you know how the numbers were made.")
        self.play(FadeIn(tiny))
        self.sync()
        self.clear_all()

        self.why("Why these three knobs, and not, say, the concrete grade?",
                 ["they are what a designer actually chooses after the bridge layout is fixed",
                  "P sets how close the column is to crushing before any earthquake arrives",
                  "ρL decides whether the bars yield, buckle or snap; ρT decides how well the core is confined",
                  "and Chapter 3's damage states (yield, spalling, buckling, crushing, fracture) all depend on them"],
                 a_say="Because they're what a designer actually chooses, once the span, the height and the materials "
                       "are fixed. P sets how close the column is to crushing before the earthquake even starts. Rho L "
                       "decides whether the bars yield, buckle or snap. Rho T decides how well the core is confined. And "
                       "every damage state from Chapter Three, yielding, spalling, buckling, crushing, fracture, depends "
                       "on exactly these three.")
        self.clear_all()


# =============================================================================
class C5S03_Procedure(LectureScene):
    def construct(self):
        self.section_title("5.1", "The design procedure", "eight steps, and where each one comes from (Figure 5.1)")
        self.clear_all()
        self.set_corner("5.1  Design procedure")
        hd = self.headline("Figure 5.1, built one step at a time")
        self.play(FadeIn(hd))
        steps = [
            ("1", "earthquake zone and its hazard curve", "Ch 4, Eq 4.2", PURPLE_C),
            ("2", "bridge category: Rco,MA and Rco,T", "Section 5.0", ACCENT),
            ("3", "design by today's codes, note P, ρL, ρT", "Annexure A", BLUE_C),
            ("4", "pick far-fault and near-fault records", "Ch 4, 4.2.2", BLUE_C),
            ("5", "collapse envelope from Uni-NSA", "Ch 3, 3.3", GREEN_C),
            ("6", "scale (3Cb), Tri-NRHA, MSA + MLE, efficient Teff", "Ch 4, Steps i to vii", GREEN_C),
            ("7", "collapse risk Rco,pier (Eq 5.1)", "Ch 4, Eq 4.1", RED_C),
            ("8", "inside the band? if not, revise P, ρL or ρT", "this chapter", ORANGE_C),
        ]
        boxes = VGroup()
        for n, txt, src, col in steps:
            b = RoundedRectangle(width=7.4, height=0.62, corner_radius=0.1, stroke_color=col, fill_color=col, fill_opacity=0.12)
            t = Text(f"#{n}  {txt}", font_size=23, color=INK)
            if t.width > 7.1:
                t.scale_to_fit_width(7.1)
            s = Text(src, font_size=19, color=col)
            boxes.add(VGroup(b, t.move_to(b), s.next_to(b, RIGHT, buff=0.2)))
        boxes.arrange(DOWN, buff=0.14).shift(LEFT * 0.9 + DOWN * 0.35)
        arrows = VGroup(*[Arrow(boxes[k][0].get_bottom(), boxes[k + 1][0].get_top(), buff=0.02, stroke_width=2,
                                max_tip_length_to_length_ratio=0.5, color=MUTED) for k in range(7)])
        says = [
            "Step one. Find the earthquake zone, and its hazard curve, exactly like Equation four point two: how often "
            "each level of shaking comes. If a site-specific curve exists, even better.",
            "Step two. Find the bridge category, Normal, Important or Critical, and with it the ceiling and the floor "
            "for risk.",
            "Step three. Design the pier the ordinary way, with today's codes, the whole bridge analysed and the pier "
            "detailed. Write down the three knobs: P, rho L, rho T.",
            "Step four. Choose a suite of real ground motions, both far-fault and near-fault, from many sources, paths "
            "and sites. Just like Chapter Four.",
            "Step five. Push the pier over slowly in a computer, one direction at a time. That's uni-directional "
            "nonlinear static analysis from Chapter Three, and it gives the damage envelope for collapse.",
            "Step six is the heavy one. Scale the records with the winning method, three C b. Run tri-directional "
            "nonlinear time history analyses. Fit the fragility with multiple stripes and maximum likelihood, and hunt "
            "for the efficient period T eff. All seven sub-steps from Chapter Four.",
            "Step seven. Combine the fragility with the hazard: that's the collapse risk of the pier.",
            "And step eight, the new bit. Is the risk between the floor and the ceiling? Yes? Done, stop, go home. No? "
            "Revise one of the three knobs, and go round the loop again, steps four to eight.",
        ]
        for k, (bx, sy) in enumerate(zip(boxes, says)):
            self.say(sy)
            anims = [FadeIn(bx, shift=RIGHT * 0.2)]
            if k > 0:
                anims.append(GrowArrow(arrows[k - 1]))
            self.play(*anims, run_time=0.8)
            self.sync()
        loop = CurvedArrow(boxes[7][0].get_left() + LEFT * 0.05, boxes[3][0].get_left() + LEFT * 0.05,
                           angle=-1.6, color=ORANGE_C, stroke_width=3)
        lt = Text("NO: revise and repeat", font_size=18, color=ORANGE_C).next_to(loop, LEFT, buff=0.1)
        self.play(Create(loop), FadeIn(lt))
        self.wait(0.5)
        self.clear_all()

        hd = self.headline("Inside Step 6 (the same seven sub-steps as Section 4.3.1.1)")
        self.play(FadeIn(hd))
        sub = [("i", "PGA levels and target spectra from the code"), ("ii", "scale the records: method 3Cb"),
               ("iii", "Tri-NRHA; enough records? (Eq 4.24)"), ("iv", "start at Tm = 0; geometric-mean SA at each Tm"),
               ("v", "fit θ and βRTR by maximum likelihood"), ("vi", "next Tm, until the cut-off Tco"),
               ("vii", "Teff = the Tm with the smallest β: the fragility")]
        rows = VGroup(*[VGroup(Text(f"({a})", font_size=24, color=GREEN_C), Text(b, font_size=24)).arrange(RIGHT, buff=0.3) for a, b in sub])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.3)
        self.say("Let's zoom into step six for a moment, because that's where Chapter Four lives. Get the shaking levels "
                 "and target spectra. Scale the forty records with three C b. Run the three-direction analyses, and "
                 "check twenty records are enough. Then, starting from a period of zero, compute the geometric mean "
                 "spectral acceleration, fit a fragility curve, step up the period, and repeat until the cut-off. The "
                 "period with the smallest scatter, beta, wins. That's T eff, and its fragility goes into step seven.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.25), run_time=4)
        self.sync()
        self.why("Why make the procedure a loop at all?",
                 ["risk is the output of a long chain: you cannot pick it directly like a force",
                  "so you guess a design, measure its risk, and adjust",
                  "every lap costs hundreds of nonlinear analyses, which is why Section 5.2 works so hard to cut laps"],
                 a_say="Because risk is the output of a long chain of calculations. You can't just choose it, like you "
                       "choose a design force. So you guess a design, measure its risk, adjust, and measure again. And "
                       "here's the sting: each lap costs hundreds of nonlinear analyses. That's why the second half of "
                       "this chapter is all about cutting the number of laps down to none, or one.")
        self.clear_all()


# =============================================================================
class C5S04_RiskEquation(LectureScene):
    def construct(self):
        self.section_title("5.1", "Step 7: the risk of one pier", "Equation 5.1, a fragility times a hazard slope")
        self.clear_all()
        self.set_corner("5.1  Eq 5.1")
        hd = self.headline("Equation 5.1")
        self.play(FadeIn(hd))
        e1 = MathTex(r"R_{co,pier}=P\left(DS\ge ds_{co};\,z_i\right)"
                     r"=\int_0^\infty F_{ds_{co}\mid SA_{av}(T_{eff})}(im)\,"
                     r"\left|\frac{d\lambda_{Std}\left(SA_{av}(T_{eff})>im;\,z_i\right)}{d(im)}\right|\,d(im)",
                     font_size=34).shift(UP * 1.6)
        if e1.width > 13:
            e1.scale_to_fit_width(13)
        e2 = MathTex(r"F(im)=\Phi\!\left(\frac{\ln(im/\theta)}{\beta_{RTR}}\right)", font_size=36, color=BLUE_C)
        e3 = MathTex(r"\lambda_{Std}(im;z_i)=1-\exp\!\left[-\frac{T_D}{2475}\left(\frac{im}{im_{2475,i}}\right)^{-1/k}\right]",
                     font_size=34, color=PURPLE_C)
        tags = VGroup(Text("(5.1.1) fragility", font_size=20, color=BLUE_C), Text("(5.1.2) hazard", font_size=20, color=PURPLE_C))
        VGroup(e2, e3).arrange(DOWN, buff=0.5).shift(DOWN * 0.6)
        tags[0].next_to(e2, RIGHT, buff=0.4)
        tags[1].next_to(e3, DOWN, buff=0.2)
        self.say("Here it is: Equation five point one. Don't panic, it's an old friend from Chapter Four wearing a new "
                 "jacket. The risk of the pier is the probability that its damage state reaches collapse, in zone i. "
                 "And we get it by an integral over every possible level of shaking, im.")
        self.play(Write(e1), run_time=2.5)
        self.sync()
        self.say("Inside the integral, two pieces. The first is the fragility: the chance of collapse if the shaking, "
                 "measured as the average spectral acceleration at the efficient period, equals im. It's a lognormal "
                 "curve with a median theta and a spread beta, exactly what step six fitted.")
        self.play(Write(e2), FadeIn(tags[0]))
        self.sync()
        self.say("The second is the hazard: the chance that the shaking beats im within the design life, T D, fifty "
                 "years. It's the same shape as Equation four point two, with the zone's two-thousand-four-hundred-"
                 "seventy-five-year shaking as the yardstick, and an exponent k that sets how quickly big earthquakes "
                 "get rarer. And we take the slope of the hazard, because we want the chance that the shaking lands in "
                 "each little slice, d im.")
        self.play(Write(e3), FadeIn(tags[1]))
        self.sync()
        self.clear_all()

        hd = self.headline("Let's feel it: the same pier, made stronger and stronger")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 4, 1], [0, 1, 0.25], 6.6, 3.8, "shaking im / im 2475", "probability", 20)
        VGroup(ax, labs).shift(LEFT * 2.7 + DOWN * 0.5)
        self.play(Create(ax), FadeIn(labs))
        xs = np.linspace(0.02, 4, 300)
        lam = hazard_prob(xs, "VI", 50.0)
        dens = -np.gradient(lam, xs)
        dens_s = dens / dens.max()
        hz = curve(ax, xs, dens_s, PURPLE_C, 4)
        hl = Text("hazard slope (zone VI), scaled", font_size=18, color=PURPLE_C).next_to(ax.c2p(0.55, 0.9), RIGHT, buff=0.15)
        self.say("Let's play with it. The purple curve is the slope of the zone six hazard, how likely each level of "
                 "shaking is, scaled to fit. Most of the time, the shaking is small. Strong shaking is rare.")
        self.play(Create(hz), FadeIn(hl))
        self.sync()
        th = ValueTracker(0.8)
        beta = 0.5

        def frag():
            return curve(ax, xs, fragility(xs, th.get_value(), beta), BLUE_C, 4)
        fc = always_redraw(frag)

        def prod():
            y = fragility(xs, th.get_value(), beta) * dens_s
            pts = [ax.c2p(x, v) for x, v in zip(xs, y)]
            return Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), stroke_width=0, fill_color=RED_C, fill_opacity=0.45)
        area = always_redraw(prod)

        def readout():
            r = 100 * risk_integral(th.get_value(), beta, "VI")
            return VGroup(Text(f"median θ = {th.get_value():.2f} × im2475", font_size=24, color=BLUE_C),
                          Text(f"Rco,pier = {r:.2f} % in 50 years", font_size=28, color=RED_C, weight=BOLD)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.5).shift(UP * 0.8)
        ro = always_redraw(readout)
        self.say("Now the blue curve: a fragility for an imaginary pier. Its median is zero point eight times the "
                 "two-thousand-four-hundred-seventy-five-year shaking, and its beta is zero point five. Multiply the two "
                 "curves, point by point, and the red area under the product is the risk. Fourteen percent in fifty "
                 "years. Terrible!")
        self.play(Create(fc))
        self.play(FadeIn(area), FadeIn(ro))
        self.sync()
        self.say("Now watch what happens when we make the pier stronger, so its median slides to the right. The "
                 "fragility moves away from the busy part of the hazard. The red overlap shrinks, and the risk falls "
                 "fast. At one point eight times the yardstick, it's about one point two percent. At two and a half "
                 "times, about zero point three six. That's the whole game of this chapter: slide the fragility just "
                 "far enough to land in the band, and no further.")
        self.play(th.animate.set_value(1.8), run_time=4)
        self.play(th.animate.set_value(2.5), run_time=3)
        self.sync()
        note = Text("illustrative fragility: the thesis does not print the fitted curves of its piers", font_size=18,
                    color=MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note))
        self.wait(1)
        self.clear_all()

        hd = self.headline("The zone matters too: steep or flat hazard curves")
        self.play(FadeIn(hd))
        rows = VGroup(Text("zone", font_size=24, color=MUTED), Text("k", font_size=24, color=MUTED),
                      Text("θ = 1.2", font_size=24, color=MUTED), Text("θ = 2.5", font_size=24, color=MUTED))
        tab = [rows]
        for z in ("III", "VI"):
            tab.append(VGroup(Text(z, font_size=26), Text(f"{ZONE_K[z]}", font_size=26),
                              Text(f"{100 * risk_integral(1.2, 0.5, z):.2f} %", font_size=26, color=RED_C),
                              Text(f"{100 * risk_integral(2.5, 0.5, z):.2f} %", font_size=26, color=GREEN_C)))
        grid = VGroup(*tab)
        for i, r in enumerate(grid):
            for j, c in enumerate(r):
                c.move_to([-3.6 + 2.4 * j, 1.2 - 0.8 * i, 0])
        self.say("One more twist. The exponent k changes from zone to zone. Zones two and three have k of zero point four "
                 "two. Zones four to six have zero point two six. Put the same imaginary pier in each, measured against "
                 "each zone's own yardstick. For a weakish pier, zone six's steeper curve is worse: four and a half "
                 "percent against two and a half. But for a strong pier the order flips! Zero point three six against "
                 "zero point four six. The shape of the hazard curve changes which earthquakes matter most. This is "
                 "exactly why the same code rule can't give the same risk everywhere.")
        self.play(LaggedStart(*[FadeIn(r) for r in grid], lag_ratio=0.3))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S05_FifteenPiers(LectureScene):
    def construct(self):
        self.section_title("5.1.1", "Fifteen piers, designed by the book", "Tables 5.1 to 5.3, every ratio checked")
        self.clear_all()
        self.set_corner("5.1.1.1  Study piers")
        hd = self.headline("The common recipe")
        self.play(FadeIn(hd))
        rec = VGroup(
            Text("codes: IRC 6, IRC 112, IRC SP 114, draft IS 1893 (Part 1)", font_size=24),
            Text("concrete 35 MPa, steel 500 MPa", font_size=24),
            Text("H = 10 m (clear height 9 m), square sections", font_size=24),
            Text("20 m simply-supported box girders, 3 lanes on a 12 m carriageway", font_size=24),
            Text("Normal: 475 years, Important: 975 years, Critical: 2,475 years", font_size=24, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.2)
        self.say("Now our fifteen piers. Same recipe for all of them. Designed with the Indian Roads Congress codes I R C "
                 "six, one twelve and special publication one fourteen, plus the draft of I S eighteen ninety-three. "
                 "Concrete grade thirty-five, steel five hundred. Ten metres tall. Twenty metre box-girder spans with "
                 "three lanes of traffic. The only differences: Normal bridges are designed for the four-hundred-seventy-"
                 "five-year shaking, Important for nine seventy-five, and Critical for two thousand four seventy-five.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rec], lag_ratio=0.3), run_time=3)
        self.sync()
        self.clear_all()

        hd = self.headline("Tables 5.1 to 5.3: what the codes produced")
        self.play(FadeIn(hd))
        x0 = [-4.2, -1.9, 0.0, 1.9, 3.8, 5.7]
        head = VGroup(Text("", font_size=20), *[Text(f"zone {z}", font_size=22, color=MUTED) for z in ZONES])
        for j, h in enumerate(head):
            h.move_to([x0[j], 2.5, 0])
        rows = VGroup(head)
        lab = ["B (mm)", "P = W/fckAg", "ρT (%)"]
        vals = [[f"{_b:,}" for _b in (PIERS[('Normal', z)]['B'] for z in ZONES)],
                [f"{PIERS[('Normal', z)]['P']:.2f}" for z in ZONES],
                [f"{PIERS[('Normal', z)]['rhoT']:.2f}" for z in ZONES]]
        for i, (l, v) in enumerate(zip(lab, vals)):
            r = VGroup(Text(l, font_size=22, color=MUTED).move_to([x0[0], 1.85 - 0.55 * i, 0]))
            for j, s in enumerate(v):
                r.add(Text(s, font_size=24).move_to([x0[j + 1], 1.85 - 0.55 * i, 0]))
            rows.add(r)
        self.say("Here's what the codes produced. Read the widths first. Zones two and three: one point six metres. "
                 "Zone four: one point seven. Zone five: one point nine. Zone six: two point two. And these widths are "
                 "the same for all three categories. So is the axial stress ratio, from zero point zero eight down to zero "
                 "point zero five, and the ties, zero point five one down to zero point four five percent.")
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3))
        self.sync()
        rl = VGroup()
        for i, c in enumerate(CATEGORIES):
            r = VGroup(Text(f"ρL {c}", font_size=22, color=CAT_COL[c]).move_to([x0[0], 0.0 - 0.55 * i, 0]))
            for j, z in enumerate(ZONES):
                pz = PIERS[(c, z)]
                r.add(VGroup(Text(f"{pz['rhoL']}%", font_size=24, color=CAT_COL[c]),
                             Text(f"{pz['n']} Y{pz['dia']}", font_size=16, color=MUTED)).arrange(DOWN, buff=0.04)
                      .move_to([x0[j + 1], 0.0 - 0.55 * i, 0]))
            rl.add(r)
        self.say("What changes between categories is only the vertical steel, rho L. In zones two and three, all three "
                 "categories get exactly the same: seventy-four bars of twenty-five millimetres, one point four percent. "
                 "Then, as the zone gets fiercer, Critical bridges get much more steel: one point eight, two point three, "
                 "two point five percent.")
        self.play(LaggedStart(*[FadeIn(r) for r in rl], lag_ratio=0.3))
        self.sync()
        self.why("Why are zones II and III identical for every category?",
                 ["in calm zones the earthquake force is small",
                  "gravity (dead load + traffic) governs the design, not the earthquake",
                  "so the code's minimums decide everything, whatever the category"],
                 a_say="Because in the calm zones, the earthquake is not what governs the design. Gravity is. The dead "
                       "load and the traffic decide the size, and the code's minimum steel decides the bars. The "
                       "earthquake force is so small that the category never gets a say. Hold on to that, it matters "
                       "for the risk results.")
        self.clear_all()

        hd = self.headline("I checked every printed ratio from the bar counts")
        self.play(FadeIn(hd))
        chk = VGroup()
        for c in CATEGORIES:
            for z in ZONES:
                pz = PIERS[(c, z)]
                rl_ = rho_l(pz['n'], pz['dia'], pz['B'])
                ok = abs(round(rl_, 1) - pz['rhoL']) < 0.051
                chk.add(VGroup(Text(f"{c[0]}-{z}", font_size=20, color=CAT_COL[c]),
                               Text(f"{rl_:.2f}%", font_size=20), Text("✓" if ok else "✗", font_size=22, color=GREEN_C if ok else RED_C)
                               ).arrange(RIGHT, buff=0.2))
        chk.arrange_in_grid(rows=5, cols=3, buff=(1.1, 0.35), flow_order="dr").shift(DOWN * 0.2)
        self.say("And because I'm nosy, I recomputed every longitudinal ratio straight from the bar counts: number of bars "
                 "times bar area, over width squared. All fifteen match the printed values after rounding. The axial "
                 "ratios match too. So we can trust these tables. Now, the moment you've been waiting for. What are "
                 "their risks?")
        self.play(LaggedStart(*[FadeIn(c_) for c_ in chk], lag_ratio=0.06), run_time=3)
        self.sync()
        self.clear_all()
