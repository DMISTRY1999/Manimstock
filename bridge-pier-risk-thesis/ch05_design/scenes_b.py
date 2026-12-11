"""Chapter 5, part B: the verdict on today's code, the worked example, the parametric study,
the empirical risk surface and its gradient.

C5S06  5.1.1.2 Table 5.4: the 15 risks against each category's band (verdicts computed live),
       the trend, and the zone V Important anomaly (the buckling / crushing / fracture race)
C5S07  5.1.1.2 The N-VI pier: Steps 2 and 8 by hand, three revisions, and why a strategy is needed
C5S08  5.2 The parametric study: Table 5.5, 64 piers, 1,22,820 analyses, the risk surfaces (Figs 5.2, 5.3)
C5S09  5.2.1 Eq 5.2, the empirical model, Table 5.6, R squared and the outliers
C5S10  5.2.1 Normalisation and the gradient field (Eq 5.3, Fig 5.4), average sensitivities (Eqs 5.4, 5.5)

The 3D surfaces are drawn from the fitted model (Eq 5.2, as in Fig 5.3), not from the thesis's
analysis points (Fig 5.2), which are only printed as pictures.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402
from ch05_design.viz import risk_map, level_curve, color_bar, wire3d, risk_color  # noqa: E402

ORANGE_C = "#ff9f43"
CAT_COL = {"Normal": BLUE_C, "Important": ORANGE_C, "Critical": RED_C}
VERD = {"high": (RED_C, "above ceiling"), "low": (BLUE_C, "below floor"), "ok": (GREEN_C, "in the band")}


def design_plane(w=6.4, h=4.4, size=18, norm=False):
    """Axes for the (rhoL, rhoT) design plane; norm=True labels rhoT in normalised units."""
    if norm:
        return plot_axes([1, 4, 1], [1, 6, 1], w, h, "ρL N  (= ρL / 1.0)", "ρT N  (= ρT / 0.2)", size)
    return plot_axes([1, 4, 0.5], [0.2, 1.2, 0.2], w, h, "ρL (%)", "ρT (%)", size)


# =============================================================================
class C5S06_Verdict(LectureScene):
    def construct(self):
        self.section_title("5.1.1.2", "The verdict on today's code", "Table 5.4: collapse risk of the 15 piers in 50 years")
        self.clear_all()
        self.set_corner("5.1.1.2  Results")
        hd = self.headline("Table 5.4  Rco,pier in 50 years (%)")
        self.play(FadeIn(hd))
        cells = {}
        grid = VGroup()
        for i, c in enumerate(CATEGORIES):
            grid.add(Text(c, font_size=24, color=CAT_COL[c]).move_to([-5.3, 1.2 - 1.05 * i, 0]))
            for j, z in enumerate(ZONES):
                b = RoundedRectangle(width=1.75, height=0.85, corner_radius=0.1, stroke_color=MUTED, fill_opacity=0)
                b.move_to([-3.0 + 1.95 * j, 1.2 - 1.05 * i, 0])
                t = Text(f"{TABLE_54[c][z]:.2f}", font_size=28).move_to(b)
                cells[(c, z)] = VGroup(b, t)
                grid.add(cells[(c, z)])
        for j, z in enumerate(ZONES):
            grid.add(Text(f"zone {z}", font_size=22, color=MUTED).move_to([-3.0 + 1.95 * j, 2.05, 0]))
        self.say("Here they are. The collapse risks of all fifteen code-designed piers, in fifty years. Let's read them "
                 "slowly. Zone two: zero point zero six percent for every category. Zone three: zero point three two, "
                 "again for every category. Remember why they're identical? Gravity governed, so the designs were "
                 "identical. Then the fierce zones: around one percent for Normal bridges, zero point six to zero point nine "
                 "for Important, and zero point four to zero point five for Critical.")
        self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.03), run_time=3)
        self.sync()
        self.say("Now let's colour each one against its own band. Red means above the ceiling: too risky. Blue means below "
                 "the floor: over-designed. Green means just right.")
        lg = VGroup(*[VGroup(Square(0.25, fill_color=col, fill_opacity=0.8, stroke_width=0), Text(t, font_size=20)).arrange(RIGHT, buff=0.12)
                      for col, t in VERD.values()]).arrange(RIGHT, buff=0.6).shift(DOWN * 2.2)
        self.play(FadeIn(lg))
        anims = []
        count = {"high": 0, "low": 0, "ok": 0}
        for (c, z), g in cells.items():
            v = verdict(TABLE_54[c][z], c)
            count[v] += 1
            anims.append(g[0].animate.set_fill(VERD[v][0], opacity=0.55).set_stroke(VERD[v][0]))
        self.play(LaggedStart(*anims, lag_ratio=0.08), run_time=4)
        self.sync()
        res = Text(f"in the band: {count['ok']} of 15   •   too risky: {count['high']}   •   over-designed: {count['low']}",
                   font_size=28, color=ACCENT, weight=BOLD).shift(DOWN * 3.0)
        self.say(f"So, your guess from the start? The answer is: one. Just one pier out of fifteen lands in its band, the "
                 f"Critical bridge in zone two. Eleven are too risky. And three, the Normal bridges in zones two and three "
                 f"and the Important bridge in zone two, are over-designed: safer than they need to be, so money spent "
                 f"for nothing. Every single pier in zones four, five and six fails the ceiling. Even the Important and "
                 f"Critical bridges in zone three fail it.")
        self.play(Write(res))
        self.sync()
        self.clear_all()

        hd = self.headline("Two stories hiding in the table")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 5, 1], [0, 1.2, 0.2], 7.4, 4.2, "", "Rco,pier (%)", 20,
                             xticks=[(0.5 + k, z) for k, z in enumerate(ZONES)])
        VGroup(ax, labs).shift(LEFT * 2.2 + DOWN * 0.5)
        self.play(Create(ax), FadeIn(labs))
        lines = VGroup()
        for c in CATEGORIES:
            xs = [0.5 + k for k in range(5)]
            ys = [TABLE_54[c][z] for z in ZONES]
            ln = VMobject(stroke_color=CAT_COL[c], stroke_width=4).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
            dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.06, color=CAT_COL[c]) for x, y in zip(xs, ys)])
            ceil = DashedLine(ax.c2p(0, RCO_MA[c]), ax.c2p(5, RCO_MA[c]), color=CAT_COL[c], stroke_width=2, dash_length=0.1)
            lines.add(VGroup(ln, dots, ceil))
        lg2 = legend([(c, CAT_COL[c]) for c in CATEGORIES]).to_edge(RIGHT, buff=0.6).shift(UP * 1.2)
        self.say("Plot them by zone and two stories jump out. Story one is good news. In the fierce zones, the more "
                 "critical the bridge, the lower its risk. Critical is designed for the two-thousand-four-hundred-seventy-"
                 "five-year shaking, so it should be safer, and it is. The code's logic works, in direction.")
        self.play(LaggedStart(*[Create(l[0]) for l in lines], lag_ratio=0.3), *[FadeIn(l[1]) for l in lines], FadeIn(lg2))
        self.sync()
        s2 = para("Story two: each dashed line is that category's ceiling. Same category, wildly different risk from zone "
                  "to zone. That is non-uniform risk.", size=22, width=3.6).next_to(lg2, DOWN, buff=0.5).to_edge(RIGHT, buff=0.5)
        self.say("Story two is the problem. The dashed lines are each category's ceiling. Follow one colour across the "
                 "zones. Normal bridges go from zero point zero six to over one percent. That's a factor of nearly "
                 "eighteen, for bridges the code treats as equally good. That's exactly the non-uniform risk the "
                 "chapter sets out to fix.")
        self.play(LaggedStart(*[Create(l[2]) for l in lines], lag_ratio=0.3), FadeIn(s2))
        self.sync()
        odd = Circle(radius=0.28, color=ACCENT, stroke_width=4).move_to(ax.c2p(3.5, TABLE_54["Important"]["V"]))
        self.say("But look closely. One dot breaks the pattern. The Important bridge in zone five sits at zero point nine "
                 "four percent, higher than the Normal bridge next to it, at zero point seven eight. It should be "
                 "somewhere between the Normal and the Critical. What's going on?")
        self.play(Create(odd))
        self.sync()
        self.clear_all()

        hd = self.headline("The zone V puzzle: a race between three ways to fail")
        self.play(FadeIn(hd))
        nl = NumberLine(x_range=[0, 10, 1], length=10.0, include_numbers=False, color=MUTED).shift(DOWN * 0.2)
        lab = Text("strain in the critical bar / concrete fibre →", font_size=20, color=MUTED).next_to(nl, DOWN, buff=0.3)
        self.play(Create(nl), FadeIn(lab))

        def marks(xb, xc, xf=8.6):
            g = VGroup()
            # labels are stacked at three heights so close marks (Important V) never overlap
            for i, (x, t, col) in enumerate(((xb, "buckling", ORANGE_C), (xc, "crushing", RED_C), (xf, "fracture", PURPLE_C))):
                g.add(VGroup(Line(nl.n2p(x) + DOWN * 0.25, nl.n2p(x) + UP * 0.25, color=col, stroke_width=5),
                             Text(t, font_size=20, color=col).next_to(nl.n2p(x), UP, buff=0.35 + 0.4 * i)))
            return g
        rows = [("Normal V: little steel, buckling comes long before crushing", marks(3.0, 6.5),
                 "In the Normal pier, with less vertical steel, the bars buckle at a much smaller strain than the "
                 "concrete crushes. And here's the twist the thesis noticed: once the bars buckle, their load dumps "
                 "suddenly onto the concrete next to them, and the crushing follows almost at once. So most collapses are "
                 "buckling, then crushing."),
                ("Critical V: lots of steel, crushing comes first", marks(6.5, 3.0),
                 "In the Critical pier, with lots of steel, it's the other way round. The concrete crushes first, the "
                 "load jumps onto the bars, and they buckle right after. Crushing, then buckling."),
                ("Important V: buckling ≈ crushing, so neither wins and fracture sneaks in", marks(4.8, 5.0, 5.6),
                 "But in the Important pier the two strains are almost identical. Neither one triggers the other early, "
                 "and in that rare situation, the bar can snap, fracture, before either happens. Fracture is an early, "
                 "brittle way to collapse, so the risk jumps. Rare, says the thesis, but not impossible.")]
        cur = None
        for title, mk, sy in rows:
            t = Text(title, font_size=24, color=INK).shift(UP * 1.9)
            if t.width > 12.6:
                t.scale_to_fit_width(12.6)
            self.say(sy)
            if cur is None:
                self.play(FadeIn(t), FadeIn(mk))
            else:
                self.play(FadeOut(cur[0]), FadeOut(cur[1]))
                self.play(FadeIn(t), FadeIn(mk))
            cur = (t, mk)
            self.sync()
        typo = para("Small typo: the text says the Important V pier showed 0.91 %, but Table 5.4 prints 0.94 %. "
                    "I use the table.", size=20, color=MUTED, width=12)
        typo.to_edge(DOWN, buff=0.75)
        self.say("One small typo to flag. The text says this pier showed zero point nine one percent, while the table "
                 "prints zero point nine four. I'm using the table. And the big lesson: risk can jump in places no "
                 "smooth rule predicts, so after every revision, you must evaluate the risk again.")
        self.play(FadeIn(typo))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S07_WorkedExample(LectureScene):
    def construct(self):
        self.section_title("5.1.1.2", "Fixing the N-VI pier by hand", "the full procedure, and why guessing is slow")
        self.clear_all()
        self.set_corner("5.1.1.2  N-VI example")
        hd = self.headline("Steps 1 and 4 to 7 are done: Rco,pier = 1.06 %")
        self.play(FadeIn(hd))
        th = Rectangle(width=0.9, height=5.0, stroke_color=MUTED).shift(LEFT * 4.5 + DOWN * 0.4)

        def ypos(r):
            return th.get_bottom()[1] + 5.0 * r / 1.2
        band = Rectangle(width=0.9, height=ypos(0.75) - ypos(0.38), stroke_width=0, fill_color=GREEN_C, fill_opacity=0.5)
        band.move_to([th.get_x(), (ypos(0.75) + ypos(0.38)) / 2, 0])
        lab = VGroup(Text("0.75 %  Rco,MA", font_size=20, color=GREEN_C).move_to([th.get_x() + 1.4, ypos(0.75), 0]),
                     Text("0.38 %  Rco,T", font_size=20, color=GREEN_C).move_to([th.get_x() + 1.4, ypos(0.38), 0]))
        for t in lab:
            t.align_to(th, LEFT).shift(RIGHT * 1.1)
        mk = Triangle(color=RED_C, fill_opacity=1).scale(0.15).rotate(-PI / 2).move_to([th.get_left()[0] - 0.25, ypos(1.06), 0])
        mt = Text("1.06 %", font_size=22, color=RED_C).next_to(mk, LEFT, buff=0.1)
        self.say("Let's run the whole procedure on our hero, the N-V-I pier. Steps one, and four to seven, have already "
                 "been done: its risk is one point zero six percent in fifty years. Step two needs the ceiling and the "
                 "floor. The thesis takes zero point seven five percent as the ceiling, the median of the code limits, "
                 "and half of that, zero point three eight, as the floor.")
        self.play(Create(th), FadeIn(band), FadeIn(lab))
        self.play(FadeIn(mk), FadeIn(mt))
        self.sync()
        ax, labs = design_plane(6.0, 4.2)
        VGroup(ax, labs).shift(RIGHT * 2.6 + DOWN * 0.4)
        self.play(Create(ax), FadeIn(labs))
        p0 = Dot(ax.c2p(1.5, 0.45), color=RED_C, radius=0.09)
        self.add(p0)
        self.say("Step eight: one point zero six is above the ceiling, so revise. On the right is the design plane: "
                 "vertical steel across, ties up. The pier starts at one point five and zero point four five percent.")
        self.sync()
        path = [((2.0, 0.45), 0.81, "ρL → 2.0 %: 0.81 %, still too high", ORANGE_C),
                ((2.5, 0.45), 0.67, "ρL → 2.5 %: 0.67 %, inside!", GREEN_C)]
        prev = p0
        texts = VGroup()
        sy = ["First try: push the vertical steel up to two percent. The risk falls to zero point eight one. Better, but "
              "still above the ceiling. Another lap of hundreds of analyses.",
              "Second try: two and a half percent. Zero point six seven. Inside the band! Two laps, done."]
        for k, ((L, T), r, txt, col) in enumerate(path):
            d = Dot(ax.c2p(L, T), color=col, radius=0.09)
            a = Arrow(prev.get_center(), d.get_center(), buff=0.1, color=col, stroke_width=3)
            t = Text(txt, font_size=20, color=col)
            texts.add(t)
            texts.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(ax.c2p(1.6, 1.17), aligned_edge=UL)
            self.say(sy[k])
            self.play(GrowArrow(a), FadeIn(d), FadeIn(t), mk.animate.move_to([mk.get_x(), ypos(r), 0]),
                      Transform(mt, Text(f"{r:.2f} %", font_size=22, color=col).next_to(mk, LEFT, buff=0.1).move_to(
                          [mt.get_x(), ypos(r), 0])))
            prev = d
            self.sync()
        alt = Dot(ax.c2p(2.0, 0.60), color=GREEN_C, radius=0.09)
        a2 = Arrow(ax.c2p(2.0, 0.45), ax.c2p(2.0, 0.60), buff=0.1, color=GREEN_C, stroke_width=3)
        t2 = Text("or from 2.0 %: ρT → 0.60 %: 0.40 %", font_size=20, color=GREEN_C)
        texts.add(t2)
        texts.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(ax.c2p(1.6, 1.17), aligned_edge=UL)
        self.say("But wait. On the second lap, what if we'd turned the other knob instead? Keep two percent vertical "
                 "steel and raise the ties to zero point six percent. The risk drops to zero point four zero: deep in "
                 "the band, with far less steel than going to two and a half percent.")
        self.play(GrowArrow(a2), FadeIn(alt), FadeIn(t2), mk.animate.move_to([mk.get_x(), ypos(0.40), 0]),
                  Transform(mt, Text("0.40 %", font_size=22, color=GREEN_C).move_to([mt.get_x(), ypos(0.40), 0])))
        self.sync()
        self.why("So which knob should we have turned, and by how much?",
                 ["guessing works, but each wrong guess costs a full lap of nonlinear analyses",
                  "we need a sense of which knob the risk is most sensitive to, here and now",
                  "and roughly how far to turn it: that's Section 5.2"],
                 a_say="Guessing works, eventually. But each wrong guess costs a whole lap of nonlinear analyses. What a "
                       "designer really wants is a compass: which knob is the risk most sensitive to, right here, and "
                       "roughly how far to turn it. Building that compass is the whole of Section five point two.")
        self.clear_all()


# =============================================================================
class C5S08_Parametric(LectureScene):
    def construct(self):
        self.section_title("5.2", "Sixty-four piers", "a parametric study to map risk over the design space")
        self.clear_all()
        self.set_corner("5.2  Parametric study")
        hd = self.headline("Table 5.5: four values of each knob")
        self.play(FadeIn(hd))
        rows = VGroup(
            VGroup(Text("P", font_size=28, color=BLUE_C), *[Text(f"{v}", font_size=28) for v in P_LEVELS]),
            VGroup(Text("ρL (%)", font_size=28, color=ACCENT), *[Text(f"{v:g}", font_size=28) for v in L_LEVELS]),
            VGroup(Text("ρT (%)", font_size=28, color=GREEN_C), *[Text(f"{v:g}", font_size=28) for v in T_LEVELS]),
        )
        for i, r in enumerate(rows):
            for j, c in enumerate(r):
                c.move_to([-4.5 + 2.2 * j, 1.6 - 0.8 * i, 0])
        self.say("To build that compass, we need to know how risk changes across the whole design space. So the thesis "
                 "takes four values of each knob. Axial stress ratio from zero point zero two, a really stocky pier, to "
                 "zero point one five, a slim one. Vertical steel from one to four percent, the code's minimum and maximum. "
                 "Ties from zero point two to zero point eight percent.")
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3))
        self.sync()
        cube = VGroup()
        for i in range(4):
            for j in range(4):
                for k in range(4):
                    p = np.array([-1.2 + 0.8 * i + 0.35 * k, -2.6 + 0.55 * j + 0.25 * k, 0])
                    cube.add(Dot(p, radius=0.07, color=[BLUE_C, GREEN_C, ACCENT, RED_C][i]))
        cube.scale(0.75).move_to([-3.0, -1.75, 0])  # bottom-left, clear of the Table 5.5 rows
        cnt = VGroup(Text("4 × 4 × 4 = 64 piers", font_size=30, color=ACCENT),
                     Text("1,22,820 nonlinear analyses", font_size=30, color=ACCENT),
                     Text("= 122,820 (Indian digit grouping: 1.2 lakh)", font_size=20, color=MUTED)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.5).shift(DOWN * 1.6)
        self.say("Four times four times four: sixty-four piers, every combination. Each one goes through the full "
                 "procedure. That's one lakh, twenty-two thousand, eight hundred and twenty nonlinear analyses. If you're "
                 "not used to Indian numbers, a lakh is a hundred thousand, so that's a hundred and twenty-two thousand, "
                 "eight hundred and twenty. Run back to back at a minute each, that's almost three months of computer "
                 "time.")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in cube], lag_ratio=0.02), run_time=3)
        self.play(FadeIn(cnt))
        self.sync()
        self.clear_all()

        hd = self.headline("The risk surface for P = 0.05 (zone VI)")
        self.play(FadeIn(hd))
        yaw = ValueTracker(0.55)
        surf = always_redraw(lambda: wire3d("VI", 0.05, yaw.get_value(), 0.55, scale=1.05, rmax=3.0).shift(DOWN * 0.2))
        hint = VGroup(Text("height = Rco,pier (clipped at 3 %)", font_size=20, color=MUTED),
                      Text("colour = risk on a log scale", font_size=20, color=MUTED)).arrange(DOWN, aligned_edge=LEFT).to_corner(DR, buff=0.4)
        self.say("Now put the results on a map. Vertical steel along one side, ties along the other, and the height is "
                 "the collapse risk. This is the fitted surface for zone six with an axial ratio of zero point zero five. "
                 "Let's spin it around.")
        self.add(surf)
        self.play(FadeIn(hint))
        self.play(yaw.animate.set_value(-0.6), run_time=6, rate_func=smooth)
        self.sync()
        self.say("See how it rises steeply in the corner with little of both kinds of steel, up past three percent, and "
                 "flattens out to almost nothing when you have plenty of both. Exponential, like a ski slope. Keep that "
                 "word, exponential, it's coming back.")
        self.play(yaw.animate.set_value(0.9), run_time=5)
        self.sync()
        self.remove(surf)
        self.clear_all()

        hd = self.headline("Now change only P (same steel everywhere: ρL 2 %, ρT 0.6 %)")
        self.play(FadeIn(hd))
        bars = VGroup()
        ax, labs = plot_axes([0, 4, 1], [0, 13, 2], 7.0, 4.2, "", "Rco,pier (%)", 20,
                             xticks=[(0.5 + k, f"P = {p}") for k, p in enumerate(P_LEVELS)])
        VGroup(ax, labs).shift(DOWN * 0.4)
        self.play(Create(ax), FadeIn(labs))
        for k, p in enumerate(P_LEVELS):
            r = float(r_emp(2.0, 0.6, "VI", p))
            b = Rectangle(width=0.9, height=max(ax.c2p(0, r)[1] - ax.c2p(0, 0)[1], 0.02), stroke_width=0,
                          fill_color=risk_color(r), fill_opacity=0.9)
            b.move_to([ax.c2p(0.5 + k, 0)[0], (ax.c2p(0, r)[1] + ax.c2p(0, 0)[1]) / 2, 0])
            bars.add(VGroup(b, Text(f"{r:.2f} %", font_size=22).next_to(b, UP, buff=0.08)))
        self.say("Here's the most important finding of the parametric study. Keep the steel fixed, two percent and zero "
                 "point six percent, and change only the axial stress ratio. Zero point zero two: four hundredths of a "
                 "percent. Zero point zero five: zero point four. Zero point one: five percent. Zero point one five: "
                 "twelve percent! A three hundred times jump. The axial stress ratio is by far the most powerful knob.")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.4), run_time=3)
        self.sync()
        self.why("Why does squeezing the column matter so much?",
                 ["a heavily squeezed section has its concrete already near its limit before the earthquake",
                  "the compression zone gets deep, so the concrete crushes at small drifts",
                  "and the weight pushing down on a leaning column (P-delta) eats the remaining strength"],
                 a_say="Because a heavily squeezed column starts the earthquake already halfway to its limit. The "
                       "compression zone in the section gets deep, so the concrete crushes at small drifts. And the "
                       "weight pressing down on a leaning column, the P-delta effect, eats away the strength it has left. "
                       "A stocky pier just shrugs all of that off.")
        self.clear_all()

        hd = self.headline("All four P values, side by side (cf. Figs 5.2, 5.3)")
        self.play(FadeIn(hd))
        tiles = VGroup()
        for p in P_LEVELS:
            w = wire3d("VI", p, 0.55, 0.55, scale=0.5, n=11, rmax=10.0, log=True)
            tiles.add(VGroup(w, Text(f"P = {p}", font_size=22, color=ACCENT).next_to(w, UP, buff=0.1)))
        tiles.arrange_in_grid(2, 2, buff=(0.6, 0.3))
        tiles.scale_to_fit_height(5.2).move_to(UP * 0.05)  # 2 x 2 grid so each surface is big enough to read
        note = para("Height here is log10 of risk, so all four fit on one scale. At P = 0.02 the slope runs mostly along "
                    "ρL; at higher P, no simple pattern.", size=20, color=MUTED, width=12.4).to_edge(DOWN, buff=0.6)
        self.say("And here are all four surfaces side by side, with the height on a log scale so they fit together. At "
                 "zero point zero two, the stocky pier, the surface tilts mostly along the vertical steel direction: the "
                 "ties hardly matter. At higher axial ratios, the thesis says, no broad trend is obvious by eye. The "
                 "slopes twist around. So we need maths, not eyeballs. On to the formula.")
        self.play(LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.3), run_time=3)
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S09_EmpiricalModel(LectureScene):
    def construct(self):
        self.section_title("5.2.1", "A formula for risk", "Equation 5.2: the empirical collapse risk surface")
        self.clear_all()
        self.set_corner("5.2.1  Eq 5.2")
        hd = self.headline("Building Equation 5.2, one term at a time")
        self.play(FadeIn(hd))
        e = MathTex(r"R^{emp}_{co,pier}", r"=", r"A\,\exp\big(", r"B\,\rho_L\rho_T", r"+", r"C\,\rho_L", r"+",
                    r"D\,\rho_T", r"+", r"E", r"\big)", font_size=48).shift(UP * 1.6)
        self.say("Sixty-four dots per zone. Now we want a smooth formula through them. The thesis looked at the surfaces "
                 "and saw exponential shapes, so the model is an exponential. Let me build it piece by piece.")
        self.play(Write(e[0:3]), Write(e[10]))
        self.sync()
        cards = [
            (e[5], "C ρL: the effect of vertical steel on its own", ACCENT,
             "Inside the exponential, C times rho L: the effect of the vertical steel on its own."),
            (e[7], "D ρT: the effect of the ties on its own", GREEN_C,
             "D times rho T: the effect of the ties on their own. These two are the additive terms."),
            (e[3], "B ρLρT: the interaction (the two together)", PURPLE_C,
             "Then B times rho L times rho T. This product is the clever bit. It lets the effect of the ties depend on "
             "how much vertical steel there is, and the other way round. That's the interaction."),
            (e[9], "E (and A): set the overall level", BLUE_C,
             "And E and A just set the overall level. A is the multiplier, E shifts the exponent. Five coefficients, "
             "fitted separately for each axial ratio and each zone."),
        ]
        lines = VGroup()
        for part, txt, col, sy in cards:
            t = Text(txt, font_size=24, color=col)
            lines.add(t)
            lines.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.9)
            self.say(sy)
            self.play(Write(part), part.animate.set_color(col), FadeIn(t, shift=RIGHT * 0.2))
            if part is e[5]:
                self.play(Write(e[4]))
            if part is e[7]:
                self.play(Write(e[6]))
            if part is e[3]:
                self.play(Write(e[8]))
            self.sync()
        rd = para("Reading note: the printed equation is garbled in the text copy. This form (ρ in %, R in %) is the one "
                  "that reproduces the thesis's own numbers; see the README.", size=19, color=MUTED, width=12.4)
        rd.to_edge(DOWN, buff=0.3)
        self.say("A note for the careful viewer. In my copy of the thesis this equation is a bit scrambled. I tested the "
                 "possible readings against the thesis's own numbers, and only this one works: steel ratios in percent, "
                 "risk in percent. With it, every design table later in the chapter comes out exactly. So I'm confident.")
        self.play(FadeIn(rd))
        self.sync()
        self.why("Why an exponential, and not a polynomial?",
                 ["risk spans orders of magnitude: 0.04 % to 12 % in one zone",
                  "an exponential turns that into a straight-ish line in the exponent (log-risk)",
                  "it can never go negative, unlike a polynomial fitted through small risks",
                  "and adding steel has diminishing returns: the ski slope flattens out"],
                 a_say="Three good reasons. Risk spans orders of magnitude, from hundredths of a percent to over ten "
                       "percent, and an exponential handles that naturally, because its logarithm is just a simple sum. It "
                       "can never go negative, which a polynomial happily does near small risks. And it captures diminishing "
                       "returns: each extra bit of steel helps a bit less, the slope flattens out.")
        self.clear_all()

        hd = self.headline("Table 5.6: the coefficients for zone VI")
        self.play(FadeIn(hd))
        rows = [[f"{EMP['VI'][p][k]:.4f}" for p in P_LEVELS] for k in range(5)] + [[f"{EMP['VI'][p][5]:.2f}" for p in P_LEVELS]]
        t = Table(rows, row_labels=[Text(s, font_size=36) for s in ("A", "B", "C", "D", "E", "R²")],
                  col_labels=[Text(f"P = {p}", font_size=36) for p in P_LEVELS],
                  include_outer_lines=True, line_config={"stroke_width": 1, "color": MUTED},
                  element_to_mobject_config={"font_size": 36}).scale_to_fit_width(10.5).shift(DOWN * 0.4)
        self.say("Here are the fitted coefficients for zone six. Notice the R squared row: how much of the scatter the "
                 "formula explains. Zero point nine five for an axial ratio of zero point zero five: excellent. But only "
                 "zero point six one for zero point zero two, and around zero point seven eight for the others.")
        self.play(FadeIn(t))
        self.sync()
        self.play(t.get_rows()[6].animate.set_color(ACCENT))
        self.say("Why the lower values? Outliers. Three of the sixty-four piers gave abrupt risk estimates: zero point "
                 "zero two with one percent and zero point four percent steel, zero point one with two and zero point "
                 "two, and zero point one five with two and zero point six. That's the same buckling, crushing and "
                 "fracture race we met in zone five. A smooth formula can't follow those jumps, and that drags R "
                 "squared down. Where there were no jumps, at zero point zero five, the fit is superb.")
        self.sync()
        self.clear_all()

        hd = self.headline("Test drive: the formula against the analyses (P = 0.05)")
        self.play(FadeIn(hd))
        rows = VGroup(VGroup(Text("ρL, ρT (%)", font_size=24, color=MUTED), Text("analysis", font_size=24, color=MUTED),
                             Text("Eq 5.2", font_size=24, color=MUTED)))
        for (L, T), r in NVI_STEPS[:4]:
            rows.add(VGroup(Text(f"{L:.1f}, {T:.2f}", font_size=26), Text(f"{r:.2f} %", font_size=26),
                            Text(f"{float(r_emp(L, T)):.2f} %", font_size=26, color=ACCENT)))
        for i, r in enumerate(rows):
            for j, c in enumerate(r):
                c.move_to([-3.5 + 3.5 * j, 1.5 - 0.7 * i, 0])
        self.say("Let's test drive it on the N-V-I pier, whose real analyses we know. At the starting design, the "
                 "formula says one point three four percent where the analysis said one point zero six. At two percent "
                 "steel, zero point nine zero against zero point eight one. At two and a half, zero point six zero against "
                 "zero point six seven. And at two and zero point six, zero point four one against zero point four zero: "
                 "spot on. Not perfect point by point, but the trends are right, and trends are what the compass needs.")
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S10_Gradient(LectureScene):
    def construct(self):
        self.section_title("5.2.1", "Which way is downhill?", "normalising, the gradient field and local sensitivity")
        self.clear_all()
        self.set_corner("5.2.1  Gradient")
        hd = self.headline("First, make the two knobs comparable")
        self.play(FadeIn(hd))
        n1 = NumberLine(x_range=[1, 4, 1], length=6, include_numbers=True, color=ACCENT, font_size=24).shift(UP * 1.0 + RIGHT * 0.8)
        n2 = NumberLine(x_range=[0.2, 0.8, 0.2], length=6, include_numbers=True, color=GREEN_C, font_size=24,
                        decimal_number_config={"num_decimal_places": 1}).shift(DOWN * 0.4 + RIGHT * 0.8)
        l1 = Text("ρL (%)", font_size=24, color=ACCENT).next_to(n1, LEFT, buff=0.4)
        l2 = Text("ρT (%)", font_size=24, color=GREEN_C).next_to(n2, LEFT, buff=0.4)
        self.say("Before we can ask which knob matters more, there's a fairness problem. Vertical steel lives between one "
                 "and four percent. Ties live between zero point two and zero point eight. A change of zero point one "
                 "percent is tiny for the first and huge for the second. Comparing raw slopes would be like comparing "
                 "a price in rupees with a price in dollars.")
        self.play(Create(n1), Create(n2), FadeIn(l1), FadeIn(l2))
        self.sync()
        eqs = VGroup(MathTex(r"\rho_L^N=\rho_L/NF_L,\quad NF_L=1.0", font_size=34, color=ACCENT),
                     MathTex(r"\rho_T^N=\rho_T/NF_T,\quad NF_T=0.2", font_size=34, color=GREEN_C)).arrange(DOWN, buff=0.25).shift(DOWN * 2.2)
        self.say("So we normalise. Divide the ties by zero point two, and now both knobs run over one, two, three, four. "
                 "One step means the same fraction of the practical range for each. Those divisors are the "
                 "normalisation factors, N F.")
        self.play(Write(eqs))
        n2b = NumberLine(x_range=[1, 4, 1], length=6, include_numbers=True, color=GREEN_C, font_size=24).move_to(n2)
        self.play(Transform(n2, n2b), Transform(l2, Text("ρT N", font_size=24, color=GREEN_C).move_to(l2)))
        self.sync()
        self.clear_all()

        hd = self.headline("Equation 5.3: the negative gradient")
        self.play(FadeIn(hd))
        e = MathTex(r"-\nabla R^{emp}_{co,pier}=\left(-\frac{\partial R^{emp}_{co,pier}}{\partial\rho_L^N},\ "
                    r"-\frac{\partial R^{emp}_{co,pier}}{\partial\rho_T^N}\right)", font_size=40).shift(UP * 1.7)
        self.say("Now Equation five point three. The gradient of the risk surface: how fast the risk changes if you nudge "
                 "each knob. The minus sign turns it into the direction of steepest descent, straight downhill. If your "
                 "risk is too high, you walk along it. If your risk is below the floor, you walk the opposite way, back "
                 "uphill, and save material. Same arrows, either way.")
        self.play(Write(e))
        self.sync()
        de = VGroup(MathTex(r"\frac{\partial R}{\partial\rho_L}=R\,(B\rho_T+C)", font_size=34, color=ACCENT),
                    MathTex(r"\frac{\partial R}{\partial\rho_T}=R\,(B\rho_L+D)", font_size=34, color=GREEN_C)).arrange(RIGHT, buff=1.0).shift(UP * 0.1)
        self.say("And because the model is an exponential, the slopes are lovely and simple. The derivative with respect "
                 "to rho L is just the risk times B rho T plus C. With respect to rho T, the risk times B rho L plus D. "
                 "That's the chain rule doing all the work.")
        self.play(Write(de))
        self.sync()
        self.clear_all()

        hd = self.headline("Figure 5.4: the gradient fields (zone VI)")
        self.play(FadeIn(hd))
        panels = VGroup()
        for p in (0.02, 0.05):
            ax, labs = design_plane(5.4, 3.8, 16, norm=True)
            fld = VGroup()
            for LN in np.linspace(1.25, 3.75, 7):
                for TN in np.linspace(1.35, 5.65, 7):
                    u = unit_descent(LN, TN * 0.2, "VI", p)
                    s = ax.c2p(LN, TN)
                    end = s + np.array([u[0], u[1], 0]) * 0.32
                    fld.add(Arrow(s, end, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.4,
                                  color=risk_color(float(r_emp(LN, TN * 0.2, "VI", p)))))
            ttl = Text(f"P = {p}", font_size=24, color=ACCENT).next_to(ax, UP, buff=0.35)
            panels.add(VGroup(ax, labs, fld, ttl))
        panels.arrange(RIGHT, buff=1.0).shift(DOWN * 0.4)
        self.say("Draw a little downhill arrow at every point of the plane, and you get the gradient field of Figure five "
                 "point four. All arrows here have the same length; only their direction matters. On the left, the stocky "
                 "pier, axial ratio zero point zero two. Look! Almost every arrow points straight right. Downhill means "
                 "more vertical steel. The ties barely matter.")
        self.play(FadeIn(panels[0][0:2]), FadeIn(panels[0][3]))
        self.play(LaggedStart(*[GrowArrow(a) for a in panels[0][2]], lag_ratio=0.01), run_time=2.5)
        self.sync()
        self.say("On the right, zero point zero five. Now the arrows tilt upwards, and the tilt changes from place to "
                 "place. In some regions the ties matter more, in others the vertical steel. That local change is "
                 "exactly what the interaction term, B rho L rho T, was put in to capture.")
        self.play(FadeIn(panels[1][0:2]), FadeIn(panels[1][3]))
        self.play(LaggedStart(*[GrowArrow(a) for a in panels[1][2]], lag_ratio=0.01), run_time=2.5)
        self.sync()
        self.why("Why does the stocky pier only care about vertical steel?",
                 ["a light axial load means a shallow neutral axis: only a thin strip of concrete is in compression",
                  "the section behaves as highly under-reinforced: the bars, not the concrete, run the show",
                  "ties confine the core, but the confined area doing any work is tiny, so they add little"],
                 a_say="Picture the cross-section bending. With very little axial load, the neutral axis sits very close to "
                       "the edge, so only a thin strip of concrete is squeezed. The section is highly under-reinforced: "
                       "the steel bars run the show. The ties confine the core concrete, but hardly any confined concrete "
                       "is doing work. So adding ties does almost nothing, and adding bars does a lot.")
        self.clear_all()

        hd = self.headline("Equations 5.4 and 5.5: average slope over a region Ω")
        self.play(FadeIn(hd))
        e45 = VGroup(MathTex(r"S_{\rho_L^N}=\frac{1}{\Omega}\iint_\Omega \frac{\partial R^{emp}}{\partial\rho_L^N}\,d\rho_L^N d\rho_T^N", font_size=32, color=ACCENT),
                     MathTex(r"S_{\rho_T^N}=\frac{1}{\Omega}\iint_\Omega \frac{\partial R^{emp}}{\partial\rho_T^N}\,d\rho_L^N d\rho_T^N", font_size=32, color=GREEN_C)
                     ).arrange(DOWN, buff=0.3).to_edge(LEFT, buff=0.5).shift(UP * 1.0)
        ax, labs = design_plane(5.2, 3.6, 16)
        VGroup(ax, labs).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.6)
        rm = risk_map(ax, "VI", 0.05, 24, 20, opacity=0.75)
        om = Rectangle(width=ax.c2p(3.0, 0)[0] - ax.c2p(1.5, 0)[0], height=ax.c2p(0, 0.6)[1] - ax.c2p(0, 0.45)[1],
                       stroke_color=WHITE, stroke_width=3).move_to(ax.c2p(2.25, 0.525))
        oml = Text("Ω", font_size=26).next_to(om, UP, buff=0.08)
        self.say("A slope at one point can mislead you, because the slope twists. So the thesis averages it over a whole "
                 "region, Omega. Equations five point four and five point five: integrate the slope over the region, divide "
                 "by its area. One average sensitivity for each knob.")
        self.play(Write(e45))
        self.play(Create(ax), FadeIn(labs), FadeIn(rm))
        self.sync()
        self.say("Where should Omega be? Its lower corner sits at your current design. For N-V-I that's one point five "
                 "and zero point four five percent. Its upper corner at the most you'd realistically go to: three percent "
                 "and zero point six percent. That's the box where your next design will live.")
        self.play(Create(om), FadeIn(oml))
        self.sync()
        sl, st = sensitivities(1.5, 3.0, 0.45, 0.60)
        res = VGroup(Text("printed:  S_L = 0.24,  S_T = 0.49", font_size=24, color=INK),
                     Text(f"from Table 5.6:  S_L = {sl:.2f},  S_T = {st:.2f}", font_size=24, color=ACCENT),
                     Text("either way, the ties win here", font_size=24, color=GREEN_C, weight=BOLD)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(LEFT, buff=0.5).shift(DOWN * 1.9)
        self.say(f"The thesis prints zero point two four for the vertical steel and zero point four nine for the ties: the "
                 f"risk is twice as sensitive to the ties in this box. I recomputed the averages from the printed "
                 f"coefficients and got zero point {round(sl * 100):d} and zero point {round(st * 100):d}. Not the same, "
                 f"maybe the thesis used its analysis data, or a slightly different box. But the verdict is the same: the "
                 f"ties are the stronger knob for N-V-I right now. If one of the two had been close to zero, you'd simply "
                 f"turn the other. Here, both matter. So, which direction exactly? Next scene.")
        self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.4))
        self.sync()
        self.clear_all()
