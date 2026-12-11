"""Part I, Chapter 9 (scenes 22-28): the spring yield surface formula (Eq. 9.27, Tables 9.4-9.5), the blends
(Eqs 9.28-9.29), Theorem 9.6, the x-y component form (Eq. 9.30), the full oxCaisson-LEPP recipe, its check against
3DFE (Figs 9.24-9.25) and the chapter summary.

Source: guide pp. 166-179 (thesis Sections 9.2.4-9.2.5 and 9.3). The blend tables, diagonal reaches, the convexity
and Euler derivations, the Eq. 9.30 worked example, the example caisson, the statics of H and M and the timing
estimates are the guide's worked additions (marked)."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S22_Eq927(C9Base):
    SECTION = "9.2.4 One formula for every spring: Eq. 9.27 and Tables 9.4-9.5"

    def construct(self):
        self.hook("Nine fitted surfaces, two springs, four reactions each. How many formulas do you need?",
                  ["Just one.",
                   "The footing formula f four comes back, in lower case, with one extra term.",
                   "And its coefficients turn out to tell a physical story."])
        self.section("Section 22", "Eq. 9.27: the spring yield surface",
                     "thesis Section 9.2.4 · Eq. 9.27 · Tables 9.4–9.5 · guide pp. 166–167")
        self.board("Eq. 9.27 (guide p. 166)",
                   [(r"f=\tilde h_i^4+\tilde m_j^4+\tilde v^4+\tilde q^4-1+I_{hm}+I_{vh}+I_{vm}+I_{qh}+I_{qm}+I_{qv}"
                     r"+I_{vhm}+I_{qhm}",
                     "Here it is. The pure terms: h tilde to the four, plus m tilde to the four, plus v tilde to the "
                     "four, plus q tilde to the four, minus one. Then eight interaction terms."),
                    (r"X=\tilde h_i\tilde m_j\cos\alpha_{hm'}",
                     "Let me call the h m coupling variable X: h tilde times m tilde times cos alpha h m prime."),
                    (r"I_{hm}=a_1\tilde h_i^2X+a_2X^2+a_3\tilde m_j^2X",
                     "The h m interaction: a one h squared X, plus a two X squared, plus a three m squared X."),
                    (r"I_{vh}=a_4\tilde h_i^2\tilde v^2,\ I_{vhm}=a_5X\tilde v^2,\ I_{vm}=a_6\tilde m_j^2\tilde v^2",
                     "Vertical with lateral, with the h m coupling, and with moment: a four, a five and a six."),
                    (r"I_{qh}=a_7\tilde h_i^2\tilde q^2,\ I_{qhm}=a_8X\tilde q^2,\ I_{qm}=a_9\tilde m_j^2\tilde q^2,"
                     r"\ I_{qv}=a_{10}\tilde v^2\tilde q^2",
                     "Torsion with lateral, coupling and moment: a seven, a eight, a nine. And the new one: a ten times v "
                     "squared q squared, coupling vertical and torsional reactions.")],
                   kind="thesis", size=32)
        n = self.box("caution", "The thesis lists **a₁ … a₉** as the arguments of Eq. 9.27, but **ten** parameters "
                     "appear: **a₁₀** multiplies **ṽ²q̃²** (guide p. 166).", width_chars=56, size=26)
        self.say("It's Eq. 9.5 again, with lower case reactions in place of global loads and one extra term. A small "
                 "slip to note: the thesis lists a one to a nine as arguments, but ten parameters appear. a ten "
                 "multiplies v squared q squared.", FadeIn(n))
        self.clear_stage()
        self.header("Tables 9.4 and 9.5 · the fitted coefficients (guide pp. 166–167)")
        self.tag("thesis")
        rows = [["", "skirt 0.25", "0.5", "1", "2", "base 0", "0.25", "0.5", "1", "2"]]
        for k in range(10):
            rows.append([f"a{k + 1}"] + [f"{TABLE_94[L][k]:g}" for L in (0.25, 0.5, 1, 2)] +
                        [f"{TABLE_95[L][k]:g}" for L in (0, 0.25, 0.5, 1, 2)])
        t = table(rows, [0.8] + [1.25] * 9, size=19)
        if t.height > 6.0:
            t.scale_to_fit_height(6.0)
        t.shift(DOWN * 0.3)
        self.play(FadeIn(t))
        self.say("Here are all the fitted coefficients: four skirt sets at L over D a quarter, a half, one and two, and "
                 "five base sets from zero to two.")
        self.say("Two checks. Base set one, L over D zero, reproduces the footing's f four, as it should. And the base "
                 "never needs a v q interaction: a ten is zero for every base set.")
        self.clear_stage()
        self.why("What do the big coefficients mean? (interpretation, guide p. 167)",
                 ["Big **positive** coefficient ⇒ the two reactions **draw on the same resistance**: using one leaves "
                  "less for the other.",
                  "**Skirt:** v, m and q all come from **shear on the skirt wall** ⇒ **a₆ = 4.4–5.8**, **a₁₀ = "
                  "2.1–3.8**. h comes mainly from **normal pressure** ⇒ **a₇** small.",
                  "**Base:** h and q both use **shear on the base plane** ⇒ **a₇ = 2.6–3.2**. v is a **normal** "
                  "stress ⇒ torsion and vertical don't compete ⇒ **a₁₀ = 0**."],
                 kind="BUT WHY?",
                 narration=["Here's how to read them. A large positive coefficient means the two reactions draw on the "
                            "same resistance: using one leaves less of it for the other, so the surface is pulled in.",
                            "On the skirt, the vertical, moment and torsional reactions all come from shear on the "
                            "skirt wall. So a six, moment with vertical, is between 4.4 and 5.8, and a ten, torsion "
                            "with vertical, is between 2.1 and 3.8. The lateral reaction comes mainly from normal "
                            "pressure on the wall, so a seven, lateral with torsion, is small.",
                            "On the base the pattern flips. Lateral and torsional reactions both use shear on the base "
                            "plane, so a seven is large, 2.6 to 3.2. The vertical reaction is a normal stress, so "
                            "torsion and vertical don't compete, and a ten is zero. The numbers make physical sense!"])
        self.header("Eq. 9.27 · two surfaces in the hm plane (our drawing, ṽ = q̃ = 0, α = 0)")
        self.tag("worked")
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 5.2, 5.2, r"\tilde h", r"\tilde m").shift(LEFT * 2.4 +
                                                                                                     DOWN * 0.4)
        fs = poly_from_points(ax[0], section_HM(lambda h, m: eq927_hm(h, m, TABLE_94[0.5])), color=GOLD)
        fb = poly_from_points(ax[0], section_HM(lambda h, m: eq927_hm(h, m, TABLE_95[0.5])), color=PURPLE)
        circ = poly_from_points(ax[0], section_HM(lambda h, m: h ** 4 + m ** 4 - 1), color=MUTED, width=2)
        lg = VGroup(T("skirt, L/D = 0.5", size=24, color=GOLD), T("base, L/D = 0.5", size=24, color=PURPLE),
                    T("no interaction (h⁴ + m⁴ = 1)", size=24, color=MUTED)).arrange(DOWN, aligned_edge=LEFT
                                                                                    ).to_edge(RIGHT, buff=0.5)
        self.play(FadeIn(ax))
        self.say("To see it, here's the no interaction shape in grey, h to the four plus m to the four equals one. It "
                 "passes through plus and minus one on each axis.", Create(circ), FadeIn(lg[2]))
        self.say("The skirt surface for L over D a half, in gold: strongly pulled in along one diagonal and pushed out "
                 "along the other. And the base, in purple: rounder. Every surface passes through plus and minus one "
                 "on the axes, because the capacities already set the size. The coefficients only shape what's in "
                 "between.", Create(fs), Create(fb), FadeIn(lg[:2]))
        self.recap(["**Eq. 9.27** = Eq. 9.5 in lower case + **I_qv = a₁₀ ṽ²q̃²** (ten parameters, not nine)",
                    "Tables 9.4/9.5: 4 skirt sets, 5 base sets; base Set 1 = footing **f₄**; base **a₁₀ = 0**",
                    "big coefficient ⇒ shared resistance: skirt **a₆, a₁₀** large; base **a₇** large"],
                   next_up="Next: what if your caisson has L/D = 0.6?")


# =====================================================================================
class S23_Blend(C9Base):
    SECTION = "9.2.4 Eqs 9.28-9.29: a formula for any L/D"

    def construct(self):
        self.hook("Your caisson has L/D = 0.6. The tables stop at 0.5 and 1. Round to the nearest?",
                  ["Rounding would make the capacity jump as you change the design.",
                   "And Chapter 10's optimiser changes L in small steps. A jump would wreck it.",
                   "So the thesis blends. Let's see how, and why it's secretly simple."])
        self.section("Section 23", "Blending: Eqs 9.28 and 9.29",
                     "thesis Section 9.2.4 · Eqs 9.28–9.29 · guide pp. 167–170")
        self.board("Eqs 9.28–9.29 (guide p. 167)",
                   [(r"f^{\rm skirt}=e^{-2(L/D)^2}f_0^{\rm skirt}+\big(1-e^{-2(L/D)^2}\big)f_1^{\rm skirt}\quad(9.28)",
                     "The skirt yield surface for any L over D: e to the minus two L over D squared times f nought, plus "
                     "one minus that weight, times f one."),
                    (r"f^{\rm base}=e^{-100L/D}f_0^{\rm base}+\big(1-e^{-100L/D}\big)f_1^{\rm base}\quad(9.29)",
                     "And the base: e to the minus one hundred L over D times f nought, plus one minus that, times f "
                     "one."),
                    (r"f_0^{\rm skirt},f_1^{\rm skirt}:\ \text{Table 9.4 Sets 1, 4};\ \ f_0^{\rm base},f_1^{\rm base}:"
                     r"\ \text{Table 9.5 Sets 1, 3}",
                     "The skirt anchors are Table 9.4 sets one and four, L over D a quarter and two. The base anchors "
                     "are Table 9.5 sets one and three: the surface footing, and L over D a half. L over D is fixed "
                     "for a given caisson, so the weights are constants during an analysis.")],
                   kind="thesis", size=34)
        self.header("Eqs 9.28–9.29 · how the weights behave (worked in the guide, p. 168)")
        self.tag("worked")
        ax = Axes(x_range=[0, 2, 0.5], y_range=[0, 1.05, 0.25], x_length=7.0, y_length=4.2,
                  axis_config=dict(color=MUTED, include_numbers=True, font_size=20,
                                   decimal_number_config=dict(num_decimal_places=2, color=MUTED))
                  ).shift(LEFT * 2.0 + DOWN * 0.4)
        xl = MathTex("L/D", font_size=30, color=INK).next_to(ax.x_axis, RIGHT)
        L = np.linspace(0, 2, 201)
        cs = curve(ax, L, w_skirt(L), color=GOLD)
        cb = curve(ax, L, w_base(L), color=PURPLE)
        lg = VGroup(T("skirt weight e^(−2(L/D)²)", size=22, color=GOLD),
                    T("base weight e^(−100 L/D)", size=22, color=PURPLE)).arrange(DOWN, aligned_edge=LEFT
                                                                                 ).to_edge(RIGHT, buff=0.4).shift(UP)
        self.play(FadeIn(ax), FadeIn(xl))
        self.say("Here are the two weights on f nought. The skirt weight is a bell: flat at zero, a half at L over D "
                 "0.59, and negligible beyond 1.5. A gradual hand over.", Create(cs), FadeIn(lg[0]))
        self.say("The base weight drops like a stone: 0.37 at L over D 0.01, 0.0067 at 0.05. Every practical caisson "
                 "gets the L over D a half base surface, yet the formula still joins on continuously to the footing at "
                 "zero.", Create(cb), FadeIn(lg[1]))
        nt = bullets(["at L/D = 0.25 the skirt is **88 % Set 1, 12 % Set 4**: the anchors aren't reproduced exactly",
                      "Sets 2 and 3 aren't used; the blend must approximate them"], width_chars=34, size=21
                     ).next_to(lg, DOWN, buff=0.4).align_to(lg, LEFT)
        self.say("Notice: even at L over D a quarter, the skirt surface is 88 per cent set one and 12 per cent set four. "
                 "And sets two and three aren't used at all. The blend has to approximate them. Does it? Let's see.",
                 FadeIn(nt))
        self.clear_stage()
        self.board("The blend is Eq. 9.27 with averaged coefficients (derivation, guide p. 169)",
                   [(r"f=P+\sum_k a_kT_k,\qquad P=\tilde h^4+\tilde m^4+\tilde v^4+\tilde q^4-1",
                     "Write Eq. 9.27 as P plus the sum of a k times T k, where P is common to every set, and T k is "
                     "the product of reactions that a k multiplies."),
                    (r"wf_0+(1-w)f_1=(w+1-w)P+\sum_k\big(wa_k^{(0)}+(1-w)a_k^{(1)}\big)T_k",
                     "Mix with weights w and one minus w."),
                    (r"=P+\sum_k\bar a_kT_k,\qquad \bar a_k=wa_k^{(0)}+(1-w)a_k^{(1)}",
                     "The weights add to one, so P survives unchanged. The blend is again Eq. 9.27, with each "
                     "coefficient replaced by the weighted average of its two anchor values. One routine, ten "
                     "numbers per spring.")],
                   kind="derivation", size=34)
        self.why("And why does the blend still pass through ±1 on the axes?",
                 ["With **one** reaction non-zero, **every interaction term vanishes**: f = x̃⁴ − 1, whatever the "
                  "coefficients.",
                  "So the blend changes only the **shape between the axes**; Eqs 9.19–9.26 still set the **size**.",
                  "A **common normalised** base surface ≠ a **common base strength**: v₀ᵇ and h₀ᵇ still grow with L/D."],
                 kind="BUT WHY?")
        rows = [["coef.", "blend 0.5", "Set 2", "blend 1", "Set 3"]]
        b5, b1 = blend(0.5), blend(1.0)
        for k in range(10):
            rows.append([f"a{k + 1}", f"{b5[k]:.2f}", f"{TABLE_94[0.5][k]:g}", f"{b1[k]:.2f}", f"{TABLE_94[1][k]:g}"])
        self.header("Eq. 9.28 · blend vs the directly fitted sets (worked in the guide, p. 169)")
        self.tag("worked")
        t = table(rows, [1.0, 1.6, 1.4, 1.6, 1.4], size=19)
        if t.height > 5.6:
            t.scale_to_fit_height(5.6)
        t.to_edge(LEFT, buff=0.6).shift(DOWN * 0.3)
        self.play(FadeIn(t))
        self.say("Here are the blended skirt coefficients beside the directly fitted sets. Single coefficients can "
                 "differ a lot: a five is minus 2.56 in the blend but minus 3.44 in set two. Worrying?")
        tp5, tm5 = diag_reach(b5)
        tp2, tm2 = diag_reach(TABLE_94[0.5])
        tp1, tm1 = diag_reach(b1)
        tp3, tm3 = diag_reach(TABLE_94[1])
        dr = VGroup(MathTex(r"t_\pm=(2\pm a_1+a_2\pm a_3)^{-1/4}", font_size=34, color=GOLD),
                    T(f"L/D 0.5: blend {tp5:.3f}, {tm5:.3f} | Set 2 {tp2:.3f}, {tm2:.3f}", size=21, color=INK),
                    T(f"L/D 1: blend {tp1:.3f}, {tm1:.3f} | Set 3 {tp3:.3f}, {tm3:.3f}", size=21, color=INK),
                    T("within about 2 % and 4 %: compare surfaces, not coefficients", size=21, color=GREEN)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(t, RIGHT, buff=0.5)
        self.say("No, because the coefficients act together. Compare surfaces instead. In the h m plane, along the "
                 "diagonal h equals m equals t, Eq. 9.27 gives t to the four times two plus a one plus a two plus a "
                 "three equals one. Along the other diagonal the signs of a one and a three flip.", Write(dr[0]))
        self.say(f"At L over D a half, the blend reaches {tp5:.3f} and {tm5:.3f}, against {tp2:.3f} and {tm2:.3f} for "
                 f"set two. At one: {tp1:.3f} and {tm1:.3f}, against {tp3:.3f} and {tm3:.3f}. Within about two and four "
                 "per cent. Compare surfaces, not coefficients.", FadeIn(dr[1:]))
        self.clear_stage()
        self.why("Why does the base switch almost at once? (guide p. 170)",
                 ["Fitted base surfaces for **L/D > 0** follow **no simple trend**: from 0 to 0.25 they **shrink**, then "
                  "**grow** again up to 2.",
                  "A smooth one-way blend footing → L/D = 2 would **misrepresent** that.",
                  "Diagonal reach: footing **t₊ = 0.974**; skirted **0.761, 0.770, 0.824, 0.787**. The big change "
                  "happens **as soon as a skirt exists**.",
                  "Set 3 stays within **≈ 8 %** of the other skirted sets; **t₊/t₋**: 1.43 footing vs **1.22** Set 3: "
                  "**rounder**, as Fig. 9.15 showed.",
                  "Why Set 3 exactly isn't stated; plausibly a **representative mid-range** set."],
                 kind="BUT WHY?")
        self.check("At L/D = 0.75, what is the skirt weight on Set 1, and what a₆ does Eq. 9.28 use?",
                   ["0.32, a₆ ≈ 4.89", "0.57, a₆ ≈ 5.23", "0.75, a₆ ≈ 5.48", "0.10, a₆ ≈ 4.57"], correct=0,
                   explanation=["w is e to the minus two times 0.75 squared, e to the minus 1.125, about 0.32. So a six "
                                "is 0.32 times 5.83 plus 0.68 times 4.43, about 4.89."])
        self.recap(["**Eq. 9.28** skirt: weight **e^{−2(L/D)²}** on Set 1, rest on Set 4 (gradual, half at 0.59)",
                    "**Eq. 9.29** base: **e^{−100L/D}** on footing, rest on Set 3 (switches at once)",
                    "blend = Eq. 9.27 with **averaged coefficients**; size still from Eqs 9.19–9.26",
                    "diagonal reaches agree within **2–4 %**: compare **surfaces**, not coefficients"],
                   next_up="Next: the averaged coefficients were never certified. Are the blends still safe?")


# =====================================================================================
class S24_Theorem96(C9Base):
    SECTION = "9.2.4 Theorem 9.6: the blends stay convex and consistent"

    def construct(self):
        self.hook("The SOS optimiser certified the fitted sets. The blends use brand new numbers. Are they still "
                  "safe?",
                  ["Chapter 8 taught us two non-negotiables: convexity and thermodynamic consistency.",
                   "The blended coefficients never went through the SOS certificate.",
                   "So the thesis proves a theorem. Three steps, all of them friendly."])
        self.section("Section 24", "Theorem 9.6",
                     "thesis Section 9.2.4 · Theorem 9.6 · guide pp. 170–171")
        thm = self.box("thesis", "**Theorem 9.6.** Eqs 9.28 and 9.29 are **convex** and **thermodynamically "
                       "consistent** for **L/D ≥ 0**.", width_chars=54, size=30, title="THEOREM")
        self.say("Theorem 9.6. Equations 9.28 and 9.29 are convex and thermodynamically consistent for L over D greater "
                 "than or equal to zero.", FadeIn(thm))
        self.clear_stage()
        self.header("Theorem 9.6 · the proof in three steps (guide p. 171)")
        self.tag("thesis")
        b = bullets(["**1.** f₀ and f₁ (skirt and base) are convex and consistent: the **SOS optimisation constrained "
                     "them** to be",
                     "**2. Convexity:** for L/D ≥ 0 both weights are **≥ 0**; a non-negative weighted sum of convex "
                     "functions is convex (Boyd & Vandenberghe 2004)",
                     "**3. Consistency:** the weights also **sum to 1** ⇒ a convex combination ⇒ since f₀, f₁ ≥ −1, so "
                     "is the blend ⇒ the homogeneous part is **≥ 0**, which is sufficient"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["Step one. The four anchors are convex and thermodynamically consistent, because the S O S "
                      "optimisation constrained them to be.",
                      "Step two, convexity. For L over D at least zero, both weights are non-negative. And a "
                      "non-negative weighted sum of convex functions is convex.",
                      "Step three, consistency. The weights also add up to one, so the blend is a convex combination. "
                      "Both anchors are at least minus one, so the blend is too. Drop the minus one, and the "
                      "homogeneous part is non-negative. That's enough for thermodynamic consistency."][i], FadeIn(x))
        self.clear_stage()
        self.board("Why step 2 holds (derivation, guide p. 171)",
                   [(r"f(\theta\mathbf r_1+(1-\theta)\mathbf r_2)=wf_0(\cdot)+(1-w)f_1(\cdot)",
                     "Take any two reaction states r one and r two, any theta between zero and one, and the constant "
                     "weight w."),
                    (r"\le w\big[\theta f_0(\mathbf r_1)+(1-\theta)f_0(\mathbf r_2)\big]+(1-w)\big[\theta f_1(\mathbf "
                     r"r_1)+(1-\theta)f_1(\mathbf r_2)\big]",
                     "Apply convexity of f nought and f one term by term. Because w and one minus w are both "
                     "non-negative, neither inequality flips."),
                    (r"=\theta f(\mathbf r_1)+(1-\theta)f(\mathbf r_2)\quad\checkmark",
                     "Regroup, and that's exactly the definition of convexity for f.")],
                   kind="derivation", size=32)
        self.why("So why does the theorem need L/D ≥ 0?",
                 ["For **L/D < 0**, **e^{−100L/D} > 1** and **1 − e^{−100L/D} < 0**.",
                  "A **negative weight** flips one inequality, and convexity could break.",
                  "Background: the same argument works for **SOS-convexity** too: a non-negative combination of sums of "
                  "squares is a sum of squares."],
                 kind="BUT WHY?")
        self.board("Why step 3 is enough (derivation, guide p. 171)",
                   [(r"f_0=p_0-1,\ f_1=p_1-1,\quad p\ \text{homogeneous of degree 4}",
                     "Write the anchors as p minus one, where p is homogeneous of degree four: every term except the "
                     "minus one has total degree four."),
                    (r"p(\tilde{\mathbf r})\ge p(\mathbf 0)+\nabla p(\mathbf 0)\cdot\tilde{\mathbf r}=0",
                     "A convex homogeneous quartic is never negative: p of zero is zero, the gradient at zero is zero, "
                     "and convexity puts the function above its tangent plane. That's where f at least minus one comes "
                     "from."),
                    (r"\frac{d}{d\lambda}p(\lambda\tilde{\mathbf r})\Big|_{\lambda=1}:\ \ \tilde{\mathbf r}\cdot\nabla p"
                     r"=4p(\tilde{\mathbf r})",
                     "Differentiate p of lambda r equals lambda to the four p of r, and set lambda to one: Euler's "
                     "theorem for homogeneous functions."),
                    (r"g=f:\ \ \tilde{\mathbf r}\cdot\frac{\partial g}{\partial\tilde{\mathbf r}}=4p\ge0\quad"
                     r"(\text{Eq. 8.16})",
                     "With associated flow, that's Eq. 8.16 for one spring: its plastic work can never be negative. On "
                     "the yield surface p is one, so the product is exactly four.")],
                   kind="derivation", size=32)
        n = self.box("caution", "Thesis slips (guide p. 171): step 3 cites \"Theorem **??**\" (a broken reference; "
                     "the argument is Euler + Eq. 8.16), and \"Eqs. 9.28 and **9.28**\" where 9.29 is meant (thesis "
                     "p. 207).", width_chars=56, size=25)
        self.say("Two small slips in the thesis text: step three cites theorem question mark question mark, a broken "
                 "cross reference; the argument is the one we just did. And the paragraph before the theorem writes "
                 "Eqs 9.28 and 9.28, twice, where 9.29 is meant.", FadeIn(n))
        self.recap(["anchors certified by SOS ⇒ blends inherit, **no new certificate needed**",
                    "convexity: **weights ≥ 0** (needs **L/D ≥ 0**)",
                    "consistency: weights **sum to 1** ⇒ **p ≥ 0** ⇒ Euler: **r̃ · ∇g = 4p ≥ 0** (Eq. 8.16)"],
                   next_up="Next: rewriting the surface so a computer can differentiate it.")


# =====================================================================================
class S25_Eq930(C9Base):
    SECTION = "9.2.4 Eq. 9.30: the x-y component form and a worked example"

    def construct(self):
        self.hook("An angle that's undefined whenever h or m is zero. Would you put it inside a solver?",
                  ["Eq. 9.27 uses the angle alpha h m prime.",
                   "A 6 degree of freedom program stores fixed x and y components instead.",
                   "So we rewrite it, then evaluate one spring by hand."])
        self.section("Section 25", "Eq. 9.30: the component form",
                     "thesis Section 9.2.4 · Eq. 9.30 · guide pp. 171–173")
        self.why("Why can't the solver just use Eq. 9.27 with the angle?",
                 ["A program stores each spring's reaction in **fixed axes**: **(q, v, hₓ, hᵧ, mₓ, mᵧ)**.",
                  "The directions of **h** and **m** **swing round** as the load changes.",
                  "**α_hm′** is **undefined** when h or m is zero, and **∂f/∂α** isn't a displacement component.",
                  "Integration needs **f** and its **gradient** (the flow direction) as **smooth functions of the six "
                  "components**."],
                 kind="BUT WHY?")
        self.board("Three substitutions (guide p. 172; as Eqs 9.7–9.11)",
                   [(r"\tilde h_i\tilde m_j\cos\alpha_{hm'}=\tilde{\mathbf h}\cdot\tilde{\mathbf m}'\to\tilde h_y\tilde "
                     r"m_x-\tilde h_x\tilde m_y",
                     "One: the coupling variable is h tilde dotted with the turned moment vector, m prime equals minus "
                     "m y, m x. That's exactly h y m x minus h x m y."),
                    (r"\tilde h_i^2\to\tilde h_x^2+\tilde h_y^2,\qquad\tilde m_j^2\to\tilde m_x^2+\tilde m_y^2",
                     "Two and three: Pythagoras."),
                    (r"f=(\tilde h_x^2+\tilde h_y^2)^2+(\tilde m_x^2+\tilde m_y^2)^2+\tilde v^4+\tilde q^4-1+\sum_k a_k"
                     r"T_k\quad(9.30)",
                     "And Eq. 9.30 is the result: the same ten terms, now a plain polynomial in six fixed components. "
                     "With base set one, it's exactly the footing formula, Eq. 9.12.")],
                   kind="thesis", size=34)
        self.why("Is it safe to pick any x axis? (reasoning, guide p. 172)",
                 ["A circular caisson has **no preferred horizontal direction**.",
                  "Building blocks: **hₓ² + hᵧ²**, **mₓ² + mᵧ²** (squared lengths) and **hᵧmₓ − hₓmᵧ** (a dot "
                  "product): **none changes** when both vectors turn together.",
                  "Same reason both lateral components share **h₀**, and both moment components **m₀**.",
                  "And as a polynomial, its **gradient and Hessian exist everywhere**, even at h = 0 or m = 0."],
                 kind="BUT HOW?")
        ex = ex930()
        a = ex["a"]
        H2, M2, X = ex["blocks"]
        self.header("Eq. 9.30 · worked example (illustration, guide p. 173): skirt spring, L/D = 0.5 blend")
        self.tag("illustration")
        given = VGroup(MathTex(r"\tilde h_x=0.4,\ \tilde h_y=0.3,\ \tilde m_x=0.3,\ \tilde m_y=0,\ \tilde v=0.2,\ "
                               r"\tilde q=0.1", font_size=34, color=INK),
                       MathTex(rf"\tilde h_x^2+\tilde h_y^2={H2:.2f},\ \ \tilde m_x^2+\tilde m_y^2={M2:.2f},\ \ "
                               rf"\tilde h_y\tilde m_x-\tilde h_x\tilde m_y={X:.2f}", font_size=34, color=GOLD),
                       MathTex(r"\tilde h_i=0.5,\ \tilde m_j=0.3,\ \cos\alpha_{hm'}=0.09/0.15=0.6\ (\alpha\approx53^"
                               r"\circ)", font_size=34, color=INK)).arrange(DOWN, buff=0.35).to_edge(UP, buff=1.45)
        self.say("A worked example from the guide, made up numbers but real coefficients. A skirt spring at L over D a "
                 "half, so the blended coefficients apply. Reactions: h x 0.4, h y 0.3, m x 0.3, m y zero, v 0.2, q "
                 "0.1.", Write(given[0]))
        self.say("The building blocks: 0.25, 0.09 and 0.09.", Write(given[1]))
        self.say("In angle form, h is 0.5, m is 0.3 and cos alpha is 0.6, so alpha is about 53 degrees. A genuinely "
                 "non planar state.", Write(given[2]))
        names = ["I_hm", "I_vh", "I_vhm", "I_vm", "I_qh", "I_qhm", "I_qm", "I_qv"]
        tr = ex["terms"]
        vals = [tr[0] + tr[1] + tr[2], tr[3], tr[4], tr[5], tr[6], tr[7], tr[8], tr[9]]
        rows = [["pure terms", f"{ex['pure']:.4f}"]] + [[n, f"{v:+.4f}"] for n, v in zip(names, vals)] + \
               [["p (sum)", f"{ex['p']:.4f}"], ["f = p − 1", f"{ex['f']:.3f}"]]
        t = table([["term", "value"]] + rows, [2.6, 2.0], size=20)
        if t.height > 4.0:
            t.scale_to_fit_height(4.0)
        t.next_to(given, DOWN, buff=0.35).to_edge(LEFT, buff=1.0)
        self.say(f"The pure terms add to {ex['pure']:.4f}. The eight interaction terms together come to "
                 f"{sum(vals):.4f}. So p is {ex['p']:.4f}, and f is p minus one: {ex['f']:.3f}. Negative: the spring "
                 f"is still elastic.", FadeIn(t))
        res = VGroup(MathTex(rf"\lambda=p^{{-1/4}}={ex['lam']:.2f}", font_size=36, color=GREEN),
                     T(f"turn both vectors 37°: f = {rotated_f(37):.3f} (unchanged)", size=22, color=INK)
                     ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(t, RIGHT, buff=0.8)
        self.say(f"And because p is homogeneous of degree four, scaling all six reactions by lambda multiplies p by "
                 f"lambda to the four. The spring would yield at lambda equals p to the minus a quarter, "
                 f"{ex['lam']:.2f}, if its reactions grew in proportion. Turn both vectors through 37 degrees: f is "
                 f"unchanged.", Write(res[0]), FadeIn(res[1]))
        self.clear_stage()
        g = ex["grad"]
        self.header("Eq. 9.30 · the gradient: why fixed components matter (worked in the guide, p. 173)")
        self.tag("worked")
        gv = MathTex(r"\frac{\partial f}{\partial(\tilde h_x,\tilde h_y,\tilde m_x,\tilde m_y,\tilde v,\tilde q)}="
                     rf"({g[0]:.3f},\ {g[1]:.3f},\ {g[2]:.3f},\ {g[3]:.3f},\ {g[4]:.3f},\ {g[5]:.3f})",
                     font_size=34, color=GOLD).to_edge(UP, buff=1.5)
        self.say("Now the gradient of the same state. Under associated flow, a yielding spring's plastic displacement "
                 "increment points along this vector.", Write(gv))
        k = self.box("reason", f"The **m̃ᵧ** entry is **{g[3]:.3f}** although **m̃ᵧ = 0**: ∂(hᵧmₓ − hₓmᵧ)/∂mᵧ = "
                     "**−hₓ**. Plastic flow would **rotate the spring about y** though no moment acts about y. This "
                     "**out-of-plane coupling** is what 6DoF loading produces, and needs **fixed components**.",
                     width_chars=58, size=26).next_to(gv, DOWN, buff=0.5)
        self.say(f"Look at the m y entry: {g[3]:.3f}, even though m y is zero. That's because the derivative of the "
                 "coupling term with respect to m y is minus h x. So plastic flow would also rotate the spring about "
                 "the y axis, although no moment acts about y. That out of plane coupling is exactly what 6 degree of "
                 "freedom loading produces, and you can only compute it with fixed components.", FadeIn(k))
        eu = MathTex(rf"\tilde{{\mathbf r}}\cdot\nabla f={ex['euler']:.3f}=4p\ \ \checkmark\ (\text{{Theorem 9.6}})",
                     font_size=36, color=GREEN).next_to(k, DOWN, buff=0.45)
        self.say(f"And a check on Theorem 9.6: the reaction vector dotted with the gradient is {ex['euler']:.3f}, "
                 "four times p, exactly as Euler's theorem says.", Write(eu))
        self.recap(["**Eq. 9.30**: hᵢmⱼcos α → **hᵧmₓ − hₓmᵧ**; squares → **sums of component squares**",
                    "rotation-invariant polynomial: **gradient and Hessian everywhere**",
                    f"example: **f = {ex['f']:.3f}**, yields at **λ = {ex['lam']:.2f}**; **r̃·∇f = 4p**",
                    "gradient has an **m̃ᵧ** entry with m̃ᵧ = 0: out-of-plane flow"],
                   next_up="Next: put every ingredient together into oxCaisson-LEPP.")


# =====================================================================================
class S26_LEPPRecipe(C9Base):
    SECTION = "9.2.5 oxCaisson-LEPP: the full recipe"

    def construct(self):
        self.hook("Four ingredients, eleven springs, one caisson. What does the recipe card look like?",
                  ["We've built every piece. Now we assemble them.",
                   "Then we work the numbers for a real sized caisson.",
                   "And discover which capacities you can add up, and which you can't."])
        self.section("Section 26", "oxCaisson-LEPP: the recipe",
                     "thesis Section 9.2.5 · guide pp. 173–174")
        self.header("9.2.5 · The four ingredients (guide p. 173)")
        self.tag("thesis")
        b = bullets(["**1. Uniaxial capacities** q₀, v₀, h₀, m₀: Eqs 9.19–9.26 ⇒ the **size** of each surface",
                     "**2. Yield surfaces** f: Eq. 9.28 (skirt), 9.29 (base), via 9.27 or, for 6DoF, **9.30** ⇒ the "
                     "**shape**",
                     "**3. Plastic potentials** g: **associated**, g = f (Figs 9.13–9.14); Theorem 9.6 ⇒ plastic work "
                     "≥ 0",
                     "**4. Elastic behaviour**: the elastic skirt and base springs of **Chapter 3**"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["Ingredient one: the uniaxial capacities, Eqs 9.19 to 9.26. Through the normalisation, they set "
                      "the size of each yield surface.",
                      "Two: the yield surfaces, Eq. 9.28 for the skirt and 9.29 for the base, written through 9.27 or, "
                      "for 6 degree of freedom computation, 9.30. They set the shape.",
                      "Three: the plastic potentials. Associated flow, so g equals f, supported by Figures 9.13 and "
                      "9.14, and Theorem 9.6 guarantees the plastic work is never negative.",
                      "Four: elastic behaviour, from the Chapter 3 springs."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.2.5 · How the pieces work together (background, guide pp. 173–174)")
        self.tag("background")
        steps = VGroup(*[box_label(s, c) for s, c in [("displacement increment at RP", ACCENT),
                                                         ("rigid-body kinematics → each spring", ACCENT),
                                                         ("elastic trial reaction", GOLD),
                                                         ("f < 0? accept", GREEN),
                                                         ("else return to surface along ∂g/∂r", RED),
                                                         ("sum reactions about RP → global loads", PURPLE)]]
                       ).arrange(DOWN, buff=0.22).shift(DOWN * 0.2)
        arr = VGroup(*[Arrow(steps[i].get_bottom(), steps[i + 1].get_top(), buff=0.05, color=MUTED,
                             stroke_width=3, tip_length=0.14) for i in range(5)])
        self.say("Here's the standard logic of elasto plastic integration. For each increment of the rigid caisson's "
                 "displacement at the reference point, rigid body kinematics gives each spring's displacement "
                 "increment.", FadeIn(steps[0]), GrowArrow(arr[0]), FadeIn(steps[1]))
        self.say("The elastic springs give a trial reaction. If it's inside the yield surface, accept it.",
                 GrowArrow(arr[1]), FadeIn(steps[2]), GrowArrow(arr[2]), FadeIn(steps[3]))
        self.say("If not, the algorithm brings it back onto the surface, with the plastic displacement increment along "
                 "the gradient of g. The global loads are the spring reactions summed about the reference point. An "
                 "implicit algorithm takes large steps using the gradient and Hessian; an explicit one takes many "
                 "small sub steps.", GrowArrow(arr[3]), FadeIn(steps[4]), GrowArrow(arr[4]), FadeIn(steps[5]))
        self.clear_stage()
        ec = example_caisson()
        self.header("9.2.5 · Example: D = 10 m, L = 5 m, sᵤ = 30 kPa (illustration, guide p. 174)")
        self.tag("illustration")
        c = spring_caps(0.5)
        t = table([["Spring capacity", "Eq.", "normalised", "value"],
                   ["v₀ skirt", "9.19", "1 A_skirt sᵤ", f"{ec['v_skirt']:,.0f} kN/m"],
                   ["h₀ skirt", "9.20", f"{c['h_skirt']:.2f} A_skirt sᵤ", f"{ec['h_skirt']:,.0f} kN/m"],
                   ["m₀ skirt", "9.21", f"{c['m_skirt']:.3f} A_skirt D sᵤ", f"{ec['m_skirt']:,.0f} kNm/m"],
                   ["q₀ skirt", "9.22", "0.5 A_skirt D sᵤ", f"{ec['q_skirt']:,.0f} kNm/m"],
                   ["v₀ base", "9.23", f"{c['v_base']:.2f} A_base sᵤ", f"{ec['v_base']:,.0f} kN"],
                   ["h₀ base", "9.24", f"{c['h_base']:.2f} A_base sᵤ", f"{ec['h_base']:,.0f} kN"],
                   ["m₀ base", "9.25", "0.73 A_base D sᵤ", f"{ec['m_base']:,.0f} kNm"],
                   ["q₀ base", "9.26", "(1/3) A_base D sᵤ", f"{ec['q_base']:,.0f} kNm"]],
                  [2.6, 1.0, 3.6, 2.8], size=21).shift(UP * 0.2)
        self.play(FadeIn(t))
        self.say("Let's make it concrete with a made up caisson: diameter ten metres, skirt five metres, s u thirty "
                 "kilopascals. A skirt is pi D, 31.4 metres. A base is pi D squared over four, 78.5 square metres.")
        self.say(f"Skirt per metre: vertical {ec['v_skirt']:,.0f} kilonewtons, lateral {ec['h_skirt']:,.0f}. Base: "
                 f"vertical {ec['v_base']:,.0f} kilonewtons, lateral {ec['h_base']:,.0f}. The skirt blend weight is e to "
                 "the minus a half, 0.61, and the base weight is e to the minus fifty, effectively zero, so the base "
                 "uses set three.")
        self.clear_stage()
        self.why("Which capacities can you simply add up? (worked in the guide, p. 174)",
                 ["**Vertical and torque:** every skirt slice and the base resist **in the same sense**, with **no "
                  "lever arms** ⇒ add them.",
                  f"V₀ ≈ **v₀ˢL + v₀ᵇ** = {ec['v_skirt'] * 5:,.0f} + {ec['v_base']:,.0f} ≈ "
                  f"**{ec['v_skirt'] * 5 + ec['v_base']:,.0f} kN**; normalised **10.16** vs 3DFE **10.09**.",
                  "Torque: **2L/D + 1/3** = 1.333 (L/D 0.5), 2.333 (L/D 1): **exactly** Table 9.3.",
                  "**Lateral and moment: no!** The caisson **rotates**, local moments appear, and each h has a **lever "
                  "arm** about RP.",
                  "That's why h₀, m₀ came from the **hm surfaces**, and why the **global HM envelope must emerge** "
                  "from integrating the springs."],
                 kind="BUT WHICH?")
        self.recap(["**4 ingredients**: capacities (size), blended f (shape), g = f, Chapter 3 elastic springs",
                    "integration: trial → check f → return along ∂g/∂r → sum about RP",
                    "V and Q **add up** (V₀ ≈ 23,936 kN for the example); **H and M don't**"],
                   next_up="Next: the moment of truth against 3DFE.")


# =====================================================================================
def box_label(text, color):
    t = T(text, size=22, color=INK)
    r = RoundedRectangle(corner_radius=0.12, width=max(t.width + 0.5, 4.5), height=t.height + 0.3, color=color,
                         fill_color=color, fill_opacity=0.12, stroke_width=2)
    return VGroup(r, t.move_to(r))


class S27_CaissonCheck(C9Base):
    SECTION = "9.2.5 The check against 3DFE (Figs 9.24-9.25), speed, comparisons, limits"

    def construct(self):
        self.hook("A model calibrated only on local soil reactions. Can it predict the whole caisson's failure "
                  "envelope?",
                  ["This is the moment of truth for the chapter.",
                   "An eight swipe test, L over D a half, V a quarter.",
                   "Let's see the agreement, the speed, and what's going on inside the springs."])
        self.section("Section 27", "oxCaisson-LEPP vs 3DFE",
                     "thesis Section 9.2.5 · Figs 9.24–9.25 · guide pp. 174–177")
        self.header("9.2.5 · The test (Fig. 9.24; guide p. 174)")
        self.tag("thesis")
        b = bullets(["**8-swipe** sequential swipe in HM space, **L/D = 0.5**, planar (**α_HM′ = 0**), **Ṽ = 0.25, "
                     "Q̃ = 0** held",
                     "Fig. 9.24(a)–(c): load–displacement; (d): HM failure envelope",
                     "**Excellent** agreement: the oxCaisson-LEPP envelope matches 3DFE **very well**"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["The test: an eight swipe sequential swipe in H M space for a caisson with L over D a half, "
                      "planar loading, with V a quarter and Q zero held constant.",
                      "Figure 9.24 a to c compare the load displacement behaviour, and d compares the H M failure "
                      "envelope.",
                      "The agreement is excellent. The H M failure envelope from oxCaisson LEPP matches the finite "
                      "elements very well."][i], FadeIn(x))
        self.clear_stage()
        cc, fc = CAISSON_CHECK, FOOTING_CHECK
        self.header("9.2.5 · Settlement under constant Ṽ (worked in the guide, pp. 174–175)")
        self.tag("worked")
        t = table([["", "3DFE Sz/D", "LEPP Sz/D", "LEPP vs 3DFE"],
                   ["caisson L/D = 0.5", f"{cc['Sz_3dfe']:.5f}", f"{cc['Sz_lepp']:.5f}",
                    f"{100 * (cc['Sz_lepp'] / cc['Sz_3dfe'] - 1):+.0f} %"],
                   ["footing L/D = 0", f"{fc['Sz_3dfe']:.5f}", f"{fc['Sz_lepp']:.4f}",
                    f"{100 * (fc['Sz_lepp'] / fc['Sz_3dfe'] - 1):+.0f} %"]], [3.6, 2.2, 2.2, 2.6], size=24)
        self.play(FadeIn(t))
        self.say("Holding V a quarter during the swipe produced a total settlement of 0.00279 D in the finite "
                 "elements and 0.00259 D in oxCaisson LEPP, seven per cent less. For a ten metre caisson, 27.9 "
                 "millimetres against 25.9.")
        self.say("Much closer than for the surface footing, where LEPP gave about seventy per cent more.")
        nb = self.box("caution", "3DFE slightly **over-predicts the elastic vertical stiffness** here: its mesh "
                      "domain is smaller than in Chapter 3, and nearer boundaries stiffen the response. **Failure "
                      "loads are unaffected**: they depend on strength and mechanism, not stiffness.",
                      width_chars=58, size=25).next_to(t, DOWN, buff=0.5)
        self.say("One caveat: the finite element model slightly over predicts the elastic vertical stiffness here, "
                 "because its mesh domain is smaller than in Chapter 3, and nearer boundaries stiffen the response. "
                 "Failure loads aren't affected: they depend on strength and mechanism, not stiffness.", FadeIn(nb))
        self.clear_stage()
        self.header("9.2.5 · Inside the springs during the swipe (Fig. 9.25; guide p. 175)")
        self.tag("worked")
        ls = LOAD_SHARE
        vb, vs = spring_caps(0.5)["v_base"], 2.0
        eqs = VGroup(MathTex(rf"V=0.25\times10.09\approx{ls['V_applied']:.2f}\ A_{{\rm base}}s_u", font_size=36,
                             color=INK),
                     MathTex(rf"\text{{base: }}0.31\times{vb:.2f}={0.31 * vb:.2f};\ \ \text{{skirt: }}0.01\times{vs:.1f}"
                             rf"={0.01 * vs:.2f}", font_size=36, color=GOLD),
                     MathTex(rf"\Rightarrow {0.31 * vb + 0.01 * vs:.2f}\ \ \text{{(3DFE averages: }}0.30\times{vb:.2f}"
                             rf"+0.06\times2.0={0.30 * vb + 0.06 * 2.0:.2f})", font_size=34, color=GREEN)
                     ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.5)
        self.say("Figure 9.25 shows the load history in global H M space and in the local h m spaces. As the global "
                 "envelope is traced, the skirt and base reactions travel along their own yield surfaces.")
        self.say("With a quarter of the global vertical capacity applied, the swipe used on average 31 per cent of the "
                 "base's vertical capacity but only one per cent of the skirt's. Let's do the bookkeeping. The applied "
                 "load is 0.25 times 10.09, about 2.52.", Write(eqs[0]))
        self.say("The base carries 31 per cent of 8.16, that's 2.53. The skirt carries one per cent of its total of "
                 "two, that's 0.02.", Write(eqs[1]))
        self.say("Together 2.55: within rounding, the whole vertical load sits on the base during the swipe. The finite "
                 "element averages from Figure 9.16 tell the same story. The skirt has shed its share, just as we saw "
                 "in Section 21.", Write(eqs[2]))
        self.clear_stage()
        self.board("From springs to global loads (derivation, guide p. 175; planar, z down from RP)",
                   [(r"H=\int_0^Lh(z)\,dz+h_{\rm base}",
                     "The global loads follow from the local reactions by statics about the reference point. H is the "
                     "integral of the skirt's lateral reaction per metre, plus the base's."),
                    (r"M=\int_0^L\big(m(z)+z\,h(z)\big)dz+m_{\rm base}+L\,h_{\rm base}",
                     "M collects the local moments, plus every lateral reaction times its lever arm z. In the program, "
                     "the integral is a sum over the ten skirt elements."),
                    (r"h\ \text{uniform}:\ H=hL,\ \ M_h=\frac{hL^2}2=\frac{HL}2",
                     "A uniform h along the skirt gives H equals h L, and a moment of H L over two about the reference "
                     "point. The same h makes up H and much of M. That's why caisson envelopes are so strongly coupled "
                     "in H and M, and why Eqs 9.15 and 9.17 use the shifted moment M star.")],
                   kind="derivation", size=34)
        self.header("9.2.5 · Speed (guide pp. 175–176)")
        self.tag("worked")
        t2 = table([["", "LEPP", "LEPP explicit", "3DFE", "speed-up"],
                    ["caisson L/D 0.5", "2.3 min", "10.5 min", "58.1 min",
                     f"{cc['t_3dfe'] / cc['t_lepp']:.0f}×  ({cc['t_3dfe'] / cc['t_lepp_explicit']:.1f}×)"],
                    ["footing L/D 0", "14 s", "—", "1.7 h", f"{fc['t_3dfe'] / fc['t_lepp']:.0f}×"]],
                   [2.8, 1.6, 2.2, 1.8, 2.8], size=23).shift(UP * 0.8)
        self.play(FadeIn(t2))
        self.say("Speed. oxCaisson LEPP took 2.3 minutes, or 10.5 with explicit integration, against 58.1 minutes for "
                 "the finite elements: 25 times faster, or 5.5 with explicit integration. Much less than the footing's "
                 "440 times.")
        why = self.box("reason", "The footing has **1** soil element; the caisson **11** (10 skirt + 1 base). MATLAB "
                       "integrated them **one at a time**. 138 s / 11 ≈ **12.5 s** each ≈ the footing's 14 s. In "
                       "parallel: ≈ **13 s**, roughly **280×** faster (illustration).", width_chars=58, size=25
                       ).next_to(t2, DOWN, buff=0.5)
        self.say("Why? The footing model has one soil element, the caisson eleven. MATLAB has no native parallel "
                 "processing, so they were integrated one at a time. A rough check: 138 seconds over 11 elements is "
                 "12.5 seconds each, close to the footing's 14. Integrated in parallel, the ideal run time would be "
                 "about 13 seconds, roughly 280 times faster.", FadeIn(why))
        self.clear_stage()
        self.header("9.2.5 · Against the earlier formulas (Fig. 9.24d; guide p. 176)")
        self.tag("thesis")
        b = bullets(["**Karapiperis & Gerolymos** (Eq. 9.18) agrees best, **surprisingly**: they modelled a **solid "
                     "cuboid**; perhaps because they used **von Mises**, as here (Vulpe used **Tresca**)",
                     "**Vulpe** (Eq. 9.17): **undefined** for some HM, e.g. (−0.5)^1.83, so its envelope is incomplete",
                     "**oxCaisson-LEPP** is a **significant improvement** on both, though calibrated **locally** with "
                     "**simplified** surfaces"], width_chars=60, size=25)
        for i, x in enumerate(b):
            self.say(["Of the earlier formulas, Karapiperis and Gerolymos agrees best with the finite elements. "
                      "Surprising, because they modelled a non skirted, solid cuboid caisson. One possible reason is "
                      "the soil model: they used von Mises, as here, while Vulpe used Tresca, and the same s u gives "
                      "somewhat different capacities.",
                      "Vulpe's formula is undefined for some H M values, because a negative M star is raised to a "
                      "fractional power. Minus a half to the power 1.83 isn't a real number. So its envelope is "
                      "incomplete.",
                      "And oxCaisson LEPP is a significant improvement on both. Remarkable, because it was calibrated "
                      "at the local level, the soil reactions, with simplified yield surfaces. The global envelope "
                      "emerges from the springs!"][i], FadeIn(x))
        self.clear_stage()
        self.why("Strengths and limitations (guide pp. 176–177)",
                 ["**Any undrained clay profile (ULS):** each spring is local and every capacity ∝ **sᵤ**, so it takes "
                  "the strength **at its own depth**. No profile-specific envelopes needed.",
                  "**Wider reach than macro-element models (SLS):** one global surface only fits its calibration data; "
                  "LEPP works in **layered or non-homogeneous** clay.",
                  "**Still to verify** for non-uniform sᵤ (p-y methods have done fairly well there).",
                  "**One yield surface per spring:** linear elastic up to yield, so **no small-strain "
                  "non-linearity** (Chapter 6). Nested surfaces would fix it at extra cost; fine for **fast preliminary "
                  "design**, refine shortlisted designs with 3DFE."],
                 kind="SO WHAT?")
        self.check("Why was LEPP 440× faster than 3DFE for the footing but only 25× for the L/D = 0.5 caisson?",
                   ["The caisson soil is stiffer", "The caisson has 11 soil elements integrated one at a time",
                    "The caisson used the explicit algorithm", "The caisson test had more swipes"], correct=1,
                   explanation=["The caisson model has eleven soil elements, ten skirt and one base, against the "
                                "footing's one, and MATLAB integrated them sequentially."])
        self.recap(["8-swipe check, L/D 0.5, Ṽ 0.25: **excellent** HM envelope; Sz/D **0.00259 vs 0.00279**",
                    "base carries ~all of V during the swipe (**31 %** of v₀ᵇ, skirt **1 %**)",
                    "**25×** faster (11 elements in series); better than Eqs 9.17–9.18",
                    "any clay profile; limit: **one surface per spring**"],
                   next_up="Next: the whole chapter on one page.")


# =====================================================================================
class S28_Summary(C9Base):
    SECTION = "9.3 Chapter summary"

    def construct(self):
        self.hook("Two hours of yield surfaces. Can we fit Chapter 9 on one page?",
                  ["Let's try.",
                   "Fifteen points, in three groups: the footing, the springs, and the check.",
                   "Then a teaser for Chapter 10."])
        self.section("Section 28", "Chapter 9 in one page",
                     "thesis Section 9.3 · guide pp. 177–178")
        groups = [("The soil and the footing", [
            "von Mises soil, ν = 0.49, E = 1000√3 sᵤ, no gap; stiffness doesn't affect failure",
            "earlier footing formulas: planar, undefined or singular, not certified convex",
            "16-swipe tests; V₀ = 5.63, Q₀ = 0.344, H₀ = 1.04, M₀ = 0.73",
            "α_HM′ captures the asymmetry; it fades with V and vanishes at π/2",
            "f₄, f₆ SOS-convex fits (114.46, 86.26); f₄ as base spring: 440× faster"]),
            ("The caisson and its springs", [
                "earlier caisson formulas: planar, global, each with its own failure",
                "3DFE at L/D 0.25–2; L/D 0.5: V₀ 10.09, H₀ 4.94, M₀ 1.64, Q₀ 1.39",
                "spring capacities Eqs 9.19–9.26; v₀ᵇ 5.63 → 9.43; they add up to V₀",
                "associated flow at spring level: f = g",
                "base vertical mobilised first during HM swipes: pile wisdom reversed"]),
            ("One formula, and the check", [
                "Eq. 9.27, ten coefficients; base Set 1 = f₄; base a₁₀ = 0",
                "Eqs 9.28–9.29 blends = averaged coefficients; Theorem 9.6: safe for L/D ≥ 0",
                "Eq. 9.30: rotation-invariant x–y form with a gradient everywhere",
                "LEPP vs 3DFE: excellent envelope, Sz 0.00259 vs 0.00279, 25× faster",
                "any clay profile; one surface per spring is the main limit"])]
        spoken = [["Group one, the soil and the footing. Undrained clay is uniform, weightless, elastic perfectly "
                   "plastic von Mises soil, tied to the foundation. Elastic stiffness doesn't affect failure loads.",
                   "Published footing envelopes are mostly planar, undefined in some quadrants or singular, and not "
                   "guaranteed convex.",
                   "The footing finite elements used sixteen swipe tests, validated against exact solutions: V nought "
                   "5.63, Q nought 0.344, H nought 1.04, M nought 0.73.",
                   "The angle alpha H M prime captures the quadrant asymmetry, which fades at high V and vanishes at "
                   "pi over two. Torque shrinks the envelope without changing its shape.",
                   "Degree four and six S O S convex polynomials fit better than every earlier formula, and f four, "
                   "used as the base spring, ran 440 times faster than the finite elements."],
                  ["Group two, the caisson and its springs. Earlier caisson formulas are planar and global, each with "
                   "its own limits.",
                   "The caisson finite elements covered L over D a quarter to two. At a half: V nought 10.09, H nought "
                   "4.94, M nought 1.64, Q nought 1.39.",
                   "The spring capacities have clear meanings, the base vertical one rises from 5.63 to about 9.43, and "
                   "the vertical capacities add up to the caisson's.",
                   "Plastic increments are normal to the spring surfaces, so one function serves as f and g.",
                   "And during H M swipes, the base's vertical reaction is mobilised first. Pile wisdom, reversed."],
                  ["Group three. One degree four formula with ten coefficients gives every spring surface.",
                   "The blends are Eq. 9.27 with averaged coefficients, and Theorem 9.6 proves them convex and "
                   "consistent for L over D at least zero.",
                   "Eq. 9.30 writes them in fixed x y components: rotation invariant, with a gradient everywhere.",
                   "oxCaisson LEPP matched the finite element envelope very well, with settlement 0.00259 against "
                   "0.00279, twenty five times faster.",
                   "It can check any undrained clay profile; the main limit is one yield surface per spring."]]
        for gi, (title, pts) in enumerate(groups):
            self.header(f"Summary {gi + 1}/3 · {title}")
            self.tag("thesis")
            bl = bullets(pts, width_chars=60, size=25)
            for x, s in zip(bl, spoken[gi]):
                self.say(s, FadeIn(x))
            self.clear_stage()
        self.check("At L/D = 0.5, why can H₀ not be checked by adding spring capacities, the way V₀ can?",
                   ["The skirt has no lateral capacity", "Lateral loading also rotates the caisson: local moments and "
                    "lever arms appear", "h₀ is not known at L/D = 0.5", "The base carries no lateral load"],
                   correct=1,
                   explanation=["Under lateral load the caisson rotates, local moment reactions appear, and every "
                                "lateral reaction has a lever arm about the reference point. So H nought isn't a simple "
                                "sum of h nought values, and the envelope has to emerge from integrating the springs."])
        self.matters("For a wind turbine caisson in soft clay, oxCaisson-LEPP gives the combined-load capacity "
                     "envelope in minutes instead of an hour, for any strength profile. That speed is what makes the "
                     "next step possible: letting a computer search for the cheapest safe caisson.")
        self.recap(["footing: SOS-convex **f₄** beats every earlier formula",
                    "springs: capacities **Eqs 9.19–9.26**, **g = f**, one formula **Eq. 9.27**, blends **9.28–9.29**",
                    "**Theorem 9.6** and **Eq. 9.30** make it safe and computable in 6DoF",
                    "LEPP vs 3DFE: **excellent**, **25×** faster"],
                   next_up="Chapter 10: optimising the caisson design, with the model we just built.")
