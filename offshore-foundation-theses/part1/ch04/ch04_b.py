"""Part I, Chapter 4 (scenes 5-9): the work-equivalence framework. Definition 4.2, Clapeyron's theorem, the strain
energy (Eqs 4.5-4.8), the stress-based route and Propositions 1a/1b (Eqs 4.9-4.15, springs in series), and the
strain-based route and Propositions 2a/2b (Eqs 4.16-4.26, springs in parallel).

Source: guide pp. 70-75 (thesis Section 4.1)."""
from ch04_common import *  # noqa: F401,F403


# =====================================================================================
class S05_WorkEquivalence(C4Base):
    SECTION = "4.1 Def 4.2: what “equivalent soil” should mean"

    def construct(self):
        self.hook("Replace a layered soil with one uniform soil. What does it even mean for them to be equivalent?",
                  ["Both methods quietly replace the real, layered soil with a single uniform soil.",
                   "But equivalent in what sense? Same average G? Same weight? Same colour?",
                   "We need a precise definition before we can say who's right."])
        self.section("Section 5", "Work-equivalence", "thesis Def. 4.2 · guide pages 70 to 71")
        self.objectives(["State Definition 4.2 (work-equivalence).",
                         "Use Clapeyron's theorem to turn “equal work” into “equal strain energy”.",
                         "Explain why exactly one G_eq exists for each spring."])
        self.header("4.1 The two half-spaces")
        self.tag("thesis")
        h1 = soil_column(x=-3.4, top=2.0, depth=3.8, width=2.6, alpha=0.6)
        h1l = T("H₁: real soil, G(z)", size=24, color=INK).next_to(h1, DOWN, buff=0.25)
        h2 = Rectangle(width=2.6, height=3.8, stroke_width=0, fill_color=SOIL, fill_opacity=0.55).move_to(
            [3.4, 0.1, 0])
        h2l = T("H₂: uniform soil, G_eq", size=24, color=INK).next_to(h2, DOWN, buff=0.25)
        q = Tex_(r"G_{eq}=\ ?", size=44, color=GOLD).move_to([0, 0.4, 0])
        arr = Arrow([-1.8, 0.1, 0], [1.8, 0.1, 0], color=GOLD, stroke_width=5)
        self.play(FadeIn(h1), FadeIn(h1l), run_time=0.8)
        self.say("Call the real, non-homogeneous half-space H one. We want a homogeneous half-space, H two, with a "
                 "single shear modulus G eq, that is equivalent to it.", FadeIn(h2), FadeIn(h2l))
        self.say("Two questions arise. What defines equivalent? And what is G eq? The thesis answers the first with a "
                 "definition, and the second by looking at the elastic strain energy.", GrowArrow(arr), FadeIn(q))
        self.clear_stage()
        self.definition("Definition 4.2: work-equivalence",
                        "Two half-spaces are work-equivalent if it takes the same amount of work (or load) to produce "
                        "the same amount of uniaxial displacement on both, for example vertical displacement only. "
                        "For linear elastic half-spaces, work-equivalence is the same as strain-energy equivalence.",
                        spoken="Definition 4.2. Two half-spaces are work-equivalent if it takes the same amount of "
                               "work, or load, to produce the same amount of uniaxial displacement on both, for "
                               "example vertical displacement only. For linear elastic half-spaces, that's the same "
                               "as having equal strain energy.",
                        note="“Uniaxial” means one displacement component at a time, so there is a separate G_eq for "
                             "each spring: vertical, horizontal, rocking, torsion (guide p. 70).")
        self.why("Why should “same work” pin down one unique G_eq?",
                 ["Push the footing down by Δ. In linear soil the load rises in proportion, so **W = ½VΔ = ½K_VΔ²**.",
                  "Clapeyron: all that work is stored as **strain energy, W = U**.",
                  "Same U for the same Δ ⇒ same K_V. And for uniform soil K_V ∝ G (Eq. 4.2), so exactly **one** G_eq "
                  "fits (guide p. 71)."])
        self.header("4.1 Clapeyron's theorem, drawn")
        self.tag("background")
        ax = Axes(x_range=[0, 1.2, 0.5], y_range=[0, 1.2, 0.5], x_length=5.0, y_length=4.0,
                  axis_config=dict(color=MUTED, include_tip=False)).move_to([-2.6, -0.2, 0])
        xl = T("displacement Δ", size=22, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.25)
        yl = T("load V", size=22, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
        line = ax.plot(lambda x: 0.9 * x, x_range=[0, 1.1], color=ACCENT, stroke_width=5)
        tri = Polygon(ax.c2p(0, 0), ax.c2p(1.0, 0), ax.c2p(1.0, 0.9), stroke_width=0, fill_color=GOLD,
                      fill_opacity=0.45)
        sl = Tex_(r"\text{slope}=K_V", size=28, color=ACCENT).next_to(ax.c2p(0.55, 0.5), UL, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        self.say("Here's the load against displacement for a linear elastic footing: a straight line, whose slope is "
                 "the stiffness K V.", Create(line), FadeIn(sl))
        self.say("The work done pushing it down by delta is the area under that line: a triangle. Half the load times "
                 "the displacement.", FadeIn(tri))
        eqs = VGroup(Tex_(r"W=\tfrac12 V\Delta=\tfrac12K_V\Delta^2", size=38),
                     Tex_(r"W=U\quad\text{(Clapeyron)}", size=38),
                     Tex_(r"U_1=U_2\ \text{at the same }\Delta\ \Leftrightarrow\ K_{V,1}=K_{V,2}", size=34),
                     Tex_(r"K_V\propto G\ \Rightarrow\ \text{one }G_{eq}", size=38)).arrange(
            DOWN, buff=0.4, aligned_edge=LEFT).move_to([3.4, 0.0, 0])
        for i, ln in enumerate(["So W equals a half K V delta squared.",
                                "Clapeyron's theorem says that, in a linear elastic body, all of that work is stored "
                                "as strain energy U. Nothing is lost.",
                                "So the same energy at the same displacement means the same stiffness.",
                                "And for a uniform soil, the stiffness is simply proportional to G, from Equation "
                                "4.2. So exactly one value, G eq, makes H two as stiff as H one."]):
            self.say(ln, FadeIn(eqs[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.1 The task, in one line")
        self.tag("interpretation")
        task = Tex_(r"\text{find }G_{eq}\ \text{ from }\ U_1=U_2", size=60, color=GOLD)
        self.play(Write(task), run_time=1.2)
        self.say("So the whole job reduces to one line: find G eq from the condition that the two strain energies "
                 "are equal. Let's write down the strain energy.")
        self.check("Two half-spaces are work-equivalent for vertical loading. What must be equal?",
                   options=["Their average G", "Their vertical stiffness K_V", "Their Poisson's ratio only",
                            "Their stress fields everywhere"], correct=1,
                   explanation=["Their vertical stiffness. Same work for the same vertical displacement means the "
                                "same K V. Their stress fields can still differ."])
        self.recap(["Def 4.2: same work for the same uniaxial displacement.",
                    "Linear elastic: W = ½K_VΔ² = U (Clapeyron).",
                    "Equal U at equal Δ ⇔ equal stiffness ⇔ one G_eq per spring.",
                    "Task: find G_eq from U₁ = U₂."],
                   next_up="Writing the strain energy so that G comes out into the open.")


# =====================================================================================
class S06_StrainEnergy(C4Base):
    SECTION = "4.1 Eqs 4.5-4.8: the strain energy, plane by plane"

    def construct(self):
        self.hook("Where is the energy stored when you push on soil? In every little cube, everywhere below.",
                  ["When you push on the ground, the energy doesn't vanish.",
                   "It's stored, a tiny bit in every little cube of soil, all the way down.",
                   "Let's add it all up, and coax G out into the open."])
        self.section("Section 6", "The strain energy, plane by plane", "thesis Eqs 4.5–4.8 · guide page 71")
        self.board("Eq. 4.5: the elastic strain energy",
                   [(r"U=\iiint\sum_{i,j}\tfrac12\,\sigma_{ij}\,\varepsilon_{ij}\;dx\,dy\,dz",
                     "This is thesis Equation 4.5. Sigma i j and epsilon i j are the stress and strain components, "
                     "with i and j running over x, y and z, and the integral covers the whole half-space."),
                    (r"\tfrac12:\ \text{stress grows from zero in proportion to strain (a triangle)}",
                     "The half appears because stress grows from zero in proportion to strain, so the energy per unit "
                     "volume in each direction is the area of a triangle, half of stress times strain. Clapeyron "
                     "again, but for one little cube."),
                    (r"\sum_{i,j}:\ \text{all nine pairs, normal and shear}",
                     "And the sum over all nine pairs collects the energy of every normal and shear component.")],
                   kind="thesis")
        self.board("Eq. 4.6: Hooke's law, strain from stress",
                   [(r"\varepsilon_{ij}=\frac{(1+\nu)\sigma_{ij}-\nu\,\delta_{ij}\sum_k\sigma_{kk}}{2(1+\nu)G}",
                     "To bring G into the open, write the strains in terms of the stresses. That's Hooke's law, "
                     "Equation 4.6."),
                    (r"\delta_{ij}=1\ (i=j),\ 0\ (i\ne j);\qquad 2(1+\nu)G=E",
                     "Delta i j is the Kronecker delta: one if i equals j, otherwise zero. The sum of sigma k k is "
                     "the sum of the three normal stresses. And two times one plus nu, times G, is just Young's "
                     "modulus E."),
                    (r"\text{check: }\sigma_{xx}=\sigma:\ \varepsilon_{xx}=\frac{(1+\nu)\sigma-\nu\sigma}{E}=\frac\sigma E,"
                     r"\quad \varepsilon_{yy}=-\frac{\nu\sigma}{E}",
                     "Quick check, worked in the guide. A uniaxial stress sigma gives epsilon x x equals sigma over E, "
                     "and epsilon y y equals minus nu sigma over E. The familiar results. Good.")],
                   kind="thesis")
        self.board("Eqs 4.7–4.8: pulling G out of each horizontal plane",
                   [(r"U=\iiint\sum_{i,j}\tfrac12\sigma_{ij}\,\frac{(1+\nu)\sigma_{ij}-\nu\delta_{ij}\sum_k\sigma_{kk}}"
                     r"{2(1+\nu)G}\,dx\,dy\,dz", "Substitute Equation 4.6 into 4.5 to get the energy in terms of "
                     "stresses only. That's Equation 4.7."),
                    (r"G=G(z)\ \Rightarrow\ \text{constant over each }x\text{–}y\text{ plane}",
                     "Now the trick promised in Section 1. G varies with depth only, so on each horizontal plane it is "
                     "a constant, and it can be pulled outside the x y integrals."),
                    (r"U=\int_0^\infty\frac1G\,u_\sigma\,dz,\qquad u_\sigma=\iint\sum_{i,j}\tfrac12\sigma_{ij}\,"
                     r"\frac{(1+\nu)\sigma_{ij}-\nu\delta_{ij}\sum_k\sigma_{kk}}{2(1+\nu)}\,dx\,dy",
                     "That gives Equation 4.8. U is the integral over depth of one over G, times u sigma.")],
                   kind="thesis")
        self.header("4.1 What u_σ means (guide p. 71)")
        self.tag("interpretation")
        col = soil_column(x=-3.6, top=2.2, depth=4.4, width=2.8, alpha=0.6)
        sl = Rectangle(width=2.8, height=0.25, stroke_color=GOLD, stroke_width=4, fill_opacity=0).move_to(
            [-3.6, 0.4, 0])
        zl = Tex_(r"z", size=28, color=GOLD).next_to(sl, LEFT, buff=0.15)
        self.play(FadeIn(col), Create(sl), FadeIn(zl), run_time=0.9)
        pts = bullets(["**u_σ(z)**: the stress-based energy of the plane at depth z: what it would store under its "
                       "**actual stresses** if its G were **1**.",
                       "The **real** energy per unit depth is **u_σ/G**.",
                       "For given stresses a **soft** layer stores **more** energy, because it strains more."],
                      width_chars=40, size=24).move_to([2.4, 0.4, 0])
        for i, ln in enumerate(["u sigma of z is the stress-based energy of the horizontal plane at depth z: the "
                                "strain energy per unit depth that the plane would store, under its actual stresses, "
                                "if its shear modulus were one.",
                                "The real energy per unit depth is u sigma divided by G.",
                                "So, for the same stresses, a soft layer stores more energy, because it strains "
                                "more. Notice the one over G. It's going to matter a lot."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.play(sl.animate.shift(DOWN * 2.6), zl.animate.shift(DOWN * 2.6), run_time=1.6)
        self.check("Under the same stresses, which layer stores more strain energy?",
                   options=["The stiff layer", "The soft layer", "Both the same", "It depends only on ν"], correct=1,
                   explanation=["The soft one. Its energy per unit depth is u sigma over G, and a smaller G means a "
                                "bigger strain for the same stress."])
        self.recap(["Eq 4.5: U = ∭ Σ ½σᵢⱼεᵢⱼ dV.",
                    "Eq 4.6: Hooke's law, ε from σ, with E = 2(1 + ν)G.",
                    "Eq 4.8: G(z) is constant on each plane, so U = ∫ u_σ/G dz.",
                    "u_σ: plane energy if G were 1; soft layers store more."],
                   next_up="Set U₁ = U₂ and see what assumption we need.")


# =====================================================================================
class S07_StressBased(C4Base):
    SECTION = "4.1 Eqs 4.9-4.14: the stress-based route, Propositions 1a and 1b"

    def construct(self):
        self.hook("We have an exact equation with one tiny problem: it contains the very thing we're looking for.",
                  ["Setting the two energies equal gives an exact equation.",
                   "Lovely. Except it secretly contains the answer we're trying to find.",
                   "To escape the circle, we'll need an assumption. Watch which one."])
        self.section("Section 7", "The stress-based route: springs in series",
                     "thesis Eqs 4.9–4.14 · Propositions 1a and 1b · guide pages 72 to 73")
        self.board("Eqs 4.9–4.11: setting the energies equal",
                   [(r"U_1=\int_0^\infty\frac1G\,(u_\sigma)_1\,dz", "For the real soil, G stays inside the integral. "
                     "Equation 4.9."),
                    (r"U_2=\frac1{G_{eq}}\int_0^\infty(u_\sigma)_2\,dz", "For the uniform soil, G eq is a constant and "
                     "comes outside. Equation 4.10."),
                    (r"\frac1{G_{eq}}\int_0^\infty(u_\sigma)_2\,dz=\int_0^\infty\frac1G\,(u_\sigma)_1\,dz",
                     "Work-equivalence says U one equals U two. That's Equation 4.11. It's exact."),
                    (r"(u_\sigma)_2\ \text{belongs to the unknown }H_2\ \Rightarrow\ \text{need an assumption}",
                     "But it isn't useful yet. u sigma two belongs to the unknown equivalent half-space, so we can't "
                     "find G eq without a further assumption.")],
                   kind="thesis")
        self.definition("Proposition 1a",
                        "The integral of u_σ over depth is equal for any work-equivalent half-space.",
                        formula=r"\int_0^\infty(u_\sigma)_1\,dz=\int_0^\infty(u_\sigma)_2\,dz",
                        spoken="Proposition 1a. The integral of u sigma over depth is equal for any work-equivalent "
                               "half-spaces.",
                        note="An assumption, to be tested with 3DFE in Section 12 (guide p. 72).")
        self.board("Eqs 4.12–4.14: the weighted harmonic mean",
                   [(r"\frac1{G_{eq}}\int_0^\infty u_\sigma\,dz=\int_0^\infty\frac1G\,u_\sigma\,dz",
                     "Under Proposition 1a, Equation 4.11 simplifies to 4.12. Now everything refers to the real soil, "
                     "so we can drop the subscript one."),
                    (r"\frac1{G_{eq}}=\int_0^\infty\frac1G\,\frac{u_\sigma}{\int_0^\infty u_\sigma\,dz}\,dz"
                     r"=\int_0^\infty\frac1G\,w_\sigma\,d\tilde z", "Divide both sides by the integral of u sigma. "
                     "That's Equation 4.13."),
                    (r"w_\sigma=\frac{u_\sigma}{\int_0^\infty u_\sigma\,d\tilde z}", "with the stress-based weight "
                     "function w sigma, Equation 4.14."),
                    (r"dz=D\,d\tilde z:\ D\ \text{appears top and bottom and cancels}", "Switching from d z to d z "
                     "tilde is harmless: d z is D d z tilde, so D appears once on top and once underneath, and "
                     "cancels.")],
                   kind="thesis")
        self.definition("Proposition 1b",
                        "w_σ is invariant to G: it does not depend on the G profile.",
                        spoken="Proposition 1b. w sigma is invariant to G. It does not depend on the G profile.",
                        note="Then there is one unique w_σ for each ν: compute it once, from a uniform half-space, "
                             "and reuse it for every profile (guide p. 72).")
        self.header("4.1 What Eq. 4.13 is saying")
        self.tag("interpretation")
        e = Tex_(r"\frac1{G_{eq}}=\int_0^\infty\frac1G\,w_\sigma\,d\tilde z,\qquad w_\sigma\ge0,\quad"
                 r"\int_0^\infty w_\sigma\,d\tilde z=1", size=40).move_to([0, 2.0, 0])
        self.play(Write(e), run_time=1.5)
        pts = bullets(["Like a probability density, w_σ is **non-negative** and **adds up to 1**.",
                       "So **1/G_eq is the weighted average of 1/G**.",
                       "G_eq is the **weighted harmonic mean** of G: the planes act like **springs in series**."],
                      width_chars=64, size=26).next_to(e, DOWN, buff=0.6)
        for i, ln in enumerate(["Look at it. Like a probability density, w sigma is never negative and adds up to "
                                "one.",
                                "So one over G eq is simply the weighted average of one over G.",
                                "In other words, G eq is the weighted harmonic mean of G: what you get by treating "
                                "the horizontal planes as springs in series."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Why do horizontal planes act like springs in SERIES?",
                 ["Stack a soft layer on a stiff one and press on top: **both carry the same force**.",
                  "Each compresses by force × flexibility, so **flexibilities add: 1/K = 1/K₁ + 1/K₂**.",
                  "Averaging 1/G is the continuous version. The soft layer dominates: **a chain is as weak as its "
                  "weakest link** (guide p. 73)."])
        self.header("4.1 Springs in series, animated")
        self.tag("background")
        ss = series_springs([-3.0, 2.4, 0], n=2, length=3.6, colors=[RED, ACCENT], widths=[0.32, 0.16])
        top = Line([-3.6, 2.4, 0], [-2.4, 2.4, 0], color=INK, stroke_width=6)
        f = Arrow([-3.0, 3.3, 0], [-3.0, 2.5, 0], buff=0, color=GOLD, stroke_width=6)
        fl = Tex_(r"F", size=32, color=GOLD).next_to(f, RIGHT, buff=0.1)
        sl = VGroup(T("soft  G = 10", size=22, color=RED).move_to([-0.9, 1.5, 0]),
                    T("stiff  G = 40", size=22, color=ACCENT).move_to([-0.9, -0.3, 0]))
        self.play(FadeIn(ss), FadeIn(top), GrowArrow(f), FadeIn(fl), FadeIn(sl), run_time=1.0)
        self.say("Here are two springs in series: a soft one on top of a stiff one. Push on the top with force F.")
        self.play(ss[0].animate.stretch(0.6, 1, about_edge=UP), run_time=1.0)
        self.say("Both carry the same force. The soft spring squashes a lot, the stiff one hardly at all. So the "
                 "total squash, and therefore the stiffness, is ruled by the soft spring.")
        ex = Tex_(r"\frac1{G_{eq}}=\frac{0.5}{10}+\frac{0.5}{40}\ \Rightarrow\ G_{eq}=16\ \text{MPa}", size=38,
                  color=RED).move_to([3.2, 1.2, 0])
        ex2 = Tex_(r"\text{parallel (arithmetic): }0.5\times10+0.5\times40=25\ \text{MPa}", size=32,
                   color=ACCENT).move_to([3.2, 0.0, 0])
        exl = T("worked example, equal weights 0.5 (illustration, guide p. 73)", size=20, color=MUTED).move_to(
            [3.2, 2.2, 0])
        self.play(FadeIn(exl), run_time=0.4)
        self.say("A number. Two layers with equal weights of a half: G of 10 and G of 40. The series, harmonic "
                 "average is one over, a half over ten plus a half over forty: 16 megapascals. Close to the soft "
                 "layer.", Write(ex))
        self.say("The parallel, arithmetic average, which we'll meet next, is 25.", Write(ex2))
        amhm = self.box("background", "**AM–HM inequality:** for equal weights the arithmetic mean always exceeds "
                        "the harmonic mean, except when all values are equal (uniform soil).", width_chars=34,
                        size=22, title="Background (guide p. 73)")
        amhm.move_to([3.2, -1.8, 0])
        self.play(FadeIn(amhm), run_time=0.7)
        self.say("And that's always true. The arithmetic mean is always at least the harmonic mean: the AM-HM "
                 "inequality. They're equal only in uniform soil.")
        self.clear_stage()
        self.why("But in the stress-based picture, why does each plane add settlement in proportion to 1/G?",
                 ["Proposition 1b fixes the **stress pattern** whatever G does.",
                  "Fixed stresses ⇒ the strain in each plane is stress ÷ G.",
                  "So each plane contributes energy, and settlement, in proportion to its **flexibility 1/G**."])
        self.check("Two layers, equal weights, G = 20 and G = 80 MPa. What is the series (harmonic) average?",
                   options=["32 MPa", "40 MPa", "50 MPa", "64 MPa"], correct=0,
                   explanation=["Thirty-two. One over G eq is a half over twenty plus a half over eighty, which is "
                                "0.03125, so G eq is 32 megapascals. The arithmetic mean would be 50."])
        self.recap(["Eq 4.11: exact, but contains the unknown (u_σ)₂.",
                    "Prop 1a: ∫u_σ dz is equal for work-equivalent half-spaces.",
                    "Eqs 4.13–4.14: 1/G_eq = ∫ (1/G) w_σ dz̃.",
                    "Prop 1b: w_σ doesn't depend on G ⇒ one weight per ν.",
                    "Result: weighted harmonic mean, springs in series (16 vs 25 MPa)."],
                   next_up="Mayne and Poulos is secretly this method.")


# =====================================================================================
class S08_MayneAsStress(C4Base):
    SECTION = "4.1 Eq. 4.15: Mayne & Poulos as a stress-based method"

    def construct(self):
        self.hook("Plot twist: Mayne and Poulos were using Proposition 1 all along. They just never said so.",
                  ["Remember G mayne from Section 3?",
                   "Rearrange it a little, and it turns into our stress-based formula, exactly.",
                   "Which means it carries those hidden assumptions. And then some."])
        self.section("Section 8", "Mayne & Poulos is a stress-based method", "thesis Eq. 4.15 · guide page 73")
        self.board("Eq. 4.15: G_mayne in the form of Eq. 4.13",
                   [(r"G_{\text{mayne}}=\frac{1-\nu^2}{\int_0^\infty\frac1G(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z}",
                     "Start from G mayne, Equation 4.3."),
                    (r"\frac1{G_{\text{mayne}}}=\int_0^\infty\frac1G\,w_{\text{mayne}}\,d\tilde z,\qquad "
                     r"w_{\text{mayne}}=\frac{\tilde\sigma_z-2\nu\tilde\sigma_r}{1-\nu^2}",
                     "Take its reciprocal, and divide the integrand by one minus nu squared."),
                    (r"1-\nu^2=\int_0^\infty(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z\ \Rightarrow\ "
                     r"\int_0^\infty w_{\text{mayne}}\,d\tilde z=1",
                     "And the last relation, the uniform-soil check of Section 3, shows that w mayne adds up to one."),
                    (r"\text{same form as }\ \frac1{G_{eq}}=\int\frac1G\,w_\sigma\,d\tilde z",
                     "So w mayne has exactly the form of w sigma: a fixed, normalised weight applied to one over G.")],
                   kind="thesis")
        self.header("4.1 What Mayne & Poulos assume (guide p. 73)")
        self.tag("thesis")
        p1 = self.box("thesis", "Their method **implicitly assumes Propositions 1a and 1b** are approximately true.",
                      width_chars=52, size=26, title="Conclusion 1")
        p1.move_to([0, 1.8, 0])
        self.play(FadeIn(p1), run_time=0.8)
        self.say("So the method of Mayne and Poulos implicitly assumes that Propositions 1a and 1b are approximately "
                 "true.")
        p2 = self.box("thesis", "In fact it assumes **more**: the normalised stresses are always the **Boussinesq** "
                      "ones, whatever G is. Work-equivalent half-spaces have the same load, so the same q_z, so "
                      "**identical stresses**: (u_σ)₁ = (u_σ)₂ **plane by plane**.", width_chars=52, size=24,
                      title="Conclusion 2")
        p2.next_to(p1, DOWN, buff=0.4)
        self.play(FadeIn(p2), run_time=0.8)
        self.say("In fact it assumes more. Their derivation takes the normalised stresses to be unchanged by G: always "
                 "the Boussinesq ones. Work-equivalent half-spaces carry the same load for the same displacement, so "
                 "they have the same average contact stress q z. Identical normalised stresses times identical q z "
                 "give identical stresses. So u sigma is the same in both, plane by plane.")
        self.clear_stage()
        self.header("4.1 Which assumption is stronger?")
        self.tag("interpretation")
        big = Ellipse(width=8.0, height=4.4, color=ACCENT, stroke_width=4).move_to([0, -0.3, 0])
        small = Ellipse(width=4.2, height=2.2, color=GOLD, stroke_width=4, fill_color=GOLD,
                        fill_opacity=0.15).move_to([0, -0.6, 0])
        bl = T("Proposition 1a: equal ∫u_σ dz", size=24, color=ACCENT).move_to([0, 1.3, 0])
        sl = T("stress-distribution invariance", size=22, color=GOLD).move_to(small)
        self.play(Create(big), FadeIn(bl), run_time=0.8)
        self.say("Think of the possibilities as sets. The big set: all cases where the total, integrated u sigma is "
                 "the same. That's Proposition 1a.")
        self.play(Create(small), FadeIn(sl), run_time=0.8)
        self.say("Inside it sits a smaller set: cases where u sigma is the same at every depth, because the whole "
                 "stress distribution is unchanged. That's what Mayne and Poulos assume.")
        self.say("Equal at every depth certainly implies equal in total. But equal in total doesn't imply equal at "
                 "every depth. So stress-distribution invariance is the stronger assumption (guide p. 73).")
        self.check("Mayne & Poulos assume the stresses are Boussinesq-based whatever G is. Which proposition does "
                   "that guarantee?",
                   options=["Only 2a", "1a", "Neither", "Only 2b"], correct=1,
                   explanation=["1a. Identical stresses plane by plane give identical u sigma at every depth, so the "
                                "integrals are equal too. The reverse isn't guaranteed."])
        self.recap(["Eq 4.15: 1/G_mayne = ∫ (1/G) w_mayne dz̃, w_mayne = (σ̃_z − 2νσ̃_r)/(1 − ν²).",
                    "w_mayne adds up to 1: same form as w_σ.",
                    "So Mayne & Poulos assume Props 1a and 1b, approximately.",
                    "They actually assume more: stress-distribution invariance."],
                   next_up="Now run the argument the other way round, with strains.")


# =====================================================================================
class S09_StrainBased(C4Base):
    SECTION = "4.1 Eqs 4.16-4.26: the strain-based route, Propositions 2a and 2b"

    def construct(self):
        self.hook("Write the same energy with strains instead of stresses, and the soft-layer rule flips upside down.",
                  ["Here's a neat symmetry.",
                   "Write the energy using strains instead of stresses, and G jumps from the bottom of the fraction "
                   "to the top.",
                   "And suddenly the stiff layers are in charge."])
        self.section("Section 9", "The strain-based route: springs in parallel",
                     "thesis Eqs 4.16–4.26 · Propositions 2a and 2b · guide pages 73 to 75")
        self.board("Eqs 4.16–4.18: energy from strains",
                   [(r"\sigma_{ij}=2G\Big(\frac{\nu}{1-2\nu}\,\delta_{ij}\sum_k\varepsilon_{kk}+\varepsilon_{ij}\Big)",
                     "Hooke's law, written as stress from strain. Equation 4.16. The sum of epsilon k k is the "
                     "volumetric strain. It's just Equation 4.6 solved for the stresses, and two G nu over one minus "
                     "two nu is Lamé's constant lambda."),
                    (r"U=\iiint\sum_{i,j}\tfrac12\varepsilon_{ij}\,2G\Big(\frac{\nu}{1-2\nu}\delta_{ij}\sum_k"
                     r"\varepsilon_{kk}+\varepsilon_{ij}\Big)dx\,dy\,dz", "Put it into Equation 4.5: that's "
                     "Equation 4.17."),
                    (r"U=\int_0^\infty G\,u_\varepsilon\,dz,\quad u_\varepsilon=\iint\sum_{i,j}\tfrac12\varepsilon_{ij}"
                     r"\Big(\frac{2\nu}{1-2\nu}\delta_{ij}\sum_k\varepsilon_{kk}+2\varepsilon_{ij}\Big)dx\,dy",
                     "G varies with depth only, so it comes out of each plane integral, now as a multiplier. "
                     "Equation 4.18.")],
                   kind="thesis")
        self.header("4.1 What u_ε means (guide p. 74)")
        self.tag("interpretation")
        pts = bullets(["**u_ε(z)**: the strain-based energy of the plane at depth z: what it would store under its "
                       "**actual strains** if its G were **1**.",
                       "Real energy per unit depth: **G·u_ε**.",
                       "For given strains a **stiff** layer stores **more** energy: G now **multiplies**."],
                      width_chars=62, size=26)
        for i, ln in enumerate(["u epsilon is the strain-based energy of the plane at depth z: what it would store, "
                                "under its actual strains, if its shear modulus were one.",
                                "The real energy per unit depth is G times u epsilon.",
                                "So for a given set of strains, a stiff layer stores more energy. G multiplies "
                                "instead of dividing. Mirror image of Section 7."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Eqs 4.19–4.24: the weighted arithmetic mean",
                   [(r"U_1=\int_0^\infty G\,(u_\varepsilon)_1\,dz,\qquad U_2=G_{eq}\int_0^\infty(u_\varepsilon)_2\,dz",
                     "The two energies follow as before: Equations 4.19 and 4.20."),
                    (r"G_{eq}\int_0^\infty(u_\varepsilon)_2\,dz=\int_0^\infty G\,(u_\varepsilon)_1\,dz",
                     "Work-equivalence gives Equation 4.21. Exact, but again containing the unknown."),
                    (r"\text{Prop. 2a: }\int_0^\infty u_\varepsilon\,dz\ \text{equal for work-equivalent half-spaces}",
                     "Proposition 2a: the integral of u epsilon is equal for any work-equivalent half-spaces. That "
                     "simplifies it to Equation 4.22."),
                    (r"G_{eq}=\int_0^\infty G\,w_\varepsilon\,d\tilde z,\qquad w_\varepsilon=\frac{u_\varepsilon}"
                     r"{\int_0^\infty u_\varepsilon\,d\tilde z}", "Divide through, and you get Equations 4.23 and "
                     "4.24, with the strain-based weight w epsilon."),
                    (r"\text{Prop. 2b: }w_\varepsilon\ \text{invariant to }G", "And Proposition 2b: w epsilon doesn't "
                     "depend on G. Then G eq is the weighted arithmetic mean of G.")],
                   kind="thesis")
        self.header("4.1 Springs in parallel, animated")
        self.tag("background")
        ps = parallel_springs([-3.0, 1.8, 0], n=2, length=2.6, gap=1.6, colors=[RED, ACCENT], widths=[0.3, 0.14])
        f = Arrow([-3.0, 3.0, 0], [-3.0, 1.9, 0], buff=0, color=GOLD, stroke_width=6)
        lab = VGroup(T("soft", size=22, color=RED).next_to(ps, LEFT, buff=0.2).shift(DOWN * 0.3),
                     T("stiff", size=22, color=ACCENT).next_to(ps, RIGHT, buff=0.2).shift(DOWN * 0.3))
        self.play(FadeIn(ps), GrowArrow(f), FadeIn(lab), run_time=1.0)
        self.say("Now springs in parallel. They share one displacement, and their stiffnesses add.")
        self.play(ps[0].animate.shift(DOWN * 0.3), run_time=0.8)
        self.say("Push the plate down: both springs stretch by the same amount. The stiff one pushes back hardest, so "
                 "it dominates.")
        cmp_ = table([["", "Series (stress-based)", "Parallel (strain-based)"],
                      ["Fixed when G changes", "stress pattern (Prop 1b)", "strain pattern (Prop 2b)"],
                      ["Each plane adds energy ∝", "1/G", "G"],
                      ["Average of G", "harmonic", "arithmetic"],
                      ["Who dominates", "soft layers", "stiff layers"],
                      ["Published method", "Mayne & Poulos", "Gao et al."]],
                     [3.2, 3.0, 3.0], size=20).move_to([2.5, -0.4, 0])
        self.play(FadeIn(cmp_), run_time=1.0)
        self.say("Here's the whole comparison. Which picture is right depends on one question: when G changes, do "
                 "the stresses stay put, or do the strains?")
        self.clear_stage()
        self.board("Eqs 4.25–4.26: Gao et al. is strain-based",
                   [(r"G_{\text{gao}}=\int_0^\infty G\,\frac{dI_0}{d\tilde z}\,d\tilde z=\int_0^\infty G\,w_{\text{gao}}"
                     r"\,d\tilde z", "G gao from Equation 4.4 fits Equation 4.23 directly. That's Equation 4.25."),
                    (r"w_{\text{gao}}=\frac{dI_0}{d\tilde z}", "with w gao the derivative of I nought: Equation "
                     "4.26."),
                    (r"\text{correction: the thesis prints }dz;\ \text{it must be }d\tilde z",
                     "A small correction, noted in the guide. The thesis writes d z here. It must be the derivative "
                     "with respect to the normalised depth z tilde; only then does w gao add up to one, because I "
                     "nought rises from zero to one."),
                    (r"\Rightarrow\ \text{Gao et al. implicitly assume Props 2a and 2b}",
                     "So Gao and colleagues implicitly assume Propositions 2a and 2b are approximately true.")],
                   kind="thesis")
        self.why("A perturbation method sounds neutral. Why would it be strain-based, and err on the STIFF side?",
                 ["A first-order perturbation **keeps the displacement field** of the uniform body and only changes "
                  "the moduli: a **fixed w_ε**.",
                  "**Minimum potential energy:** for a prescribed displacement, the true field stores the **least** "
                  "energy of all compatible fields. Any assumed field **overestimates** the stiffness.",
                  "The mirror theorem (**minimum complementary energy**) makes an assumed stress field err **soft**. "
                  "So: Gao too stiff, Mayne & Poulos too soft? 3DFE will tell (guide p. 75)."],
                 kind="BUT HOW?")
        self.header("4.1 One family of methods (guide p. 75)")
        self.tag("thesis")
        fam = self.box("thesis", "Finding a work-equivalent homogeneous half-space means taking a **weighted average "
                       "of G**: planes in **series** if w_σ is invariant, in **parallel** if w_ε is invariant. Both "
                       "published methods belong to **one family of weighted shear modulus methods**; they differ "
                       "only in **how the weights are applied**.", width_chars=58, size=26,
                       title="Summary of the framework")
        self.play(FadeIn(fam), run_time=0.8)
        self.say("So here's the summary. Finding a work-equivalent uniform soil means taking a weighted average of G: "
                 "with the planes in series if the stress weight is invariant, in parallel if the strain weight is.")
        self.say("Despite different derivations, both published methods belong to one family: weighted shear modulus "
                 "methods. They differ only in how the weights are applied. Next: 3D finite elements decide which "
                 "assumptions hold.")
        self.check("In the strain-based picture, which layer dominates G_eq?",
                   options=["The softest", "The stiffest", "The deepest", "The thinnest"], correct=1,
                   explanation=["The stiffest. With the strain pattern fixed, each plane adds energy in proportion "
                                "to G, like springs in parallel."])
        self.recap(["Eq 4.18: U = ∫ G u_ε dz; stiff layers store more under given strains.",
                    "Props 2a and 2b ⇒ G_eq = ∫ G w_ε dz̃: arithmetic mean, springs in parallel.",
                    "Eqs 4.25–4.26: Gao et al. = strain-based (dz̃, not dz).",
                    "Energy theorems: assumed displacements err stiff, assumed stresses err soft.",
                    "One family: weighted shear modulus methods."],
                   next_up="The 3D finite element test.")
