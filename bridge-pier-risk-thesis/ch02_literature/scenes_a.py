"""Chapter 2 (Review of literature), part A: opening and overview (2.0), the seven attributes of an
ideal earthquake-resistant structure and the evolution of design approaches (2.1), and
performance-based design with its terminology (2.1, 2.1.1, Tables 2.1 and 2.2)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403


# =============================================================================
class C2S00_Opening(LectureScene):
    def construct(self):
        t1 = Text("Chapter 2", font_size=34, color=ACCENT)
        t2 = Text("Review of Literature", font_size=54, weight=BOLD)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.3).shift(UP * 1.2)
        self.say("Welcome to Chapter Two! Here's a question to chew on. Suppose tomorrow you had to design a bridge "
                 "pier that must survive an earthquake nobody has seen yet. Where would you even start? By the end of "
                 "this chapter, you'll know. This is the review of literature, the longest and broadest chapter, and "
                 "it's where we build almost every tool the rest of the thesis uses.")
        self.play(FadeIn(t1, shift=DOWN * 0.3), Write(t2))
        self.sync()
        q = Text("“The only true wisdom is in knowing you know nothing.”", font_size=30, slant=ITALIC)
        a = Text("Socrates", font_size=24, color=ACCENT)
        qa = VGroup(q, a).arrange(DOWN, buff=0.25, aligned_edge=RIGHT).shift(DOWN * 0.8)
        self.say("The chapter opens with a quote from Socrates: the only true wisdom is in knowing you know "
                 "nothing. It is a reminder that true learning begins with recognising the limits of "
                 "existing knowledge. A literature review is exactly that: a careful map of what is known, "
                 "and an honest list of where the gaps remain. Those gaps then become the objectives of the "
                 "study.")
        self.play(FadeIn(qa))
        self.sync()
        self.objectives(
            ["Trace how seismic design grew: stiffness, force, capacity, displacement, performance",
             "Explain what past bridge failures teach about decks, bearings, piers and foundations",
             "Compare deterministic and probabilistic hazard, and read a hazard curve",
             "Describe how a pier is modelled: plastic hinges, fibre sections, steel and concrete laws",
             "Tell intensity-, scenario- and time-based evaluation apart, and how damage is measured",
             "Turn a return period into a probability, and write the risk integral",
             "State the gaps this thesis fills, and its objectives"],
            "Here's what you'll be able to do by the end of this lecture. Seven things. Some are history, some "
            "are hazard, some are modelling, and the last few are the maths of risk. Take a second to read them, "
            "because each one is a tool we'll use again in Chapters Three to Five.")
        self.set_corner("2.0  Overview")

        # --- closed loop design procedure
        hd = self.headline("2.0  A closed-loop earthquake-resistant design procedure")
        self.play(FadeIn(hd))
        self.say("Section two point zero, the overview. The understanding that an earthquake imposes "
                 "displacement on a structure, which we built carefully in Chapter One, led to design methods "
                 "that make sure the structure has enough displacement capacity. And that, the thesis says, "
                 "requires a closed-loop design procedure with five steps.")
        self.sync()
        labels = [("1", "Hazard assessment", "what intensities to expect", RED_C),
                  ("2", "Linear analysis", "member design demands", BLUE_C),
                  ("3", "Design and detailing", "capacity against demands", ACCENT),
                  ("4", "Nonlinear analysis", "verify performance", PURPLE_C),
                  ("5", "Revise", "until objectives are met", GREEN_C)]
        posn = [UP * 1.6, RIGHT * 4.2 + UP * 0.1, RIGHT * 2.6 + DOWN * 2.4, LEFT * 2.6 + DOWN * 2.4,
                LEFT * 4.2 + UP * 0.1]
        nodes = VGroup()
        for (n, a_, b_, c), pp in zip(labels, posn):
            box = RoundedRectangle(width=3.3, height=1.1, corner_radius=0.12, stroke_color=c,
                                   fill_color=c, fill_opacity=0.12)
            tt = VGroup(Text(f"{n}. {a_}", font_size=22, color=c, weight=BOLD),
                        Text(b_, font_size=17, color=MUTED)).arrange(DOWN, buff=0.08).move_to(box)
            g = VGroup(box, tt).move_to(pp)
            nodes.add(g)
        narr = [
            "Step one, earthquake hazard assessment: characterise the potential, expected earthquake "
            "intensities at the site. These intensities are what we design for.",
            "Step two, linear structural analysis: with those intensities, estimate the design demands on "
            "each member, the moments and shears, so the design can begin.",
            "Step three, design and detailing: give each member enough capacity against the demands from the "
            "linear analysis, and detail its reinforcement.",
            "Step four, nonlinear structural analysis: now check honestly. Analyse the designed structure "
            "with its real nonlinear behaviour, under the expected intensity of shaking, and evaluate its "
            "performance.",
            "Step five: revise the design and detailing of the members, until the overall performance "
            "satisfies the performance objectives.",
        ]
        for i, (nd, s) in enumerate(zip(nodes, narr)):
            self.say(s)
            self.play(FadeIn(nd, scale=0.9))
            if i > 0:
                a0, a1 = nodes[i - 1], nd
                self.play(Create(Arrow(a0.get_center(), a1.get_center(), buff=0, color=MUTED, stroke_width=3,
                                       max_tip_length_to_length_ratio=0.1).put_start_and_end_on(
                    a0.get_boundary_point(a1.get_center() - a0.get_center()),
                    a1.get_boundary_point(a0.get_center() - a1.get_center()))), run_time=0.6)
            self.sync()
        loop = CurvedArrow(nodes[4].get_right() + RIGHT * 0.05, nodes[2].get_top() + UP * 0.05,
                           angle=-TAU / 6, color=GREEN_C, stroke_width=4)
        self.say("And then, the loop closes. Revision sends us back to design and detailing, and we go "
                 "around again.")
        self.play(Create(loop))
        self.sync()
        self.why("Why can't one pass of linear analysis and design be enough?",
                 ["Linear analysis assumes the structure stays elastic.",
                  "But we deliberately let it go nonlinear (damage permitted).",
                  "So the real behaviour can only be checked with nonlinear analysis,",
                  "and if it falls short, the design must change: hence a loop."],
                 a_say="Because the linear analysis assumes the structure remains elastic, and we have just "
                       "decided, in Chapter One, to let it be damaged. The moment it yields, the linear "
                       "numbers stop describing reality. Only a nonlinear analysis can tell us how the "
                       "designed structure really behaves. And if that behaviour is not good enough, the "
                       "design must change, which means another pass. That is why the procedure is a loop. "
                       "Remember this loop: Chapter Five of the thesis is about making it converge in as few "
                       "turns as possible.")
        self.clear_all()

        # --- roadmap
        hd = self.headline("The plan of Chapter 2")
        self.play(FadeIn(hd))
        items = [("2.1", "Earthquake-resistant design: approaches and philosophy"),
                 ("2.2", "Lessons learnt from past bridge failures"),
                 ("2.3", "Bridge design Standards of six countries"),
                 ("2.4", "Earthquake hazard assessment"),
                 ("2.5", "Structural performance evaluation"),
                 ("2.6", "Earthquake risk evaluation"),
                 ("2.7–2.9", "Gaps, objectives and scope")]
        rows = VGroup(*[VGroup(Text(a, font_size=26, color=ACCENT), Text(b, font_size=26)).arrange(RIGHT, buff=0.4)
                        for a, b in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.3)
        self.say("Here is the plan. We start with how earthquake-resistant design itself has evolved. Then "
                 "the lessons learnt from bridges that failed in past earthquakes. Then the bridge design "
                 "Standards of six countries. Then the three big technical pillars: hazard, structural "
                 "performance, and risk. And finally the gaps, the objectives and the scope of the thesis.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.3), run_time=4)
        self.sync()
        note = para("A naming note: design standards, codes of practice, specifications, manuals and "
                    "guidelines are all called a Standard in this thesis.", size=22, color=MUTED, width=12).to_edge(DOWN, buff=0.5)
        self.say("One small naming note. Documents for design go by many names: design standards, codes of "
                 "practice, design specifications, manuals, guidelines. For readability, the thesis calls all "
                 "of them a Standard, with a capital S. We will do the same.")
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()


# =============================================================================
class C2S01_SevenAttributes(LectureScene):
    def construct(self):
        self.section_title("2.1", "Earthquake-resistant design",
                           "the seven attributes of an ideal earthquake-resistant structure (Figure 2.1)")
        self.say("Section two point one. Imagine you could order the perfect earthquake-proof structure from a "
                 "catalogue. What would the spec sheet say? Strong? Sure. But strong alone isn't enough, and by the "
                 "end of this section you'll see why. The thesis's answer, in Figure two point one, is a list of at "
                 "least seven attributes.")
        self.sync()
        self.clear_all()

        hd = self.headline("Figure 2.1: seven attributes")
        self.play(FadeIn(hd))
        names = [("Configuration", GREEN_C), ("Stiffness", BLUE_C), ("Strength", BLUE_C),
                 ("Deformability", ACCENT), ("Ductility", ACCENT), ("Collapse mechanism", PURPLE_C),
                 ("Energy dissipation capacity", RED_C)]
        frame = VGroup(Line(LEFT * 1.2, RIGHT * 1.2, color=MUTED),
                       Line(LEFT * 1.0, LEFT * 1.0 + UP * 2, color=BLUE_C, stroke_width=6),
                       Line(RIGHT * 1.0, RIGHT * 1.0 + UP * 2, color=BLUE_C, stroke_width=6),
                       Line(LEFT * 1.0 + UP * 2, RIGHT * 1.0 + UP * 2, color=BLUE_C, stroke_width=6)).shift(DOWN * 1.3)
        tiles = VGroup()
        for i, (n, c) in enumerate(names):
            ang = 90 - i * 360 / 7
            t = box_label(n, color=c, size=22).move_to(np.array([4.3 * np.cos(np.radians(ang)),
                                                                   2.3 * np.sin(np.radians(ang)) - 0.4, 0]))
            tiles.add(t)
        self.play(Create(frame))
        self.say("Good configuration. At least a minimum initial lateral stiffness. At least a minimum "
                 "lateral strength. Adequate lateral deformability. Sufficient ductility. A preferable "
                 "collapse mechanism. And a minimum required energy dissipation capacity.")
        self.play(LaggedStart(*[FadeIn(t, scale=0.8) for t in tiles], lag_ratio=0.35), run_time=5)
        self.sync()
        self.say("Where did this list come from? From reconnaissance after past earthquakes: engineers "
                 "visiting damaged structures and asking why one survived and another did not. Each attribute "
                 "turned out to play a critical role in the overall earthquake-resistant capacity. Let us see "
                 "each one on a force-displacement graph, because that graph is where five of them live.")
        self.sync()
        self.clear_all()

        # --- force displacement walk-through
        hd = self.headline("Five quantifiable attributes on one curve")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 7, 1], y_range=[0, 1.5, 0.5], x_length=8, y_length=4.4,
                  axis_config={"color": MUTED}, tips=False).shift(LEFT * 1.6 + DOWN * 0.6)
        xl = MathTex(r"\Delta", font_size=36).next_to(ax.x_axis, RIGHT, buff=0.15)
        yl = MathTex(r"V", font_size=36).next_to(ax.y_axis, UP, buff=0.15)
        bb = ax.plot(pier_backbone, x_range=[0, 6, 0.02], color=BLUE_C, stroke_width=5)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(bb), run_time=2)
        side = VGroup().to_edge(RIGHT, buff=0.4)
        def tag(txt, col):
            return Text(txt, font_size=24, color=col)
        # stiffness
        k = DashedLine(ax.c2p(0, 0), ax.c2p(0.75, 1.2), color=GREEN_C)
        kt = MathTex(r"K=\frac{V}{\Delta}\ \text{(initial slope)}", font_size=30, color=GREEN_C).move_to(RIGHT * 4.3 + UP * 1.9)
        self.say("Stiffness is the initial slope of the curve: how much force it takes to push the "
                 "structure by a unit displacement while it is still elastic. Too little stiffness, and even "
                 "small earthquakes and everyday loads cause large, uncomfortable movements.")
        self.play(Create(k), Write(kt))
        self.sync()
        # strength
        st = DashedLine(ax.c2p(0, 1.18), ax.c2p(3, 1.18), color=ACCENT)
        stt = Text("strength: maximum force", font_size=24, color=ACCENT).move_to(RIGHT * 4.3 + UP * 1.1)
        self.say("Strength is the height of the curve: the largest lateral force the structure can resist. "
                 "Too little strength, and the structure starts yielding under modest shaking.")
        self.play(Create(st), FadeIn(stt))
        self.sync()
        # deformability
        dl = DashedLine(ax.c2p(6, 0), ax.c2p(6, 0.85), color=RED_C)
        dt_ = MathTex(r"\Delta_u\ \text{(deformability)}", font_size=30, color=RED_C).move_to(RIGHT * 4.3 + UP * 0.35)
        self.say("Deformability is how far the curve reaches to the right: the largest lateral displacement "
                 "the structure can sustain before it can no longer carry its loads. Since an earthquake "
                 "imposes displacement, this attribute is the one that decides survival.")
        self.play(Create(dl), Write(dt_))
        self.sync()
        # ductility
        yl_ = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1.0), color=PURPLE_C)
        mu = MathTex(r"\mu=\frac{\Delta_u}{\Delta_y}", font_size=38, color=PURPLE_C).move_to(RIGHT * 4.3 + DOWN * 0.55)
        self.say("Ductility is not the same as deformability. Ductility is a ratio: the ultimate "
                 "displacement divided by the yield displacement, mu equals delta u over delta y. It measures "
                 "how far the structure can go beyond yielding, in units of its own yield displacement. A "
                 "very flexible but brittle structure can have large deformability and tiny ductility.")
        self.play(Create(yl_), Write(mu))
        self.sync()
        self.clear_all()

        # --- energy dissipation via hysteresis
        hd = self.headline("Energy dissipation: the area inside the loops")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[-4, 4, 1], y_range=[-1.5, 1.5, 0.5], x_length=7, y_length=4.4,
                  axis_config={"color": MUTED}, tips=False).shift(LEFT * 2 + DOWN * 0.5)
        self.play(Create(ax))

        def loop_pts(a):
            # bilinear loop: elastic slope 1, yield force ~1 with slight hardening
            F = 1.0 + 0.05 * a
            dy2 = 2 * F
            return [ax.c2p(a, F), ax.c2p(a - dy2, -F + 0.1 * a / 3), ax.c2p(-a, -F),
                    ax.c2p(-a + dy2, F - 0.1 * a / 3), ax.c2p(a, F)]
        loops = VGroup()
        area_tot = 0
        etext = MathTex(r"E_h=\sum \oint V\,d\Delta", font_size=40, color=RED_C).move_to(RIGHT * 4.3 + UP * 1.2)
        self.say("Now cycle the structure back and forth, as an earthquake does. Once it yields, the force "
                 "on the way back does not retrace the path on the way out. The curve makes a loop, called a "
                 "hysteresis loop.")
        for a in [1.3, 2.0, 2.7, 3.4]:
            lp = VMobject(color=RED_C, stroke_width=3).set_points_as_corners(loop_pts(a))
            fill = lp.copy().set_fill(RED_C, opacity=0.12).set_stroke(width=0)
            loops.add(VGroup(fill, lp))
            self.play(Create(lp), FadeIn(fill), run_time=1.2)
        self.sync()
        self.say("The area inside each loop is energy: the work done on the structure that is not given "
                 "back. It is turned into heat, cracking, crushing and yielding. Add up all the loops and you "
                 "get the hysteretic energy dissipated. The more energy a structure can dissipate without "
                 "collapsing, the more earthquake it can absorb.")
        self.play(Write(etext))
        self.sync()
        self.why("Why is dissipating energy good, if it means damage?",
                 ["The earthquake feeds energy into the structure.",
                  "Energy that is not dissipated stays as motion: larger swings.",
                  "Controlled yielding turns that energy into heat, safely.",
                  "So we choose where damage happens, and make it dissipate a lot."],
                 a_say="Because the earthquake keeps feeding energy into the structure while it shakes. Energy "
                       "that is not dissipated stays in the structure as motion, which means larger and larger "
                       "swings. Controlled yielding, in places we choose, converts that energy into heat. So "
                       "the aim is not to avoid all damage, but to make the damage happen in the right places, "
                       "and to make it dissipate a lot of energy before anything breaks.",
                 width=12)
        self.clear_all()

        # --- collapse mechanism
        hd = self.headline("Preferable collapse mechanism")
        self.play(FadeIn(hd))

        def frame3(x0, sway):
            g = VGroup()
            for i in range(3):
                y0, y1 = i * 1.1, (i + 1) * 1.1
                for xc in (x0 - 1, x0 + 1):
                    g.add(Line([xc, y0, 0], [xc, y1, 0], color=BLUE_C, stroke_width=5))
                g.add(Line([x0 - 1, y1, 0], [x0 + 1, y1, 0], color=BLUE_C, stroke_width=5))
            g.add(Line([x0 - 1.5, 0, 0], [x0 + 1.5, 0, 0], color=MUTED))
            return g.shift(DOWN * 2)
        fA = frame3(-3.5, 0)
        fB = frame3(3.5, 0)
        self.play(Create(fA), Create(fB))
        # storey mechanism: hinges at top and bottom of ground storey columns
        hA = VGroup(*[Dot([x, y - 2, 0], color=RED_C, radius=0.09) for x in (-4.5, -2.5) for y in (0.08, 1.02)])
        hB = VGroup(*[Dot([x, y - 2, 0], color=RED_C, radius=0.09) for x in (-0.92 + 3.5, 0.92 + 3.5) for y in (1.1, 2.2, 3.3)])
        hB.add(*[Dot([x, -1.92, 0], color=RED_C, radius=0.09) for x in (2.5, 4.5)])
        lA = Text("storey (column) mechanism", font_size=22, color=RED_C).next_to(fA, DOWN, buff=0.3)
        lB = Text("beam-sway mechanism", font_size=22, color=GREEN_C).next_to(fB, DOWN, buff=0.3)
        self.say("A collapse mechanism is the pattern of plastic hinges that finally turns the structure into "
                 "a mechanism. Compare two frames. On the left, hinges form only at the top and bottom of the "
                 "ground-storey columns. All the sway concentrates in one storey, and very little energy is "
                 "dissipated before collapse. On the right, hinges form at the beam ends and only at the column "
                 "bases. The whole height participates.")
        self.play(FadeIn(hA), FadeIn(lA))
        self.play(FadeIn(hB), FadeIn(lB))
        fA.add(hA)
        fB.add(hB)
        self.play(fA.animate.apply_function(lambda p: p + np.array([0.45 * np.clip((p[1] + 2) / 1.1, 0, 1), 0, 0]) if p[0] < 0 else p),
                  fB.animate.apply_function(lambda p: p + np.array([0.15 * (p[1] + 2) / 1.1, 0, 0]) if p[0] > 0 else p),
                  run_time=2)
        self.sync()
        self.say("The thesis defines it precisely: a collapse mechanism is preferable only when it maximises "
                 "the lateral deformability and the energy dissipation capacity, without changing other "
                 "design parameters. For a single-column bridge, there is essentially one choice: a flexural "
                 "plastic hinge at the base of the pier, and everything else stays elastic.")
        self.sync()
        self.clear_all()

        # --- configuration + summary
        hd = self.headline("Configuration, and how the seven fit together")
        self.play(FadeIn(hd))
        cfg = VGroup(bullet_text("simple structural geometry", 26),
                     bullet_text("a suitable structural system", 26),
                     bullet_text("direct load paths", 26),
                     bullet_text("adequate redundancy", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(UP * 0.6)
        self.say("Good configuration means simple structural geometry, a suitable structural system, direct "
                 "load paths and adequate redundancy. It cannot be computed; it must be chosen at the start.")
        self.play(FadeIn(cfg))
        self.sync()
        sumt = VGroup(Text("Not quantifiable: configuration, collapse mechanism", font_size=24, color=GREEN_C),
                      Text("Quantifiable: stiffness, strength, deformability, ductility, energy", font_size=24, color=BLUE_C),
                      Text("Ideal design = good configuration + all five in the calculations\n"
                           "+ the free-body diagram of the preferable mechanism", font_size=24, color=ACCENT)
                      ).arrange(DOWN, buff=0.35).to_edge(DOWN, buff=0.6)
        self.say("So the seven split into two groups. Configuration and collapse mechanism are not numbers. The "
                 "other five are quantifiable, and can enter the design calculations. The thesis concludes: start "
                 "with a good configuration, include all the quantifiable attributes in the calculations, along "
                 "with the free-body diagram of the preferable collapse mechanism, and you can expect an ideal "
                 "design. Keep these seven in mind, because the history of design methods we look at next is "
                 "the story of adding them, one by one.")
        self.play(LaggedStart(*[FadeIn(s) for s in sumt], lag_ratio=0.5), run_time=3)
        self.sync()
        self.recap(["Configuration, stiffness, strength, deformability",
                    "Ductility, collapse mechanism, energy dissipation",
                    "Strength alone is not enough: the structure must deform and dissipate",
                    "Good configuration plus the quantifiable attributes gives an ideal design"],
                   "Quick recap. Seven attributes make an ideal earthquake-resistant structure. Strength alone isn't "
                   "enough: it has to deform, stay ductile, collapse in the mechanism we choose, and soak up energy.")


# =============================================================================
class C2S02_Evolution(LectureScene):
    def construct(self):
        self.section_title("2.1", "How design approaches evolved",
                           "stiffness → force → capacity → displacement → energy")
        self.say("Engineers didn't get earthquake design right the first time. Not even close. Almost every big "
                 "earthquake exposed a blind spot, and the next design approach was the fix. So let's time travel. "
                 "Each new approach answered the failures of the previous one, and each added one more of our seven "
                 "attributes into the calculation.")
        self.sync()
        self.clear_all()

        stages = [("Stiffness-based", "early 20th century", "stiffness", BLUE_C),
                  ("Force-based", "mid 20th century", "+ strength", GREEN_C),
                  ("Capacity design", "1970s–1990s", "+ strength hierarchy", ACCENT),
                  ("Displacement-based", "1990s", "+ deformability", PURPLE_C),
                  ("Energy-based", "emerging", "+ energy dissipation", RED_C)]
        tl = Line(LEFT * 6.3, RIGHT * 6.3, color=MUTED).shift(UP * 2.3)
        self.play(Create(tl))
        marks = VGroup()
        for i, (n, w, a, c) in enumerate(stages):
            x = -5.2 + i * 2.6
            d = Dot([x, 2.3, 0], color=c)
            tt = VGroup(Text(n, font_size=17, color=c, weight=BOLD), Text(w, font_size=14, color=MUTED),
                        Text(a, font_size=15, color=INK)).arrange(DOWN, buff=0.08).next_to(d, DOWN, buff=0.15)
            marks.add(VGroup(d, tt))
        self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.3), run_time=3)
        self.say("Here is the timeline we will walk along.")
        self.sync()
        stage_area = Rectangle(width=13, height=3.6, stroke_width=0).shift(DOWN * 1.5)

        # 1 stiffness
        self.play(Indicate(marks[0]))
        thick = Rectangle(width=1.1, height=2.4, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(DOWN * 1.6 + LEFT * 2)
        thin = Rectangle(width=0.35, height=2.4, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(DOWN * 1.6 + RIGHT * 2)
        lt = Text("stocky, stiff, strong,\nbut expensive", font_size=20, color=BLUE_C).next_to(thick, RIGHT, buff=0.3)
        self.say("In the early twentieth century, structures were designed to resist earthquakes elastically, "
                 "without damage. The design relied only on the initial lateral stiffness to resist the lateral "
                 "forces, so it is called stiffness-based design. It produced stocky members: stiff, and "
                 "inherently strong structures. But they were expensive, because of the large amount of "
                 "material.")
        self.play(FadeIn(thick), FadeIn(lt))
        self.sync()
        self.play(FadeOut(thick), FadeOut(lt))

        # 2 force-based
        self.play(Indicate(marks[1]))
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 3.2, 1], x_length=5, y_length=3,
                  axis_config={"color": MUTED}, tips=False).move_to(DOWN * 1.5 + LEFT * 2.5)
        el = ax.plot(lambda x: min(3.0, x * 1.5), x_range=[0, 2, 0.01], color=MUTED)
        bb = ax.plot(lambda x: pier_backbone(x, dy=0.6, vy=0.9, dp=2.5, vp=1.05, dc=5.5, vc=0.8), x_range=[0, 5.5, 0.02], color=GREEN_C)
        ve = Text("elastic force Vₑ", font_size=18, color=MUTED).next_to(ax.c2p(2, 3), RIGHT, buff=0.1)
        vd = Text("V_design ≪ Vₑ", font_size=20, color=GREEN_C).next_to(ax.c2p(3, 1.05), UP, buff=0.1)
        txt = para("Damage permitted, but no collapse (Housner, 1956). Much more economical (Veletsos and Newmark, 1960).",
                   size=20, width=5.6).move_to(RIGHT * 3.4 + DOWN * 1.5)
        self.say("The response was strength-based design, later called force-based design. Structures were "
                 "designed for a specified minimum lateral force, much lower than the elastic force they would "
                 "feel if they stayed elastic. Now two parameters entered the design: initial stiffness and "
                 "minimum lateral strength. And the philosophy changed. Damage to structural and non-structural "
                 "components became acceptable during strong shaking, as long as collapse was prevented. This "
                 "is the damage-permitted-no-collapse philosophy we met in Chapter One, which made structures "
                 "much more economical.")
        self.play(Create(ax), Create(el), FadeIn(ve))
        self.play(Create(bb), FadeIn(vd), FadeIn(txt))
        self.sync()
        self.play(FadeOut(VGroup(ax, el, bb, ve, vd, txt)))

        # 3 capacity design
        self.play(Indicate(marks[2]))
        self.say("But in the middle to late twentieth century, several structures collapsed in strong "
                 "earthquakes, and the cause was brittle failure of structural elements. Look at what can go "
                 "wrong in a force-based pier.")
        base = DOWN * 3.3
        g = Line(base + LEFT * 2, base + RIGHT * 2, color=MUTED)
        col = Rectangle(width=0.55, height=2.6, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(base + UP * 1.3)
        crackX = VGroup(Line(base + UP * 1.7 + LEFT * 0.27, base + UP * 0.8 + RIGHT * 0.27, color=RED_C, stroke_width=5),
                        Line(base + UP * 1.7 + RIGHT * 0.27, base + UP * 0.8 + LEFT * 0.27, color=RED_C, stroke_width=5))
        sh = Text("shear failure: sudden, brittle", font_size=20, color=RED_C).next_to(col, RIGHT, buff=0.3)
        self.play(Create(g), FadeIn(col))
        self.play(Create(crackX), FadeIn(sh))
        self.sync()
        self.say("If the pier's flexural strength is higher than its shear strength, then before the pier can "
                 "form a ductile flexural hinge, it fails in shear: diagonal cracks, sudden loss of strength, "
                 "no warning. All the deformability and ductility we were counting on never shows up. Capacity "
                 "design was invented to make this impossible.")
        self.sync()
        self.play(FadeOut(VGroup(g, col, crackX, sh)))

        # intra-member hierarchy
        hb = base + LEFT * 3.5
        g2 = Line(hb + LEFT * 1.3, hb + RIGHT * 1.3, color=MUTED)
        col2 = Rectangle(width=0.5, height=2.6, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(hb + UP * 1.3)
        hinge = Ellipse(width=0.8, height=0.4, color=ACCENT).move_to(hb + UP * 0.25)
        Vo = Arrow(hb + UP * 2.6 + LEFT * 1.4, hb + UP * 2.6 + LEFT * 0.25, buff=0, color=RED_C)
        vtex = MathTex(r"V_o", font_size=34, color=RED_C).next_to(Vo, UP, buff=0.05)
        eqs = VGroup(MathTex(r"M_o=\phi_o\,M_n", font_size=36),
                     MathTex(r"V_o=\frac{M_o}{H}", font_size=36),
                     MathTex(r"V_{\text{shear capacity}}\ \ge\ V_o", font_size=36, color=GREEN_C)).arrange(DOWN, buff=0.3).move_to(RIGHT * 1 + DOWN * 1.6)
        lab = Text("(a) intra-member\nstrength hierarchy", font_size=20, color=ACCENT).next_to(eqs, RIGHT, buff=0.6)
        self.say("Capacity design has two ideas. The first is called intra-member strength hierarchy, meaning "
                 "a hierarchy of strengths inside one member. Suppose the pier forms its flexural hinge at the "
                 "base. The largest moment that hinge can really develop is its overstrength moment, M o: the "
                 "nominal moment capacity M n times an overstrength factor phi o, which accounts for steel being "
                 "stronger than specified and for strain hardening. For a cantilever pier of height H, the "
                 "shear that comes with that moment is M o over H. So we design the shear capacity to be at "
                 "least this overstrength-based shear demand. Then shear can never fail first.")
        self.play(Create(g2), FadeIn(col2), FadeIn(hinge))
        self.play(GrowArrow(Vo), FadeIn(vtex))
        self.play(Write(eqs[0]))
        self.play(Write(eqs[1]))
        self.play(Write(eqs[2]), FadeIn(lab))
        self.sync()
        self.why("Why use the overstrength moment, not the moment from the analysis?",
                 ["The analysis force was reduced by R: it is not what really happens.",
                  "The hinge will develop its real flexural capacity, plus overstrength.",
                  "That real moment drives the real shear, V = M/H.",
                  "Shear failure is brittle, so it must be designed against the true maximum."],
                 a_say="Because the force from the analysis was deliberately reduced, by the response reduction "
                       "factor R. It does not describe what actually happens. When the earthquake comes, the "
                       "hinge will develop its real flexural capacity, and a bit more, because real steel is "
                       "stronger than specified and hardens as it strains. That real moment is what drives the "
                       "real shear. And since shear failure is brittle, giving no warning, we design against the "
                       "true maximum shear, not the reduced one.",
                 width=12.5)
        self.play(FadeOut(VGroup(g2, col2, hinge, Vo, vtex, eqs, lab)))

        # inter-member hierarchy
        ib = base + LEFT * 2.5
        deck = Rectangle(width=3.2, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(ib + UP * 2.95)
        brg = Rectangle(width=0.5, height=0.12, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(ib + UP * 2.74)
        pc = Rectangle(width=0.5, height=2.4, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(ib + UP * 1.48)
        fd = Rectangle(width=2.0, height=0.3, fill_color=MUTED, fill_opacity=0.8, stroke_color=INK).move_to(ib + UP * 0.13)
        hinge2 = Ellipse(width=0.8, height=0.4, color=RED_C).move_to(ib + UP * 0.5)
        ladder = VGroup(Text("foundation, bearing, deck:  strength  >  pier overstrength", font_size=22, color=GREEN_C),
                        Text("pier: the only place a hinge may form", font_size=22, color=RED_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 2.8 + DOWN * 1.6)
        lab2 = Text("(b) inter-member strength hierarchy", font_size=22, color=ACCENT).next_to(ladder, UP, buff=0.4)
        self.say("The second idea is inter-member strength hierarchy, a hierarchy between members. Proportion "
                 "the flexural capacities of adjoining members, for example the pier and the foundation, so that "
                 "damage can occur only in the members and locations we anticipate. In our bridge: the "
                 "foundation, the bearings and the deck are made stronger than the overstrength of the pier, so "
                 "the hinge can only form in the pier. This is the rule we saw at the end of Chapter One, now "
                 "with its proper name.")
        self.play(FadeIn(VGroup(deck, brg, pc, fd)))
        self.play(FadeIn(hinge2), FadeIn(lab2), FadeIn(ladder))
        self.sync()
        self.play(FadeOut(VGroup(deck, brg, pc, fd, hinge2, ladder, lab2)))

        # 4 displacement-based
        self.play(Indicate(marks[3]))
        self.say("In the last decade of the twentieth century came displacement-based design. Since earthquakes "
                 "impose displacement, why not start from displacement? This approach determines the design "
                 "lateral force from the expected displacement capacity, or from related quantities such as the "
                 "plastic rotation capacity of the critical elements. Deformability now enters the calculation "
                 "quantitatively, along with stiffness and strength.")
        self.sync()
        steps = VGroup(MathTex(r"\Delta_d", r"\ \text{(target displacement)}", font_size=34),
                       MathTex(r"\xi_{eq}(\mu)", r"\ \text{(damping from ductility)}", font_size=34),
                       MathTex(r"T_{eff}", r"\ \text{(read off a displacement spectrum)}", font_size=34),
                       MathTex(r"K_{eff}=\frac{4\pi^2 m}{T_{eff}^2}", font_size=34),
                       MathTex(r"V_{base}=K_{eff}\,\Delta_d", font_size=38, color=PURPLE_C)).arrange(DOWN, buff=0.22).move_to(DOWN * 1.55)
        steps[0][0].set_color(PURPLE_C)
        bk = Text("background: Priestley's direct displacement-based design, one example", font_size=18, color=MUTED).to_edge(DOWN, buff=0.35).shift(RIGHT * 2)
        self.say("Here is one well-known version, Priestley's direct displacement-based design, as background. "
                 "Choose the target displacement the structure can safely reach. From the ductility at that "
                 "displacement, estimate an equivalent viscous damping. Read the effective period that produces "
                 "this displacement from a damped displacement spectrum. Convert the period to an effective "
                 "stiffness, K eff equals four pi squared m over T eff squared. And the design base shear is "
                 "simply K eff times the target displacement. Notice the logic runs backwards compared with "
                 "force-based design: displacement first, force last.")
        for s_ in steps:
            self.play(FadeIn(s_, shift=DOWN * 0.1), run_time=0.8)
        self.play(FadeIn(bk))
        self.sync()
        self.say("The primary goals are to limit plastic deformations in the structural elements to acceptable "
                 "levels, and to guarantee enough global displacement capacity for the displacement demands of "
                 "the earthquake. Recent studies even bring the desirable collapse mechanism into the "
                 "calculation, through what is called the theory of plastic mechanism control.")
        self.sync()
        self.play(FadeOut(steps), FadeOut(bk))

        # 5 energy-based
        self.play(Indicate(marks[4]))
        en = MathTex(r"E_I", r"=", r"E_K", r"+", r"E_\xi", r"+", r"E_S", r"+", r"E_H", font_size=46).move_to(DOWN * 1.2)
        en[0].set_color(RED_C)
        en[8].set_color(ACCENT)
        legend = VGroup(Text("input  =  kinetic + damping + elastic strain + hysteretic", font_size=22, color=MUTED),
                        Text("background: the energy balance of a vibrating structure", font_size=18, color=MUTED)
                        ).arrange(DOWN, buff=0.2).next_to(en, DOWN, buff=0.4)
        self.say("And looking ahead, energy-based design. Here the design force comes from the energy "
                 "dissipation capacity of the structure. As background, here is the energy balance behind it: "
                 "the energy the earthquake puts in, E I, is shared between kinetic energy, energy dissipated by "
                 "viscous damping, recoverable elastic strain energy, and hysteretic energy dissipated by "
                 "yielding. Energy-based design aims to ensure the anticipated inelastic behaviour, to limit the "
                 "energy demand in critical elements to safe thresholds, and to make sure the structure has "
                 "enough deformability and a minimum energy dissipation capacity.")
        self.play(Write(en), FadeIn(legend))
        self.sync()
        self.play(FadeOut(en), FadeOut(legend))
        conc = para("Each stage added one more attribute to the calculation, reflecting an increasingly nuanced "
                    "understanding of how structures should respond in earthquakes.", size=26, width=12, color=ACCENT).move_to(DOWN * 1.5)
        self.say("Each stage in this evolution added one more attribute, to improve safety under strong "
                 "shaking. Stiffness, then strength, then hierarchy, then deformability, and now energy.")
        self.play(FadeIn(conc))
        self.sync()
        self.recap(["Stiffness-based, then force-based design",
                    "Capacity design: choose where the damage goes",
                    "Displacement-based: design for how far it moves",
                    "Energy-based: the emerging frontier",
                    "Each step added one more attribute"],
                   "Quick recap. From stiffness, to force, to capacity design, where we choose where the damage goes, "
                   "to displacement, and now energy. Every step added one more attribute.")


# =============================================================================
class C2S03_PerformanceBased(LectureScene):
    def construct(self):
        self.section_title("2.1", "Performance-based design",
                           "the philosophy evolved too")
        self.say("Design approaches evolved, and so did the philosophy behind them. We already accept that a bridge "
                 "may be damaged in a big earthquake, as long as it doesn't collapse. But that raises two very "
                 "awkward questions.")
        self.sync()
        self.clear_all()
        q1 = Text("If damage is permitted, what is the acceptable level of it?", font_size=32, color=ACCENT)
        q2 = Text("Is it the same for all structures, and all categories of a structure?", font_size=32, color=ACCENT)
        qs = VGroup(q1, q2).arrange(DOWN, buff=0.6)
        self.say("If damage is permitted, what is the acceptable level of it? And, is it the same for all "
                 "structures, and for all categories of a structure?")
        self.play(Write(q1), run_time=1.5)
        self.play(Write(q2), run_time=1.5)
        self.sync()
        self.play(qs.animate.scale(0.6).to_edge(UP, buff=0.5))

        rows = [("Frequent, minor shaking", "no damage, structural or non-structural", GREEN_C, 0.05),
                ("Occasional, moderate shaking", "no significant structural damage;\nsome non-structural damage", ACCENT, 0.12),
                ("Rare, major shaking", "structural damage, but NO collapse", RED_C, 0.3)]
        grp = VGroup()
        for i, (a, b, c, amp) in enumerate(rows):
            y = 1.0 - i * 1.7
            dk = Rectangle(width=1.6, height=0.14, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=0)
            pc = Rectangle(width=0.16, height=0.9, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=0).next_to(dk, DOWN, buff=0)
            gl = Line(LEFT * 1, RIGHT * 1, color=MUTED).next_to(pc, DOWN, buff=0)
            br = VGroup(dk, pc, gl).move_to([-5, y, 0])
            ta = Text(a, font_size=26, color=c, weight=BOLD).move_to([-1.6, y + 0.2, 0])
            tb = Text(b, font_size=20, color=INK).next_to(ta, DOWN, buff=0.1)
            grp.add(VGroup(br, VGroup(ta, tb)))
        self.say("The refined philosophy that emerged in the nineteen nineties expects a normal structure to "
                 "resist frequent, minor shaking without any damage to structural or non-structural elements. "
                 "Occasional, moderate shaking without significant damage to structural elements, but with some "
                 "damage to non-structural ones. And rare, major shaking with damage to structural elements, but "
                 "no collapse.")
        for (br, tx), (_, _, c, amp) in zip(grp, rows):
            self.play(FadeIn(br), FadeIn(tx), run_time=0.8)
            self.play(br.animate.shift(RIGHT * amp), run_time=0.15)
            self.play(br.animate.shift(LEFT * 2 * amp), run_time=0.3)
            self.play(br.animate.shift(RIGHT * amp), run_time=0.15)
        self.sync()
        pb = box_label("Performance-Based Earthquake-Resistant Design (PBEqRD)", color=PURPLE_C, size=26).to_edge(DOWN, buff=0.5)
        self.say("This is now widely known as performance-based earthquake-resistant design, P B E q R D.")
        self.play(FadeIn(pb))
        self.sync()
        self.why("Does 'performance-based' mean performance is a number in the design?",
                 ["No. The design approaches are still the same five.",
                  "Stiffness-based uses stiffness; displacement-based uses displacement...",
                  "'Performance-based' is the philosophy that sets the target values",
                  "of those attributes, depending on the performance objective."],
                 a_say="No, and the thesis makes this point in a footnote. The term performance-based does not "
                       "mean that performance is used as a quantity in the design calculations, the way stiffness "
                       "is in stiffness-based design, or displacement in displacement-based design. The design "
                       "approaches are still the ones we just saw. What changes is that the target values of the "
                       "five quantifiable attributes can now be modified, depending on a specific performance "
                       "objective.",
                 width=12.5)
        self.clear_all()

        # --- 2.1.1 definitions
        self.set_corner("2.1.1  Performance definition, level, and objective")
        hd = self.headline("2.1.1  Three words that are easy to confuse")
        self.play(FadeIn(hd))
        defs = [("Performance definition", "a metric: how performance is measured",
                 "damage, downtime, economic loss, fatality", BLUE_C),
                ("Performance level", "a technical threshold not to be exceeded",
                 "slight / moderate / extensive damage;  retrofit in 1-3, 4-10, 10-30 days", ACCENT),
                ("Performance objective", "a philosophical target to achieve",
                 "“slight damage in a bridge under a moderate earthquake”", GREEN_C)]
        blocks = VGroup()
        for n, d, e, c in defs:
            b = VGroup(Text(n, font_size=28, color=c, weight=BOLD), Text(d, font_size=22),
                       Text("e.g. " + e, font_size=19, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            blocks.add(b)
        blocks.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.2)
        narr = ["Section two point one point one fixes three terms, because the literature uses them in "
                "contradictory ways. A performance definition, also called a performance measure, is a metric: "
                "the thing we measure performance by. Damage, downtime, economic loss, fatalities.",
                "A performance level is a technical threshold that must not be exceeded. The states of damage, "
                "slight, moderate, extensive, are performance levels. So is the time needed to retrofit: one to "
                "three days, four to ten, ten to thirty.",
                "And a performance objective is a philosophical target: for example, slight damage in a bridge "
                "under a moderate-level earthquake. It ties a performance level to a level of earthquake "
                "intensity."]
        for b, n in zip(blocks, narr):
            self.say(n)
            self.play(FadeIn(b, shift=RIGHT * 0.2))
            self.sync()
        self.clear_all()

        # --- Table 2.1
        hd = self.headline("Table 2.1: performance objectives for three bridge categories")
        self.play(FadeIn(hd))
        cols = ["Intensity \\ Loss", "< ₹1 lakh", "₹1-10 lakh", "₹10 lakh-1 crore", "> ₹1 crore"]
        lev = ["Negligible", "Minor", "Moderate", "Major", "Severe", "Extreme"]
        rows = [cols] + [[l, "", "", "", ""] for l in lev]
        tb = table(rows, col_w=[2.6, 2.2, 2.2, 2.6, 2.2], size=20, row_h=0.62).shift(DOWN * 0.35)
        self.say("Table two point one makes this concrete. The performance definition is economic loss, in "
                 "rupees, with four performance levels across the top: under one lakh, one to ten lakh, ten lakh "
                 "to one crore, and above one crore. Down the side, six qualitative levels of earthquake "
                 "intensity, from negligible to extreme.")
        self.play(FadeIn(tb))
        self.sync()
        cat = {"Normal": (GREEN_C, [(1, 1), (2, 2), (3, 3), (4, 4)]),
               "Important": (ACCENT, [(2, 1), (3, 2), (4, 3), (5, 4)]),
               "Critical": (RED_C, [(3, 1), (4, 2), (5, 3), (6, 4)])}
        narr = {"Normal": "Now the objectives. For a Normal bridge: negligible shaking may cause less than a lakh "
                          "of loss. Minor shaking, up to ten lakh. Moderate shaking, up to a crore. And major "
                          "shaking may cause more. A diagonal.",
                "Important": "For an Important bridge, the same diagonal shifted down by one row. It must keep "
                             "losses under a lakh even in minor shaking, and only in severe shaking may the loss "
                             "exceed a crore.",
                "Critical": "And for a Critical bridge, shifted down once more. Losses stay under a lakh up to "
                            "moderate shaking, and only extreme shaking may cause the largest loss."}
        for name, (c, cells) in cat.items():
            self.say(narr[name])
            anims = []
            for r, cc in cells:
                t = Text(name, font_size=19, color=c).move_to(
                    [tb.cells[0][cc].get_x(), tb.cells[r][0].get_y(), 0])
                anims.append(FadeIn(t, scale=1.3))
            self.play(LaggedStart(*anims, lag_ratio=0.3), run_time=2)
            self.sync()
        self.say("The whole table is the set of performance objectives. The more important the bridge, the "
                 "rarer the earthquake must be before a given level of loss is accepted.")
        self.sync()
        self.clear_all()

        # --- Table 2.2
        hd = self.headline("Table 2.2: the same ideas, different names")
        self.play(FadeIn(hd))
        rows = [["", "Technical threshold", "Philosophical target"],
                ["This thesis", "Performance Level", "Performance Objective"],
                ["Eurocode (CEN)", "Damage State", "Performance Requirement"],
                ["AASHTO (USA)", "Performance Objective", "Performance Criteria"],
                ["CALTRANS (USA)", "Damage and Functional State", "Performance Criteria"],
                ["JRA (Japan)", "Limit State", "Performance"],
                ["NZTA (New Zealand)", "Damage and Functional State", "Performance Requirement"],
                ["CSA (Canada)", "Performance Criteria", "Performance Level"]]
        tb = table(rows, col_w=[3.2, 4.3, 4.3], size=21, align="left").shift(DOWN * 0.3)
        for c in range(3):
            tb.cells[1][c].set_color(ACCENT)
        self.say("Different Standards use these words differently, and sometimes in opposite ways. Table two "
                 "point two lines them up. Look at the last row: Canada calls the technical threshold a "
                 "performance criterion and the target a performance level, the exact reverse of this thesis. "
                 "And the United States' AASHTO calls the threshold a performance objective. So whenever you "
                 "read a Standard, translate its words into the thesis convention: performance level for the "
                 "threshold, performance objective for the target.")
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # --- where research went
        hd = self.headline("From the 2000s: probabilistic tools, and two paths")
        self.play(FadeIn(hd))
        self.say("Soon after this philosophy was born, it was understood that separating earthquakes into "
                 "frequent, occasional and rare, quantitatively, needs probabilistic tools, because of the high "
                 "uncertainty involved. But practical design needs simple procedures, free from probability. So "
                 "from the beginning of the twenty-first century, research focused on three things.")
        three = VGroup(box_label("characterise the hazard (2.4)", color=RED_C, size=24),
                       box_label("evaluate structural performance (2.5)", color=BLUE_C, size=24),
                       box_label("combine them into risk (2.6)", color=PURPLE_C, size=24)).arrange(RIGHT, buff=0.3).shift(UP * 1.2)
        if three.width > 13:
            three.scale_to_fit_width(13)
        self.play(LaggedStart(*[FadeIn(t) for t in three], lag_ratio=0.4), run_time=2)
        self.sync()
        p1 = VGroup(Text("Probabilistic PBEqRD = Risk-Based EqRD", font_size=26, color=PURPLE_C, weight=BOLD),
                    Text("research; not well-explored for single-column piers", font_size=22, color=MUTED)).arrange(DOWN, buff=0.12)
        p2 = VGroup(Text("Deterministic PBEqRD", font_size=26, color=BLUE_C, weight=BOLD),
                    Text("adopted by design Standards: simplified checks,\nprescriptive provisions", font_size=22, color=MUTED)).arrange(DOWN, buff=0.12)
        for p_ in (p1, p2):
            p_[0].scale(0.85)
            p_[1].scale(0.85)
        paths = VGroup(p1, p2).arrange(RIGHT, buff=0.8).shift(DOWN * 1.0)
        if paths.width > 13:
            paths.scale_to_fit_width(13)
        a1 = Arrow(three.get_bottom(), p1.get_top(), color=PURPLE_C)
        a2 = Arrow(three.get_bottom(), p2.get_top(), color=BLUE_C)
        self.say("These three pieces combine into probabilistic performance-based design, also called "
                 "risk-based earthquake-resistant design. That is the path of this thesis, and the thesis notes "
                 "that descriptive risk-based design procedures are not well explored for bridges with "
                 "single-column piers. Meanwhile, the Standards took a simpler path: deterministic "
                 "performance-based design, with simplified quantitative checks and prescriptive provisions. "
                 "Sections two point three to two point six will look at each piece in detail.")
        self.play(GrowArrow(a1), FadeIn(p1))
        self.play(GrowArrow(a2), FadeIn(p2))
        self.sync()
        self.check("Performance-based design has a probabilistic form. What is it called, and which form do the "
                   "design Standards use?",
                   ["The probabilistic form is risk-based design: the path of this thesis.",
                    "The Standards use the simpler deterministic form."],
                   q_say="Check your understanding. Performance-based design comes in two flavours. What is its "
                         "probabilistic form called, and which flavour do the Standards actually use?",
                   a_say="The probabilistic form is risk-based design, and that's the road this thesis takes. The "
                         "Standards keep to the simpler, deterministic form.")
        self.recap(["Performance-based design asks: how much damage is acceptable?",
                    "Performance definition, level and objective",
                    "Probabilistic version = risk-based design: this thesis",
                    "Standards use the simpler deterministic version"],
                   "Quick recap. Performance-based design asks how much damage is acceptable, and for which bridge. "
                   "Its probabilistic form is risk-based design, the path of this thesis, while Standards take the "
                   "simpler deterministic path. Next up: what real earthquakes did to real bridges.")
