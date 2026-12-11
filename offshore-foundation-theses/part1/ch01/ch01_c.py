"""Part I, Chapter 1 (scenes 11-17): the three existing approaches (macro-element, Winkler, 3DFE with
a finite element primer), the oxCaisson family and Table 1.1, limitations, outline and notation,
summary and check-your-understanding questions."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 1 — The big picture"


class C1Base(Lecture):
    PART = PART
    CHAPTER = CHAP


# =====================================================================================
class S11_MacroElement(C1Base):
    SECTION = "1.2 Existing approach 1: the macro-element model"

    def construct(self):
        self.hook('Can you describe a whole foundation and all the soil around it with just a handful of numbers?',
                  ["Here's a tempting idea.",
                   'Could you describe a whole foundation, and all the soil around it, with just a handful of '
                   'numbers?',
                   "It works brilliantly. Until it doesn't. Let's find out where it breaks."])
        self.section("Section 11", "Existing approach 1: the macro-element model",
                     "the whole foundation as one point in load space")
        self.objectives([
            "Explain what a macro-element model is.",
            "Name its three ingredients: the yield surface, the flow rule and the elastic stiffness.",
            "Explain why macro-elements can overfit, and why that matters.",
        ])
        self.definition("Yield surface",
                        "A surface in load space. Load combinations inside it give an elastic response; load "
                        "combinations on it cause plastic, permanent movement.")
        self.definition("Flow rule",
                        "The rule that gives the direction of the plastic displacement once the loads reach the "
                        "yield surface.")
        self.tag("thesis")
        sb = sea_and_seabed(show_sea=False, seabed=-0.2, bottom=-2.6)
        c = caisson_section(D=2.4, L=1.4, t=0.06, lid=0.12, top_y=-0.08, plug=False).shift(LEFT * 4.0)
        self.play(FadeIn(sb), FadeIn(c))
        V = Arrow(c[0].get_top() + UP * 1.6, c[0].get_top(), buff=0, color=GOLD, stroke_width=6)
        H = Arrow(c[0].get_top() + LEFT * 1.6 + UP * 0.1, c[0].get_top() + UP * 0.1 + LEFT * 0.05, buff=0, color=RED, stroke_width=6)
        M_ = curly_arrow(c[0].get_top() + UP * 0.55 + RIGHT * 0.7, radius=0.35, color=ACCENT)
        lab = VGroup(Tex_("V", size=34, color=GOLD).next_to(V.get_start(), RIGHT, buff=0.1),
                     Tex_("H", size=34, color=RED).next_to(H.get_start(), UP, buff=0.1),
                     Tex_("M", size=34, color=ACCENT).next_to(M_, RIGHT, buff=0.1))
        self.say("First up: the macro-element model, also called the force resultant model. It's hugely popular "
                 'for shallow foundations, suction caissons included. It describes the whole foundation using only '
                 'its resultant global forces and moments, and the matching global displacements and rotations.', GrowArrow(V), GrowArrow(H), Create(M_), FadeIn(lab))
        blackbox = RoundedRectangle(width=2.6, height=1.5, corner_radius=0.1, fill_color=BG, fill_opacity=0.95, color=MUTED).move_to(c).shift(DOWN * 0.6)
        bbl = T("no soil detail", size=20, color=MUTED).move_to(blackbox)
        self.say("It doesn't even try to model what's happening in the soil, element by element. The soil is a "
                 'black box. Only its total effect on the foundation gets described.', FadeIn(blackbox), FadeIn(bbl))
        parts = bullets(["a **yield surface** (failure envelope), usually with a **hardening law**",
                         "a **flow rule** for the plastic (permanent) displacements",
                         "a **linear elastic stiffness matrix** for the response inside the surface"],
                        width_chars=40, size=24).move_to([3.0, 1.2, 0])
        pt = T("Three key parts", size=26, color=ACCENT, weight=BOLD).next_to(parts, UP, buff=0.3).align_to(parts, LEFT)
        self.say('It has three key parts. One: a yield surface, also called a failure envelope, that sets the '
                 'largest allowable load combinations. A hardening law usually controls how it grows or shrinks.', FadeIn(pt), FadeIn(parts[0]))
        self.say('Two: a flow rule, which sets the plastic, meaning permanent, displacements during yielding.', FadeIn(parts[1]))
        self.say('Three: a linear elastic stiffness matrix, which sets the elastic response inside the yield '
                 'surface.', FadeIn(parts[2]))
        self.clear_stage()

        # ---------------- load space picture
        self.header("1.2 The macro-element in load space")
        self.tag("background")
        ax = Axes(x_range=[0, 1.1, 0.5], y_range=[-0.35, 0.35, 0.1], x_length=7.5, y_length=5.0,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-2.0, -0.1, 0])
        xl = Tex_(r"V/V_0", size=30, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = Tex_(r"H/V_0", size=30, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        h0 = 0.12
        def surf(v0, beta=1.0):
            ts = np.linspace(0, 1, 120)
            pts = [ax.c2p(v0 * t, 4 * h0 * v0 * t * (1 - t)) for t in ts] + [ax.c2p(v0 * t, -4 * h0 * v0 * t * (1 - t)) for t in ts[::-1]]
            return VMobject(color=GOLD, stroke_width=4).set_points_smoothly(pts)
        y_tr = ValueTracker(0.75)
        ys = always_redraw(lambda: surf(y_tr.get_value()))
        self.say("Picture the foundation's loads as a single point in a load space. The axes are the vertical "
                 'force, the horizontal force, the moment, and so on. Here we draw just two of them, vertical and '
                 'horizontal, divided by the vertical capacity, V nought.')
        self.add(ys)
        ysl = T("yield surface", size=22, color=GOLD).move_to(ax.c2p(0.4, -0.2))
        self.say('The yield surface is a closed surface around the origin, a bit like a rugby ball. In two '
                 "dimensions, it's a parabola-shaped lens like this one, a very common shape in the literature.", Create(ys), FadeIn(ysl))
        dot = Dot(ax.c2p(0.3, 0.0), color=ACCENT, radius=0.1)
        self.add(dot)
        self.say('Inside the surface, the foundation behaves like an elastic spring, set by the stiffness matrix. '
                 'Wiggle the load point around inside, and everything bounces back.', dot.animate.move_to(ax.c2p(0.35, 0.05)), run_time=2)
        self.play(dot.animate.move_to(ax.c2p(0.375, 4 * h0 * 0.75 * 0.5 * 0.5)), run_time=2)
        nrm = Arrow(dot.get_center(), dot.get_center() + UP * 0.9 + RIGHT * 0.0, buff=0, color=RED, stroke_width=5)
        nl = para("flow rule: direction of permanent movement", width_chars=18, size=18, color=RED).next_to(nrm, RIGHT, buff=0.1)
        self.say('On the surface, the foundation yields, and the flow rule says which way it moves permanently. '
                 "Usually the plastic displacement points outward, normal to a surface. Here, it's straight up at "
                 'the top of the lens.', GrowArrow(nrm), FadeIn(nl))
        self.say('And as the foundation gets pushed further down, the soil under it is compressed and gets '
                 'stronger. A hardening law lets the yield surface grow, here as V nought increases. Watch it puff '
                 'up!', y_tr.animate.set_value(0.95), run_time=3)
        self.why("Why would the yield surface close at both ends of the V axis?",
                 ["At **V = 0**, a foundation resting on soil (ignoring suction) has **nothing** pressing it down, so it can "
                  "resist **no** horizontal load by friction.",
                  "At **V = V₀**, the soil under it is already **fully used up** carrying vertical load, so any horizontal load "
                  "makes it fail.",
                  "In between, there is spare capacity, so H can be carried. The biggest H is somewhere in the middle.",
                  "So H_max rises from zero, peaks, and falls back to zero: a **lens**. (A suction caisson can also take some "
                  "tension, which shifts the left end; Chapters 7 to 9 treat this properly.)"])
        self.clear_stage()

        # ---------------- strengths and weaknesses
        self.header("1.2 Macro-element: strengths and weaknesses")
        self.tag("thesis")
        s = VGroup(T("Strengths", size=28, color=GREEN, weight=BOLD),
                   bullets(["**simplicity**: few inputs and outputs",
                            "**computational efficiency**: low-dimensional input space",
                            "**easy to couple** with structural analysis programs"], width_chars=34, size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        s.move_to([-3.6, 1.6, 0])
        self.say('Its strengths? Simplicity, because it has few inputs and outputs. Computational efficiency, '
                 'because its input space has only a few dimensions. And it plugs easily into structural analysis '
                 'programs.', FadeIn(s))
        hist = para("Developed for surface foundations and spudcans, for clay (Martin 1994; Martin & Houlsby 2001) and sand "
                    "(Byrne 2000; Houlsby & Cassidy 2002; Cassidy et al. 2002, 2004; Bienen et al. 2006). For suction "
                    "caissons: clay (Cassidy et al. 2006) and sand (Foglia et al. 2015).", width_chars=42, size=18, color=MUTED)
        hist.move_to([-3.6, -1.6, 0])
        self.say('Elasto-plastic macro-element models exist for several kinds of shallow foundation, like surface '
                 'foundations and spudcans, in clay and in sand. For suction caissons, there are models for clay '
                 'by Cassidy and others in 2006, and for sand by Foglia and others in 2015.', FadeIn(hist))
        w = VGroup(T("Weaknesses", size=28, color=RED, weight=BOLD),
                   bullets(["tends to be **overfitted** to idealised calibration soil profiles",
                            "e.g. **Doherty et al. (2005)**: calibrated for stiffness varying smoothly with depth, poor in "
                            "**multi-layered** soil (Suryasentana et al. 2017)",
                            "parameters **mix soil and foundation** properties: rigid-calibrated is not accurate for a "
                            "**flexible** foundation"], width_chars=36, size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        w.move_to([3.4, 0.4, 0])
        self.say('Sounds like the perfect model, right? Not quite. It has some key weaknesses. It tends to be '
                 'overfitted to its calibration data, and that data usually comes from highly idealised soil '
                 'profiles that may look nothing like real seabeds.', FadeIn(w[0]), FadeIn(w[1][0]))
        self.say('For example, the model by Doherty and others from 2005, calibrated for soil whose stiffness '
                 'changes smoothly with depth, does poorly in multi-layered soil. Suryasentana and others showed '
                 'that in 2017.', FadeIn(w[1][1]))
        self.say('And its parameters mix soil and foundation properties together, because they describe the '
                 "combined deformation of both. So a model calibrated for a rigid foundation isn't accurate for a "
                 'flexible one.', FadeIn(w[1][2]))
        self.clear_stage()

        # ---------------- overfitting demo
        self.header("Background: what overfitting looks like")
        self.tag("background")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 8, 2], x_length=6.8, y_length=4.4,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-2.6, 0.0, 0])
        xl = T("input (e.g. soil profile type)", size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("output", size=18, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        truth = lambda x: 2 + 0.5 * x + 0.8 * np.sin(0.9 * x)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        xs = np.array([0.6, 1.3, 2.0, 2.6, 3.3, 4.0])
        pts = VGroup(*[Dot(ax.c2p(x, truth(x)), color=ACCENT, radius=0.08) for x in xs])
        cal = Rectangle(width=ax.c2p(4.3, 0)[0] - ax.c2p(0.3, 0)[0], height=4.4, fill_color=ACCENT, fill_opacity=0.08, stroke_width=0)
        cal.move_to([(ax.c2p(4.3, 0)[0] + ax.c2p(0.3, 0)[0]) / 2, ax.c2p(0, 4)[1], 0])
        cl = T("calibration data", size=18, color=ACCENT).next_to(cal, UP, buff=0.05)
        self.say("Here's overfitting in a picture. The blue points are calibration cases, all from one family of "
                 'inputs. Say, soil whose stiffness rises smoothly with depth.', FadeIn(cal), FadeIn(cl), LaggedStart(*[GrowFromCenter(p) for p in pts]))
        coef = np.polyfit(xs, [truth(x) for x in xs], 5)
        fit = ax.plot(lambda x: float(np.clip(np.polyval(coef, x), 0, 8)), x_range=[0, 7.2], color=RED, stroke_width=4)
        tr = ax.plot(truth, x_range=[0, 10], color=GREEN, stroke_width=3)
        self.say('A flexible model, in red, can pass through every single calibration point. Inside the blue band '
                 'it looks perfect. Gold star!', Create(fit))
        self.say('But the true behaviour, in green, carries on differently. Outside the calibration family, say in '
                 'layered soil, the red model goes badly wrong. It memorised the answers for the cases it was '
                 'shown. It never learned the mechanics. Like cramming for an exam!', Create(tr))
        self.tag("interpretation")
        bx = self.box("reason", "A macro-element squeezes a whole 3D soil body into a handful of global numbers. Fitted to one "
                      "family of profiles, those numbers quietly absorb features of that family. A layered profile "
                      "redistributes the soil reactions along the skirt differently, and a few global numbers cannot "
                      "'know' about that.", width_chars=34, size=20)
        bx.move_to([4.5, 0.1, 0])
        self.say('But why does this hit macro-elements in particular? A macro-element squeezes a whole '
                 'three-dimensional soil body into a handful of global parameters. A layered profile shares out '
                 "the soil reactions along the skirt differently, and a few global numbers simply can't know about "
                 'that.', FadeIn(bx))
        self.clear_stage()
        self.check("A macro-element was calibrated for one caisson in one clay. Can you safely reuse it for a caisson "
                   "twice as wide in a different clay?",
                   options=["Yes", "No"], correct=1,
                   explanation=["Its parameters mix the soil's properties with the foundation's, because they were "
                                "fitted to that one foundation's global response.",
                                "Change either one, and you need a new calibration. That's the weakness oxCaisson "
                                "tries to fix."])
        self.matters('Real seabeds are often layered: sand over clay, soft over stiff. A model calibrated on smooth, '
                     "idealised soil can give a confident but wrong answer at a real site. That's exactly the risk a "
                     'designer wants to avoid.')
        self.recap(['A macro-element describes the foundation only by global loads and displacements.',
                    'Its three parts: yield surface, flow rule and elastic stiffness.',
                    'It tends to overfit, and mixes soil and foundation properties together.'],
                   next_up='Next: what if, instead of one black box, we used a whole row of springs?')


# =====================================================================================
class S12_Winkler(C1Base):
    SECTION = "1.2 Existing approach 2: the Winkler (spring) model"

    def construct(self):
        self.hook('Is soil more like jelly, or more like a bed of springs?',
                  ['Quick one.',
                   'Is soil more like a bowl of jelly, or more like a bed of separate springs?',
                   "The honest answer is jelly. But pretending it's springs turns out to be incredibly useful."])
        self.section("Section 12", "Existing approach 2: the Winkler (spring) model",
                     "a bed of springs instead of a block of jelly")
        self.objectives([
            "State the Winkler hypothesis.",
            "Derive the beam-on-springs equation from equilibrium.",
            "Explain why no Winkler model existed for suction caissons before this thesis.",
        ])
        self.definition("Winkler hypothesis",
                        "The soil reaction at a point depends only on the displacement at that same point. The soil "
                        "becomes a bed of independent springs.", formula=r"p(x) = k\,y(x)")
        self.tag("thesis")
        sb = sea_and_seabed(show_sea=False, seabed=1.6, bottom=-3.0)
        pile = Rectangle(width=0.35, height=5.0, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_to([-3.0, 0.4, 0])
        self.play(FadeIn(sb), FadeIn(pile))
        springs = VGroup()
        ys = np.linspace(1.2, -2.4, 8)
        for y in ys:
            springs.add(spring([-2.82, y, 0], [-1.3, y, 0], coils=5, width=0.1))
            springs.add(spring([-3.18, y, 0], [-4.7, y, 0], coils=5, width=0.1))
        self.say("Next, the Winkler model. It's widely used for deep foundations like piles. It swaps the soil "
                 'continuum for a row of independent springs spread along the foundation, each one giving the '
                 'local soil reaction.',
                 LaggedStart(*[Create(s) for s in springs], lag_ratio=0.05), run_time=3)
        hyp = VGroup(T("Winkler hypothesis", size=26, color=ACCENT, weight=BOLD),
                     para("each local soil reaction depends **only** on the **local** displacement", width_chars=30, size=24)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        hyp.move_to([3.6, 2.4, 0])
        self.say('By the Winkler hypothesis, each local reaction depends only on the local displacement. At that '
                 'point, and nowhere else.', FadeIn(hyp))
        py = VGroup(T("p-y method", size=24, color=GOLD, weight=BOLD),
                    para("piles loaded **sideways**: p = lateral soil reaction per unit length, y = lateral displacement", width_chars=32, size=20),
                    T("t-z method", size=24, color=GOLD, weight=BOLD),
                    para("piles loaded **along their axis**: t = shaft friction, z = axial displacement", width_chars=32, size=20),
                    para("Kraft et al. 1981; Murchison & O'Neill 1983; API 2002; DNV 2013", width_chars=34, size=16, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        if py.height > 3.4:
            py.scale_to_fit_height(3.4)
        py.next_to(hyp, DOWN, buff=0.3).align_to(hyp, LEFT)
        self.say('The p-y method, for piles loaded sideways, and the t-z method, for piles loaded along their '
                 'axis, are both Winkler models, used in industry codes like API and DNV. In p-y curves, p is the '
                 'lateral soil reaction per unit pile length, and y is the lateral displacement. In t-z curves, t '
                 'is the shaft friction, and z is the axial displacement.', FadeIn(py))
        self.say('In most existing Winkler models the spring law is non-linear, and looks just like thesis Figure '
                 '1.5: a straight part, then a curved part, then an ultimate limit. The big attractions are '
                 'simplicity and computational efficiency.')
        self.clear_stage()

        # ---------------- springs vs jelly
        self.header("1.2 A bed of springs versus a block of jelly")
        self.tag("background")
        base_l = Line([-6.2, -2.0, 0], [-1.2, -2.0, 0], color=MUTED)
        n = 11
        xs = np.linspace(-5.9, -1.5, n)
        dip = ValueTracker(0)
        def spr_bed():
            g = VGroup()
            for k, x in enumerate(xs):
                top = 0.6 - (dip.get_value() if k == n // 2 else 0)
                g.add(spring([x, -2.0, 0], [x, top, 0], coils=4, width=0.1))
                g.add(Line([x - 0.18, top, 0], [x + 0.18, top, 0], color=INK, stroke_width=3))
            return g
        bed = always_redraw(spr_bed)
        def jelly():
            xs2 = np.linspace(1.2, 6.2, 80)
            top = [0.6 - dip.get_value() * np.exp(-((x - 3.7) / 0.9) ** 2) for x in xs2]
            pts = [[1.2, -2.0, 0]] + [[x, t, 0] for x, t in zip(xs2, top)] + [[6.2, -2.0, 0]]
            return Polygon(*pts, fill_color=GREEN, fill_opacity=0.45, stroke_color=GREEN, stroke_width=2)
        jel = always_redraw(jelly)
        t1 = T("Winkler: independent springs", size=22, color=GOLD).move_to([-3.7, 1.6, 0])
        t2 = T("continuum: soil like jelly", size=22, color=GREEN).move_to([3.7, 1.6, 0])
        self.add(base_l, bed, jel)
        self.play(FadeIn(t1), FadeIn(t2))
        f1 = Arrow([xs[n // 2], 1.4, 0], [xs[n // 2], 0.7, 0], buff=0, color=RED)
        f2 = Arrow([3.7, 1.4, 0], [3.7, 0.7, 0], buff=0, color=RED)
        self.say("Here's the picture to keep in your head. Press a finger into jelly, and the surface dips all "
                 'around your finger too, because jelly is continuous. Now press one spring in a bed of separate '
                 'springs. Only that one spring moves.',
                 GrowArrow(f1), GrowArrow(f2))
        self.play(dip.animate.set_value(0.8), f1.animate.shift(DOWN * 0.8), f2.animate.shift(DOWN * 0.8), run_time=2)
        self.say('Real soil is like the jelly. The Winkler model treats it like the springs. The maths gets '
                 "wonderfully simple, and careful calibration of the springs, against 3DFE in oxCaisson's case, "
                 'keeps the error small.')
        self.play(dip.animate.set_value(0), f1.animate.shift(UP * 0.8), f2.animate.shift(UP * 0.8), run_time=1)
        self.why("If real soil is like jelly, how can independent springs ever give the right answer?",
                 ["For one **particular** deformed shape, the continuum produces one **particular** set of reactions.",
                  "You can always choose spring stiffnesses that reproduce **those** reactions for **that** shape.",
                  "The trick is to calibrate against the shapes that actually occur. A caisson is nearly **rigid**, so its "
                  "skirt moves in a few simple patterns: shift, rotate, twist.",
                  "Calibrate the springs to 3DFE for those patterns and the error stays small. That is exactly oxCaisson's "
                  "strategy (Chapters 3 and 4)."])
        self.clear_stage()

        # ---------------- beam on elastic foundation
        self.header("Background: the beam on an elastic (Winkler) foundation")
        self.tag("derivation")
        eqs = VGroup(Tex_(r"p(x) = k\,y(x)", size=40),
                     Tex_(r"EI\,\frac{d^4 y}{dx^4} = -\,k\,y", size=40),
                     Tex_(r"EI\,\frac{d^4 y}{dx^4} + k\,y = 0", size=46, color=GOLD),
                     Tex_(r"y = e^{-\beta x}\,(A\cos\beta x + B\sin\beta x),\quad \beta = \sqrt[4]{\frac{k}{4EI}}", size=36)).arrange(DOWN, buff=0.35).move_to([-2.4, 0.2, 0])
        self.say('Want to see just how simple the maths gets? Take the classic example: a long beam, or a pile, on '
                 'Winkler springs. The Winkler hypothesis says the soil reaction per unit length, p, is the spring '
                 'stiffness k times the local deflection y.', Write(eqs[0]))
        self.say('Beam theory says E I times the fourth derivative of y equals the load per unit length on the '
                 'beam. And the soil pushes back with minus k y.', Write(eqs[1]))
        self.say('So E I y four-dash plus k y equals zero. Just one ordinary differential equation! Its decaying '
                 'solution is an exponential times a cosine and a sine, with beta the fourth root of k over four E '
                 'I.', Write(eqs[2]), Write(eqs[3]))
        ax = Axes(x_range=[0, 6, 1], y_range=[-0.3, 1.0, 0.5], x_length=4.6, y_length=2.8,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([4.3, 0.0, 0])
        c = ax.plot(lambda x: np.exp(-x) * np.cos(x), x_range=[0, 6], color=GOLD, stroke_width=4)
        cl = para("deflection dies away within a few multiples of 1/β", width_chars=22, size=18, color=MUTED).next_to(ax, DOWN, buff=0.2)
        self.say('The deflection dies away with distance, over a characteristic length of one over beta. Compare '
                 'that with solving a three-dimensional continuum: one equation instead of hundreds of thousands. '
                 "That's the magic.", Create(ax), Create(c), FadeIn(cl))
        self.clear_stage()

        # ---------------- strengths and the gap
        self.header("1.2 Winkler: strengths, and the gap in the literature")
        self.tag("thesis")
        st = bullets(["**more general** than the macro-element: springs can be calibrated to be roughly **decoupled** from "
                      "the foundation's own properties",
                      "a **flexible** foundation: just use deformable structural elements with the **same** springs",
                      "**local optimisation**, e.g. varying wall thickness down a monopile (Kallehave et al. 2015)",
                      "applies directly to **any soil profile**; but it ignores spring interaction, so it can drift from the "
                      "true continuum"], width_chars=70, size=24).move_to(UP * 0.4)
        narr = ["The Winkler model is more general than the macro-element model, so it can be used in many more situations. "
                "Its springs can be calibrated so that they are approximately independent of the foundation's own properties.",
                "A flexible foundation can be modelled well, simply by using deformable structural elements for the "
                "foundation while keeping the same springs. A macro-element calibrated on a rigid foundation cannot do this.",
                "Because the springs are local, the model allows local optimisation, such as varying the wall thickness down "
                "a monopile, as Kallehave and others did in 2015.",
                "And it applies directly to any soil profile. Its price: because it ignores the interaction between springs, "
                "its prediction can drift from the true continuum behaviour."]
        for b_, n_ in zip(st, narr):
            self.say(n_, FadeIn(b_, shift=RIGHT * 0.2), run_time=0.8)
        self.clear_stage()
        # four-spring model drawing
        sb = sea_and_seabed(show_sea=False, seabed=1.4, bottom=-3.0)
        solid = Rectangle(width=2.2, height=2.6, fill_color=STEEL, fill_opacity=0.9, stroke_width=0).move_to([-3.6, 0.1, 0])
        sl = T("solid caisson (no skirt)", size=20, color=INK).next_to(solid, UP, buff=0.9)
        self.play(FadeIn(sb), FadeIn(solid), FadeIn(sl))
        dist = VGroup(*[spring([-2.5, y, 0], [-1.5, y, 0], coils=4, width=0.08) for y in np.linspace(1.0, -0.9, 5)])
        rots = VGroup(*[curly_arrow([-4.95, y, 0], radius=0.18, color=ACCENT, stroke_width=3) for y in np.linspace(1.0, -0.9, 4)])
        bh = spring([-3.6, -1.2, 0], [-3.6, -2.4, 0], coils=4, width=0.1)
        bm = curly_arrow([-2.9, -1.7, 0], radius=0.25, color=ACCENT)
        bh = spring([-4.4, -1.4, 0], [-3.0, -1.4, 0], coils=4, width=0.08).shift(DOWN * 0.2)
        labs = VGroup(T("distributed lateral", size=16, color=GOLD).next_to(dist, RIGHT, buff=0.1),
                      T("distributed moment", size=16, color=ACCENT).next_to(rots, UP, buff=0.1),
                      T("base horizontal + base moment", size=16, color=INK).move_to([-3.6, -2.4, 0]))
        self.say('Now, the gap in the literature. A four-spring Winkler model for laterally loaded caisson '
                 'foundations was introduced by Gerolymos and Gazetas in 2006, and used by Varun and others in '
                 '2009.',
                 LaggedStart(*[Create(s) for s in dist]), LaggedStart(*[Create(r) for r in rots]), Create(bh), Create(bm), FadeIn(labs))
        self.tag("background")
        info = para("Four springs: **distributed lateral** and **distributed moment** springs along the shaft, plus a "
                    "**base horizontal** and a **base moment** spring. A short, stubby foundation mobilises a lot of "
                    "resistance through its **base** and through **rotation** of its shaft. PISA (Byrne et al. 2015, 2017) "
                    "uses the same idea for monopiles with low L/D.", width_chars=40, size=20).move_to([3.4, 1.0, 0])
        self.say('Its four springs are distributed lateral and moment springs along the shaft, plus a horizontal '
                 'and a moment spring at the base. Why the base ones? Because a short, stubby foundation gets '
                 'loads of resistance through its base and through the rotation of its shaft. The PISA method for '
                 'short monopiles, by Byrne and others, uses the same idea.', FadeIn(info))
        self.tag("thesis")
        gap = self.box("caution", "The four-spring model was calibrated on **solid** caissons **without skirts**, so it ignores "
                       "the deformation of the **soil plug** inside a suction caisson. At the time, **no Winkler model for "
                       "suction caissons existed**. Filling this gap is where the thesis starts.", width_chars=40, size=20)
        gap.move_to([3.4, 0.6, 0])
        self.play(FadeOut(info))
        self.say("But here's the catch. The four-spring model was calibrated using solid caissons, with no skirts. "
                 'So it ignores the deformation of the soil plug inside a suction caisson. At the time of writing, '
                 'no Winkler model for suction caissons existed. And filling that gap is exactly where this thesis '
                 'begins.', FadeIn(gap))
        self.clear_stage()
        self.board("Beam on springs: the derivation", [
            (r"EI\,\frac{d^4 y}{dx^4} = q(x)", "Start with ordinary beam bending: E I times the fourth derivative "
                                                 "of the deflection equals the load per unit length."),
            (r"q(x) = -\,p(x) = -\,k\,y(x)", "Here the only load along the beam is the soil pushing back, and by "
                                               "Winkler that's minus k times y."),
            (r"EI\,\frac{d^4 y}{dx^4} + k\,y = 0", "Move it across, and there's the beam-on-springs equation."),
            (r"\beta = \sqrt[4]{\frac{k}{4EI}},\qquad \frac{1}{\beta} = \text{characteristic length}",
             "Its solutions decay over a length of one over beta. That's how far along the beam a load is felt."),
        ], intro="Let's derive the famous equation on the board.")
        self.board("Worked example: how far does the bending reach?",
                   given=[r"k = 10\ \mathrm{MN/m^2},\quad EI = 1000\ \mathrm{MN\,m^2}"], find=r"1/\beta", steps=[
            (r"\frac{k}{4EI} = \frac{10}{4000} = 0.0025\ \mathrm{m^{-4}}", "k over 4 E I is 0.0025."),
            (r"\beta = 0.0025^{1/4} \approx 0.224\ \mathrm{m^{-1}}", "Its fourth root is about 0.224 per metre."),
            (r"1/\beta \approx 4.5\ \mathrm{m}", "So the bending is felt over a few times 4.5 metres, then dies away."),
        ], kind="illustration")
        self.check("In a pure Winkler model, you push down on one spring. Does the spring next to it move?",
                   options=["Yes", "No"], correct=1,
                   explanation=["No. Each spring only feels its own displacement. In real soil, the neighbours "
                                "would move too, which is why the thesis calibrates the springs carefully."])
        self.matters('Industry already trusts spring models for piles, in codes like API and DNV. A spring model for '
                     'suction caissons would fit straight into the tools offshore engineers already use. But none '
                     "existed. That's the gap.")
        self.recap(['Winkler hypothesis: each spring reacts only to its own local displacement.',
                    'A beam on springs gives one equation, E I y four-dash plus k y equals zero.',
                    'No Winkler model for suction caissons existed, because the soil plug was ignored.'],
                   next_up='And the third approach, the heavyweight champion of accuracy: three-dimensional finite elements.')


# =====================================================================================
class S13_FiniteElements(C1Base):
    SECTION = "1.2 Existing approach 3: 3D finite element analysis"

    def construct(self):
        self.hook('How does a computer solve a problem with hundreds of thousands of unknowns?',
                  ["Let's peek inside the computer.",
                   'How does a computer solve a problem with hundreds of thousands of unknowns, all at once?',
                   'With one simple idea, repeated many, many times. Chop it up.'])
        self.section("Section 13", "Existing approach 3: 3D finite elements (3DFE)",
                     "with a primer on how the finite element method works")
        self.objectives([
            "Explain the three steps of the finite element method: chop up, assemble, solve.",
            "Assemble and solve the equations for a bar made of two elements.",
            "Explain why 3DFE is slow for a suction caisson.",
        ])
        self.definition("Degree of freedom",
                        "One independent number needed to describe how the model moves, such as one displacement "
                        "component at one node.")
        self.tag("thesis")
        self.say('The third approach is three-dimensional finite element analysis, 3DFE. It models the soil as a '
                 "full three-dimensional continuum. It's versatile and rigorous, and it's been used widely for "
                 'suction caissons.')
        uses = bullets(["caisson **capacity** in clay and sand (Palix et al. 2010; Vulpe 2015; Achmus et al. 2013)",
                        "caissons in sand under **transient vertical** loads (Thieken et al. 2014; Cerfontaine et al. 2016)",
                        "problems other methods cannot easily tackle, e.g. **seepage** during installation or extraction "
                        "(Erbrich & Tjelta 1999; Tran & Randolph 2008; Vásquez et al. 2010; Lehane et al. 2014)"],
                       width_chars=72, size=24).to_edge(UP, buff=0.95)
        narr = ["It has been used to find caisson capacity in clay and in sand.",
                "To study caissons in sand under transient vertical loads.",
                "And to study problems other methods cannot easily tackle, such as the influence of seepage during the "
                "installation or extraction of caissons in sand."]
        for b_, n_ in zip(uses, narr):
            self.say(n_, FadeIn(b_, shift=RIGHT * 0.2), run_time=0.8)
        dr = self.box("caution", "Drawbacks: **complex model set-up** and **low computational efficiency**. Unsuitable for "
                      "time-critical work such as optimising a whole wind farm. In the thesis, 3DFE plays a different "
                      "role: it is the **'truth'** against which oxCaisson is calibrated and checked.", width_chars=70, size=22)
        dr.next_to(uses, DOWN, buff=0.3)
        self.say('Its drawbacks? A complex model set-up, and low computational efficiency. That makes it a poor '
                 "fit for time-critical work. So in the thesis, 3DFE plays a different role. It's the truth, the "
                 'referee, against which the fast oxCaisson springs are calibrated and checked.', FadeIn(dr))
        self.clear_stage()

        # ---------------- FE primer: mesh
        self.header("Background: the finite element idea")
        self.tag("background")
        circ = Circle(radius=1.8, color=GREEN, fill_opacity=0.25).move_to([-3.8, 0.2, 0])
        self.play(DrawBorderThenFill(circ))
        self.say('The finite element method in one sentence: chop a complicated body into lots of small, simple '
                 'pieces, called elements. Describe each piece with a simple law. Then make all the pieces agree '
                 'with each other.')
        mesh = VGroup()
        nr, nt = 4, 16
        for i in range(1, nr + 1):
            mesh.add(Circle(radius=1.8 * i / nr, color=INK, stroke_width=1.2).move_to(circ))
        for j in range(nt):
            a = 2 * PI * j / nt
            mesh.add(Line(circ.get_center(), circ.get_center() + 1.8 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=1.2))
        nodes = VGroup(*[Dot(circ.get_center() + 1.8 * i / nr * np.array([np.cos(2 * PI * j / nt), np.sin(2 * PI * j / nt), 0]), radius=0.04, color=GOLD)
                         for i in range(1, nr + 1) for j in range(nt)])
        self.say('The pieces form a mesh. Their corners are called nodes. The unknowns of the problem are the '
                 'displacements of the nodes. Everywhere else, the displacement is interpolated from the nodes.', Create(mesh), FadeIn(nodes), run_time=2)
        # bar element
        n1 = Dot([1.0, 1.4, 0], color=GOLD, radius=0.1)
        n2 = Dot([5.0, 1.4, 0], color=GOLD, radius=0.1)
        bar = Line(n1.get_center(), n2.get_center(), color=STEEL, stroke_width=12)
        self.play(Create(bar), FadeIn(n1), FadeIn(n2))
        be = VGroup(Tex_(r"k = \frac{EA}{L}", size=36),
                    Tex_(r"\begin{bmatrix} f_1 \\ f_2 \end{bmatrix} = \frac{EA}{L}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} u_1 \\ u_2 \end{bmatrix}", size=34)).arrange(DOWN, buff=0.3).move_to([3.0, -0.4, 0])
        self.say('The simplest element is a bar between two nodes. Stretch it, and it pulls back like a spring of '
                 "stiffness E A over L: Young's modulus times area, over length.", Write(be[0]))
        self.say('Written for both end nodes, the forces equal a two by two element stiffness matrix times the two '
                 'end displacements. Look closely at the matrix: pull node two alone, and node one gets pulled '
                 'too, with the opposite sign.', Write(be[1]))
        self.why("The matrix has a −1 off the diagonal. Why, physically?",
                 ["Move **node 2** to the right by u₂, holding node 1. The bar stretches by u₂.",
                  "The bar pulls **node 2 back** (force +k u₂ needed at node 2) and pulls **node 1 forward** (force −k u₂ "
                  "needed at node 1 to hold it).",
                  "So one node's displacement creates force at the **other** node: that is the off-diagonal term.",
                  "In a continuum mesh, every node is coupled to its neighbours this way. This coupling is exactly what "
                  "Winkler springs leave out."])
        self.clear_stage()

        # ---------------- assembly
        self.header("Background: assembly, K u = F")
        self.tag("background")
        ns = [Dot([x, 1.6, 0], color=GOLD, radius=0.1) for x in [-5.0, -2.5, 0.0]]
        bars = [Line(ns[0].get_center(), ns[1].get_center(), color=STEEL, stroke_width=10),
                Line(ns[1].get_center(), ns[2].get_center(), color=ACCENT, stroke_width=10)]
        nl = VGroup(*[T(str(i + 1), size=22, color=GOLD).next_to(ns[i], UP, buff=0.15) for i in range(3)])
        kl = VGroup(Tex_("k_a", size=30, color=STEEL).next_to(bars[0], DOWN, buff=0.15), Tex_("k_b", size=30, color=ACCENT).next_to(bars[1], DOWN, buff=0.15))
        self.play(*[Create(b) for b in bars], *[FadeIn(n) for n in ns], FadeIn(nl), FadeIn(kl))
        K = Tex_(r"\begin{bmatrix} k_a & -k_a & 0 \\ -k_a & k_a + k_b & -k_b \\ 0 & -k_b & k_b \end{bmatrix}\begin{bmatrix} u_1\\u_2\\u_3\end{bmatrix} = \begin{bmatrix} F_1\\F_2\\F_3\end{bmatrix}", size=34)
        K.move_to([-2.2, -1.0, 0])
        self.say("Two bars in a row share node two. Add each element's matrix into one global matrix, and node two "
                 'collects stiffness from both bars: k a plus k b. This adding-up is called assembly.', Write(K))
        big = Tex_(r"\mathbf{K}\,\vec u = \vec F", size=60, color=GOLD).move_to([4.2, 0.6, 0])
        self.say('However big the mesh, you always end up with one system of equations: the global stiffness '
                 'matrix times the vector of nodal displacements equals the vector of nodal forces. Fix the '
                 'supports, apply the loads, and solve for u.', Write(big))
        cost = VGroup(T("3D mesh of a caisson in soil", size=22, color=MUTED),
                      Tex_(r"\sim 10^5\ \text{nodes} \times 3\ \text{DOF} \approx 3\times 10^5\ \text{unknowns}", size=30),
                      T("oxCaisson: tens of slices × 6 DOF ≈ hundreds", size=22, color=GREEN)).arrange(DOWN, buff=0.2).move_to([4.0, -1.4, 0])
        self.say('For a three-dimensional mesh of a caisson in soil, there can be something like a hundred '
                 "thousand nodes, each with three displacement unknowns. That's hundreds of thousands of "
                 'equations, all solved together! An oxCaisson model has a few dozen slices with six unknowns '
                 'each. These counts are an illustration of scale.', FadeIn(cost))
        self.clear_stage()

        # ---------------- Newton-Raphson
        self.header("Background: non-linear problems and Newton–Raphson")
        self.tag("background")
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 1.1, 0.5], x_length=7.2, y_length=4.4,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-2.2, -0.1, 0])
        g = lambda u: u / (1 + u)
        xl = Tex_("u", size=30, color=MUTED).next_to(ax.x_axis, RIGHT)
        yl = Tex_("F", size=30, color=MUTED).next_to(ax.y_axis, UP)
        cur = ax.plot(g, x_range=[0, 6], color=INK, stroke_width=4)
        Ft = 0.7
        tl = DashedLine(ax.c2p(0, Ft), ax.c2p(6, Ft), color=GOLD)
        tll = T("target load", size=20, color=GOLD).next_to(tl, UP, buff=0.05).align_to(tl, RIGHT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(cur), Create(tl), FadeIn(tll))
        self.say('And when the soil is non-linear, the stiffness depends on the displacement, which is the very '
                 "thing we're trying to find. Chicken and egg! So the computer guesses, then corrects. The "
                 'standard way is Newton-Raphson iteration.')
        u = 0.0
        for k in range(4):
            slope = 1 / (1 + u) ** 2
            u_new = u + (Ft - g(u)) / slope
            tan_ = Line(ax.c2p(u, g(u)), ax.c2p(u_new, Ft), color=ACCENT, stroke_width=3)
            back = DashedLine(ax.c2p(u_new, Ft), ax.c2p(u_new, g(u_new)), color=RED)
            d = Dot(ax.c2p(u_new, g(u_new)), color=RED, radius=0.06)
            txt = ["Start at zero. Use the current tangent stiffness to predict the displacement that would reach the target load.",
                   "Check the real curve there. The soil carries less than the target: the difference is the out-of-balance force, or residual.",
                   "Take a new tangent from the new point and repeat.",
                   "Within a few iterations the residual is tiny. Each iteration means building and solving K u equals F again. In 3DFE that is a huge system, repeated many times."][k]
            self.say(txt, Create(tan_), Create(back), FadeIn(d), run_time=1.2)
            u = u_new
        self.clear_stage()

        # ---------------- comparison table
        self.header("1.2 The three approaches compared with oxCaisson")
        self.tag("thesis")
        tb = table([["Approach", "What it models", "Speed", "Main strength", "Main weakness"],
                    ["Macro-element", "Whole-foundation loads and displacements", "Very fast", "Simple; easy to couple with structural codes", "Overfitted; soil and foundation mixed"],
                    ["Winkler", "Independent local springs along the foundation", "Very fast", "General; soil separate from structure", "Ignores spring interaction; none for suction caissons"],
                    ["3DFE", "3D soil continuum", "Slow", "Rigorous and versatile", "Complex set-up; too slow for optimisation"],
                    ["**oxCaisson**", "Winkler springs calibrated against 3DFE", "Very fast", "Near-3DFE accuracy at Winkler speed", "Accurate only as far as its 3DFE calibration reaches"]],
                   [2.2, 3.0, 1.5, 3.0, 3.2], size=19)
        if tb.width > 13:
            tb.scale_to_fit_width(13)
        tb.move_to(UP * 0.3)
        self.say('Here are the three approaches side by side, with oxCaisson as the last row. This summary is '
                 "worked out from the thesis's review.", FadeIn(tb), run_time=1.5)
        self.say("Macro-elements and Winkler models are super fast, but one is overfitted, and the other didn't "
                 'exist for suction caissons. 3DFE is rigorous, but slow. oxCaisson takes the Winkler structure '
                 'and calibrates its springs against 3DFE. The goal: the speed of the first two, with the accuracy '
                 'of the third. Best of both worlds.')
        self.say("And its own weakness, to be fair: it's only accurate as far as its 3DFE calibration reaches.")
        self.clear_stage()
        self.board("Worked example: solving a two-element bar",
                   given=[r"k_a = k_b = k = EA/L,\quad u_1 = 0,\quad F_3 = P"], find=r"u_2,\ u_3", steps=[
            (r"\begin{bmatrix} 2k & -k \\ -k & k \end{bmatrix}\begin{bmatrix} u_2 \\ u_3 \end{bmatrix} = \begin{bmatrix} 0 \\ P \end{bmatrix}",
             "Node one is fixed, so we strike out its row and column. That leaves two equations, for u two and "
             "u three."),
            (r"2k\,u_2 - k\,u_3 = 0 \;\Rightarrow\; u_3 = 2u_2", "The first row says u three is twice u two."),
            (r"-k\,u_2 + k\,(2u_2) = P \;\Rightarrow\; u_2 = \frac{P}{k}", "Put that into the second row, and u two "
                                                                            "is P over k."),
            (r"u_3 = \frac{2P}{k} = \frac{P\,(2L)}{EA}",
             "So the tip moves P times 2 L over E A. That's exactly the textbook answer for a bar of length 2 L. "
             "The method works!"),
        ], kind="derivation", intro="Let's actually solve the two-element bar from before, with both elements the "
                                    "same, fixed at the left end, and a load P at the right.")
        self.check("A 3D mesh has 50,000 nodes, each with 3 displacement components. How many unknowns must the "
                   "computer solve for?", options=["50,000", "150,000", "3", "1.5 million"], correct=1,
                   explanation=["Three unknowns per node, times 50,000 nodes, is 150,000. And for non-linear soil "
                                "it solves them many times over."])
        self.matters('In the thesis, 3DFE is the referee. Every spring in oxCaisson is calibrated against it. So when '
                     "a designer trusts oxCaisson on a real project, they're really trusting the 3DFE behind it, in a "
                     'form that runs in seconds.')
        self.recap(['Finite elements: chop the body into elements, then assemble K u equals F.',
                    'A 3D caisson mesh means hundreds of thousands of equations, plus Newton-Raphson for non-linear '
                    'soil.',
                    'oxCaisson keeps the Winkler structure and calibrates the springs against 3DFE.'],
                   next_up="So how do the oxCaisson models fit together? Let's see the whole family on one table.")


# =====================================================================================
class S14_Family(C1Base):
    SECTION = "1.3 How the oxCaisson family is organised"

    def construct(self):
        self.hook('Why does the thesis need three models, and not just one?',
                  ['Fair question.',
                   'Why build three oxCaisson models? Why not just one model that does everything?',
                   "Think about the three limit states, and you've almost got it."])
        self.section("Section 14", "How the oxCaisson family is organised",
                     "five hierarchical steps, and thesis Table 1.1")
        self.objectives([
            "Name the three oxCaisson models: LE, NLE and LEPP.",
            "Match each model to the limit states it can check.",
        ])
        self.tag("thesis")
        steps = [("oxCaisson-LE", "homogeneous, linear elastic soil: the 'toy problem'", "Ch 3", ACCENT),
                 ("energy-based method", "stiffness may change with depth", "Ch 4", ACCENT),
                 ("flexible caissons", "deformable skirt as frame (beam) elements", "Ch 5", ACCENT),
                 ("oxCaisson-NLE", "small-strain non-linear elastic soil", "Ch 6", GREEN),
                 ("oxCaisson-LEPP", "linear elastic, perfectly plastic soil (von Mises); yield surfaces calibrated against 3DFE", "Ch 9", GOLD)]
        blocks = VGroup()
        for i, (nm, sub, ch, col) in enumerate(steps):
            r = RoundedRectangle(width=5.6, height=0.95, corner_radius=0.1, color=col, fill_color=col, fill_opacity=0.12)
            t = VGroup(T(nm, size=24, color=col, weight=BOLD), para(sub, width_chars=46, size=16, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            if t.width > 4.4:
                t.scale_to_fit_width(4.4)
            t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
            c = T(ch, size=20, color=INK).move_to(r).align_to(r, RIGHT).shift(LEFT * 0.2)
            g = VGroup(r, t, c).move_to([-2.4 + i * 1.05, -1.75 + i * 1.08, 0])
            blocks.add(g)
        narr = ["oxCaisson is not one method but a family, all built on the Winkler framework of Chapter 2. The soil "
                "response is represented by soil reactions spread along the skirt, or concentrated at the caisson base. "
                "The methods are hierarchical: each builds on the one before. First, oxCaisson-LE, for a toy problem in "
                "which the soil is homogeneous and linear elastic. Chapter 3.",
                "Second, an energy-based design method that relaxes uniform soil stiffness, so stiffness can change with "
                "depth. Chapter 4.",
                "Third, flexible caissons: the rigid-caisson assumption is relaxed by modelling the skirt with deformable "
                "frame elements. Chapter 5.",
                "Fourth, oxCaisson-NLE, for small-strain non-linear elastic soil. Chapter 6.",
                "And fifth, oxCaisson-LEPP, a new elasto-plastic method. It combines the linear elastic springs with plastic "
                "yield surfaces, calibrated against 3DFE using linear elastic, perfectly plastic soil with a von Mises "
                "criterion. Chapter 9, built on Chapters 7 and 8."]
        for b_, n_ in zip(blocks, narr):
            self.say(n_, FadeIn(b_, shift=UP * 0.2), run_time=1.0)
        self.clear_stage()

        # ---------------- Table 1.1
        self.header("1.3 Thesis Table 1.1: which limit states each method can check")
        self.tag("thesis")
        tb = table([["Method", "FLS", "SLS", "ULS", "Soil model (added)", "Main chapter (added)"],
                    ["oxCaisson-LE", "Yes", "No", "No", "Linear elastic", "3 (with 4 and 5)"],
                    ["oxCaisson-NLE", "Yes", "Yes", "No", "Small-strain non-linear elastic", "6"],
                    ["oxCaisson-LEPP", "Yes", "Yes", "Yes", "Linear elastic, perfectly plastic (von Mises)", "9 (with 7 and 8)"]],
                   [2.6, 1.0, 1.0, 1.0, 3.8, 2.4], size=21)
        tb.to_edge(UP, buff=0.95)
        self.say("Thesis Table 1.1 shows which limit states each method can check. I've added columns for the soil "
                 'model and the chapters.', FadeIn(tb), run_time=1.5)
        self.say('All three cover FLS, because NLE and LEPP are extensions of LE: they keep its small-strain '
                 'elastic stiffness. NLE adds SLS. And only LEPP adds ULS.')
        ax = Axes(x_range=[0, 8, 2], y_range=[0, 1.1, 0.5], x_length=6.0, y_length=2.2,
                  axis_config={"color": MUTED, "include_ticks": False}).next_to(tb, DOWN, buff=0.4)
        le = ax.plot(lambda u: 0.5 * u, x_range=[0, 2.2], color=ACCENT, stroke_width=4)
        nle = ax.plot(lambda u: u / (1 + 0.6 * u) * 0.5 * 1.0 if False else 0.5 * u / (1 + 0.5 * u), x_range=[0, 8], color=GREEN, stroke_width=4)
        lepp = ax.plot_line_graph([0, 1.6, 8], [0, 0.8, 0.8], add_vertex_dots=False, line_color=GOLD, stroke_width=4)
        lbl = VGroup(T("LE", size=20, color=ACCENT).next_to(ax.c2p(2.2, 1.1), RIGHT, buff=0.05),
                     T("NLE", size=20, color=GREEN).next_to(ax.c2p(8, 0.4), UP, buff=0.05),
                     T("LEPP", size=20, color=GOLD).next_to(ax.c2p(8, 0.8), UP, buff=0.05))
        self.play(Create(ax), Create(le), Create(nle), Create(lepp), FadeIn(lbl), run_time=2)
        self.why("Why does the table look exactly like this?",
                 ["A linear elastic model gives a **straight** line: exactly the FLS part of Fig. 1.5. It can **never curve "
                  "over**, so no SLS or ULS.",
                  "A non-linear elastic model reproduces the **curved** SLS part. But it has **no yield surface**: it cannot "
                  "say when the soil fails, and leaves **no permanent** displacement on unloading.",
                  "Only LEPP has a **yield surface** that defines the ultimate soil reactions, so only it reaches **ULS**.",
                  "Items 2 and 3 (depth-varying stiffness, flexible skirts) are not separate rows: they **extend** "
                  "oxCaisson-LE."])
        self.clear_stage()
        self.check("You need to check the caisson in the extreme 50-year storm. Which oxCaisson model do you use?",
                   options=["LE", "NLE", "LEPP"], correct=2,
                   explanation=["The storm is an ultimate limit state check, and only LEPP has a failure envelope "
                                "for ULS."])
        self.matters('On a real project, an engineer can run the quick linear model for fatigue checks, the non-linear '
                     'one for tilt, and the elasto-plastic one only where survival in the storm is in question. Use '
                     'the simplest tool that answers the question.')
        self.recap(['All three models cover FLS.',
                    'NLE adds SLS.',
                    'Only LEPP adds ULS.'],
                   next_up='But every model has limits. What does this thesis leave out, and why should you care?')


# =====================================================================================
class S15_Limitations(C1Base):
    SECTION = "1.3 Limitations the author states"

    def construct(self):
        self.hook('What would go wrong if you used these results on a sandy site with storm waves?',
                  ["Let's be honest critics for a minute.",
                   'What could go wrong if you took these results and used them on a sandy site, battered by storm '
                   'waves?',
                   'Every thesis has limits. Knowing them is what makes you a good engineer.'])
        self.section("Section 15", "Limitations the author states",
                     "what the calibrated formulas do, and do not, cover")
        self.objectives([
            "List the main limitations the author states.",
            "Judge when the calibrated formulas can, and cannot, be used.",
        ])
        self.tag("thesis")
        # wished in place
        sb = sea_and_seabed(show_sea=False, seabed=0.2, bottom=-2.6)
        c = caisson_section(D=2.2, L=1.6, t=0.06, lid=0.12, top_y=0.32, plug=False).shift(LEFT * 4.0)
        self.play(FadeIn(sb))
        self.play(FadeIn(c, shift=DOWN * 0.0, scale=1.0))
        wl = T("'wished in place'", size=24, color=GOLD).next_to(c, UP, buff=0.3)
        self.say('First: only post-installation behaviour is studied. The caisson is wished in place. It just '
                 'magically appears in the ground. The suction installation, and its effect on the later response, '
                 "aren't modelled.", FadeIn(wl))
        dist = VGroup(*[Dot(c[1].get_center() + np.array([dx, dy, 0]), radius=0.04, color=RED) for dx in [-0.12, 0.12] for dy in np.linspace(-0.7, 0.7, 6)],
                      *[Dot(c[2].get_center() + np.array([dx, dy, 0]), radius=0.04, color=RED) for dx in [-0.12, 0.12] for dy in np.linspace(-0.7, 0.7, 6)])
        self.tag("background")
        self.say('In reality, installation disturbs the soil around the skirt, shown here in red. And that can '
                 'change the stiffness and strength the springs ought to have.', FadeIn(dist))
        self.tag("thesis")
        lims = bullets(["the **lid** is assumed **rigid**; field measurements suggest it may not be (Shonberg et al. 2017)",
                        "only **monotonic** 6DoF loading: loads that increase steadily in one direction",
                        "**no dynamic** effects",
                        "simplified soil models; **cohesive (clay-like)** soils only, no results for sand",
                        "complexity added **one step at a time**, on purpose"], width_chars=44, size=22)
        if lims.height > 5.4:
            lims.scale_to_fit_height(5.4)
        lims.to_edge(UP, buff=0.9).to_edge(RIGHT, buff=0.4)
        narr = ["Second: the lid is assumed rigid, although recent field measurements by Shonberg and others in 2017 suggest "
                "it may not be.",
                "Third: only monotonic six-degree-of-freedom loading is covered, that is, loads that increase steadily in one "
                "direction.",
                "Dynamic effects are not considered either.",
                "Fourth: the soil models are simplified versions of real soil behaviour, and only cohesive, clay-like soils "
                "are analysed. No results are presented for frictional soils, sand.",
                "And fifth, a deliberate choice: instead of starting with an advanced soil model, the thesis begins with basic "
                "linear elasticity and adds one feature at a time, so that the mapping from 3DFE to oxCaisson stays clear "
                "at every step."]
        for b_, n_ in zip(lims, narr):
            self.say(n_, FadeIn(b_, shift=LEFT * 0.2), run_time=0.8)
        self.clear_stage()

        # ---------------- cyclic loading
        self.header("1.3 Why cyclic loading matters")
        self.tag("thesis")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 1.2, 0.5], x_length=6.0, y_length=4.0,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.0, -0.1, 0])
        xl = T("number of cycles N →", size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("accumulated settlement", size=20, color=MUTED).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        cs = VGroup()
        for amp, col in [(0.4, ACCENT), (0.7, GOLD), (1.0, RED)]:
            cs.add(ax.plot(lambda n, a=amp: 0.9 * a * (1 - np.exp(-0.25 * n)) + 0.02 * a * n, x_range=[0, 10], color=col, stroke_width=4))
        lab = VGroup(T("small amplitude", size=18, color=ACCENT), T("medium", size=18, color=GOLD), T("large amplitude", size=18, color=RED))
        for l_, c_ in zip(lab, cs):
            l_.next_to(c_.get_end(), RIGHT, buff=0.1)
        self.say('So why do these limitations matter? Studies of caissons under cyclic lateral loads, by Zhu and '
                 'others in 2013, and under cyclic vertical loads, by Kelly and others in 2006 and Bienen and '
                 'others in 2018, found that accumulated settlement grows with the number of cycles, and with the '
                 'cyclic amplitude. This sketch shows that trend, qualitatively.', LaggedStart(*[Create(c) for c in cs], lag_ratio=0.4), FadeIn(lab), run_time=3)
        side = para("Tensile loading comes with **large displacements**. So **SLS may govern** design under cyclic loading. "
                    "oxCaisson-LEPP **could** be extended to cyclic loading, but that is not done here.", width_chars=28, size=22)
        side.move_to([4.6, 0.4, 0])
        self.say('They also found that tensile loading comes with large displacements. So SLS may actually govern '
                 'design under cyclic loading. oxCaisson-LEPP could be extended to model cyclic loading, but '
                 "that's not done in this thesis.", FadeIn(side))
        self.tag("background")
        self.why("A load far below capacity, repeated a million times. Why can it still cause trouble?",
                 ["Each cycle leaves a **tiny** permanent displacement, even below the yield load, because real soil is "
                  "not perfectly elastic (this is called **ratcheting**).",
                  "Tiny × a million can be **large**: tilt accumulates.",
                  "Repeated shearing can also change pore pressures in clay, softening it over time.",
                  "A model of **monotonic** loading cannot see any of this, which is why the thesis lists it as a limitation."])
        self.clear_stage()
        self.tag("thesis")
        bx = self.box("caution", "Real turbine loads are **cyclic**, many sites are **sandy**, and installation **changes the "
                      "soil**. The framework can in principle be extended to all three, but the calibrated formulas in "
                      "this thesis cover **monotonic** loading of **wished-in-place** caissons in **idealised cohesive** soil.",
                      width_chars=64, size=24)
        self.say('So, careful when you apply the results. Real turbine loads are cyclic, many sites are sandy, and '
                 'installation changes the soil. The framework could, in principle, be extended to all three. But '
                 'the calibrated formulas cover monotonic loading of wished-in-place caissons in idealised '
                 'cohesive soil.', FadeIn(bx))
        self.clear_stage()
        self.check("Your site is dense sand, with strong cyclic storm loading. Which two limitations matter most?",
                   options=["The rigid lid and the software version", "Idealised clay and monotonic loading",
                            "The notation and the outline", "The six load components"], correct=1,
                   explanation=["The formulas were calibrated for idealised clay under monotonic loading. Sand and "
                                "cyclic loads are both outside that, so you'd need extra checks."])
        self.matters('Real turbines see millions of cyclic loads, many sites are sandy, and installation disturbs the '
                     'soil. Before using oxCaisson on a real project, an engineer has to check that the site and loads '
                     'are close to what the models were calibrated for.')
        self.recap(["The caisson is wished in place: installation effects aren't modelled.",
                    'The lid is rigid, and the loading is monotonic, not cyclic.',
                    'The soil is idealised clay, so sand needs care.'],
                   next_up="Now let's look at the road ahead: the chapters to come, and a little notation that will follow "
                           'us everywhere.')


# =====================================================================================
class S16_OutlineNotation(C1Base):
    SECTION = "1.4 Thesis outline, software and notation"

    def construct(self):
        self.hook('Why does every load need its own partner displacement?',
                  ['One last puzzle before the summary.',
                   'Why does every load in the thesis need its own partner displacement?',
                   "It's about energy. And it's the key that unlocks Chapter 2."])
        self.section("Section 16", "The road ahead: outline, software and notation",
                     "how the chapters fit together, and how to read the maths")
        self.objectives([
            "Describe how the chapters of the thesis fit together.",
            "Explain why every load has a work-conjugate partner displacement.",
            "Calculate the work done by a load vector on a displacement vector.",
        ])
        self.definition("Work-conjugate pair",
                        "A load and a displacement whose product is work. A force pairs with a displacement in its "
                        "own direction; a moment pairs with a rotation.", formula=r"W = \vec P\cdot\vec S")
        self.tag("thesis")
        rows = [("2", "Winkler framework for all oxCaisson models, and its finite element implementation"),
                ("3", "linear elastic soil reaction formulas: oxCaisson-LE"),
                ("4", "energy-based method for soil whose stiffness changes with depth"),
                ("5", "oxCaisson-LE with deformable skirts: flexible caissons in non-homogeneous soil"),
                ("6", "non-linear elastic soil reaction formulas: oxCaisson-NLE"),
                ("7", "numerical procedures for failure envelopes (also give yield surfaces)"),
                ("8", "globally convex failure envelopes and thermodynamically consistent plastic potentials"),
                ("9", "yield surfaces of the soil reactions in von Mises soil (undrained clay): oxCaisson-LEPP"),
                ("10", "an example case study using the oxCaisson methods"),
                ("11", "contributions and future research")]
        cols = {"2": ACCENT, "3": ACCENT, "4": ACCENT, "5": ACCENT, "6": GREEN, "7": GOLD, "8": GOLD, "9": GOLD, "10": PURPLE, "11": PURPLE}
        g = VGroup()
        for ch, txt in rows:
            c = Circle(radius=0.26, color=cols[ch], fill_color=cols[ch], fill_opacity=0.25)
            n = T(ch, size=20, color=INK, weight=BOLD).move_to(c)
            t = para(txt, width_chars=80, size=20)
            g.add(VGroup(VGroup(c, n), t).arrange(RIGHT, buff=0.3))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        if g.height > 5.3:
            g.scale_to_fit_height(5.3)
        g.move_to(UP * 0.1)
        self.say("Section 1.4 outlines the remaining chapters. It's worth seeing how the pieces fit together, "
                 'because the colours tell a story.', LaggedStart(*[FadeIn(r) for r in g], lag_ratio=0.1), run_time=3)
        self.say('Chapter 2 builds the Winkler framework every model uses. Chapters 3, 4 and 5, in blue, are the '
                 'linear elastic branch: uniform soil, depth-varying soil, and flexible skirts.',
                 *[Indicate(g[i], color=ACCENT, scale_factor=1.03) for i in range(4)])
        self.say('Chapter 6, in green, is the non-linear elastic branch.', Indicate(g[4], color=GREEN, scale_factor=1.03))
        self.say('And Chapters 7, 8 and 9, in gold, are the plasticity branch. Seven finds failure envelopes '
                 'numerically. Eight builds a framework for convex yield surfaces and plastic potentials. And nine '
                 'delivers oxCaisson-LEPP.',
                 *[Indicate(g[i], color=GOLD, scale_factor=1.03) for i in range(5, 8)])
        self.say('Then Chapter 10 puts the methods to work in a case study, and Chapter 11 sums up and looks '
                 'ahead.',
                 *[Indicate(g[i], color=PURPLE, scale_factor=1.03) for i in range(8, 10)])
        self.clear_stage()

        # ---------------- software and notation
        self.header("1.4 Software and notation")
        self.tag("thesis")
        sw = para("All finite element analyses use **Abaqus v6.13** (Dassault Systèmes 2014), unless stated otherwise.",
                  width_chars=70, size=24).to_edge(UP, buff=1.0)
        self.say('Unless stated otherwise, every finite element analysis in the thesis uses the commercial program '
                 'Abaqus, version 6.13.', FadeIn(sw))
        items = VGroup(
            VGroup(Tex_(r"\vec x = [x_1,\ x_2,\ x_3]^{\top}", size=34), para("vectors carry an arrow; columns; ⊤ = transpose (turns the row into a column)", width_chars=36, size=19)),
            VGroup(Tex_(r"\mathbf{k}\ \ \text{(slice)},\qquad \mathbf{K}\ \ \text{(whole caisson)}", size=34), para("matrices are bold; lower case = one slice (local), upper case = whole caisson (global)", width_chars=36, size=19)),
            VGroup(Tex_(r"\tilde x,\ \ \tilde X", size=34), para("a tilde = normalised, always dimensionless, e.g. force ÷ (soil modulus × D²)", width_chars=36, size=19)),
            VGroup(Tex_(r"\vec x\cdot\vec y = \vec y^{\top}\vec x", size=34), para("dot product, either way of writing", width_chars=36, size=19)),
        )
        for it in items:
            it.arrange(RIGHT, buff=0.4)
        items.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(sw, DOWN, buff=0.4)
        if items.width > 12.5:
            items.scale_to_fit_width(12.5)
        narr = ["Vectors carry an arrow. They are column vectors, with components listed in square brackets with a transpose. "
                "The transpose turns the row of components into a column.",
                "Matrices are bold. As a rule, lower-case letters describe one slice of the caisson, local, and upper-case "
                "letters describe the whole caisson, global.",
                "A tilde marks a normalised variable, which is always dimensionless. For example, a force divided by soil "
                "modulus times diameter squared has no units.",
                "The dot product can be written either way. And remember: displacements means both translations and "
                "rotations, and loads means both forces and moments."]
        for it, n_ in zip(items, narr):
            self.say(n_, FadeIn(it, shift=RIGHT * 0.2), run_time=0.8)
        self.clear_stage()

        # ---------------- work conjugacy worked example
        self.header("1.4 Work conjugacy: a worked example")
        self.tag("illustration")
        ex = VGroup(Tex_(r"\vec P = [\,100,\ 0,\ 500\,]^{\top}\ \mathrm{kN}", size=40),
                    Tex_(r"\vec S = [\,0.01,\ 0,\ 0.002\,]^{\top}\ \mathrm{m}", size=40),
                    Tex_(r"\vec P\cdot\vec S = \vec S^{\top}\vec P = 100(0.01) + 0(0) + 500(0.002)", size=38),
                    Tex_(r"= 1 + 0 + 1 = 2\ \mathrm{kJ}", size=44, color=GOLD)).arrange(DOWN, buff=0.35).shift(UP * 0.4)
        self.say('A worked example of the notation. Let P be a load of one hundred, zero and five hundred '
                 'kilonewtons, and S the matching displacement: zero point zero one, zero and zero point zero zero '
                 'two metres.', Write(ex[0]), Write(ex[1]))
        self.say('The work done is the dot product: one hundred times zero point zero one, plus zero, plus five '
                 'hundred times zero point zero zero two. One, plus zero, plus one. Two kilojoules!', Write(ex[2]), Write(ex[3]))
        self.why("Why must each load be paired with its 'own' displacement?",
                 ["Work = force × the displacement **in the direction of that force**.",
                  "A vertical force does no work through a horizontal movement; a moment does work only through a "
                  "**rotation** (M × θ, in kN·m × rad = kJ).",
                  "If P and S list their components in the **same order** (each load with its matching displacement), then "
                  "P·S is exactly the total work.",
                  "Pairs like (V, vertical displacement) and (M, rotation) are called **work conjugate**. Chapter 2 uses this "
                  "all the time, e.g. to make springs consistent with energy."])
        self.clear_stage()
        self.board("Worked example: work from all six components",
                   given=[r"\vec P = [\,200,\ 50,\ 1000,\ 0,\ 300,\ 0\,]^{\top}\ \ (\mathrm{kN},\ \mathrm{kN\,m})",
                          r"\vec S = [\,0.005,\ 0.002,\ 0.001,\ 0,\ 0.004,\ 0\,]^{\top}\ \ (\mathrm{m},\ \mathrm{rad})"],
                   find=r"W = \vec P\cdot\vec S", steps=[
            (r"W = 200(0.005) + 50(0.002) + 1000(0.001) + 300(0.004)",
             "Multiply each load by its own partner, and add."),
            (r"W = 1 + 0.1 + 1 + 1.2 = 3.3\ \mathrm{kJ}",
             "That's 1, plus 0.1, plus 1, plus 1.2. So 3.3 kilojoules."),
        ], kind="illustration", intro="One more worked example, with all six components this time.")
        self.check("What is the partner displacement of the torque Q?",
                   options=["Vertical settlement", "Twist about the vertical axis", "Horizontal sliding", "Tilt"],
                   correct=1,
                   explanation=["Q twists the caisson about the vertical axis, so its partner is the twist angle "
                                "about that same axis. Moment with rotation, force with displacement."])
        self.matters('Pairing each load with its own displacement means the work, P dot S, is the real energy going '
                     "into the soil. That's what lets the virtual work method in Chapter 2 build the whole caisson "
                     'model correctly, for any combination of the six loads.')
        self.recap(['Chapter 2 is the framework, then the elastic branch, the non-linear branch and the plastic '
                    'branch.',
                    'All finite element runs use Abaqus 6.13.',
                    'Work equals P dot S: two kilojoules in our example.'],
                   next_up='Time to pull it all together. Summary, and a quiz!')


# =====================================================================================
class S17_Summary(C1Base):
    SECTION = "Chapter 1 summary and self-check"

    def construct(self):
        self.hook('Can you explain the whole of Chapter 1 in one minute?',
                  ['Final challenge.',
                   'Could you explain the whole of Chapter 1 to a friend, in one minute?',
                   "Let's find out. Here's the summary, then a quiz."])
        self.section("Section 17", "Chapter summary and check your understanding",
                     "thirteen points, then seven questions to test yourself")
        self.tag("thesis")
        pts = [
            "Offshore wind costs fell fast: £97/MWh in 2016 beat the £100/MWh target for 2020, mainly through bigger turbines and projects.",
            "Monopiles become uneconomic for large turbines in deep water (> ~40 m). Jackets on suction caissons (Borkum Riffgrund 1, 2014) are a promising alternative.",
            "A caisson sinks under its own weight, then is sucked in. In sand, upward seepage lowers penetration resistance. Reverse pumping removes it. Fast, cheap, quiet.",
            "Wind farm design is a huge optimisation. Slow methods force a rough shortlist that can throw away the true optimum: lost opportunity cost.",
            "'Accuracy' means solving the assumed idealised model correctly, not matching reality.",
            "FLS (near-linear), SLS (non-linear, displacement limits), ULS (capacity). Limit analysis covers only ULS, so it is excluded.",
            "Macro-elements: simple, fast, easy to couple, but overfitted, and soil and foundation mixed (Doherty et al. 2005 in layered soil).",
            "Winkler (p-y, t-z): general, soil separate from structure, but ignores spring interaction; none existed for suction caissons; four-spring model ignores the plug.",
            "3DFE: rigorous and versatile, but complex and slow.",
            "oxCaisson: hierarchical Winkler family (LE, depth-varying, flexible, NLE, LEPP) calibrated against 3DFE. LE: FLS; NLE: FLS+SLS; LEPP: all three.",
            "Speed-ups: 36 h of 3DFE vs < 1 s (Ch 3); 1.7 h vs 14 s (Ch 9).",
            "Limitations: wished in place, rigid lid, monotonic only, no dynamics, cohesive soils only, simplified soil models; complexity added step by step.",
            "Abaqus v6.13. Vectors: arrows, columns. Matrices: bold. Tilde: normalised. Displacements include rotations; loads include moments.",
        ]
        for start, half in ((1, pts[:7]), (8, pts[7:])):
            g = VGroup()
            for i, p in enumerate(half):
                n = T(f"{start + i}", size=22, color=GOLD, weight=BOLD)
                t = para(p, width_chars=84, size=21)
                g.add(VGroup(n, t).arrange(RIGHT, buff=0.3, aligned_edge=UP))
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            if g.height > 5.8:
                g.scale_to_fit_height(5.8)
            g.move_to(DOWN * 0.1)
            for row, p in zip(g, half):
                self.say(p, FadeIn(row, shift=RIGHT * 0.2), run_time=0.6)
            self.clear_stage()

        qs = [
            ("Why must a caisson design method be fast as well as accurate, when oil and gas managed with slow methods?",
             ["Oil and gas uses **a few one-off** caissons: slow but accurate is affordable.",
              "A wind farm has **hundreds** of foundations; optimising sizes and layout needs many iterations over a huge "
              "candidate space.",
              "A slow method forces a **rough shortlist**, which may discard the true optimum: a **lost opportunity cost**."]),
            ("What does suction do during installation in sand, besides pushing the caisson down?",
             ["It drives **upward seepage** through the soil plug.",
              "This lowers the **effective stress** in the plug, reducing resistance at the skirt tip and along the inner "
              "skirt (Houlsby & Byrne 2005b)."]),
            ("Match each limit state to the part of the load–displacement curve in Fig. 1.5.",
             ["**FLS**: the initial **straight** part (small loads, linear elastic).",
              "**SLS**: the **curved** part, where displacement limits matter.",
              "**ULS**: where the curve **flattens** at the capacity and displacements become excessive."]),
            ("Give two reasons why a macro-element model calibrated for one situation may fail in another.",
             ["It tends to be **overfitted** to idealised calibration profiles (Doherty et al. 2005 does poorly in **layered** "
              "soil).",
              "Its parameters **mix soil and foundation** properties, so rigid-calibrated is not accurate for a **flexible** "
              "foundation."]),
            ("What is the Winkler hypothesis, and what is its main physical shortcoming?",
             ["Each local soil reaction depends **only on the local displacement**: a row of independent springs.",
              "It ignores **interaction** between neighbouring points of a continuum, so it can drift from continuum "
              "behaviour unless the springs are carefully calibrated."]),
            ("Why could the four-spring caisson model (Gerolymos & Gazetas) not simply be used for suction caissons?",
             ["It was calibrated on **solid caissons without skirts**.",
              "So it does not account for the deformation of the **soil plug** inside a suction caisson."]),
            ("Why can oxCaisson-NLE not be used for ULS checks, while oxCaisson-LEPP can?",
             ["NLE is non-linear **elastic**: it has **no yield surface**, so it cannot define the ultimate soil reactions "
              "under combined loads.",
              "LEPP couples the elastic springs with **yield surfaces** representing the ultimate soil reactions, so it can "
              "predict failure."]),
        ]
        self.header("Check your understanding")
        self.say("Now it's your turn. Quiz time! Each question pauses so you can think before the answer appears. "
                 "Try saying your answer out loud. Nobody's listening, I promise.")
        for k, (q, a) in enumerate(qs):
            self.why(q, a, kind=f"Q{k + 1}", think=7.0)
        self.clear_stage()
        end = VGroup(T("End of Chapter 1", size=48, weight=BOLD),
                     T("Next: Chapter 2, the Winkler framework behind every oxCaisson model", size=26, color=ACCENT)).arrange(DOWN, buff=0.4)
        self.say("And that's the end of Chapter 1! You made it. Next up, Chapter 2 builds the Winkler framework "
                 "behind every oxCaisson model: slices, soil reactions, and how they add up to the caisson's whole "
                 'response. See you there!', FadeIn(end))
        self.wait(2)
