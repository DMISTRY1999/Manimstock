"""Part I, Chapter 4 (scenes 10-13): the 3D finite element test of the two families. The depth profile (Eq. 4.27),
the model and its validation (Table 4.1), Booker et al.'s exact result (Eq. 4.28), extracting and rescaling the
plane energies (Eqs 4.29-4.32), and what Figs 4.3-4.5 show.

Source: guide pp. 75-78 (thesis Sections 4.1.3-4.1.5)."""
from ch04_common import *  # noqa: F401,F403


def kv_mayne_smooth(alpha, nu):
    """K_V/(G_R D) from Eq. 4.3 for the profile of Eq. 4.27 (our calculation). Zero for alpha = 1 (divergent)."""
    if alpha >= 1:
        return 0.0
    return 2 / (1 - nu) * G_mayne(lambda z: G_profile(z, alpha), nu)


def kv_gao_smooth(alpha, nu):
    """K_V/(G_R D) from Eq. 4.4 for the profile of Eq. 4.27 (our calculation)."""
    return 2 / (1 - nu) * G_gao(lambda z: G_profile(z, alpha), nu)


TABLE_41 = [  # thesis Table 4.1: nu, alpha, Doherty et al. (2005), 3DFE, deviation %
    (0.2, 0, 2.65, 2.67, "0.75"), (0.2, 0.2, 2.5, 2.5, "0"), (0.2, 0.6, 1.63, 1.61, "1.23"),
    (0.2, 1, 0, 0.58, "–"), (0.49, 0, 4.04, 4.04, "0"), (0.49, 0.2, 4.37, 4.26, "2.52"),
    (0.49, 0.6, 4.39, 3.99, "9.11"), (0.49, 1, 3.72, 2.71, "27.15"), (0.499, 0, 4.04, 4.11, "1.73"),
    (0.499, 0.2, 4.37, 4.37, "0"), (0.499, 0.6, 4.39, 4.26, "2.96"), (0.499, 1, 3.72, 3.34, "10.21")]


# =====================================================================================
class S10_3DFESetup(C4Base):
    SECTION = "4.1 Eq. 4.27 and Table 4.1: the 3DFE test bed"

    def construct(self):
        self.hook("One number, α, to describe almost any soil profile you'll meet. How?",
                  ["To test the two families fairly, we need lots of different soil profiles.",
                   "But we don't want a hundred parameters.",
                   "The trick: one exponent, alpha, that sweeps from uniform soil to soil with zero stiffness at the "
                   "surface."])
        self.section("Section 10", "The 3D finite element test bed", "thesis Eq. 4.27 · Table 4.1 · guide pages 75 "
                     "to 76")
        self.header("4.1 Eq. 4.27: one-parameter depth profile (Doherty et al. 2005)")
        self.tag("thesis")
        e = Tex_(r"G=G_R\left(\frac{2z}{D}\right)^{\alpha}", size=56).move_to([-3.6, 2.0, 0])
        lab = T("(4.27)", size=22, color=MUTED).next_to(e, RIGHT, buff=0.3)
        self.play(Write(e), FadeIn(lab), run_time=1.2)
        terms = bullets(["**G_R**: reference shear modulus, the value at **z = D/2** (where 2z/D = 1).",
                         "**α = 0**: homogeneous soil.",
                         "**α = 1**: linear increase from **zero** at the surface.",
                         "**0 < α < 1**: steep near the surface, then flattening. α plays the role of m in Eq. 4.1."],
                        width_chars=34, size=22).move_to([-3.4, -0.6, 0])
        ax = weight_axes(x_range=(0, 2, 1), y_range=(0, 2, 1), x_length=4.0, y_length=4.0, xlab=r"\tilde z=z/D",
                         ylab=r"G/G_R").move_to([3.4, -0.2, 0])
        A = ax[0]
        self.play(Create(ax), run_time=0.8)
        cols = {0: MUTED, 0.2: ACCENT, 0.6: GOLD, 1.0: RED}
        curves = VGroup()
        for i, (a, c) in enumerate(cols.items()):
            cur = A.plot(lambda z, a=a: float(G_profile(z, a)), x_range=[0.001, 1.0, 0.005], color=c,
                         stroke_width=4)
            tl = T(f"α = {a:g}", size=20, color=c).move_to(A.c2p(1.2, 0.4 + 0.42 * i))
            curves.add(cur, tl)
        self.say("This is thesis Equation 4.27, the profile used by Doherty and colleagues, 2005. G R is the shear "
                 "modulus at half a diameter down.", FadeIn(terms[0]))
        self.say("Alpha equal to zero is uniform soil.", FadeIn(terms[1]), Create(curves[0]), FadeIn(curves[1]))
        self.say("Alpha equal to one is a straight line from zero at the surface.", FadeIn(terms[2]),
                 Create(curves[6]), FadeIn(curves[7]))
        self.say("And in between, curves that rise steeply near the surface, then flatten. Alpha plays the role of "
                 "the exponent m from Equation 4.1.", FadeIn(terms[3]), Create(curves[2]), FadeIn(curves[3]),
                 Create(curves[4]), FadeIn(curves[5]))
        dot = Dot(A.c2p(0.5, 1), color=INK, radius=0.07)
        dl = T("all meet at z = D/2", size=20, color=INK).next_to(dot, UL, buff=0.1)
        self.say("Notice: every curve passes through the same point, G equals G R at half a diameter down. That's the "
                 "definition of G R.", FadeIn(dot), FadeIn(dl))
        self.clear_stage()
        self.header("4.1 The 3DFE model (guide p. 76; thesis Figs 4.1–4.2)")
        self.tag("thesis")
        pts = bullets(["**Footing:** rigid circular surface footing, diameter D, on G(z) of Eq. 4.27 (Fig. 4.1).",
                       "**Mesh:** as in Chapter 3, but a **half model**, since the problem is symmetric (Fig. 4.2).",
                       "**Soil:** weightless, linear elastic; **α = 0, 0.2, 0.6, 1** and **ν = 0.2, 0.49**.",
                       "**Depth variation:** coded as an Abaqus **UMAT**, a user subroutine that sets the stiffness "
                       "at each integration point from its depth.",
                       "**Boundaries:** bottom fixed in all directions, periphery fixed radially; a vertical "
                       "displacement prescribed at the reference point RP; the reaction gives K_V."],
                      width_chars=68, size=23)
        for i, ln in enumerate(["The model: a rigid circular footing, diameter D, sitting on the profile of Equation "
                                "4.27.",
                                "The mesh is like Chapter 3's, but only half of it, because the problem is symmetric: "
                                "half the elements, same answer.",
                                "The soil is weightless and linear elastic, with alpha of 0, 0.2, 0.6 and 1, and nu "
                                "of 0.2 and 0.49.",
                                "The depth variation is coded as an Abaqus UMAT: a user subroutine that lets the "
                                "stiffness at each integration point depend on its depth.",
                                "The bottom is fixed in all directions, the sides radially. A vertical displacement is "
                                "prescribed at the reference point, and the reaction load gives K V."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.1 Table 4.1: K_V / G_R D, Doherty et al. (2005) vs 3DFE")
        self.tag("thesis")
        rows = [["ν", "α", "Doherty", "3DFE", "Dev. (%)"]] + [[f"{n:g}", f"{a:g}", f"{d:g}", f"{f:g}", dv]
                                                             for n, a, d, f, dv in TABLE_41]
        tb = table(rows, [1.3, 1.0, 1.7, 1.5, 1.7], size=19).move_to([-2.4, -0.3, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's the validation, thesis Table 4.1: the normalised vertical stiffness from Doherty and "
                 "colleagues against the thesis's 3D finite elements.")
        notes = bullets(["Fair agreement, **except ν = 0.49**: Doherty used **ν = 0.499**. Rerun at 0.499: better.",
                         "ν = 0.2: stiffness **falls** as α grows: with G_R fixed at D/2, larger α **softens** the "
                         "highly stressed surface soil.",
                         "Near ν = 0.5, very sensitive: α = 1 goes **2.71 → 3.34** from ν = 0.49 to 0.499.",
                         "α = 0, ν = 0.2: about **2.65**, the rough-footing value of Section 2, not 2.5."],
                        width_chars=34, size=20).move_to([3.7, -0.2, 0])
        for i, ln in enumerate(["Agreement is fair, except for nu 0.49, because Doherty and colleagues actually used "
                                "0.499. Rerunning at 0.499 gives much better agreement.",
                                "For nu 0.2, the stiffness falls as alpha grows. Why? G R is pinned at half a "
                                "diameter, so a larger alpha means softer soil near the surface, exactly where the "
                                "stresses are highest.",
                                "Near nu of a half, the results are very sensitive to nu. At alpha one, the stiffness "
                                "jumps from 2.71 to 3.34 between 0.49 and 0.499.",
                                "And for uniform soil at nu 0.2 we see about 2.65, the rough-footing value from "
                                "Section 2."]):
            self.say(ln, FadeIn(notes[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Doherty reports exactly 0 for ν = 0.2, α = 1, but 3DFE gives 0.58. Who's right?",
                 ["With α = 1 the soil has **zero stiffness at the surface**.",
                  "In Eq. 4.3 the integrand near the surface is (1 − ν − 2ν²)/G, and with G ∝ z that is like **1/z**: "
                  "its integral **diverges**. Infinite settlement ⇒ **zero stiffness** whenever ν < 0.5.",
                  "Only at ν = 0.5 does 1 − ν − 2ν² vanish (it is 0.72 at ν = 0.2). A mesh **can't resolve** an "
                  "infinitely soft surface, which is presumably why 3DFE returns a finite 0.58 (guide p. 76)."],
                 kind="BUT WHY?")
        self.board("Checking 1 − ν − 2ν² (worked here)",
                   [(r"\tilde z\to0:\ \tilde\sigma_z=1,\ \tilde\sigma_r=\tfrac12+\nu\ \Rightarrow\ \tilde\sigma_z-2\nu"
                     r"\tilde\sigma_r=1-\nu-2\nu^2", "At the surface, sigma z tilde is one, and sigma r tilde is a half "
                     "plus nu. So the integrand's numerator is one minus nu minus two nu squared."),
                    (r"\nu=0.2:\ 1-0.2-0.08=0.72;\qquad \nu=0.5:\ 1-0.5-0.5=0",
                     "At nu 0.2 that's 0.72. At nu a half, it's exactly zero."),
                    (r"\int_0\frac{0.72}{z}\,dz=\infty\ \Rightarrow\ K_V=0", "So with G growing like z, the "
                     "integral of 0.72 over z blows up at the surface. Infinite flexibility, zero stiffness.")],
                   kind="derivation")
        self.check("Why does the vertical stiffness fall as α rises (ν = 0.2, G_R fixed)?",
                   options=["Deep soil gets softer", "The surface soil, where stress is highest, gets softer",
                            "Poisson's ratio changes", "The footing gets smaller"], correct=1,
                   explanation=["Because G R is fixed at half a diameter, raising alpha softens the shallow soil, "
                                "and that's where the stresses, and so the strains, are concentrated."])
        self.recap(["Eq 4.27: G = G_R(2z/D)^α; α = 0 uniform, α = 1 linear from zero.",
                    "3DFE: half model, UMAT for G(z), α = 0–1, ν = 0.2, 0.49.",
                    "Table 4.1: fair agreement; ν = 0.499 fixes the 0.49 rows.",
                    "α = 1, ν < 0.5: true stiffness 0 (1/z divergence); mesh gives 0.58."],
                   next_up="An exact answer for incompressible Gibson soil.")


# =====================================================================================
class S11_Booker(C4Base):
    SECTION = "4.1 Eq. 4.28: Booker et al. (1985) and the Gibson soil"

    def construct(self):
        self.hook("Soil whose stiffness grows from zero, perfectly incompressible. And the answer is... π?",
                  ["Here's one of those results that feels like magic.",
                   "Incompressible soil, stiffness growing linearly from zero.",
                   "The normalised stiffness of a rigid footing comes out as exactly pi."])
        self.section("Section 11", "An exact benchmark: Booker et al. (1985)", "thesis Eq. 4.28 · guide page 77")
        self.board("Eq. 4.28: incompressible soil, G growing linearly from zero",
                   [(r"S_z=\frac{3q_z}{2\,\big(2(1+\nu)\big)\,m}", "For nu 0.499, alpha one, the thesis compares with "
                     "Booker and colleagues, 1985. Their settlement: three q z over two, times two one plus nu, times "
                     "m."),
                    (r"m=\frac{2G_R}{D}\ \text{(gradient of }G\text{, not the exponent of Eq. 4.1)},\quad "
                     r"2(1+\nu)m=\text{gradient of }E", "Here m is the gradient of the shear modulus profile, two G R "
                     "over D. Careful: not the exponent m of Equation 4.1. And two one plus nu times m is the "
                     "gradient of Young's modulus."),
                    (r"\nu=0.5:\ 2(1+\nu)=3\ \Rightarrow\ S_z=\frac{3q_z}{6m}=\frac{q_z}{2m}",
                     "With nu a half, two one plus nu is three, so S z is q z over two m."),
                    (r"\frac{V}{S_z}=\frac{q_z\,\pi D^2/4}{q_z/2m}=\frac{2m\pi D^2}{4}=\pi G_RD",
                     "Then V over S z is q z pi D squared over four, divided by q z over two m. With m equal to two G "
                     "R over D, that's pi G R D."),
                    (r"\frac{K_V}{G_RD}=\pi\approx3.14", "So the normalised stiffness is exactly pi.")],
                   kind="derivation")
        self.header("4.1 Who gets closer to π? (guide p. 77)")
        self.tag("worked")
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 4, 1], x_length=6.0, y_length=4.0,
                  axis_config=dict(color=MUTED, include_tip=False),
                  y_axis_config=dict(numbers_to_include=[0, 1, 2, 3, 4])).move_to([-1.6, -0.4, 0])
        vals = [("exact π", PI, GREEN), ("3DFE", 3.34, ACCENT), ("Doherty", 3.72, GOLD)]
        bars = VGroup()
        for i, (n, v, c) in enumerate(vals):
            b = Rectangle(width=1.0, height=ax.c2p(0, v)[1] - ax.c2p(0, 0)[1], fill_color=c, fill_opacity=0.8,
                          stroke_width=0)
            b.move_to(ax.c2p(0.5 + i, v / 2))
            t = T(f"{n}\n{v:.2f}", size=20, color=c).next_to(b, UP, buff=0.1)
            bars.add(b, t)
        yl = T("K_V / G_R D", size=22, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
        self.play(Create(ax), FadeIn(yl), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.2), run_time=1.5)
        verdict = bullets(["3DFE **3.34** is about **6%** high.", "Doherty's **3.72** is about **18%** high.",
                           "So the thesis's model agrees **better** with the exact solution."],
                          width_chars=26, size=24).move_to([4.4, 0.3, 0])
        for i, ln in enumerate(["Compared with pi, 3.14, the thesis's 3D finite element value, 3.34, is about six "
                                "percent high.",
                                "Doherty's 3.72 is about eighteen percent high.",
                                "So the thesis's model agrees better with the exact solution. A good sign for what "
                                "follows."]):
            self.say(ln, FadeIn(verdict[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Why do rigid and flexible footings settle ALIKE on this special soil?",
                 ["It's **Gibson's (1967) soil**: incompressible, with G growing linearly from zero.",
                  "Such a soil behaves like a **bed of independent springs**: each point settles by its own pressure "
                  "(thesis Appendix A.1: S_z = q_z/2kG).",
                  "No spreading to neighbours means a uniform pressure already gives a uniform settlement, so rigid = "
                  "flexible (guide p. 77)."],
                 kind="BUT WHY?")
        self.check("In Eq. 4.28, what does m stand for?",
                   options=["The exponent of Eq. 4.1", "The gradient of G with depth, 2G_R/D", "The footing mass",
                            "Poisson's ratio"], correct=1,
                   explanation=["The gradient of the shear modulus profile, two G R over D. The same letter as the "
                                "exponent in Equation 4.1, but a different meaning."])
        self.recap(["Eq 4.28: incompressible Gibson soil ⇒ K_V/(G_R D) = π exactly.",
                    "m here = gradient of G (2G_R/D), not the exponent of Eq 4.1.",
                    "3DFE 3.34 (6% high) beats Doherty's 3.72 (18% high).",
                    "Gibson soil: a bed of independent springs."],
                   next_up="The verdict on the two methods, and why.")


# =====================================================================================
class S12_TestingPropositions(C4Base):
    SECTION = "4.1 Fig. 4.3 and Eqs 4.29-4.32: testing the propositions"

    def construct(self):
        self.hook("One method tracks 3DFE beautifully. The other gets even the direction wrong. Why?",
                  ["Verdict first, reasons after.",
                   "One method agrees remarkably well with the 3D finite elements.",
                   "The other doesn't just get the number wrong. It gets the trend backwards."])
        self.section("Section 12", "The verdict, and how to test the assumptions",
                     "thesis Fig. 4.3 · Eqs 4.29–4.32 · guide page 77 to 78")
        self.header("4.1 The verdict (thesis Fig. 4.3, guide p. 77)")
        self.tag("thesis")
        vb = bullets(["**Mayne & Poulos (1999)** agree **remarkably well** with 3DFE.",
                      "**Gao et al. (1992)** agree only at **low α**, and perform poorly at higher α.",
                      "Worse: Gao predicts stiffness **rising** with α; 3DFE shows it **falling**."],
                     width_chars=60, size=26).move_to([0, 1.2, 0])
        for i, ln in enumerate(["Here's the verdict, from thesis Figure 4.3. Mayne and Poulos agree remarkably well "
                                "with the finite elements.",
                                "Gao and colleagues agree only at low non-homogeneity, low alpha, and perform poorly "
                                "at higher alpha.",
                                "Worse, Gao predicts a stiffness that rises with alpha, while the finite elements show "
                                "it falling."]):
            self.say(ln, FadeIn(vb[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.1 Seeing the wrong trend (our calculation, ν = 0.2)")
        self.tag("worked")
        alphas = [0, 0.2, 0.6, 1.0]
        fe = {0: 2.67, 0.2: 2.5, 0.6: 1.61, 1.0: 0.58}
        my = [kv_mayne_smooth(a, 0.2) for a in alphas]
        ga = [kv_gao_smooth(a, 0.2) for a in alphas]
        rows = [["α", "3DFE (Table 4.1)", "Mayne & Poulos", "Gao et al."]] + [
            [f"{a:g}", f"{fe[a]:.2f}", ("0 (diverges)" if a >= 1 else f"{m:.2f}"), f"{g:.2f}"]
            for a, m, g in zip(alphas, my, ga)]
        tb = table(rows, [1.0, 2.6, 2.6, 2.0], size=22).move_to([0, 0.9, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Let's see it with numbers. We coded both formulas, Equations 4.3 and 4.4, for the profile of "
                 "Equation 4.27 with nu 0.2, using the smooth-footing front factor, and put them beside the thesis's "
                 "finite element values.")
        self.say("Mayne and Poulos fall with alpha, just like the finite elements: 2.5, 2.55, 1.88, then zero, the "
                 "true answer for alpha one. Gao rises: 2.5, 2.61, 4.05, and over ten at alpha one. Wrong direction "
                 "entirely.")
        nb = para("Small offsets at α = 0 are the smooth (2.5) vs rough (2.65) footing difference. These are **our** "
                  "numbers, to illustrate the trend of the thesis's Fig. 4.3.", width_chars=64, size=22,
                  color=MUTED).next_to(tb, DOWN, buff=0.5)
        self.say("The small offset at alpha zero is just the smooth versus rough footing difference. And remember, "
                 "these are our numbers, made to illustrate the trend in the thesis's figure.", FadeIn(nb))
        self.clear_stage()
        self.why("The formulas look alike. So what makes one right and one wrong?",
                 ["Not the algebra: the **assumptions underneath**.",
                  "Mayne & Poulos rest on **Propositions 1a, 1b**; Gao on **2a, 2b**.",
                  "So measure u_σ and u_ε inside the 3DFE runs and **test each proposition directly** (guide p. 77)."],
                 kind="BUT HOW?")
        self.board("Eqs 4.29–4.30: extracting u_σ and u_ε from 3DFE",
                   [(r"U=\int_0^\infty\frac{u_\sigma}{G}dz\ \Rightarrow\ \frac{\partial U}{\partial z}=\frac{u_\sigma}{G}",
                     "u sigma and u epsilon could be computed element by element from Equations 4.7 and 4.17. But "
                     "Abaqus already reports each element's strain energy. So differentiate Equation 4.8 with respect "
                     "to depth: d U d z equals u sigma over G."),
                    (r"U=\int_0^\infty G\,u_\varepsilon\,dz\ \Rightarrow\ \frac{\partial U}{\partial z}=G\,u_\varepsilon",
                     "And from Equation 4.18: d U d z equals G times u epsilon."),
                    (r"u_\sigma=\frac{\partial U}{\partial z}\,G,\qquad u_\varepsilon=\frac{\partial U}{\partial z}\,"
                     r"\frac1G", "Hence Equations 4.29 and 4.30."),
                    (r"\frac{\partial U}{\partial z}\approx\frac{\sum(\text{element energies at that depth})}"
                     r"{\text{element height}}", "d U d z, the energy per unit depth, is found by adding up the "
                     "strain energy of all elements at one depth and dividing by their height. That works because "
                     "the mesh is structured: all elements at one depth share the same height.")],
                   kind="thesis")
        self.why("The propositions compare WORK-EQUIVALENT half-spaces. But the 3DFE runs all have different stiffness. "
                 "So how can we compare them?",
                 ["Rescale each run to **one unit of work**.",
                  "Under a prescribed displacement, the load and hence the work is **∝ G**: U ∝ G.",
                  "So scale the whole G profile by **k = 1/U**, and every run does exactly **unit work** (guide p. "
                  "78)."],
                 kind="BUT HOW?")
        self.board("Eqs 4.31–4.32: rescaling to unit work",
                   [(r"G\to kG,\ U\to kU,\qquad k=\frac1U", "Scale G by k. The work scales by k too. Choose k equals "
                     "one over U."),
                    (r"(u_\sigma)_{\text{unit}}=\frac{\partial(kU)}{\partial z}\,kG=k^2\,\frac{\partial U}{\partial z}G",
                     "Then u sigma per unit work picks up k squared. Equation 4.31."),
                    (r"(u_\varepsilon)_{\text{unit}}=\frac{\partial(kU)}{\partial z}\,\frac1{kG}=\frac{\partial U}"
                     r"{\partial z}\,\frac1G", "And u epsilon picks up nothing: the k's cancel. Equation 4.32."),
                    (r"\text{correction: the thesis prints }G\text{ as the last factor of 4.32; it is }1/G",
                     "A correction noted in the guide: the thesis prints the last factor of 4.32 as G. Since the k's "
                     "cancel, it must be one over G, matching Equation 4.30.")],
                   kind="thesis")
        self.why("Why k² for u_σ but nothing for u_ε?",
                 ["Scale G by k under the **same displacement**: the **strains don't change**, the **stresses "
                  "multiply by k**.",
                  "u_σ is **quadratic in stress** ⇒ scales by **k²**.",
                  "u_ε depends **only on strains** ⇒ unchanged (guide p. 78)."])
        self.check("Double the whole G profile under the same prescribed displacement. What happens to u_σ?",
                   options=["Unchanged", "Doubles", "Quadruples", "Halves"], correct=2,
                   explanation=["It quadruples. The stresses double, the strains stay the same, and u sigma is "
                                "quadratic in stress."])
        self.recap(["Fig 4.3: Mayne & Poulos match 3DFE; Gao fails at high α, with the wrong trend.",
                    "Eqs 4.29–4.30: u_σ = (∂U/∂z)G, u_ε = (∂U/∂z)/G from element energies.",
                    "Eqs 4.31–4.32: rescale to unit work, k = 1/U; u_σ ∝ k², u_ε unchanged.",
                    "Correction: last factor of 4.32 is 1/G."],
                   next_up="What the energies reveal.")


# =====================================================================================
class S13_WhatEnergiesShow(C4Base):
    SECTION = "4.1 Figs 4.4-4.5: which propositions hold, and why"

    def construct(self):
        self.hook("The stresses barely move. The strains go wild. Thirty times wild.",
                  ["The 3D finite elements are in.",
                   "One kind of energy barely changes from profile to profile.",
                   "The other changes by a factor of thirty. Guess which is which?"])
        self.section("Section 13", "What the energies show", "thesis Figs 4.4–4.5 · Section 4.1.5 · guide page 78")
        self.header("4.1 Propositions 1a vs 2a (thesis Fig. 4.4)")
        self.tag("thesis")
        ax = Axes(x_range=[0, 1.1, 0.2], y_range=[0, 32, 10], x_length=6.0, y_length=3.8,
                  axis_config=dict(color=MUTED, include_tip=False, font_size=20),
                  x_axis_config=dict(numbers_to_include=[0, 0.2, 0.6, 1.0]),
                  y_axis_config=dict(numbers_to_include=[0, 10, 20, 30])).move_to([-1.8, -0.4, 0])
        xl = Tex_(r"\alpha", size=30, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.35)
        yl = T("∫u dz per unit work ÷ value at α = 0", size=20, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        flat = ax.plot(lambda a: 1.0, x_range=[0, 1], color=ACCENT, stroke_width=5)
        steep = VMobject(color=RED, stroke_width=5).set_points_smoothly(
            [ax.c2p(a, v) for a, v in [(0, 1), (0.2, 2.0), (0.6, 7.0), (1.0, 30.0)]])
        fl = T("∫u_σ dz: barely changes", size=22, color=ACCENT).next_to(ax.c2p(0.55, 1), UP, buff=0.3)
        sl = T("∫u_ε dz: ≈ 30× at α = 1", size=22, color=RED).next_to(ax.c2p(1.0, 30), LEFT, buff=0.3)
        sk = T("sketch of the trend reported in the guide, not thesis data points", size=18,
               color=MUTED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(sk), run_time=0.4)
        self.say("Thesis Figure 4.4 plots the integrated energies per unit work, normalised by the uniform case. Here's "
                 "a sketch of the trend.")
        self.say("The stress-based integral, blue, barely changes between profiles.", Create(flat), FadeIn(fl))
        self.say("The strain-based integral, red, changes hugely: to about thirty times its uniform value at alpha "
                 "one.", Create(steep), FadeIn(sl))
        v = self.box("thesis", "**Proposition 1a** is approximately **true**; **2a** is **not**.", width_chars=24,
                     size=24, title="Verdict")
        v.move_to([4.6, 0.6, 0])
        self.play(FadeIn(v), run_time=0.6)
        self.say("So Proposition 1a is approximately true, and 2a is not.")
        self.clear_stage()
        self.header("4.1 Propositions 1b vs 2b (thesis Fig. 4.5)")
        self.tag("thesis")
        axl = weight_axes(x_range=(0, 2, 1), y_range=(0, 2, 1), x_length=4.4, y_length=3.0,
                          ylab=r"w_\sigma").move_to([-3.4, -0.1, 0])
        axr = weight_axes(x_range=(0, 2, 1), y_range=(0, 2, 1), x_length=4.4, y_length=3.0,
                          ylab=r"w_\varepsilon").move_to([3.0, -0.1, 0])
        self.play(Create(axl), Create(axr), run_time=0.8)
        AL, AR = axl[0], axr[0]
        base = lambda z: float(w_mayne(z, 0.2))  # noqa: E731
        ls = VGroup(*[AL.plot(lambda z, s=s: base(z) * s, x_range=[0.01, 2, 0.01], color=c, stroke_width=3)
                      for s, c in [(1.0, MUTED), (1.03, ACCENT), (0.97, GOLD)]])
        rs = VGroup()
        for k, c in [(1.0, MUTED), (2.2, ACCENT), (5.0, GOLD)]:
            rs.add(AR.plot(lambda z, k=k: 0.8 * k * np.exp(-k * z), x_range=[0.01, 2, 0.01], color=c,
                           stroke_width=3))
        sk = T("sketches of the shapes described in the guide (grey α = 0, then rising α)", size=18,
               color=MUTED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(sk), run_time=0.4)
        self.say("Figure 4.5 compares the shapes of the weight functions. Again, sketches of what the guide "
                 "describes. On the left, the stress weight w sigma keeps nearly the same shape for every profile.",
                 Create(ls), run_time=2)
        self.say("On the right, the strain weight w epsilon changes significantly. As alpha grows, it bunches up near "
                 "the surface: the soil deformation concentrates in the soft shallow soil.", Create(rs), run_time=2)
        v2 = self.box("thesis", "**1b** approximately **true**; **2b** **not**.", width_chars=22, size=22,
                      title="Verdict")
        v2.move_to([0, 2.2, 0])
        self.play(FadeIn(v2), run_time=0.5)
        self.say("So Proposition 1b is approximately true, and 2b is not.")
        self.clear_stage()
        self.header("4.1 And the published weights? (guide p. 78)")
        self.tag("thesis")
        pts = bullets(["At α = 0: **w_mayne matches w_σ**, and **w_gao matches w_ε**. Both are right for uniform "
                       "soil.",
                       "As α grows, the true strain weight **moves up** to the soft surface; Gao's **fixed** weight "
                       "doesn't.",
                       "So Gao **over-counts the stiff deep soil** ⇒ an overestimated modulus that **rises with α**: "
                       "the wrong trend of Fig. 4.3."], width_chars=64, size=25)
        for i, ln in enumerate(["The published weights are on Figure 4.5 too. For uniform soil, w mayne matches w "
                                "sigma, and w gao matches w epsilon. Both are right there.",
                                "But as alpha grows, the true strain weight moves up toward the soft surface. Gao's "
                                "fixed weight does not.",
                                "So Gao over-counts the stiffer deep soil, and gives a modulus that is too high and "
                                "rising with alpha. That's exactly the wrong trend we saw."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("But WHY should the stresses stay put while the strains wander?",
                 ["Cut the weightless soil along **any horizontal plane**: the vertical stresses on it must **add up "
                  "to the load V**, whatever G is.",
                  "So **equilibrium alone** pins down much of the stress field.",
                  "Strains are stress ÷ stiffness, so they **crowd into the soft layers**. Freezing stresses (series) "
                  "is far **more robust** than freezing strains (parallel) (guide p. 78)."])
        self.header("4.1 Equilibrium, drawn")
        self.tag("background")
        col = soil_column(x=0, top=2.4, depth=4.2, width=6.0, alpha=0.6)
        ft = Rectangle(width=1.8, height=0.25, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to(
            [0, 2.52, 0])
        V = Arrow([0, 3.5, 0], [0, 2.7, 0], buff=0, color=RED, stroke_width=6)
        Vl = Tex_(r"V", size=30, color=RED).next_to(V, RIGHT, buff=0.1)
        cut = DashedLine([-3.2, 0.6, 0], [3.2, 0.6, 0], color=GOLD, stroke_width=4)
        ups = VGroup(*[Arrow([x, 0.0, 0], [x, 0.55, 0], buff=0, color=GOLD, stroke_width=3,
                             max_tip_length_to_length_ratio=0.3) for x in np.linspace(-2.6, 2.6, 11)])
        eq = Tex_(r"\iint\sigma_z\,dA=V\quad\text{on every plane, whatever }G(z)", size=34).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(col), FadeIn(ft), GrowArrow(V), FadeIn(Vl), run_time=1.0)
        self.say("Push on the footing with load V. Now slice the soil along any horizontal plane.", Create(cut))
        self.say("The vertical stresses across that plane must add up to V. Always. Whatever the stiffness profile. "
                 "Equilibrium doesn't care about G.", FadeIn(ups, lag_ratio=0.05), Write(eq))
        self.say("The strains, though, are stress divided by stiffness, so they pile up wherever the soil is soft. "
                 "That's why the stress pattern is the robust thing to freeze.")
        self.clear_stage()
        concl = self.box("thesis", "The method of **Mayne & Poulos (1999)** is **more accurate** than that of **Gao et "
                         "al. (1992)** because its assumptions (**Propositions 1a and 1b**) are **more valid** than "
                         "theirs (2a and 2b). It is theoretically more realistic, and it shows how strongly model "
                         "accuracy depends on **model assumptions**.", width_chars=56, size=26,
                         title="Conclusion, thesis Section 4.1.5 (guide p. 78)")
        self.play(FadeIn(concl), run_time=0.8)
        self.say("The conclusion of thesis Section 4.1.5. The method of Mayne and Poulos is more accurate than that of "
                 "Gao and colleagues because its underlying assumptions, Propositions 1a and 1b, are more valid. It's "
                 "theoretically more realistic. And it shows how strongly a model's accuracy depends on its "
                 "assumptions.")
        self.matters("For a surface footing, use the harmonic, stress-based average: one soft layer near the surface "
                     "really does rule the settlement. Averaging G arithmetically can make a footing look several "
                     "times stiffer than it is.")
        self.check("Which statement is supported by the 3DFE energies?",
                   options=["Strain patterns stay fixed when G changes", "Stress patterns stay nearly fixed when G "
                            "changes", "Both stay fixed", "Neither stays fixed"], correct=1,
                   explanation=["The stress pattern stays nearly fixed. Equilibrium pins it down, while the strains "
                                "crowd into soft layers."])
        self.recap(["Fig 4.4: ∫u_σ dz barely changes; ∫u_ε dz rises ~30× ⇒ 1a true, 2a false.",
                    "Fig 4.5: w_σ keeps its shape; w_ε bunches at the surface ⇒ 1b true, 2b false.",
                    "Gao's fixed weight over-counts deep stiff soil: wrong trend.",
                    "Equilibrium pins stresses; strains crowd into soft soil.",
                    "Mayne & Poulos win because their assumptions are more valid."],
                   next_up="Now the caisson: does the naive spring idea work?")
