"""Part I, Chapter 6 (scenes 6-10): p-y curves as rescaled stress-strain curves (Eqs 6.3-6.5), other scaling
relationships and why they don't fit caissons, the stress and strain invariants q and eps_q (Eqs 6.6-6.7), the
triaxial and simple-shear conversions (Appendix A.2), and the 3D soil law of the thesis (Eq. 6.8).

Source: guide pp. 94-97 (thesis Sections 6.1-6.2, Eqs 6.3-6.8, Fig. 6.1). Derivations marked "worked here" are
written out in the guide; the rotated-axes demonstration is added in this course."""
from ch06_common import *  # noqa: F401,F403


# =====================================================================================
class S06_PyCurves(C6Base):
    SECTION = "6.1 Eqs 6.3–6.5: spring curves are rescaled soil curves"

    def construct(self):
        self.hook("A pile spring and a lab sample. Same curve, different axes?",
                  ["Pile engineers have used non-linear springs for decades: p-y curves.",
                   "In 1999, Bransby noticed something remarkable about them.",
                   "Stretch the axes of a lab stress–strain curve the right way, and you get the spring curve. "
                   "Let's see how, and why."])
        self.section("Section 6", "p-y curves: rescaled soil curves", "thesis Eqs 6.3–6.5 (Bransby 1999) · "
                     "guide p. 94")
        self.header("6.1 · The p-y method (guide p. 94)")
        self.tag("thesis")
        pile = Rectangle(width=0.35, height=4.0, fill_color=STEEL, fill_opacity=1, stroke_width=0
                         ).move_to(LEFT * 4.2 + DOWN * 0.4)
        gl = ground6(width=4.5, top=1.6, depth=3.8, x0=-4.2)
        sprs = VGroup(*[spring([-4.02, 1.2 - 0.6 * k, 0], [-2.6, 1.2 - 0.6 * k, 0], coils=5, width=0.12,
                               color=GOLD) for k in range(6)])
        self.play(FadeIn(gl), FadeIn(pile), run_time=0.8)
        self.play(LaggedStart(*[Create(s) for s in sprs], lag_ratio=0.15), run_time=1.5)
        pts = bullets(["A **Winkler model** (API 2002; DNV 2013): the soil is a column of **independent springs** "
                       "along the pile.",
                       "Each gives the lateral reaction **p** (force per metre of pile) as a **non-linear elastic** "
                       "function of the local lateral displacement **y**.",
                       "The p-y curve **stands in for** the soil's non-linear stress–strain behaviour.",
                       "Numerical studies (Bransby 1999; Zhang & Andersen 2017): it is in fact a **scaled copy** "
                       "of a soil element's stress–strain curve."], width_chars=46, size=23).move_to(RIGHT * 2.3)
        for i, ln in enumerate(["The p-y method for laterally loaded piles, in the API and DNV codes, is a Winkler "
                                "model: the soil is a column of independent springs along the pile.",
                                "Each spring gives the lateral soil reaction p, a force per metre of pile, as a "
                                "non-linear elastic function of the local lateral displacement y.",
                                "So the p-y curve stands in for the soil's non-linear stress–strain behaviour.",
                                "And numerical studies, by Bransby in 1999 and Zhang and Andersen in 2017, found that "
                                "it is in fact a scaled copy of the stress–strain curve of a soil element."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.1 · Bransby's experiment (guide p. 94)")
        self.tag("thesis")
        sl = VGroup(Circle(radius=0.6, color=STEEL, fill_opacity=1),
                    *[Circle(radius=0.6 + 0.45 * k, color=SOIL, stroke_opacity=0.6) for k in range(1, 5)]
                    ).move_to(LEFT * 3.5)
        self.play(FadeIn(sl), run_time=0.8)
        self.say("Bransby made the discovery with plane-strain finite element analyses of a slice of a laterally "
                 "loaded pile. Plane strain means the slice deforms only in its own horizontal plane: a fair model of "
                 "a slice of a long pile, far from its ends.")
        self.play(sl[0].animate.shift(RIGHT * 0.25), run_time=1.0)
        self.play(sl[0].animate.shift(LEFT * 0.25), run_time=0.6)
        self.clear_stage()
        self.board("Eqs 6.3–6.5 (Bransby 1999)",
                   [(r"q=a\,\varepsilon_q^{\,b}\qquad(6.3)",
                     "His soil followed a power law, which answers: what stress does a given strain produce? q, the "
                     "deviatoric stress, equals a times epsilon q to the power b. a in kilopascals, b dimensionless."),
                    (r"\frac{q}{\varepsilon_q}=a\,\varepsilon_q^{\,b-1}\ \downarrow\ \text{with strain if }b<1",
                     "Worked here: the secant stiffness, q over epsilon q, is a epsilon q to the b minus one, which "
                     "falls with strain when b is less than one. Unlike Equation 6.2, the power law has no "
                     "small-strain plateau."),
                    (r"\frac{y}{D}=\beta\,\varepsilon_q\qquad(6.4)",
                     "Then the discovery. The p-y response is identical to the stress–strain relationship once the "
                     "normalised displacement y over D is suitably scaled: y over D equals beta times epsilon q. This "
                     "answers: which strain corresponds to a given displacement?"),
                    (r"\frac{p}{D}=q\quad\text{(reaction per metre / width = an average stress)}",
                     "Combine that with the assumed relationship p over D equals q. The reaction per metre, divided "
                     "by the width, is an average stress."),
                    (r"\varepsilon_q=\frac{y/D}{\beta}\ \Rightarrow\ \frac{p}{D}=a\Big(\frac{y}{D}\,\frac{1}{\beta}"
                     r"\Big)^{b}\qquad(6.5)",
                     "Worked here: from 6.4, epsilon q is y over D divided by beta. Substitute into 6.3: p over D "
                     "equals a times y over D over beta, to the b. That's Equation 6.5.")],
                   kind="thesis")
        self.box_c = self.box("thesis", "**So what?** Site-specific p-y curves can be generated **directly from "
                              "laboratory stress–strain data** (guide p. 94).", width_chars=60, size=26)
        self.play(FadeIn(self.box_c), run_time=0.6)
        self.say("And that's the punchline: site-specific p-y curves can be generated directly from laboratory "
                 "stress–strain data. No new parameters. Just a change of variables.")
        self.clear_stage()
        self.header("6.1 · The same curve, two pairs of axes (illustration)")
        self.tag("illustration")
        A1 = lin_axes((0, 0.01, 0.005), (0, 1.2, 0.4), x_length=4.6, y_length=3.0, xlab=r"\varepsilon_q",
                      ylab=r"q/q_{\text{ref}}", x_numbers=False).move_to(LEFT * 3.3 + DOWN * 0.3)
        A2 = lin_axes((0, 0.005, 0.0025), (0, 1.2, 0.4), x_length=4.6, y_length=3.0, xlab=r"y/D",
                      ylab=r"(p/D)/q_{\text{ref}}", x_numbers=False).move_to(RIGHT * 3.3 + DOWN * 0.3)
        f = lambda e: (e / 0.01) ** 0.5
        c1 = A1[0].plot(lambda e: f(e), x_range=[0, 0.01, 0.0001], color=ACCENT, stroke_width=5)
        c2 = A2[0].plot(lambda yd: f(yd / 0.5), x_range=[0, 0.005, 0.00005], color=GOLD, stroke_width=5)
        arr = Arrow(LEFT * 0.7, RIGHT * 0.7, color=INK).move_to(UP * 0.2)
        al = MathTex(r"\frac{y}{D}=\beta\,\varepsilon_q", font_size=30, color=INK).next_to(arr, UP, buff=0.1)
        self.play(Create(A1), Create(c1), run_time=1.2)
        self.say("Left: a soil element's stress–strain curve from the lab, here a power law with b of a half.")
        self.play(GrowArrow(arr), FadeIn(al), Create(A2), run_time=1.0)
        self.play(TransformFromCopy(c1, c2), run_time=1.5)
        self.say("Right: the spring curve. Same shape. The strain axis has been squeezed by beta, here a half, and the "
                 "stress axis is now reaction per metre over width. One curve, two pairs of axes.")
        self.clear_stage()
        self.board("Worked example (guide p. 94, illustration)",
                   [(r"q=100\ \text{kPa at }\varepsilon_q=0.002,\qquad \beta=0.5\ \text{(Eq. 6.4 form)}",
                     "A lab test gives q of a hundred kilopascals at epsilon q of 0.002, and beta is 0.5 in the form "
                     "of Equation 6.4."),
                    (r"\frac{y}{D}=0.5\times0.002=0.001",
                     "Then y over D is 0.5 times 0.002, which is 0.001."),
                    (r"D=2\ \text{m}:\ y=2\ \text{mm},\qquad p=100\ \text{kPa}\times2\ \text{m}=200\ \text{kN/m}",
                     "So a two metre pile displaced by two millimetres has p equals a hundred kilopascals times two "
                     "metres: two hundred kilonewtons per metre.")],
                   kind="worked")
        self.why("But WHY should a whole slab of soil around a pile behave like one little lab sample?",
                 ["For a fixed soil law, a slice of diameter D displaced by y makes a strain field that depends only "
                  "on **y/D** and on **position measured in diameters**.",
                  "If the **pattern** of deformation keeps roughly the same shape as y grows, a **representative "
                  "strain** in the soil that matters is **proportional to y/D**,",
                  "and the reaction per unit width is proportional to a **representative stress**.",
                  "So the load–displacement curve is the stress–strain curve **with both axes rescaled**. The same "
                  "idea underlies Bolton's **mobilisable strength design** for shallow foundations (guide p. 94, "
                  "background)."],
                 kind="BUT WHY?")
        self.check("A power-law soil has b = 0.5. Its secant stiffness q/ε_q at ε_q = 0.004, compared with ε_q = 0.001, "
                   "is...",
                   options=["4 times larger", "the same", "half", "a quarter"], correct=2,
                   explanation=["q/ε_q = a ε_q^(b−1) = a ε_q^(−0.5).",
                                "Four times the strain: (4)^(−0.5) = 0.5, so half the stiffness."])
        self.recap(["p-y springs: lateral reaction per metre p against displacement y, non-linear elastic.",
                    "Bransby (1999): q = a ε_q^b, y/D = β ε_q and p/D = q give p/D = a(y/(Dβ))^b.",
                    "So spring curves are lab curves with rescaled axes.",
                    "Reason: a fixed deformation pattern makes strain ∝ y/D and stress ∝ p/D."],
                   next_up="Other scalings exist. Why can't the thesis just borrow one?")


# =====================================================================================
class S07_OtherScalings(C6Base):
    SECTION = "6.1 Other scalings, and why caissons need their own"

    def construct(self):
        self.hook("If scalings already exist, why derive new ones?",
                  ["Bransby's isn't the only scaling in the literature.",
                   "But a caisson is not a slice of a long pile. Let's see what goes wrong if we pretend it is.",
                   "And there's a nasty trap with beta that catches a lot of people."])
        self.section("Section 7", "Other scalings, and the caisson gap", "guide pp. 94–95 · thesis Section 6.1")
        self.header("6.1 · Other scaling relationships (guide p. 95)")
        self.tag("thesis")
        sc = bullets(["**Zhang & Andersen (2017):** 3DFE of a pile slice in elasto-plastic soil: p/p_u = τ/s_u and "
                      "y/D = ξ₁γ_e + ξ₂γ_p.",
                      "The **force** axis is scaled by **strength**; the **elastic** and **plastic** parts of strain "
                      "are scaled **separately**.",
                      "**Atkinson (2000):** lab stress–strain curves related to field load–settlement curves of "
                      "**surface foundations**.",
                      "**Osman et al. (2007):** a soil element related to a surface foundation on **Tresca** soil "
                      "in 3DFE."], width_chars=70, size=24)
        for i, ln in enumerate(["Zhang and Andersen, in 2017, used 3D finite elements of a pile slice in "
                                "elasto-plastic soil. They scaled p over p u to tau over s u, and y over D to xi one "
                                "times the elastic shear strain plus xi two times the plastic shear strain.",
                                "Here p u is the maximum value of p, and s u the undrained shear strength. So the force "
                                "axis is scaled by strength, and the elastic and plastic parts of strain are scaled "
                                "separately.",
                                "Scaling isn't only for piles or only for computers. Atkinson, in 2000, related lab "
                                "stress–strain curves to field load–settlement curves of surface foundations.",
                                "And Osman and colleagues, in 2007, related a soil element to a surface foundation on "
                                "Tresca soil in 3D finite elements. Tresca soil is elastic–perfectly plastic, yielding "
                                "when the maximum shear stress reaches s u."]):
            self.say(ln, FadeIn(sc[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("So why can't oxCaisson just borrow one of these?",
                 ["They assume **plane strain**. A short, wide caisson moves the soil around and beneath it in a "
                  "**fully three-dimensional** way.",
                  "They cover only the **lateral** reaction. oxCaisson has **vertical, torsional, lateral, rotational "
                  "and coupling** springs, on **skirt and base**.",
                  "So the thesis derives **new** non-linear reactions, calibrated against 3DFE of rigid caissons, "
                  "by mapping reaction–displacement space to the soil element's strain space (guide p. 95)."],
                 kind="BUT WHY NOT?")
        self.header("6.1 · Plane strain vs a short caisson")
        self.tag("interpretation")
        long_ = VGroup(Rectangle(width=0.4, height=3.6, fill_color=STEEL, fill_opacity=1, stroke_width=0),
                       *[Line([-1.2, 1.4 - 0.7 * k, 0], [1.2, 1.4 - 0.7 * k, 0], color=GOLD, stroke_width=2)
                         for k in range(5)]).move_to(LEFT * 3.5 + DOWN * 0.3)
        short = VGroup(caisson_mini(D=2.6, L=0.9, top_y=0.8),
                       *[Arc(radius=0.6 + 0.4 * k, start_angle=PI, angle=PI, color=GOLD, stroke_width=2
                             ).move_to([0, 0.8 - 0.9 - 0.3 - 0.2 * k, 0]) for k in range(4)]).move_to(RIGHT * 3.2)
        labs = VGroup(T("long pile: each slice\nflows in its own plane", size=22).next_to(long_, DOWN, buff=0.3),
                      T("short caisson: soil flows\naround AND beneath", size=22).next_to(short, DOWN, buff=0.3))
        self.play(FadeIn(long_), FadeIn(short), FadeIn(labs), run_time=1.2)
        self.say("Here's the picture, our sketch. For a long pile, each slice deforms in its own horizontal plane: "
                 "plane strain is fair. For a short, wide caisson, the soil flows around it and underneath it at the "
                 "same time. That's fully three-dimensional, and a plane-strain scaling simply doesn't apply.")
        self.clear_stage()
        self.box_w = self.box("thesis", "**Watch out: which way round is β?** (note worked in the guide, p. 95) "
                              "In Eq. 6.4, β multiplies a **strain** to give a **normalised displacement**: "
                              "y/D = β ε_q. The thesis's own factors (Definition 6.2) work **the other way**: "
                              "ε_q,eq = β × normalised displacement. The thesis quotes Zhang & Andersen's factor as "
                              "1/2.8 = 0.36, their ξ₁ = 2.8 inverted into the thesis's convention.", width_chars=64,
                              size=24)
        self.play(FadeIn(self.box_w), run_time=0.8)
        self.say("Now the trap. In Bransby's Equation 6.4, beta multiplies a strain to give a normalised displacement. "
                 "The thesis's own factors, coming up in Definition 6.2, work the other way round: beta multiplies a "
                 "normalised displacement to give a strain.")
        self.say("So when the thesis compares with Zhang and Andersen, it quotes their factor as one over 2.8, about "
                 "0.36: their xi one of 2.8, flipped into the thesis's convention. Always check which way round a "
                 "beta is before you compare papers.")
        self.clear_stage()
        self.check("Paper X writes y/D = 4 ε_q. In the thesis's convention (strain = β × y/D), β is...",
                   options=["4", "0.25", "2", "it can't be converted"], correct=1,
                   explanation=["ε_q = (y/D)/4 = 0.25 (y/D), so β = 0.25 in the thesis's convention."])
        self.recap(["Zhang & Andersen (2017): force scaled by strength, elastic and plastic strains scaled apart.",
                    "Atkinson (2000) and Osman et al. (2007): scalings for surface foundations.",
                    "None fits caissons: they are plane-strain and lateral-only.",
                    "β conventions differ: Eq. 6.4 is displacement = β × strain; the thesis uses strain = β × "
                    "displacement."],
                   next_up="Before the springs, the soil law must go 3D. We need one number for shape-changing strain.")


# =====================================================================================
class S08_Invariants(C6Base):
    SECTION = "6.2 Eqs 6.6–6.7: invariants q and ε_q"

    def construct(self):
        self.hook("Turn your head 45 degrees. Did the soil just change its shear strain?",
                  ["Equation 6.2 is written with gamma: the shear strain in one chosen plane.",
                   "But in 3D, which plane? Rotate your axes and gamma changes.",
                   "The soil, of course, doesn't care how you hold your ruler. So we need a better strain."])
        self.section("Section 8", "Invariants: q and ε_q", "thesis Eqs 6.6–6.7 · guide pp. 95–96 · standard "
                     "definitions as background")
        self.header("6.2 · The 3DFE model (guide p. 95)")
        self.tag("thesis")
        setup = bullets(["Same model as **Chapter 3**: rigid caisson tied to the soil, mesh bottom fixed, radial "
                         "movement fixed on the side. **Only the soil model is new.**",
                         "D is unit length, d_skirt = 0.005D, five skirt lengths: **L/D = 0, 0.25, 0.5, 1, 2**.",
                         "Soil: a custom **non-linear elastic** model based on **Eq. 6.2**, widely used for clay and "
                         "sand (Darendeli 2001; Vardanega & Bolton 2013).",
                         "But Eq. 6.2 is **one-dimensional**: γ is the shear strain in **one chosen plane**."],
                        width_chars=68, size=24)
        for i, ln in enumerate(["First, the set-up. The 3D finite element model is the one from Chapter 3: rigid "
                                "caisson tied to the soil, mesh bottom fixed, radial movement fixed on the side. Only "
                                "the soil model is new.",
                                "Diameter is unit length, skirt thickness half a percent of D, and five skirt lengths, "
                                "L over D of zero, a quarter, a half, one and two.",
                                "The soil is a custom non-linear elastic model based on Equation 6.2, chosen because "
                                "it's widely used for clay and sand alike.",
                                "But Equation 6.2 is one-dimensional. Gamma is the shear strain in one chosen plane. "
                                "So it has to be generalised to three dimensions."]):
            self.say(ln, FadeIn(setup[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Background (standard definitions): deviators and invariants",
                   [(r"p=\tfrac13\sigma_{kk},\qquad s_{ij}=\sigma_{ij}-p\,\delta_{ij}",
                     "Background first. The mean stress p is a third of the trace of the stress tensor. Subtract it "
                     "from the diagonal and you get the deviatoric stress, s i j: the shape-changing part."),
                    (r"J_2=\tfrac12\,s_{ij}s_{ij}",
                     "J two, the second invariant of the deviatoric stress, is half the sum of the squares of its "
                     "components."),
                    (r"e_{ij}=\varepsilon_{ij}-\tfrac13\varepsilon_{kk}\,\delta_{ij},\qquad J_2^e=\tfrac12\,e_{ij}e_{ij},"
                     r"\qquad \varepsilon_{xy}=\tfrac12\gamma_{xy}",
                     "Same for strain: the deviatoric strain e i j, and its second invariant J two e. Careful: these "
                     "use tensor shear strains, which are half the engineering shear strains."),
                    (r"\text{invariant: unchanged when the axes are rotated}",
                     "An invariant is a quantity whose value doesn't change when you rotate the coordinate axes.")],
                   kind="background")
        self.board("Eqs 6.6–6.7: von Mises stress and equivalent strain",
                   [(r"q=\sqrt{3J_2}\qquad(6.6)",
                     "Equation 6.6. The deviatoric stress q is root three J two. It's also called the von Mises "
                     "stress."),
                    (r"\varepsilon_q=\sqrt{\tfrac43\,J_2^e}\qquad(6.7)",
                     "Equation 6.7. The deviatoric strain epsilon q is the root of four thirds J two e. Also called the "
                     "equivalent strain."),
                    (r"\text{one number for the shape-changing stress / strain at a point, for any axes}",
                     "They answer one question: how much shape-changing stress and strain is there at a point, as "
                     "one number that doesn't depend on the axes?")],
                   kind="thesis")
        self.header("6.2 · Demonstration: rotate the axes (computed here)")
        self.tag("illustration")
        ang = ValueTracker(0.0)
        E0 = np.diag([0.001, -0.001, 0.0])
        sq = always_redraw(lambda: Square(side_length=2.2, color=ACCENT, stroke_width=4
                                          ).rotate(ang.get_value()).move_to(LEFT * 3.4 + DOWN * 0.2))
        stretched = Rectangle(width=2.6, height=1.85, color=GOLD, stroke_width=3).move_to(LEFT * 3.4 + DOWN * 0.2)
        def readout():
            e = rotate_strain(E0, ang.get_value())
            return VGroup(T(f"axes turned by {np.degrees(ang.get_value()):.0f}°", size=26, color=INK),
                          T(f"γ_xy = {2 * e[0, 1] * 1e3:+.2f} × 10⁻³", size=28, color=RED),
                          T(f"ε_xx = {e[0, 0] * 1e3:+.2f} × 10⁻³", size=24, color=MUTED),
                          T(f"ε_q = {eps_q(e) * 1e3:.3f} × 10⁻³", size=28, color=GREEN)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 2.8)
        ro = always_redraw(readout)
        self.play(FadeIn(stretched), Create(sq), FadeIn(ro), run_time=1.0)
        self.say("Here's a pure stretch: ten to the minus three of extension in x, the same compression in y. In these "
                 "principal axes, the engineering shear strain gamma x y is zero. And epsilon q is about 1.15 times "
                 "ten to the minus three.")
        self.play(ang.animate.set_value(PI / 4), run_time=3.0)
        self.say("Now turn the axes by forty-five degrees. The same deformation now shows a large gamma x y: two times "
                 "ten to the minus three. But epsilon q hasn't moved at all.")
        self.play(ang.animate.set_value(PI / 8), run_time=1.5)
        self.clear_stage()
        self.why("Why does that matter for a soil model?",
                 ["The value of γ_xy **depends on how the axes are drawn**.",
                  "But the stiffness of a material point **cannot depend on the analyst's choice of axes**.",
                  "ε_q is an **objective** strain measure: making G depend on ε_q instead of γ makes the model "
                  "**independent of the coordinate system** (guide p. 96)."],
                 kind="BUT WHY?")
        self.check("A strain state has γ_xy = 0 in one set of axes. Does that mean it has no shape-changing strain?",
                   options=["Yes", "No"], correct=1,
                   explanation=["No. A pure stretch has γ_xy = 0 in its principal axes but a large γ_xy at 45°.",
                                "Only an invariant like ε_q tells you how much distortion there is."])
        self.recap(["Deviatoric parts: s_ij = σ_ij − pδ_ij, e_ij = ε_ij − (ε_kk/3)δ_ij (tensor shear = γ/2).",
                    "q = √(3J₂) (Eq. 6.6), ε_q = √(4J₂ᵉ/3) (Eq. 6.7): von Mises stress and equivalent strain.",
                    "Invariants don't change when axes rotate; γ_xy does.",
                    "So the stiffness of a point should depend on ε_q, not on γ."],
                   next_up="How do lab strains convert to ε_q? Two derivations, and a consistency check.")


# =====================================================================================
class S09_LabConversions(C6Base):
    SECTION = "6.2 From lab strains to ε_q (Appendix A.2)"

    def construct(self):
        self.hook("Triaxial test, simple shear test. Can we put both on one curve?",
                  ["Labs don't measure epsilon q directly. They measure axial and radial strains, or a shear angle.",
                   "The thesis derives the conversions in its Appendix A.2.",
                   "Let's derive them ourselves. It's three lines each."])
        self.section("Section 9", "From lab strains to ε_q", "thesis Appendix A.2 · guide pp. 96 · derivations worked "
                     "in the guide")
        self.header("6.2 · The two classic lab tests (background)")
        self.tag("background")
        tri = VGroup(Rectangle(width=1.3, height=2.2, fill_color=SOIL, fill_opacity=0.6, stroke_color=INK),
                     Arrow(UP * 1.9, UP * 1.15, color=GOLD, buff=0), Arrow(DOWN * 1.9, DOWN * 1.15, color=GOLD, buff=0),
                     T("triaxial: ε_a down the axis,\nε_r around it", size=20).shift(DOWN * 2.4)
                     ).move_to(LEFT * 3.4 + DOWN * 0.2)
        ss = VGroup(Polygon([-1, -0.8, 0], [1, -0.8, 0], [1.5, 0.8, 0], [-0.5, 0.8, 0], fill_color=SOIL,
                            fill_opacity=0.6, stroke_color=INK),
                    Arrow([-0.6, 1.15, 0], [0.9, 1.15, 0], color=GOLD, buff=0),
                    T("simple shear: a right angle\nchanges by γ", size=20).shift(DOWN * 1.6)
                    ).move_to(RIGHT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(tri), FadeIn(ss), run_time=1.0)
        self.say("Two classic lab tests. In a triaxial test, a cylinder is squeezed along its axis, with axial strain "
                 "epsilon a, and strains radially by epsilon r. In a simple shear test, a block is sheared so that a "
                 "right angle changes by gamma.")
        self.clear_stage()
        self.board("Worked in the guide (p. 96): triaxial test",
                   [(r"\varepsilon_1=\varepsilon_a,\ \ \varepsilon_2=\varepsilon_3=\varepsilon_r",
                     "In a triaxial test the principal strains are epsilon a, epsilon r and epsilon r."),
                    (r"e=\Big(\tfrac23,\,-\tfrac13,\,-\tfrac13\Big)(\varepsilon_a-\varepsilon_r)",
                     "Subtract the mean. The deviatoric strains are two thirds of epsilon a minus epsilon r, and "
                     "minus one third of it, twice."),
                    (r"J_2^e=\tfrac12\Big(\tfrac49+\tfrac19+\tfrac19\Big)(\varepsilon_a-\varepsilon_r)^2="
                     r"\tfrac13(\varepsilon_a-\varepsilon_r)^2",
                     "J two e is half of four ninths plus one ninth plus one ninth, which is a third, times epsilon a "
                     "minus epsilon r squared."),
                    (r"\varepsilon_q=\sqrt{\tfrac43\cdot\tfrac13}\,|\varepsilon_a-\varepsilon_r|=\tfrac23\,"
                     r"|\varepsilon_a-\varepsilon_r|",
                     "So epsilon q is root of four ninths, two thirds, times the absolute value of epsilon a minus "
                     "epsilon r."),
                    (r"\text{undrained: }\varepsilon_r=-\tfrac12\varepsilon_a\ \Rightarrow\ \varepsilon_q="
                     r"\varepsilon_a",
                     "And in an undrained, constant-volume test, epsilon r is minus half epsilon a, so epsilon q is "
                     "just epsilon a. Neat.")],
                   kind="derivation")
        self.board("Worked in the guide (p. 96): simple shear, and a consistency check",
                   [(r"\varepsilon_{xy}=\varepsilon_{yx}=\tfrac{\gamma}{2},\ \text{all else }0\ \Rightarrow\ "
                     r"J_2^e=\tfrac12\cdot2\cdot\tfrac{\gamma^2}{4}=\tfrac{\gamma^2}{4}",
                     "Simple shear: only epsilon x y and epsilon y x are non-zero, each gamma over two. So J two e is "
                     "a half times two times gamma squared over four: gamma squared over four."),
                    (r"\varepsilon_q=\sqrt{\tfrac43\cdot\tfrac{\gamma^2}{4}}=\frac{|\gamma|}{\sqrt3}",
                     "Epsilon q is root of a third gamma squared: gamma over root three."),
                    (r"\text{linear elasticity: } s_{ij}=2G\,e_{ij}\Rightarrow J_2=4G^2J_2^e\Rightarrow q=3G\,"
                     r"\varepsilon_q",
                     "Consistency check. In linear elasticity, s i j equals two G e i j. So J two is four G squared "
                     "J two e, and q equals three G epsilon q."),
                    (r"\text{simple shear: } q=\sqrt3\,\tau\ \Rightarrow\ G=\frac{q}{3\varepsilon_q}="
                     r"\frac{\sqrt3\,\tau}{3\gamma/\sqrt3}=\frac{\tau}{\gamma}",
                     "In simple shear q is root three tau. So q over three epsilon q is tau over gamma: the secant "
                     "modulus defined through q and epsilon q is exactly the same G as in Equation 6.2. Phew.")],
                   kind="derivation")
        self.header("6.2 · Checked numerically with our code")
        self.tag("illustration")
        g = 0.001
        ess = np.array([[0, g / 2, 0], [g / 2, 0, 0], [0, 0, 0]])
        rows = [["Test", "Strains", "ε_q from Eq. 6.7", "shortcut"],
                ["triaxial (drained)", "ε_a = 0.001, ε_r = −0.0002",
                 f"{eps_q(np.diag([0.001, -0.0002, -0.0002])):.4f}", f"{eps_q_triaxial(0.001, -0.0002):.4f}"],
                ["triaxial (undrained)", "ε_a = 0.001, ε_r = −0.0005",
                 f"{eps_q(np.diag([0.001, -0.0005, -0.0005])):.4f}", "= ε_a = 0.0010"],
                ["simple shear", "γ = 0.001", f"{eps_q(ess):.5f}", f"{eps_q_simple_shear(g):.5f}"]]
        tb = table(rows, [3.3, 4.0, 2.8, 2.4], size=22)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("And here's our code checking the shortcuts against the full Equation 6.7. Drained triaxial: 0.0008 "
                 "both ways. Undrained: exactly epsilon a. Simple shear: gamma over root three, 0.00058.")
        self.clear_stage()
        self.check("An undrained triaxial test reaches ε_a = 0.0004. What is ε_q?",
                   options=["0.00027", "0.0004", "0.0006", "0.00023"], correct=1,
                   explanation=["Undrained: ε_r = −ε_a/2, so ε_q = (2/3)(1.5 ε_a) = ε_a = 0.0004."])
        self.recap(["Triaxial: ε_q = (2/3)|ε_a − ε_r|; undrained: ε_q = ε_a.",
                    "Simple shear: ε_q = |γ|/√3.",
                    "Linear elasticity: q = 3Gε_q, so G = q/(3ε_q) = τ/γ: the same secant G as Eq. 6.2."],
                   next_up="Now we can write the thesis's 3D soil law, and check it with a single brick element.")


# =====================================================================================
class S10_Eq68Model(C6Base):
    SECTION = "6.2 Eq. 6.8: the 3D soil law"

    def construct(self):
        self.hook("One formula. Every point in a 3D mesh. Every direction at once.",
                  ["We have Equation 6.2 for one plane, and epsilon q as an objective strain.",
                   "Put them together and you have the soil law of every 3D analysis in this chapter.",
                   "And then we'll test it, the way you'd test any material model: on a single element."])
        self.section("Section 10", "Eq. 6.8: the 3D soil law", "thesis Eq. 6.8, Section 6.2.2, Fig. 6.1 · guide "
                     "pp. 96–97")
        self.board("Eq. 6.8: the adopted 3D form of Eq. 6.2",
                   [(r"\frac{G}{G_0}=\frac{1}{1+\left(\varepsilon_q/\varepsilon_{q,\text{ref}}\right)^{\kappa}}"
                     r"\qquad(6.8)",
                     "Equation 6.8 answers: what is the current shear modulus at a point strained by epsilon q? G over "
                     "G nought equals one over one plus epsilon q over epsilon q ref, to the kappa."),
                    (r"\varepsilon_{q,\text{ref}}:\ \text{reference deviatoric strain, }G/G_0=0.5;\quad \kappa\ "
                     r"\text{as in Eq. 6.2}",
                     "Epsilon q ref is the reference deviatoric strain, where G over G nought is a half, and kappa is "
                     "the same curvature parameter."),
                    (r"\text{simple shear: }\varepsilon_q=\gamma/\sqrt3\ \Rightarrow\ \gamma_{\text{ref}}=\sqrt3\,"
                     r"\varepsilon_{q,\text{ref}},\ \text{same }\kappa",
                     "Worked in the guide: in simple shear, epsilon q is gamma over root three. So Equation 6.8 is "
                     "Equation 6.2 with gamma ref equal to root three epsilon q ref, and the same kappa."),
                    (r"\text{scaling the strain slides the curve on a log axis; the shape is unchanged}",
                     "Multiplying the strain by a constant only slides the curve along a logarithmic strain axis. It "
                     "doesn't change its shape. Hold on to that idea: it's the whole trick of this chapter.")],
                   kind="thesis")
        self.header("6.2 · The model's other features (guide p. 96)")
        self.tag("thesis")
        feats = bullets(["Apart from the strain dependence of G (and bulk modulus), it is an **isotropic, linear "
                         "hypoelastic** model with **constant ν**.",
                         "**Hypoelastic:** written in increments: stress increment = current stiffness × strain "
                         "increment (background).",
                         "Constant ν ⇒ bulk modulus K = 2G(1 + ν)/[3(1 − 2ν)] **degrades in proportion to G**.",
                         "Soil **weightless** and **homogeneous**, constant G₀: the only strains are those **caused by "
                         "the caisson**."], width_chars=68, size=24)
        for i, ln in enumerate(["Apart from the strain dependence of the shear and bulk modulus, it's an isotropic, "
                                "linear hypoelastic model, with constant Poisson's ratio.",
                                "Hypoelastic means it's written in increments: each little stress increment is the "
                                "current stiffness times the strain increment. Hooke's law built from the current G "
                                "and nu.",
                                "Because nu is constant, the bulk modulus K, two G one plus nu over three, one minus two "
                                "nu, degrades in proportion to G.",
                                "And the soil is weightless and homogeneous, with constant G nought. So the only "
                                "strains are those caused by the caisson. That will matter later, in a lovely little "
                                "argument."]):
            self.say(ln, FadeIn(feats[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.2 · Values analysed (guide p. 96)")
        self.tag("thesis")
        rows = table([["Parameter", "Values", "Why"],
                      ["ν", "0, 0.2, 0.4, 0.49", "0.49 stands in for undrained soil"],
                      ["ε_q,ref", "0.0001, 0.0005, 0.002", "≈ min, mean, max of Vardanega & Bolton (2013)"],
                      ["κ", "0.4, 0.7, 1", "≈ min, mean, max of Vardanega & Bolton (2013)"]],
                     [2.2, 4.0, 6.2], size=22)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("The values analysed: nu of 0, 0.2, 0.4 and 0.49; epsilon q ref of 0.0001, 0.0005 and 0.002; kappa "
                 "of 0.4, 0.7 and 1. The strain and kappa values approximate the minimum, mean and maximum found by "
                 "Vardanega and Bolton.")
        self.why("Why 0.49 and not exactly 0.5 for undrained soil?",
                 ["K = 2G(1 + ν)/[3(1 − 2ν)]: at **ν = 0.5** the denominator is **zero**, so K is **infinite**.",
                  "Infinite bulk stiffness breaks a standard displacement finite element model.",
                  "ν = 0.49 is **nearly incompressible** but finite (background, guide p. 96)."],
                 kind="BUT WHY?")
        self.header("6.2 · Validating the implementation (thesis Section 6.2.2, Fig. 6.1)")
        self.tag("thesis")
        cube = soil_cube(size=1.6, center=LEFT * 4.2 + UP * 0.2)
        cl = T("one C3D8 element:\nfirst-order, fully integrated,\neight-node linear brick", size=20
               ).next_to(cube, DOWN, buff=0.3)
        A = log_axes((-7, -1), (0, 1.0, 0.25), x_length=6.8, y_length=3.4, xlab=r"\varepsilon_q", ylab=r"G/G_0"
                     ).move_to(RIGHT * 2.0 + DOWN * 0.1)
        ax = A[0]
        c = ax.plot(lambda e: float(deg(10 ** e / 0.0005, 1.0)), x_range=[-7, -1, 0.02], color=ACCENT, stroke_width=5)
        tri = VGroup(*[Dot(ax.c2p(e, float(deg(10 ** e / 0.0005, 1.0))), color=GOLD, radius=0.06)
                       for e in np.arange(-6.75, -1, 0.5)])
        ss = VGroup(*[Square(side_length=0.12, color=GREEN, fill_opacity=1).move_to(
            ax.c2p(e, float(deg(10 ** e / 0.0005, 1.0)))) for e in np.arange(-6.5, -1, 0.5)])
        lg = VGroup(T("— Eq. 6.8", size=20, color=ACCENT), T("● triaxial", size=20, color=GOLD),
                    T("■ simple shear", size=20, color=GREEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.12
                                                                       ).next_to(ax, UP, buff=0.1).shift(RIGHT * 2)
        self.play(FadeIn(cube), FadeIn(cl), run_time=0.8)
        self.say("How do you check a material model? On a single element. The thesis took one cubic element, a C3D8: "
                 "first-order, fully integrated, eight-node linear brick, and applied triaxial and then simple shear "
                 "boundary conditions.")
        self.say("A single element with those boundary conditions strains uniformly, so it behaves like an ideal "
                 "laboratory sample.")
        self.play(Create(A), Create(c), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(d) for d in tri], lag_ratio=0.08), LaggedStart(*[FadeIn(d) for d in ss],
                                                                                     lag_ratio=0.08), FadeIn(lg),
                  run_time=2.0)
        self.say("For epsilon q ref of 0.0005 and kappa of one, both tests reproduce Equation 6.8 closely, from ten to "
                 "the minus seven all the way to ten to the minus one. This is a sketch of what thesis Figure 6.1 "
                 "shows, drawn from the equation itself.")
        self.say("And the bonus: two different strain paths giving one curve confirms that the degradation depends "
                 "only on epsilon q, as intended.")
        self.clear_stage()
        self.board("Worked example (guide p. 97, illustration)",
                   [(r"\varepsilon_a=0.001,\ \ \varepsilon_r=-0.0002\ \Rightarrow\ \varepsilon_q=\tfrac23(0.0012)="
                     r"0.0008",
                     "A drained triaxial test reaches epsilon a of 0.001 with epsilon r of minus 0.0002. So epsilon q "
                     "is two thirds of 0.0012: 0.0008."),
                    (r"\varepsilon_{q,\text{ref}}=0.0005,\ \kappa=0.7:\ \ (0.0008/0.0005)^{0.7}=1.6^{0.7}=" +
                     f"{1.6 ** 0.7:.2f}",
                     "With epsilon q ref of 0.0005 and kappa 0.7: 1.6 to the 0.7 is about 1.39."),
                    (r"\frac{G}{G_0}=\frac{1}{2.39}=" + f"{float(deg(1.6, 0.7)):.2f}",
                     "So G over G nought is one over 2.39: 0.42.")],
                   kind="worked")
        self.check("Simple shear data give γ_ref = 0.0009. What ε_q,ref goes into Eq. 6.8?",
                   options=["0.0009", "0.0016", "0.00052", "0.0003"], correct=2,
                   explanation=["ε_q,ref = γ_ref/√3 = 0.0009/1.732 ≈ 0.00052; κ carries over unchanged."])
        self.recap(["Eq. 6.8: G/G₀ = 1/(1 + (ε_q/ε_q,ref)^κ), the 3D, axis-independent Eq. 6.2.",
                    "γ_ref = √3 ε_q,ref in simple shear; same κ.",
                    "Hypoelastic, isotropic, constant ν (so K degrades with G); weightless, homogeneous soil.",
                    "Values: ν 0–0.49, ε_q,ref 0.0001–0.002, κ 0.4–1. One brick element reproduces Eq. 6.8 (Fig. "
                    "6.1)."],
                   next_up="Now the 3D caisson analyses. What does non-linear soil do to the global response?")
