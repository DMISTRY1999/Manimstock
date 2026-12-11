"""Part I, Chapter 9 (scenes 15-17): existing formulas for skirted foundations (Eqs 9.14-9.18), the gaps
they left, and the caisson 3DFE model with its validation (Table 9.3, Appendix A.4).

Source: guide pp. 158-162 (thesis Sections 9.2.1-9.2.2). The ellipse/hyperbola test of Eq. 9.16, the worked
values of Eqs 9.15, 9.17 and 9.18, and the lever-arm picture are the guide's additions (marked)."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S15_SkirtedFormulas1(C9Base):
    SECTION = "9.2.1 Skirted foundations I: Eqs 9.14-9.16"

    def construct(self):
        self.hook("Push a caisson sideways at the lid, and the moment you feel at the skirt tip is bigger. By how "
                  "much, and why does that matter for every formula in this scene?",
                  ["Half time is over. Welcome to the caisson half of the chapter!",
                   "The footing envelope we just fitted is also the base yield surface of a caisson with L over D "
                   "zero.",
                   "Now we want the skirt and base yield surfaces for L over D from just above zero up to two. First, "
                   "what did people already know?"])
        self.section("Section 15", "Existing formulas for skirted foundations I",
                     "thesis Section 9.2.1 · Eqs 9.14–9.16 · guide pp. 158–160")
        self.header("9.2.1 · What's been studied (guide p. 158)")
        self.tag("thesis")
        b = bullets(["suction caissons: studied **less** than footings, especially under **6DoF**",
                     "but much work on **skirted strip footings**, the **plane-strain** cousin of a caisson",
                     "Bransby & Randolph (1998, 1999), Bransby & Yun (2009), Gourvenec & Barnett (2011): plane-strain "
                     "FE, **Tresca** soil, **planar VHM**"], width_chars=60, size=27)
        for i, x in enumerate(b):
            self.say(["Compared with surface footings, suction caissons have been studied less, especially under six "
                      "degree of freedom loading.",
                      "There's a lot of related work, though, on skirted strip footings: the plane strain version of a "
                      "suction caisson, infinitely long in the third direction.",
                      "Bransby and Randolph, Bransby and Yun, and Gourvenec and Barnett all ran plane strain finite "
                      "element analyses of skirted strip footings in Tresca soil under planar V H M loading."][i],
                     FadeIn(x))
        self.clear_stage()
        self.header("9.2.1 · First: shifting a moment's reference point (guide p. 159)")
        self.tag("background")
        soil = Rectangle(width=8, height=3.4, color=SOIL, fill_color=SOIL, fill_opacity=0.2).shift(DOWN * 1.3)
        lid = Line(LEFT * 1.2, RIGHT * 1.2, color=STEEL, stroke_width=10).move_to(soil.get_top())
        sk = VGroup(Line(lid.get_left(), lid.get_left() + DOWN * 2.0, color=STEEL, stroke_width=6),
                    Line(lid.get_right(), lid.get_right() + DOWN * 2.0, color=STEEL, stroke_width=6))
        H = Arrow(lid.get_left() + LEFT * 1.8, lid.get_left(), buff=0, color=ACCENT, stroke_width=6)
        Hl = MathTex("H", font_size=36, color=ACCENT).next_to(H, UP, buff=0.1)
        tipdot = Dot(lid.get_center() + DOWN * 2.0, color=GOLD)
        lidot = Dot(lid.get_center(), color=GOLD)
        Ll = DoubleArrow(lid.get_right() + RIGHT * 0.4, lid.get_right() + RIGHT * 0.4 + DOWN * 2.0, buff=0,
                         color=INK, stroke_width=3, tip_length=0.2)
        Ltx = MathTex("L", font_size=34, color=INK).next_to(Ll, RIGHT, buff=0.1)
        e = MathTex(r"M_{\rm tip}=M_{\rm lid}+H\,L\qquad\Rightarrow\qquad \tilde M^*=\tilde M+\frac{LH}{M_0}",
                    font_size=40, color=GOLD).to_edge(UP, buff=1.35)
        self.play(FadeIn(soil), Create(lid), Create(sk))
        self.say("Several formulas in this scene use a different moment reference point, so first a little statics. "
                 "This thesis measures loads at the centre of the underside of the lid.", FadeIn(lidot))
        self.say("Other authors use the centre of the skirt base, a distance L lower.", FadeIn(tipdot), GrowFromCenter(Ll),
                 FadeIn(Ltx))
        self.say("Push sideways with H at the lid. About the tip, that H has a lever arm L, so the moment about the "
                 "tip is the moment about the lid plus H times L. That's the transformation you'll see as M star.",
                 GrowArrow(H), FadeIn(Hl), Write(e))
        self.clear_stage()
        self.header("9.2.1 · Eq. 9.14, Bransby & Randolph (1998, 1999)")
        self.tag("thesis")
        e1 = MathTex(r"f(\tilde V,\tilde H,\tilde M^*)=|\tilde V|^{2.5}-(1-|\tilde H|)^{1/3}(1-|\tilde M^*|)"
                     r"+0.5\,|\tilde M^*|\,|\tilde H|^5,\qquad \tilde M^*=\tilde M-z_{\rm rotation}\tilde H/M_0\quad"
                     r"(9.14)", font_size=30, color=INK).to_edge(UP, buff=1.4)
        self.play(Write(e1), run_time=2)
        self.say("Equation 9.14. M star is the normalised moment about the centre of rotation, and z rotation is the "
                 "vertical distance from the skirt base to that centre.")
        idea = self.box("idea", "The middle term multiplies **what's left of the H capacity** by **what's left of the "
                        "M capacity**: the vertical load may use only what **both leave over**.", width_chars=58,
                        size=26).next_to(e1, DOWN, buff=0.5)
        self.say("The middle term multiplies what's left of the horizontal capacity by what's left of the moment "
                 "capacity, so the vertical load may use only what both leave over.", FadeIn(idea))
        warn = self.box("caution", "**z_rotation** is hard to pin down: it changes with the **loading**, the **caisson "
                        "size** and the **soil profile**.", width_chars=58, size=26).next_to(idea, DOWN, buff=0.35)
        self.say("Unfortunately, z rotation is hard to pin down, because it changes with the loading, the caisson "
                 "size and the soil profile. A formula with a moving target inside it.", FadeIn(warn))
        bys = self.box("thesis", "**Bransby & Yun (2009):** a skirted strip footing can have **significantly less** "
                       "capacity than a solid embedded one, because the **soil plug deforms**. So the common "
                       "**rigid-plug** assumption should be reconsidered, and general envelope-shape recommendations "
                       "are problematic: shapes change a lot with **embedment ratio**.", width_chars=58, size=24
                       ).next_to(warn, DOWN, buff=0.35)
        self.say("Bransby and Yun then found that a skirted strip footing can have significantly less capacity than "
                 "an equivalent solid embedded footing, because the soil plug deforms. So the common rigid plug "
                 "assumption should be reconsidered. And they warned that general recommendations for envelope shapes "
                 "are problematic, because the shapes change a lot with embedment ratio.", FadeIn(bys))
        self.clear_stage()
        self.header("9.2.1 · Eq. 9.15, Gourvenec & Barnett (2011)")
        self.tag("thesis")
        lines = [r"f=\Big(\frac{\tilde H}{\xi_H}\Big)^a+\Big(\frac{\tilde M^*}{\xi_M}\Big)^a+2b\frac{\tilde H\tilde M^*}"
                 r"{\xi_H\xi_M}-1,\qquad \tilde M^*=\tilde M+LH/M_0",
                 r"a=1.3+1.05(L/D)-0.55(L/D)^2,\quad b=0.15-1.45(L/D)+0.67(L/D)^2",
                 r"\xi_H=1-0.217\tilde V+1.009\tilde V^2-1.792\tilde V^3",
                 r"\xi_M=1-0.112\tilde V+0.535\tilde V^2-1.423\tilde V^3\qquad(9.15)"]
        eqs = VGroup(*[MathTex(l, font_size=32, color=INK) for l in lines]).arrange(DOWN, buff=0.3).to_edge(UP,
                                                                                                          buff=1.4)
        self.say("Equation 9.15, Gourvenec and Barnett. The same H M based shape as Vulpe's footing formula, but now "
                 "a and b vary smoothly with the embedment ratio, and xi H and xi M are cubic polynomials in V.",
                 LaggedStart(*[Write(x) for x in eqs], lag_ratio=0.3), run_time=3)
        self.say("They took the centre of the skirt base as their reference point, so the moment about the lid is "
                 "shifted by H times L. Exactly the lever arm we just drew.")
        a5, b5 = eq915_ab(0.5)
        x1 = eq915_xi(1.0)
        chk = self.box("worked", f"**L/D = 0.5:** a = **{a5:.2f}**, b = **{b5:.2f}**.   At **Ṽ = 1**: ξ_H = "
                       f"**{abs(x1[0]):.0f}**, ξ_M = **{abs(x1[1]):.0f}** exactly. HM capacity vanishes at full V, as it "
                       "should, but the formula then **divides by zero**.", width_chars=58, size=25
                       ).next_to(eqs, DOWN, buff=0.45)
        self.say("Checked in the guide: at L over D a half, a is 1.69 and b is minus 0.41. And both cubics are exactly "
                 "zero at V equals one. Try it: one minus 0.217 plus 1.009 minus 1.792 is zero. So the H M capacity "
                 "vanishes at full vertical load, as it should, but the formula then divides by zero.", FadeIn(chk))
        self.clear_stage()
        self.header("9.2.1 · Eq. 9.16, Hung & Kim (2014)")
        self.tag("thesis")
        e3 = MathTex(r"f(\tilde V,\tilde H,\tilde M)=\tilde H^2+\tilde M^2-abc\,(\tilde H\tilde M)+\tilde V^2-1"
                     r"\qquad(9.16)", font_size=38, color=INK).to_edge(UP, buff=1.4)
        e4 = MathTex(r"a=0.304(L/D)^{0.33},\quad b=5.58\,(kD/s_{um})^{-0.049}\ge5,\quad c=0.94+0.2\tilde V^{2.4}",
                     font_size=32, color=INK).next_to(e3, DOWN, buff=0.3)
        self.play(Write(e3), Write(e4), run_time=2)
        self.say("Equation 9.16. Hung and Kim ran 3DFE of suction caissons in Tresca soil, planar loading, no "
                 "separation, in soil whose strength grows linearly with depth: s u equals s u m plus k z, with s u m "
                 "the strength at ground level and k the gradient.")
        k0 = self.box("caution", "Can't be used for **uniform** strength: **k → 0** ⇒ **b → ∞**.", width_chars=58,
                      size=26).next_to(e4, DOWN, buff=0.4)
        self.say("Notice it can't be used for uniform strength, our case. As k goes to zero, k D over s u m to a "
                 "negative power blows up, so b goes to infinity.", FadeIn(k0))
        self.clear_stage()
        s, (a, bb, c) = eq916_s(2, 1, 0.9)
        self.board("Watch out: when does an ellipse stop being an ellipse? (worked in the guide, p. 160)",
                   [(r"\tilde H^2+\tilde M^2-s\,\tilde H\tilde M=r^2,\qquad s=abc",
                     "Here's an observation the guide adds, not in the thesis. The H M part is H squared plus M "
                     "squared minus s H M, with s equal to a b c."),
                    (r"\begin{pmatrix}1&-s/2\\-s/2&1\end{pmatrix}:\ \ \det=1-\tfrac{s^2}{4}>0\iff|s|<2",
                     "Write it as a quadratic form. The matrix has ones on the diagonal and minus s over two off it. "
                     "It's positive definite, a closed ellipse, only if its determinant, one minus s squared over "
                     "four, is positive. That is, only if s is less than two in size."),
                    (r"|s|>2\ \Rightarrow\ \text{hyperbola: unlimited capacity along }\tilde H=\tilde M",
                     "Otherwise it opens into a hyperbola, which would mean unlimited capacity in some direction. "
                     "Infinitely strong foundations. Sadly not real."),
                    (r"L/D=2,\ kD/s_{um}=1,\ \tilde V=0.9:\ \ s=%.3f\times%.2f\times%.2f=%.2f>2" % (a, bb, c, s),
                     "And it happens in range. At L over D two, k D over s u m one and V 0.9: s is 0.382 times 5.58 "
                     "times 1.10, which is 2.34. A formula that isn't built to be convex can break down like this "
                     "without warning.")],
                   kind="worked")
        self.header("9.2.1 · Ellipse or hyperbola? (our drawing)")
        self.tag("illustration")
        ax = plane_axes((-2.2, 2.2, 1), (-2.2, 2.2, 1), 4.6, 4.6, r"\tilde H", r"\tilde M").shift(DOWN * 0.3)
        good = poly_from_points(ax[0], section_HM(lambda h, m: h * h + m * m - 1.2 * h * m - 0.6, rmax=2.2),
                                color=GREEN)
        bad = segments_from_points(ax[0], section_HM(lambda h, m: h * h + m * m - 2.34 * h * m - 0.6, rmax=2.2),
                                   color=RED)
        self.play(FadeIn(ax))
        self.say("Green: s equals 1.2, a closed, tilted ellipse.", Create(good), run_time=2)
        self.say("Red: s equals 2.34. The curve never closes; along the diagonal it runs off forever.", Create(bad),
                 run_time=2)
        self.recap(["moment about the tip = moment about the lid **+ H L**",
                    "Eq. 9.14: needs **z_rotation**, which keeps moving; rigid plug questionable",
                    "Eq. 9.15: **a, b** smooth in L/D; ξ's zero at **Ṽ = 1** (division by zero)",
                    "Eq. 9.16: unusable for uniform sᵤ; **s = 2.34 > 2** opens the ellipse"],
                   next_up="Next: two more formulas, and the two gaps nobody had filled.")


# =====================================================================================
class S16_SkirtedFormulas2(C9Base):
    SECTION = "9.2.1 Skirted foundations II: Eqs 9.17-9.18 and the gaps"

    def construct(self):
        self.hook("Every formula so far describes the whole caisson. So where, exactly, is the soil doing the work: "
                  "along the skirt, or under the base?",
                  ["Two more published formulas, then the gaps.",
                   "One of the gaps is the heart of this whole chapter.",
                   "And it's in that opening question."])
        self.section("Section 16", "Existing formulas for skirted foundations II, and the gaps",
                     "thesis Section 9.2.1 · Eqs 9.17–9.18 · guide pp. 160–161")
        self.header("9.2.1 · Eq. 9.17, Vulpe (2015)")
        self.tag("thesis")
        e = MathTex(r"f=\Big(\Big|\frac{\tilde H}{\xi_H}\Big|\Big)^a+\Big(\frac{\tilde M^*}{\xi_M}\Big)^a+2b\,"
                    r"\frac{\tilde H\tilde M^*}{\xi_H\xi_M}-1,\quad \xi_H=1-\tilde V^{4.14},\ \xi_M=1-\tilde V^{2.12}"
                    r"\quad(9.17)", font_size=32, color=INK).to_edge(UP, buff=1.4)
        self.play(Write(e), run_time=2)
        t = table([["L/D", "0", "0.1", "0.25", "0.5"],
                   ["a"] + [f"{EQ917[k][0]}" for k in (0, 0.1, 0.25, 0.5)],
                   ["b"] + [f"{EQ917[k][1]}" for k in (0, 0.1, 0.25, 0.5)]], [1.6, 1.6, 1.6, 1.6, 1.6], size=24
                  ).next_to(e, DOWN, buff=0.45)
        self.say("Equation 9.17. Vulpe, 2015, ran 3DFE of suction caissons in Tresca soil under planar loading with "
                 "no separation, and proposed a formula like Gourvenec and Barnett's, with the same M star.",
                 FadeIn(t))
        cav = self.box("caution", "Parameters at **only four** embedment ratios: other L/D need **interpolation**. And "
                       "**(M̃*/ξ_M)^a** is again **undefined for negative moments**. Note the L/D = 0 values "
                       "(1.63, −0.05) are Eq. 9.2's high-V set.", width_chars=58, size=25).next_to(t, DOWN, buff=0.4)
        self.say("The parameters are given only at four embedment ratios, so anything else needs interpolation. And "
                 "the fractional power of M star over xi M is again undefined for negative moments.", FadeIn(cav))
        self.clear_stage()
        self.header("9.2.1 · Eq. 9.18, Karapiperis & Gerolymos (2014)")
        self.tag("thesis")
        e2 = MathTex(r"f=\Big(\frac{\tilde H}{\xi_H}\Big)^{n_1}+\Big(\frac{\tilde M}{\xi_M}\Big)^{n_2}+n_3\Big("
                     r"\frac{\tilde H}{\xi_H}\Big)\Big(\frac{\tilde M}{\xi_M}\Big)-1\qquad(9.18)", font_size=36,
                     color=INK).to_edge(UP, buff=1.4)
        e3 = MathTex(r"n_1=n_2=2,\quad n_3=1.84-0.21(L/D)^{-1.98},\quad \xi_H=\xi_M=(1-\tilde V)^{0.17}",
                     font_size=32, color=INK).next_to(e2, DOWN, buff=0.3)
        self.play(Write(e2), Write(e3), run_time=2)
        self.say("Equation 9.18. Karapiperis and Gerolymos ran 3DFE of non skirted, cuboid caissons, solid embedded "
                 "blocks, in von Mises soil under planar loading with no separation, calibrated for L over D from one "
                 "to three.")
        self.say("With n one and n two equal to two, the H M envelope at each vertical load is a tilted ellipse.")
        self.clear_stage()
        self.board("Worked numbers for Eq. 9.18 (guide p. 161)",
                   [(r"\xi(0.5)=0.5^{0.17}=%.2f,\qquad \xi(0.9)=0.1^{0.17}=%.2f" % (eq918_xi(0.5), eq918_xi(0.9)),
                     "The shrink factor, one minus V to the 0.17, shrinks the envelope only slowly: 0.89 at V a half, "
                     "and still 0.68 at V 0.9. Nearly all the shrinking happens right at the end."),
                    (r"n_3(1)=%.2f,\qquad n_3(0.25)=%.2f" % (eq918_n3(1), eq918_n3(0.25)),
                     "Now n three. At L over D one, it's 1.63. At a quarter, minus 1.43. And as L over D goes to zero, "
                     "n three dives to minus infinity."),
                    (r"|n_3|>2\ \text{below}\ L/D\approx0.23\ \Rightarrow\ \text{ellipse opens}",
                     "Same test as last scene: the ellipse needs the cross coefficient below two in size. Below about "
                     "L over D 0.23, n three passes minus two and the ellipse opens up. So Equation 9.18 is unsuitable "
                     "for L over D much less than one. And it was calibrated on a solid cuboid, not a caisson."),
                    (r"\text{still compared later: same von Mises soil as this study}",
                     "It's still compared later, because it uses the same von Mises soil model as this study.")],
                   kind="worked")
        self.header("9.2.1 · The two gaps (guide p. 161)")
        self.tag("thesis")
        g = VGroup(
            self.box("caution", "**Gap 1.** Nobody had studied the failure envelope of suction caissons in undrained "
                     "clay under **6DoF** loading. State of the art: Vulpe (2015), **planar VHM** only.",
                     width_chars=30, size=25),
            self.box("caution", "**Gap 2.** All previous work looked only at the **global** envelope. Nobody had "
                     "studied the **local yield surfaces** of the soil reactions along the **skirt** and on the "
                     "**base**: how resistance is **distributed** at failure.", width_chars=30, size=25)
        ).arrange(RIGHT, buff=0.5, aligned_edge=UP)
        self.say("So two questions remained open. First, nobody had studied the failure envelope of suction caissons "
                 "in undrained clay under six degree of freedom loading. At best, Vulpe with planar loading only.",
                 FadeIn(g[0]))
        self.say("Second, and this is the big one: all previous work looked only at the global failure envelope. "
                 "Nobody had studied the local yield surfaces of the soil reactions along the skirt and on the base, "
                 "which show how the soil's resistance is distributed at failure. That's the opening question.",
                 FadeIn(g[1]))
        self.clear_stage()
        self.why("And why does a spring model need local surfaces, not a global one?",
                 ["Each spring carries its own reaction: the skirt slices and the base.",
                  "Just as the **failure envelope** comes from the **limiting global loads**...",
                  "...the **local yield surfaces** come from the **limiting skirt and base reactions**.",
                  "Plan: 3DFE of a rigid caisson in von Mises soil under **6DoF**, fit **f_skirt** and **f_base** with "
                  "the **Chapter 8** framework, build them into **oxCaisson-LEPP**, check against 3DFE."],
                 kind="BUT WHY?")
        self.recap(["Eq. 9.17: four L/D values only; **undefined for M < 0**",
                    "Eq. 9.18: ξ = (1 − Ṽ)^0.17 slow; **n₃ = 1.63** at L/D = 1, **−1.43** at 0.25; cuboid",
                    "gaps: **6DoF** caissons, and **local** skirt and base yield surfaces"],
                   next_up="Next: the caisson finite element model, and its exam results.")


# =====================================================================================
class S17_CaissonFE(C9Base):
    SECTION = "9.2.2 The caisson 3DFE study and Table 9.3"

    def construct(self):
        self.hook("A caisson half as deep as it is wide twists about four times harder than a footing. Where does "
                  "all that extra resistance come from?",
                  ["Same recipe as the footing, now with a skirt.",
                   "Four skirt lengths, one validation table, and one beautifully simple exact formula.",
                   "Let's build it."])
        self.section("Section 17", "The caisson finite element study",
                     "thesis Section 9.2.2 · Table 9.3 · Fig. 9.11 · Appendix A.4 · guide pp. 161–162")
        self.header("9.2.2 · The model (guide p. 161)")
        self.tag("thesis")
        soil = Rectangle(width=8.4, height=4.3, color=SOIL, fill_color=SOIL, fill_opacity=0.2).shift(DOWN * 1.0)
        lid = Line(LEFT * 0.7, RIGHT * 0.7, color=STEEL, stroke_width=10).move_to(soil.get_top())
        sk = VGroup(Line(lid.get_left(), lid.get_left() + DOWN * 1.4, color=STEEL, stroke_width=4),
                    Line(lid.get_right(), lid.get_right() + DOWN * 1.4, color=STEEL, stroke_width=4))
        rp = Dot(lid.get_center() + DOWN * 0.05, color=GOLD)
        rpl = T("reference point: centre of the lid underside", size=20, color=GOLD).next_to(lid, UP, buff=0.25)
        dW = DoubleArrow(soil.get_corner(DL) + DOWN * 0.3, soil.get_corner(DR) + DOWN * 0.3, buff=0, color=INK,
                         stroke_width=3, tip_length=0.2)
        lW = MathTex("6D", font_size=32, color=INK).next_to(dW, DOWN, buff=0.08)
        dH = DoubleArrow(soil.get_corner(UR) + RIGHT * 0.3, soil.get_corner(DR) + RIGHT * 0.3, buff=0, color=INK,
                         stroke_width=3, tip_length=0.2)
        lH = MathTex("2L+2.5D", font_size=32, color=INK).next_to(dH, RIGHT, buff=0.08)
        self.play(FadeIn(soil))
        self.say("The model: a rigid suction caisson of diameter D with a thin skirt, thickness over diameter 0.005, "
                 "on homogeneous elasto plastic soil. D is held at one unit, and four skirt lengths are analysed: L "
                 "over D a quarter, a half, one and two.", Create(lid), Create(sk))
        self.say("The mesh is six diameters across and two L plus two and a half D deep, large enough to avoid "
                 "boundary effects. Mesh convergence studies, Figure 9.11, fixed its fineness.", GrowFromCenter(dW),
                 FadeIn(lW), GrowFromCenter(dH), FadeIn(lH))
        self.say("Soil and boundary conditions as for the footing. The caisson is fully rigid, with its reference "
                 "point at the centre of the underside of the lid, and tie constraints prevent separation.",
                 FadeIn(rp), FadeIn(rpl))
        self.clear_stage()
        self.why("Why is the mesh 2L + 2.5D deep, and not just 2.5D?",
                 ["A footing's failure mechanism reaches roughly **one diameter or so** below the base.",
                  "A caisson's mechanism starts at the **skirt tip**, a depth **L** down, and can scoop below it.",
                  "So the domain must grow **with L**: the extra depth keeps the bottom boundary out of the "
                  "**failure zone**.",
                  "Interpretation added here; the thesis says only 'large enough to avoid boundary effects'."],
                 kind="BUT WHY?")
        self.header("9.2.2 · Validation: Table 9.3 (guide p. 162)")
        self.tag("thesis")
        rows = [["Method", "L/D", "Q₀/(ADsᵤ)", "V₀/(Asᵤ)", "H₀/(Asᵤ)", "M₀/(ADsᵤ)"]]
        for (m, ld), v in TABLE_93.items():
            rows.append([m, f"{ld:g}"] + ["–" if x is None else (f"{x:.3f}" if m == "Analytical" else f"{x:g}")
                                          for x in v])
        t = table(rows, [3.4, 1.0, 1.9, 1.8, 1.8, 1.9], size=19)
        self.play(FadeIn(t), run_time=1.0)
        self.say("Table 9.3 compares the uniaxial capacities with published Tresca results, Vulpe, and Fu and "
                 "colleagues, with the FELA results of Chapter 7, and with exact torsional capacities.")
        self.say("For L over D one, every 3DFE value lies inside the FELA bounds and within one and a half per cent "
                 "of their average. The small differences from the published values reflect their Tresca soil. And "
                 "torsion is again slightly high, probably because contact can't break at the interface.")
        self.clear_stage()
        self.board("The exact torsional capacity of a caisson (Appendix A.4, guide p. 162)",
                   [(r"Q_0^{\rm base}=\frac{s_u\pi D^3}{12}",
                     "The base, including the soil plug, contributes s u pi D cubed over twelve, exactly as for the "
                     "footing."),
                    (r"Q_0^{\rm skirt}=\underbrace{s_u}_{\text{stress}}\times\underbrace{\pi DL}_{\text{area}}\times"
                     r"\underbrace{D/2}_{\text{arm}}=\frac{s_u\pi LD^2}{2}\quad(A.14)",
                     "Along the skirt, shear stress s u acts tangentially at radius D over two, over the outer skirt "
                     "area pi D L. Stress times area times lever arm: s u pi L D squared over two. An upper bound with "
                     "a virtual twist gives the same, Equation A.16, so it's exact."),
                    (r"Q_0=s_u\pi D^2\Big(\frac L2+\frac D{12}\Big)\ \Rightarrow\ \frac{Q_0}{ADs_u}=2\frac LD+\frac13",
                     "Add them, divide by A D s u, which is pi D cubed s u over four. Two L over D plus a third. "
                     "Beautifully simple."),
                    (r"L/D=0.5:\ %.3f\ \text{vs }1.39;\qquad L/D=1:\ %.3f\ \text{vs }2.42" % (q0_caisson(0.5),
                                                                                               q0_caisson(1)),
                     "That's 1.333 at L over D a half and 2.333 at one. The 3DFE gives 1.39 and 2.42, about four per "
                     "cent higher, just like the footing.")],
                   kind="derivation")
        self.check("Using Q₀/(ADsᵤ) = 2L/D + 1/3, how many times the footing's torsional capacity does an L/D = 0.5 "
                   "caisson have?", ["1.5", "2", "4", "6"], correct=2,
                   explanation=["The footing has a third. The caisson has one plus a third, four thirds. Four thirds "
                                "over one third is four. That's the opening question: the skirt adds three times the "
                                "base's torsional resistance."])
        self.recap(["caisson: **d/D = 0.005**, **L/D = 0.25, 0.5, 1, 2**, mesh **6D × (2L + 2.5D)**",
                    "Table 9.3: inside FELA bounds, within **1.5 %** of their average at L/D = 1",
                    "exact torsion: **Q₀/(ADsᵤ) = 2L/D + 1/3**; 3DFE about **4 %** high"],
                   next_up="Next: from the whole caisson to each individual spring.")
