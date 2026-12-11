"""Chapter 3, part A: the new idea, and the steel laws (3.0 to 3.1.1.2).

C3S00  Opening: what a damage index like 22.47 will mean, the damage envelope idea,
       the two analyses (Uni-NSA for capacity, Tri-NRHA for demand), the three steps
C3S01  Scope of 3.1 (flexure, Timoshenko elements, H/d > 3, shear check), Fig 3.1, and
       reinforcement in tension: Ramberg-Osgood, Eq 3.1 and the exponent Eq 3.1.1
C3S02  Reinforcement in compression up to buckling: Eq 3.2, Euler background, ties as
       springs, reduced modulus, the seven-step buckling-stress iteration (Eqs 3.3 to 3.6),
       Figs 3.2 to 3.4
C3S03  After buckling: Dhakal-Maekawa with the thesis's change (Eq 3.7, Fig 3.5)

Curves are calculated in common/damage.py from the thesis's equations. Fig 3.2 (the Cc chart
of Russo 1988) has no data in the text, so a smooth stand-in with the same trend is used and
the screen says so.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.damage import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

STATE_COL = {"C": BLUE_C, "Y": GREEN_C, "S": ACCENT, "B": PURPLE_C, "Cr": RED_C, "F": "#ff9f43"}


def big_number(txt, size=120, color=ACCENT):
    return Text(txt, font_size=size, color=color, weight=BOLD)


# =============================================================================
class C3S00_Opening(LectureScene):
    def construct(self):
        t1 = Text("Chapter 3", font_size=34, color=ACCENT)
        t2 = Text("Identification and Quantification", font_size=50, weight=BOLD)
        t3 = Text("of Structural Damage", font_size=50, weight=BOLD)
        grp = VGroup(t1, t2, t3).arrange(DOWN, buff=0.3)
        self.say("Chapter three! And this is the big one. This is where the thesis stops reviewing other people's "
                 "work and builds its own tool. Identification and quantification of structural damage.")
        self.play(FadeIn(t1, shift=DOWN * 0.3), Write(t2), Write(t3), run_time=2)
        self.set_corner("Chapter 3")
        self.sync()
        self.clear_all()

        # hook: the number
        n = big_number("22.47")
        self.say("Let me start with a number. Twenty two point four seven.")
        self.play(FadeIn(n, scale=1.3))
        self.sync()
        self.say("Right now that's just a number. But by the end of this video, you'll read it the way a doctor reads "
                 "an X ray. You'll look at it and say: ah, this pier cracked, its bars yielded, its cover concrete "
                 "spalled off, and then its bars buckled. And it's almost halfway towards the next damage state. "
                 "All of that, from one number! Sounds like magic? It's not. It's arithmetic, done very cleverly.")
        integer = Text("22", font_size=120, color=BLUE_C, weight=BOLD)
        dec = Text(".47", font_size=120, color=GREEN_C, weight=BOLD)
        g2 = VGroup(integer, dec).arrange(RIGHT, buff=0.05)
        self.play(ReplacementTransform(n, g2))
        l1 = Text("which damage states happened", font_size=26, color=BLUE_C).next_to(integer, DOWN, buff=0.5).shift(LEFT * 1.6)
        l2 = Text("how far into the last one", font_size=26, color=GREEN_C).next_to(dec, DOWN, buff=0.5).shift(RIGHT * 1.4)
        a1 = Arrow(l1.get_top(), integer.get_bottom(), color=BLUE_C, buff=0.1)
        a2 = Arrow(l2.get_top(), dec.get_bottom(), color=GREEN_C, buff=0.1)
        self.play(FadeIn(l1), GrowArrow(a1))
        self.play(FadeIn(l2), GrowArrow(a2))
        self.sync()
        self.clear_all()

        # quote
        q = para("“Damage assessment is not about pointing fingers — it's about learning, evolving, "
                 "and protecting lives.”", size=32, color=INK, width=10.5)
        who = Text("— Mete Sozen", font_size=26, color=ACCENT).next_to(q, DOWN, buff=0.4).align_to(q, RIGHT)
        self.say("The chapter opens with Mete Sozen again. Damage assessment is not about pointing fingers. It's about "
                 "learning, evolving, and protecting lives.")
        self.play(FadeIn(q), FadeIn(who))
        self.sync()
        self.say("Why start there? Because our whole design philosophy, remember, is damage permitted, but no "
                 "collapse. We let piers get damaged on purpose! So we had better understand exactly how damage "
                 "starts, and how it grows. That understanding shows us the weak spots, and tells us how to fix them.")
        self.sync()
        self.clear_all()

        # recall the three-fold inadequacy
        hd = self.headline("Where Chapter 2 left us: the three-fold inadequacy")
        self.play(FadeIn(hd))
        cards = VGroup(
            box_label("1  Design\ncodes speak in damage states;\nclassical indices can't name them", BLUE_C, 22, w=3.9, h=2.0),
            box_label("2  Evaluation\nstrain methods assume\na damage order", ACCENT, 22, w=3.9, h=2.0),
            box_label("3  Inspection\nnobody can read a strain\ngauge in a real pier", RED_C, 22, w=3.9, h=2.0),
        ).arrange(RIGHT, buff=0.35).shift(UP * 0.3)
        self.say("Quick memory check. Chapter two ended with a problem in three parts. One: design codes describe damage "
                 "in states, like spalling or buckling, but the classical damage indices give you a number from zero "
                 "to one that can't tell you which states happened. Two: the modern strain-based methods quietly "
                 "assume an order of damage, and vertical shaking can change that order. Three: an inspector after an "
                 "earthquake can see spalling and buckled bars, but can't read strains inside the pier.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.4))
        self.sync()
        goal = para("Goal of this chapter: one damage index that a designer, an analyst and an inspector can all read.",
                    size=26, color=ACCENT, width=11).to_edge(DOWN, buff=0.9)
        self.say("So the goal of this chapter is wonderfully simple to say. One damage index that a designer, an "
                 "analyst, and an inspector can all read, and agree on.")
        self.play(FadeIn(goal))
        self.sync()
        self.objectives(
            ["Name the six flexural damage states and the strain that signals each one",
             "Choose material laws for bars (tension, buckling, after buckling) and for concrete",
             "Explain the damage envelope, and how axial load moves its fences",
             "Work out the UDIN and read a damage index such as 22.47",
             "Describe how the method was checked against shake-table tests and Park-Ang",
             "Use the damage index inside a design check"],
            "So here's what you'll be able to do by the end of this lecture. Six things, and by the last one, "
            "that mysterious twenty two point four seven will read like a sentence.")

        # overview: damage envelope + two analyses
        self.set_corner("3.0  Overview")
        hd = self.headline("3.0  The idea: a damage envelope")
        self.play(FadeIn(hd))
        c0 = np.array([-3.3, -0.4, 0])
        rings = VGroup()
        names = [("cracking", BLUE_C, 0.55), ("yielding", GREEN_C, 1.1), ("spalling", ACCENT, 1.65),
                 ("buckling", PURPLE_C, 2.2), ("crushing", RED_C, 2.6)]
        for nm, col, r in names:
            rings.add(Circle(radius=r, color=col, stroke_width=3).move_to(c0))
        labs = VGroup()
        for (nm, col, r), ang in zip(names, [200, 165, 140, 118, 97]):
            a = np.deg2rad(ang)
            t = Text(nm, font_size=17, color=col)
            t.add_background_rectangle(color=BG, opacity=0.85, buff=0.04)
            labs.add(t.move_to(c0 + r * np.array([np.cos(a), np.sin(a), 0])))
        ax_x = Arrow(c0 + LEFT * 2.9, c0 + RIGHT * 2.9, color=MUTED, buff=0, stroke_width=2)
        ax_y = Arrow(c0 + DOWN * 2.9, c0 + UP * 2.9, color=MUTED, buff=0, stroke_width=2)
        tx = Text("Δx", font_size=22, color=MUTED).next_to(ax_x, RIGHT, buff=0.1)
        ty = Text("Δy", font_size=22, color=MUTED).next_to(ax_y, UP, buff=0.05)
        self.say("Here's the core idea, and I love it. Look at the top of a pier from above. It can move in x, and in "
                 "y. Now imagine drawing fences around it. The first fence marks how far the top must move before the "
                 "concrete cracks. The next one, before the bars yield. Then spalling, then buckling, then crushing. "
                 "The thesis calls this set of fences the damage envelope.")
        self.play(GrowArrow(ax_x), GrowArrow(ax_y), FadeIn(tx), FadeIn(ty))
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.35), LaggedStart(*[FadeIn(l) for l in labs], lag_ratio=0.35), run_time=3)
        self.sync()
        tt = np.linspace(0, 1, 200)
        path_pts = [c0 + np.array([2.0 * np.sin(9 * t) * t * 1.15, 1.6 * np.sin(13 * t + 0.7) * t * 1.2, 0]) for t in tt]
        path = VMobject(stroke_color=INK, stroke_width=2.5).set_points_smoothly(path_pts)
        dot = Dot(path_pts[0], color=WHITE)
        self.say("Then you shake the pier with an earthquake, and trace where its top goes. Every time the path "
                 "crosses a fence, a new damage state has happened. No guessing the order. The fences tell you.")
        self.play(Create(path), MoveAlongPath(dot, path), run_time=6, rate_func=linear)
        self.sync()
        right = VGroup(
            box_label("Uni-NSA\nuni-directional nonlinear static\n→ the fences (capacity)", BLUE_C, 22, w=4.8, h=1.7),
            box_label("Tri-NRHA\ntri-directional nonlinear history\n→ the path (demand)", RED_C, 22, w=4.8, h=1.7),
        ).arrange(DOWN, buff=0.5).move_to([3.6, -0.4, 0])
        self.say("So the method needs two kinds of analysis. A uni-directional nonlinear static analysis, Uni N S A, "
                 "builds the fences. That's the capacity of the pier. And a tri-directional nonlinear response history "
                 "analysis, Tri N R H A, draws the path. That's the demand from the earthquake.")
        self.play(FadeIn(right[0], shift=LEFT * 0.2))
        self.play(FadeIn(right[1], shift=LEFT * 0.2))
        self.sync()
        self.why("Why use two different analyses at all?",
                 ["the fences depend only on the pier, not on the earthquake",
                  "so build them once, slowly and carefully, with fibres and strains",
                  "the path changes with every ground motion, and there are hundreds of them",
                  "so the many dynamic runs can stay fast"],
                 q_say="But wait. Why two analyses? Why not just do everything in one big dynamic run?",
                 a_say="Because the fences belong to the pier. They don't care which earthquake comes. So you build them "
                       "once, slowly and carefully, with fibres and strains. The path is different for every ground "
                       "motion, and a risk study needs hundreds of them. So the dynamic runs can stay quick. Capacity "
                       "once, demand many times. That's efficient!")
        self.clear_all()

        hd = self.headline("Three steps")
        self.play(FadeIn(hd))
        steps = VGroup(
            box_label("1  Pick material models that can tell the six damage states apart, by strain", BLUE_C, 24, w=11.5, h=0.95),
            box_label("2  Build the damage envelope with Uni-NSA", GREEN_C, 24, w=11.5, h=0.95),
            box_label("3  Get the damage sequence and damage index from Tri-NRHA", RED_C, 24, w=11.5, h=0.95),
        ).arrange(DOWN, buff=0.4)
        self.say("And the method has three steps. One: choose material models that can tell the six damage states apart "
                 "by their strains. Two: build the damage envelope with the static analysis. Three: run the dynamic "
                 "analysis and read off the damage sequence and the damage index.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in steps], lag_ratio=0.5))
        self.sync()
        self.say("That's also the plan for this video. Materials first, then the envelope, then the index, and then we "
                 "test it against real shake table experiments. Ready? Let's build it.")
        self.sync()
        self.clear_all()


# =============================================================================
class C3S01_SteelTension(LectureScene):
    def construct(self):
        self.section_title("3.1", "Material constitutive laws", "the right stress-strain curves to see six kinds of damage")
        self.clear_all()
        hd = self.headline("Six damage states, all read from strain")
        self.play(FadeIn(hd))
        rows = [("cracking", "cover concrete, tension", BLUE_C), ("spalling", "cover concrete, compression", ACCENT),
                ("crushing", "core concrete, compression", RED_C), ("yielding", "bars, tension", GREEN_C),
                ("buckling", "bars, compression", PURPLE_C), ("fracture", "bars, tension", "#ff9f43")]
        tbl = VGroup()
        for i, (a, b, c) in enumerate(rows):
            y = 1.6 - i * 0.62
            tbl.add(VGroup(Text(a, font_size=26, color=c, weight=BOLD).move_to([-5.2, y, 0], aligned_edge=LEFT),
                           Text(b, font_size=24, color=INK).move_to([-3.3, y, 0], aligned_edge=LEFT)))
        self.say("Quick question. If you could put a tiny strain gauge on every fibre inside a pier, how would you know "
                 "it had spalled? Easy: the cover concrete's compressive strain passed its limit. That's the trick of "
                 "this whole chapter. All six damage states are identified from strains. Cracking and spalling of the "
                 "cover concrete. Crushing of the core concrete. And yielding, buckling and fracture of the bars.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tbl], lag_ratio=0.25))
        self.sync()
        side = VGroup(
            Text("flexure governs", font_size=24, color=ACCENT),
            para("shear: elastic only, through Timoshenko frame elements", size=22, width=4.6),
            para("slenderness H/d kept above 3", size=22, width=4.6),
            para("shear demand / capacity checked at every instant; if it fails, redesign by capacity design", size=22, width=4.6),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.7, -0.2, 0])
        self.say("One boundary first. Everything here is about flexure, bending. The thesis does not model shear "
                 "plasticity. Shear deformation is still included, elastically, by using Timoshenko frame elements. "
                 "To keep that honest, the piers must be slender: height over the largest cross-section dimension "
                 "above three. And at every instant of the analysis, the shear demand is compared with the shear "
                 "capacity. If shear would fail, the design is revised, following capacity design, so shear can't "
                 "happen.")
        self.play(LaggedStart(*[FadeIn(s) for s in side], lag_ratio=0.4))
        self.sync()
        self.why("Why insist on H/d above three?",
                 ["short, stocky piers tend to fail in shear, suddenly",
                  "a shear failure has no strain-based damage states like the six above",
                  "slender piers bend first, so the six flexural states really describe their damage"],
                 q_say="Why does slenderness matter so much here? Why three?",
                 a_say="Because short, stocky piers like to fail in shear, and shear failure is sudden and brittle. It "
                       "doesn't walk politely through cracking, yielding, spalling and so on. Slender piers bend first, "
                       "so those six flexural damage states really do tell the story of their damage.")
        self.clear_all()

        # Fig 3.1 tree
        self.set_corner("3.1.1  Fine-tuning existing laws")
        hd = self.headline("Fig 3.1  The five material laws chosen")
        self.play(FadeIn(hd))
        root = box_label("Material constitutive law", ACCENT, 24).move_to([0, 2.3, 0])
        ten = box_label("In tension", BLUE_C, 22).move_to([-4.6, 1.2, 0])
        com = box_label("In compression", RED_C, 22).move_to([1.0, 1.2, 0])
        t1 = box_label("bars: Ramberg-Osgood", BLUE_C, 19).move_to([-4.0, 0.0, 0])
        t2 = box_label("concrete: Reinhardt", BLUE_C, 19).move_to([-4.0, -1.1, 0])
        c1 = box_label("unconfined concrete: Carreira-Chu\n(+ Kent-Park for the spalling strain)", RED_C, 18).move_to([2.6, 0.0, 0])
        c2 = box_label("confined concrete: Mander-Priestley-Park\n(+ Zahn-Park-Priestley for crushing)", RED_C, 18).move_to([2.6, -1.3, 0])
        c3 = box_label("bars: Ramberg-Osgood, then Dhakal-Maekawa\n(+ Papia-Russo-Zingone for buckling)", RED_C, 18).move_to([2.6, -2.6, 0])

        def elbow(parent, child):
            x = parent.get_left()[0] + 0.3
            return VMobject(stroke_color=MUTED, stroke_width=2).set_points_as_corners(
                [[x, parent.get_bottom()[1], 0], [x, child.get_center()[1], 0], [child.get_left()[0], child.get_center()[1], 0]])

        for kid in (t1, t2):
            kid.shift(RIGHT * (ten.get_left()[0] + 0.7 - kid.get_left()[0]))
        for kid in (c1, c2, c3):
            kid.shift(RIGHT * (com.get_left()[0] + 0.7 - kid.get_left()[0]))
        lines = VGroup(Line(root.get_bottom(), ten.get_top(), color=MUTED), Line(root.get_bottom(), com.get_top(), color=MUTED),
                       elbow(ten, t1), elbow(ten, t2), elbow(com, c1), elbow(com, c2), elbow(com, c3))
        self.say("Here's the cast. Five existing material laws, each fine-tuned a little, without making them "
                 "complicated. In tension: the Ramberg Osgood model for the bars, and the Reinhardt model for concrete. "
                 "In compression: Carreira and Chu for unconfined cover concrete, Mander, Priestley and Park for the "
                 "confined core, and for the bars, Ramberg Osgood up to buckling, then Dhakal and Maekawa after it. "
                 "Three more models help pin down specific damage strains: Kent and Park for spalling, Zahn, Park and "
                 "Priestley for crushing, and Papia, Russo and Zingone for the buckling stress.")
        self.play(FadeIn(root))
        self.play(Create(lines[0]), Create(lines[1]), FadeIn(ten), FadeIn(com))
        self.play(Create(lines[2]), Create(lines[3]), FadeIn(t1), FadeIn(t2))
        self.play(Create(lines[4]), Create(lines[5]), Create(lines[6]), FadeIn(c1), FadeIn(c2), FadeIn(c3))
        self.sync()
        self.clear_all()

        # RO in tension
        self.set_corner("3.1.1.1  Bars in tension")
        hd = self.headline("3.1.1.1  Bars in tension: Ramberg-Osgood")
        self.play(FadeIn(hd))
        e31 = MathTex(r"\varepsilon_{st} = \frac{f_{st}}{E_s} + \varepsilon_p\left(\frac{f_{st}}{f_y}\right)^{\alpha}",
                      r"\quad 0 \le f_{st} \le f_u", font_size=40).move_to([0, 2.1, 0])
        tag = Text("Eq 3.1", font_size=20, color=MUTED).next_to(e31, RIGHT, buff=0.3)
        self.say("Bars in tension get the Ramberg Osgood law, equation three point one. Originally it was written for "
                 "metal alloys like stainless steel and aluminium. Look at its shape: the strain is an elastic part, "
                 "stress over E s, plus a nonlinear part, epsilon p times stress over yield to the power alpha.")
        self.play(Write(e31), FadeIn(tag))
        self.sync()
        defs = VGroup(MathTex(r"E_s = 200\ \text{GPa}", font_size=30), MathTex(r"\varepsilon_p = 0.002\ \ (0.2\%\ \text{proof stress})", font_size=30)).arrange(RIGHT, buff=0.8).next_to(e31, DOWN, buff=0.3)
        self.play(FadeIn(defs))
        ax, labs = plot_axes([0, 0.03, 0.005], [0, 650, 100], 6.4, 3.4, "strain", "stress (MPa)", 18)
        VGroup(ax, labs).move_to([-2.9, -1.6, 0])
        e = np.linspace(0, 0.03, 300)
        mild = np.where(e < 415 / ES, e * ES, np.where(e < 0.012, 415, 415 + (e - 0.012) * 6000))
        hysd = ro_stress(e, 500, 1.25)
        cm = curve(ax, e, mild, MUTED, 3)
        ch = curve(ax, e, hysd, BLUE_C, 4)
        lg = legend([("mild steel: flat yield plateau", MUTED), ("HYSD bar (Ramberg-Osgood)", BLUE_C)], 19).move_to([3.6, -0.7, 0])
        self.say("Why this model? Modern high yield strength deformed bars, H Y S D bars, the ones in today's piers, "
                 "don't have a flat yield plateau. Old mild steel yields and then stays flat for a while. H Y S D bars "
                 "curve smoothly from elastic into hardening. Ramberg Osgood draws exactly that smooth knee.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(cm), run_time=1.5)
        self.play(Create(ch), run_time=2)
        self.play(FadeIn(lg))
        self.sync()
        # proof stress demo
        off = DashedLine(ax.c2p(0.002, 0), ax.c2p(0.002 + 560 / ES, 560), color=ACCENT)
        dot = Dot(ax.c2p(float(ro_strain(500.0)), 500), color=ACCENT)
        dl = Text("f = fy at strain fy/Es + 0.002", font_size=19, color=ACCENT).next_to(lg, DOWN, buff=0.4).align_to(lg, LEFT)
        self.say("And what does yield even mean when there's no plateau? The 0.2 percent proof stress. Draw a line "
                 "parallel to the elastic slope, starting at a strain of 0.002. Where it meets the curve, that's f y. "
                 "Plug f equals f y into the equation, and you get exactly that: f y over E s, plus 0.002. Neat, the "
                 "definition is built right in.")
        self.play(Create(off), FadeIn(dot), FadeIn(dl))
        self.sync()
        self.why("Why write strain as a function of stress, and not the other way round?",
                 ["for a buckling bar we first find the buckling stress fb",
                  "then the buckling strain comes straight out: plug fb into the same equation",
                  "no inversion, no iteration"],
                 q_say="Here's a subtle one. Most models give stress as a function of strain. This one gives strain as a "
                       "function of stress. Why would the thesis want that?",
                 a_say="Because later we compute the buckling stress of a bar first. And the damage state is defined by a "
                       "strain. With strain as a function of stress, you just plug the buckling stress in, and out pops "
                       "the buckling strain. No inverting, no iterating. Very handy.")
        self.clear_all()

        # alpha
        hd = self.headline("Eq 3.1.1  The exponent alpha depends on fu / fy")
        self.play(FadeIn(hd))
        e311 = MathTex(r"\alpha = 24.6181 - 9.65414\,\frac{f_u}{f_y} + 0.0109621\,\exp\!\left[19.0647 - 10.1039\,\frac{f_u}{f_y}\right]",
                       font_size=34).move_to([0, 2.1, 0])
        self.say("The exponent alpha controls how sharp the knee is. The thesis fits it to the ratio of ultimate to "
                 "yield strength, f u over f y, in equation three point one point one.")
        self.play(Write(e311))
        self.sync()
        ax, labs = plot_axes([1.1, 1.6, 0.1], [0, 50, 10], 5.0, 3.2, "fu / fy", "alpha", 18)
        VGroup(ax, labs).move_to([-3.6, -1.3, 0])
        rr = np.linspace(1.1, 1.6, 100)
        ca = curve(ax, rr, [ro_alpha(x) for x in rr], ACCENT, 4)
        self.play(Create(ax), FadeIn(labs), Create(ca))
        ax2, labs2 = plot_axes([0, 0.16, 0.04], [0, 800, 200], 5.2, 3.2, "strain", "stress (MPa)", 18)
        VGroup(ax2, labs2).move_to([3.3, -1.3, 0])
        r = ValueTracker(1.25)
        mk = always_redraw(lambda: Dot(ax.c2p(r.get_value(), ro_alpha(r.get_value())), color=WHITE))
        cur = always_redraw(lambda: curve(ax2, np.linspace(0, 0.16, 200),
                                          ro_stress(np.linspace(0, 0.16, 200), 500, r.get_value()), BLUE_C, 4))
        rd = always_redraw(lambda: MathTex(rf"\tfrac{{f_u}}{{f_y}} = {r.get_value():.2f},\ \ \alpha = {ro_alpha(r.get_value()):.2f}",
                                           font_size=30, color=INK).move_to([0.1, 1.2, 0]))
        self.say("Let's play with it. Here's alpha against f u over f y, and next to it the stress strain curve of a "
                 "500 megapascal bar. Watch what happens as I slide the ratio.")
        self.play(Create(ax2), FadeIn(labs2))
        self.add(mk, cur, rd)
        self.sync()
        self.play(r.animate.set_value(1.10), run_time=2.5)
        self.say("At 1.1, alpha is about 45. A huge exponent means a very sharp knee, and almost no hardening: the bar "
                 "can't get much stronger than its yield. Now slide up.")
        self.sync()
        self.play(r.animate.set_value(1.55), run_time=3)
        self.say("At 1.55, alpha drops to about 10: a gentle knee and lots of hardening. Real H Y S D bars sit anywhere "
                 "between 1.10 and 1.60. But the average for commonly available bars is about 1.27, so the thesis uses "
                 "1.25. And then alpha is 19.3817, exactly the value the thesis quotes. I checked!")
        self.play(r.animate.set_value(1.25), run_time=2)
        box = SurroundingRectangle(rd, color=ACCENT)
        self.play(Create(box))
        self.sync()
        self.clear_all()


# =============================================================================
class C3S02_BarBuckling(LectureScene):
    def construct(self):
        self.section_title("3.1.1.2", "Bars in compression", "when does a bar buckle between its ties?")
        self.clear_all()
        hd = self.headline("A bar in a pier is a tiny column")
        self.play(FadeIn(hd))
        self.say("Grab a drinking straw, hold it at both ends, and push. It bows sideways and gives up. That's buckling. "
                 "Now, a longitudinal bar in a pier is exactly that: a long, thin column of steel. While the cover "
                 "concrete is there, the bar is held in place. But once the cover spalls off, all that holds the bar is "
                 "the ties, every S v millimetres. Between two ties, the bar is on its own.")
        x0 = -3.5
        bar = Line([x0, -2.5, 0], [x0, 2.3, 0], color=GREEN_C, stroke_width=8)
        ties = VGroup(*[Line([x0 - 0.6, y, 0], [x0 + 0.6, y, 0], color=BLUE_C, stroke_width=4) for y in np.linspace(-2.3, 2.1, 5)])
        sv = BraceBetweenPoints([x0 + 0.7, ties[1].get_center()[1], 0], [x0 + 0.7, ties[2].get_center()[1], 0], direction=RIGHT, color=MUTED)
        svl = MathTex("S_v", font_size=32, color=MUTED).next_to(sv, RIGHT, buff=0.1)
        self.play(Create(bar), Create(ties), FadeIn(sv), FadeIn(svl))
        self.sync()
        bent = VMobject(stroke_color=GREEN_C, stroke_width=8)
        ys = np.linspace(-2.5, 2.3, 120)
        tie_y = np.linspace(-2.3, 2.1, 5)
        def bow(y):
            k = np.searchsorted(tie_y, y)
            if k <= 0 or k >= len(tie_y):
                return 0
            a, b = tie_y[k - 1], tie_y[k]
            return 0.35 * np.sin(np.pi * (y - a) / (b - a)) * (1 if k % 2 else -1)
        bent.set_points_smoothly([[x0 + bow(y), y, 0] for y in ys])
        e32 = MathTex(r"\varepsilon_{sc} = \frac{f_{sc}}{E_s} + \varepsilon_p\left(\frac{f_{sc}}{f_y}\right)^{\alpha}",
                      r"\quad 0 \le f_{sc} \le f_b", font_size=36).move_to([2.6, 1.6, 0])
        t32 = Text("Eq 3.2", font_size=20, color=MUTED).next_to(e32, DOWN, buff=0.15)
        self.say("Up to buckling, the bar in compression follows the same Ramberg Osgood law, equation three point two. "
                 "Just with compressive stress and strain, and it stops at the buckling stress, f b. So the whole game "
                 "is: what is f b?")
        self.play(Write(e32), FadeIn(t32))
        self.play(Transform(bar, bent), run_time=1.5)
        self.sync()
        self.clear_all()

        # Euler background
        hd = self.headline("Background: Euler buckling, and the effective length")
        self.play(FadeIn(hd))
        eu = MathTex(r"P_{cr} = \frac{\pi^2 E I}{(K L)^2}", font_size=44).move_to([-3.2, 1.8, 0])
        self.say("Background time! In 1744, Leonhard Euler worked out the load at which a straight elastic column "
                 "suddenly bows: pi squared E I over K L squared. E I is the bending stiffness. L is the length. And K is "
                 "the effective length factor, which depends on how the ends are held.")
        self.play(Write(eu))
        cases = VGroup()
        for i, (k, name) in enumerate([(1.0, "pinned-pinned\nK = 1"), (0.5, "fixed-fixed\nK = 0.5")]):
            xc = 1.6 + 3.0 * i
            yv = np.linspace(0.0, 2.6, 60)
            if k == 1.0:
                xs = 0.4 * np.sin(np.pi * yv / 2.6)
            else:
                xs = 0.4 * (1 - np.cos(2 * np.pi * yv / 2.6)) / 2
            col = VMobject(stroke_color=GREEN_C, stroke_width=6).set_points_smoothly([[xc + x, y, 0] for x, y in zip(xs, yv)])
            lab = Text(name, font_size=20, color=INK).next_to(col, DOWN, buff=0.25)
            cases.add(VGroup(col, lab))
        self.play(LaggedStart(*[FadeIn(c) for c in cases], lag_ratio=0.4))
        self.sync()
        eu2 = MathTex(r"f_{cr} = \frac{P_{cr}}{A} = \frac{\pi^2 E}{16}\left(\frac{\phi}{K L}\right)^2", r"\qquad \tfrac{I}{A} = \tfrac{\phi^2}{16}\ \text{for a round bar}",
                      font_size=34).move_to([0, -2.0, 0])
        self.say("Divide by the bar's area. For a round bar, I over A is diameter squared over 16. So the buckling stress "
                 "is pi squared E over 16, times diameter over effective length, squared. Two things make a bar safe: "
                 "a fat bar, and a short effective length.")
        self.play(Write(eu2))
        self.sync()
        self.say("Fixed ends halve the effective length, and halving the length makes the buckling load four times "
                 "bigger. Remember that factor of four. It's coming back.")
        self.play(Indicate(cases[1]))
        self.sync()
        self.clear_all()

        # ties as springs, Cc
        hd = self.headline("Ties are springs, not walls")
        self.play(FadeIn(hd))
        self.say("Now, real ties are not rigid walls. They are steel legs, and steel stretches. So each tie acts like a "
                 "spring holding the bar sideways. If the springs are stiff, the bar buckles neatly between two ties, "
                 "nearly fixed at each. If they are soft, the bar pushes the ties out and buckles over several "
                 "spacings at once. That's much worse.")
        def spring_bar(xc, soft):
            g = VGroup()
            yv = np.linspace(-2.4, 2.0, 120)
            tie_y2 = np.linspace(-2.2, 1.8, 5)
            if soft:
                xs = 0.6 * np.sin(np.pi * (yv + 2.4) / 4.4)
            else:
                xs = []
                for y in yv:
                    k = np.searchsorted(tie_y2, y)
                    if k <= 0 or k >= len(tie_y2):
                        xs.append(0)
                    else:
                        a, b = tie_y2[k - 1], tie_y2[k]
                        xs.append(0.22 * (1 - np.cos(2 * np.pi * (y - a) / (b - a))) / 2 * (1 if k % 2 else -1))
                xs = np.array(xs)
            g.add(VMobject(stroke_color=GREEN_C, stroke_width=6).set_points_smoothly([[xc + x, y, 0] for x, y in zip(xs, yv)]))
            for y in tie_y2:
                xb = xc + float(np.interp(y, yv, xs))
                zig = [[xb - 0.05 - 0.12 * j, y + (0.1 if j % 2 else -0.1), 0] for j in range(7)]
                g.add(VMobject(stroke_color=BLUE_C, stroke_width=3).set_points_as_corners([[xb, y, 0]] + zig))
            return g
        sb = spring_bar(-4.6, False)
        so = spring_bar(-1.1, True)
        l1 = Text("stiff ties:\nbuckles between ties", font_size=18, color=GREEN_C).next_to(sb, DOWN, buff=0.25)
        l2 = Text("soft ties:\nbuckles over several ties", font_size=18, color=RED_C).next_to(so, DOWN, buff=0.25)
        self.play(FadeIn(sb), FadeIn(l1))
        self.play(FadeIn(so), FadeIn(l2))
        self.sync()
        eqs = VGroup(
            MathTex(r"\gamma = \frac{E_{shT}\,A_T}{S_{h,\max}}", font_size=34),
            Text("tie leg as an axial spring (Eq 3.3)", font_size=19, color=MUTED),
            MathTex(r"\bar\gamma = \gamma\,\frac{S_v^3}{E_{rL}\,I_L}", font_size=34),
            Text("spring stiffness vs bar stiffness (Eq 3.4)", font_size=19, color=MUTED),
        ).arrange(DOWN, buff=0.18).move_to([3.9, 0.2, 0])
        self.say("The thesis measures this with a stiffness factor. Step one, equation three point three: gamma, the tie "
                 "stiffness. Each tie leg is a spring of stiffness E A over its length: the hardening modulus of the "
                 "tie steel, about three percent of E s, so 6000 megapascals, times the tie's area, over the maximum "
                 "leg spacing. For circular hoops the thesis uses the core diameter in the same role. Then equation "
                 "three point four compares it with the bar's own bending stiffness over one spacing: gamma times S v "
                 "cubed, over E r L times I L.")
        self.play(FadeIn(eqs[0]), FadeIn(eqs[1]))
        self.play(FadeIn(eqs[2]), FadeIn(eqs[3]))
        self.sync()
        self.clear_all()

        # Fig 3.2 stand-in
        hd = self.headline("Fig 3.2  The slenderness factor Cc")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([-2, 4, 1], [0, 4, 1], 6.5, 3.6, "log10 of the stiffness factor", "Cc", 18)
        VGroup(ax, labs).move_to([-2.4, -0.5, 0])
        gx = np.linspace(-2, 4, 200)
        cg = curve(ax, gx, [cc_factor(10 ** x) for x in gx], ACCENT, 4)
        note = Text("trend only: the chart's data are not in the text (adapted from Russo 1988)", font_size=17, color=MUTED).to_edge(DOWN, buff=0.45)
        self.say("Russo, in 1988, turned that factor into a slenderness multiplying factor, C c, read from a chart. "
                 "This is figure three point two. I've drawn its trend: when the ties are soft, C c is small, the bar "
                 "acts long. When the ties are stiff, C c climbs towards four.")
        self.play(Create(ax), FadeIn(labs), Create(cg), FadeIn(note))
        self.sync()
        e35 = MathTex(r"f_b = \pi^2 E_{rL}\left[\frac{1}{4}\,\frac{\sqrt{C_c}\,\phi_L}{S_v}\right]^2", font_size=38).move_to([3.7, 1.4, 0])
        t35 = Text("Eq 3.5", font_size=20, color=MUTED).next_to(e35, DOWN, buff=0.1)
        lam = MathTex(r"\lambda = \frac{1}{\sqrt{C_c}}\,\frac{S_v}{\phi_L}", font_size=36).move_to([3.7, -0.4, 0])
        self.say("Why four? Look at equation three point five, the buckling stress. It's Euler's formula from a moment "
                 "ago, with the spacing S v as the length, and C c sitting right where the effective length factor "
                 "was. C c equal to one is a pinned span between two ties. C c equal to four is a fixed span: there's "
                 "our factor of four! And one over root C c times S v over phi L is the modified slenderness, lambda.")
        self.play(Write(e35), FadeIn(t35))
        self.play(Write(lam))
        self.sync()
        self.clear_all()

        # inelastic: reduced modulus
        hd = self.headline("Inelastic buckling: which modulus?")
        self.play(FadeIn(hd))
        self.say("But here's the twist. Euler assumed elastic steel. A pier bar usually buckles after it has passed yield, "
                 "when the steel is already soft. So which E do we use? The thesis uses E r L, the reduced modulus. "
                 "Let me show you why it's in between.")
        cen = np.array([-3.5, -0.4, 0])
        circ = Circle(radius=1.7, color=INK).move_to(cen)
        na = ValueTracker(0.0)
        load = always_redraw(lambda: Intersection(circ, Rectangle(width=4, height=3.4).move_to(cen + UP * (1.7 + na.get_value()) + LEFT * 0)
                                                  .align_to(cen + UP * na.get_value(), DOWN), color=RED_C, fill_color=RED_C, fill_opacity=0.45, stroke_width=0))
        unl = always_redraw(lambda: Intersection(circ, Rectangle(width=4, height=3.4).align_to(cen + UP * na.get_value(), UP).set_x(cen[0]),
                                                 color=BLUE_C, fill_color=BLUE_C, fill_opacity=0.45, stroke_width=0))
        nal = always_redraw(lambda: DashedLine(cen + LEFT * 2.0 + UP * na.get_value(), cen + RIGHT * 2.0 + UP * na.get_value(), color=ACCENT))
        lt = Text("loading side: tangent modulus EtL (small)", font_size=20, color=RED_C).move_to([2.6, 1.2, 0])
        ut = Text("unloading side: elastic Es (large)", font_size=20, color=BLUE_C).move_to([2.4, 0.5, 0])
        self.play(Create(circ))
        self.add(load, unl, nal)
        self.play(FadeIn(lt), FadeIn(ut))
        self.say("Look at the bar's cross section at the moment it starts to bow. On one side, the bending adds "
                 "compression: that steel keeps loading, along the soft curve, with the small tangent modulus E t L. "
                 "On the other side, bending takes compression away: that steel unloads, elastically, with the full E s. "
                 "Because the unloading side is so much stiffer, the neutral axis shifts towards it, until the two "
                 "sides balance.")
        self.play(na.animate.set_value(-1.0), run_time=3)
        self.sync()
        rm = MathTex(r"E_{tL} \;<\; E_{rL} = \frac{E_{tL}\,I_{load} + E_s\,I_{unload}}{I_L} \;<\; E_s", font_size=34).move_to([2.6, -1.2, 0])
        self.say("The result is a mixture. E r L is a weighted blend of the two, so it sits between E t L and E s. "
                 "Equations three point six to three point six point three are this balance written out for a circle, "
                 "with an angle theta that locates the neutral axis. And the tangent modulus comes straight from "
                 "Ramberg Osgood, equation three point six point one.")
        self.play(Write(rm))
        et = MathTex(r"E_{tL} = \left[\frac{1}{E_s} + \frac{\alpha\,\varepsilon_p}{f_b}\left(\frac{f_b}{f_y}\right)^{\alpha}\right]^{-1}", font_size=32).move_to([2.6, -2.5, 0])
        self.play(Write(et))
        self.sync()
        self.clear_all()

        # seven steps
        hd = self.headline("The seven-step iteration")
        self.play(FadeIn(hd))
        st = VGroup(*[Text(t, font_size=23) for t in [
            "1  tie stiffness gamma from the tie layout (Eq 3.3)",
            "2  guess ErL = 200 GPa",
            "3  stiffness factor from ErL (Eq 3.4)",
            "4  read Cc from Fig 3.2, compute the slenderness",
            "5  buckling stress fb (Eq 3.5)",
            "6  new ErL from the tangent modulus at fb (Eq 3.6)",
            "7  repeat 3 to 6 until fb and ErL stop changing"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(LEFT * 0.5)
        self.say("Now we see the problem. f b depends on E r L. But E r L depends on f b, through the tangent modulus. "
                 "Chicken and egg! So the thesis iterates, in seven steps. Get the tie stiffness. Guess E r L equals "
                 "200 gigapascals. Compute the stiffness factor, read C c, get f b. From f b, get a new E r L. Repeat "
                 "until nothing changes.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in st], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        # Fig 3.4 visual iteration
        fb, Er, Cc, hist = buckling_stress()
        (Ers, fa), (eb, fbs) = fb_curves()
        hd = self.headline("Fig 3.4  The answer is where two curves cross")
        self.play(FadeIn(hd))
        lg10 = np.log10
        ax, labs = plot_axes([0, 2.4, 1], [300, 650, 50], 7.6, 4.4, "ErL (GPa, log scale)", "fb (MPa)", 18,
                             xticks=[(0, "1"), (1, "10"), (2, "100")])
        VGroup(ax, labs).move_to([-2.0, -0.6, 0])
        ca = curve(ax, lg10(Ers / 1000), fa, ACCENT, 4)
        cb = curve(ax, lg10(np.maximum(eb, 1.0) / 1000), fbs, BLUE_C, 4)
        lg = legend([("Eq 3.5: fb from ErL", ACCENT), ("Eq 3.6: ErL from fb", BLUE_C)], 19).move_to([4.6, 1.8, 0])
        ex = para("example bar: 25 mm, ties 12 mm every 125 mm, legs 200 mm apart, fy 500 MPa, fu/fy 1.25", size=18, color=MUTED, width=4.0).move_to([4.6, 0.6, 0])
        self.say("Figure three point four turns this into a picture, and it's a lovely one. Take an example bar: 25 "
                 "millimetres, held by 12 millimetre ties every 125 millimetres. The modulus runs along the bottom on a "
                 "log scale, from 1 to 200 gigapascals. The orange curve is equation three point five: for each E r L, "
                 "the buckling stress. The blue curve is equation three point six: for each f b, the reduced modulus. "
                 "The bar has to satisfy both at once. So the answer is where they cross.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(ca), FadeIn(lg[0]))
        self.play(Create(cb), FadeIn(lg[1]), FadeIn(ex))
        self.sync()
        hp = [ax.c2p(lg10(E / 1000), f) for E, f in hist]
        dots = VGroup(*[Dot(p, color=WHITE, radius=0.06) for p in hp])
        hops = VMobject(stroke_color=WHITE, stroke_width=2, stroke_opacity=0.7).set_points_as_corners(hp)
        self.say("Watch the iteration hop towards it. Start at 200 gigapascals. At first the buckling stress comes out "
                 "higher than the ultimate strength, which is impossible, so it's capped there. Then the modulus drops, "
                 "and drops, until the hops close in on the crossing.")
        self.play(Create(hops), LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.5), run_time=5)
        star = Star(n=5, outer_radius=0.18, color=GREEN_C, fill_opacity=1).move_to(ax.c2p(lg10(Er / 1000), fb))
        res = MathTex(rf"f_b \approx {fb:.0f}\ \text{{MPa}}", rf"E_{{rL}} \approx {Er/1000:.1f}\ \text{{GPa}}", font_size=32, color=GREEN_C).arrange(DOWN, buff=0.15).move_to([4.6, -0.9, 0])
        self.play(FadeIn(star, scale=2), Write(res))
        self.say(f"It settles at a buckling stress of about {fb:.0f} megapascals, with a reduced modulus of about "
                 f"{Er/1000:.0f} gigapascals. Notice something surprising? The buckling stress is higher than the yield "
                 "stress of 500!")
        self.sync()
        self.why("How can a bar buckle above its yield stress?",
                 ["HYSD steel keeps hardening after yield, so its tangent modulus is not zero",
                  "with a non-zero stiffness the bar can still resist bowing beyond fy",
                  "steel with a flat yield plateau has zero tangent stiffness there: it buckles the moment it yields"],
                 q_say="So how on earth can a bar buckle above its yield stress?",
                 a_say="Because H Y S D steel keeps hardening after yield. Its tangent modulus is small, but not zero. "
                       "With some stiffness left, the bar can still resist bowing beyond f y. Steel with a flat yield "
                       "plateau is different: on the plateau its tangent stiffness is zero, so it buckles the moment it "
                       "yields. That difference is going to matter in a minute.")
        self.clear_all()

        # Fig 3.3
        hd = self.headline("Fig 3.3  Buckling stress against slenderness (fy = 500 MPa)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 40, 5], [0, 700, 100], 8.0, 4.4, "slenderness (1/√Cc)(Sv/φL)", "fb (MPa)", 18)
        VGroup(ax, labs).move_to([-1.4, -0.6, 0])
        lams = np.concatenate([np.linspace(1.5, 20, 30), np.linspace(21, 40, 12)])
        cols = {1.10: BLUE_C, 1.25: ACCENT, 1.50: RED_C}
        cs = VGroup(*[curve(ax, lams, fb_vs_slenderness(lams, 500, r), c, 4) for r, c in cols.items()])
        lg = legend([("fu/fy = 1.10", BLUE_C), ("fu/fy = 1.25", ACCENT), ("fu/fy = 1.50", RED_C)], 19).move_to([4.7, 1.5, 0])
        el = Text("elastic buckling", font_size=20, color=MUTED).move_to(ax.c2p(30, 330))
        il = Text("inelastic buckling", font_size=20, color=MUTED).move_to(ax.c2p(8, 150))
        self.say("Figure three point three shows the whole family. Slenderness along the bottom, buckling stress up the "
                 "side, for three strength ratios. On the right, slender bars buckle elastically, and all three curves "
                 "are the same Euler curve, because elastic buckling doesn't care how strong the steel is. On the left, "
                 "stocky bars buckle inelastically, above yield, and now the strength ratio matters: more hardening, "
                 "higher buckling stress.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.3), FadeIn(lg), run_time=3)
        self.play(FadeIn(el), FadeIn(il))
        self.sync()
        e315 = MathTex(r"\varepsilon_b = \frac{f_b}{E_s} + \varepsilon_p\left(\frac{f_b}{f_y}\right)^{\alpha}", font_size=34).move_to([4.6, -0.6, 0])
        t315 = Text("buckling strain (Eq 3.15)", font_size=19, color=MUTED).next_to(e315, DOWN, buff=0.12)
        self.say("And once f b is known, the buckling strain falls straight out of Ramberg Osgood. That's equation three "
                 "point fifteen, and exactly why we wanted strain as a function of stress. Told you it would pay off!")
        self.play(Write(e315), FadeIn(t315))
        self.sync()
        self.clear_all()


# =============================================================================
class C3S03_PostBuckling(LectureScene):
    def construct(self):
        self.section_title("3.1.1.2", "After buckling", "the Dhakal-Maekawa model, with one important change")
        self.clear_all()
        hd = self.headline("What happens after the bar bows?")
        self.play(FadeIn(hd))
        self.say("So the bar has buckled. Does it suddenly carry nothing? No. It bows more and more, and its average "
                 "compressive stress slowly falls. The thesis describes that descent with the Dhakal Maekawa model, from "
                 "2002.")
        self.sync()
        orig = para("Original model: built for bars with a yield plateau, so buckling stress = fy", size=24, width=11).move_to([0, 1.4, 0])
        chg = para("Thesis change: start the descent at the Papia-Russo-Zingone buckling stress fb, which can be above fy", size=24, width=11, color=ACCENT).move_to([0, 0.2, 0])
        self.say("But there's a catch. Dhakal and Maekawa built and tested their model with steel that has a yield "
                 "plateau. For that steel, as we just saw, buckling happens right at yield. So their model takes the "
                 "buckling stress equal to f y. For H Y S D bars that's wrong, because they buckle inelastically above "
                 "yield. So the thesis makes one change: the descent starts at the buckling stress from the seven step "
                 "iteration. The rest of the model stays as it was.")
        self.play(FadeIn(orig))
        self.play(FadeIn(chg))
        self.sync()
        self.clear_all()

        hd = self.headline("Eq 3.7  Three branches")
        self.play(FadeIn(hd))
        e37 = MathTex(r"f_{sc} = \begin{cases} f_{st}\left[1 - \left(1 - \dfrac{f_{sc}^*}{f_{st}^*}\right)\dfrac{\varepsilon_{sc} - \varepsilon_b}{\varepsilon_{sc}^* - \varepsilon_b}\right] & \varepsilon_b < \varepsilon_{sc} \le \varepsilon_{sc}^* \\[6pt]"
                      r" f_{sc}^* - 0.02\,E_s\,(\varepsilon_{sc} - \varepsilon_{sc}^*) & \varepsilon_{sc}^* < \varepsilon_{sc} \le \varepsilon_{sc20} \\[6pt]"
                      r" 0.2\,f_y & \varepsilon_{sc} > \varepsilon_{sc20} \end{cases}", font_size=32).move_to([0, 1.0, 0])
        self.say("Equation three point seven has three branches. First, from the buckling strain to a strain epsilon star, "
                 "the stress drops away from the tension curve, f s t, linearly in strain, until it reaches f star. "
                 "Second, beyond epsilon star, it falls along a straight line with slope two percent of E s. And third, "
                 "it never drops below 20 percent of f y: a buckled bar still props up a little.")
        self.play(Write(e37), run_time=3)
        self.sync()
        e371 = MathTex(r"\frac{\varepsilon_{sc}^*}{\varepsilon_y} = 55 - 2.3\sqrt{\frac{f_y}{100}}\,\frac{S_v}{\phi_L}", r"\qquad 7 \le \frac{\varepsilon_{sc}^*}{\varepsilon_y} \le \frac{\varepsilon_u}{\varepsilon_y}", font_size=30).move_to([0, -1.5, 0])
        e372 = MathTex(r"\frac{f_{sc}^*}{f_{st}^*} = 1.1 - 0.016\sqrt{\frac{f_y}{100}}\,\frac{S_v}{\phi_L}", font_size=30).move_to([0, -2.6, 0])
        self.say("Where is the corner point? Equations three point seven point one and three point seven point two. "
                 "Both shrink as the bar gets more slender, S v over phi L, and as the steel gets stronger. A slender "
                 "bar reaches its corner at a smaller strain, and at a lower stress. Makes sense: slender bars give up "
                 "sooner. The strain ratio is kept between 7 and the ultimate strain ratio.")
        self.play(Write(e371))
        self.play(Write(e372))
        self.sync()
        self.clear_all()

        # Fig 3.5 computed
        Sv, phi = 160.0, 20.0
        fb, Er, Cc, _ = buckling_stress(phi_L=phi, phi_T=10.0, Sv=Sv, Sh_max=220.0)
        eb = float(ro_strain(fb))
        e = np.linspace(0, 0.09, 400)
        fc, estar, fstar = dhakal_maekawa(e, fb, eb, 500, 1.25, Sv, phi)
        ft = ro_stress(e, 500, 1.25)
        hd = self.headline("Fig 3.5  Salient points of the post-buckling curve (fy = 500 MPa)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 0.09, 0.01], [0, 700, 100], 8.6, 4.6, "strain", "stress (MPa)", 18)
        VGroup(ax, labs).move_to([-1.2, -0.6, 0])
        c_t = curve(ax, e, ft, BLUE_C, 4)
        c_c = curve(ax, e, fc, RED_C, 4)
        lg = legend([("tension", BLUE_C), ("compression", RED_C)], 20).move_to([5.0, 1.8, 0])
        self.say(f"Here it is, calculated for a 500 megapascal bar, 20 millimetres thick, with ties every 160. Blue is "
                 f"tension. Red is compression. They agree until the buckling point, at about {fb:.0f} megapascals.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(c_t), Create(c_c), FadeIn(lg), run_time=3)
        self.sync()
        pts = [((eb, fb), "(εb, fb)", ACCENT, UR),
               ((estar, float(ro_stress(estar))), "(εsc*, fst*)", BLUE_C, UP),
               ((estar, fstar), "(εsc*, fsc*)", RED_C, DOWN)]
        mk = VGroup()
        for (x, y), lab, col, d in pts:
            mk.add(VGroup(Dot(ax.c2p(x, y), color=col), Text(lab, font_size=19, color=col).add_background_rectangle(color=BG, opacity=0.85, buff=0.04).next_to(ax.c2p(x, y), d, buff=0.15)))
        fl = DashedLine(ax.c2p(0, 100), ax.c2p(0.09, 100), color=MUTED)
        flt = Text("0.2 fy", font_size=18, color=MUTED).next_to(fl, UP, buff=0.05).align_to(fl, RIGHT)
        self.say("And the salient points: the buckling point, the corner point epsilon star on the tension curve, the "
                 "matching point on the compression curve, and the floor at 0.2 f y.")
        self.play(LaggedStart(*[FadeIn(m) for m in mk], lag_ratio=0.5), Create(fl), FadeIn(flt))
        self.sync()
        self.why("Why does a buckled bar carry less than a straight one at the same strain?",
                 ["the bowed bar bends, so bending stresses add to the axial stress",
                  "its outer fibres yield early, the inner ones unload",
                  "the average stress over the section falls, even though the average strain keeps growing"],
                 q_say="Why does the buckled bar carry less than a straight bar at the same strain?",
                 a_say="Because once it bows, it's bending. Bending piles extra stress onto the inside of the curve and "
                       "takes it off the outside. The inner fibres yield early and the outer ones unload. So the average "
                       "stress over the section falls, even while the average strain keeps growing.")
        self.clear_all()
        self.check("An HYSD bar can buckle above its yield stress. A bar with a flat yield plateau cannot. Why?",
                   ["HYSD steel keeps hardening after yield, so its tangent stiffness stays above zero.",
                    "On a flat plateau the tangent stiffness is zero, so that bar buckles as soon as it yields."],
                   q_say="Check your understanding. Why can a high-strength deformed bar buckle above its yield stress, "
                         "when a bar with a flat yield plateau can't?",
                   a_say="Because the H Y S D bar keeps hardening after yield, so it still has some stiffness left to "
                         "resist bowing. On a flat plateau the stiffness is zero, so that bar buckles the moment it yields.")
        self.recap(["Six damage states, all read from strains",
                    "Bars in tension: Ramberg-Osgood, alpha = 19.38 for fu/fy = 1.25",
                    "Buckling stress fb: iterate Eqs 3.3 to 3.6 (ties as springs, reduced modulus)",
                    "HYSD bars can buckle above fy",
                    "After buckling: Dhakal-Maekawa, starting at fb instead of fy"],
                   "Quick recap of the steel. All six damage states are read from strains. Bars in tension follow "
                   "Ramberg Osgood, with alpha 19.38 for a strength ratio of 1.25. The buckling stress comes from a "
                   "seven step iteration, treating ties as springs and using the reduced modulus. H Y S D bars can "
                   "buckle above yield. And after buckling, Dhakal Maekawa takes over, starting from the real buckling "
                   "stress. Next up: concrete!")
