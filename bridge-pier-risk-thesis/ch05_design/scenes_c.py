"""Chapter 5, part C: from a compass to a code.

C5S11  5.2.1  Steepest descent (Eq 5.6), the revision factor (Eq 5.7), the N-VI revision,
              the decision rule #8(a) to (c) and the updated flowchart (Figure 5.6)
C5S12  5.2.2  The prescriptive strategy: design charts (Figure 5.5), Table 5.7, the N-VI pier
              with no iteration, and where Table 5.7 really comes from (0.85 x Rco,MA)
C5S13  5.3    Design recommendations for Indian bridges: Figure 5.7, the band charts of
              Figures 5.8 to 5.12 and Tables 5.8 to 5.22 for every zone and category,
              the compensatory behaviour and the buckling / crushing balance, two table notes
C5S14  5.4    IRC 112 (Eq 5.8) against the proposed minimum ties (Figures 5.13 to 5.17), trends (1) to (4)
C5S15  5.5    Conclusions (1)(a) to (g), (2)(a) to (c), (3)(a) to (d), recap and the bridge to Chapter 6

Everything numeric is computed live from common/design.py (the printed coefficients and
tables), so if you correct a value there, the scenes follow.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, legend  # noqa: E402
from ch05_design.viz import risk_map, band_map, level_curve  # noqa: E402

ORANGE_C = "#ff9f43"
CAT_COL = {"Normal": BLUE_C, "Important": ORANGE_C, "Critical": RED_C}


def design_plane(w=6.4, h=4.4, size=18):
    """Axes for the (rhoL, rhoT) design plane in % (rhoL 1 to 4 across, rhoT 0.2 to 1.2 up)."""
    return plot_axes([1, 4, 0.5], [0.2, 1.2, 0.2], w, h, "ρL (%)", "ρT (%)", size)


def mini_plane(w=2.2, h=1.5, size=13):
    """A small design plane with only its end ticks, for grids of charts."""
    return plot_axes([1, 4, 1], [0.2, 1.2, 0.5], w, h, "", "", size,
                     xticks=[(1, "1"), (4, "4")], yticks=[(0.2, "0.2"), (1.2, "1.2")], tick_size=12)


def flow_box(text, color, w=5.6, h=0.6, size=22):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, fill_color=color, fill_opacity=0.12)
    t = Text(text, font_size=size, color=INK)
    if t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    return VGroup(b, t.move_to(b))


def tmin_color(v):
    """Colour for a minimum tie ratio (%): light at the 0.2 % floor, deep at the 1.2 % cap; grey for '-'."""
    if v is None:
        return "#3a3f4b"
    f = min(max((v - 0.2) / 1.0, 0.0), 1.0)
    return interpolate_color(ManimColor("#d9f2e1"), ManimColor("#1f6f8b"), f)


# =============================================================================
class C5S11_SteepestDescent(LectureScene):
    def construct(self):
        self.section_title("5.2.1", "Which way is downhill?", "Eqs 5.6 and 5.7: steepest descent and the revision factor")
        self.clear_all()
        self.set_corner("5.2.1  Steepest descent")

        # --- the foggy hill: a one-dimensional picture of what a gradient tells you
        hd = self.headline("Lost on a foggy hill? Feel the slope under your boots")
        self.play(FadeIn(hd))
        hill = ParametricFunction(lambda t: np.array([t, 0.9 * np.cos(0.9 * t) + 0.25 * t - 0.6, 0]),
                                  t_range=[-5.5, 5.5], color=PURPLE_C, stroke_width=5)
        x0 = -1.4
        y0 = 0.9 * np.cos(0.9 * x0) + 0.25 * x0 - 0.6
        hiker = Dot([x0, y0 + 0.15, 0], radius=0.14, color=ACCENT)
        slope = -0.81 * np.sin(0.9 * x0) + 0.25
        dirn = np.array([1.0, slope, 0]) * (-1 if slope > 0 else 1)
        dirn = dirn / np.linalg.norm(dirn)
        arr = Arrow(hiker.get_center(), hiker.get_center() + 1.6 * dirn, buff=0.05, color=GREEN_C, stroke_width=6)
        fog = Text("you can't see the valley, only the ground under you", font_size=24, color=MUTED).to_edge(DOWN, buff=1.0)
        self.say("Picture this. You're on a hill in thick fog. You want to get down, but you can't see the valley. What "
                 "do you do? You feel the ground under your boots, and step the way it tilts down most steeply. That's "
                 "it. That's the whole idea of steepest descent.")
        self.play(Create(hill), FadeIn(hiker), FadeIn(fog))
        self.play(GrowArrow(arr))
        self.sync()
        self.say("Our hill is the risk surface from Equation five point two. Our boots are at the current design. And "
                 "the tilt under our feet is the gradient from the last scene. Downhill means lower risk.")
        self.play(hiker.animate.move_to(hiker.get_center() + 1.4 * dirn), run_time=1.5)
        self.sync()
        self.clear_all()

        # --- Eq 5.6 on the real surface (zone VI, P = 0.05)
        hd = self.headline("Equation 5.6: the unit vector of steepest descent")
        self.play(FadeIn(hd))
        e56 = MathTex(r"\hat{d}=\frac{-\nabla R^{emp}_{co,pier}}{\lVert\nabla R^{emp}_{co,pier}\rVert}"
                      r"=\frac{\left(-\dfrac{\partial R^{emp}}{\partial\rho_L^N},\;-\dfrac{\partial R^{emp}}{\partial\rho_T^N}\right)}"
                      r"{\sqrt{\left(\dfrac{\partial R^{emp}}{\partial\rho_L^N}\right)^2+\left(\dfrac{\partial R^{emp}}{\partial\rho_T^N}\right)^2}}",
                      font_size=40).next_to(hd, DOWN, buff=0.35)
        self.say("Equation five point six. Take the negative gradient, the downhill direction, and divide it by its own "
                 "length. What's left is an arrow of length one: pure direction, no size. A compass needle, not a ruler.")
        self.play(Write(e56))
        self.sync()
        self.play(e56.animate.scale_to_fit_width(5.6).to_edge(LEFT, buff=0.4).shift(DOWN * 0.2))
        ax, labs = design_plane(5.8, 4.0, 16)
        VGroup(ax, labs).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.7)
        rm = risk_map(ax, "VI", 0.05, 30, 25, opacity=0.8)
        ceil = level_curve(ax, "VI", 0.05, RCO_MA["Normal"], color=ACCENT, width=4)
        floor = level_curve(ax, "VI", 0.05, RCO_T["Normal"], color=GREEN_C, width=4)
        p0 = Dot(ax.c2p(1.5, 0.45), radius=0.1, color=WHITE)
        p0l = Text("N-VI now", font_size=18).next_to(p0, DOWN, buff=0.1)
        self.say("Here's the surface for zone six at P equals zero point zero five, colour for risk. The amber line is the "
                 "ceiling for Normal bridges, zero point seven five percent. The green line is the floor. Our N-V-I pier "
                 "sits down here, at one point five and zero point four five percent: above the ceiling.")
        self.play(Create(ax), FadeIn(labs), FadeIn(rm))
        self.play(Create(ceil), Create(floor), FadeIn(p0), FadeIn(p0l))
        self.sync()
        ud = unit_descent(1.5, 0.45, "VI", 0.05)
        tip = ax.c2p(1.5 + 1.0 * ud[0] * NF_L, 0.45 + 1.0 * ud[1] * NF_T)
        da = Arrow(p0.get_center(), tip, buff=0.05, color=WHITE, stroke_width=6, max_tip_length_to_length_ratio=0.18)
        res = VGroup(MathTex(r"(\rho_L^N,\rho_T^N)=(1.50,\;2.25)", font_size=30),
                     MathTex(rf"\hat d=({ud[0]:.2f},\;{ud[1]:.2f})", font_size=34, color=ACCENT)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(e56, DOWN, buff=0.5).align_to(e56, LEFT)
        self.say(f"In normalised units, the pier sits at one point five and two point two five, because zero point four "
                 f"five divided by zero point two is two point two five. Plug in the coefficients, and the compass needle "
                 f"points to zero point {round(ud[0] * 100):d} along the vertical steel, and zero point {round(ud[1] * 100):d} "
                 f"along the ties. More ties than bars, but both. That's the arrow the thesis highlights in Figure five "
                 f"point four b.")
        self.play(GrowArrow(da), FadeIn(res))
        self.sync()

        self.why("Why normalise before taking the direction?",
                 ["one percent of ties is a huge change; one percent of bars is a modest one",
                  "ties live in 0.2 to 1.2 %, bars in 1 to 4 %: the ranges differ by about five",
                  "dividing ρT by NF_T = 0.2 puts both knobs on the same footing",
                  "without it, the raw arrow would scream 'all ties!' just because the units are small"],
                 a_say="Because a percent isn't a percent. Adding one percent of ties would be enormous, more than doubling "
                       "a typical amount. Adding one percent of vertical bars is a modest step. The ties live between zero "
                       "point two and one point two, the bars between one and four. Dividing the ties by zero point two "
                       "puts the two knobs on the same footing. Skip that, and the raw arrow would shout 'all ties!', just "
                       "because the tie numbers are small.")
        self.clear_all()

        # --- Eq 5.7, the revision factor
        hd = self.headline("Equation 5.7: the revision factor, the compass as a number")
        self.play(FadeIn(hd))
        e57 = MathTex(r"RF=\frac{\rho_{L,rev}}{\rho_{T,rev}}=\frac{NF_L}{NF_T}\cdot"
                      r"\frac{-\partial R^{emp}/\partial\rho_L^N}{-\partial R^{emp}/\partial\rho_T^N}", font_size=40
                      ).next_to(hd, DOWN, buff=0.5)
        self.say("A designer doesn't want an arrow on a chart. They want a number. So Equation five point seven turns the "
                 "arrow into a ratio: the revision factor. It's the slope along the bars over the slope along the ties, "
                 "converted back to real percent by the two normalising factors.")
        self.play(Write(e57))
        self.sync()
        rf = revision_factor(1.5, 0.45, "VI", 0.05)
        nums = VGroup(Text(f"from the printed coefficients:  RF = {rf:.2f}", font_size=26, color=ACCENT),
                      Text(f"the thesis prints:  RF = {NVI_PRINTED['RF']:.2f}", font_size=26),
                      Text("ρL: 1.5 → 1.8 %   so   ρT = 1.8 / 3.25 = 0.55 %", font_size=28, color=GREEN_C, weight=BOLD)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(e57, DOWN, buff=0.6)
        self.say(f"For N-V-I, I get {rf:.2f} from the printed coefficients. The thesis prints three point two five. Close "
                 f"enough to make the same call. So the recipe says: if you push the vertical steel up to one point eight "
                 f"percent, take the ties to one point eight divided by three point two five. That's zero point five five "
                 f"percent.")
        self.play(LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.5))
        self.sync()
        note = para("Detective note: strictly, the gradient gives the direction of a small step. The thesis uses RF as the "
                    "ratio of the new amounts. For this pier the two agree, because the old ratio 1.5 / 0.45 = 3.33 "
                    "already matches RF.", size=19, color=MUTED, width=11.5).to_edge(DOWN, buff=0.6)
        self.say("A little detective note for the careful viewer. Strictly speaking, a gradient tells you the direction of "
                 "a small step. The thesis uses the revision factor as the ratio of the new totals instead. Here that "
                 "makes no difference, because the pier's old ratio, one point five over zero point four five, is "
                 "three point three three already. Lucky! On another pier you might want to check both.")
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()

        # --- the result of the one-shot revision
        hd = self.headline("One revision, straight into the band")
        self.play(FadeIn(hd))
        th = Rectangle(width=0.6, height=4.4, stroke_color=INK).shift(LEFT * 4.6 + DOWN * 0.4)

        def ypos(r):
            return th.get_bottom()[1] + 4.4 * r / 1.2

        band = Rectangle(width=0.6, height=ypos(0.75) - ypos(0.38), fill_color=GREEN_C, fill_opacity=0.5,
                         stroke_width=0).move_to([th.get_x(), (ypos(0.75) + ypos(0.38)) / 2, 0])
        bl = VGroup(Text("0.75 %  ceiling", font_size=20, color=ACCENT).move_to([th.get_right()[0] + 1.3, ypos(0.75), 0]),
                    Text("0.38 %  floor", font_size=20, color=GREEN_C).move_to([th.get_right()[0] + 1.2, ypos(0.38), 0]))
        mk = Triangle(color=RED_C, fill_opacity=1).scale(0.15).rotate(-PI / 2).move_to([th.get_left()[0] - 0.25, ypos(1.06), 0])
        mt = Text("1.06 %", font_size=24, color=RED_C).next_to(mk, LEFT, buff=0.1)
        self.play(Create(th), FadeIn(band), FadeIn(bl), FadeIn(mk), FadeIn(mt))
        r_new = float(r_emp(1.8, 0.55, "VI", 0.05))
        facts = VGroup(Text("design: P = 0.05, ρL = 1.8 %, ρT = 0.55 %", font_size=26),
                       Text("analysis (Tri-NRHA): 1.06 % → 0.40 %", font_size=26, color=GREEN_C, weight=BOLD),
                       Text(f"the formula alone predicts {r_new:.2f} %, also inside", font_size=22, color=MUTED),
                       Text("compare: guessing took two laps (Scene 7)", font_size=22, color=MUTED)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.2)
        self.say(f"And the result? The thesis re-runs the full analysis on the revised pier, and the risk drops from one "
                 f"point zero six to zero point four zero percent. Inside the band, on the very first revision. The fitted "
                 f"formula on its own would have guessed {r_new:.2f}: a bit higher, but also inside. Remember, by "
                 f"guessing, we needed two full laps. The compass got there in one.")
        self.play(mk.animate.move_to([mk.get_x(), ypos(0.40), 0]),
                  Transform(mt, Text("0.40 %", font_size=24, color=GREEN_C).move_to([mt.get_x(), ypos(0.40), 0])),
                  LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.4), run_time=2)
        self.sync()
        self.clear_all()

        # --- the decision rule #8(a) to (c)
        hd = self.headline("Step 8, upgraded: which knob, and how much?")
        self.play(FadeIn(hd))
        top = flow_box("#8(a)  compute S_L and S_T over Ω (Eqs 5.4, 5.5)", ACCENT, w=7.6)
        top.shift(UP * 1.6)
        brs = VGroup(flow_box("S_L ≈ 0 ?  →  revise only ρT", GREEN_C, w=4.0, size=19),
                     flow_box("S_T ≈ 0 ?  →  revise only ρL", BLUE_C, w=4.0, size=19),
                     flow_box("both away from 0  →  both", ORANGE_C, w=4.0, size=19)
                     ).arrange(RIGHT, buff=0.35).shift(DOWN * 0.1)
        sub = flow_box("#8(b)  direction d̂ (Eq 5.6)  or  ratio RF (Eq 5.7)", ORANGE_C, w=6.8, size=19)
        sub.next_to(brs[2], DOWN, buff=0.5).align_to(brs[2], RIGHT)
        fin = flow_box("#8(c)  revise both, keeping the ratio", ORANGE_C, w=6.0, size=19).next_to(sub, DOWN, buff=0.35).align_to(sub, RIGHT)
        arrs = VGroup(*[Arrow(top.get_bottom(), b.get_top(), buff=0.05, stroke_width=3, color=MUTED) for b in brs],
                      Arrow(brs[2].get_bottom(), sub.get_top(), buff=0.05, stroke_width=3, color=MUTED),
                      Arrow(sub.get_bottom(), fin.get_top(), buff=0.05, stroke_width=3, color=MUTED))
        self.say("So here's how step eight grows up. Eight a: work out the two average sensitivities over the box "
                 "around your design.")
        self.play(FadeIn(top))
        self.sync()
        self.say("Then three branches. If the vertical-steel sensitivity is about zero, the bars aren't helping, so "
                 "revise only the ties. If the tie sensitivity is about zero, revise only the bars. That's the stocky "
                 "pier from the last scene. And if both matter, like our N-V-I, revise both together.")
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(b)) for a, b in zip(arrs[:3], brs)], lag_ratio=0.5))
        self.sync()
        self.say("For the both branch, eight b: get the direction from the unit vector, or the ratio from the revision "
                 "factor. And eight c: change both reinforcements, keeping that ratio. Then go back and check the risk "
                 "again.")
        self.play(GrowArrow(arrs[3]), FadeIn(sub))
        self.play(GrowArrow(arrs[4]), FadeIn(fin))
        self.sync()
        self.why("Why check the risk again after a revision? Isn't the formula enough?",
                 ["the formula is a smooth fit: R² is about 0.78, not 1",
                  "the real risk jumps around a little (Section 5.1.1.2's abruptness)",
                  "and the slope twists as you move, so the compass is only good near where you stand"],
                 a_say="Because the formula is a smooth fit, with R squared around zero point seven eight, not one. The "
                       "real risk jumps around a bit, we saw that with zone five. And the slope twists as you move, so "
                       "the compass is only truly right near where you're standing. Take the step, then look again. Like "
                       "the hiker.")
        self.clear_all()

        # --- Figure 5.6: the updated flowchart
        hd = self.headline("Figure 5.6: the procedure with the compass built in")
        self.play(FadeIn(hd))
        chain = VGroup(flow_box("#1  zone and hazard curve", PURPLE_C, w=7.2),
                       flow_box("#2  category: Rco,MA and Rco,T", ACCENT, w=7.2),
                       flow_box("#3  pick P from the charts, design, apply ρ minimums", BLUE_C, w=7.2),
                       flow_box("#4 to #7  records, Uni-NSA, Tri-NRHA, fragility, Rco,pier", GREEN_C, w=7.2),
                       flow_box("#8  Rco,T ≤ Rco,pier ≤ Rco,MA ?", ORANGE_C, w=7.2)
                       ).arrange(DOWN, buff=0.3).shift(LEFT * 2.4 + DOWN * 0.3)
        ch_arr = VGroup(*[Arrow(chain[k].get_bottom(), chain[k + 1].get_top(), buff=0.02, stroke_width=2,
                                max_tip_length_to_length_ratio=0.5, color=MUTED) for k in range(4)])
        stop = flow_box("YES: STOP", GREEN_C, w=2.6).next_to(chain[4], RIGHT, buff=0.8)
        rev = flow_box("NO: #8(a) to (c), revise", ORANGE_C, w=3.8).next_to(chain[3], RIGHT, buff=0.8).shift(UP * 0.45)
        a_stop = Arrow(chain[4].get_right(), stop.get_left(), buff=0.05, stroke_width=3, color=GREEN_C)
        a_rev = Arrow(chain[4].get_right() + UP * 0.15, rev.get_bottom(), buff=0.05, stroke_width=3, color=ORANGE_C)
        loop = Arrow(rev.get_left(), chain[3].get_right() + UP * 0.1, buff=0.05, color=ORANGE_C, stroke_width=3)  # back to #4
        self.say("Put it all together and you get Figure five point six. Zone and hazard. Category and its band. Step "
                 "three now starts with a design chart, so your first guess is already a good one. Then the analyses, "
                 "and the check.")
        self.play(LaggedStart(*[FadeIn(c) for c in chain], lag_ratio=0.25), LaggedStart(*[GrowArrow(a) for a in ch_arr], lag_ratio=0.25))
        self.sync()
        self.say("If it's inside the band, stop. If not, the compass tells you exactly which knob and by how much, and "
                 "you loop back for one more round of analyses. Ideally, zero or one loop. That's the whole point: "
                 "risk-based design that a real office could actually afford to run. And the thesis says it works "
                 "for any performance level, not just collapse.")
        self.play(GrowArrow(a_stop), FadeIn(stop), GrowArrow(a_rev), FadeIn(rev))
        self.play(GrowArrow(loop))
        self.sync()
        self.clear_all()


# =============================================================================
class C5S12_Prescriptive(LectureScene):
    def construct(self):
        self.section_title("5.2.2", "Skip the guessing entirely", "The prescriptive strategy: Figure 5.5 and Table 5.7")
        self.clear_all()
        self.set_corner("5.2.2  Prescriptive strategy")

        hd = self.headline("What if the very first guess were already good?")
        self.play(FadeIn(hd))
        txt = VGroup(Text("the analytical strategy cuts the laps", font_size=28),
                     Text("but a wild first guess still lands anywhere", font_size=28),
                     Text("so: hand the designer charts and tables up front", font_size=28, color=ACCENT, weight=BOLD)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        self.say("The compass is great, but it still needs a starting point. If your first design is wild, the first "
                 "risk can land anywhere, far outside the band. So the thesis adds a second strategy, built for writing "
                 "into a code: give the designer charts and tables up front, so the first guess is already safe. They "
                 "call it the prescriptive strategy.")
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in txt], lag_ratio=0.5))
        self.sync()
        self.clear_all()

        # --- Figure 5.5: band charts for Normal, zone VI, four P values
        hd = self.headline("Figure 5.5: where a Normal pier in zone VI is acceptable")
        self.play(FadeIn(hd))
        panels = VGroup()
        for p in P_LEVELS:
            ax, labs = design_plane(4.6, 2.5, 14)
            bm = band_map(ax, "VI", p, "Normal", 24, 20)
            lc = level_curve(ax, "VI", p, RCO_MA["Normal"], color=ACCENT, width=3)
            ttl = Text(f"P = {p}", font_size=22, color=ACCENT).next_to(ax, UP, buff=0.12)
            panels.add(VGroup(bm, ax, labs, lc, ttl))
        panels.arrange_in_grid(2, 2, buff=(0.9, 0.5))
        panels.scale_to_fit_height(5.3).move_to(DOWN * 0.2)
        key = VGroup(*[VGroup(Square(0.25, fill_color=c, fill_opacity=o, stroke_width=0), Text(t, font_size=18, color=MUTED)
                              ).arrange(RIGHT, buff=0.12)
                       for c, o, t in ((RED_C, 0.4, "above the ceiling"), (GREEN_C, 0.85, "in the band"),
                                       (BLUE_C, 0.5, "below the floor (safe, maybe wasteful)"))]
                     ).arrange(RIGHT, buff=0.5).to_edge(DOWN, buff=0.5).shift(RIGHT * 0.6)
        self.say("Here's Figure five point five. Four charts, one per axial stress ratio, for a Normal bridge in zone "
                 "six. Across, vertical steel from one to four percent. Up, ties from zero point two to one point two. "
                 "Green is the sweet spot, inside the band. Blue is below the floor: perfectly safe, just more than you "
                 "needed. Red is too risky.")
        self.play(LaggedStart(*[FadeIn(pn) for pn in panels], lag_ratio=0.3), FadeIn(key), run_time=3)
        self.sync()
        hl02 = SurroundingRectangle(panels[0], color=BLUE_C, buff=0.08)
        self.say("Read them like a map. At zero point zero two, a really stocky pier, it's blue almost everywhere. Even the "
                 "minimum steel is plenty. Safe, but you've built a fat pier you didn't need. Not economic.")
        self.play(Create(hl02))
        self.sync()
        hl15 = SurroundingRectangle(panels[3], color=RED_C, buff=0.08)
        self.say("At zero point one five, a slim, heavily squeezed pier, it's red everywhere. Even four percent bars and "
                 "one point two percent ties can't save it. So in zone six, don't even start there.")
        self.play(ReplacementTransform(hl02, hl15))
        self.sync()
        hl05 = SurroundingRectangle(panels[1], color=GREEN_C, buff=0.08)
        self.say("The middle charts are where the real choices live, with a green ribbon running across. Pick your "
                 "proportions so you land on it. The thesis stresses the ceiling and floor here are just for "
                 "demonstration, but the method is general.")
        self.play(ReplacementTransform(hl15, hl05))
        self.sync()
        self.clear_all()

        # --- Table 5.7
        hd = self.headline("Table 5.7: the minimum ties ρT,min (%), Normal bridges, zone VI")
        self.play(FadeIn(hd))
        cols = L_GRID
        grid = VGroup()
        head = VGroup(Text("ρL →", font_size=19, color=MUTED), *[Text(f"{L:.1f}", font_size=19, color=MUTED) for L in cols])
        grid.add(head)
        for p in P_LEVELS:
            row = TMIN[("Normal", "VI")][p]
            grid.add(VGroup(Text(f"P {p}", font_size=19, color=ACCENT),
                            *[Text("-" if v is None else f"{v:.2f}", font_size=19, color=INK if v is not None else MUTED) for v in row]))
        for i, r in enumerate(grid):
            for j, c in enumerate(r):
                c.move_to([-6.25 + 0.78 * j, 1.5 - 0.66 * i, 0])
        self.say("To go with each chart, a table. For each axial ratio and each amount of vertical steel, the least ties "
                 "you must provide. Read across the zero point zero five row: the more vertical steel, the fewer ties "
                 "you need. Bars and ties share the work.")
        self.play(LaggedStart(*[FadeIn(r) for r in grid], lag_ratio=0.25))
        self.sync()
        dash = Text("'-'  means more than 1.2 %: not a sensible minimum to start a design with", font_size=22,
                    color=MUTED).to_edge(DOWN, buff=1.2)
        self.say("And the dashes? They mean the required ties would be more than one point two percent. That's not a "
                 "sensible minimum to start from, so the table just says: don't. Notice the whole zero point one five "
                 "row is dashes, matching the all-red chart.")
        self.play(FadeIn(dash))
        self.sync()
        # N-VI with no iteration
        c14 = SurroundingRectangle(VGroup(grid[2][3], grid[2][4]), color=GREEN_C, buff=0.06)
        v = tmin("Normal", "VI", 0.05, 1.5)
        res = VGroup(Text(f"N-VI: P = 0.05, ρL = 1.5 %  →  ρT,min = (0.58 + 0.56) / 2 = {v:.2f} %", font_size=26, color=GREEN_C),
                     Text("analysis: Rco,pier = 0.73 %, inside the band on lap one (was 1.06 %)", font_size=26, weight=BOLD)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.45)
        self.say(f"Now our hero, the N-V-I pier. The chart says zero point zero five is a fine axial ratio, so keep the "
                 f"dimensions. The ordinary design gave one point five percent bars. The table has one point four and "
                 f"one point six. Split the difference: {v:.2f} percent ties at least, not zero point four five. And the "
                 f"full analysis says zero point seven three percent. Inside the band, and no iteration at all.")
        self.play(FadeOut(dash), Create(c14))
        self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.5))
        self.sync()
        self.clear_all()

        # --- the detective finding: Table 5.7 is the 0.85 x ceiling contour
        hd = self.headline("Detective work: where do the table numbers come from?")
        self.play(FadeIn(hd))
        ax, labs = design_plane(6.6, 4.4, 16)
        VGroup(ax, labs).to_edge(LEFT, buff=0.8).shift(DOWN * 0.5)
        rm = risk_map(ax, "VI", 0.05, 30, 25, opacity=0.55)
        c100 = level_curve(ax, "VI", 0.05, RCO_MA["Normal"], color=ACCENT, width=4)
        c85 = DashedVMobject(VGroup(*level_curve(ax, "VI", 0.05, 0.85 * RCO_MA["Normal"], color=WHITE, width=4))[0], num_dashes=40)
        dots = VGroup(*[Dot(ax.c2p(L, t), radius=0.07, color=GREEN_C) for L, t in zip(L_GRID, TMIN[("Normal", "VI")][0.05])
                        if t is not None and t > 0.2])
        rs = [float(r_emp(L, t, "VI", 0.05)) for L, t in zip(L_GRID, TMIN[("Normal", "VI")][0.05]) if t is not None and t > 0.2]
        lg = VGroup(Text("amber: R = 0.75 % (the ceiling)", font_size=20, color=ACCENT),
                    Text("white dashes: R = 0.85 × 0.75 = 0.64 %", font_size=20),
                    Text("green dots: Table 5.7", font_size=20, color=GREEN_C),
                    Text(f"R at the dots: {min(rs):.2f} to {max(rs):.2f} %", font_size=22, color=GREEN_C, weight=BOLD)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        self.say("Now a little detective work, because the thesis doesn't spell this out. The table promises the first "
                 "risk will be below the ceiling. So I took the printed coefficients, drew the line where the formula "
                 "equals the ceiling, the amber line, and dropped the table's numbers on top as green dots.")
        self.play(Create(ax), FadeIn(labs), FadeIn(rm), Create(c100))
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.1))
        self.sync()
        self.say(f"The dots don't sit on the ceiling. They sit a little inside it, on this white dashed line, where the "
                 f"risk is eighty-five percent of the ceiling. Every single dot gives between {min(rs):.2f} and "
                 f"{max(rs):.2f} percent. And it's not just this table: I checked all fifteen tables in Section five "
                 f"point three, and they all follow the same eighty-five percent rule. A quiet fifteen percent safety "
                 f"margin, built in.")
        self.play(Create(c85), LaggedStart(*[FadeIn(t) for t in lg], lag_ratio=0.3))
        self.sync()
        self.why("Why aim fifteen percent below the ceiling, not right at it?",
                 ["the formula is a fit (R² ≈ 0.78), so the true risk can come out higher",
                  "the thesis notes risk estimates are less abrupt when the risk itself is lower",
                  "undershooting the floor a little is fine; overshooting the ceiling means another lap"],
                 a_say="Because the formula is only a fit, so the true risk can come out higher than it predicts. The "
                       "thesis also notes the estimates jump around less when the risk itself is lower. And look at the "
                       "costs: landing a bit below the floor just means a slightly generous design. Landing above the "
                       "ceiling means another full lap of analyses. So aim a little low.")
        self.clear_all()


# =============================================================================
class C5S13_Recommendations(LectureScene):
    def construct(self):
        self.section_title("5.3", "Design recommendations for Indian bridges", "Figure 5.7, Figures 5.8 to 5.12, Tables 5.8 to 5.22")
        self.clear_all()
        self.set_corner("5.3  Recommendations")

        hd = self.headline("This section reads like the outline of a new design code")
        self.play(FadeIn(hd))
        scope = VGroup(Text("single-curvature, flexure-governed, concentrically loaded", font_size=26),
                       Text("single-column RC piers, square solid sections", font_size=26),
                       Text("Normal, Important or Critical; zones II to VI (draft IS 1893, 2025)", font_size=26),
                       Text("follow Figure 5.7; start from Figures 5.8 to 5.12 and Tables 5.8 to 5.22", font_size=26, color=ACCENT),
                       Text("revise with the coefficients of Tables 5.23 to 5.27 and Eqs 5.4 to 5.7", font_size=26, color=ACCENT)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self.say("Section five point three is where the thesis puts on its code-writer's hat. It reads like the outline "
                 "of a real design standard. Here's the scope: single-curvature, flexure-governed, centrally loaded "
                 "single-column piers with square solid sections. Any category, any zone of the new draft map.")
        self.play(LaggedStart(*[FadeIn(s) for s in scope[:3]], lag_ratio=0.4))
        self.sync()
        self.say("The recipe: follow Figure five point seven, which is Figure five point six with real Indian numbers "
                 "plugged in. Start from the charts and tables. And if you need to revise, the coefficients for every "
                 "zone are in Tables five point two three to five point two seven.")
        self.play(LaggedStart(*[FadeIn(s) for s in scope[3:]], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        # --- the bands
        hd = self.headline("The bands: ceilings from the codes' median, floors at half")
        self.play(FadeIn(hd))
        rows = VGroup(VGroup(Text("", font_size=26), Text("Rco,MA", font_size=26, color=ACCENT), Text("Rco,T", font_size=26, color=GREEN_C)))
        for c in CATEGORIES:
            rows.add(VGroup(Text(c, font_size=28, color=CAT_COL[c]), Text(f"{RCO_MA[c]:.2f} %", font_size=28),
                            Text(f"{RCO_T[c]:.2f} %", font_size=28)))
        for i, r in enumerate(rows):
            for j, c in enumerate(r):
                c.move_to([-3 + 3 * j, 1.4 - 0.85 * i, 0])
        self.say("The bands are now the real ones. The ceilings are the median of the limits from the international "
                 "codes back in Chapter Two: zero point seven five percent in fifty years for Normal, zero point two "
                 "eight for Important, and zero point zero eight for Critical. The floors are half of each.")
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        # --- Figures 5.8 to 5.12: 5 zones x 4 P band charts, one category at a time
        def grid_for(cat):
            g = VGroup()
            for p in P_LEVELS:
                for z in ZONES:
                    ax, _ = mini_plane(2.1, 1.25)
                    g.add(VGroup(band_map(ax, z, p, cat, 12, 10), ax))
            g.arrange_in_grid(4, 5, buff=(0.45, 0.32))
            g.scale_to_fit_height(5.2).move_to(DOWN * 0.45 + RIGHT * 0.45)
            return g

        hd = self.headline("Figures 5.8 to 5.12: every zone, every P (Normal)")
        self.play(FadeIn(hd))
        g = grid_for("Normal")
        zl = VGroup(*[Text(f"zone {z}", font_size=20, color=MUTED).next_to(g[k], UP, buff=0.12) for k, z in enumerate(ZONES)])
        pl = VGroup(*[Text(f"P {p}", font_size=20, color=ACCENT).next_to(g[5 * k], LEFT, buff=0.25) for k, p in enumerate(P_LEVELS)])
        self.say("Now the whole atlas. Columns are the five zones, rows are the four axial ratios. Each little square "
                 "is a design chart like Figure five point five: green inside the band, blue safe but generous, red too "
                 "risky. This is the Normal category.")
        self.play(FadeIn(zl), FadeIn(pl), LaggedStart(*[FadeIn(c) for c in g], lag_ratio=0.04), run_time=3)
        self.sync()
        self.say("See the sweep? In calm zone two, almost everything is blue: even a slim pier with minimum steel is "
                 "fine. Move right, toward zone six, and the red creeps in from the bottom left, starting with the slim "
                 "piers. By zone six, the bottom row is solid red.")
        self.wait(0.5)
        self.sync()
        for cat in ("Important", "Critical"):
            g2 = grid_for(cat)
            nh = self.headline(f"Figures 5.8 to 5.12: every zone, every P ({cat})")
            self.say(f"Switch to {cat}. The ceiling drops to {RCO_MA[cat]:.2f} percent, so the red spreads further. "
                     + ("Zone six with P zero point one five is gone, and zero point one is mostly red too."
                        if cat == "Important" else
                        "For Critical bridges in zone six, anything from zero point one up is red. Only stocky piers "
                        "survive."))
            self.play(Transform(hd, nh), ReplacementTransform(g, g2), run_time=2)
            g = g2
            self.sync()
        self.clear_all()

        # --- Tables 5.8 to 5.22 as heat maps
        def heat(cat):
            cells = VGroup()
            for zi, z in enumerate(ZONES):
                for pi, p in enumerate(P_LEVELS):
                    for li, v in enumerate(TMIN[(cat, z)][p]):
                        sq = Square(0.24, stroke_width=0.5, stroke_color=BG, fill_color=tmin_color(v), fill_opacity=1)
                        sq.move_to([-4.3 + li * 0.24 + zi * 0.0, 2.0 - (zi * 4 + pi) * 0.24 - zi * 0.12, 0])
                        cells.add(sq)
            return cells

        hd = self.headline("Tables 5.8 to 5.22 at a glance: minimum ties (Normal)")
        self.play(FadeIn(hd))
        hm = heat("Normal")
        zt = VGroup(*[Text(f"{z}", font_size=20, color=MUTED).move_to([-4.9, 2.0 - (zi * 4 + 1.5) * 0.24 - zi * 0.12, 0])
                      for zi, z in enumerate(ZONES)])
        lt = VGroup(Text("ρL 1 %", font_size=16, color=MUTED).move_to([-4.3, 2.35, 0]),
                    Text("4 %", font_size=16, color=MUTED).move_to([-4.3 + 15 * 0.24, 2.35, 0]))
        sc = VGroup(*[VGroup(Square(0.3, fill_color=tmin_color(v), fill_opacity=1, stroke_width=0),
                             Text(t, font_size=18, color=MUTED)).arrange(RIGHT, buff=0.15)
                      for v, t in ((0.2, "0.2 % (the floor)"), (0.7, "0.7 %"), (1.2, "1.2 %"), (None, "'-'  over 1.2 %"))]
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([2.4, 1.2, 0])
        exp = para("each zone block: 4 rows (P = 0.02, 0.05, 0.10, 0.15) × 16 columns (ρL = 1.0 to 4.0 %)",
                   size=20, color=MUTED, width=4.4).next_to(sc, DOWN, buff=0.5).align_to(sc, LEFT)
        self.say("And here are the fifteen tables, squeezed into colour. Each block is one zone: four rows for the axial "
                 "ratios, sixteen columns for vertical steel. Pale means the bare minimum ties, zero point two percent. "
                 "Deep blue means lots. Grey is a dash: more than one point two, not allowed as a start.")
        self.play(FadeIn(zt), FadeIn(lt), FadeIn(sc), FadeIn(exp), LaggedStart(*[FadeIn(c) for c in hm], lag_ratio=0.002), run_time=3)
        self.sync()
        for cat in ("Important", "Critical"):
            hm2 = heat(cat)
            nh = self.headline(f"Tables 5.8 to 5.22 at a glance: minimum ties ({cat})")
            self.say(f"{cat}." + (" More colour, more grey, the deeper you go into the fierce zones."
                                  if cat == "Important" else
                                  " And Critical: zone six is nearly all grey. The message is loud: in zone six, a "
                                  "Critical bridge needs a stocky pier, full stop."))
            self.play(Transform(hd, nh), ReplacementTransform(hm, hm2), run_time=1.5)
            hm = hm2
            self.sync()
        self.clear_all()

        # --- compensation versus both-up: Normal V
        hd = self.headline("Two personalities: trade-off, or both together (Normal, zone V)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([1, 4, 0.5], [0.2, 1.2, 0.2], 7.4, 4.4, "ρL (%)", "ρT,min (%)", 18)
        VGroup(ax, labs).shift(LEFT * 1.6 + DOWN * 0.5)
        crv = VGroup()
        cols = {0.05: GREEN_C, 0.1: BLUE_C, 0.15: RED_C}
        for p, col in cols.items():
            pts = [ax.c2p(L, v) for L, v in zip(L_GRID, TMIN[("Normal", "V")][p]) if v is not None]
            crv.add(VMobject(stroke_color=col, stroke_width=5).set_points_as_corners(pts))
        lg = legend([(f"P = {p}", c) for p, c in cols.items()]).to_edge(RIGHT, buff=0.8).shift(UP * 1.4)
        self.say("Now the most interesting pattern in the tables. Take Normal bridges in zone five. At moderate axial "
                 "ratio, zero point zero five or zero point one, the curves fall: more vertical steel, fewer ties. The two "
                 "steels compensate for each other. That's the trade-off personality.")
        self.play(Create(ax), FadeIn(labs), FadeIn(lg))
        self.play(Create(crv[0]), Create(crv[1]), run_time=2)
        self.sync()
        self.say("But at zero point one five, the heavily squeezed pier, the curve climbs. More vertical steel means you "
                 "need more ties too. Both together. Wait, what? Why would more steel need even more steel?")
        self.play(Create(crv[2]), run_time=2)
        self.sync()
        self.why("Why do both steels have to grow together in a heavily loaded pier?",
                 ["lots of ties, too few bars: the core won't crush, so the bars buckle first",
                  "lots of bars, too few ties: the bars are held up, so the concrete crushes first",
                  "under high axial load, both failures are close; balance them and push them out together"],
                 a_say="It's that race from the zone five puzzle again. Under high axial load, crushing and buckling are "
                       "both close by. Give it lots of ties but too few bars, and the confined core won't crush, so the "
                       "bars buckle first. Give it lots of bars but too few ties, and the bars are braced, so the concrete "
                       "crushes first. The only way out is balance: push both failures away together. Proportioning "
                       "matters most exactly when the load is high.")
        self.clear_all()

        # --- two table notes
        hd = self.headline("Two small notes from checking every table")
        self.play(FadeIn(hd))
        n1 = para("1. Table 5.10 (Normal, zone IV): the P = 0.10 and P = 0.15 rows look swapped. The other tables match "
                  "their coefficients exactly; this one matches only with those two rows exchanged.", size=24, width=11.5)
        n2 = para("2. Tables 5.14 and 5.18, P = 0.15: the last two entries (ρL 3.8 and 4.0 %) drop to 0.20. That's the fitted "
                  "surface turning over near ρL ≈ 3.9 %, where B ρL + D = 0: a quirk of the formula, not real physics.",
                  size=24, width=11.5)
        VGroup(n1, n2).arrange(DOWN, aligned_edge=LEFT, buff=0.6).shift(DOWN * 0.2)
        self.say("Two small notes, because I rebuilt every table from its coefficients. First: in Table five point one "
                 "zero, Normal zone four, the zero point one and zero point one five rows look swapped. Everything else "
                 "in that table checks out once you swap them back.")
        self.play(FadeIn(n1))
        self.sync()
        self.say("Second: in Tables five point one four and five point one eight, the last two entries of the zero point "
                 "one five row suddenly drop to the bare minimum. That's not physics. The fitted formula turns over at "
                 "about three point nine percent vertical steel, where its exponent stops changing with the ties. "
                 "At the very edge of the chart, trust the trend, not the last two cells.")
        self.play(FadeIn(n2))
        self.sync()
        self.clear_all()
        self.check("A heavily loaded pier gets lots of ties but too few longitudinal bars. What fails first?",
                   ["(a) The bars buckle first: the well-confined core does not crush,",
                    "so both steels must grow together under high axial load."],
                   q_say="Pick one. A heavily loaded pier gets plenty of ties, but too few vertical bars. What fails first?",
                   a_say="Option a. The ties keep the core from crushing, so the bars buckle first. Under high axial load, "
                         "the two steels have to grow together.",
                   options=["the bars buckle", "the confined core crushes", "nothing: ties alone are enough"])


# =============================================================================
class C5S14_IRCCheck(LectureScene):
    def construct(self):
        self.section_title("5.4", "How does today's code compare?", "IRC 112's minimum ties (Eq 5.8) against the proposal")
        self.clear_all()
        self.set_corner("5.4  IRC 112 check")

        hd = self.headline("Equation 5.8: IRC 112's minimum confining steel")
        self.play(FadeIn(hd))
        e58 = MathTex(r"\rho_{T,\min}=\frac{0.45 f_{ck}}{0.87 f_y}\,\max\left\{0.37\,\frac{A_g}{A_c}\,P"
                      r"+0.13\,\frac{0.87 f_y}{0.45 f_{ck}}\,(\rho_L-0.01)\;;\;0.12\right\}", font_size=40
                      ).next_to(hd, DOWN, buff=0.5)
        sym = VGroup(Text("fck: concrete strength (35 MPa here)", font_size=22),
                     Text("fy: steel yield strength (500 MPa)", font_size=22),
                     Text("P: axial stress ratio,  ρL: vertical steel ratio", font_size=22),
                     Text("Ag / Ac: gross area over confined core area (about 1.1)", font_size=22),
                     Text("0.12: a floor, so you always get some confinement", font_size=22, color=ACCENT)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(e58, DOWN, buff=0.6)
        self.say("So how does today's Indian code compare? IRC one-twelve already has a rule for the minimum ties, "
                 "Equation five point eight, from Annexure A. It depends on two things: the axial ratio P and the "
                 "vertical steel. Heavier squeeze, more ties. More bars, more ties, to stop them buckling. And there's a "
                 "floor of zero point one two inside the brackets, so you always get some confinement.")
        self.play(Write(e58))
        self.play(LaggedStart(*[FadeIn(s) for s in sym], lag_ratio=0.3))
        self.sync()
        lo, hi = irc_tmin(0.02, 1.0), irc_tmin(0.15, 4.0)
        pl = Text(f"plug in: the floor gives {lo:.2f} %; the most it ever asks for here is {hi:.2f} %", font_size=26,
                  color=GREEN_C, weight=BOLD).to_edge(DOWN, buff=0.5)
        self.say(f"Plug in this thesis's materials. The floor alone gives {lo:.2f} percent, and that's what the N-V-I pier "
                 f"got back in Annexure A. Across the whole design space, the most IRC ever asks for is {hi:.2f} "
                 f"percent. Keep those two numbers in mind.")
        self.play(FadeIn(pl))
        self.sync()
        self.why("What's missing from this equation?",
                 ["no earthquake zone", "no bridge category",
                  "so the same ties in calm zone II and in fierce zone VI, for a footbridge or a lifeline"],
                 a_say="Look closely. There's no earthquake zone in it. And no bridge category. The same ties whether the "
                       "bridge is in calm zone two or fierce zone six, whether it's a quiet road or a lifeline that must "
                       "stay open after the quake. It's a rule about the section's ductility, blind to the hazard and to "
                       "the risk we want.")
        self.clear_all()

        # --- Figures 5.13 to 5.17: IRC versus proposed, one P at a time
        def panels_for(p):
            g = VGroup()
            for z in ZONES:
                ax, labs = plot_axes([1, 4, 1], [0.2, 1.2, 0.5], 2.2, 2.6, "ρL", "", 13,
                                     xticks=[(1, "1"), (2, "2"), (3, "3"), (4, "4")],
                                     yticks=[(0.2, "0.2"), (0.7, "0.7"), (1.2, "1.2")], tick_size=12)
                irc = VMobject(stroke_color=WHITE, stroke_width=4).set_points_as_corners(
                    [ax.c2p(L, min(irc_tmin(p, L), 1.2)) for L in np.linspace(1, 4, 31)])
                irc = DashedVMobject(irc, num_dashes=18)
                cs = VGroup()
                for c in CATEGORIES:
                    pts = [ax.c2p(L, 1.2 if v is None else min(v, 1.2)) for L, v in zip(L_GRID, TMIN[(c, z)][p])]
                    cs.add(VMobject(stroke_color=CAT_COL[c], stroke_width=3.5).set_points_as_corners(pts))
                ttl = Text(f"zone {z}", font_size=20, color=MUTED).next_to(ax, UP, buff=0.15)
                g.add(VGroup(ax, labs, cs, irc, ttl))
            g.arrange(RIGHT, buff=0.35)
            if g.width > 13.2:
                g.scale_to_fit_width(13.2)
            g.move_to(DOWN * 0.4)
            return g

        hd = self.headline("Figures 5.13 to 5.17: IRC (white dashes) against the proposed minimum")
        self.play(FadeIn(hd))
        lg = VGroup(*[VGroup(Line(ORIGIN, RIGHT * 0.4, color=CAT_COL[c], stroke_width=4), Text(c, font_size=18, color=MUTED)
                             ).arrange(RIGHT, buff=0.1) for c in CATEGORIES],
                    VGroup(DashedLine(ORIGIN, RIGHT * 0.4, color=WHITE), Text("IRC 112", font_size=18, color=MUTED)).arrange(RIGHT, buff=0.1)
                    ).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.45)
        ptxt = Text("P = 0.10", font_size=28, color=ACCENT).next_to(hd, DOWN, buff=0.25)
        g = panels_for(0.10)
        self.say("Now the showdown, Figures five point one three to five point one seven, flattened into lines. Five "
                 "zones, one axial ratio at a time, starting with zero point one. The white dashes are IRC. The coloured "
                 "lines are the minimum the thesis says you need for uniform risk: blue Normal, orange Important, red "
                 "Critical. Anything that hits the top is capped at one point two, like the thesis does.")
        self.play(FadeIn(ptxt), FadeIn(lg), LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), run_time=3)
        self.sync()
        self.say("In zone two, the coloured lines hug the bottom while IRC sits above them. IRC is asking for more than "
                 "you need. In zone six, the coloured lines are up near the roof, way above IRC. IRC is asking for far "
                 "too little. Same equation, wrong in both directions.")
        self.wait(0.5)
        self.sync()
        for p in (0.05, 0.15):
            g2 = panels_for(p)
            self.say(f"Here's P equals {p}. " + (
                "With a lighter squeeze, the coloured lines drop, and IRC is generous almost everywhere except the "
                "fierce zones for the higher categories." if p == 0.05 else
                "And the heavy squeeze, zero point one five. Now the coloured lines shoot up in zone five and six, and "
                "even zone four's Critical line climbs past IRC."))
            self.play(Transform(ptxt, Text(f"P = {p}", font_size=28, color=ACCENT).move_to(ptxt)),
                      ReplacementTransform(g, g2), run_time=2)
            g = g2
            self.sync()
        self.clear_all()

        # --- the four trends
        hd = self.headline("What the comparison shows, zone by zone")
        self.play(FadeIn(hd))
        tr = [("zones II and III", "IRC overestimates, for all categories (except Critical at ρL = 1 %)", BLUE_C),
              ("zone IV", "Normal, Important: slightly over at low ρL, a lot over at high ρL; Critical: under at moderate to high P", GREEN_C),
              ("zone V", "under at moderate to high P, over at low P, for all bridges", ORANGE_C),
              ("zone VI", "well under for Normal and Important at moderate to high P, and under everywhere for Critical", RED_C)]
        rows = VGroup()
        for k, (z, t, col) in enumerate(tr):
            rows.add(VGroup(Text(f"({k + 1}) {z}", font_size=24, color=col, weight=BOLD),
                            para(t, size=22, width=9.2)).arrange(RIGHT, buff=0.4, aligned_edge=UP))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.2)
        says = ["Trend one. In the calm zones, two and three, IRC overestimates the ties for every category. The only "
                "exception is Critical bridges with the minimum one percent vertical steel.",
                "Trend two. Zone four is the in-between. For Normal and Important bridges, IRC is slightly generous with "
                "little vertical steel, very generous with a lot. But for Critical bridges with moderate to high axial "
                "load, it falls short.",
                "Trend three. Zone five: IRC falls short at moderate to high axial load, and overshoots when the load is "
                "light. For every category.",
                "Trend four. Zone six: well short for Normal and Important bridges at moderate to high load, and short "
                "everywhere for Critical ones."]
        for r, s in zip(rows, says):
            self.say(s)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.sync()
        self.why("But in zone III, IRC gives MORE ties than needed, and Table 5.4 still failed there. How?",
                 ["the Important and Critical piers in zone III were still too risky",
                  "so the ties weren't the problem: the vertical steel was too little",
                  "today's codes size ρL from the first guess of the section, and extra ties can't make up for it",
                  "and with no minimum axial ratio in the code, nothing stops a too-slim start"],
                 a_say="Here's a twist. In zone three, IRC gives more ties than needed. Yet in Table five point four, the "
                       "Important and Critical piers in zone three still failed. How? The ties weren't the problem. The "
                       "vertical steel was too little. Today's codes size the bars from the first guess of the section, "
                       "and no amount of extra ties can make up for it. And because the code sets no limit on the axial "
                       "ratio, nothing stops you starting too slim.")
        self.clear_all()


# =============================================================================
class C5S15_Conclusions(LectureScene):
    def construct(self):
        self.section_title("5.5", "What Chapter 5 tells us", "Conclusions and recommendations")
        self.clear_all()
        self.set_corner("5.5  Conclusions")

        med, cov = r2_stats()
        c1 = [("(a)", "piers designed to today's codes fail the risk check in zones IV, V, VI (and Important, Critical in III)"),
              ("(b)", "same category, very different risk from zone to zone: no uniformity today"),
              ("(c)", "axial stress ratio P is the strongest of the three knobs"),
              ("(d)", "at low P (0.02), vertical steel matters more than ties"),
              ("(e)", "moderate P: the steels trade off; high P: they must grow together (buckling vs crushing)"),
              ("(f)", "the two strategies give zero to minimal laps, but always re-check the risk after a revision"),
              ("(g)", f"R²: median {med:.2f}, CoV {cov:.2f} (printed 0.78 and 0.19): a fair fit")]
        hd = self.headline("(1) General observations")
        self.play(FadeIn(hd))
        rows = VGroup(*[VGroup(Text(a, font_size=22, color=ACCENT, weight=BOLD), para(t, size=22, width=11.2)
                               ).arrange(RIGHT, buff=0.3, aligned_edge=UP) for a, t in c1]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).shift(DOWN * 0.3)
        if rows.height > 5.8:
            rows.scale_to_fit_height(5.8)
        says = ["Time to wrap up Chapter Five. First, the general observations. One a: piers designed with today's Indian "
                "codes fail the risk check in zones four, five and six, and the Important and Critical ones fail in zone "
                "three too.",
                "One b: for the same category, the risk swings wildly from zone to zone. No uniformity.",
                "One c: of the three knobs, the axial stress ratio is king.",
                "One d: for stocky piers, vertical steel matters more than ties.",
                "One e: at moderate axial load the two steels trade off. At high load they must grow together, to keep "
                "buckling and crushing in balance.",
                "One f: the compass and the charts cut the laps to zero or one. But check the risk again after every "
                "revision, because the real risk can jump.",
                f"And one g: the fit. The median R squared is zero point seven eight. I get a spread, the coefficient "
                f"of variation, of {cov:.2f}, the thesis prints zero point one nine. A fair fit."]
        for r, s in zip(rows, says):
            self.say(s)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.sync()
        self.clear_all()

        hd = self.headline("(2) Where Indian standards stand today")
        self.play(FadeIn(hd))
        c2 = [("(a)", "no category- or zone-specific guidance for sizing single-column piers or limiting their steel"),
              ("(b)", "minimum ties: too much in zones II, III; about right in IV (short for heavily loaded Critical); "
                      "far too little in V, VI at moderate to high load"),
              ("(c)", "in zone III, even extra ties didn't rescue Important and Critical piers: the vertical steel was too "
                      "low, and the code has no minimum axial ratio")]
        rows = VGroup(*[VGroup(Text(a, font_size=24, color=ACCENT, weight=BOLD), para(t, size=24, width=11.0)
                               ).arrange(RIGHT, buff=0.3, aligned_edge=UP) for a, t in c2]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.2)
        says = ["Two a: there's no category-specific or zone-specific guidance at all for sizing these piers or limiting "
                "their steel.",
                "Two b: the minimum-tie rule is too generous in the calm zones, about right in zone four except for "
                "heavily loaded Critical bridges, and far too stingy in zones five and six.",
                "Two c: and the twist from zone three. Extra ties didn't save the Important and Critical piers there, "
                "because the vertical steel was the weak link, and the code doesn't cap how slim you can start."]
        for r, s in zip(rows, says):
            self.say(s)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.sync()
        self.clear_all()

        # --- (3) recommendations as a zone x category map of starting P
        hd = self.headline("(3) Recommendations: where to start P")
        self.play(FadeIn(hd))
        rec = {"Normal": {"II": "0.10–0.15", "III": "0.10–0.15", "IV": "in between", "V": "0.05–0.10", "VI": "0.05–0.10 (no ≥ 0.15)"},
               "Important": {"II": "0.10–0.15", "III": "0.10–0.15", "IV": "in between", "V": "0.02–0.05", "VI": "0.02–0.05 (no ≥ 0.15)"},
               "Critical": {"II": "0.05–0.10", "III": "0.05–0.10", "IV": "in between", "V": "0.02–0.05", "VI": "0.02–0.05 (no ≥ 0.10)"}}
        cells = VGroup()
        head = VGroup(Text("", font_size=20), *[Text(f"zone {z}", font_size=22, color=MUTED) for z in ZONES])
        cells.add(head)
        for c in CATEGORIES:
            cells.add(VGroup(Text(c, font_size=24, color=CAT_COL[c]),
                             *[Text(rec[c][z], font_size=19 if "no" in rec[c][z] else 22,
                                    color=RED_C if "no" in rec[c][z] else INK) for z in ZONES]))
        xs = [-5.6, -3.6, -1.8, 0.0, 1.9, 4.5]
        for i, r in enumerate(cells):
            for j, t in enumerate(r):
                t.move_to([xs[j], 1.5 - 1.0 * i, 0])
        says = ["And three, the recommendations, all about where to start the axial ratio. Read it as a map. Three a, the "
                "red ones: in zone six, no Normal or Important pier at zero point one five or more, and no Critical "
                "pier at zero point one or more.",
                "Three b: in zones five and six, start Normal bridges around zero point zero five to zero point one, and "
                "Important and Critical ones stockier, zero point zero two to zero point zero five.",
                "Three c: in the calm zones two and three, you can go slimmer: zero point one to zero point one five for "
                "Normal and Important, zero point zero five to zero point one for Critical.",
                "And three d: zone four sits in between. Any intermediate value will do as a start."]
        self.play(FadeIn(cells[0]))
        self.say(says[0])
        self.play(LaggedStart(*[FadeIn(r) for r in cells[1:]], lag_ratio=0.3))
        self.sync()
        for s in says[1:]:
            self.say(s)
            self.wait(0.3)
            self.sync()
        self.clear_all()

        self.check("A pier's collapse risk comes out far below the floor of its band. Is that a good result?",
                   ["Not for uniform risk: the pier is over-designed.",
                    "The floor (half the ceiling) keeps every bridge of a category about equally safe, without wasting material."],
                   q_say="Check your understanding. Your pier's collapse risk comes out far below the floor of its band. "
                         "Good news, right?",
                   a_say="Not quite. It means the pier is over-designed: steel and concrete nobody needed. The floor, at half "
                         "the ceiling, is there so every bridge of a category is about equally safe, without waste.")
        self.recap(["today's code: risk all over the place, and too high in the fierce zones",
                    "a band per category: ceiling Rco,MA, floor Rco,T = half",
                    "64 piers, 1,22,820 analyses, one formula: Eq 5.2",
                    "a compass (Eqs 5.3 to 5.7) and a map (charts and Tables 5.7 to 5.22)",
                    "result: uniform risk in zero or one lap"],
                   "Quick recap. Today's code gives risk all over the place. Each category gets a band. Sixty-four piers "
                   "and over a lakh of analyses became one formula. That gave us a compass and a map. And together, they "
                   "get you uniform risk in zero or one lap.")

        hd = self.headline("Next: Chapter 6, the whole story in one place")
        self.play(FadeIn(hd))
        teaser = VGroup(Text("five chapters, one pier, one big question:", font_size=30),
                        Text("can we design every bridge to be equally safe?", font_size=34, color=ACCENT, weight=BOLD),
                        Text("Chapter 6 pulls it all together, and says what's still left to do", font_size=26, color=MUTED)
                        ).arrange(DOWN, buff=0.4)
        self.say("And that's Chapter Five, the payoff of the whole thesis. Next up, Chapter Six: the summary. Five "
                 "chapters, one big question: can we design every bridge in a class to be equally safe? We'll pull every "
                 "thread together, and see what's still left to do. See you there!")
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in teaser], lag_ratio=0.5))
        self.sync()
        self.wait(1.0)
        self.clear_all()
