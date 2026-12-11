"""Part I, Chapter 9 (scenes 11-14): the new SOS-convex footing envelopes f4 (Eq. 9.5) and f6 (Eq. 9.6,
Table 9.2), their x-y component forms (Eqs 9.7-9.13), and the check of oxCaisson-LEPP for L/D = 0 (Fig. 9.8)
with the comparison against earlier formulas (Figs 9.9-9.10).

Source: guide pp. 151-157 (thesis Sections 9.1.4-9.1.5). Coefficient readings, the worked numbers from Eq. 9.5,
the rotation check of Eq. 9.11, the settlement reasoning and the 6120/14 speed check are the guide's additions."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S11_Eq95(C9Base):
    SECTION = "9.1.4 Eq. 9.5: the degree-4 footing envelope f4"

    def construct(self):
        self.hook("Twist a footing halfway to its torsional capacity. You lose 17 per cent of the sliding capacity, "
                  "but only 4 per cent of the moment capacity. Why the difference?",
                  ["Now the payoff of Chapter 8. The thesis fits the six degree of freedom footing envelope with an "
                   "SOS convex polynomial.",
                   "Fourteen terms, eleven numbers, and every one of them means something physical.",
                   "Let's read them like a story."])
        self.section("Section 11", "The degree-4 footing envelope f₄",
                     "thesis Section 9.1.4 · Eq. 9.5 · guide pp. 151–153")
        self.header("9.1.4 · The Chapter 8 recipe, applied (guide p. 152)")
        self.tag("thesis")
        st = bullets(["**1.** normalise: every axis crossed at **±1**",
                      "**2.** a **homogeneous polynomial of even degree** (4 or 6)",
                      "**3.** every single-load term gets **coefficient 1**: capacities reproduced **exactly**",
                      "**4.** drop terms the **symmetries forbid**",
                      "**5.** least squares **f ≈ 0** at every 3DFE point, subject to **SOS-convexity**",
                      "H–M interaction variable in both formulas: **H̃ᵢ M̃ⱼ cos α_HM′**"], width_chars=60, size=26)
        for i, x in enumerate(st):
            self.say(["Following Chapter 8's five steps. First, the loads are normalised so the envelope crosses "
                      "every axis at plus or minus one.",
                      "Second, a homogeneous polynomial of even degree is chosen.",
                      "Third, every single load term gets coefficient one, so the uniaxial capacities are reproduced "
                      "exactly.",
                      "Fourth, terms that the symmetries of the problem forbid are dropped.",
                      "And fifth, the remaining coefficients make f close to zero at every finite element point, in a "
                      "least squares sense, subject to the polynomial being SOS convex, a sum of squares condition "
                      "that guarantees convexity.",
                      "In both new formulas, the H M interaction variable is our friend from the last scenes: H times "
                      "M times cos alpha."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.1.4 · Eq. 9.5, f₄ (guide p. 152)   with  X = H̃ᵢ M̃ⱼ cos α_HM′")
        self.tag("thesis")
        lines = [r"f_4=\tilde H_i^4+\tilde M_j^4+\tilde V^4+\tilde Q^4-1+I_{HM}+I_{VH}+I_{VM}+I_{QH}+I_{QM}"
                 r"+I_{VHM}+I_{QHM}",
                 r"I_{HM}=\tilde H_i^2X(-0.36)+X^2(0.9)+\tilde M_j^2X(-1.43)",
                 r"I_{VH}=\tilde H_i^2\tilde V^2(0.4),\qquad I_{VM}=\tilde M_j^2\tilde V^2(1.64)",
                 r"I_{QH}=\tilde H_i^2\tilde Q^2(2.61),\qquad I_{QM}=\tilde M_j^2\tilde Q^2(0.33)",
                 r"I_{VHM}=X\tilde V^2(0.84),\qquad I_{QHM}=X\tilde Q^2(-0.84)\qquad(9.5)"]
        eqs = VGroup(*[MathTex(l, font_size=34, color=INK) for l in lines]).arrange(DOWN, buff=0.32,
                                                                                      aligned_edge=LEFT)
        eqs.to_edge(UP, buff=1.45)
        self.say("Here's Equation 9.5, the degree four envelope f four. It answers: which combinations of torque, "
                 "vertical load, horizontal load and moment, acting in any directions, make the footing fail? First "
                 "line: four fourth powers, minus one, plus seven interaction terms. Each I is labelled by the loads "
                 "it couples.", Write(eqs[0]), run_time=3)
        self.say("The H M terms: H squared X times minus 0.36, X squared times 0.9, and M squared X times minus 1.43.",
                 Write(eqs[1]))
        self.say("Vertical load with H, 0.4, and with M, 1.64.", Write(eqs[2]))
        self.say("Torque with H, 2.61, and with M, 0.33.", Write(eqs[3]))
        self.say("And two three way terms: X V squared, 0.84, and X Q squared, minus 0.84.", Write(eqs[4]))
        note = self.box("thesis", "The planar VHM coefficients **(−0.36, 0.9, −1.43, 0.4, 0.84, 1.64)** are the "
                        "surface-footing f₄ values of **Table 8.1**: the planar part **is** the Chapter 8 fit; torque "
                        "terms and the angle extend it to 6DoF.", width_chars=60, size=24).to_edge(DOWN, buff=0.4)
        self.say("A lovely link: the planar coefficients are exactly the surface footing values of Table 8.1. So the "
                 "planar part of Equation 9.5 is the Chapter 8 fit, and the torque terms and the angle extend it to "
                 "six degrees of freedom.", FadeIn(note))
        self.clear_stage()
        self.header("9.1.4 · Reading f₄ in plain words (guide p. 153)")
        self.tag("interpretation")
        b = bullets(["each load alone uses up capacity through its **fourth power**",
                     "**positive** coefficient: the two loads **compete**, fail **sooner**",
                     "**negative** coefficient: they **help** each other, the envelope **bulges** out there",
                     "all **I = 0**: a **super-ellipsoid** (a generalised ellipsoid, exponents ≠ 2)",
                     "only **even powers of Ṽ, Q̃**; H and M only in combinations unchanged when **both flip**"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["In plain words. Each load on its own uses up capacity through its fourth power.",
                      "The I terms say how loads help or hinder each other. A positive coefficient means the two "
                      "loads compete, so together they fail sooner.",
                      "A negative one means they help each other, so the envelope bulges outward in that quadrant.",
                      "With every I set to zero, the envelope would be a super ellipsoid: a generalised ellipsoid "
                      "whose exponents needn't be two.",
                      "And notice the symmetries. Only even powers of V and Q appear, and H and M only appear in "
                      "combinations unchanged when both flip sign. Those are the symmetries of the tied, weightless "
                      "problem: reversing all loads, turning the footing through 180 degrees, and mirroring it."][i],
                     FadeIn(x))
        self.clear_stage()
        self.why("So why is the torque–H coefficient (2.61) eight times the torque–M one (0.33)?",
                 ["**Sliding** and **twisting** both draw on the **same** shear stress on the base, which can never "
                  "exceed **sᵤ**.",
                  "So they **compete strongly**: 2.61.",
                  "**Overturning** is resisted mainly by **normal** stresses and a deeper **scoop** of soil.",
                  "So torque **barely disturbs** it: 0.33.",
                  "Same logic: **I_VM 1.64 > I_VH 0.4**. V eats moment capacity faster than sliding capacity, as "
                  "**ξ_M** and **ξ_H** in Eq. 9.2 also said."],
                 kind="BUT WHY?",
                 narration=["Here's the physics, worked in the guide. Sliding and twisting both draw on the same "
                            "shear stress on the base, and that stress can never exceed s u.",
                            "So they compete strongly. Big coefficient, 2.61.",
                            "Overturning, on the other hand, is resisted mainly by normal stresses and by a deeper "
                            "scoop of soil under the footing.",
                            "So torque hardly disturbs it. Small coefficient, 0.33.",
                            "Same story for vertical load: 1.64 with moment, 0.4 with sliding. Vertical load eats "
                            "into moment capacity faster than into sliding capacity, exactly as Vulpe's shrink "
                            "factors said."])
        hp, hn, h0 = f4_M_at(0.5, +1), f4_M_at(0.5, -1), f4_M_at(0.5, +1, cosA=0.0)
        hq, mq = f4_capacity_under_Q(0.5)
        self.board("Worked numbers from Eq. 9.5 (illustration, guide p. 153)",
                   [(r"\tilde V=\tilde Q=0,\ \tilde H=0.5,\ \alpha=0:\ \ \tilde M=+%.2f\ \ \text{or}\ \ %.2f"
                     % (hp, hn),
                     "Take V and Q zero and H a half. For planar loading, solving f four equals zero gives M plus "
                     "1.16 when H and M share a sign, but minus 0.80 when they don't. Asymmetric."),
                    (r"\alpha=\pi/2:\ X=0\ \Rightarrow\ \tilde M=\pm%.2f" % h0,
                     "At alpha pi over two, every term with cos alpha vanishes, and M is plus or minus 0.98. "
                     "Symmetric, exactly as the mirror argument demands."),
                    (r"\tilde Q=0.5:\ \ \tilde H_{\max}=%.2f,\quad \tilde M_{\max}=%.2f" % (hq, mq),
                     "And a torque of a half cuts the pure horizontal capacity to 0.83 H nought, but the pure moment "
                     "capacity only to 0.96 M nought. Seventeen per cent versus four per cent: the opening "
                     "question, answered by those two coefficients.")],
                   kind="worked")
        self.header("9.1.4 · Eq. 9.5 at Ṽ = Q̃ = 0 (our drawing)")
        self.tag("worked")
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 5.2, 5.2, r"\tilde H", r"\tilde M").shift(LEFT * 2.8 +
                                                                                                     DOWN * 0.3)
        c0 = poly_from_points(ax[0], section_HM(lambda h, m: f4_footing(0, 0, h, m, 1.0)), color=ACCENT)
        c2 = poly_from_points(ax[0], section_HM(lambda h, m: f4_footing(0, 0, h, m, 0.0)), color=GOLD)
        self.play(FadeIn(ax))
        self.say("Here it is drawn. Blue, alpha zero: tilted, reaching further where H and M share a sign.",
                 Create(c0), run_time=2)
        self.say("Gold, alpha pi over two: the tilt is gone, symmetric about the M axis.", Create(c2), run_time=2)
        pts = VGroup(Dot(ax[0].c2p(0.5, hp), color=ACCENT), Dot(ax[0].c2p(0.5, hn), color=ACCENT),
                     Dot(ax[0].c2p(0.5, h0), color=GOLD), Dot(ax[0].c2p(0.5, -h0), color=GOLD))
        lg = VGroup(MathTex(r"\alpha_{HM'}=0", font_size=30, color=ACCENT),
                    MathTex(r"\alpha_{HM'}=\pi/2", font_size=30, color=GOLD)).arrange(DOWN, aligned_edge=LEFT
                                                                                       ).to_edge(RIGHT, buff=1.2)
        self.say("And our worked points sit right on them.", FadeIn(pts), FadeIn(lg))
        self.recap(["**f₄**: four 4th powers − 1 + seven **I** terms; X = **H̃ M̃ cos α**",
                    "planar part = **Table 8.1**; torque and angle extend it to 6DoF",
                    "**2.61 vs 0.33**: twisting competes with sliding, not with rocking",
                    "**+1.16 / −0.80** at α = 0, **±0.98** at π/2; Q̃ = 0.5 ⇒ **0.83 H₀, 0.96 M₀**"],
                   next_up="Next: more terms, better fit. The degree-6 envelope.")


# =====================================================================================
class S12_Eq96(C9Base):
    SECTION = "9.1.4 Eq. 9.6: the degree-6 envelope f6 and Table 9.2"

    def construct(self):
        self.hook("Twenty six interaction terms. Is that genius or overkill?",
                  ["The degree six formula answers the same question with more freedom.",
                   "More freedom means more terms. Many more.",
                   "So let's see what it buys us, and how we'd measure that fairly."])
        self.section("Section 12", "The degree-6 envelope f₆",
                     "thesis Section 9.1.4 · Eq. 9.6 · Table 9.2 · guide pp. 153–154")
        self.header("9.1.4 · Eq. 9.6, f₆ (guide p. 154)")
        self.tag("thesis")
        top = MathTex(r"f_6=\tilde H_i^6+\tilde M_j^6+\tilde V^6+\tilde Q^6-1+I_{HM}+I_{VH}+I_{VM}+I_{QH}+I_{QM}"
                      r"+I_{VHM}+I_{QHM}+I_{QV}+I_{QVH}+I_{QVM}+I_{QVHM}", font_size=30, color=INK
                      ).to_edge(UP, buff=1.4)
        self.play(Write(top), run_time=2)
        self.say("Equation 9.6. Four sixth powers, minus one, and eleven groups of interaction terms. Four groups are "
                 "new: torque with vertical load, alone and with H, M and X. Degree four simply had too few terms to "
                 "express those couplings.")
        keys = list(F6_TERMS.keys())
        def rows(ks):
            return [["Term", "Eq. 9.6"]] + [[k.replace("^2", "²").replace("^3", "³").replace("^4", "⁴"),
                                              f"{F6_TERMS[k][0]:g}"] for k in ks]
        t1 = table(rows(keys[:13]), [2.6, 1.5], size=19)
        t2 = table(rows(keys[13:]), [2.6, 1.5], size=19)
        tt = VGroup(t1, t2).arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(top, DOWN, buff=0.35)
        if tt.height > 5.4:
            tt.scale_to_fit_height(5.4).next_to(top, DOWN, buff=0.3)
        self.say("Here are all twenty six coefficients, with X again standing for H M cos alpha. You don't need to "
                 "memorise them. That's what code is for.", FadeIn(tt), run_time=2)
        self.say("Look at a few, though. H to the fourth Q squared, 4.56, and H squared Q to the fourth, 3.47: big, "
                 "torque and sliding still compete strongly. M squared V to the fourth, 4.72: vertical load still "
                 "eats moment capacity. And the planar coefficients match the surface footing values of Table 8.2, "
                 "just as f four matched Table 8.1.")
        self.clear_stage()
        self.header("9.1.4 · How good are the fits? Table 9.2 (guide p. 154)")
        self.tag("thesis")
        t = table([["Foundation", "Minimised f_obj, f₄", "Minimised f_obj, f₆"],
                   ["Surface footing", f"{TABLE_92['f4']}", f"{TABLE_92['f6']}"]], [3.4, 3.8, 3.8], size=26)
        self.play(FadeIn(t))
        self.say("Both formulas match the finite element points very well, in the thesis's Figures 9.4 to 9.7. The "
                 "minimised objective, the sum of squared misfits over all data points, was 114.46 for f four and "
                 "86.26 for f six. So f six agrees better, about 25 per cent less misfit.")
        w = self.box("caution", "**f_obj** is a **sum over every data point**: it grows with the number of points. "
                     "Fine for comparing **f₄ with f₆ on the same data**; **not** for comparing with Chapter 8's "
                     "**36.96** and **31.05**, which came from a **smaller planar** dataset.", width_chars=58,
                     size=26).next_to(t, DOWN, buff=0.6)
        self.say("A watch out from the guide. f obj is a sum over every data point, so it grows with the number of "
                 "points. It's fine for comparing f four and f six on the same data, but not for comparing with "
                 "Chapter 8's 36.96 and 31.05, which came from a smaller planar dataset. Don't conclude the fit got "
                 "worse!", FadeIn(w))
        self.clear_stage()
        self.board("Does f₆ agree with f₄? A quick check (worked here)",
                   [(r"\tilde V=\tilde Q=0,\ \alpha=\pi/2,\ \tilde H=0.5:",
                     "Let's test both at the same point. V and Q zero, alpha pi over two, H a half."),
                    (r"f_4:\ \tilde M=\pm%.2f,\qquad f_6:\ \tilde M=\pm%.2f"
                     % (f4_M_at(0.5, cosA=0.0), root_along(lambda m: f6_footing(0, 0, 0.5, m, 0.0))),
                     "f four gives M about 0.98. f six gives a similar value, computed from the printed "
                     "coefficients. The two formulas tell the same story; f six just follows the data more closely."),
                    (r"\text{one-off job to code, then free to use}",
                     "f six looks intimidating, but it's tedious rather than complicated. Code it once and it costs "
                     "nothing to use.")],
                   kind="worked")
        self.why("So which one goes into the computer model?",
                 ["**f₆** is **more accurate**.",
                  "**f₄** is **more concise**, so more convenient as a yield surface or plastic potential.",
                  "The thesis implements **f₄** as **f_base** (and **g_base**) for **L/D = 0**, and **recommends f₄** "
                  "generally: accurate enough, still concise."],
                 kind="BUT WHICH?")
        self.recap(["**f₆**: degree 6, **26** interaction coefficients incl. **Q–V** couplings",
                    "**Table 9.2**: f_obj **114.46 (f₄)** vs **86.26 (f₆)**",
                    "f_obj only compares formulas on the **same data**; **f₄** recommended"],
                   next_up="Next: what a computer actually needs: x and y components.")


# =====================================================================================
class S13_Components(C9Base):
    SECTION = "9.1.4 Eqs 9.7-9.13: the envelopes in x-y components"

    def construct(self):
        self.hook("A computer doesn't know what 'the angle between H and M′' means. It knows four numbers: Hx, Hy, Mx, "
                  "My. So how do we translate?",
                  ["Equations 9.5 and 9.6 use H i, M j and an angle along undefined axes.",
                   "A program works with components along x and y.",
                   "The translation turns out to be one dot product. And it reveals something beautiful."])
        self.section("Section 13", "Rewriting the envelopes in x–y components",
                     "thesis Section 9.1.4 · Eqs 9.7–9.13 · Fig. 9.2 · guide pp. 154–157")
        self.board("From an angle to a dot product (guide p. 155)",
                   [(r"\hat e_H\cdot\hat e_{M'}=\cos\alpha_{HM'}",
                     "Let e H, e M and e M prime be unit vectors along the H i, M j and M prime j axes. The dot product "
                     "of two unit vectors is the cosine of the angle between them."),
                    (r"H_iM_j\cos\alpha_{HM'}=H_iM_j\,\hat e_H\cdot\hat e_{M'}=(H_i\hat e_H)\cdot(M_j\hat e_{M'})="
                     r"\vec H_i\cdot\vec M'_j\quad(9.7)",
                     "So H M cos alpha is H M times that dot product. Move the scalar sizes inside the dot product, "
                     "and it's the horizontal load vector dotted with the turned moment vector. Equation 9.7."),
                    (r"\vec H_i=\vec H_r=[H_x,H_y]\ (9.8),\qquad \vec M_j=\vec M_r=[M_x,M_y]\ (9.9)",
                     "Now take them as the resultant lateral load and resultant moment, in components. Equations 9.8 "
                     "and 9.9."),
                    (r"\vec M'_r=[-M_y,\,M_x]\ \Rightarrow\ \vec H\cdot\vec M'=H_yM_x-H_xM_y\quad(9.10)",
                     "Turning the moment vector through a right angle gives minus M y, M x. Dot it with H x, H y: "
                     "H y M x minus H x M y. Equation 9.10."),
                    (r"\tilde H_i\tilde M_j\cos\alpha_{HM'}=\frac{H_yM_x-H_xM_y}{H_0M_0}=\tilde H_y\tilde M_x-"
                     r"\tilde H_x\tilde M_y\quad(9.11)",
                     "Divide by H nought M nought, and there it is, Equation 9.11. The interaction variable is "
                     "Martin's cross term from Equation 9.3! We said keep it in your pocket.")],
                   kind="thesis")
        self.header("9.1.4 · And the squared sizes (guide p. 155)")
        self.tag("thesis")
        e = MathTex(r"\tilde H_i^2\to\tilde H_x^2+\tilde H_y^2,\qquad \tilde M_j^2\to\tilde M_x^2+\tilde M_y^2",
                    font_size=42, color=INK).shift(UP * 1.6)
        self.play(Write(e))
        self.say("In the same way, the squared sizes become sums of squared components. H squared becomes H x squared "
                 "plus H y squared, and M squared becomes M x squared plus M y squared.")
        hx, hy, mx, my = 0.4, 0.3, 0.3, 0.0
        X0 = interaction(hx, hy, mx, my)
        th = np.deg2rad(37)
        c, s = np.cos(th), np.sin(th)
        X1 = interaction(c * hx - s * hy, s * hx + c * hy, c * mx - s * my, s * mx + c * my)
        chk = table([["Case", "H̃_yM̃_x − H̃_xM̃_y", "should be"],
                     ["H along y, M about x", "H M", "full product (α = 0)"],
                     ["H along x, M about x", "0·M − H·0 = 0", "zero (α = π/2)"],
                     ["(0.4, 0.3, 0.3, 0)", f"{X0:.3f}", "—"],
                     ["same, rotated 37°", f"{X1:.3f}", "unchanged"]], [4.4, 4.0, 3.6], size=22).next_to(e, DOWN,
                                                                                                      buff=0.5)
        self.say("Now some checks, worked in the guide. A horizontal load along y with a moment about x gives the "
                 "full product H M, as alpha zero requires. A load along x with the same moment gives zero, as alpha "
                 "pi over two requires.", FadeIn(chk))
        self.say("And rotate both loads together, here by 37 degrees: the cross term is unchanged. Because it's the "
                 "vertical component of the cross product M cross H, and turning the whole picture doesn't change "
                 "that.")
        self.clear_stage()
        self.why("Why is this the right form for a circular footing?",
                 ["A circle has **no preferred direction**: the envelope can't depend on how x and y are drawn.",
                  "All horizontal information now sits in **H̃ₓ² + H̃ᵧ²**, **M̃ₓ² + M̃ᵧ²** and **H̃ᵧM̃ₓ − H̃ₓM̃ᵧ**: "
                  "all **rotation invariant**.",
                  "And they're **plain polynomials** in six components: no angles, no |·|, no sgn.",
                  "So they're **easy to differentiate**: exactly what a yield surface needs."],
                 kind="BUT WHY?")
        self.header("9.1.4 · Watch out: 'clockwise' (guide p. 156)")
        self.tag("worked")
        ax = VGroup(Arrow(ORIGIN, UP * 1.6, buff=0, color=INK), Arrow(ORIGIN, RIGHT * 1.6, buff=0, color=INK))
        xl = MathTex("x", font_size=34, color=INK).next_to(ax[0], UP, buff=0.1)
        yl = MathTex("y", font_size=34, color=INK).next_to(ax[1], RIGHT, buff=0.1)
        arc = CurvedArrow(UP * 1.1 + RIGHT * 0.15, RIGHT * 1.1 + UP * 0.15, angle=-PI / 2.5, color=PURPLE)
        fig = VGroup(ax, xl, yl, arc).to_edge(LEFT, buff=1.5).shift(DOWN * 0.3)
        w = self.box("caution", "**[Mₓ, Mᵧ] → [−Mᵧ, Mₓ]** turns a vector from **x towards y**. In thesis Fig. 9.2 the "
                     "plan has **x up, y right**, so the turn **looks clockwise**: hence 'clockwise orthogonal' in "
                     "Def. 9.2. Draw the axes another way? **Trust the component formula, not the word.**",
                     width_chars=34, size=25).to_edge(RIGHT, buff=0.7)
        self.say("A watch out from the guide. Turning M x, M y into minus M y, M x rotates it from the x direction "
                 "towards y. In the thesis figure, the plan has x pointing up and y to the right, so that turn looks "
                 "clockwise. That's why Definition 9.2 says clockwise orthogonal. Draw the axes another way, and the "
                 "word changes but the formula doesn't. Trust the formula.", FadeIn(fig), FadeIn(w))
        self.clear_stage()
        self.header("9.1.4 · Eq. 9.12: f₄ in components (guide p. 156)  ·  X = H̃ᵧM̃ₓ − H̃ₓM̃ᵧ")
        self.tag("thesis")
        lines = [r"f_4=(\tilde H_x^2+\tilde H_y^2)^2+(\tilde M_x^2+\tilde M_y^2)^2+\tilde V^4+\tilde Q^4-1+\sum I",
                 r"I_{HM}=(\tilde H_x^2+\tilde H_y^2)X(-0.35)+X^2(0.89)+(\tilde M_x^2+\tilde M_y^2)X(-1.43)",
                 r"I_{VH}=(\tilde H_x^2+\tilde H_y^2)\tilde V^2(0.4),\quad I_{VM}=(\tilde M_x^2+\tilde M_y^2)"
                 r"\tilde V^2(1.66)",
                 r"I_{QH}=(\tilde H_x^2+\tilde H_y^2)\tilde Q^2(2.6),\quad I_{QM}=(\tilde M_x^2+\tilde M_y^2)"
                 r"\tilde Q^2(0.34)",
                 r"I_{VHM}=X\tilde V^2(0.82),\qquad I_{QHM}=X\tilde Q^2(-0.85)\qquad(9.12)"]
        eqs = VGroup(*[MathTex(l, font_size=32, color=INK) for l in lines]).arrange(DOWN, buff=0.3,
                                                                                      aligned_edge=LEFT
                                                                                      ).to_edge(UP, buff=1.4)
        self.say("Here's Equation 9.12, f four in components. Same structure, with H squared replaced by the sum of "
                 "component squares and X by the cross term. This is the form that goes into a program.",
                 LaggedStart(*[Write(x) for x in eqs], lag_ratio=0.3), run_time=4)
        n = self.box("caution", "The printed coefficients differ slightly from Eq. 9.5 (**−0.35 vs −0.36**, **1.66 vs "
                     "1.64** …): at most **0.02** for f₄, up to **~0.3** for f₆ (Eq. 9.13: **4.41 vs 4.72** in I_VM). "
                     "The thesis doesn't explain why. Base **Set 1** (Table 9.5, L/D = 0) uses the **Eq. 9.12** "
                     "values.", width_chars=60, size=24).to_edge(DOWN, buff=0.35)
        self.say("One more note. The thesis prints slightly different coefficients here than in Equation 9.5: minus "
                 "0.35 instead of minus 0.36, and so on. At most 0.02 for f four, up to about 0.3 for f six, for "
                 "example 4.41 against 4.72. The thesis doesn't say why; they're reproduced as printed. And the base "
                 "yield surface used later for L over D zero uses the Equation 9.12 values.", FadeIn(n))
        self.clear_stage()
        self.check("Hₓ = 0, Hᵧ = 0.5, Mₓ = 0.6, Mᵧ = 0 (normalised). What is the interaction variable X?",
                   ["0", "0.30", "−0.30", "0.61"], correct=1,
                   explanation=["X equals H y M x minus H x M y, which is 0.5 times 0.6 minus zero: 0.30. Load along y, "
                                "moment about x: planar, same sense, alpha zero."])
        self.recap(["**Eq. 9.7**: H M cos α = **H⃗ · M⃗′**", "**Eq. 9.11**: X = **H̃ᵧM̃ₓ − H̃ₓM̃ᵧ** (Martin's cross "
                    "term)", "rotation-invariant, plain polynomial: **easy to differentiate**",
                    "**Eqs 9.12–9.13**: the program forms (coefficients printed slightly differently)"],
                   next_up="Next: does f₄ actually work inside oxCaisson-LEPP?")


# =====================================================================================
class S14_FootingLEPP(C9Base):
    SECTION = "9.1.5 oxCaisson-LEPP for L/D = 0: Fig. 9.8 and the comparisons"

    def construct(self):
        self.hook("The vertical load never changes. Yet the footing keeps sinking. How?",
                  ["Time to put f four to work, as the base spring yield surface of a caisson with no skirt.",
                   "The test will produce a little puzzle about settlement.",
                   "And a speed result worth writing home about."])
        self.section("Section 14", "oxCaisson-LEPP for L/D = 0, and the verdict on the footing formulas",
                     "thesis Section 9.1.5 · Figs 9.8–9.10 · guide pp. 157–158")
        self.header("9.1.5 · Into the model (guide p. 157)")
        self.tag("thesis")
        b = bullets(["**f₄** implemented as the yield surface **f_base** for **L/D = 0**",
                     "and as its plastic potential **g_base**: **associated flow**",
                     "uniaxial capacities from **Table 9.1**; elastic behaviour from the **Chapter 3** soil reactions",
                     "check (Fig. 9.8): sequential swipe in **HM**, planar **α = 0**, **Ṽ = 0.25**, **Q̃ = 0**"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["f six is more accurate, but f four is more concise, so f four was implemented in oxCaisson L E "
                      "P P as the yield surface of the base soil reaction for a caisson with L over D zero.",
                      "And also as its plastic potential: associated flow.",
                      "The uniaxial capacities come from Table 9.1, and the elastic behaviour from the linear elastic "
                      "soil reactions of Chapter 3.",
                      "The check, Figure 9.8, is a sequential swipe test in H M space under planar loading, with a "
                      "quarter of the vertical capacity held constant and no torque."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.1.5 · The result (guide p. 157)")
        self.tag("thesis")
        t = table([["Quantity", "3DFE", "oxCaisson-LEPP"],
                   ["HM failure envelope", "—", "matches very well"],
                   ["load–displacement curves", "—", "minor differences"],
                   ["settlement S_z/D during swipe", f"{FOOTING_CHECK['Sz_3dfe']}", f"{FOOTING_CHECK['Sz_lepp']}"],
                   ["run time", "1.7 h", "14 s (15 s explicit)"]], [5.0, 2.6, 4.2], size=24)
        self.play(FadeIn(t))
        self.say("Overall, the oxCaisson L E P P predictions match the finite element results very well: the H M "
                 "envelope and the load displacement curves. There are minor differences. The total vertical "
                 "displacement caused by keeping V at a quarter during the swipe is 0.00635 D in the finite elements, "
                 "and 0.0108 D in oxCaisson L E P P.")
        self.clear_stage()
        self.why("Why does a constant vertical load cause settlement at all?",
                 ["While the footing **yields**, associated flow makes the **plastic displacement** point along the "
                  "**outward normal** of the yield surface.",
                  "At **Ṽ = 0.25**, **∂f/∂Ṽ > 0**: that normal has a **downward** component.",
                  "So every swipe step adds a little **plastic settlement**, though V never changes.",
                  "Total settlement depends on the **slope** of the surface in the V direction.",
                  "Small differences between fitted f₄ and the true surface, plus the **one-surface** idealisation, "
                  "explain **0.6 % vs 1.1 % of D**, while the **failure loads agree**."],
                 kind="BUT HOW?")
        self.board("The settlement in numbers (worked from Eq. 9.5)",
                   [(r"\frac{\partial f_4}{\partial\tilde V}=4\tilde V^3+2\tilde V\big(0.4\tilde H^2+1.64\tilde M^2"
                     r"+0.84X\big)",
                     "Differentiate f four with respect to V, at zero torque. Four V cubed, plus two V times the V "
                     "coupling terms."),
                    (r"\tilde V=0.25:\ \ 4(0.25)^3=0.0625>0,\ \text{plus }0.5(\dots)",
                     "At V a quarter, the first part alone is 0.0625, positive, and the coupling part adds more "
                     "wherever H and M are large. So the normal points downward: settlement."),
                    (r"d\vec u^{\,p}=d\lambda\,\nabla f\ \Rightarrow\ du_z^p\propto\partial f/\partial\tilde V",
                     "Associated flow: the plastic displacement increment is d lambda times the gradient. Its "
                     "vertical part is proportional to that V derivative, so any error in the V slope shows up "
                     "directly as an error in settlement.")],
                   kind="worked")
        self.header("9.1.5 · Speed (guide p. 157)")
        self.tag("worked")
        sp = MathTex(r"1.7\ \text{h}=6120\ \text{s},\qquad \frac{6120}{14}\approx%d\ \approx 440\times" %
                     round(FOOTING_CHECK['t_3dfe'] / FOOTING_CHECK['t_lepp']), font_size=48, color=GOLD)
        self.play(Write(sp))
        self.say("And speed. oxCaisson L E P P took fourteen seconds to generate the data points of Figure 9.8, "
                 "fifteen with an explicit integration algorithm, against 1.7 hours for the finite elements. 1.7 "
                 "hours is 6120 seconds; divided by 14, that's about 440 times faster. Time to make a cup of tea, "
                 "versus time to blink.")
        self.clear_stage()
        self.header("9.1.5 · The verdict on the footing formulas (guide p. 157–158)")
        self.tag("thesis")
        v = table([["Formula", "6DoF?", "α-effect?", "all quadrants?", "convex, consistent?"],
                   ["Eq. 9.1", "no Q", "—", "yes", "not guaranteed"],
                   ["Eq. 9.2", "no", "—", "no (M, V < 0)", "no"],
                   ["Eq. 9.3", "yes", "yes (cross term)", "yes", "no capacity at Ṽ = 0"],
                   ["Eq. 9.4", "yes", "no", "no (Q, V, M < 0; Ṽ = 1)", "no"],
                   ["f₄, f₆", "yes", "yes", "yes", "yes (SOS)"]], [2.0, 1.4, 2.6, 3.6, 3.2], size=20)
        self.play(FadeIn(v))
        self.say("Now the verdict against the earlier formulas. Under six degree of freedom loading, f four and f six "
                 "are more accurate than Equation 9.4, and capture how the H M asymmetry changes with alpha. Equation "
                 "9.4 doesn't vary with alpha at all, so it gives wrong, asymmetric envelopes at pi over two. And it's "
                 "undefined for negative moments.")
        self.say("Under planar loading, Figure 9.9, f four and f six are significant improvements on Equations 9.1, "
                 "9.2 and 9.4. Of those, 9.4 is generally the most accurate, but only 9.1 is defined in all quadrants "
                 "and could serve as a yield surface.")
        self.say("In the other planes, Figure 9.10, the V H, V M, Q H and Q M envelopes, f four and f six agree "
                 "excellently with the finite elements. Equation 9.4 is defined only for V from zero up to, but not "
                 "including, one, because of the singularity there.")
        self.say("And compared with Equation 9.3: all are simple polynomials, and 9.3 has the cross term, so it gets "
                 "the symmetry at pi over two right. The differences are the degree, the fact that 9.3 isn't "
                 "homogeneous, and the new formulas' torque cross terms, which 9.3 lacks.")
        self.clear_stage()
        self.header("9.1.5 · Strengths and limitations (guide p. 158)")
        self.tag("thesis")
        sl = VGroup(
            self.box("reason", "**Strengths.** Simple polynomials, **easy to differentiate and integrate**; **globally "
                     "convex** and **thermodynamically consistent**; defined **everywhere**, no singularities.",
                     width_chars=30, size=24),
            self.box("caution", "**Limitations.** f₆ is **long**: an inconvenience for a quick ULS check. But it's "
                     "**tedious, not complicated**, and coding it is a **one-off** job. **f₄ recommended**: accurate "
                     "enough, still concise.", width_chars=30, size=24)
        ).arrange(RIGHT, buff=0.5, aligned_edge=UP)
        self.say("Strengths: the new formulas are simple polynomials, easy to differentiate and integrate, which suits "
                 "them as yield functions. They're guaranteed globally convex and thermodynamically consistent, and "
                 "defined everywhere.", FadeIn(sl[0]))
        self.say("The limitation: f six is long, an inconvenience for simple design jobs. But it's tedious rather "
                 "than complicated, and coding it is a one off. Even so, f four is generally recommended, because "
                 "it's accurate enough while still concise.", FadeIn(sl[1]))
        self.check("In the Fig. 9.8 check, oxCaisson-LEPP and 3DFE agree on the failure loads but not quite on the "
                   "settlement. The most likely reason is…",
                   ["the vertical load drifts during the swipe", "the slope ∂f/∂Ṽ of fitted f₄ differs slightly from "
                    "the true surface", "the footing is not rigid in oxCaisson-LEPP",
                    "3DFE uses Tresca soil"], correct=1,
                   explanation=["With associated flow, settlement under constant V comes from the V component of the "
                                "gradient. Small slope errors in the fitted surface, and the one surface idealisation, "
                                "change the settlement even when the failure points match."])
        self.recap(["**f₄** = f_base = g_base for **L/D = 0**; matches 3DFE very well",
                    "settlement under constant V: **∂f/∂Ṽ > 0** + associated flow (**0.6 % vs 1.1 % D**)",
                    "**14 s vs 1.7 h ≈ 440×** faster", "f₄, f₆ beat Eqs 9.1–9.4; **f₄ recommended**"],
                   next_up="Half time! Next: caissons, and what was known about skirted foundations.")
