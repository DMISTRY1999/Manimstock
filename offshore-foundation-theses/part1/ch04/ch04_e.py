"""Part I, Chapter 4 (scenes 18-21): calibrating the weights (Eqs 4.37-4.41, Tables 4.2-4.3), the skirt
non-homogeneity factor (Eqs 4.42-4.43) and the recipe, validation (Tables 4.4-4.5), and the chapter summary.

Source: guide pp. 81-86 (thesis Sections 4.2.4-4.2.6 and the chapter summary)."""
from ch04_common import *  # noqa: F401,F403

SPRING_NAMES = {"v": "vertical", "q": "torsional", "h": "horizontal", "m": "rocking", "c": "coupling"}


# =====================================================================================
class S18_Calibration(C4Base):
    SECTION = "4.2 Eqs 4.37-4.41 and Tables 4.2-4.3: calibrating the weights"

    def construct(self):
        self.hook("The best part of the calibration: the spring formulas cancel out completely.",
                  ["We have the shapes of the weights. Now we need their numbers: kappa, lambda and b.",
                   "And there's a lovely trick in how the thesis gets them.",
                   "The spring formulas cancel out. Completely. Watch."])
        self.section("Section 18", "Calibrating the weights", "thesis Eqs 4.37–4.41 · Tables 4.2–4.3 · guide pages "
                     "81 to 83")
        self.header("4.2 The calibration data (guide p. 81)")
        self.tag("thesis")
        d = bullets(["3DFE **local stiffness coefficients** for L/D = 0, 0.125, 0.25, 0.5, 1, 2; ν = 0.2, 0.49; "
                     "α = 0, 0.2, 0.6, 1.",
                     "**Least squares (LS) regression** on each base coefficient **divided by its value in "
                     "homogeneous soil**."], width_chars=64, size=26)
        for i, ln in enumerate(["The calibration data are the 3D finite element local stiffness coefficients, for six "
                                "values of L over D, two of nu and four of alpha.",
                                "Least squares regression was run on each base coefficient divided by its value in "
                                "homogeneous soil."]):
            self.say(ln, FadeIn(d[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Eq. 4.37: the base calibration equation",
                   [(r"\chi^{\text{base}}=G^{\text{base}}_{eq}\,f^{\text{base}}_k(L,D,\nu),\qquad "
                     r"\chi^{\text{base}}_{\text{homo}}=G_R\,f^{\text{base}}_k(L,D,\nu)",
                     "Each spring is a modulus times a normalised stiffness function of geometry and nu, like "
                     "Equation 3.20. Chi base is any base coefficient, for example k v base; chi base homo is its "
                     "value in homogeneous soil with G equal to G R."),
                    (r"\frac{\chi^{\text{base}}}{\chi^{\text{base}}_{\text{homo}}}=\frac{G^{\text{base}}_{eq}\,"
                     r"\underbrace{f^{\text{base}}_k}_{\text{cancels}}}{G_R\,\underbrace{f^{\text{base}}_k}_{\text{cancels}}}",
                     "Take the ratio. The stiffness function f cancels!"),
                    (r"\frac{\chi^{\text{base}}}{\chi^{\text{base}}_{\text{homo}}}=1\Big/\Big(\int_0^\infty\frac{1}"
                     r"{(2\tilde z)^\alpha}\,\hat w_\sigma\,d\tilde z\Big)", "With G eq from Equation 4.33 and the "
                     "profile of 4.27, G R cancels too. That's Equation 4.37. The left side is measured by 3D finite "
                     "elements; the right side is the prediction. The best-fit kappa and lambda make them agree."),
                    (r"\text{start at }0:\ \hat w_\sigma=0\ \text{above the base}", "And the integral may start at "
                     "zero, because the Weibull weight is zero above the base.")],
                   kind="thesis")
        self.why("Why is the cancelling of f such a big deal?",
                 ["The ratio depends **only on the weight and the profile**, not on any spring formula.",
                  "So the calibrated weights are **independent of oxCaisson-LE's formulas**.",
                  "They can be **reused with other Winkler models** too (guide p. 82)."])
        self.board("Eqs 4.38–4.39: the best fits",
                   [(r"\hat\kappa=1+a_1\exp(-1000\,L/D)", "Equation 4.38, the shape."),
                    (r"\hat\lambda=a_2+a_3\,\nu^{a_4}+a_5\,(L/D)^{a_6}", "Equation 4.39, the scale. The a's come from "
                     "thesis Table 4.2, one row per base spring.")],
                   kind="thesis")
        self.header("4.2 Table 4.2: best-fit parameters for the base springs")
        self.tag("thesis")
        rows = [["Base spring", "a₁", "a₂", "a₃", "a₄", "a₅", "a₆"]] + [
            [f"k_{s}^base ({SPRING_NAMES[s]})"] + [f"{a:g}" for a in TABLE_42[s]] for s in "vqhmc"]
        tb = table(rows, [3.6, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1], size=21).move_to([0, 0.9, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's thesis Table 4.2: six parameters for each of the five base springs.")
        r1 = para(f"exp(−1000 L/D) matters only for L/D ≈ 0: at L/D = 0.005 it is already **{np.exp(-5):.4f}**. So "
                  f"**κ = 1 + a₁** for a surface footing (a humped weight), and **κ ≈ 1** for any real skirt "
                  f"(an exponential). And λ grows with L/D: the deeper the base, the deeper the zone it feels.",
                  width_chars=70, size=22).next_to(tb, DOWN, buff=0.45)
        self.say("Look at the exponential term. Minus a thousand times L over D. It only matters when L over D is "
                 "practically zero: already at 0.005 it's below one percent. So kappa is one plus a one for a surface "
                 "footing, a humped weight, and almost exactly one for any real skirt: a plain exponential. And "
                 "lambda grows with L over D: the deeper the base, the deeper the zone it feels.", FadeIn(r1))
        self.clear_stage()
        lv, lq = lambda_hat("v", 0.2, 1.0), lambda_hat("q", 0.2, 1.0)
        self.board("Worked example: how deep does each base spring look? (L/D = 1, ν = 0.2; guide p. 82)",
                   [(r"\hat\lambda_v=0.489+27.3\times0.2^{5}+0.711=0.489+0.009+0.711\approx" + f"{lv:.2f}",
                     "For the vertical base spring: 0.489, plus 27.3 times 0.2 to the fifth, which is tiny, about "
                     "0.009, plus 0.711. About 1.21."),
                    (r"\text{note: the guide prints }27.3\times0.25;\ \text{it means }27.3\times0.2^{5}",
                     "A small typo in the guide: it prints 27.3 times 0.25. It means 0.2 to the power five. The "
                     "total, 1.21, is right."),
                    (r"\hat\lambda_q=0.076+0+0.069\approx" + f"{lq:.3f}", "For the torsional base spring: only 0.076 "
                     "plus 0.069, about 0.145."),
                    (r"\text{exponential: }1-e^{-3}=" + f"{1 - np.exp(-3):.2f}" + r"\ \text{of the weight within }"
                     r"3\lambda", "An exponential weight holds ninety-five percent of its total within three lambda."),
                    (r"3\lambda_v\approx3.6D\quad\text{vs}\quad3\lambda_q\approx0.4D",
                     "So the vertical base spring averages the soil over about 3.6 diameters below the base, while "
                     "the torsional one looks only about 0.4 diameters deep. Torsion is local again!")],
                   kind="worked")
        self.header("4.2 The two base weights, to scale (L/D = 1, ν = 0.2)")
        self.tag("worked")
        ax = weight_axes(x_range=(1, 5, 1), y_range=(0, 7, 1), x_length=7.0, y_length=3.6,
                         ylab=r"\hat w_\sigma").move_to([-0.6, -0.3, 0])
        A = ax[0]
        self.play(Create(ax), run_time=0.8)
        cv = A.plot(lambda z: float(w_weibull(z, kappa_hat("v", 1), lv, 1.0)), x_range=[1.0, 5, 0.01],
                    color=ACCENT, stroke_width=5)
        cq = A.plot(lambda z: min(7.0, float(w_weibull(z, kappa_hat("q", 1), lq, 1.0))), x_range=[1.0, 5, 0.005],
                    color=GOLD, stroke_width=5)
        lvl = T(f"k_v^base: λ = {lv:.2f}, reaches about 3.6 D", size=22, color=ACCENT).move_to([2.6, 0.8, 0])
        lql = T(f"k_q^base: λ = {lq:.3f}, about 0.4 D", size=22, color=GOLD).move_to([2.6, 1.5, 0])
        self.say("Here they are, to scale, from our code. The torsional weight, gold, is a tall spike just below the "
                 "base.", Create(cq), FadeIn(lql))
        self.say("The vertical weight, blue, is low and long, reaching deep into the soil.", Create(cv), FadeIn(lvl))
        self.clear_stage()
        self.board("Eqs 4.40–4.41: the skirt calibration",
                   [(r"\frac{\chi^{\text{skirt}}}{\chi^{\text{skirt}}_{\text{homo}}}=\frac{G^{\text{skirt}}_{eq}\,"
                     r"\underbrace{f^{\text{skirt}}_k}_{\text{cancels}}}{G_R\,\underbrace{f^{\text{skirt}}_k}_{\text{cancels}}}=\int_0^\infty(2\tilde z)^\alpha"
                     r"\,\hat w_\varepsilon\,d\tilde z", "The same procedure for the skirt, for every skirt "
                     "coefficient except coupling, with f skirt the normalised function, like Equation 3.12. Again it "
                     "cancels. Equation 4.40."),
                    (r"\hat b=(a_1+a_2\,\nu)\,(L/D)^{a_3}", "The best-fit end of the uniform weight: Equation 4.41, "
                     "with the a's from Table 4.3.")],
                   kind="thesis")
        self.header("4.2 Table 4.3: best-fit parameters for the skirt springs")
        self.tag("thesis")
        rows = [["Skirt spring", "a₁", "a₂", "a₃", "b at L/D = 1, ν = 0.2"]] + [
            [f"k_{s}^skirt ({SPRING_NAMES[s]})"] + [f"{a:g}" for a in TABLE_43[s]] + [f"{b_hat(s, 0.2, 1.0):.2f}"]
            for s in "vqhm"]
        tb = table(rows, [3.8, 1.2, 1.2, 1.2, 3.4], size=21).move_to([0, 1.0, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Thesis Table 4.3, with the value of b at L over D equal to one and nu 0.2, which we worked out.")
        r2 = bullets(["For L/D = 1, b runs from **1.18** (torsion) to **2.33** (vertical): **always > L/D**.",
                      "Every skirt spring averages **some soil below the tip**; the vertical one **the most**: matching "
                      "the big naive error for k_v^skirt.",
                      "Fitted weights are **crude** (thesis Figs 4.13–4.14), e.g. the uniform weight **under-counts "
                      "the soil right at the tip** and **over-counts below it**, but they capture the main features."],
                     width_chars=66, size=22).next_to(tb, DOWN, buff=0.4)
        for i, ln in enumerate(["For L over D equal to one, b runs from 1.18 for torsion to 2.33 for the vertical "
                                "spring. Always bigger than L over D.",
                                "So every skirt spring averages some soil below the tip, and the vertical one the "
                                "most. That matches the big naive error for the vertical skirt spring we saw in "
                                "Section 15.",
                                "The fitted weights are crude approximations of the true ones. For example, the "
                                "uniform weight under-counts the soil right at the skirt tip and over-counts the soil "
                                "below it. But they capture the main features."]):
            self.say(ln, FadeIn(r2[i], shift=RIGHT * 0.2))
        self.check("For k_v^skirt with L/D = 1, ν = 0.2, what is b̂?",
                   options=["1.00", "1.18", "2.33", "3.60"], correct=2,
                   explanation=["2.33. That's 2.28 plus 0.272 times 0.2, all times one to the power 0.72. The "
                                "vertical skirt spring averages G uniformly from the surface to 2.33 diameters."])
        self.recap(["Eq 4.37: ratio to homogeneous; f_k cancels ⇒ weights reusable in any Winkler model.",
                    "Eqs 4.38–4.39, Table 4.2: κ ≈ 1 for real skirts; λ grows with L/D.",
                    "λ_v ≈ 1.21 (3.6D deep) vs λ_q ≈ 0.145 (0.4D).",
                    "Eqs 4.40–4.41, Table 4.3: b from 1.18 to 2.33 at L/D = 1, always past the tip."],
                   next_up="Keeping the shape of the real profile along the skirt.")


# =====================================================================================
class S19_NonHomogeneityFactor(C4Base):
    SECTION = "4.2 Eqs 4.42-4.43: the skirt non-homogeneity factor, and the recipe"

    def construct(self):
        self.hook("One equivalent modulus for the whole skirt would flatten the soil profile. So how do we keep its "
                  "shape?",
                  ["We now have G eq for the skirt. One number.",
                   "But if every skirt spring used that one number, the springs would be constant with depth.",
                   "In soil that stiffens with depth, that's plainly wrong. The fix is beautifully simple."])
        self.section("Section 19", "The skirt non-homogeneity factor, and the recipe",
                     "thesis Eqs 4.42–4.43 · guide pages 83 to 84")
        self.why("How can the springs keep the real profile's SHAPE, yet match the equivalent soil?",
                 ["Keep the **local profile G(z)**, and scale it by one constant factor **η^skirt**.",
                  "Choose η^skirt so that the factored springs **do the same work** as springs using G_eq^skirt.",
                  "Work-equivalence again, now along the skirt (guide p. 83)."],
                 kind="BUT HOW?")
        self.board("Eqs 4.42–4.43: deriving η^skirt",
                   [(r"W=\tfrac12k(\Delta s)^2\ \text{per spring}", "A spring of stiffness k moved by delta s stores "
                     "work a half k delta s squared."),
                    (r"\tfrac12G^{\text{skirt}}_{eq}\!\int_0^{L/D}\!f^{\text{skirt}}_k(\Delta s)^2d\tilde z=\tfrac12\!"
                     r"\int_0^{L/D}\!\eta^{\text{skirt}}G\,f^{\text{skirt}}_k(\Delta s)^2d\tilde z",
                     "Add it up along the skirt for both sets of springs and set them equal. Delta s is the "
                     "work-conjugate displacement, for example the vertical displacement for k v skirt."),
                    (r"\eta^{\text{skirt}}=G^{\text{skirt}}_{eq}\,\frac{\int_0^{L/D}f^{\text{skirt}}_k\,d\tilde z}"
                     r"{\int_0^{L/D}G\,f^{\text{skirt}}_k\,d\tilde z}", "Solve for eta. That's Equation 4.42. For a "
                     "rigid caisson moving in the matching mode, delta s is the same at every depth, so delta s "
                     "squared cancels."),
                    (r"f^{\text{skirt}}_k\ \text{constant with depth}\ \Rightarrow\ \eta^{\text{skirt}}=\frac{G^{\text"
                     r"{skirt}}_{eq}}{G_{sk}}", "And f skirt doesn't vary with depth, except for the coupling spring, so "
                     "it cancels too. Equation 4.43: eta is G eq skirt divided by G s k, the average shear modulus "
                     "along the skirt."),
                    (r"G_{\text{fac}}(z)=\eta^{\text{skirt}}\,G(z)", "The skirt springs then use the factored modulus: "
                     "the real profile's shape, but the equivalent soil's total work.")],
                   kind="thesis")
        LD, nu, al = 1.0, 0.2, 1.0
        eta = eta_skirt("v", nu, LD, al)
        bv = b_hat("v", nu, LD)
        gb = G_base_eq("v", nu, LD, al)
        self.board("Worked example (from Tables 4.2–4.3; soil is an illustration; guide p. 84)",
                   [(r"L/D=1,\ \nu=0.2,\ \alpha=1:\ G=2G_R\tilde z", "Take L over D one, nu 0.2, and alpha one, so G "
                     "is two G R times z tilde."),
                    (r"G^{\text{skirt}}_{eq}=G_R\frac{(2b)^\alpha}{1+\alpha},\qquad G_{sk}=G_R\frac{(2L/D)^\alpha}"
                     r"{1+\alpha}", "For this profile and the uniform weight, Equation 4.34 gives G eq skirt equals G R "
                     "times two b to the alpha, over one plus alpha. And the skirt average is the same with L over D "
                     "in place of b."),
                    (r"\eta^{\text{skirt}}=\Big(\frac{bD}{L}\Big)^{\alpha}=" + f"{bv:.2f}", "So eta is b D over L, to "
                     "the power alpha. With b equal to 2.33 for the vertical skirt spring, eta is 2.33."),
                    (r"\text{naive springs: }1-\frac1{2.33}\approx" + f"{(1 - 1 / eta) * 100:.0f}" + r"\%\ \text{too "
                     r"soft}", "So naive springs would be about fifty-seven percent too soft: close to the "
                     "two-thirds error of thesis Figure 4.7."),
                    (r"G^{\text{base}}_{eq}(k_v,\ \kappa=1,\ \lambda=1.21)\approx" + f"{gb:.2f}" + r"\,G_R\ >\ 2G_R",
                     "And for the vertical base spring, numerically integrating Equation 4.33 gives about 3.57 G R, "
                     "well above the local value of two G R at base level, because the base feels the stiffer soil "
                     "below it.")],
                   kind="worked")
        self.header("4.2 η in action: the vertical skirt springs (L/D = 1, α = 1)")
        self.tag("worked")
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 1, 0.5], x_length=6.0, y_length=4.0,
                  axis_config=dict(color=MUTED, include_tip=False, font_size=20),
                  x_axis_config=dict(numbers_to_include=[0, 1, 2, 3, 4, 5])).move_to([-1.6, -0.3, 0])
        zl = VGroup(*[T(f"{z:g}", size=18, color=MUTED).next_to(ax.c2p(0, 1 - z), LEFT, buff=0.12)
                      for z in (0, 0.5, 1)])
        xl = T("G / G_R", size=22, color=MUTED).next_to(ax, UP, buff=0.15)
        yl = T("z/D", size=22, color=MUTED).next_to(zl, LEFT, buff=0.15)
        self.play(Create(ax), FadeIn(zl), FadeIn(xl), FadeIn(yl), run_time=0.8)
        loc = ax.plot_line_graph([float(G_profile(z, al)) for z in np.linspace(0, 1, 11)],
                                 [1 - z for z in np.linspace(0, 1, 11)], line_color=RED, add_vertex_dots=False,
                                 stroke_width=5)
        fac = ax.plot_line_graph([eta * float(G_profile(z, al)) for z in np.linspace(0, 1, 11)],
                                 [1 - z for z in np.linspace(0, 1, 11)], line_color=GREEN, add_vertex_dots=False,
                                 stroke_width=5)
        ll = T("local G(z): naive", size=22, color=RED).move_to([3.6, 1.0, 0])
        fl = T(f"η·G(z), η = {eta:.2f}: weighted", size=22, color=GREEN).move_to([3.6, 0.3, 0])
        self.say("Here's the effect along the skirt, depth going down. In red, the local profile the naive model "
                 "uses.", Create(loc), FadeIn(ll))
        self.play(ReplacementTransform(loc.copy(), fac), FadeIn(fl), run_time=1.5)
        self.say("In green, the factored profile: the same shape, stretched by eta, 2.33. Same shape, more "
                 "stiffness, because the skirt really feels the stiffer soil below its tip.")
        cl = para("With η, the normalised vertical and lateral skirt stiffness profiles for **all α collapse onto the "
                  "homogeneous one** (thesis Fig. 4.17, L/D = 1, ν = 0.2). For k_c^skirt, **η = 1**: no sensible w_ε "
                  "could be fitted, so the local G is used.", width_chars=34, size=20).move_to([3.6, -1.6, 0])
        self.say("And with this factor, the normalised vertical and lateral skirt profiles for every alpha collapse "
                 "onto the homogeneous one: thesis Figure 4.17. For the coupling skirt spring, eta is simply one, "
                 "because no sensible weight could be fitted.", FadeIn(cl))
        self.clear_stage()
        self.header("4.2 The recipe, step by step (guide p. 84)")
        self.tag("thesis")
        steps = bullets(["**1.** η^skirt = G_eq^skirt / G_sk for each skirt spring (Eqs 4.34, 4.36, 4.41, Table 4.3); "
                         "**η = 1 for k_c^skirt**.",
                         "**2.** G_eq^base for each base spring (Eqs 4.33, 4.35, 4.38, 4.39, Table 4.2).",
                         "**3.** Skirt springs from **Eqs 3.12–3.17** with G_fac(z) = η^skirt G(z).",
                         "**4.** Base springs from **Eqs 3.20–3.25** with G_eq^base.",
                         "Nothing else in oxCaisson-LE changes: same formulas, same assembly (Chapter 3), **only "
                         "modified moduli**."], width_chars=66, size=24, bullet="")
        for i, ln in enumerate(["Here's the whole recipe. Step one: compute eta for each skirt spring, from G eq skirt "
                                "and the average G along the skirt. Use one for the coupling spring.",
                                "Step two: compute G eq base for each base spring, with the Weibull weight.",
                                "Step three: get the skirt springs from Chapter 3's Equations 3.12 to 3.17, using the "
                                "factored modulus.",
                                "Step four: get the base springs from Equations 3.20 to 3.25, using G eq base.",
                                "And nothing else changes. Same spring formulas, same assembly into global "
                                "stiffnesses. Only the moduli are modified."]):
            self.say(ln, FadeIn(steps[i], shift=RIGHT * 0.2))
        self.check("Why does η^skirt multiply the local profile, instead of replacing it with one constant G_eq?",
                   explanation=["Because a constant G eq would make the skirt springs constant with depth, which is "
                                "wrong in soil that stiffens with depth. Scaling keeps the real shape, while matching "
                                "the equivalent soil's total work."])
        self.recap(["Eq 4.42: equal work along the skirt ⇒ η^skirt.",
                    "Eq 4.43: η^skirt = G_eq^skirt / G_sk; G_fac = ηG(z) keeps the shape.",
                    "Example: η = 2.33 ⇒ naive springs 57% too soft; G_eq^base ≈ 3.57 G_R vs 2 G_R local.",
                    "Recipe: η and G_eq^base, then Chapter 3's formulas unchanged."],
                   next_up="Does it work? Validation.")


# =====================================================================================
class S20_Validation(C4Base):
    SECTION = "4.2 Tables 4.4-4.5: validation"

    def construct(self):
        self.hook("Vertical stiffness error: from thirty-eight percent down to nine. But two springs got worse. "
                  "Honest science time.",
                  ["Time to grade the new method.",
                   "Some errors drop dramatically. Thirty-eight percent down to nine.",
                   "But two get worse. And a good engineer looks at both."])
        self.section("Section 20", "Validation", "thesis Figs 4.18–4.19 · Tables 4.4–4.5 · guide pages 84 to 85")
        self.header("4.2 Continuous profiles (thesis Fig. 4.18)")
        self.tag("thesis")
        c = bullets(["Fig. 4.18 repeats Fig. 4.8, now with **weighted** instead of naive predictions.",
                     "A **huge improvement**, with some **overestimation of K_M and K_C at high α**.",
                     "The method also improves **Gerolymos & Gazetas (2006c)** and **Varun et al. (2009)**."],
                    width_chars=62, size=26)
        for i, ln in enumerate(["First, continuous profiles. Thesis Figure 4.18 repeats Figure 4.8, but with weighted "
                                "instead of naive predictions.",
                                "A huge improvement, with some overestimation of the moment and coupling stiffnesses "
                                "at high alpha.",
                                "And it improves the other two Winkler models as well."]):
            self.say(ln, FadeIn(c[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.2 Layered soil: Table 4.4 (E_R = 100 MPa)")
        self.tag("thesis")
        rows = [["Depth", "Case 1 (stiffening)", "Case 2 (softening)", "Case 3 (soft middle)"],
                ["0 ≤ z/L ≤ 0.3", "1 E_R", "4 E_R", "2 E_R"],
                ["0.3 < z/L ≤ 0.7", "2 E_R", "2 E_R", "1 E_R"],
                ["z/L > 0.7", "4 E_R", "1 E_R", "4 E_R"]]
        tb = table(rows, [2.8, 3.0, 3.0, 3.0], size=21).move_to([0, 1.8, 0])
        self.play(FadeIn(tb), run_time=0.8)
        self.say("Next, layered soil: a three-layer system like that of Poulos, 1979, with a reference Young's "
                 "modulus of 100 megapascals. Thesis Table 4.4. Case one stiffens with depth, case two softens, and "
                 "case three has a soft middle layer.")
        for i, (E, x) in enumerate([([1, 2, 4], -4.0), ([4, 2, 1], 0.0), ([2, 1, 4], 4.0)]):
            ls = layer_stack(x, -0.2, [0.75, 1.0, 1.0], E, width=2.6, Gmax=4, labels=False)
            for j, r in enumerate([m for m in ls if isinstance(m, Rectangle)]):
                ls.add(T(f"{E[j]} E_R", size=20).move_to(r))
            t = T(f"Case {i + 1}", size=22, color=ACCENT).next_to(ls, DOWN, buff=0.15)
            self.play(FadeIn(ls), FadeIn(t), run_time=0.5)
        nb = para("The method had already worked well for a surface footing on layered soil (Suryasentana et al. "
                  "2017).", width_chars=70, size=20, color=MUTED).to_edge(DOWN, buff=0.35)
        self.say("Darker means stiffer. The method had already worked well for a surface footing on layered soil, in "
                 "Suryasentana and colleagues, 2017.", FadeIn(nb))
        self.clear_stage()
        self.header("4.2 Table 4.5: naive vs weighted, L/D = 1 (thesis Fig. 4.19)")
        self.tag("thesis")
        data = [("K_V", 5.59, 38.42, 4.87, 8.67), ("K_Q", -4.88, 13.37, -2.28, 4.84),
                ("K_H", -3.10, 26.18, -0.01, 2.45), ("K_M", -2.50, 2.72, 0.77, 12.25),
                ("K_C", -13.98, 16.93, -11.27, 30.09)]
        rows = [["Stiffness", "Naive avg diff (%)", "Naive RMSPE (%)", "Weighted avg diff (%)",
                 "Weighted RMSPE (%)"]] + [[n, f"{a:.2f}", f"{b:.2f}", f"{c_:.2f}", f"{d:.2f}"]
                                           for n, a, b, c_, d in data]
        tb = table(rows, [1.8, 2.7, 2.5, 3.0, 2.8], size=19).move_to([0, 2.0, 0])
        self.play(FadeIn(tb), run_time=0.8)
        self.say("And the scores, thesis Table 4.5, for L over D one. The average difference shows bias. The "
                 "root-mean-square percentage error, RMSPE, defined in Chapter 3, shows the typical size of the "
                 "error.")
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 40, 10], x_length=8.0, y_length=2.8,
                  axis_config=dict(color=MUTED, include_tip=False, font_size=18),
                  x_axis_config=dict(include_ticks=False),
                  y_axis_config=dict(numbers_to_include=[0, 10, 20, 30, 40])).move_to([0, -1.5, 0])
        self.play(Create(ax), run_time=0.6)
        bars = VGroup()
        for i, (n, _, nr, _, wr) in enumerate(data):
            for k, (v, col) in enumerate([(nr, RED), (wr, GREEN)]):
                h = ax.c2p(0, v)[1] - ax.c2p(0, 0)[1]
                b = Rectangle(width=0.55, height=max(h, 0.01), fill_color=col, fill_opacity=0.85, stroke_width=0)
                b.move_to([ax.c2p(i + 0.5, 0)[0] + (k - 0.5) * 0.6, ax.c2p(0, 0)[1] + h / 2, 0])
                bars.add(b)
            bars.add(T(n, size=20).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.15))
        leg = VGroup(T("naive RMSPE", size=18, color=RED), T("weighted RMSPE", size=18, color=GREEN)).arrange(
            RIGHT, buff=0.5).next_to(ax, RIGHT, buff=-1.6).shift(UP * 1.4)
        self.play(FadeIn(bars, lag_ratio=0.05), FadeIn(leg), run_time=1.5)
        self.say("In red, the naive errors. In green, weighted. The vertical stiffness error falls from 38 percent to "
                 "about 9. The horizontal from 26 to two and a half. Torsion from 13 to under 5.")
        self.say("But the moment stiffness gets worse, from under 3 percent to 12, and the coupling from 17 to 30.")
        self.clear_stage()
        self.why("If moment and coupling get worse, is the method still a win?",
                 ["Weighting improves **K_V, K_Q and K_H**, but **not K_M and K_C** in this layered case.",
                  "**Overall**, oxCaisson-LE with modulus weighting agrees **well with 3DFE** for **continuous and "
                  "layered** profiles.",
                  "And its key advantage is **transferability**: unlike closed forms like Guo & Randolph, it's not "
                  "tied to oxCaisson-LE and **improves other Winkler models** too (guide p. 85)."])
        self.matters("On a real site, the cone test shows layers, not a neat power law. The weighting method takes "
                     "any measured G profile, so a designer can feed the site data straight into the caisson "
                     "springs, and check the rocking springs with extra care, since they can get worse.")
        self.check("Which stiffness improved the most in RMSPE in the layered test?",
                   options=["K_M", "K_C", "K_V", "K_Q"], correct=2,
                   explanation=["K V, from 38.42 to 8.67 percent. K H improved a lot too, from 26.18 to 2.45."])
        self.recap(["Continuous profiles: huge improvement; some overestimation of K_M, K_C at high α.",
                    "Table 4.4: three-layer cases (stiffening, softening, soft middle).",
                    "Table 4.5: RMSPE K_V 38→9%, K_H 26→2.5%, K_Q 13→5%; K_M and K_C worse.",
                    "Key advantage: transferable to other Winkler models."],
                   next_up="Chapter summary.")


# =====================================================================================
class S21_Summary(C4Base):
    SECTION = "4 Chapter summary, questions and recap"

    def construct(self):
        self.hook("Forty-one percent apart at the start. Let's see how far we've come.",
                  ["Remember the puzzle we started with? Two methods, forty-one percent apart.",
                   "We now know exactly why, which one to trust, and how to use the idea for a whole caisson.",
                   "Let's pull it all together."])
        self.section("Summary", "Chapter 4 in ten points", "guide page 85")
        self.header("4 · Chapter summary, part 1 (guide p. 85)")
        self.tag("thesis")
        p1 = bullets(["**1.** Real soil stiffens with depth: G₀ ∝ (p′)^m, m ≈ 0.5 (Eq 4.1). oxCaisson-LE needs a rule "
                      "for non-homogeneous soil.",
                      "**2.** Mayne & Poulos and Gao et al. both put an average G into K_V = 2DG/(1 − ν): the first "
                      "averages 1/G (series), the second G (parallel).",
                      "**3.** Work-equivalence: equal work for equal displacement ⇒ equal stiffness; U₁ = U₂ defines "
                      "G_eq (Eqs 4.5–4.24).",
                      "**4.** Props 1a/1b (stress-based) ⇒ weighted harmonic mean; 2a/2b (strain-based) ⇒ weighted "
                      "arithmetic mean.",
                      "**5.** Surface footing: 3DFE confirms the stress-based propositions (∫u_ε dz ≈ 30× at α = 1); "
                      "Mayne & Poulos accurate, Gao overestimates with the wrong trend."],
                     width_chars=74, size=22, bullet="")
        for i, ln in enumerate(["One. Real soil stiffens with depth, G nought proportional to p prime to the m, with m "
                                "about a half. So oxCaisson-LE's homogeneous springs need a rule.",
                                "Two. Mayne and Poulos and Gao and colleagues both put an average modulus into the "
                                "footing formula. The first averages one over G, in series. The second averages G, in "
                                "parallel.",
                                "Three. Work-equivalence: equal work for equal displacement means equal stiffness, and "
                                "U one equals U two defines G eq.",
                                "Four. The stress-based propositions give a weighted harmonic mean; the strain-based "
                                "ones a weighted arithmetic mean.",
                                "Five. For surface footings, 3D finite elements confirm the stress-based propositions. "
                                "Mayne and Poulos are accurate; Gao overestimates, with the wrong trend."]):
            self.say(ln, FadeIn(p1[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4 · Chapter summary, part 2 (guide p. 85)")
        self.tag("thesis")
        p2 = bullets(["**6.** The naive assumption holds only for torsion; it under-predicts k_v^skirt by two-thirds, "
                      "and K_H, K_M, K_C at high α.",
                      "**7.** Base springs follow the stress-based (series) average; skirt springs the strain-based "
                      "(parallel) average.",
                      "**8.** Modulus weighting: Weibull weight below the base (Table 4.2; κ ≈ 1 for real skirts), "
                      "uniform weight from the surface to b > L/D (Table 4.3), integrated to 30D below the base.",
                      "**9.** Skirt springs use G_fac = η^skirt G, with η^skirt = G_eq^skirt/G_sk; η = 1 for "
                      "k_c^skirt.",
                      "**10.** Validation: big gains for continuous profiles; in layered soil RMSPE of K_V 38% → 9%, "
                      "but K_M and K_C worsen. The method transfers to other Winkler models."],
                     width_chars=74, size=22, bullet="")
        for i, ln in enumerate(["Six. The naive assumption holds only for torsion. It under-predicts the vertical "
                                "skirt spring by two-thirds, and the horizontal, moment and coupling stiffnesses at "
                                "high alpha.",
                                "Seven. Base springs follow the series average; skirt springs the parallel average.",
                                "Eight. The modulus weighting method: a Weibull weight below the base, an exponential "
                                "for real skirts, and a uniform weight from the surface to b, beyond the tip. "
                                "Integrated to thirty diameters below the base.",
                                "Nine. Skirt springs use the factored modulus, eta times G, with eta equal to G eq "
                                "skirt over the skirt average. Eta is one for coupling.",
                                "Ten. Validation: big gains for continuous profiles. In layered soil the vertical "
                                "error falls from 38 to 9 percent, though moment and coupling worsen. And the method "
                                "transfers to other Winkler models."]):
            self.say(ln, FadeIn(p2[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Why does “same work for the same displacement” pin down a single equivalent modulus G_eq? "
                   "(guide p. 85)",
                   explanation=["Work equals strain energy, a half K delta squared. So equal work at equal "
                                "displacement means equal stiffness. And a homogeneous half-space's stiffness is "
                                "proportional to its modulus, so only one G eq matches."])
        self.check("In the stress-based form, why are soft layers dominant? (guide p. 86)",
                   explanation=["For fixed stresses, each plane stores energy in proportion to one over G. So "
                                "flexibilities add like springs in series, and G eq is a weighted harmonic mean, "
                                "pulled towards the softest layers."])
        self.check("Why does the method of Gao et al. predict a stiffness that RISES with α? (guide p. 86)",
                   explanation=["It uses fixed strain weights from homogeneous soil. In reality the strains move up "
                                "into the soft surface soil as alpha grows, so the fixed weights over-count the stiff "
                                "deep soil and overestimate G eq."])
        self.check("Why do base springs use w_σ and skirt springs use w_ε? (guide p. 86)",
                   explanation=["The untie tests showed that the stress-based integral and w sigma are nearly "
                                "invariant for the base, while the strain-based ones are more invariant for the "
                                "skirt. Physically, the base loads planes in series, while the rigid skirt moves all "
                                "its slices together, in parallel."])
        self.check("For L/D = 1, ν = 0.2, what is b̂ for k_v^skirt, and what does it mean? (guide p. 86)",
                   explanation=["b hat is 2.28 plus 0.272 times 0.2, times one: 2.33. The vertical skirt springs "
                                "average G uniformly from the surface to 2.33 diameters, well below the skirt tip at "
                                "one diameter."])
        self.matters("Most real offshore sites stiffen with depth or come in layers. With modulus weighting, "
                     "oxCaisson-LE turns a site's measured stiffness profile into caisson springs in seconds, with the "
                     "vertical and lateral stiffness close to full 3D finite elements.")
        self.recap(["Soil stiffens with depth; two published averages clash.",
                    "Work-equivalence: series (stress) vs parallel (strain) weighting.",
                    "3DFE: series wins for footings and caisson bases; parallel for skirts.",
                    "Modulus weighting: Weibull below the base, uniform along the skirt, η^skirt.",
                    "Big gains for K_V and K_H; watch K_M and K_C in layered soil."],
                   next_up="Chapter 5: what if the skirt is flexible, not rigid?")
