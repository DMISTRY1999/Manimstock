"""Chapter 6, part C: 6.4 Limitations, 6.5 Future research, and the finale.

C6S09  6.4 Limitations: materials, section shape, shear precluded (slender vs squat piers), the
       open foundation on rock, near-fault records without fling step, and record-to-record
       variability only (what extra uncertainty would do to the risk, computed live)
C6S10  6.5 Future research: all grades and shapes, double curvature (2 hinges, 12 states),
       multi-pier bridges, a shear hinge, soil-structure interaction, full uncertainty, loss-based
       risk, and the end goal: design charts and software for engineers and policymakers
C6S11  Finale: the eight questions answered, the whole thesis in one picture, closing words

What is illustrative: the fling/directivity sketches, the soil springs, the bridge-network
sketch, and the fragility median fed to the risk integral in C6S09 (theta = 1.5 x IM2475) only
show how the ideas behave. The answers in C6S11 are the thesis's own results.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from common.damage import valid_routes  # noqa: E402
from common.risk import risk_integral  # noqa: E402
from common.structures import bridge_elevation  # noqa: E402
from ch03_damage.plotting import plot_axes  # noqa: E402
from ch06_summary.scenes_a import QUESTIONS, chapter_road  # noqa: E402

ORANGE_C = "#ff9f43"


def tick_cross(ok: bool, size=28):
    return Text("✓" if ok else "✗", font_size=size, color=GREEN_C if ok else RED_C, weight=BOLD)


def fence_card(num, title, color=RED_C):
    """Header for one limitation: a numbered fence post and a title."""
    post = RoundedRectangle(width=0.7, height=0.7, corner_radius=0.1, fill_color=color, fill_opacity=0.9, stroke_width=0)
    n = Text(str(num), font_size=28, color=BG, weight=BOLD).move_to(post)
    t = Text(title, font_size=32, color=INK, weight=BOLD)
    return VGroup(VGroup(post, n), t).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.5)


# =============================================================================
class C6S09_Limitations(LectureScene):
    def construct(self):
        self.section_title("6.4", "Limitations of the study", "the fences around the results")
        self.clear_all()
        self.set_corner("6.4  Limitations")

        hd = self.headline("Every good study draws its own fences")
        self.play(FadeIn(hd))
        intro = para("A result is only as useful as your knowledge of where it stops working. Section 6.4 says so "
                     "plainly, in six fences. Let's walk along each one.", size=28, width=10.5).shift(UP * 0.3)
        self.say("Now the honest part, and honestly, I love this part. Section six point four, the limitations. A result "
                 "is only useful if you know where it stops working. A good thesis draws its own fences, so nobody "
                 "uses the numbers somewhere they don't belong. There are six fences. Let's walk along them.")
        self.play(FadeIn(intro))
        posts = VGroup(*[RoundedRectangle(width=0.35, height=1.3, corner_radius=0.05, fill_color=RED_C, fill_opacity=0.8,
                                          stroke_width=0) for _ in range(6)]).arrange(RIGHT, buff=1.4).shift(DOWN * 1.8)
        rails = VGroup(*[Line(posts[0].get_left() + UP * dy, posts[-1].get_right() + UP * dy, color=RED_C, stroke_width=4)
                         for dy in (0.3, -0.2)])
        self.play(LaggedStart(*[GrowFromEdge(p, DOWN) for p in posts], lag_ratio=0.15), Create(rails))
        self.sync()
        self.clear_all()

        # 1 materials
        h = fence_card(1, "One concrete, one steel")
        self.play(FadeIn(h))
        grades = ["M25", "M30", "M35", "M40", "M50", "M60"]
        steels = ["Fe415", "Fe500", "Fe550", "Fe600"]
        grid = VGroup()
        for i, st in enumerate(steels):
            for j, g in enumerate(grades):
                on = (g == "M35" and st == "Fe500")
                r = Square(0.75, fill_color=ACCENT if on else CONCRETE, fill_opacity=0.85 if on else 0.12,
                           stroke_color=ACCENT if on else MUTED, stroke_width=2 if on else 1)
                r.move_to([-4.2 + 0.85 * j, 1.0 - 0.85 * i, 0])
                grid.add(r)
        gl = VGroup(*[Text(g, font_size=18, color=MUTED).next_to(grid[j], UP, buff=0.12) for j, g in enumerate(grades)])
        sl = VGroup(*[Text(s, font_size=18, color=MUTED).next_to(grid[i * 6], LEFT, buff=0.15) for i, s in enumerate(steels)])
        txt = VGroup(Text("Only M35 concrete with Fe500 steel", font_size=26, color=ACCENT),
                     para("Weaker concrete crushes sooner; a different steel yields and snaps at other strains. "
                          "The damage strains, the fragility, and every ρT,min table would move.", size=22, width=5.2)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5)
        self.say("Fence one. Materials. Everything was done for one concrete, M thirty five, and one steel, Fe five "
                 "hundred. One square on this whole grid of possibilities.")
        self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.02), FadeIn(gl), FadeIn(sl))
        self.play(Indicate(grid[1 * 6 + 2], color=ACCENT, scale_factor=1.3))
        self.sync()
        self.say("Why does that matter? Weaker concrete crushes sooner. A different steel yields and snaps at different "
                 "strains. Change either one, and the damage strains move, the fragility moves, and every one of "
                 "those tie tables from Chapter Five moves with them.")
        self.play(FadeIn(txt))
        self.sync()
        self.clear_all()

        # 2 shape
        h = fence_card(2, "Square, solid, loaded through the centre")
        self.play(FadeIn(h))
        shapes = VGroup(Square(1.3), Rectangle(width=1.8, height=1.0), Circle(radius=0.68),
                        VGroup(Square(1.3), Square(0.7)))
        for sh in shapes:
            sh.set_style(fill_color=CONCRETE, fill_opacity=0.5, stroke_color=INK, stroke_width=2)
        shapes[3][1].set_style(fill_color=BG, fill_opacity=1)
        shapes.arrange(RIGHT, buff=1.0).shift(UP * 0.8 + RIGHT * 1.2)
        names = ["square, solid", "rectangular", "circular", "hollow"]
        nm = VGroup(*[Text(n, font_size=22, color=INK).move_to([s.get_center()[0], shapes.get_bottom()[1] - 0.35, 0]) for s, n in zip(shapes, names)])
        dm = [True, True, True, False]
        dp = [True, False, False, False]
        r1 = VGroup(*[tick_cross(ok).next_to(nm[i], DOWN, buff=0.35) for i, ok in enumerate(dm)])
        r2 = VGroup(*[tick_cross(ok).next_to(r1[i], DOWN, buff=0.35) for i, ok in enumerate(dp)])
        l1 = Text("damage method", font_size=22, color=BLUE_C).next_to(r1, LEFT, buff=0.6)
        l2 = Text("design procedure", font_size=22, color=GREEN_C).next_to(r2, LEFT, buff=0.6)
        self.say("Fence two. Shape and loading. The design procedure is for concentrically loaded piers with solid "
                 "square sections. Full stop.")
        self.play(LaggedStart(*[FadeIn(s) for s in shapes], lag_ratio=0.2), FadeIn(nm))
        self.play(FadeIn(l2), FadeIn(r2))
        self.sync()
        self.say("But the damage method itself goes further. It already handles square, rectangular and circular "
                 "sections, and eccentrically loaded piers too. So the first tool reaches wider than the last one.")
        self.play(FadeIn(l1), FadeIn(r1))
        ecc = Text("damage method: eccentric loading too", font_size=20, color=BLUE_C).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(ecc))
        self.sync()
        self.clear_all()

        # 3 shear
        h = fence_card(3, "Slender piers that bend, not ones that shear")
        self.play(FadeIn(h))
        tall = Rectangle(width=0.55, height=4.0, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).move_to([-3.5, -0.4, 0])
        cracks1 = VGroup(*[Line(tall.get_corner(DL) + UP * (0.2 + 0.22 * k), tall.get_corner(DL) + UP * (0.2 + 0.22 * k) + RIGHT * 0.32,
                                color=RED_C, stroke_width=3) for k in range(4)])
        squat = Rectangle(width=2.0, height=1.8, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).move_to([2.0, -1.5, 0])
        x1 = Line(squat.get_corner(DL) + RIGHT * 0.2 + UP * 0.15, squat.get_corner(UR) + LEFT * 0.2 + DOWN * 0.15, color=RED_C, stroke_width=4)
        x2 = Line(squat.get_corner(DR) + LEFT * 0.2 + UP * 0.15, squat.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.15, color=RED_C, stroke_width=4)
        g1 = Line(tall.get_bottom() + LEFT * 1.0, tall.get_bottom() + RIGHT * 1.0, color=MUTED)
        g2 = Line(squat.get_bottom() + LEFT * 1.5, squat.get_bottom() + RIGHT * 1.5, color=MUTED)
        t1 = VGroup(Text("slender, enough shear steel", font_size=22, color=GREEN_C),
                    Text("bends: horizontal cracks at the base", font_size=20, color=INK)).arrange(DOWN, buff=0.1).next_to(g1, DOWN, buff=0.25)
        t2 = VGroup(Text("short or wall-type, or shear-deficient", font_size=22, color=RED_C),
                    Text("shears: a brittle diagonal X", font_size=20, color=INK)).arrange(DOWN, buff=0.1).next_to(g2, DOWN, buff=0.25)
        self.say("Fence three, and it's a big one. The study is for adequately reinforced, slender piers, where shear "
                 "failure has been ruled out by capacity design. Capacity design just means: make the pier deliberately "
                 "stronger in shear than in bending, so it always bends first.")
        self.play(FadeIn(tall), Create(g1), FadeIn(t1))
        self.play(LaggedStart(*[Create(c) for c in cracks1], lag_ratio=0.2))
        self.sync()
        self.say("So it's not for slender piers that don't have enough shear capacity. And not for short, stubby piers "
                 "or wall type piers. Those fail in a totally different way. A sudden diagonal crack, an X, with almost "
                 "no warning. None of our six damage states describes that.")
        self.play(FadeIn(squat), Create(g2), FadeIn(t2))
        self.play(Create(x1), Create(x2))
        self.sync()
        self.clear_all()

        # 4 foundation
        h = fence_card(4, "Built on hard rock")
        self.play(FadeIn(h))
        p1 = Rectangle(width=0.45, height=3.0, fill_color=CONCRETE, fill_opacity=0.8, stroke_width=1).move_to([-3.3, 0.2, 0])
        rock = Rectangle(width=3.0, height=0.6, fill_color=MUTED, fill_opacity=0.6, stroke_width=0).next_to(p1, DOWN, buff=0)
        hatch = VGroup(*[Line(rock.get_corner(DL) + RIGHT * (0.25 * k), rock.get_corner(DL) + RIGHT * (0.25 * k + 0.3) + UP * 0.6,
                              color=BG, stroke_width=2) for k in range(11)])
        p2 = p1.copy().move_to([3.3, 0.2, 0])
        foot = Rectangle(width=1.4, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=1).next_to(p2, DOWN, buff=0)
        springs = VGroup()
        for xo in (-0.5, 0.0, 0.5):
            pts = [foot.get_bottom() + RIGHT * xo + DOWN * (0.12 * k) + RIGHT * (0.12 if k % 2 else -0.12) * (0 < k < 6)
                   for k in range(7)]
            springs.add(VMobject(color=ACCENT, stroke_width=3).set_points_as_corners(pts))
        soil = Rectangle(width=3.0, height=0.5, fill_color=ORANGE_C, fill_opacity=0.25, stroke_width=0).next_to(springs, DOWN, buff=0)
        la = Text("what was analysed:\nfixed base on rock", font_size=22, color=GREEN_C).next_to(rock, DOWN, buff=0.3)
        lb = Text("real life, often:\nsoil that sways and damps", font_size=22, color=ORANGE_C).next_to(soil, DOWN, buff=0.3)
        self.say("Fence four. The foundation. The analysis assumes an open foundation sitting on hard rock. That's the "
                 "simplest boundary there is. The base of the pier simply doesn't move.")
        self.play(FadeIn(p1), FadeIn(rock), Create(hatch), FadeIn(la))
        self.sync()
        self.say("But many bridges stand on soil. Soil is springy, so the base rocks and sways, which makes the whole "
                 "pier softer, and changes its period. And soil soaks up energy too, a kind of extra damping. Neither "
                 "is in these results.")
        self.play(FadeIn(p2), FadeIn(foot), Create(springs), FadeIn(soil), FadeIn(lb))
        self.play(Rotate(VGroup(p2, foot), angle=0.04, about_point=foot.get_bottom()), rate_func=there_and_back, run_time=1.5)
        self.sync()
        self.clear_all()

        # 5 fling step
        h = fence_card(5, "Near-fault records without the fling step")
        self.play(FadeIn(h))
        axa, la_ = plot_axes((0, 8, 2), (-1.2, 1.2, 0.6), 5.4, 2.6, "time", "velocity", size=18, numbers=False)
        axb, lb_ = plot_axes((0, 8, 2), (-0.2, 1.4, 0.4), 5.4, 2.6, "time", "displacement", size=18, numbers=False)
        VGroup(VGroup(axa, la_), VGroup(axb, lb_)).arrange(RIGHT, buff=1.0).shift(DOWN * 0.2)
        dirv = axa.plot(lambda t: 1.0 * np.sin(2 * np.pi * (t - 2.5) / 2.0) * np.exp(-((t - 3.0) / 1.0) ** 2), x_range=[0, 8, 0.01],
                        color=BLUE_C, stroke_width=4)
        flingd = axb.plot(lambda t: 1.0 / (1 + np.exp(-(t - 3.5) * 3.0)), x_range=[0, 8, 0.01], color=RED_C, stroke_width=4)
        flat = axb.plot(lambda t: 0.6 * np.exp(-((t - 3.5) / 0.9) ** 2), x_range=[0, 8, 0.01], color=BLUE_C, stroke_width=4)
        ta = Text("directivity: a big two-sided pulse", font_size=20, color=BLUE_C).next_to(axa, UP, buff=0.55)
        tb = Text("fling: the ground moves and stays moved", font_size=20, color=RED_C).next_to(axb, UP, buff=0.55)
        tc = Text("after baseline correction: the step is gone", font_size=20, color=BLUE_C).next_to(axb, DOWN, buff=0.35)
        il = Text("sketches, not recorded motions", font_size=16, color=MUTED).to_edge(DOWN, buff=0.35)
        self.say("Fence five, a subtle one. Near a fault, two special things can happen. Directivity: the rupture runs "
                 "towards you, and the energy piles up into one big, two sided velocity pulse.")
        self.play(Create(axa), FadeIn(la_), Create(dirv), FadeIn(ta))
        self.sync()
        self.say("And fling step: the ground on your side of the fault actually moves, and stays moved. A permanent "
                 "offset, sometimes metres. The thesis's near fault records have no fling step, because of how the "
                 "agencies processed them. Baseline correction removes slow drifts from the recording, and in doing so "
                 "it also wipes out that permanent step.")
        self.play(Create(axb), FadeIn(lb_), Create(flingd), FadeIn(tb))
        self.play(Transform(flingd, flat), FadeIn(tc), FadeIn(il))
        self.sync()
        self.say("So the near fault results here reflect directivity only. A real fling could push the pier further.")
        self.wait(0.5)
        self.sync()
        self.clear_all()

        # 6 uncertainty
        h = fence_card(6, "Only record-to-record variability")
        self.play(FadeIn(h))
        srcs = VGroup()
        for name, ok in (("record-to-record: every earthquake is different", True),
                         ("material strengths vary from batch to batch", False),
                         ("the computer model is never perfect", False),
                         ("construction quality on site", False)):
            srcs.add(VGroup(tick_cross(ok, 30), Text(name, font_size=24, color=INK if ok else MUTED)).arrange(RIGHT, buff=0.3))
        srcs.arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.7).shift(UP * 0.6)
        self.say("Fence six. Uncertainty. The risk is semi probabilistic. It includes only one source of scatter: "
                 "record to record variability. Different earthquakes shake the same pier differently. What's left out: "
                 "material strengths that vary, a computer model that's never perfect, and construction quality on "
                 "site.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in srcs], lag_ratio=0.3))
        self.sync()
        rows = VGroup()
        for b in (0.4, 0.5, 0.6, 0.7):
            r = 100 * risk_integral(1.5, b, "VI")
            rows.add(VGroup(Text(f"β = {b:.1f}", font_size=24, color=PURPLE_C), Text(f"risk = {r:.2f} %", font_size=24, color=ACCENT)
                            ).arrange(RIGHT, buff=0.6))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.7).shift(DOWN * 1.2)
        rt = VGroup(Text("more scatter, same median", font_size=20, color=MUTED), Text("(illustrative, zone VI)", font_size=18, color=MUTED)).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(rows, UP, buff=0.25).align_to(rows, LEFT)
        self.say("Does it matter? Let's ask the risk integral. Keep the same median, and just widen the fragility's "
                 "scatter, beta, the way extra uncertainty would. Point four. Point five. Point six. Point seven. The "
                 "risk keeps climbing. So adding the missing uncertainties would most likely push the risk up, not "
                 "down.")
        self.play(FadeIn(rt))
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rows], lag_ratio=0.4))
        self.sync()
        self.why("Why does more scatter raise the risk here?",
                 ["the hazard curve is steep: weak shaking is far more common than strong",
                  "a wider fragility gives some chance of collapse even at weak, common shaking",
                  "that new low-end chance, times a big probability of shaking, adds more than is lost at the top"],
                 a_say="Because the hazard curve is steep. Weak shaking is far more common than strong shaking. A wider "
                       "fragility curve gives a little chance of collapse even at weak, common shaking. And that small "
                       "chance, multiplied by a big probability of that shaking happening, adds more risk than it "
                       "removes at the top end.")
        self.clear_all()


# =============================================================================
class C6S10_FutureResearch(LectureScene):
    def construct(self):
        self.section_title("6.5", "Future research direction", "where the next PhDs come from")
        self.clear_all()
        self.set_corner("6.5  Future research")

        hd = self.headline("Every fence is a door")
        self.play(FadeIn(hd))
        self.say("And here's the lovely thing about fences. Every one of them is also a door. Section six point five turns "
                 "the limitations into a research plan. Seven doors. If you're looking for a PhD topic, take notes.")
        doors = VGroup(*[VGroup(RoundedRectangle(width=1.1, height=1.8, corner_radius=0.08, fill_color=PURPLE_C, fill_opacity=0.25,
                                                 stroke_color=PURPLE_C),
                                Text(str(i + 1), font_size=30, color=PURPLE_C, weight=BOLD)) for i in range(7)]
                       ).arrange(RIGHT, buff=0.45)
        for d in doors:
            d[1].move_to(d[0])
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in doors], lag_ratio=0.12))
        self.sync()
        self.clear_all()

        # 1 grades & shapes
        hd = self.headline("Door 1: every grade, every shape")
        self.play(FadeIn(hd))
        icons = VGroup(Square(1.0), Rectangle(width=1.4, height=0.8), Circle(radius=0.55), VGroup(Square(1.0), Square(0.5)),
                       VGroup(Circle(radius=0.55), Circle(radius=0.28)))
        for ic in icons:
            ic.set_style(fill_color=CONCRETE, fill_opacity=0.5, stroke_color=INK, stroke_width=2)
        icons[3][1].set_style(fill_color=BG, fill_opacity=1)
        icons[4][1].set_style(fill_color=BG, fill_opacity=1)
        icons.arrange(RIGHT, buff=0.7).shift(UP * 0.7)
        tt = VGroup(Text("all concrete and steel grades  ·  solid and hollow  ·  concentric and eccentric", font_size=24),
                    Text("→ a complete design guideline for Indian bridges", font_size=28, color=GREEN_C)
                    ).arrange(DOWN, buff=0.3).shift(DOWN * 1.4)
        self.say("Door one, the obvious next step. All the grades of concrete and steel. Solid and hollow sections. "
                 "Concentric and eccentric loading. Do all of that, and you have a complete design guideline for Indian "
                 "bridges.")
        self.play(LaggedStart(*[FadeIn(i, scale=0.8) for i in icons], lag_ratio=0.2))
        self.play(FadeIn(tt))
        self.sync()
        self.clear_all()

        # 2 double curvature
        hd = self.headline("Door 2: double curvature, two hinges, twelve states")
        self.play(FadeIn(hd))
        base = Line(LEFT * 1.0, RIGHT * 1.0, color=MUTED).shift(LEFT * 3.5 + DOWN * 2.2)
        top = Rectangle(width=2.6, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=1).shift(LEFT * 3.5 + UP * 1.9)
        col = VMobject(color=CONCRETE, stroke_width=16)
        col.set_points_smoothly([[-3.5, -2.2, 0], [-3.42, -1.3, 0], [-3.2, -0.15, 0], [-2.98, 1.0, 0], [-2.9, 1.75, 0]])
        top.shift(RIGHT * 0.6)
        h1 = Dot([-3.5, -1.95, 0], radius=0.15, color=ACCENT)
        h2 = Dot([-2.9, 1.5, 0], radius=0.15, color=ACCENT)
        hl1 = Text("hinge at the base", font_size=20, color=ACCENT).next_to(h1, RIGHT, buff=0.3)
        hl2 = Text("hinge at the top", font_size=20, color=ACCENT).next_to(h2, RIGHT, buff=0.3)
        eq_ = VGroup(Text("6 damage states × 2 hinges", font_size=30), Text("= 12 states to track", font_size=34, color=ACCENT, weight=BOLD)
                     ).arrange(DOWN, buff=0.25).shift(RIGHT * 2.8 + UP * 0.4)
        why_ = para("Happens when the pier is fixed into the deck as well as the foundation, so it bends into an S.",
                    size=22, width=5.0, color=MUTED).next_to(eq_, DOWN, buff=0.4)
        self.say("Door two. Double curvature. Some piers are locked into the deck at the top as well as the foundation "
                 "at the bottom. Then, when the deck sways, the pier bends into an S shape. And it can form a plastic "
                 "hinge at both ends.")
        self.play(Create(base), Create(col), FadeIn(top))
        self.play(FadeIn(h1, scale=2), FadeIn(hl1), FadeIn(h2, scale=2), FadeIn(hl2))
        self.play(FadeIn(why_))
        self.sync()
        routes, _ = valid_routes()
        self.say(f"So model two hinges, and track six damage states at each. Twelve states. And remember, six states at "
                 f"one hinge already gave us {len(routes)} sequences. Twelve is going to be a much bigger family tree.")
        self.play(FadeIn(eq_))
        self.sync()
        self.clear_all()

        # 3 multi-pier
        hd = self.headline("Door 3: whole bridges, many piers")
        self.play(FadeIn(hd))
        br, decks, piers = bridge_elevation(n_spans=4, span=2.6, h=2.0)
        br.shift(DOWN * 0.8)
        dis = ["Moderate", "Slight", "Extensive"]
        cols = {"Slight": BLUE_C, "Moderate": GREEN_C, "Extensive": ACCENT}
        tags = VGroup(*[Text(d, font_size=20, color=cols[d]).next_to(p, DOWN, buff=0.35) for p, d in zip(piers, dis)])
        q = Text("so... is the bridge as a whole Slight? Moderate? Extensive?", font_size=26, color=ACCENT).to_edge(DOWN, buff=0.6)
        self.say("Door three. Real bridges have many piers. The framework could handle that, as long as someone "
                 "works out how member level damage adds up to structure level damage. If pier one is moderate, pier two "
                 "is slight, and pier three is extensive, what state is the bridge in? That's the missing link.")
        self.play(FadeIn(br))
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.3))
        self.play(FadeIn(q))
        self.sync()
        self.clear_all()

        # 4-7 as four cards
        hd = self.headline("Doors 4 to 7")
        self.play(FadeIn(hd))
        cards = VGroup()
        for n, t, d, c in (("4", "a shear hinge", "one more damage envelope for shear failure, so the method fits existing, "
                                                   "shear-deficient piers", RED_C),
                           ("5", "foundations and soil", "other foundation types, with soil-structure interaction: base "
                                                         "flexibility and soil damping", ORANGE_C),
                           ("6", "full uncertainty", "add material, modelling and construction-quality uncertainty: fully "
                                                     "probabilistic risk", PURPLE_C),
                           ("7", "risk as losses", "count fatalities and money, not just collapse: risk that speaks to "
                                                   "stakeholders", GREEN_C)):
            box = RoundedRectangle(width=6.0, height=2.0, corner_radius=0.12, stroke_color=c, fill_color=c, fill_opacity=0.08)
            head = VGroup(Text(n, font_size=34, color=c, weight=BOLD), Text(t, font_size=26, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.25)
            body = para(d, size=20, width=5.4, color=MUTED)
            inner = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(box)
            cards.add(VGroup(box, inner))
        cards.arrange_in_grid(2, 2, buff=(0.4, 0.35)).next_to(hd, DOWN, buff=0.4)
        says = ["Door four: a shear hinge model. Add one more damage envelope, for shear failure, and the method suddenly "
                "works for existing piers that don't have enough shear capacity. That's a huge number of old bridges.",
                "Door five: other foundation types, with proper soil structure interaction models. Capture that base "
                "flexibility and soil damping we just talked about.",
                "Door six: full uncertainty. Bring in the material, modelling and construction quality uncertainties, "
                "and the risk becomes fully probabilistic.",
                "And door seven, my favourite: risk in terms of losses. Fatalities. Money. Remember Deierlein's line, back "
                "at the start of Chapter Five? Dollars, downtime and lives. This is where the story was always heading."]
        for c, s in zip(cards, says):
            self.say(s)
            self.play(FadeIn(c, shift=UP * 0.2))
            self.sync(0.3)
        self.clear_all()

        hd = self.headline("The ultimate intent")
        self.play(FadeIn(hd))
        flow = VGroup(box_label("this framework", BLUE_C, 28, w=3.6, h=1.0),
                      box_label("precomputed design charts\nand software tools", ACCENT, 26, w=4.6, h=1.3),
                      box_label("engineers and\npolicymakers", GREEN_C, 28, w=3.6, h=1.3)).arrange(RIGHT, buff=0.6).shift(UP * 0.2)
        arr = VGroup(*[Arrow(flow[i].get_right(), flow[i + 1].get_left(), buff=0.08, color=MUTED, stroke_width=5) for i in range(2)])
        stone = Text("“expected to become the cornerstone of such future developments”", font_size=26, color=MUTED).shift(DOWN * 1.8)
        self.say("And the thesis ends with its big hope. Nobody in a design office is going to run a hundred thousand "
                 "nonlinear analyses before lunch. So the real goal is to turn this framework into precomputed design "
                 "charts and software tools that practising engineers and policymakers can use in minutes. The framework "
                 "is meant to be the cornerstone.")
        self.play(FadeIn(flow[0]))
        self.play(GrowArrow(arr[0]), FadeIn(flow[1]))
        self.play(GrowArrow(arr[1]), FadeIn(flow[2]))
        self.play(FadeIn(stone))
        self.sync()
        self.clear_all()


# =============================================================================
class C6S11_Finale(LectureScene):
    def construct(self):
        self.section_title("Finale", "The eight questions", "told you we'd come back for them")
        self.clear_all()
        self.set_corner("Finale")

        routes, _ = valid_routes()
        fails = sum(1 for c in CATEGORIES for z in ("IV", "V", "VI") if verdict(TABLE_54[c][z], c) == "high")
        answers = [
            f"{len(routes)} damage sequences, through 18 damage scenarios",
            "Yes: near a fault, it changes the response a lot. Use Tri-NRHA in zones IV to VI",
            "3Cb: a range of periods, average of components, horizontals set the factor",
            "Stiff (T1 < 0.3 s): PGA.  Flexible (T1 > 0.5 s): SA at 2 to 3 × T1",
            f"No. And in zones IV, V and VI, {fails} of 9 are above their maximum acceptable risk",
            "Both: too much in zones II and III, about right in IV, too little in V and VI",
            "P, the axial stress ratio, by far",
            "Low to moderate: about 0.02 to 0.05",
        ]
        self.say("Okay. Moment of truth. Remember the eight questions from the very beginning? Let's see how you do. I'll "
                 "ask, you answer in your head, and then I'll reveal. Deal?")
        self.sync()
        for i, (qq, aa) in enumerate(zip(QUESTIONS, answers)):
            num = Text(f"Question {i + 1}", font_size=26, color=ACCENT).to_edge(UP, buff=0.9)
            qt = para(qq, size=36, width=11.0).next_to(num, DOWN, buff=0.4)
            at = para(aa, size=32, width=11.0, color=GREEN_C).shift(DOWN * 1.2)
            box = SurroundingRectangle(at, color=GREEN_C, buff=0.3, corner_radius=0.12)
            self.play(FadeIn(num), FadeIn(qt, shift=UP * 0.2))
            self.say(qq)
            self.sync(1.6)
            self.say(aa.replace("×", "times").replace("T1", "T one").replace("Tri-NRHA", "tri N R H A")
                     .replace("3Cb", "three C b").replace("SA", "S A").replace("PGA", "P G A"))
            self.play(Create(box), FadeIn(at))
            self.sync(0.4)
            self.play(FadeOut(VGroup(num, qt, at, box)), run_time=0.5)
        score = Text("How many did you get?", font_size=44, color=ACCENT, weight=BOLD)
        self.say("So, how many did you get? If it was eight, honestly, you could explain this thesis to a room full of "
                 "engineers. And if it was fewer, no stress at all. Every chapter video is there to rewatch.")
        self.play(Write(score))
        self.sync()
        self.clear_all()

        # the whole thesis in one picture
        hd = self.headline("The whole thesis, in one picture")
        self.play(FadeIn(hd))
        steps = [("materials\n& strains", BLUE_C), ("6 damage\nstates", BLUE_C), ("damage\nenvelope", BLUE_C),
                 ("scale records\n(3Cb)", PURPLE_C), ("Tri-NRHA +\nMSA fragility", PURPLE_C), ("× hazard\n= risk", PURPLE_C),
                 ("risk band per\ncategory", GREEN_C), ("turn P, ρL, ρT\n(shortcuts)", GREEN_C), ("design\nguide", GREEN_C)]
        boxes = VGroup(*[box_label(t, c, 22, w=3.3, h=1.1) for t, c in steps])
        boxes.arrange_in_grid(3, 3, buff=(0.9, 0.55)).next_to(hd, DOWN, buff=0.5)
        arrows = VGroup()
        for i in range(8):
            a, b = boxes[i], boxes[i + 1]
            if (i + 1) % 3 == 0:
                arrows.add(Arrow(a.get_bottom(), b.get_top() + (a.get_x() - b.get_x()) * RIGHT * 0, buff=0.05, color=MUTED))
            else:
                arrows.add(Arrow(a.get_right(), b.get_left(), buff=0.05, color=MUTED))
        # the arrows from the end of one row go to the start of the next: draw them as elbow lines
        for k, i in enumerate((2, 5)):
            a, b = boxes[i], boxes[i + 1]
            mid_y = (a.get_bottom()[1] + b.get_top()[1]) / 2
            elbow = VMobject(color=MUTED, stroke_width=3).set_points_as_corners(
                [a.get_bottom(), [a.get_x(), mid_y, 0], [b.get_x(), mid_y, 0], b.get_top() + UP * 0.12])
            tip = Triangle(fill_color=MUTED, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI).move_to(b.get_top() + UP * 0.08)
            arrows[i] = VGroup(elbow, tip)
        labels = VGroup(*[Text(t, font_size=20, color=c).next_to(boxes[3 * r], LEFT, buff=0.25)
                          for r, (t, c) in enumerate((("Ch 3", BLUE_C), ("Ch 4", PURPLE_C), ("Ch 5", GREEN_C)))])
        self.say("And here's the whole thesis, in one picture. Materials and strains give us six damage states, and the "
                 "damage envelope. Then we scale the records with three C b, run three directional analyses to build "
                 "the fragility, and multiply by the hazard to get risk. Then we give each category a risk band, turn "
                 "the three knobs with the help of the shortcuts, and out comes a design guide.")
        per = max(0.4, self.left() / 9 * 0.8)
        for i, b in enumerate(boxes):
            self.play(FadeIn(b, scale=0.9), run_time=min(0.6, per))
            if i < 8:
                self.play(Create(arrows[i]), run_time=0.25)
        self.play(FadeIn(labels))
        self.sync()
        self.clear_all()

        # closing
        road, st = chapter_road(labels=["Introduction", "Literature", "Damage", "Risk", "Design", "Summary"], y=1.4)
        self.play(FadeIn(road))
        fin = VGroup(Text("Six chapters. One pier. One question:", font_size=32, color=INK),
                     Text("how safe is safe enough, and how do we build exactly that?", font_size=30, color=ACCENT)
                     ).arrange(DOWN, buff=0.25).shift(DOWN * 1.0)
        self.say("Six chapters. One kind of pier. And one question underneath it all. How safe is safe enough, and how "
                 "do we build exactly that, every time, everywhere in the country?")
        self.play(*[st[i][0].animate.set_color(ACCENT) for i in range(6)], run_time=1.5)
        self.play(FadeIn(fin))
        self.sync()
        self.clear_all()
        q = para("“... it is in contributing effectively to the reduction of losses and the improvement of safety. "
                 "We must never forget this.”", size=32, width=11.0).shift(UP * 0.5)
        who = Text("C. Allin Cornell and Helmut Krawinkler", font_size=24, color=ACCENT).next_to(q, DOWN, buff=0.4)
        self.say("Let's finish where the chapter started. It's not about predicting performance. It's about reducing "
                 "losses and improving safety. We must never forget this.")
        self.play(FadeIn(q), FadeIn(who))
        self.sync()
        self.play(FadeOut(q), FadeOut(who))
        thanks = VGroup(Text("Thank you for watching", font_size=48, weight=BOLD),
                        Text("Uniform Risk-Based Earthquake-Resistant Design of Single-Column RC Bridge Piers", font_size=22, color=MUTED),
                        Text("Trishit Chandra, IIT Madras, 2025", font_size=24, color=MUTED)).arrange(DOWN, buff=0.35)
        if thanks[1].width > 12.4:
            thanks[1].scale_to_fit_width(12.4)
        self.say("That's the end of the series. Thank you so much for sticking with me through all six chapters. Now go "
                 "and design something that stays standing!")
        self.play(FadeIn(thanks[0], shift=UP * 0.2))
        self.play(FadeIn(thanks[1:]))
        self.sync()
        self.wait(2)
        self.clear_all()
