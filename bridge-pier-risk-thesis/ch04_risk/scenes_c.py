"""Chapter 4, part C: the results, the winner, fragility and the efficient intensity measure.

C4S09  4.2.5 results: Tables 4.12/4.13 against TDM, deformability lines, findings 4.2.5.1 to 4.2.5.3
       (the spreads and the a/b averages are computed live from the full Table 4.17)
C4S10  The winner: Tables 4.14 to 4.17, vector-combined sigma, confidence levels recomputed
C4S11  4.3 Fragility: Multiple Stripes Analysis and binomial Maximum Likelihood (Eqs 4.27, 4.28),
       fitted live on seeded made-up data
C4S12  4.3.1 Efficient intensity measure: Steps i to vii, Eqs 4.29 to 4.31, Figs 4.24 to 4.27
C4S13  4.3.1.3 Cut-off period and record-to-record beta (Figs 4.28, 4.29), 4.4 conclusions

What is a sketch here: the beta-against-period curve in C4S12 passes through the thesis's printed
points (0.1 s: 1.266; 1.85 s: 0.261) but its shape between them is drawn by hand; Figs 4.28, 4.29
and 4.30/4.31 are shown as labelled sketches of what the thesis reports, since they are images.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.risk import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"
SC_NAMES = ["far 73", "far 975", "far 4,975", "near 73", "near 975", "near 4,975"]


def _table(rows, row_labels, col_labels, width=12.6, size=40):
    """A Manim Table whose labels and cells share one font size, scaled to a fixed width."""
    t = Table(rows, row_labels=[Text(s, font_size=size) for s in row_labels],
              col_labels=[Text(s, font_size=size) for s in col_labels],
              include_outer_lines=True, line_config={"stroke_width": 1, "color": MUTED},
              element_to_mobject_config={"font_size": size})
    return t.scale_to_fit_width(width)


# =============================================================================
class C4S09_Results(LectureScene):
    def construct(self):
        self.section_title("4.2.5", "What the 1,920 analyses showed", "drifts, collapse lines and scatter")
        self.clear_all()
        self.set_corner("4.2.5  Results")
        hd = self.headline("Tables 4.12, 4.13  84th percentile drift vs the Target Displacement Method")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 6, 1], [0, 9, 1.5], 9.0, 4.6, "", "84th percentile drift along x (%)", 18,
                             xticks=[(0.5 + k, s) for k, s in enumerate(("far 73", "far 975", "far 4,975", "near 73", "near 975", "near 4,975"))])
        VGroup(ax, labs).shift(DOWN * 0.5 + LEFT * 0.5)
        bars = VGroup()
        tdm_marks = VGroup()
        for k, (fam, col) in enumerate([("far", 0), ("far", 1), ("far", 2), ("near", 0), ("near", 1), ("near", 2)]):
            D = DRIFT_FAR if fam == "far" else DRIFT_NEAR
            vals = [D[m][col] for m in METHOD_ORDER]
            lo, hi = min(vals), max(vals)
            r = Rectangle(width=0.55, height=ax.c2p(0, hi)[1] - ax.c2p(0, lo)[1], stroke_width=0,
                          fill_color=BLUE_C if fam == "far" else RED_C, fill_opacity=0.65)
            r.move_to([ax.c2p(0.5 + k, 0)[0], (ax.c2p(0, hi)[1] + ax.c2p(0, lo)[1]) / 2, 0])
            bars.add(r)
            t = TDM_DRIFT[col]
            tdm_marks.add(Line(ax.c2p(0.2 + k, t), ax.c2p(0.8 + k, t), color=ACCENT, stroke_width=5))
        lg = legend([("range over the 16 methods, far-fault", BLUE_C), ("range over the 16 methods, near-fault", RED_C),
                     ("Target Displacement Method (Eurocode 8)", ACCENT)], 20)
        lg.arrange(RIGHT, buff=0.5).scale_to_fit_width(min(lg.width, 12.6)).move_to(UP * 2.65)
        self.say("First result. The thesis compares the eighty-fourth percentile drift from the nonlinear analyses with "
                 "the simple Target Displacement Method of Eurocode eight. Each bar spans the sixteen scaling methods, "
                 "along x. The yellow tick is the simple method.")
        self.play(Create(ax), FadeIn(labs), FadeIn(lg))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), run_time=2.5)
        self.play(LaggedStart(*[Create(t) for t in tdm_marks], lag_ratio=0.15))
        self.sync()
        r975 = max(DRIFT_NEAR[m][2] for m in METHOD_ORDER) / TDM_DRIFT[2]
        self.say(f"Look at that. The simple method underestimates the drift for all sixteen methods, and the gap gets "
                 f"worse as the shaking gets stronger. For near-fault, four-thousand-nine-hundred-seventy-five-year "
                 f"shaking, the worst method gives about {r975:.0f} times the simple estimate. A static shortcut just "
                 "can't see what three-directional shaking does to a yielding pier.")
        self.sync()
        note = Text("An 84th percentile is median × e^σ, so it can sit above the 6.86% capacity even though no single drift does.",
                    font_size=18, color=MUTED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note))
        self.wait(2)
        self.clear_all()

        hd = self.headline("Figs 4.9 to 4.14  The deformability lines")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 4, 1], [-6, 3, 1], 8.0, 4.8, "", "ln(drift %)", 18,
                             xticks=[(0.7, "x"), (2.0, "y"), (3.3, "z")])
        VGroup(ax, labs).shift(DOWN * 0.4 + LEFT * 2.2)
        lines = VGroup()
        for xc, v, c in ((0.7, 1.93, BLUE_C), (2.0, 1.59, GREEN_C), (3.3, -0.77, PURPLE_C)):
            lines.add(DashedLine(ax.c2p(xc - 0.5, v), ax.c2p(xc + 0.5, v), color=c))
            lines.add(Text(f"{v:+.2f}", font_size=18, color=c).next_to(ax.c2p(xc + 0.5, v), RIGHT, buff=0.05))
        rng = np.random.default_rng(5)
        pts = VGroup()
        for xc, mu, cap, c in ((0.7, 0.3, 1.93, BLUE_C), (2.0, 0.1, 1.59, GREEN_C), (3.3, -3.0, -0.77, PURPLE_C)):
            for v in np.minimum(rng.normal(mu, 0.75 if xc < 3 else 1.0, 20), cap):
                pts.add(Dot(ax.c2p(xc + rng.uniform(-0.25, 0.25), v), radius=0.05, color=c))
        sk = Text("20 made-up drifts per direction", font_size=16, color=MUTED).next_to(ax, DOWN, buff=0.5)
        self.say("The thesis plots the log of drift for each direction, with three dashed lines: the logs of the "
                 "deformabilities from Fig four point one. One point nine three along x, one point five nine along y, "
                 "minus point seven seven vertically.")
        self.play(Create(ax), FadeIn(labs), Create(lines), FadeIn(sk))
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pts], lag_ratio=0.01), run_time=2)
        self.sync()
        txt = VGroup(*[Text(s, font_size=22) for s in (
            "after collapse the fibres have zero strength,",
            "so the analysis stops converging",
            "the drift is capped at the line:",
            "touching the line = collapse")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        txt.scale_to_fit_width(min(txt.width, 4.9)).to_edge(RIGHT, buff=0.3).shift(UP * 1.6)
        txt[2:].set_color(ACCENT)
        self.say("Why lines? Because once the pier collapses, its fibres have zero residual strength, and the analysis "
                 "can't converge anymore. The drift would be meaningless. So the drift is capped at the line, and touching "
                 "it simply means: collapsed. And the sufficiency check? Met by every method, in every scenario.")
        self.play(FadeIn(txt))
        self.sync()
        self.clear_all()

        # findings
        hd = self.headline("4.2.5.2  Scatter grows with shaking (mean σ over the 16 methods)")
        self.play(FadeIn(hd))
        means = [np.mean([s for _, s in col]) for col in TABLE_417]
        ax, labs = plot_axes([0, 6, 1], [0, 2.0, 0.5], 9.0, 3.6, "", "combined σ", 18,
                             xticks=[(0.5 + k, n) for k, n in enumerate(SC_NAMES)])
        VGroup(ax, labs).shift(DOWN * 1.1)
        bars = VGroup()
        for k, m in enumerate(means):
            c = BLUE_C if k < 3 else RED_C
            r = Rectangle(width=0.6, height=ax.c2p(0, m)[1] - ax.c2p(0, 0)[1], stroke_width=0, fill_color=c, fill_opacity=0.7)
            r.move_to([ax.c2p(0.5 + k, 0)[0], (ax.c2p(0, m)[1] + ax.c2p(0, 0)[1]) / 2, 0])
            bars.add(VGroup(r, Text(f"{m:.2f}", font_size=18).next_to(r, UP, buff=0.05)))
        self.say("Now the scatter. Average the combined sigma of all sixteen methods, for each scenario. Watch it climb "
                 "with intensity, in both families. Stronger shaking means more damage, more nonlinearity, and more "
                 "ways for twenty records to disagree. That's conclusion one a: every method gets less efficient as the "
                 "shaking gets stronger.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), run_time=2.5)
        self.sync()
        side = VGroup(*[Text(s, font_size=21, color=MUTED) for s in (
            "975 and 4,975 yr: σ along z > σ along x and y (big axial demand on top of big sway)",
            "73 yr: no fixed pattern for z",
            "x scatters more than y: 2.0 m deep, less stiff, more deformable")]).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(UP, buff=1.1)
        self.say("Two more patterns. At the design and rare levels, the vertical scatter beats both horizontals, because "
                 "big axial deformation stacks on top of big sway. At seventy three years there's no fixed pattern. And x "
                 "scatters more than y, the weaker direction we met earlier.")
        self.play(FadeIn(side))
        self.sync()
        self.clear_all()

        hd = self.headline("4.2.5.3  How much does the choice of method matter?")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 6, 1], [0.5, 2.0, 0.25], 9.0, 4.4, "", "combined σ, all 16 methods", 18,
                             xticks=[(0.5 + k, n) for k, n in enumerate(SC_NAMES)])
        VGroup(ax, labs).shift(DOWN * 0.5)
        strips = VGroup()
        spreads = VGroup()
        for k, col in enumerate(TABLE_417):
            c = BLUE_C if k < 3 else RED_C
            for j, (m, s) in enumerate(col):
                strips.add(Dot(ax.c2p(0.5 + k + 0.18 * ((j % 3) - 1), s), radius=0.05, color=c))
            lo, hi = col[0][1], col[-1][1]
            spreads.add(VGroup(Line(ax.c2p(0.85 + k, lo), ax.c2p(0.85 + k, hi), color=ACCENT, stroke_width=3),
                               Text(f"{hi - lo:.2f}", font_size=18, color=ACCENT).next_to(ax.c2p(0.85 + k, hi), UP, buff=0.05)))
        self.say("Here's every method's combined sigma, all ninety six of them, from the full Table four point seventeen. "
                 "For far-fault records, the gap between the best and the worst method is about point three three, at "
                 "every level. Stable. For near-fault records, it's point eight two, point seven one and point six two. "
                 "So with near-fault shaking, picking the right method really matters. That's conclusion one b.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in strips], lag_ratio=0.01), run_time=2.5)
        self.play(LaggedStart(*[Create(s) for s in spreads], lag_ratio=0.2))
        self.sync()
        self.clear_all()

        hd = self.headline("4.2.5.1  Should the vertical be in the scale factor?")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 6, 1], [0, 2.0, 0.5], 9.0, 4.2, "", "mean combined σ", 18,
                             xticks=[(0.5 + k, n) for k, n in enumerate(SC_NAMES)])
        VGroup(ax, labs).shift(DOWN * 0.6)
        bars = VGroup()
        for k, col in enumerate(TABLE_417):
            d = dict(col)
            a = np.mean([d[m] for m in METHOD_ORDER if m[2] == "a"])
            b = np.mean([d[m] for m in METHOD_ORDER if m[2] == "b"])
            for off, v, c in ((-0.17, a, PURPLE_C), (0.17, b, GREEN_C)):
                r = Rectangle(width=0.3, height=ax.c2p(0, v)[1] - ax.c2p(0, 0)[1], stroke_width=0, fill_color=c, fill_opacity=0.75)
                r.move_to([ax.c2p(0.5 + k + off, 0)[0], (ax.c2p(0, v)[1] + ax.c2p(0, 0)[1]) / 2, 0])
                bars.add(r)
        lg = legend([("(a) z used to find SF", PURPLE_C), ("(b) only x and y", GREEN_C)], 20).to_corner(UR, buff=0.5).shift(DOWN * 1.1)
        self.say("And now, our big question. Purple bars: the average sigma of the eight a methods, which use the "
                 "vertical to set the factor. Green: the eight b methods, which don't. For far-fault records, it barely "
                 "matters: the horizontals dominate the drift anyway. But for near-fault records, using the vertical "
                 "makes the scatter worse, at all three levels.")
        self.play(Create(ax), FadeIn(labs), FadeIn(lg))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08), run_time=2.5)
        self.sync()
        self.why("Why would using the vertical make near-fault results scatter more?",
                 ["near-fault vertical shaking is strong and adds a lot to the peak drift (the thesis's reason)",
                  "with z in the rule, that strong z can set SF, pulling x and y away from their target",
                  "so the horizontal shaking varies more from record to record (my reading of the mechanism)"],
                 a_say="The thesis's reason: near the fault, the vertical shaking is severe, and it contributes a lot to "
                       "the maximum drift. My reading of the mechanism: when z sits in the rule, a strong vertical can set "
                       "the factor by itself, and then x and y drift away from their target, differently for each record. "
                       "More variety in, more scatter out.")
        self.clear_all()


# =============================================================================
class C4S10_Winner(LectureScene):
    def construct(self):
        self.section_title("4.2.5", "And the winner is…", "Tables 4.14 to 4.17")
        self.clear_all()
        self.set_corner("4.2.5  The efficient method")
        hd = self.headline("Figs 4.15 to 4.20  Combining the three directions")
        self.play(FadeIn(hd))
        sx, sy, sz = (TABLE_415[c][0][1] for c in ("x", "y", "z"))
        e = MathTex(r"\sigma_{comb}=\sqrt{\sigma_x^2+\sigma_y^2+\sigma_z^2}", font_size=46).shift(UP * 1.4)
        live = MathTex(rf"\sqrt{{{sx}^2+{sy}^2+{sz}^2}}={sigma_combined(sx, sy, sz):.4f}", font_size=40, color=ACCENT).shift(UP * 0.0)
        self.say("To rank the methods, the thesis adds the three sigmas like the sides of a box: square, add, square "
                 "root. A vector sum. For far-fault, seventy three years, method three C b, that gives "
                 f"{sigma_combined(sx, sy, sz):.4f}, exactly the printed value.")
        self.play(Write(e))
        self.play(Write(live))
        self.sync()
        why = para("The combined σ picks the winner. But the confidence level is quoted per direction: the vector sum is "
                   "always bigger than each part, so it would understate the confidence in any one direction.",
                   size=24, color=MUTED, width=11.5).shift(DOWN * 1.6)
        self.say("One subtlety. The combined sigma picks the winner, but confidence is quoted direction by direction. "
                 "Why? A vector sum is always bigger than each of its parts, so it would make every direction look less "
                 "reliable than it is.")
        self.play(FadeIn(why))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.15  The most efficient method in each scenario")
        self.play(FadeIn(hd))
        rows = [[f"{m}\n{s:.4f}" for m, s in TABLE_415[c]] for c in ("x", "y", "z", "combined")]
        tab = _table(rows, ["x", "y", "z", "combined"], SC_NAMES).shift(DOWN * 0.2)
        self.say("Drum roll. Here are the winners, scenario by scenario. Far-fault at seventy three and nine seventy five "
                 "years: three C b. Far-fault at four thousand nine hundred seventy five: one A a, plain old peak ground "
                 "acceleration with Minimum. Near-fault at the two lower levels: three A b. And near-fault at the rare "
                 "level: three C b again.")
        self.play(FadeIn(tab))
        self.sync()
        hl = VGroup(*[SurroundingRectangle(tab.get_cell((5, c + 2)), color=ACCENT, buff=0.02) for c in range(6)])
        self.play(LaggedStart(*[Create(h) for h in hl], lag_ratio=0.2))
        self.sync()
        self.say("Notice something? Every single winner, except the rare far-fault case, is a b method. Remember the "
                 "guess I asked you to keep at the start? The winner ignores the vertical when it sets the scale factor. "
                 "One A a, the exception, is the one that keeps it.")
        hook2 = Text("five of six winners end in b: z left out of the SF", font_size=32, color=ACCENT).to_edge(DOWN, buff=0.6)
        self.play(Write(hook2))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.14  Per direction, the winner can differ (but only a little)")
        self.play(FadeIn(hd))
        rows = [[f"{m}\n{s:.4f}" for m, s in TABLE_414[c]] for c in ("x", "y", "z")]
        tab = _table(rows, ["x", "y", "z"], SC_NAMES, width=11.5).shift(UP * 0.6)
        a1 = TABLE_415["y"][4][1]
        b1 = TABLE_414["y"][4][1]
        a2 = TABLE_415["z"][0][1]
        b2 = TABLE_414["z"][0][1]
        d1 = Text(f"near 975, y:  3Ab {a1} vs best 3Cb {b1}:  ({a1} − {b1}) / {a1} = {100 * (a1 - b1) / a1:.1f}%", font_size=22).shift(DOWN * 1.7)
        d2 = Text(f"far 73, z:  3Cb {a2} vs best 1Ab {b2}:  ({a2} − {b2}) / {a2} = {100 * (a2 - b2) / a2:.0f}%  (the largest gap)",
                  font_size=22, color=ACCENT).shift(DOWN * 2.3)
        self.say("Look direction by direction, and sometimes a different method is best for one component. For "
                 "near-fault nine seventy five, along y, three C b edges out three A b. But by how much? One point six "
                 "percent. The biggest such gap anywhere is thirteen percent, far-fault seventy three, vertical. So the "
                 "overall winners are never far from the best in any direction.")
        self.play(FadeIn(tab))
        self.play(FadeIn(d1))
        self.play(FadeIn(d2))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.16  Confidence level, recomputed with Eq 4.26")
        self.play(FadeIn(hd))
        rows = []
        for c in ("x", "y", "z"):
            r = []
            for _, s in TABLE_415[c]:
                X = confidence(s)
                lab = efficiency_label(X)
                r.append("Inefficient" if lab == "Inefficient" else f"{X:.1f} ({lab})")
            rows.append(r)
        tab = _table(rows, ["x", "y", "z"], SC_NAMES).shift(UP * 0.4)
        self.say("Feed each winner's sigma into our confidence formula, and we rebuild Table four point sixteen. Every "
                 "cell matches the printed table. Everything is efficient, except one: far-fault, rare level, vertical. "
                 "Fifty seven percent. Inefficient.")
        key = Text("H, M, L: high, medium, low efficiency (above 80, 70 to 80, 60 to 70%); below 60% is inefficient", font_size=18, color=MUTED).next_to(tab, DOWN, buff=0.15)
        self.play(FadeIn(tab), FadeIn(key))
        self.sync()
        avgs = VGroup(*[Text(s, font_size=22, color=MUTED) for s in (
            "average confidence:  3Cb 79% (far 73),  3Cb 71% (far 975),  1Aa 65% (far 4,975)",
            "3Ab 84% (near 73),  3Ab 67% (near 975),  3Cb 67% (near 4,975)")]).arrange(DOWN, buff=0.1).shift(DOWN * 2.4)
        self.play(FadeIn(avgs))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.17  Where does 3Cb rank among 16?")
        self.play(FadeIn(hd))
        cols = VGroup()
        for k, col in enumerate(TABLE_417):
            names = [m for m, _ in col]
            g = VGroup(*[Text(m, font_size=20, color=(ACCENT if m == "3Cb" else MUTED), weight=(BOLD if m == "3Cb" else NORMAL))
                         for m in names]).arrange(DOWN, buff=0.06)
            g.add_to_back(Text(SC_NAMES[k], font_size=18, color=BLUE_C if k < 3 else RED_C).next_to(g, UP, buff=0.15))
            cols.add(g)
        cols.arrange(RIGHT, buff=0.9).shift(DOWN * 0.3)
        self.say("Here's the full ranking, all sixteen methods, best at the top. Three C b is highlighted. First, "
                 "first, tenth, second, second, first. Only once does it slip, in the far-fault rare case, and even there "
                 "the whole far-fault field is packed within about point three of each other.")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cols], lag_ratio=0.2), run_time=3)
        self.sync()
        self.clear_all()

        hd = self.headline("The recommendations (Section 4.4, conclusions 1c to 1g)")
        self.play(FadeIn(hd))
        recs = VGroup(*[Text(s, font_size=25) for s in (
            "• far-fault, up to the design level: 3Cb",
            "• near-fault, up to the design level: 3Ab",
            "• near-fault, rare level: 3Cb;  far-fault, rare level: 1Aa",
            "• these also work for uni- and bi-directional analysis (fewer components, less scatter)",
            "• leave the vertical out when finding the SF (then apply it to all three)",
            "• if you pick only one method for everything: 3Cb")]).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        recs.scale_to_fit_width(min(recs.width, 12.6)).shift(DOWN * 0.2)
        recs[-1].set_color(ACCENT)
        recs[-2].set_color(GREEN_C)
        self.say("So, the recommendations. Three C b for far-fault, three A b for near-fault, up to the design level. At "
                 "the rare level, three C b near, one A a far. They also work for one- and two-directional analysis, "
                 "since fewer components only reduce the scatter. Don't use the vertical to find the scale factor. And if "
                 "you want one method for everything, the champion is three C b: spectral acceleration over a range of "
                 "periods, x and y averaged, vertical left out of the rule.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in recs], lag_ratio=0.35), run_time=4)
        self.sync()
        self.clear_all()


# =============================================================================
class C4S11_Fragility(LectureScene):
    def construct(self):
        self.section_title("4.3", "Fragility function", "Multiple Stripes Analysis + Maximum Likelihood")
        self.clear_all()
        self.set_corner("4.3  Fragility function")
        hd = self.headline("From yes/no answers to a smooth curve")
        self.play(FadeIn(hd))
        self.say("We have the scaling method. Now the second half of the risk integral: the fragility curve. The plan: "
                 "scale all forty records to six levels of shaking, from point one g to two point five g of peak ground "
                 "acceleration. Forty times six, two hundred and forty analyses. For each one, Chapter Three's damage "
                 "index gives a simple answer: did the pier collapse? Yes or no.")
        boxes = VGroup(box_label("40 records", BLUE_C, 30, w=3.0, h=1.2), Text("×", font_size=40),
                       box_label("6 PGA levels\n0.1 g to 2.5 g", GREEN_C, 26, w=3.4, h=1.2), Text("=", font_size=40),
                       box_label("240 yes/no\nanswers", ACCENT, 28, w=3.0, h=1.2)).arrange(RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.25))
        self.sync()
        why = para("A yes/no result per analysis is exactly a binomial trial, so binomial Maximum Likelihood is the natural fit. "
                   "That's why the Chapter 3 damage index suits this so well.", size=24, color=ACCENT, width=11.5).shift(DOWN * 1.6)
        self.play(FadeIn(why))
        self.sync()
        self.clear_all()

        # stripes
        hd = self.headline("Multiple Stripes Analysis (made-up data, seeded)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 3, 0.5], [0, 1, 0.2], 8.6, 4.4, "IM (g)", "P(collapse)", 18)
        VGroup(ax, labs).shift(DOWN * 0.5 + LEFT * 1.2)
        levels = np.array([0.25, 0.5, 0.9, 1.3, 1.8, 2.5])
        theta_t, beta_t = 1.2, 0.4
        rng = np.random.default_rng(21)
        n = 40
        xs = rng.binomial(n, fragility(levels, theta_t, beta_t))
        stripes = VGroup()
        for lvl, x in zip(levels, xs):
            col = VGroup()
            for j in range(n):
                hit = j < x
                col.add(Dot(ax.c2p(lvl, 0.03 + 0.023 * j), radius=0.035, color=RED_C if hit else MUTED))
            stripes.add(col)
        self.say("Here's how it looks with some made-up results. Each column is a stripe: forty records, all scaled to "
                 "the same level. Red dots collapsed, grey dots survived. Weak shaking on the left: nearly everyone "
                 "survives. Strong shaking on the right: nearly everyone collapses.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[LaggedStart(*[FadeIn(d) for d in s], lag_ratio=0.02) for s in stripes], lag_ratio=0.3), run_time=4)
        self.sync()
        e427 = MathTex(r"P_{obs}(DS\ge ds\mid im_j)=\frac{x_j}{n_j}", font_size=36).to_corner(UR, buff=0.6).shift(DOWN * 0.8)
        obs = VGroup(*[Dot(ax.c2p(l, x / n), radius=0.09, color=ACCENT) for l, x in zip(levels, xs)])
        self.say("Equation four point twenty seven: at each stripe, the observed probability is just collapses over "
                 "records, x j over n j. Six yellow points.")
        self.play(Write(e427))
        self.play(stripes.animate.set_opacity(0.25), LaggedStart(*[GrowFromCenter(o) for o in obs], lag_ratio=0.2))
        self.sync()
        self.clear_all()

        hd = self.headline("Eq 4.28  Binomial maximum likelihood")
        self.play(FadeIn(hd))
        e428 = MathTex(r"\{\hat\theta,\hat\beta\}=\arg\max_{\theta,\beta}\prod_{j}\binom{n_j}{x_j}\,"
                       r"\Phi\!\Big(\tfrac{\ln(im_j/\theta)}{\beta}\Big)^{x_j}\Big[1-\Phi\!\Big(\tfrac{\ln(im_j/\theta)}{\beta}\Big)\Big]^{n_j-x_j}",
                       font_size=34).shift(UP * 1.9)
        self.say("Now, which smooth curve explains those points best? The fragility is a lognormal curve with a median "
                 "theta and a dispersion beta. For any guess of theta and beta, we can compute the chance of seeing "
                 "exactly our counts at every stripe: that's the binomial probability, multiplied over the stripes. "
                 "Maximum likelihood says: pick the theta and beta that make what we actually saw most likely.")
        self.play(Write(e428), run_time=2.5)
        self.sync()
        ax, labs = plot_axes([0, 3, 0.5], [0, 1, 0.2], 6.0, 3.6, "IM (g)", "P(collapse)", 16)
        VGroup(ax, labs).move_to([-3.3, -1.2, 0])
        obs = VGroup(*[Dot(ax.c2p(l, x / n), radius=0.08, color=ACCENT) for l, x in zip(levels, xs)])
        self.play(Create(ax), FadeIn(labs), FadeIn(obs))
        th = ValueTracker(0.6)

        def ll(theta, beta):
            p = np.clip(fragility(levels, theta, beta), 1e-9, 1 - 1e-9)
            return float(np.sum(xs * np.log(p) + (n - xs) * np.log(1 - p)))

        tgrid = np.linspace(0.5, 2.5, 200)
        llg = np.array([ll(t, 0.4) for t in tgrid])
        ax2, labs2 = plot_axes([0.5, 2.5, 0.5], [0, 1, 0.5], 5.0, 3.0, "θ (β fixed 0.4)", "likelihood (scaled)", 16, numbers=False)
        VGroup(ax2, labs2).move_to([3.6, -1.2, 0])
        Lg = np.exp(llg - llg.max())
        cL = curve(ax2, tgrid, Lg, PURPLE_C)
        fc = always_redraw(lambda: curve(ax, np.linspace(0.02, 3, 200), fragility(np.linspace(0.02, 3, 200), th.get_value(), 0.4), RED_C))
        dot = always_redraw(lambda: Dot(ax2.c2p(th.get_value(), float(np.exp(ll(th.get_value(), 0.4) - llg.max()))), color=RED_C))
        self.say("Watch. I'll slide theta, with beta held at point four. The red curve moves, and on the right, the "
                 "likelihood rises and falls. Too far left, and the curve says the pier is weak, but most records didn't "
                 "break it. Too far right, the opposite. The peak is the best answer.")
        self.play(Create(ax2), FadeIn(labs2), Create(cL))
        self.add(fc, dot)
        self.play(th.animate.set_value(2.3), run_time=2.5)
        theta_h, beta_h = fit_fragility(levels, xs, np.full(len(levels), n))
        self.play(th.animate.set_value(float(tgrid[np.argmax(llg)])), run_time=2)
        self.sync()
        res = Text(f"fitting θ and β together:  θ = {theta_h:.2f} g,  β = {beta_h:.2f}   (I made the data with 1.2 and 0.4)",
                   font_size=22, color=ACCENT).move_to(UP * 1.4)
        self.say(f"Now let both move together, and the computer finds theta {theta_h:.2f} and beta {beta_h:.2f}. I "
                 "generated this data with one point two and point four, and from just two "
                 "hundred and forty yes-or-no answers, it landed close to them. Not bad!")
        self.play(FadeIn(res))
        self.sync()
        self.clear_all()

        hd = self.headline("Only record-to-record variability: a semi-probabilistic study")
        self.play(FadeIn(hd))
        cards = VGroup(
            box_label("β_RTR: record-to-record\nhow differently earthquakes\nof the same IM treat the pier\nincluded", GREEN_C, 24, w=5.6, h=2.4),
            box_label("modelling and material\nuncertainty (concrete strength,\nmodel choices…)\nleft out on purpose", MUTED, 24, w=5.6, h=2.4),
        ).arrange(RIGHT, buff=0.4)
        self.say("One honest caveat. The beta here only captures record-to-record variability: how differently "
                 "earthquakes of the same intensity treat the same pier. Uncertainty in materials and modelling is left "
                 "out, on purpose, which keeps the study semi-probabilistic.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.4))
        self.sync()
        self.clear_all()


# =============================================================================
class C4S12_EfficientIM(LectureScene):
    def construct(self):
        self.section_title("4.3.1", "Efficient intensity measure", "which period should we measure shaking at?")
        self.clear_all()
        self.set_corner("4.3.1  Efficient IM")
        hd = self.headline("The puzzle")
        self.play(FadeIn(hd))
        self.say("Here's a puzzle. Method three C b scales the records over a range of periods. But a fragility curve "
                 "needs one number on its horizontal axis. Spectral acceleration at which period? Pick badly, and the "
                 "collapse points scatter all over, giving a huge beta. Pick well, and they line up neatly. A good "
                 "intensity measure is one that makes beta small. So let's search for it.")
        q = Text("SA(T_eff): which T_eff makes β smallest?", font_size=38, color=ACCENT)
        self.play(Write(q))
        self.sync()
        self.clear_all()

        hd = self.headline("4.3.1.1  Steps i to vii (demo pier: square, T1x = T1y = 0.88 s)")
        self.play(FadeIn(hd))
        steps = VGroup(*[Text(s, font_size=23) for s in (
            "i    choose PGA levels j and their target spectra (Fig 4.21: six levels)",
            "ii   scale the records with method 3Cb (Eq 4.21) to each level (Fig 4.22)",
            "iii  run Tri-NRHA, flag the damage state (Section 3.4), check sufficiency (Eq 4.25)",
            "iv   pick a period Tm; for each scaled record read SAav(Tm) = √(SAx · SAy)  (Eq 4.29)",
            "v    count records x out of n at each SAav; fit θ and β by MLE  (Eq 4.30)",
            "vi   repeat iv and v for every Tm from 0 up to a cut-off Tco",
            "vii  Teff is the Tm with the smallest β  (Eq 4.31)")]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.2)
        steps[-1].set_color(ACCENT)
        self.say("The thesis lays out seven steps, demonstrated on a square pier with a fundamental period of point eight "
                 "eight seconds. Choose the shaking levels. Scale with three C b. Run the analyses and flag collapse. Then "
                 "the search: pick a trial period T m, read each scaled record's spectral acceleration there, fit the "
                 "fragility, note its beta. Repeat for every trial period up to a cut-off. The winner is the period with "
                 "the smallest beta.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in steps], lag_ratio=0.3), run_time=4)
        self.sync()
        self.clear_all()

        hd = self.headline("Eq 4.29  Why a geometric mean of x and y?")
        self.play(FadeIn(hd))
        e = MathTex(r"SA_{av,jk}(T_m)=\sqrt{SA_{jk}(T_m)_x\cdot SA_{jk}(T_m)_y}", font_size=46).shift(UP * 1.4)
        ex = Text("e.g. SAx = 1.0 g, SAy = 0.25 g:  arithmetic mean 0.625 g,  geometric mean 0.5 g", font_size=24, color=MUTED).shift(UP * 0.1)
        self.say("Each record has two horizontal spectra, so the thesis combines them with a geometric mean: the square "
                 "root of the product.")
        self.play(Write(e))
        self.play(FadeIn(ex))
        self.sync()
        self.why("Why the geometric mean rather than the plain average?",
                 ["it's the average of the logarithms: ln SAav = ½(ln SAx + ln SAy)",
                  "fragility works in ln(IM), so the geometric mean fits naturally",
                  "one very strong direction can't drag it up as much"],
                 a_say="Because the geometric mean is the average of the logarithms. Our fragility curve lives in log "
                       "space, so averaging in log space is the natural match. And one very strong direction can't drag "
                       "it up as much as it drags a plain average.")
        self.clear_all()

        hd = self.headline("Figs 4.24 and 4.25  A bad period and the best period")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 3, 0.5], [0, 1.4, 0.2], 6.0, 3.8, "Tm (s)", "β_RTR", 18)
        VGroup(ax, labs).move_to([-3.4, -0.4, 0])
        Tm = np.linspace(0.02, 3.0, 300)
        # sketch: a log-parabola with its minimum at the printed (1.85 s, 0.261) that also passes (0.1 s, 1.266)
        A = (1.266 - 0.261) / np.log(0.1 / 1.85) ** 2
        b = 0.261 + A * np.log(Tm / 1.85) ** 2
        cb = curve(ax, Tm, b, PURPLE_C)
        p1 = Dot(ax.c2p(0.1, 1.266), color=RED_C)
        p2 = Dot(ax.c2p(1.85, 0.261), color=GREEN_C)
        l1 = Text("Tm 0.1 s: β 1.266", font_size=18, color=RED_C).next_to(p1, RIGHT, buff=0.15)
        l2 = Text("Teff 1.85 s: β 0.261", font_size=18, color=GREEN_C).next_to(p2, UP, buff=0.2)
        sk = Text("curve between the printed points: sketch", font_size=16, color=MUTED).next_to(ax, DOWN, buff=0.5)
        self.say("Here's what the search found for the demo pier. At a trial period of point one seconds, beta is a "
                 "whopping one point two six six. The collapse points barely care what the spectral acceleration at "
                 "point one seconds is. But slide along, and beta falls to a minimum of point two six one, at one point "
                 "eight five seconds. Almost five times smaller!")
        self.play(Create(ax), FadeIn(labs), FadeIn(sk))
        self.play(Create(cb), run_time=2.5)
        self.play(FadeIn(p1), FadeIn(l1))
        self.play(FadeIn(p2), FadeIn(l2))
        self.sync()
        ax2, labs2 = plot_axes([0, 3, 1], [0, 1, 0.5], 5.0, 3.6, "SAav (g)", "P(collapse)", 16)
        VGroup(ax2, labs2).move_to([3.7, -0.4, 0])
        x = np.linspace(0.01, 3, 300)
        c1 = curve(ax2, x, fragility(x, 1.212, 1.266), RED_C)
        c2 = curve(ax2, x, fragility(x, 0.381, 0.261), GREEN_C)
        lg = legend([("SAav(0.1 s): θ 1.212, β 1.266", RED_C), ("SAav(1.85 s): θ 0.381, β 0.261", GREEN_C)], 16)
        lg.next_to(ax2.c2p(3, 0.04), UL, buff=0.1)
        self.say("And the two fragility curves, drawn from those printed medians and betas. The red one is a lazy "
                 "slope: it barely tells you anything. The green one is crisp: below point three g almost nothing "
                 "collapses, above half a g almost everything does. Same pier, same analyses. Only the yardstick changed.")
        self.play(Create(ax2), FadeIn(labs2), FadeIn(lg))
        self.play(Create(c1), Create(c2), run_time=2)
        self.sync()
        self.clear_all()

        hd = self.headline("4.3.1.2  Three piers, three answers")
        self.play(FadeIn(hd))
        piers = [("T1 = 0.22 s", "Teff = 0, so PGA", 4.297, 0.279, 6.0, BLUE_C),
                 ("T1 = 0.88 s", "Teff = 1.85 s", 0.381, 0.261, 1.0, GREEN_C),
                 ("T1 = 1.57 s", "Teff = 3.13 s", 0.066, 0.482, 0.2, ORANGE_C)]
        panels = VGroup()
        for k, (t1, te, th, be, xmax, col) in enumerate(piers):
            a, l = plot_axes([0, xmax, xmax / 2], [0, 1, 0.5], 3.4, 2.6, "IM (g)", "", 14)
            g = VGroup(a, l)
            x = np.linspace(xmax / 300, xmax, 200)
            cc = curve(a, x, fragility(x, th, be), col)
            tt = VGroup(Text(t1, font_size=22, color=col), Text(te, font_size=20), Text(f"θ {th}, β {be}", font_size=18, color=MUTED)
                        ).arrange(DOWN, buff=0.06).next_to(a, UP, buff=0.2)
            panels.add(VGroup(g, cc, tt))
        panels.arrange(RIGHT, buff=0.7).shift(DOWN * 0.5)
        self.say("Two more piers. A stiff, short-period one, point two two seconds: its best measure is period zero, "
                 "which is just the peak ground acceleration, with a beta of point two eight. A long-period one, one point "
                 "five seven seconds: best at three point one three seconds, beta point four eight. So for medium and "
                 "long period piers, the best period sits around twice the fundamental period.")
        self.play(LaggedStart(*[FadeIn(p) for p in panels], lag_ratio=0.4), run_time=3)
        self.sync()
        self.why("Why does the best period sit around 2 × T1?",
                 ["by collapse, the pier has cracked, yielded and lost much of its stiffness",
                  "so its period has stretched far past T1, toward 2 × T1",
                  "the 3Cb range only reaches about 1.1 × T1: scaling and fragility need different periods"],
                 a_say="Because by the time a pier collapses, it has cracked, yielded and lost much of its stiffness, so "
                       "its effective period has stretched far beyond T one. The shaking that matters is the shaking at "
                       "that stretched period. The thesis points out that the upper bound in method three C b is only "
                       "about one point one times T one, which it calls a naive picture of the nonlinearity. So: use three "
                       "C b to scale, but search separately for the efficient measure.")
        self.clear_all()

        hd = self.headline("Why Multiple Stripes Analysis was needed")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 1.2, 0.2], [0, 1, 0.5], 8.0, 3.6, "SAav(Teff) (g)", "P_obs", 18)
        VGroup(ax, labs).shift(DOWN * 0.6)
        rng = np.random.default_rng(3)
        ims = np.sort(rng.lognormal(np.log(0.38), 0.6, 60))
        hits = rng.random(60) < fragility(ims, 0.381, 0.261)
        dots = VGroup(*[Dot(ax.c2p(min(v, 1.18), 1.0 if h else 0.0), radius=0.05, color=RED_C if h else MUTED) for v, h in zip(ims, hits)])
        sk = Text("made-up points: each one is a single record", font_size=16, color=MUTED).next_to(ax, DOWN, buff=0.5)
        self.say("One last detail. Once you re-measure every scaled record at T eff, no two records share the same "
                 "intensity anymore. Each point stands alone, so its observed probability is either zero or one. That's "
                 "exactly the situation multiple stripes analysis with maximum likelihood was built for. And it's why "
                 "the thesis uses many records, two hundred and forty, so that record-to-record variability isn't "
                 "missed.")
        self.play(Create(ax), FadeIn(labs), FadeIn(sk))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.02), run_time=2.5)
        x = np.linspace(0.01, 1.2, 200)
        self.play(Create(curve(ax, x, fragility(x, 0.381, 0.261), GREEN_C)))
        self.sync()
        self.clear_all()


# =============================================================================
class C4S13_CutoffAndConclusions(LectureScene):
    def construct(self):
        self.section_title("4.3.1.3", "Cut-off period and record-to-record β", "how far to search, and what β is normal")
        self.clear_all()
        self.set_corner("4.3.1.3  Cut-off period and β")
        hd = self.headline("Fig 4.28  Teff / T1 over 79 piers (15 designed + 64 parametric)")
        self.play(FadeIn(hd))
        nl = NumberLine(x_range=[0, 5, 0.5], length=11, include_numbers=True, font_size=22, color=MUTED).shift(DOWN * 0.6)
        lab = Text("Teff / T1", font_size=22, color=MUTED).next_to(nl, DOWN, buff=0.5)
        band = Rectangle(width=nl.n2p(3)[0] - nl.n2p(1)[0], height=0.6, stroke_width=0, fill_color=GREEN_C, fill_opacity=0.4)
        band.move_to([(nl.n2p(3)[0] + nl.n2p(1)[0]) / 2, nl.get_center()[1] + 0.6, 0])
        bl = Text("usual range 1 to 3", font_size=22, color=GREEN_C).next_to(band, UP, buff=0.1)
        z0 = VGroup(Dot(nl.n2p(0) + UP * 0.6, color=BLUE_C), Text("short piers: 0 (PGA)", font_size=18, color=BLUE_C).next_to(nl.n2p(0) + UP * 0.6, UP, buff=0.4))
        z45 = VGroup(Dot(nl.n2p(4.5) + UP * 0.6, color=RED_C), Text("deliberately poor\ndesign: about 4.5", font_size=18, color=RED_C).next_to(nl.n2p(4.5) + UP * 0.6, UP, buff=0.4))
        sk = Text("summary of the figure, not its data points", font_size=16, color=MUTED).to_edge(DOWN, buff=0.4)
        self.say("How far should the search go? The thesis repeated it on seventy nine piers: fifteen designed ones, and "
                 "sixty four from the parametric study in Chapter Five. Short-period piers give zero, meaning peak ground "
                 "acceleration. A few deliberately poor designs give about four and a half. Everyone else lands between "
                 "one and three times T one.")
        self.play(Create(nl), FadeIn(lab), FadeIn(sk))
        self.play(FadeIn(band), FadeIn(bl))
        self.play(FadeIn(z0), FadeIn(z45))
        self.sync()
        rule = VGroup(Text("so search up to Tco ≥ 3 T1, recommended 5 T1", font_size=28, color=ACCENT),
                      Text("this study: longest T1 = 1.57 s, 3 × 1.57 = 4.71 s, so Tco = 5 s", font_size=24)).arrange(DOWN, buff=0.15).to_edge(UP, buff=1.2)
        self.say("So the cut-off should be at least three times T one, and five times is recommended, so you never miss "
                 "the true minimum. Across all the piers in the thesis, the longest period is one point five seven "
                 "seconds. Three times that is four point seven one, so the thesis searches up to five seconds.")
        self.play(FadeIn(rule))
        self.sync()
        self.clear_all()

        hd = self.headline("Fig 4.29  What β is normal for a bridge pier?")
        self.play(FadeIn(hd))
        nl = NumberLine(x_range=[0, 1.5, 0.1], length=11.5, include_numbers=True, font_size=20, color=MUTED,
                        numbers_to_include=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4]).shift(DOWN * 1.2)
        lab = Text("β_RTR at Teff", font_size=22, color=MUTED).next_to(nl, DOWN, buff=0.5)
        main = Rectangle(width=nl.n2p(0.40)[0] - nl.n2p(0.18)[0], height=0.5, stroke_width=0, fill_color=GREEN_C, fill_opacity=0.45)
        main.move_to([(nl.n2p(0.40)[0] + nl.n2p(0.18)[0]) / 2, nl.get_center()[1] + 0.5, 0])
        mean = VGroup(DashedLine(nl.n2p(0.26) + UP * 0.2, nl.n2p(0.26) + UP * 1.2, color=ACCENT),
                      Text("mean 0.26", font_size=20, color=ACCENT).next_to(nl.n2p(0.26) + UP * 1.1, LEFT, buff=0.1))
        bld = Rectangle(width=nl.n2p(0.40)[0] - nl.n2p(0.35)[0], height=0.5, stroke_width=2, stroke_color=PURPLE_C, fill_opacity=0)
        bld.move_to([(nl.n2p(0.40)[0] + nl.n2p(0.35)[0]) / 2, nl.get_center()[1] + 1.15, 0])
        bldl = Text("buildings: 0.35 to 0.40\n(FEMA P695 and others)", font_size=18, color=PURPLE_C).next_to(bld, RIGHT, buff=0.15)
        odd = VGroup(*[Dot(nl.n2p(v) + UP * 0.5, color=RED_C) for v in (0.02, 0.6, 0.9, 1.4)])
        oddl = Text("odd ones: very deformable (up to 0.6), or so robust they\nhardly collapsed (near 0, 0.9, 1.4)", font_size=18,
                    color=RED_C).next_to(nl.n2p(1.0) + UP * 0.5, UP, buff=1.05)
        self.say("And how big is the best beta, usually? For most piers, between point one eight and point four, with an "
                 "average of point two six. A few very deformable piers reach point six. And a handful sit at strange "
                 "values, near zero, or point nine, or one point four. Those piers were so robust that they hardly ever "
                 "collapsed.")
        self.play(Create(nl), FadeIn(lab))
        self.play(FadeIn(main), FadeIn(mean))
        self.play(FadeIn(odd), FadeIn(oddl))
        self.sync()
        self.why("Why would a pier that rarely collapses give a weird β?",
                 ["MLE learns the slope of the curve from the stripes where some collapse and some don't",
                  "if almost every answer is 'no', there's nothing to pin the slope",
                  "β can then run off to almost anything: near 0, or very large"],
                 a_say="Because maximum likelihood learns the steepness of the curve from the cases where some records "
                       "collapse and some don't. If nearly every answer is no, there's almost nothing to learn the slope "
                       "from, and beta can run off to almost anything.")
        self.say("Those piers aren't realistic designs anyway, so the thesis sets the acceptable range for single-column "
                 "piers at point two to point four. For comparison, buildings typically come out at point three five to "
                 "point four. A pier behaves like a single mass on a stick, simpler than a building, so a slightly smaller "
                 "beta makes sense. And it's a good sign that the record selection and scaling did their job.")
        self.play(FadeIn(bld), FadeIn(bldl))
        acc = Text("acceptable for single-column RC piers: 0.2 to 0.4", font_size=26, color=GREEN_C).to_edge(UP, buff=1.2)
        self.play(FadeIn(acc))
        self.sync()
        self.clear_all()

        hd = self.headline("Figs 4.30, 4.31  One more observation: near-fault spectra")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 4, 1], [0, 3, 1], 8.0, 4.0, "T (s)", "84th percentile SA (g)", 18, numbers=False)
        VGroup(ax, labs).shift(DOWN * 0.5)
        T = np.linspace(0.02, 4, 300)
        far = 2.2 * np.exp(-((np.log(T / 0.25)) ** 2) / 1.0) + 0.15
        near = 2.3 * np.exp(-((np.log(T / 0.35)) ** 2) / 1.6) + 0.6 * np.exp(-((T - 1.6) / 1.2) ** 2) + 0.2
        cf = curve(ax, T, far, BLUE_C)
        cn = curve(ax, T, near, RED_C)
        lg = legend([("far-fault", BLUE_C), ("near-fault", RED_C)], 20).to_corner(UR, buff=0.6).shift(DOWN * 1.1)
        sk = Text("shapes sketched from the thesis's description", font_size=16, color=MUTED).next_to(ax, DOWN, buff=0.35)
        self.say("And one extra observation, about the eighty-fourth percentile spectra of the records. Near-fault motions "
                 "carry much more energy at long periods, that's the directivity pulse at work. And their vertical spectra "
                 "show how large near-fault vertical accelerations can be. Which is exactly why this thesis insists on "
                 "tri-directional analysis.")
        self.play(Create(ax), FadeIn(labs), FadeIn(sk), FadeIn(lg))
        self.play(Create(cf), Create(cn), run_time=2.5)
        self.sync()
        self.clear_all()

        hd = self.headline("Section 4.4  Conclusions")
        self.play(FadeIn(hd))
        cons = VGroup(*[Text(s, font_size=23) for s in (
            "1a  every scaling method loses efficiency as the shaking gets stronger",
            "1b  the method matters much more for near-fault than far-fault records",
            "1c-d  3Cb far / 3Ab near up to the design level; 3Cb near and 1Aa far at 4,975 yr",
            "1e  the same methods suit uni- and bi-directional analysis",
            "1f  leave the vertical out when finding the scale factor",
            "1g  one method for everything: 3Cb",
            "2a  efficient IM: PGA for short piers, SA at 2 to 3 × T1 for long ones",
            "2b  β_RTR for collapse: 0.2 to 0.4, mean 0.26",
            "3a  near-fault: big long-period and vertical demands, so use Tri-NRHA")]).arrange(DOWN, aligned_edge=LEFT, buff=0.17).shift(DOWN * 0.2)
        for k in (5, 7):
            cons[k].set_color(ACCENT)
        self.say("Let's gather the conclusions. Every method gets less efficient as shaking grows. The method matters "
                 "most for near-fault records. Three C b and three A b are the winners up to the design level, and the "
                 "same methods work for one- and two-directional analysis. Leave the vertical out of the scale factor. "
                 "If you only use one method, use three C b. For the intensity measure, peak ground acceleration for "
                 "short piers, and spectral acceleration at two to three times the period for long ones. And a healthy "
                 "beta for collapse sits between point two and point four.")
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cons], lag_ratio=0.3), run_time=5)
        self.sync()
        self.check("A pier that almost never collapses gives a fitted beta of 0.02. Do you trust it?",
                   ["No. With almost every stripe answering 'no collapse', there is nothing to pin the slope,",
                    "so beta can run off to almost anything. 0.2 to 0.4 is normal for single-column piers."],
                   q_say="Check your understanding. A pier that almost never collapses gives a fitted beta of zero point "
                         "zero two. Would you trust that?",
                   a_say="No. Maximum likelihood learns the slope from stripes where some records collapse and some don't. "
                         "If almost every answer is no, there's nothing to pin it. For single-column piers, expect "
                         "something between zero point two and zero point four.")
        self.recap(["Hazard (Eq 4.2) × fragility (MSA + MLE) → absolute risk (Eq 4.1)",
                    "Scale with 3Cb, z left out of the SF, applied to all three components",
                    "Measure the shaking at SAav(Teff), searched up to 5 × T1",
                    "β_RTR of 0.2 to 0.4 is normal for single-column piers"],
                   "And the whole chapter in four lines. Risk is hazard times fragility. Scale the records with three C b, "
                   "leaving the vertical out of the factor. Measure shaking at the efficient period. And expect a beta "
                   "between point two and point four. Now we have every tool we need. In Chapter Five, we put them to "
                   "work: designing piers so that every one of them carries the same risk. That's the uniform risk idea, "
                   "and it's where this thesis gets really exciting. See you there!")
