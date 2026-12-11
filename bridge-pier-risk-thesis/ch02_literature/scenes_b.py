"""Chapter 2, part B: lessons learnt from past earthquakes (2.2: superstructure, bearing, substructure,
foundation, soil) and the bridge design Standards of six countries (2.3, Tables 2.3 to 2.7)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403


def failure_tag(text, color=RED_C):
    t = Text(text, font_size=20, color=color)
    return t


# =============================================================================
class C2S04_LessonsTop(LectureScene):
    """2.2 intro, 2.2.1 superstructure, 2.2.2 bearing."""

    def construct(self):
        self.section_title("2.2", "Lessons learnt from past earthquakes",
                           "superstructure, bearing, substructure, foundation, soil")
        self.say("Section two point two, and fair warning: this one has some dramatic footage, at least in our "
                 "drawings. Every rule in a bridge design Standard has a story behind it, and usually that story is "
                 "a bridge that failed. This section reviews the key failures of bridges "
                 "and bridge components in past earthquakes, limited to the kind of bridge this thesis studies. "
                 "These lessons became the basic design and detailing checks that were added, one by one, to "
                 "bridge Standards worldwide, whatever design method is used.")
        self.sync()
        self.clear_all()

        hd = self.headline("Five components, five families of failure")
        self.play(FadeIn(hd))
        grp, decks, piers = bridge_elevation(n_spans=3, span=3.2, h=2.0)
        grp.shift(DOWN * 1.2)
        brgs = VGroup(*[Rectangle(width=0.3, height=0.08, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                        .move_to([p.get_x() + dx, p.get_top()[1] + 0.04, 0]) for p in piers for dx in (-0.12, 0.12)])
        fnds = VGroup(*[Rectangle(width=1.0, height=0.3, fill_color=MUTED, fill_opacity=0.7, stroke_color=INK, stroke_width=1)
                        .move_to([p.get_x(), p.get_bottom()[1] - 0.15, 0]) for p in piers])
        soil = Rectangle(width=12, height=1.0, fill_color="#3b3326", fill_opacity=0.6, stroke_width=0).next_to(grp[0], DOWN, buff=0)
        self.play(FadeIn(soil), FadeIn(grp), FadeIn(fnds), FadeIn(brgs))
        lbl = [("superstructure (deck)", decks[1], UP, BLUE_C), ("bearing", brgs[2], RIGHT, ACCENT),
               ("substructure (pier)", piers[0], LEFT, GREEN_C), ("foundation", fnds[1], RIGHT, PURPLE_C),
               ("soil", soil, DOWN, CONCRETE)]
        tags = VGroup()
        for t, m, d, c in lbl:
            tx = Text(t, font_size=22, color=c)
            if d is UP:
                tx.next_to(m, UP, buff=0.35)
            elif d is DOWN:
                tx.move_to(soil.get_center())
            elif d is RIGHT:
                tx.next_to(m, RIGHT, buff=0.6)
            else:
                tx.next_to(m, LEFT, buff=0.5)
            tags.add(tx)
        self.say("The failures are grouped by the component that failed: the superstructure, the bearings, the "
                 "substructure, the foundation, and the soil itself. We go from the top of the bridge down to "
                 "the ground. Real photographs of these failures are in the thesis, in Figures two point two to "
                 "two point twelve; here we rebuild each one as a simple animation, so we can see why it "
                 "happened.")
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.4), run_time=3)
        self.sync()
        self.clear_all()

        # ---------------- 2.2.1 superstructure
        self.set_corner("2.2.1  Superstructure")
        hd = self.headline("2.2.1  Superstructure: meant to stay elastic")
        self.play(FadeIn(hd))
        txt = VGroup(bullet_text("it carries the traffic: damage is always avoided", 26),
                     bullet_text("rare exception: deck made the weak link when the pier is hard to repair", 26),
                     bullet_text("simply-supported decks feel no sway moments: no flexural damage", 26),
                     bullet_text("but they can still fall off: three ways", 26, color=RED_C)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.2)
        self.say("The superstructure is the component that carries the traffic, so damage to it is always "
                 "avoided; it is designed to stay essentially elastic. In rare cases it is deliberately made the "
                 "weak link, when repairing the substructure would be much harder and the traffic is light. A "
                 "simply-supported deck does not even feel moments from the sway of the piers, so it has no "
                 "reason to be damaged in bending. But it can still fail, by falling off its supports. There are "
                 "three ways.")
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in txt], lag_ratio=0.5), run_time=4)
        self.sync()
        self.clear_all()

        # (1) seat width: out-of-phase
        hd = self.headline("(1) Inadequate seat width: Nishinomiya-ko bridge, Kobe 1995")
        self.play(FadeIn(hd))
        t = ValueTracker(0)
        g0 = Line(LEFT * 6, RIGHT * 6, color=MUTED).shift(DOWN * 2.6)
        TA, TB = 0.9, 1.55
        amp = 0.32

        def uA():
            return amp * np.sin(2 * np.pi * t.get_value() / TA)

        def uB():
            return amp * np.sin(2 * np.pi * t.get_value() / TB)
        # unit A: stiff (wide) pier carrying deck A; unit B: flexible (slender) pier carrying deck B.
        # Deck A's right end rests on a short seat (ledge) projecting from deck B's left end.
        pierA = always_redraw(lambda: bent_column(LEFT * 2.8 + DOWN * 2.6, 2.8, 0.7, uA()))
        pierB = always_redraw(lambda: bent_column(RIGHT * 2.8 + DOWN * 2.6, 2.8, 0.3, uB()))
        deckA = always_redraw(lambda: Rectangle(width=5.4, height=0.3, fill_color=BLUE_C, fill_opacity=0.35, stroke_color=BLUE_C)
                              .move_to([-2.8 + uA(), 0.35, 0]))
        deckB = always_redraw(lambda: VGroup(
            Rectangle(width=5.2, height=0.3, fill_color=GREEN_C, fill_opacity=0.35, stroke_color=GREEN_C).move_to([2.9 + uB(), 0.35, 0]),
            Rectangle(width=0.7, height=0.15, fill_color=GREEN_C, fill_opacity=0.6, stroke_color=GREEN_C).move_to([-0.05 + uB(), 0.125, 0])))
        capL = VGroup()
        capR = VGroup()
        la = Text("unit A: stiff pier, T = 0.9 s", font_size=20, color=BLUE_C).move_to(LEFT * 2.8 + DOWN * 3.1)
        lb = Text("unit B: flexible pier, T = 1.55 s", font_size=20, color=GREEN_C).move_to(RIGHT * 2.8 + DOWN * 3.1)
        seat_l = Text("seat", font_size=18, color=GREEN_C).move_to([-0.05, -0.2, 0])
        self.say("Picture two neighbouring parts of a bridge that vibrate as separate units along the length "
                 "of the bridge: one on short, stiff piers, one on tall, flexible piers. Their fundamental "
                 "natural periods are different. Here, nought point nine seconds and one point five five "
                 "seconds.")
        self.play(Create(g0), FadeIn(pierA), FadeIn(pierB), FadeIn(deckA), FadeIn(deckB), FadeIn(la), FadeIn(lb), FadeIn(seat_l))
        self.sync()
        gap = VGroup()
        rel = always_redraw(lambda: DecimalNumber(abs(uA() - uB()) / amp * 20, num_decimal_places=0, font_size=30,
                                                  color=RED_C).move_to(UP * 2.0))
        rel_l = Text("relative displacement at the joint (cm, illustrative)", font_size=20, color=RED_C).next_to(rel, UP, buff=0.1)
        self.say("When the ground shakes, the two units do not move together. Sometimes they swing the same way, "
                 "in phase, and sometimes in opposite directions, out of phase. Watch the number on top: the "
                 "relative displacement between the two units keeps changing, and out of phase it is largest, "
                 "close to the sum of both movements.")
        self.add(gap)
        self.play(FadeIn(rel), FadeIn(rel_l))
        self.play(t.animate.set_value(6), run_time=12, rate_func=linear)
        self.sync()
        self.remove(gap)
        seat = Text("seat width must exceed the largest relative displacement, with margin", font_size=24, color=ACCENT).to_edge(DOWN, buff=0.15)
        self.say("Now, a deck resting on a narrow seat has only a few centimetres of support. If the out-of-phase "
                 "relative displacement is larger than the seat, the deck slides off and falls. That is what "
                 "happened to the Nishinomiya-ko bridge in the nineteen ninety-five Kobe earthquake, in Figure "
                 "two point two. So an adequate seat width is a simple but essential check to keep the massive "
                 "superstructure from unseating along the bridge.")
        self.play(FadeOut(la), FadeOut(lb), FadeIn(seat))
        self.sync()
        self.why("Why does the out-of-phase case govern, not the in-phase case?",
                 ["In phase, both units move the same way: the gap hardly changes.",
                  "Out of phase, one moves left while the other moves right.",
                  "The gap then changes by the sum of both displacements.",
                  "Different periods guarantee that out-of-phase moments will occur."],
                 a_say="Because in phase, both units move the same way, so the distance between them hardly "
                       "changes. Out of phase, one moves left while the other moves right, and the gap changes by "
                       "the sum of the two displacements. With different periods, the two units keep drifting in "
                       "and out of step, so out-of-phase moments are guaranteed to happen during long shaking. The "
                       "seat must survive the worst of them.",
                 width=12)
        self.clear_all()

        # (2) transverse: plan view
        hd = self.headline("(2) No lateral restrainer: a bridge on Route 5, Chile 2010")
        self.play(FadeIn(hd))
        cap = Rectangle(width=2.0, height=3.6, fill_color=CONCRETE, fill_opacity=0.5, stroke_color=INK).shift(DOWN * 0.4)
        dl = Rectangle(width=4.5, height=2.4, fill_color=BLUE_C, fill_opacity=0.3, stroke_color=BLUE_C).next_to(cap.get_center(), LEFT, buff=0.04)
        dr = Rectangle(width=4.5, height=2.4, fill_color=GREEN_C, fill_opacity=0.3, stroke_color=GREEN_C).next_to(cap.get_center(), RIGHT, buff=0.04)
        plan = Text("plan view: two deck ends resting on a pier cap", font_size=20, color=MUTED).next_to(cap, DOWN, buff=0.3)
        self.say("The same thing can happen across the bridge. Here is a plan view, looking down on a pier cap with "
                 "two deck ends sitting on it. If the two vibration units have different periods in the transverse "
                 "direction, the same asynchronous vibration occurs, and a deck can slide sideways off the cap.")
        self.play(FadeIn(cap), FadeIn(dl), FadeIn(dr), FadeIn(plan))
        self.play(dl.animate.shift(UP * 0.5), dr.animate.shift(DOWN * 0.5), run_time=0.8)
        self.play(dl.animate.shift(DOWN * 1.0), dr.animate.shift(UP * 1.0), run_time=0.8)
        self.play(dr.animate.shift(UP * 1.6).set_opacity(0.15), run_time=1)
        fell = Text("unseated", font_size=24, color=RED_C).next_to(dr, RIGHT, buff=0.2)
        self.play(FadeIn(fell))
        self.sync()
        self.play(FadeOut(fell), dl.animate.move_to(cap.get_center() + LEFT * 2.29), dr.animate.move_to(cap.get_center() + RIGHT * 2.29).set_fill(opacity=0.3).set_stroke(opacity=1))
        keys = VGroup(*[Rectangle(width=0.35, height=0.4, fill_color=ACCENT, fill_opacity=0.9, stroke_width=0)
                        .move_to(cap.get_center() + RIGHT * sx * 0.55 + UP * sy * 1.45) for sx in (-1, 1) for sy in (-1, 1)])
        kt = Text("lateral restrainers (shear keys), cast with the pier cap", font_size=22, color=ACCENT).next_to(cap, UP, buff=0.2)
        self.say("The cure: lateral restrainers on both sides of the superstructure, cast monolithically with the "
                 "pier cap or the abutment, sometimes called shear keys. Now the deck can move only a little "
                 "sideways before the restrainer stops it. A bridge on Route five in the twenty ten Chile "
                 "earthquake lost its deck in exactly this transverse way, in Figure two point three.")
        self.play(FadeIn(keys), FadeIn(kt))
        self.play(dl.animate.shift(UP * 0.1), dr.animate.shift(DOWN * 0.1), run_time=0.4)
        self.play(dl.animate.shift(DOWN * 0.2), dr.animate.shift(UP * 0.2), run_time=0.4)
        self.play(dl.animate.shift(UP * 0.1), dr.animate.shift(DOWN * 0.1), run_time=0.4)
        self.sync()
        self.clear_all()

        # (3) pounding and STUs
        hd = self.headline("(3) Pounding: Puente Los Echevers, Chile 2010")
        self.play(FadeIn(hd))
        tt = ValueTracker(0)
        gL = always_redraw(lambda: Rectangle(width=4.5, height=0.35, fill_color=BLUE_C, fill_opacity=0.35, stroke_color=BLUE_C)
                           .move_to(LEFT * 2.32 + UP * 0.6 + RIGHT * max(-0.25, 0.28 * np.sin(2 * np.pi * tt.get_value() / 0.9))))
        gR = always_redraw(lambda: Rectangle(width=4.5, height=0.35, fill_color=GREEN_C, fill_opacity=0.35, stroke_color=GREEN_C)
                           .move_to(RIGHT * 2.32 + UP * 0.6 + RIGHT * min(0.25, 0.28 * np.sin(2 * np.pi * tt.get_value() / 1.55))))
        bang = always_redraw(lambda: Star(n=8, outer_radius=0.35, color=RED_C, fill_opacity=0.8).move_to(UP * 0.6)
                             .set_opacity(1.0 if (0.28 * np.sin(2 * np.pi * tt.get_value() / 0.9) - 0.28 * np.sin(2 * np.pi * tt.get_value() / 1.55)) > 0.05 else 0))
        sup = VGroup(Line(LEFT * 5, RIGHT * 5, color=MUTED).shift(DOWN * 0.2))
        self.say("Third: pounding. With asynchronous vibration, and especially with skew spans, adjacent spans can "
                 "hit each other. Each impact damages the deck ends, and the hammering can push a span off its "
                 "seat. The Puente Los Echevers bridge, in the twenty ten Chile earthquake, collapsed this way, in "
                 "Figure two point four.")
        self.play(FadeIn(sup), FadeIn(gL), FadeIn(gR))
        self.add(bang)
        self.play(tt.animate.set_value(5), run_time=8, rate_func=linear)
        self.remove(bang)
        self.sync()
        stu = VGroup(Rectangle(width=0.6, height=0.18, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(UP * 0.6))
        stt = para("Lesson: good configuration (straight spans, similar periods of adjacent units). If the configuration "
                   "must be complex, use earthquake protection devices such as Shock Transmission Units (STUs).",
                   size=22, width=11.5, color=ACCENT).shift(DOWN * 1.6)
        self.say("This again highlights the first of our seven attributes: good configuration, with straight spans "
                 "rather than skew ones, and similar natural periods for adjacent units. When the configuration is "
                 "bound to be complex, earthquake protection devices can be used. For example, shock transmission "
                 "units, S T U s.")
        self.play(FadeIn(stt))
        self.sync()
        self.why("How can a Shock Transmission Unit allow movement and also lock the spans?",
                 ["It is like a car seat-belt, or a syringe with a tiny hole.",
                  "Slow movement (temperature, creep): fluid flows, little force: free.",
                  "Fast movement (earthquake, braking): fluid cannot flow: locked.",
                  "Locked spans move together as one unit: no pounding."],
                 a_say="It works like a car seat-belt, or a syringe with a tiny hole. A slow movement, like thermal "
                       "expansion over a day, lets the fluid inside flow through the small opening, so the device "
                       "offers almost no resistance and the deck breathes freely. A sudden movement, like an "
                       "earthquake, tries to push the fluid faster than it can flow, so the device locks. The "
                       "adjacent spans are then tied together and vibrate as a single unit, which completely "
                       "removes the chance of pounding.",
                 width=12)
        self.add(stu)
        self.clear_all()

        # ---------------- 2.2.2 bearing
        self.set_corner("2.2.2  Bearing")
        hd = self.headline("2.2.2  Bearing: Surajbadi bridge, Bhuj 2001")
        self.play(FadeIn(hd))
        self.say("Section two point two point two, bearings. Under daily loads, bearings let the superstructure "
                 "breathe, expanding and contracting, while passing its forces down to the substructure. In "
                 "strong shaking, bearings cannot transfer the huge inertia forces, so separate longitudinal and "
                 "lateral restrainers do that job, and also stop unseating. But under mild to moderate shaking, "
                 "bearings are sometimes designed to pass the inertia force on, without damage.")
        cap = Rectangle(width=3.2, height=0.6, fill_color=CONCRETE, fill_opacity=0.8, stroke_color=INK).shift(DOWN * 1.2)
        pc = Rectangle(width=0.8, height=1.6, fill_color=CONCRETE, fill_opacity=0.8, stroke_color=INK).next_to(cap, DOWN, buff=0)
        brg = Rectangle(width=1.0, height=0.3, fill_color=ACCENT, fill_opacity=0.9, stroke_color=INK).next_to(cap, UP, buff=0)
        dk = Rectangle(width=6, height=0.5, fill_color=BLUE_C, fill_opacity=0.35, stroke_color=BLUE_C).next_to(brg, UP, buff=0)
        anch = VGroup(*[Line(brg.get_center() + RIGHT * dx + UP * 0.45, brg.get_center() + RIGHT * dx + DOWN * 0.5, color=RED_C, stroke_width=4) for dx in (-0.35, 0.35)])
        self.play(FadeIn(pc), FadeIn(cap), FadeIn(brg), FadeIn(dk))
        self.sync()
        un = Text("unanchored: the force has no path", font_size=24, color=RED_C).to_edge(DOWN, buff=0.4)
        self.say("That is only possible if the bearing is properly anchored, to both the superstructure and the "
                 "substructure. Without anchors, friction alone holds the bearing. When the inertia force exceeds "
                 "friction, the bearing walks out from under the deck, and the deck can unseat even in moderate "
                 "shaking. In the two thousand and one Bhuj earthquake in Gujarat, the Surajbadi bridge showed "
                 "exactly this: unanchored bearings displaced, and the unrestrained deck was damaged, in Figure "
                 "two point five.")
        self.play(FadeIn(un))
        self.play(brg.animate.shift(RIGHT * 0.9).rotate(-0.15), dk.animate.shift(RIGHT * 0.5 + DOWN * 0.08), run_time=1.6)
        self.sync()
        self.play(brg.animate.shift(LEFT * 0.9).rotate(0.15), dk.animate.shift(LEFT * 0.5 + UP * 0.08), FadeOut(un), run_time=1)
        ok = Text("anchored to deck and to pier cap: the force has a path", font_size=24, color=GREEN_C).to_edge(DOWN, buff=0.4)
        self.say("With anchor bolts into the deck above and the pier cap below, the force has a path, and the "
                 "bearing stays put.")
        self.play(Create(anch), FadeIn(ok))
        self.sync()
        self.recap(["Superstructure: meant to stay elastic",
                    "Enough seat width, so the deck can't unseat",
                    "Lateral restrainers (shear keys) stop sideways falls",
                    "Pounding: shock transmission units lock spans when it shakes",
                    "Bearings anchored to deck and pier cap"],
                   "Quick recap. The deck should stay elastic. Give it enough seat so it can't fall off, and lateral "
                   "restrainers so it can't slide off sideways. Shock transmission units lock the spans together "
                   "only when it shakes, so they don't pound. And anchor the bearings, so the force has a path.")


# =============================================================================
class C2S05_LessonsBottom(LectureScene):
    """2.2.3 substructure, 2.2.4 foundation, 2.2.5 soil."""

    def construct(self):
        self.section_title("2.2.3", "Substructure", "the component meant to take the damage")
        self.say("Section two point two point three, the substructure, and this is the star of the whole thesis: "
                 "the pier. Here's the twist. Of all the components, the substructure is the one we deliberately "
                 "design to take most of the damage in strong shaking. But the mode and the severity of "
                 "that damage must be anticipated in the design. The preferred mode is a flexural hinge at the base "
                 "of the pier when the deck sits on bearings, and at both the base and the top when the deck is "
                 "built integrally with the pier.")
        self.sync()
        self.clear_all()

        # pier with hinge positions
        hd = self.headline("Where the hinge should form")
        self.play(FadeIn(hd))
        bA = LEFT * 3 + DOWN * 2.8
        bB = RIGHT * 3 + DOWN * 2.8
        pA = Rectangle(width=0.5, height=3.6, fill_color=CONCRETE, fill_opacity=0.85, stroke_color=INK).move_to(bA + UP * 1.8)
        dA = Rectangle(width=3, height=0.3, fill_color=CONCRETE, fill_opacity=0.85, stroke_color=INK).move_to(bA + UP * 3.85)
        brA = Rectangle(width=0.4, height=0.1, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(bA + UP * 3.65)
        pB = Rectangle(width=0.5, height=3.6, fill_color=CONCRETE, fill_opacity=0.85, stroke_color=INK).move_to(bB + UP * 1.8)
        dB = Rectangle(width=3, height=0.3, fill_color=CONCRETE, fill_opacity=0.85, stroke_color=INK).move_to(bB + UP * 3.75)
        hA = Ellipse(width=0.8, height=0.4, color=RED_C).move_to(bA + UP * 0.25)
        hB = VGroup(Ellipse(width=0.8, height=0.4, color=RED_C).move_to(bB + UP * 0.25),
                    Ellipse(width=0.8, height=0.4, color=RED_C).move_to(bB + UP * 3.35))
        tA = Text("bearing-supported deck:\nhinge at the base (cantilever)", font_size=20).next_to(pA, DOWN, buff=0.15)
        tB = Text("deck integral with pier:\nhinges at base and top", font_size=20).next_to(pB, DOWN, buff=0.15)
        VGroup(pA, dA, brA, pB, dB, hA, hB).shift(UP * 0.5)
        self.play(FadeIn(VGroup(pA, dA, brA, pB, dB)), FadeIn(tA), FadeIn(tB))
        self.play(Create(hA), Create(hB))
        self.say("Why two different answers? Look at the moment diagram under a sideways force at the top. A pier "
                 "on bearings is a cantilever: the moment is zero at the top, where the bearing cannot hold a "
                 "moment, and largest at the base. A pier built into the deck is restrained at both ends, so it "
                 "bends in double curvature, with large moments at both ends. Hinges form where moments are "
                 "largest. Getting that hinge, and only that hinge, needs four basic detailing checks. Each one was "
                 "learnt from a collapse.")
        self.sync()
        self.clear_all()

        def cage(base, h=4.0, w=0.8, bars_to=1.0, ties=None, hooked=True, color=CONCRETE):
            g = VGroup()
            body = Rectangle(width=w, height=h, fill_color=color, fill_opacity=0.35, stroke_color=INK).move_to(base + UP * h / 2)
            g.add(body)
            for dx in (-w / 2 + 0.1, w / 2 - 0.1):
                g.add(Line(base + RIGHT * dx + DOWN * 0.5, base + RIGHT * dx + UP * h * bars_to, color=RED_C, stroke_width=3))
                if hooked:
                    g.add(Line(base + RIGHT * dx + DOWN * 0.5, base + RIGHT * (dx + np.sign(dx) * 0.35) + DOWN * 0.5,
                               color=RED_C, stroke_width=3))
            ties = ties if ties is not None else np.linspace(0.1, h - 0.1, 14)
            for y in ties:
                g.add(Line(base + LEFT * (w / 2 - 0.08) + UP * y, base + RIGHT * (w / 2 - 0.08) + UP * y, color=GREEN_C, stroke_width=2))
            return g

        # (1) curtailment
        hd = self.headline("(1) Curtail longitudinal bars properly: Hanshin expressway, Kobe 1995")
        self.play(FadeIn(hd))
        base = LEFT * 3 + DOWN * 2.8
        g = Line(base + LEFT * 1.5, base + RIGHT * 1.5, color=MUTED)
        c1 = cage(base, bars_to=1.0)
        extra = VGroup(*[Line(base + RIGHT * dx + DOWN * 0.3, base + RIGHT * dx + UP * 1.8, color=ACCENT, stroke_width=3) for dx in (-0.2, 0.2)])
        lab = Text("extra bars stop here", font_size=20, color=ACCENT).next_to(base + UP * 1.8, RIGHT, buff=0.9)
        self.say("Lesson one: curtail the longitudinal bars at proper locations. Designers often stop some of the "
                 "longitudinal bars partway up a pier, because the moment from the analysis drops off with height. "
                 "In the Hanshin expressway in Kobe, nineteen ninety-five, bars were cut off too early.")
        self.play(Create(g), FadeIn(c1))
        self.play(Create(extra), FadeIn(lab))
        self.sync()
        ax = Axes(x_range=[0, 1.2, 0.5], y_range=[0, 4, 1], x_length=3, y_length=4, axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 2.8 + DOWN * 0.8)
        dem = ax.plot_line_graph([1.0, 0.0], [0, 4], add_vertex_dots=False, line_color=BLUE_C)
        capc = ax.plot_line_graph([1.15, 1.15, 0.7, 0.7], [0, 1.8, 1.8, 4], add_vertex_dots=False, line_color=ACCENT)
        lt = VGroup(Text("moment demand", font_size=18, color=BLUE_C), Text("moment capacity", font_size=18, color=ACCENT)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.2)
        self.say("Here is the moment demand along the height, a triangle, and the moment capacity of the "
                 "section, which drops in a step where the bars stop. The step sits very close to the demand "
                 "line. Remember, the hinge at the base will develop its overstrength, so the real demand line is "
                 "steeper and higher than the design one.")
        self.play(Create(ax), Create(dem), Create(capc), FadeIn(lt))
        dem2 = ax.plot_line_graph([1.25, 0.0], [0, 4], add_vertex_dots=False, line_color=RED_C)
        cross = Dot(ax.c2p(0.7, 1.75 * 4 / 4.0 * 1.0 + 0.0), color=RED_C).move_to(ax.c2p(0.703, 1.75))
        self.play(Create(dem2), FadeIn(cross))
        hinge_mid = Ellipse(width=1.2, height=0.45, color=RED_C, stroke_width=5).move_to(base + UP * 1.85)
        self.say("When the real demand line crosses the reduced capacity just above the cut-off, a plastic hinge "
                 "forms at mid-height. And at mid-height the transverse reinforcement was never designed for a "
                 "hinge: there is not enough confinement to survive it. The piers of the Hanshin expressway failed "
                 "at mid-height and the whole viaduct toppled, Figure two point six. So: curtail bars only where "
                 "even the overstrength demand stays below the reduced capacity, so the hinge forms where we want "
                 "it.")
        self.play(Create(hinge_mid))
        self.sync()
        self.clear_all()

        # (2) development length
        hd = self.headline("(2) Develop the bars into the footing: Route 210/5, San Fernando 1971")
        self.play(FadeIn(hd))
        bL = LEFT * 3.2 + DOWN * 1.8
        bR = RIGHT * 3.2 + DOWN * 1.8
        fL = Rectangle(width=2.6, height=1.0, fill_color=MUTED, fill_opacity=0.5, stroke_color=INK).move_to(bL + DOWN * 0.5)
        fR = Rectangle(width=2.6, height=1.0, fill_color=MUTED, fill_opacity=0.5, stroke_color=INK).move_to(bR + DOWN * 0.5)
        cL = cage(bL, h=3.2, hooked=False)
        cR = cage(bR, h=3.2, hooked=True)
        lL = Text("straight bars, short embedment", font_size=20, color=RED_C).next_to(fL, DOWN, buff=0.2)
        lR = Text("bars bent at 90°, full development length", font_size=20, color=GREEN_C).next_to(fR, DOWN, buff=0.2)
        self.say("Lesson two: give the longitudinal bars an adequate development length into the footing. A bridge "
                 "pier on the Route two ten, Route five separation collapsed in the nineteen seventy-one San "
                 "Fernando earthquake, Figure two point seven. Its bars went straight into the pile cap, with no "
                 "bend, and not deep enough.")
        self.play(FadeIn(fL), FadeIn(fR), FadeIn(cL), FadeIn(cR), FadeIn(lL), FadeIn(lR))
        self.sync()
        self.why("Why does a bar need a 'development length'?",
                 ["A bar holds on to concrete only through bond along its surface.",
                  "Bar force = bond stress × perimeter × embedded length.",
                  "To develop the full yield force f_y A_s, the length must be long enough:",
                  "L_d = f_y d_b / (4 τ_bd).  Too short, and the bar slides out."],
                 a_say="A bar holds on to concrete only through bond, the grip along its surface. The force a bar can "
                       "pass to the concrete equals the bond stress, times the bar's perimeter, times the embedded "
                       "length. For the bar to reach its full yield force, f y times its area, that length must be "
                       "long enough: L d equals f y times the bar diameter, over four times the design bond stress. "
                       "With too short a length, the concrete lets go before the steel yields, and the bar simply "
                       "slides out.",
                 width=12)
        self.say("Without enough length or a bend, the strong shaking pulled the bars smoothly out of the cap, and "
                 "the pier lost its connection to the ground. With a ninety degree bend and the full development "
                 "length, the bar yields long before it can pull out.")
        self.play(cL.animate.shift(UP * 0.7).rotate(-0.12, about_point=bL + UP * 0.7), run_time=1.5)
        self.sync()
        self.clear_all()

        # (3) shear along height
        hd = self.headline("(3) Enough ties along the height: I-10 freeway, Northridge 1994")
        self.play(FadeIn(hd))
        b3 = LEFT * 3 + DOWN * 2.8
        c3 = cage(b3, h=4.0, ties=np.linspace(0.2, 3.8, 5))
        g3 = Line(b3 + LEFT * 1.4, b3 + RIGHT * 1.4, color=MUTED)
        self.say("Lesson three: provide enough transverse reinforcement, the ties or hoops, along the whole height "
                 "of the pier. Piers with enough longitudinal steel, properly detailed, still failed in brittle "
                 "shear because their ties were too far apart, as on the I ten freeway in the nineteen ninety-four "
                 "Northridge earthquake, Figure two point eight.")
        self.play(Create(g3), FadeIn(c3))
        self.sync()
        crack = VGroup(*[Line(b3 + UP * (1.2 + 0.5 * i) + LEFT * 0.4, b3 + UP * (2.0 + 0.5 * i) + RIGHT * 0.4, color=RED_C, stroke_width=4) for i in range(3)])
        self.play(Create(crack))
        eqs = VGroup(MathTex(r"V_n = V_c + V_s", font_size=40),
                     MathTex(r"V_s = \frac{A_{sv}\, f_{y}\, d}{s}", font_size=40, color=GREEN_C),
                     Text("background: the usual shear capacity model of an RC section", font_size=18, color=MUTED)).arrange(DOWN, buff=0.3).move_to(RIGHT * 2.8 + UP * 0.3)
        self.say("Why do ties matter so much? As background: the shear capacity of a reinforced concrete section, "
                 "V n, is the contribution of the concrete, V c, plus the contribution of the ties, V s. V s equals "
                 "the tie area times its yield strength times the effective depth, divided by the spacing s. Each "
                 "tie crossing a diagonal crack holds it closed. Wide spacing means fewer ties cross each crack, so "
                 "the shear capacity is small, and the pier fails in shear before it can bend.")
        self.play(Write(eqs))
        self.sync()
        col = Text("after shear failure, the pier often collapsed under gravity alone", font_size=22, color=RED_C).to_edge(DOWN, buff=0.3)
        self.say("And here is the worst part. After the shear failure, the piers often collapsed under the gravity "
                 "load alone, as at the I one eighteen Mission Gothic undercrossing. That is why shear failure was "
                 "recognised, already in the nineteen seventies, as an undesirable mode of damage.")
        self.play(FadeIn(col), c3.animate.apply_function(lambda p: p + np.array([0, -0.6 * max(0, (p[1] - (b3[1] + 1.5))) / 2.5, 0])), run_time=1.5)
        self.sync()
        self.clear_all()

        # (4) ties in plastic hinge region
        hd = self.headline("(4) Extra ties in the hinge region: San Fernando 1971")
        self.play(FadeIn(hd))
        b4 = LEFT * 3 + DOWN * 2.8
        g4 = Line(b4 + LEFT * 1.4, b4 + RIGHT * 1.4, color=MUTED)
        c4 = cage(b4, h=4.0, ties=np.linspace(0.2, 3.8, 10))
        hz = Rectangle(width=1.1, height=1.0, stroke_color=RED_C, stroke_width=3).move_to(b4 + UP * 0.5)
        self.say("Lesson four is subtler. Some piers had enough ties, spaced uniformly along the height, and they "
                 "still failed in shear, right inside the plastic hinge region, as in a bridge in the nineteen "
                 "seventy-one San Fernando earthquake, Figure two point nine. Why there?")
        self.play(Create(g4), FadeIn(c4), Create(hz))
        self.sync()
        ax = Axes(x_range=[0, 8, 2], y_range=[0, 1.6, 0.5], x_length=5.5, y_length=3.3, axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 2.6 + DOWN * 0.6)
        xl = Text("displacement ductility μ", font_size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
        cap_curve = ax.plot(lambda m: 1.35 if m < 2 else (1.35 - 0.12 * (m - 2) if m < 6 else 0.87), x_range=[0, 8, 0.01], color=GREEN_C)
        dem_curve = ax.plot(lambda m: min(1.0, 0.5 * m) if m < 2 else 1.0, x_range=[0, 8, 0.01], color=BLUE_C)
        dem_o = ax.plot(lambda m: min(1.0, 0.5 * m) * (1 if m < 2 else 1 + 0.06 * (m - 2)), x_range=[0, 8, 0.01], color=RED_C)
        labs = VGroup(Text("shear capacity (aggregate interlock lost)", font_size=17, color=GREEN_C),
                      Text("shear demand from design moment", font_size=17, color=BLUE_C),
                      Text("shear demand from overstrength moment", font_size=17, color=RED_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(ax, UP, buff=0.15)
        self.say("Two reasons, and both get worse as the hinge works harder. First, a higher shear demand: the hinge "
                 "develops its overstrength moment, larger than the design moment, and the shear rises with it. "
                 "Second, a lower shear capacity: in the hinge, wide flexural cracks open and close with every "
                 "cycle, and the rough faces of the cracks get ground smooth. The concrete's shear contribution "
                 "relies on those faces locking together, called aggregate interlock, and it fades with "
                 "ductility. The two curves cross, and the hinge fails in shear.")
        self.play(Create(ax), FadeIn(xl), Create(cap_curve), Create(dem_curve), FadeIn(labs[0]), FadeIn(labs[1]))
        self.play(Create(dem_o), FadeIn(labs[2]))
        self.sync()
        c4b = cage(b4, h=4.0, ties=list(np.linspace(0.1, 1.0, 9)) + list(np.linspace(1.4, 3.8, 6)))
        self.say("The fix is closely spaced transverse reinforcement in the plastic hinge region, designed for the "
                 "overstrength shear with a reduced concrete contribution. This is ductile detailing, and these "
                 "observations, together, led to capacity design and the intra-member strength hierarchy we met "
                 "earlier.")
        self.play(Transform(c4, c4b))
        self.sync()
        self.clear_all()

        # good example
        hd = self.headline("When everything is right: Ruffner Avenue overcrossing, Northridge 1994")
        self.play(FadeIn(hd))
        b5 = DOWN * 2.6
        gg = Line(b5 + LEFT * 2, b5 + RIGHT * 2, color=MUTED)
        pier_ = bent_column(b5, 4.0, 0.6, 0.0)
        self.play(Create(gg), FadeIn(pier_))
        tip = ValueTracker(0)
        p2 = always_redraw(lambda: bent_column(b5, 4.0, 0.6, tip.get_value()))
        self.remove(pier_)
        self.add(p2)
        sp = VGroup(*[Line(b5 + UP * 0.15 + LEFT * 0.3 + RIGHT * 0.15 * i, b5 + UP * 0.45 + LEFT * 0.25 + RIGHT * 0.15 * i, color=ACCENT, stroke_width=3) for i in range(4)])
        self.say("If a pier is designed with all these checks, the preferred mode really happens. A pier of the "
                 "Ruffner Avenue overcrossing in the Northridge earthquake formed a flexural hinge at its base: "
                 "cover concrete spalled, but the core stayed confined, the bars held, and the pier stood, Figure "
                 "two point ten. Damage, but no collapse.")
        self.play(tip.animate.set_value(0.5), run_time=1)
        self.play(tip.animate.set_value(-0.5), run_time=1)
        self.play(tip.animate.set_value(0.25), run_time=0.8)
        self.play(FadeIn(sp))
        self.sync()
        self.clear_all()

        # ---------------- 2.2.4 foundation
        self.set_corner("2.2.4  Foundation")
        hd = self.headline("2.2.4  Foundation: pile heads, Kobe 1995")
        self.play(FadeIn(hd))
        self.say("Section two point two point four, foundations. Foundations are designed to pass all the forces to "
                 "the soil without being damaged. The main reason is access: after an earthquake, it is very "
                 "difficult to reach a damaged foundation to repair it. Open foundations on competent soil, and "
                 "well foundations on soft soil, have generally performed well. Pile foundations have not always.")
        capb = Rectangle(width=3.2, height=0.8, fill_color=MUTED, fill_opacity=0.6, stroke_color=INK).shift(UP * 0.2)
        piles = VGroup(*[Rectangle(width=0.35, height=3.0, fill_color=CONCRETE, fill_opacity=0.7, stroke_color=INK).move_to([x, -1.7, 0]) for x in (-1.1, 0, 1.1)])
        pierf = Rectangle(width=0.6, height=1.5, fill_color=CONCRETE, fill_opacity=0.85, stroke_color=INK).next_to(capb, UP, buff=0)
        soil = Rectangle(width=8, height=3.4, fill_color="#3b3326", fill_opacity=0.4, stroke_width=0).move_to([0, -1.6, 0])
        self.play(FadeIn(soil), FadeIn(piles), FadeIn(capb), FadeIn(pierf))
        hh = VGroup(*[Ellipse(width=0.6, height=0.3, color=RED_C).move_to([x, -0.35, 0]) for x in (-1.1, 0, 1.1)])
        self.say("In the nineteen ninety-five Kobe earthquake, pile heads, just below the pile cap, were severely "
                 "damaged, Figure two point eleven. Some piles had their bars pulled out of the cap, because the "
                 "development length was too short. Others had enough bars, formed plastic hinges at the head, and "
                 "then failed in shear, because there were too few ties in that hinge region. These are exactly the "
                 "same failure modes as in piers. So piles need the same design and detailing checks.")
        self.play(Create(hh))
        self.sync()
        self.clear_all()

        # ---------------- 2.2.5 soil, liquefaction
        self.set_corner("2.2.5  Soil")
        hd = self.headline("2.2.5  Soil: liquefaction (Showa bridge, Niigata 1964)")
        self.play(FadeIn(hd))
        self.say("Section two point two point five, the soil. The most severe soil-related bridge failures are caused "
                 "by liquefaction. The Showa bridge in the nineteen sixty-four Niigata earthquake, and the Lo Gallardo "
                 "bridge in the nineteen eighty-five Chile earthquake, both collapsed because the soil liquefied, the "
                 "foundations and piers settled by different amounts, and the spans fell, Figure two point twelve. "
                 "What is liquefaction? Let us build it from scratch.")
        self.sync()
        box = Rectangle(width=5, height=3.6, stroke_color=MUTED).shift(LEFT * 3 + DOWN * 0.7)
        grains = VGroup()
        rng = np.random.default_rng(3)
        for i in range(7):
            for j in range(5):
                c = Circle(radius=0.3, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.6).move_to(
                    box.get_corner(DL) + RIGHT * (0.45 + 0.68 * i + 0.34 * (j % 2)) + UP * (0.4 + 0.66 * j))
                grains.add(c)
        water = Rectangle(width=5, height=3.6, fill_color=BLUE_C, fill_opacity=0.18, stroke_width=0).move_to(box)
        self.play(Create(box), FadeIn(water), FadeIn(grains))
        eqn = VGroup(MathTex(r"\sigma' = \sigma - u", font_size=44),
                     MathTex(r"\tau_{f} = \sigma' \tan\phi'", font_size=44)).arrange(DOWN, buff=0.5).move_to(RIGHT * 3 + UP * 0.6)
        expl = VGroup(Text("σ: total stress from the weight above", font_size=19, color=MUTED),
                      Text("u: pore water pressure", font_size=19, color=BLUE_C),
                      Text("σ': effective stress, carried grain to grain", font_size=19, color=ACCENT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(eqn, DOWN, buff=0.4)
        self.say("A saturated loose sand is a skeleton of grains with water in the gaps. The weight above, the total "
                 "stress sigma, is shared between the water pressure u and the grain-to-grain contact stress, called "
                 "the effective stress, sigma dash, equal to sigma minus u. And here is the key: sand has no glue. Its "
                 "shear strength comes only from friction between grains, tau f equals sigma dash times tan phi dash. "
                 "No effective stress, no strength.")
        self.play(Write(eqn[0]), FadeIn(expl))
        self.play(Write(eqn[1]))
        self.sync()
        self.say("Now shake it. Loose grains want to pack down into the gaps. But the shaking is fast, and the water "
                 "cannot escape in time. So the load shifts from the grains to the water: u rises, and sigma dash "
                 "falls. If u rises until it equals sigma, the effective stress is zero, the shear strength is zero, "
                 "and the sand behaves like a heavy liquid. That is liquefaction.")
        self.play(water.animate.set_fill(opacity=0.45),
                  *[g_.animate.shift(np.array([rng.uniform(-0.08, 0.08), rng.uniform(-0.08, 0.08), 0])).set_fill(opacity=0.3) for g_ in grains],
                  run_time=3)
        zero = MathTex(r"u \to \sigma\ \Rightarrow\ \sigma'\to 0\ \Rightarrow\ \tau_f \to 0", font_size=38, color=RED_C).next_to(expl, DOWN, buff=0.4)
        self.play(Write(zero))
        self.sync()
        self.clear_all()
        hd = self.headline("Differential settlement brings the spans down")
        self.play(FadeIn(hd))
        grp, decks, piers = bridge_elevation(n_spans=4, span=2.8, h=2.2)
        grp.shift(DOWN * 0.8)
        soilL = Rectangle(width=13, height=1.2, fill_color="#3b3326", fill_opacity=0.5, stroke_width=0).next_to(grp[0], DOWN, buff=0)
        self.play(FadeIn(soilL), FadeIn(grp))
        self.say("On liquefied soil, foundations lose support and sink, tilt and slide, each by a different amount. "
                 "The spans lose their seats and fall. Beyond liquefaction, local loss of bearing capacity has also "
                 "brought bridges down. The lesson: investigate the local site conditions, including the "
                 "liquefaction potential, before designing a bridge. Keep this in mind, because this thesis "
                 "assumes hard rock, so soil failures are outside its scope.")
        self.play(piers[1].animate.shift(DOWN * 0.7).rotate(0.15), decks[1].animate.shift(DOWN * 0.6).rotate(-0.3),
                  decks[2].animate.shift(DOWN * 0.6).rotate(0.3), run_time=2)
        self.sync()
        self.check("Where should a single-column pier take its damage in a strong earthquake?",
                   ["(b) In a ductile flexural hinge.",
                    "Shear failure is brittle, foundations must stay undamaged, and bearings hold the deck on."],
                   q_say="Quick check. In a strong earthquake, where do we want a single-column pier to take its "
                         "damage? Four options on the screen.",
                   a_say="Option b, a ductile flexural hinge. Shear failure is sudden and brittle. Foundations "
                         "are never meant to be damaged. And the bearings are what keep the deck on the pier.",
                   options=["as a shear failure near the base", "in a ductile flexural hinge",
                            "in the foundation", "in the bearings"])
        self.recap(["Piers should take damage as a flexural hinge, never shear",
                    "Curtail bars properly, develop them into the footing",
                    "Enough ties along the height, extra ties in the hinge",
                    "Foundations stay undamaged; piles need pier-style detailing",
                    "Soil: liquefaction (outside this thesis: hard rock)"],
                   "Quick recap. The pier should take the damage as a ductile bending hinge, never a brittle shear "
                   "failure, and good detailing makes that happen: bars curtailed and developed properly, and enough "
                   "ties, especially in the hinge. Foundations must stay undamaged. And soil failures are real, but "
                   "this thesis sits on hard rock.")


# =============================================================================
class C2S06_Standards(LectureScene):
    """2.3: design Standards of six countries, Tables 2.3 to 2.7, reliability index and collapse risk."""

    def construct(self):
        self.section_title("2.3", "Bridge design Standards", "six countries, one question: how safe is safe enough?")
        self.say("Section two point three. Six countries, six rule books, one question: how safe is safe enough? "
                 "Spoiler: they don't all agree, and the way they disagree is exactly why this thesis exists. Let's "
                 "see how the bridge design Standards put all these ideas into practice.")
        self.sync()
        self.clear_all()

        hd = self.headline("Table 2.3: Standards reviewed")
        self.play(FadeIn(hd))
        rows = [["Country / region", "Standards organisation", "Main documents"],
                ["India", "IRC, RDSO, IS", "IRC 6; IRC SP 114; RDSO seismic code; IS 1893 Parts 1 and 3"],
                ["Europe", "CEN", "EN 1990 (Eurocode 0); EN 1998 Parts 1 and 2 (Eurocode 8)"],
                ["USA", "AASHTO, CALTRANS", "AASHTO LRFD BDS; AASHTO Seismic Guide Spec.; CALTRANS SDC"],
                ["Japan", "JRA", "Specifications for Highway Bridges, Parts I and V"],
                ["New Zealand", "NZTA, NZS", "NZTA Bridge Manual; NZS 1170.5"],
                ["Canada", "CSA", "CSA S6"]]
        tb = table(rows, col_w=[2.5, 2.9, 7.2], size=19, align="left").shift(DOWN * 0.3)
        self.say("Table two point three lists them. India, with IRC, RDSO and the Bureau of Indian Standards. Europe, "
                 "with the Eurocodes from CEN. The United States, with AASHTO and California's CALTRANS. Japan, with "
                 "the Japan Road Association. New Zealand, with NZTA and NZS. And Canada, with CSA. The thesis refers "
                 "to each by the name of its publishing organisation.")
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # four elements of demand
        hd = self.headline("Estimating the design demand: four elements")
        self.play(FadeIn(hd))
        four = VGroup(box_label("(a) earthquake zones or contours", RED_C, 24),
                      box_label("(b) return period, T_R", ACCENT, 24),
                      box_label("(c) soil classification", CONCRETE, 24),
                      box_label("(d) design response spectrum", BLUE_C, 24)).arrange_in_grid(2, 2, buff=0.4).shift(UP * 0.6)
        self.say("To estimate the earthquake demand, every Standard prescribes four basic elements: earthquake zones "
                 "or contours, return periods, soil classification, and design response spectra. Hazard assessment "
                 "provides the numbers. Countries use different hazard assessment techniques, but represent these four "
                 "elements in much the same way. And all six Standards are built on the concept of uniform hazard, "
                 "which we will define properly in section two point four point two.")
        self.play(LaggedStart(*[FadeIn(f) for f in four], lag_ratio=0.3), run_time=2.5)
        self.sync()
        self.clear_all()

        # four levels of damage measurement
        hd = self.headline("Damage measured at four levels")
        self.play(FadeIn(hd))
        base = LEFT * 4.5 + DOWN * 2.8
        g = Line(base + LEFT * 1.2, base + RIGHT * 1.2, color=MUTED)
        col = bent_column(base, 4.2, 0.55, 0.6)
        self.play(Create(g), FadeIn(col))
        lv = [("material: strain ε", "a fibre of steel or concrete", base + UP * 0.25 + RIGHT * 0.25, RED_C),
              ("section: curvature φ", "rotation per unit length of a cross-section", base + UP * 0.6, ACCENT),
              ("member: rotation θ", "the hinge rotation of the pier", base + UP * 1.3, GREEN_C),
              ("structure: displacement Δ", "the drift at the top", base + UP * 4.2 + RIGHT * 0.6, BLUE_C)]
        items = VGroup()
        for i, (a, b, p, c) in enumerate(lv):
            d = Dot(p, color=c)
            t = VGroup(Text(a, font_size=24, color=c, weight=BOLD), Text(b, font_size=18, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
            t.move_to([1.6, 2.0 - (3 - i) * 1.25, 0])
            ln = DashedLine(p, t.get_left() + LEFT * 0.1, color=c, stroke_width=1.5)
            items.add(VGroup(d, ln, t))
        self.say("All the Standards today use damage, directly or indirectly, as the basis of their performance "
                 "levels. But they measure it at different levels. At the material level, as a strain in a fibre of "
                 "steel or concrete. At the section level, as curvature. At the member level, as rotation of the "
                 "hinge. And at the structure level, as displacement at the top. These four are linked: strain "
                 "builds curvature, curvature over the hinge length gives rotation, and rotation times the height "
                 "gives displacement.")
        for it in items:
            self.play(FadeIn(it), run_time=0.9)
        self.sync()
        self.clear_all()

        # Table 2.4
        hd = self.headline("Table 2.4: at what intensities must each level be met?")
        self.play(FadeIn(hd))
        rows = [["Standard", "Damage measure", "Earthquake intensity levels"],
                ["IRC, RDSO, IS", "displacement", "MCE only"],
                ["CEN", "displacement", "T_R in {225, 475, 2475} years"],
                ["AASHTO", "displacement", "T_R = 1000 years"],
                ["CALTRANS", "displacement (ductility)", "T_R in {225, 975} years"],
                ["JRA", "rotation (ductility)", "Level 1 and Level 2 (Type I, II)"],
                ["NZS, NZTA", "displacement", "0.25 T_R, T_R, 1.5 T_R (structure-specific)"],
                ["CSA", "material strain", "T_R in {475, 975, 2475} years"]]
        tb = table(rows, col_w=[2.6, 3.6, 6.0], size=20, align="left").shift(DOWN * 0.3)
        self.say("Table two point four says at which earthquake intensities each Standard's performance levels must be "
                 "achieved. India, and AASHTO in the United States, set only a displacement-based no-collapse check, "
                 "at a single level, the maximum considered earthquake in India and a one thousand year return "
                 "period in AASHTO. CALTRANS checks displacement ductility at two levels. JRA, rotation ductility at "
                 "two levels. CEN, NZS and NZTA work like CALTRANS, but at three levels. Only Canada's CSA measures "
                 "damage by material strain, at three levels.")
        self.play(FadeIn(tb))
        self.sync()
        hi = SurroundingRectangle(VGroup(tb.cells[1][0], tb.cells[1][2], tb.cells[3][0], tb.cells[3][2]), color=RED_C, buff=0.08)
        concl = para("Multiple performance objectives at multiple intensity levels is the mark of PBEqRD. So the current "
                     "IRC, RDSO, IS and AASHTO do not follow conventional PBEqRD.", size=22, width=12, color=RED_C).to_edge(DOWN, buff=0.45)
        self.say("Now, by current convention, the distinguishing feature of performance-based design is setting "
                 "multiple performance objectives at multiple levels of intensity. So the thesis concludes that the "
                 "current versions of the Indian Standards and AASHTO do not follow conventional performance-based "
                 "design. Notice what that means for India in particular: a single, deterministic check.")
        self.play(FadeIn(concl))
        self.sync()
        self.clear_all()

        # Table 2.5
        hd = self.headline("Table 2.5: rules for nonlinear analysis")
        self.play(FadeIn(hd))
        rows = [["Standard", "Analysis", "Min. GMs", "Near-fault", "Components", "Scaling", "Target spectrum"],
                ["IRC, RDSO, IS", "-", "-", "-", "-", "-", "-"],
                ["CEN", "NSA, NRHA", "7", "No", "x, y (or x, y, z)", "-", "-"],
                ["AASHTO", "NRHA", "3", "Yes", "x, y, z", "Yes", "Standard-specific"],
                ["CALTRANS", "NRHA", "7", "Yes", "x, y, z", "Yes", "Site-specific"],
                ["JRA", "NRHA", "3", "Yes", "x, y, z", "Yes", "Standard-specific"],
                ["NZS, NZTA", "NRHA", "Unspecified", "Yes", "x, y, z", "Yes", "Standard-specific"],
                ["CSA", "NSA, NRHA", "11", "Yes", "x, y (or x, y, z)", "Yes", "Standard-specific"]]
        tb = table(rows, col_w=[2.2, 1.8, 1.6, 1.5, 2.3, 1.2, 2.4], size=18).shift(DOWN * 0.2)
        self.say("Table two point five collects the rules for the nonlinear analysis that checks performance. The "
                 "Indian Standards have no such provisions. CEN and CSA let you choose between nonlinear static "
                 "analysis, N S A, and nonlinear response history analysis, N R H A, depending on how critical the "
                 "bridge is; all the others require N R H A for every bridge. The minimum number of ground motions "
                 "ranges from three to eleven. Every Standard except CEN asks for near-fault effects and for scaling "
                 "of the ground motions. CALTRANS wants a site-specific target spectrum; the others use their own "
                 "Standard spectrum. And all of them recommend using all three components of the ground motion, two "
                 "horizontal and one vertical. Hold on to that last point: it is the reason this thesis does "
                 "tri-directional analysis. We will learn what N S A, N R H A, and ground motion scaling are in "
                 "section two point five.")
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # Table 2.6
        hd = self.headline("Table 2.6: how is a bridge's category decided?")
        self.play(FadeIn(hd))
        tri = VGroup(box_label("Hazard at site\n(the natural threat)", RED_C, 22),
                     box_label("Vulnerability\n(robustness of the system)", BLUE_C, 22),
                     box_label("Exposure\n(likely loss if disrupted)", ACCENT, 22)).arrange(RIGHT, buff=0.4).shift(UP * 1.6)
        rows = [["Standard", "Qualitative", "Quantitative"],
                ["IRC, RDSO, IS", "exposure, vulnerability", "-"],
                ["CEN", "exposure, vulnerability", "-"],
                ["AASHTO", "-", "hazard"],
                ["CALTRANS", "exposure, vulnerability", "-"],
                ["JRA", "exposure, vulnerability", "-"],
                ["NZS, NZTA", "exposure, vulnerability", "-"],
                ["CSA", "exposure", "vulnerability, hazard"]]
        tb = table(rows, col_w=[2.6, 4.2, 3.6], size=19).shift(DOWN * 1.3)
        self.say("Standards sort bridges into categories, like Normal, Important and Critical, using three broad "
                 "criteria: the hazard at the site, which is the natural threat; the vulnerability of the bridge, "
                 "meaning how robust its structural system is; and the exposure, meaning the likely loss to the natural "
                 "and built environment if the bridge is disrupted. Table two point six shows how each Standard uses "
                 "them. Only AASHTO and CSA include the hazard, quantitatively. Most include vulnerability "
                 "qualitatively, but CSA does it quantitatively. And all except AASHTO include exposure, "
                 "qualitatively.")
        self.play(FadeIn(tri))
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # reliability index background
        self.set_corner("2.3  Reliability index and collapse risk")
        hd = self.headline("Background: the reliability index β")
        self.play(FadeIn(hd))
        self.say("Some Standards go one step further and state an acceptable absolute collapse risk, in Table two "
                 "point seven. Several of them do it through a number called the reliability index, beta. Let us "
                 "learn what beta is, because the conversion is simple and powerful.")
        self.sync()
        ax = Axes(x_range=[-2, 8, 1], y_range=[0, 0.45, 0.1], x_length=8, y_length=3.6, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.9 + LEFT * 1.4)
        mu, sd = 3.8, 1.0
        pdf = ax.plot(lambda x: norm.pdf(x, mu, sd), x_range=[-2, 8, 0.02], color=BLUE_C)
        tail = ax.get_area(ax.plot(lambda x: norm.pdf(x, mu, sd), x_range=[-2, 0, 0.02]), x_range=[-2, 0], color=RED_C, opacity=0.8)
        zl = DashedLine(ax.c2p(0, 0), ax.c2p(0, 0.43), color=RED_C)
        ml = DashedLine(ax.c2p(mu, 0), ax.c2p(mu, 0.43), color=MUTED)
        br = BraceBetweenPoints(ax.c2p(0, 0.43), ax.c2p(mu, 0.43), direction=UP, color=ACCENT)
        bt = MathTex(r"\beta\,\sigma_g", font_size=32, color=ACCENT).next_to(br, UP, buff=0.05)
        gl = MathTex(r"g = R - S", font_size=34).next_to(ax.x_axis, DOWN, buff=0.35).shift(RIGHT * 2)
        fail = Text("failure: g < 0", font_size=20, color=RED_C).next_to(ax.c2p(-1, 0.08), UP, buff=0.1)
        eqs = VGroup(MathTex(r"\beta = \frac{\mu_g}{\sigma_g}", font_size=40),
                     MathTex(r"P_f = P(g<0) = \Phi(-\beta)", font_size=40, color=RED_C)).arrange(DOWN, buff=0.4).to_edge(RIGHT, buff=0.5).shift(UP * 0.4)
        self.say("Define a safety margin g, equal to the resistance R minus the load effect S. Failure means g less "
                 "than zero. Because R and S are uncertain, g has a probability distribution, here a normal "
                 "distribution with mean mu g and standard deviation sigma g. The reliability index beta is how many "
                 "standard deviations the mean sits above zero: beta equals mu g over sigma g. And the probability "
                 "of failure is the red tail below zero, which for a normal distribution is capital Phi of minus "
                 "beta, where capital Phi is the standard normal cumulative distribution function.")
        self.play(Create(ax), Create(pdf), FadeIn(gl))
        self.play(Create(zl), Create(ml), FadeIn(fail))
        self.play(GrowFromCenter(br), FadeIn(bt), Write(eqs[0]))
        self.play(FadeIn(tail), Write(eqs[1]))
        self.sync()
        self.clear_all()

        hd = self.headline("Turning β into a collapse risk in 50 years")
        self.play(FadeIn(hd))
        conv = VGroup(MathTex(r"P_{n\,\text{yr}} = 1 - (1 - P_{1\,\text{yr}})^{n}", font_size=40),
                      Text("background: probability of at least one failure in n independent years", font_size=18, color=MUTED)).arrange(DOWN, buff=0.15).shift(UP * 1.8)
        self.say("One more tool. If the annual probability of failure is P one, the probability of at least one failure "
                 "in n independent years is one minus one minus P one, to the power n. With these two tools, we can "
                 "check the numbers in the Standards ourselves.")
        self.play(Write(conv))
        self.sync()
        ex = VGroup(
            MathTex(r"\text{CEN, Class II: } \beta_{50}=3.8 \Rightarrow \Phi(-3.8)=7.2\times10^{-5}=0.0072\%\ \text{in 50 yr}", font_size=30),
            MathTex(r"\text{AASHTO: } \beta_{75}=3.5 \Rightarrow 2.3\times10^{-4}\text{ in 75 yr} \Rightarrow 1-(1-2.3\times10^{-4})^{50/75}=0.015\%", font_size=30),
            MathTex(r"\text{CSA: } \beta_{1}=2.5 \Rightarrow 0.0062/\text{yr} \Rightarrow 1-(1-0.0062)^{50}=26.8\%", font_size=30),
            MathTex(r"\text{CSA: } \beta_{1}=4.0 \Rightarrow 3.2\times10^{-5}/\text{yr} \Rightarrow 0.16\%\ \text{in 50 yr}", font_size=30),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).shift(DOWN * 0.5)
        if ex.width > 13:
            ex.scale_to_fit_width(13)
        narr = ["CEN, the Eurocode, gives reliability indices for a fifty year reference period: three point three, "
                "three point eight and four point three for bridge classes one, two and three. For class two, beta three "
                "point eight gives capital Phi of minus three point eight, about seven point two times ten to the minus "
                "five, which is the zero point zero zero seven percent in fifty years that the thesis lists.",
                "AASHTO's commentary uses beta three point five for a seventy-five year design life. That is about two "
                "point three times ten to the minus four in seventy-five years. Converted to fifty years, it becomes "
                "zero point zero one five percent, exactly the value in the table.",
                "CSA uses an annual reliability index between two point five and four point zero. Beta two point five "
                "is an annual probability of about zero point six percent, which compounds over fifty years to nearly "
                "twenty-seven percent!",
                "and beta four is about zero point one six percent in fifty years. That is the range of zero point one "
                "five to twenty-six point seven six percent in Table two point seven: an enormous range to use in "
                "design."]
        for e, n in zip(ex, narr):
            self.say(n)
            self.play(Write(e), run_time=1.5)
            self.sync()
        self.clear_all()

        # Table 2.7
        hd = self.headline("Table 2.7: acceptable absolute collapse risk (ACR) in 50 years")
        self.play(FadeIn(hd))
        rows = [["Standard", "Name for 'category'", "Categories", "ACR (%) in 50 yr"],
                ["IRC, RDSO, IS", "Seismic Class", "Normal, Important, Critical", "not stated"],
                ["CEN", "Importance Class", "I / II / III", "0.07 / 0.007 / 0.0005"],
                ["AASHTO", "Seismic Design Category", "A, B, C, D", "0.015 (non-seismic loads)"],
                ["CALTRANS", "Bridge Category", "Ordinary, Recovery, Important", "not stated"],
                ["JRA", "-", "Class A, Class B", "not stated"],
                ["NZS, NZTA", "Importance Level", "1, 2, 3, 4", "0.005 to 0.5"],
                ["CSA", "Seismic Performance Category", "1, 2, 3", "0.15 to 26.76"]]
        tb = table(rows, col_w=[2.3, 3.5, 3.6, 3.4], size=18).shift(DOWN * 0.3)
        self.say("Here is the full table. India, CALTRANS and Japan are silent about acceptable risk. And for the "
                 "others, the thesis points out that it is unclear whether these values even apply to earthquake "
                 "design: the AASHTO value is only for basic loads other than wind and earthquake, and the Eurocode "
                 "and CSA values are general. New Zealand's NZS states an earthquake collapse risk between zero point "
                 "zero zero five and zero point five percent in fifty years, for any type of structure. The thesis "
                 "also reminds us that the acceptable value depends on social, economic, political, historical and "
                 "cultural factors.")
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # uniform hazard is not uniform risk: France
        hd = self.headline("Uniform hazard does not give uniform risk")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 3, 1], y_range=[-3.5, 0, 1], x_length=7, y_length=4, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.6 + LEFT * 1.5)
        yl = Text("ACR in 50 years (log scale)", font_size=18, color=MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.9)
        ticks = VGroup(*[Text(s, font_size=16, color=MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1) for s, v in [("1%", 0), ("0.1%", -1), ("0.01%", -2), ("0.001%", -3)]])
        vals = [("Paris", 0.0015, GREEN_C), ("France average", 0.045, ACCENT), ("Pyrenees", 0.4, RED_C)]
        bars = VGroup()
        for i, (n, v, c) in enumerate(vals):
            y = np.log10(v)
            b = Rectangle(width=1.0, height=(y + 3.5) / 3.5 * 4, fill_color=c, fill_opacity=0.7, stroke_width=0)
            b.move_to(ax.c2p(0.5 + i, -3.5), aligned_edge=DOWN)
            lab = VGroup(Text(n, font_size=18, color=c), Text(f"{v}%", font_size=18)).arrange(DOWN, buff=0.05).next_to(b, UP, buff=0.1)
            bars.add(VGroup(b, lab))
        lim = DashedLine(ax.c2p(0, np.log10(0.5)), ax.c2p(3, np.log10(0.5)), color=INK)
        limt = Text("say, an acceptable upper limit of 0.5%", font_size=18).next_to(lim, RIGHT, buff=0.1)
        self.say("Finally, an important observation. All six Standards follow the concept of uniform hazard: every "
                 "site is designed for the intensity with the same chance of being exceeded. But it has gradually "
                 "been understood that uniform hazard does not always give uniform risk, because structural "
                 "capacities vary from bridge to bridge, and the shape of the hazard curve varies from region to "
                 "region. For example, a study of buildings in France found an average collapse risk of zero point "
                 "zero four five percent in fifty years. But in Paris, a low-seismicity region, it was zero point zero "
                 "zero one five percent, and in the Pyrenees, a high-seismicity region, zero point four percent.")
        self.play(Create(ax), FadeIn(yl), FadeIn(ticks))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.4), run_time=2.5)
        self.sync()
        self.say("For the sake of argument, suppose the acceptable collapse risk is zero point five percent in fifty "
                 "years. All three are within the limit, so all are acceptable. But look: the risk across the country "
                 "differs by a factor of more than two hundred and fifty. Buildings in Paris are far safer than they "
                 "need to be, which means material was spent where it was not needed. This is why the thesis argues "
                 "for a target lower bound as well, as we saw in section one point two point one: a band, not just "
                 "a ceiling.")
        self.play(Create(lim), FadeIn(limt))
        self.sync()
        self.why("Why does uniform hazard fail to give uniform risk?",
                 ["Risk = hazard combined with the fragility of the structure.",
                  "Design fixes one point on the hazard curve (say 2475 yr).",
                  "But risk integrates over ALL intensities: the curve's slope matters.",
                  "And each designed bridge has a different real capacity, from prescriptive rules."],
                 a_say="Because risk is not the hazard at one point. Risk combines the whole hazard curve with the "
                       "fragility of the structure. Design fixes just one point of the hazard curve, for example the "
                       "intensity with a twenty four seventy-five year return period. But collapse can be caused by "
                       "every intensity, so the risk integrates over all of them, and that depends on how steeply "
                       "the hazard curve falls at that site. On top of that, prescriptive rules give each bridge a "
                       "different real capacity. Two sites with the same design intensity can therefore end up with "
                       "very different risk. We will see this integral precisely in section two point six.",
                 width=12.5)
        concl = para("Conclusion of 2.3: the existing Standards do not account for risk-based criteria, and especially "
                     "not for uniform risk-based criteria.", size=26, width=12, color=ACCENT)
        self.say("And so the conclusion of this section: across six countries, the existing Standards practise "
                 "deterministic performance-based design, and they do not account for earthquake risk-based criteria, "
                 "especially uniform risk-based criteria. That is the gap this thesis fills.")
        self.clear_all()
        self.play(FadeIn(concl))
        self.sync()
        self.clear_all()
