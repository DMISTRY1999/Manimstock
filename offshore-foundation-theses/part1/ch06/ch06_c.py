"""Part I, Chapter 6 (scenes 11-15): what the 3DFE analyses show (global responses, Fig. 6.2; soil reactions,
Figs 6.3-6.5), sliding the curves together with scaling factors (Fig. 6.6, Definition 6.2), the non-linear springs
(Eqs 6.9-6.12) with the guide's worked example, the coupling springs (beta_c = 1000) and the Newton-Raphson solver.

Source: guide pp. 97-99 (thesis Section 6.3). Curves drawn in these scenes come from our mini oxCaisson-NLE in
ch06_common.py, built from the thesis's own formulas; they sketch what the thesis figures show and are labelled
as our calculation. The Maxwell-Betti and Newton-Raphson explanations are background."""
from ch06_common import *  # noqa: F401,F403

NU, X, EREF, KAP = 0.2, 0.5, 0.0005, 0.7   # the case of thesis Figs 6.2-6.6 and 6.11


# =====================================================================================
class S11_GlobalResponse(C6Base):
    SECTION = "6.3 What 3DFE shows: global behaviour (Fig. 6.2)"

    def construct(self):
        self.hook("Two numbers that were always equal. Until the soil softened.",
                  ["Time for the 3D analyses of a whole caisson in non-linear soil.",
                   "Most of it is what you'd expect: everything gets softer.",
                   "But one result breaks a rule we've relied on since Chapter 3. Watch for it."])
        self.section("Section 11", "Global behaviour", "thesis Section 6.3, Fig. 6.2, Table 3.1 · guide p. 97")
        self.header("6.3 · The test (guide p. 97)")
        self.tag("thesis")
        t = bullets(["Displacement boundary conditions of **thesis Table 3.1**: rigid **axial translation, lateral "
                     "translation, rotation** and **torsion** of the reference point, one at a time.",
                     "Case: **L/D = 0.5, ν = 0.2, ε_q,ref = 0.0005, κ = 0.7**.",
                     "Forces divided by **G₀D²**, moments by **G₀D³**; movements up to **S/D = 0.1** and **0.1 rad**."],
                    width_chars=66, size=25)
        for i, ln in enumerate(["Thesis Figure 6.2 shows the global load–displacement curves under the displacement "
                                "boundary conditions of Table 3.1: push the reference point in one mode at a time, "
                                "axial, lateral, rotation, torsion.",
                                "The case: L over D of a half, nu 0.2, epsilon q ref 0.0005, kappa 0.7.",
                                "Forces are divided by G nought D squared and moments by G nought D cubed, and the "
                                "movements go up to a tenth of a diameter and a tenth of a radian."]):
            self.say(ln, FadeIn(t[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.3 · Global responses: a sketch from our mini oxCaisson-NLE")
        self.tag("illustration")
        kv = global_stiffness(NU, X)["KV"]
        A = lin_axes((0, 0.02, 0.005), (0, 0.06, 0.02), x_length=7.0, y_length=3.8, xlab=r"s_z/D",
                     ylab=r"V/G_0D^2").shift(LEFT * 1.0 + DOWN * 0.3)
        ax = A[0]
        lin = ax.plot(lambda s: kv * s, x_range=[0, 0.015, 0.0005], color=MUTED, stroke_width=3)
        nl = ax.plot(lambda s: float(nle_vertical(s, NU, X, EREF, KAP)), x_range=[0, 0.02, 0.0002], color=ACCENT,
                     stroke_width=5)
        lg = VGroup(T("linear (oxCaisson-LE, G = G₀)", size=20, color=MUTED),
                    T("non-linear (our mini oxCaisson-NLE)", size=20, color=ACCENT)
                    ).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.2).shift(UP * 1.2)
        self.play(Create(A), run_time=0.8)
        self.play(Create(lin), FadeIn(lg[0]), run_time=1.0)
        self.say("Let's sketch it with our own little model, built from the thesis's own formulas, so these are our "
                 "numbers, not thesis data. Vertical load against settlement. Grey: the linear model, a straight line.")
        self.play(Create(nl), FadeIn(lg[1]), run_time=1.5)
        self.say("Blue: the non-linear response. It starts on the linear line and bends away. At a settlement of one "
                 f"percent of D, the secant stiffness is down to about {100 * float(nle_vertical(0.01, NU, X, EREF, KAP)) / 0.01 / kv:.0f}"
                 " percent of the linear value.")
        self.clear_stage()
        rows = [["mode", "s/D or θ = 10⁻⁴", "10⁻³", "10⁻²", "10⁻¹"]]
        def frac(f):
            return [f"{100 * f(s):.0f} %" for s in (1e-4, 1e-3, 1e-2, 1e-1)]
        g = global_stiffness(NU, X)
        rows.append(["vertical"] + frac(lambda s: float(nle_vertical(s, NU, X, EREF, KAP)) / s / g["KV"]))
        rows.append(["lateral"] + frac(lambda s: float(nle_lateral(s, NU, X, EREF, KAP)[0]) / s / g["KH"]))
        rows.append(["rotation"] + frac(lambda s: float(nle_rotation(s, NU, X, EREF, KAP)) / s / g["KM"]))
        rows.append(["torsion"] + frac(lambda s: float(nle_torsion(s, NU, X, EREF, KAP)) / s / g["KQ"]))
        self.header("6.3 · Secant stiffness kept, all four modes (our calculation)")
        tb = table(rows, [2.4, 3.0, 1.8, 1.8, 1.8], size=24).move_to(UP * 0.3)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("All four modes, as a percentage of the linear stiffness. By a tenth of a percent of D, every mode "
                 "has lost something like half its stiffness. By a tenth of D, only a few percent remain. As expected, "
                 "the responses are strongly non-linear.")
        self.clear_stage()
        self.header("6.3 · The surprise: the HM coupling (guide p. 97)")
        self.tag("thesis")
        hm = bullets(["Panels **(e)** and **(f)**: the moment caused by a **lateral translation**, and the lateral "
                      "force caused by a **rotation**.",
                      "In elastic soil they are **equal**. As displacement grows, they **drift apart**.",
                      "Why: the same amount of rotation or lateral displacement induces **different amounts of ε_q**, "
                      "so different current shear and bulk moduli."], width_chars=68, size=25)
        for i, ln in enumerate(["And here's the surprise. Panels e and f of the figure are the coupling responses: the "
                                "moment caused by a lateral translation, and the lateral force caused by a rotation.",
                                "In elastic soil these two are equal. As the displacement grows, they drift apart.",
                                "Because the same amount of rotation or of lateral displacement strains the soil by "
                                "different amounts of epsilon q, so each test ends up with different current moduli."]):
            self.say(ln, FadeIn(hm[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("But hold on. Why were they ever equal?",
                 ["**Maxwell–Betti reciprocal theorem** (background): in **any linear elastic body**, the stiffness "
                  "matrix is **symmetric**.",
                  "So **moment per unit lateral displacement = lateral force per unit rotation**. Chapter 3 enforced "
                  "this.",
                  "In non-linear soil the two tests **strain the soil differently**: each runs in a soil with its "
                  "**own pattern of current moduli**,",
                  "so it's like comparing two **different** elastic bodies, and reciprocity **no longer applies** "
                  "(guide p. 97)."],
                 kind="BUT WHY?")
        self.header("6.3 · The two coupling terms, as a fraction of their linear values (our calculation)")
        self.tag("illustration")
        A2 = log_axes((-6, -1), (0, 1.0, 0.25), x_length=8.0, y_length=3.6, xlab=r"S/D\ \text{or}\ \theta",
                      ylab=r"\text{fraction kept}").shift(DOWN * 0.3)
        ax2 = A2[0]
        c1 = ax2.plot(lambda e: float(nle_lateral(10 ** e, NU, X, EREF, KAP)[1]) / 10 ** e / g["KCH"],
                      x_range=[-6, -1, 0.05], color=GOLD, stroke_width=5)
        c2 = ax2.plot(lambda e: float(nle_rotation(10 ** e, NU, X, EREF, KAP, n=80, with_H=True)[1]) / 10 ** e
                      / g["KCM"], x_range=[-6, -1, 0.05], color=GREEN, stroke_width=5)
        lg2 = VGroup(T("M from a lateral push", size=20, color=GOLD), T("H from a rotation", size=20, color=GREEN)
                     ).arrange(DOWN, aligned_edge=LEFT).next_to(ax2, UP, buff=0.05).shift(RIGHT * 2.5)
        self.play(Create(A2), run_time=0.8)
        self.play(Create(c1), Create(c2), FadeIn(lg2), run_time=2.0)
        self.say("In our mini model you can see the same thing. Each coupling term, as a fraction of its own linear "
                 "value, against displacement. They start together and peel apart, because the two tests soften "
                 "different springs by different amounts.")
        self.clear_stage()
        self.check("Why are the two HM-coupling responses equal in linear elastic soil?",
                   options=["Because the caisson is symmetric", "The Maxwell–Betti reciprocal theorem",
                            "Because ν is constant", "They aren't equal"], correct=1,
                   explanation=["Reciprocity makes any linear elastic stiffness matrix symmetric.",
                                "Non-linear soil breaks it, because each test has its own current moduli."])
        self.recap(["Fig. 6.2: L/D = 0.5, ν = 0.2, ε_q,ref = 0.0005, κ = 0.7; all global responses are non-linear.",
                    "Forces over G₀D², moments over G₀D³, up to S/D = 0.1 and 0.1 rad.",
                    "The two HM-coupling responses, equal in elastic soil, drift apart.",
                    "Reason: Maxwell–Betti symmetry needs linear elasticity; each test strains the soil differently."],
                   next_up="Now zoom in: what do the individual skirt and base springs do?")


# =====================================================================================
class S12_SoilReactions(C6Base):
    SECTION = "6.3 Soil reactions (Figs 6.3–6.5)"

    def construct(self):
        self.hook("Divide each spring's stiffness by its linear value. What curve do you get?",
                  ["The thesis now extracts the local soil reactions, slice by slice, from the 3D analyses, just as in "
                   "Chapter 3.",
                   "And then it does one simple thing: divides each spring by its linear elastic value.",
                   "What appears is the key to the whole chapter."])
        self.section("Section 12", "Soil reactions", "thesis Figs 6.3–6.5 · guide p. 97")
        self.header("6.3 · The springs soften too (Fig. 6.3, guide p. 97)")
        self.tag("thesis")
        r = bullets(["Skirt and base reactions are **non-linear**, with **secant stiffness falling** as displacement "
                     "grows (Fig. 6.3, same parameters).",
                     "Skirt reactions are **per metre**, so they carry one power of D less: v_skirt/G₀D against "
                     "v_base/G₀D².",
                     "**Fig. 6.4:** divide each secant stiffness by its **linear elastic counterpart** from the "
                     "Chapter 3 3DFE results.",
                     "The normalised stiffness **falls with displacement just as G/G₀ falls with strain**."],
                    width_chars=68, size=25)
        for i, ln in enumerate(["The skirt and base reactions are non-linear too, with secant stiffness falling as the "
                                "displacement grows.",
                                "A detail on units: skirt reactions are per metre of skirt, so they carry one power of "
                                "D less in their normalisation than the base reactions.",
                                "Then Figure 6.4 divides each secant stiffness by its linear elastic counterpart from "
                                "the Chapter 3 analyses.",
                                "And the normalised stiffness falls with displacement in just the same way as G over G "
                                "nought falls with strain."]):
            self.say(ln, FadeIn(r[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.3 · Sketch of Fig. 6.4: normalised spring stiffness against displacement")
        self.tag("illustration")
        A = log_axes((-6, 0), (0, 1.0, 0.25), x_length=8.6, y_length=3.7, xlab=r"\text{normalised displacement}",
                     ylab=r"\chi/\chi_{LE}").shift(DOWN * 0.3 + LEFT * 0.5)
        ax = A[0]
        cases = [("v", "skirt", ACCENT), ("v", "base", GREEN), ("q", "skirt", PURPLE), ("h", "base", ORANGE)]
        curves = VGroup(*[ax.plot(lambda e, m=m, w=w: float(chi_ratio(beta(m, w, NU, KAP, X), 10 ** e, EREF, KAP)),
                                  x_range=[-6, 0, 0.03], color=c, stroke_width=4) for m, w, c in cases])
        names = VGroup(*[T(f"k_{m} {w}", size=20, color=c) for m, w, c in cases]).arrange(DOWN, aligned_edge=LEFT
                                                                                           ).next_to(ax, RIGHT, buff=0.15)
        self.play(Create(A), run_time=0.8)
        self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.2), FadeIn(names), run_time=2.0)
        self.say("Here's a sketch of what Figure 6.4 shows, drawn from the thesis's final formulas. Four springs: "
                 "vertical skirt and base, torsional skirt, horizontal base. Each starts at one and falls along an "
                 "S-curve, but each at a different displacement.")
        self.say("Do these shapes look familiar? They should. They're the G over G nought curve from Section 4. Just "
                 "shifted sideways.")
        self.clear_stage()
        self.header("6.3 · The exception: coupling springs (Fig. 6.5, guide p. 97)")
        self.tag("thesis")
        ex = bullets(["The **hm-coupling** reactions k_cm^skirt and k_cm^base **do not** degrade like G/G₀.",
                      "The skirt one even **changes sign** before recovering."], width_chars=66, size=26)
        for i, ln in enumerate(["There's one exception. The h m coupling reactions, the skirt and base k c m, do not "
                                "degrade like G over G nought.",
                                "The skirt one even changes sign before recovering."]):
            self.say(ln, FadeIn(ex[i], shift=RIGHT * 0.2))
        self.why("Why would a coupling spring behave so differently?",
                 ["A coupling term is a **cross effect**: a moment from a translation, or a force from a rotation.",
                  "It depends on **how the softening is distributed around the caisson**, front versus back, top "
                  "versus bottom,",
                  "not simply on **how much** the soil has softened. So it needn't follow G/G₀ at all "
                  "(interpretation, guide p. 97)."],
                 kind="BUT WHY?")
        self.check("In Fig. 6.4, each spring's secant stiffness is divided by...",
                   options=["G₀", "its value at the largest displacement", "its linear elastic value from Chapter 3",
                            "the base spring"], correct=2,
                   explanation=["χ/χ_LE: the spring's secant stiffness over the same spring in linear elastic soil "
                                "with G = G₀."])
        self.recap(["Skirt and base reactions are non-linear (Fig. 6.3).",
                    "Normalised by their linear values, they fall just like G/G₀ with strain (Fig. 6.4).",
                    "Each spring's curve sits at a different displacement.",
                    "The hm-coupling springs don't follow G/G₀ (Fig. 6.5); the skirt one changes sign."],
                   next_up="If the curves only differ by a sideways shift... can we shift them back?")


# =====================================================================================
class S13_ScalingFactors(C6Base):
    SECTION = "6.3 Sliding the curves together: β (Fig. 6.6, Definition 6.2)"

    def construct(self):
        self.hook("Multiply by a number. Watch a curve slide.",
                  ["Here's a trick with logarithms that makes this whole chapter work.",
                   "On a log axis, multiplying by a constant is a sideways shift.",
                   "So one number per spring should line every curve up with the soil's own curve."])
        self.section("Section 13", "Displacement scaling factors β", "thesis Fig. 6.6, Definition 6.2 · guide pp. "
                     "97–98")
        self.board("Worked here: multiplying slides a curve on a log axis",
                   [(r"\log(\beta\,x)=\log x+\log\beta",
                     "On a logarithmic axis, the position of beta times x is the position of x, plus log beta."),
                    (r"\text{so } x\mapsto\beta x\ \text{shifts every point by the same }\log\beta",
                     "So multiplying every displacement by beta shifts every point of the curve sideways by the same "
                     "amount, log beta,"),
                    (r"\text{without changing its shape}",
                     "without changing its shape at all.")],
                   kind="derivation")
        self.header("6.3 · Sketch of Fig. 6.6: scale the displacement by β")
        self.tag("illustration")
        A = log_axes((-6, 0), (0, 1.0, 0.25), x_length=8.6, y_length=3.7,
                     xlab=r"\text{normalised displacement}\ \to\ \beta\times\text{displacement}\ (=\varepsilon_{q,eq})",
                     ylab=r"\chi/\chi_{LE},\ G/G_0").shift(DOWN * 0.3 + LEFT * 0.5)
        ax = A[0]
        soil = ax.plot(lambda e: float(deg(10 ** e / EREF, KAP)), x_range=[-6, 0, 0.03], color=INK, stroke_width=7)
        cases = [("v", "skirt", ACCENT), ("v", "base", GREEN), ("q", "skirt", PURPLE), ("h", "base", ORANGE)]
        trk = ValueTracker(0.0)
        def mk(m, w, c):
            b = beta(m, w, NU, KAP, X)
            return always_redraw(lambda: ax.plot(
                lambda e: float(deg(10 ** (e - trk.get_value() * np.log10(b)) * b / EREF, KAP)),
                x_range=[-6, 0, 0.03], color=c, stroke_width=4))
        curves = VGroup(*[mk(*cs) for cs in cases])
        lab = T("soil: G/G₀ against ε_q", size=22, color=INK).next_to(ax, UP, buff=0.05).shift(LEFT * 2)
        self.play(Create(A), run_time=0.8)
        self.play(Create(soil), FadeIn(lab), run_time=1.0)
        self.say("The thick white curve is the soil element: G over G nought against epsilon q.")
        self.play(FadeIn(curves), run_time=1.0)
        self.say("The coloured ones are the springs, against their normalised displacement, as on the last slide.")
        self.play(trk.animate.set_value(1.0), run_time=4.0)
        self.say("Now multiply each spring's displacement by its own factor beta. Each curve slides sideways by log "
                 "beta, and they all land on the soil curve. In the thesis, least-squares regression found the beta "
                 "that minimised the squared differences between each spring curve and G over G nought.")
        self.say("After scaling, the agreement is excellent. So the normalised secant stiffnesses are just scaled "
                 "versions of G over G nought.")
        self.clear_stage()
        self.header("6.3 · Which factors? (guide p. 97)")
        self.tag("thesis")
        fs = bullets(["**β_v, β_q, β_h, β_m** for **s_z, θ_z, s_y (and s_x), θ_x (and θ_y)**.",
                      "**Skirt and base have different factors**: β_v for k_v^skirt differs from β_v for k_v^base.",
                      "Found by **least-squares (LS) regression** on the 3DFE curves."], width_chars=64, size=26)
        for i, ln in enumerate(["The factors: beta v, beta q, beta h and beta m, for vertical, torsional, lateral and "
                                "rotational movement.",
                                "And skirt and base get different factors. The vertical skirt beta is not the vertical "
                                "base beta.",
                                "All found by least-squares regression."]):
            self.say(ln, FadeIn(fs[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.definition("Equivalent deviatoric strain (Definition 6.2)",
                        "The amount of deviatoric strain “equivalent” to a normalised displacement, found by "
                        "multiplying it by the displacement scaling factor β.",
                        formula=r"\varepsilon_{q,eq}=\beta_v\Big|\frac{s_z}{D}\Big|,\ \ \beta_q|\theta_z|,\ \ "
                                r"\beta_h\frac{\sqrt{s_x^2+s_y^2}}{D},\ \ \beta_m\sqrt{\theta_x^2+\theta_y^2}",
                        spoken="Definition 6.2. The equivalent deviatoric strain, epsilon q e q, is the amount of "
                               "deviatoric strain equivalent to a normalised displacement: beta v times the absolute "
                               "settlement over D, beta q times the absolute twist, beta h times the resultant lateral "
                               "movement over D, or beta m times the resultant rotation.",
                        note="thesis Definition 6.2 · guide p. 98")
        self.why("Why the absolute values and the square roots?",
                 ["Translations are divided by **D**; rotations are already **dimensionless**.",
                  "|·| and the **resultants** √(s_x² + s_y²), √(θ_x² + θ_y²) make the softening **independent of the "
                  "direction of movement**,",
                  "as it must be for an **axisymmetric caisson in isotropic soil**: pushing north or east must soften "
                  "the springs equally (guide p. 98)."],
                 kind="BUT WHY?")
        self.header("6.3 · In plain words: what β means (guide p. 98)")
        self.tag("interpretation")
        pw = bullets(["**β = representative strain in the soil per unit normalised displacement** of the spring.",
                      "**Large β:** deformation concentrated in a **small zone** ⇒ the spring softens **early**.",
                      "**Small β:** deformation spread through a **large volume** ⇒ the spring stays stiff **longer**.",
                      "The spring's stiffness **halves** when ε_q,eq = ε_q,ref, i.e. at **s/D = ε_q,ref/β** (or "
                      "θ = ε_q,ref/β)."], width_chars=68, size=25)
        for i, ln in enumerate(["In plain words: beta is the representative strain in the soil, per unit of normalised "
                                "displacement of the spring.",
                                "A large beta means the deformation is concentrated in a small zone of soil, so the "
                                "spring softens early.",
                                "A small beta means it's spread through a large volume, so the spring stays stiff for "
                                "longer.",
                                "And the spring has half its stiffness when the equivalent strain reaches the reference "
                                "strain: at a displacement of epsilon q ref over beta."]):
            self.say(ln, FadeIn(pw[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Spring A has β = 0.8, spring B has β = 0.2, same soil. Which softens at smaller displacements?",
                   options=["A", "B", "both the same", "it depends on κ"], correct=0,
                   explanation=["Half stiffness at s/D = ε_q,ref/β: A at ε_q,ref/0.8, B at ε_q,ref/0.2, four times "
                                "later.",
                                "Large β: the deformation is concentrated, so A softens early."])
        self.recap(["On a log axis, multiplying displacement by β slides a curve by log β, shape unchanged.",
                    "LS regression found β_v, β_q, β_h, β_m, separately for skirt and base (Fig. 6.6).",
                    "Definition 6.2: ε_q,eq = β × normalised displacement (resultants and |·| for any direction).",
                    "Large β softens early; a spring halves its stiffness at s/D = ε_q,ref/β."],
                   next_up="Now we can write the non-linear spring itself, Eqs 6.9 to 6.12.")


# =====================================================================================
class S14_NonlinearSprings(C6Base):
    SECTION = "6.3 Eqs 6.9–6.12: the non-linear springs"

    def construct(self):
        self.hook("No new soil parameters. Not one. How?",
                  ["We've seen that each spring softens like the soil, once displacement becomes an equivalent strain.",
                   "Write that down as an equation and you have every non-linear spring of oxCaisson.",
                   "And the soil parameters it needs? The ones you already measured in the lab."])
        self.section("Section 14", "The non-linear springs", "thesis Eqs 6.9–6.12 · guide pp. 98–99")
        self.board("Eqs 6.9–6.10",
                   [(r"\frac{\chi}{\chi_{LE}}=\frac{1}{1+\left(\varepsilon_{q,eq}/\varepsilon_{q,\text{ref}}\right)"
                     r"^{\kappa}}\qquad(6.9)",
                     "Equation 6.9 answers: how does a spring's secant stiffness fall with its displacement? It's "
                     "Equation 6.8 with a change of variables: G over G nought becomes chi over chi L E, and epsilon q "
                     "becomes epsilon q e q."),
                    (r"\chi:\ \text{secant stiffness of the spring (reaction / displacement)}",
                     "Chi is the secant stiffness of the non-linear spring: reaction over displacement."),
                    (r"\chi_{LE}:\ \text{same spring in linear elastic soil with }G=G_0",
                     "Chi L E is the same spring in linear elastic soil with G equal to G nought."),
                    (r"\varepsilon_{q,\text{ref}},\ \kappa:\ \text{the soil's own parameters (Eq. 6.8): no new ones}",
                     "And epsilon q ref and kappa are the soil's own parameters from Equation 6.8. The springs need no "
                     "new soil parameters."),
                    (r"\chi=\frac{\chi_{LE}}{1+\left(\varepsilon_{q,eq}/\varepsilon_{q,\text{ref}}\right)^{\kappa}}"
                     r"\qquad(6.10)",
                     "Rearranged, that's Equation 6.10: chi equals chi L E over one plus the strain ratio to the kappa. "
                     "Chi L E comes from Equations 3.12 to 3.17 for the skirt and 3.20 to 3.25 for the base. And the "
                     "reaction is chi times the displacement, for example v equals chi s z.")],
                   kind="thesis")
        self.why("But WHY should a whole spring follow one soil curve?",
                 ["Every linear spring of Chapter 3 is a **dimensionless function of L/D and ν, times G** (times a "
                  "power of D).",
                  "If the soil had **one uniform current modulus**, the spring would simply be **χ_LE × G/G₀**.",
                  "Real soil is **soft near the caisson** (high strain) and **stiff far away**.",
                  "**β finds the single representative strain** whose G/G₀ gives the right overall stiffness, and the "
                  "spring **inherits the soil's own degradation law** (guide pp. 98–99)."],
                 kind="BUT WHY?")
        self.board("Eqs 6.11–6.12: for example, the vertical skirt spring",
                   [(r"\hat h_1(a_1,\dots,a_6)=(a_1+a_2\nu)\Big(1-\frac{(a_3+a_4\nu)\,L/D}{(a_5+a_6\nu)\,L/D+1}\Big)",
                     "Recall the approximating function of Chapter 3, h hat one."),
                    (r"k^{\text{skirt}}_{v,LE}=\hat h_1(10.8,\,14.4,\,4.2,\,5.2,\,5,\,5.8)\,G_0\qquad(6.11)",
                     "Equation 6.11: the linear vertical skirt spring is h hat one with the Chapter 3 constants, times "
                     "G nought. It's Equation 3.12 with G equal to G nought: the linear spring is the small-strain "
                     "spring."),
                    (r"k^{\text{skirt}}_{v}=\frac{\hat h_1(10.8,\,14.4,\,4.2,\,5.2,\,5,\,5.8)\,G_0}{1+\left(\beta_v|s_z/D|"
                     r"/\varepsilon_{q,\text{ref}}\right)^{\kappa}}\qquad(6.12)",
                     "And Equation 6.12: the non-linear one divides it by one plus beta v times the absolute "
                     "settlement over D, over epsilon q ref, to the kappa. k v skirt is per metre of skirt: kilonewtons "
                     "per metre per metre, which is kilopascals.")],
                   kind="thesis")
        self.box_k = self.box("thesis", "**The key insight of Eq. 6.10 (guide p. 99):** the non-linear springs come "
                              "**directly from the linear elastic formulas**. Replace the linear G by the "
                              "strain-dependent G of Eq. 6.8, and find the equivalent strain with the factors β.",
                              width_chars=62, size=25)
        self.play(FadeIn(self.box_k), run_time=0.8)
        self.say("That's the key insight. The non-linear springs come directly from the linear elastic formulas. "
                 "Replace the linear G by the strain-dependent G of Equation 6.8, and find the equivalent strain with "
                 "the scaling factors beta. That's it.")
        self.clear_stage()
        kLE = kv_skirt_LE(0.2, 0.5)
        bv = beta("v", "skirt", 0.2, 0.7, 0.5)
        r = float(chi_ratio(bv, 0.001, 0.0005, 0.7))
        bb = beta("v", "base", 0.2, 0.7, 0.5)
        self.board("Worked example (guide p. 99, illustration)",
                   [(r"D=8\ \text{m},\ L=4\ \text{m},\ \nu=0.2,\ G_0=50\ \text{MPa},\ \varepsilon_{q,\text{ref}}=0.0005,"
                     r"\ \kappa=0.7",
                     "Take D eight metres, L four metres, so L over D a half, nu 0.2, G nought fifty megapascals, "
                     "epsilon q ref 0.0005, kappa 0.7."),
                    (r"\hat h_1=13.68\Big(1-\frac{2.62}{4.08}\Big)=" + f"{kLE:.2f}" + r"\ \Rightarrow\ "
                     r"k^{\text{skirt}}_{v,LE}=" + f"{kLE * 50:.0f}" + r"\ \text{MPa}",
                     "h hat one is 13.68 times one minus 2.62 over 4.08: 4.90. So the linear spring is 245 "
                     "megapascals."),
                    (r"\beta_v=" + f"{bv:.3f}" + r"\ \text{(Eq. 6.13)},\quad s_z=8\ \text{mm}\Rightarrow s_z/D=0.001"
                     r"\Rightarrow\varepsilon_{q,eq}=" + f"{bv * 0.001:.6f}",
                     "Equation 6.13, coming up, gives beta v of 0.411 for the skirt. A settlement of eight millimetres "
                     "is s z over D of 0.001, so the equivalent strain is 0.000411."),
                    (r"(0.822)^{0.7}=" + f"{0.822 ** 0.7:.3f}" + r",\quad \frac{\chi}{\chi_{LE}}=\frac{1}{1.871}=" +
                     f"{r:.3f}",
                     "Divided by the reference strain, 0.822; to the 0.7, 0.871; so chi over chi L E is one over 1.871: "
                     "0.534."),
                    (r"k^{\text{skirt}}_v\approx" + f"{kLE * 50 * r:.0f}" + r"\ \text{MPa},\quad v=131\,000\times0.008"
                     r"\approx1050\ \text{kN/m}\ \ (\text{linear: }1960)",
                     "So the spring is about 131 megapascals, and each metre of skirt carries about 1050 kilonewtons "
                     "per metre, instead of the linear 1960."),
                    (r"\text{base: }\beta_v=" + f"{bb:.3f}" + r"\ \Rightarrow\ \text{keeps }" +
                     f"{100 * float(chi_ratio(bb, 0.001, 0.0005, 0.7)):.0f}" + r"\,\%",
                     "And the base spring, with beta v of 0.248, keeps sixty-two percent of its stiffness at the same "
                     "settlement.")],
                   kind="worked")
        self.board("Worked in the guide (p. 99): where does the spring curve end up?",
                   [(r"v=\frac{\chi_{LE}\,s_z}{1+\left(\beta_v|s_z/D|/\varepsilon_{q,\text{ref}}\right)^{\kappa}}",
                     "Write out the force–displacement curve of one spring."),
                    (r"\kappa=1:\ \ v\to\frac{\chi_{LE}\,D\,\varepsilon_{q,\text{ref}}}{\beta_v}\ \text{(levels off)}",
                     "With kappa one, it levels off at chi L E D epsilon q ref over beta v."),
                    (r"\kappa<1:\ \ v\sim s_z^{\,1-\kappa}\ \text{(keeps rising)}",
                     "With kappa below one, it keeps rising, like s z to the one minus kappa."),
                    (r"\text{neither limit is the soil's strength}",
                     "And here's the catch: neither limit has anything to do with the soil's strength. Remember that "
                     "for the limitations at the end.")],
                   kind="derivation")
        self.check("With β_v = 0.411, ε_q,ref = 0.0005 and κ = 0.7, what fraction of its linear stiffness does the "
                   "vertical skirt spring keep at s_z/D = 0.002?",
                   options=["0.53", "0.41", "0.25", "0.82"], correct=1,
                   explanation=["ε_q,eq = 0.000822, ratio 1.644, 1.644^0.7 = 1.416, so χ/χ_LE = 1/2.416 = 0.41 "
                                "(guide p. 104)."])
        self.recap(["Eq. 6.9: χ/χ_LE = 1/(1 + (ε_q,eq/ε_q,ref)^κ), the soil law with new variables.",
                    "Eq. 6.10: χ = χ_LE/(1 + ...), with χ_LE from Chapter 3 (G = G₀). No new soil parameters.",
                    "β picks the one representative strain; the spring inherits the soil's degradation.",
                    "Example: 8 mm on an 8 m caisson leaves 53 % of the skirt spring, 62 % of the base spring."],
                   next_up="Two loose ends: the awkward coupling springs, and how the model is actually solved.")


# =====================================================================================
class S15_CouplingAndSolver(C6Base):
    SECTION = "6.3 Coupling springs and the solver"

    def construct(self):
        self.hook("β = 1000. Is that a typo?",
                  ["The coupling springs refused to follow G over G nought.",
                   "So the thesis did something blunt, and rather clever.",
                   "And then we need to actually solve the model, now that the springs depend on the answer."])
        self.section("Section 15", "Coupling springs and the Newton–Raphson solver", "guide p. 99 · thesis Section "
                     "6.3 · Algorithm 1 (Chapter 2)")
        self.header("6.3 · What to do with the coupling springs (guide p. 99)")
        self.tag("thesis")
        c = bullets(["For simplicity, the hm-coupling springs (k_c^skirt and k_c^base, Eqs 3.28–3.29) are made to "
                     "**degrade very fast**, so they contribute little at larger displacements.",
                     "Their scaling factor is set to **β_c = 1000**.",
                     "The validation shows this gives **reasonably accurate** global predictions."],
                    width_chars=66, size=26)
        for i, ln in enumerate(["For simplicity, the h m coupling springs are made to degrade very fast, so that they "
                                "contribute little at larger displacements.",
                                "Their scaling factor is set to a thousand.",
                                "And the validation shows that this gives reasonably accurate global predictions."]):
            self.say(ln, FadeIn(c[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.3 · For scale: β_c = 1000 (worked in the guide, p. 99)")
        self.tag("derivation")
        A = log_axes((-8, -2), (0, 1.0, 0.25), x_length=8.0, y_length=3.6, xlab=r"\text{normalised displacement}",
                     ylab=r"\chi/\chi_{LE}").shift(DOWN * 0.3)
        ax = A[0]
        cc = ax.plot(lambda e: float(chi_ratio(BETA_C, 10 ** e, EREF, KAP)), x_range=[-8, -2, 0.03], color=RED,
                     stroke_width=5)
        cv = ax.plot(lambda e: float(chi_ratio(beta("v", "skirt", NU, KAP, X), 10 ** e, EREF, KAP)),
                     x_range=[-8, -2, 0.03], color=ACCENT, stroke_width=4)
        marks = VGroup(*[VGroup(Dot(ax.c2p(np.log10(d), float(chi_ratio(BETA_C, d, EREF, KAP))), color=GOLD),
                                T(t, size=20, color=GOLD).next_to(ax.c2p(np.log10(d),
                                                                         float(chi_ratio(BETA_C, d, EREF, KAP))),
                                                                  UR, buff=0.1))
                         for d, t in ((5e-7, "half at 5 × 10⁻⁷"), (1e-4, "2.4 % at 10⁻⁴"), (1e-3, "0.5 % at 10⁻³"))])
        lg = VGroup(T("coupling spring, β_c = 1000", size=20, color=RED),
                    T("vertical skirt spring, β_v = 0.411", size=20, color=ACCENT)
                    ).arrange(DOWN, aligned_edge=LEFT).next_to(ax, UP, buff=0.05).shift(RIGHT * 2)
        self.play(Create(A), Create(cv), Create(cc), FadeIn(lg), run_time=2.0)
        self.play(FadeIn(marks), run_time=1.0)
        self.say("For scale, with epsilon q ref of 0.0005 and kappa 0.7: a coupling spring halves its stiffness at a "
                 "normalised displacement of only five times ten to the minus seven. It keeps 2.4 percent at ten to the "
                 "minus four, and half a percent at ten to the minus three. Compare the blue vertical skirt spring: "
                 "still nearly at full strength there.")
        self.clear_stage()
        self.why("Isn't throwing a spring away a bit... cheeky?",
                 ["The coupling springs' secant stiffness **doesn't follow G/G₀** (k_cm^skirt even changes sign), so "
                  "**no single β fits**.",
                  "Making them degrade **almost at once** removes their contribution at larger displacements, where "
                  "they're **small anyway** next to the main springs.",
                  "The test is the **global** response, and the validation shows it **stays reasonably accurate**. "
                  "The price shows in the H-coupling response (Section 18)."],
                 kind="BUT IS THAT OK?")
        self.header("6.3 · Solving it: Newton–Raphson (thesis Algorithm 1, Chapter 2)")
        self.tag("background")
        kv = global_stiffness(NU, X)["KV"]
        A2 = lin_axes((0, 0.004, 0.001), (0, 0.006, 0.002), x_length=7.2, y_length=4.0, xlab=r"s_z/D",
                      ylab=r"V/G_0D^2").shift(LEFT * 1.4 + DOWN * 0.3)
        ax2 = A2[0]
        curve = ax2.plot(lambda s: float(nle_vertical(s, NU, X, EREF, KAP)), x_range=[0, 0.004, 0.00004],
                         color=ACCENT, stroke_width=5)
        Vt = 0.004
        target = DashedLine(ax2.c2p(0, Vt), ax2.c2p(0.004, Vt), color=GOLD)
        tl = T("applied load V", size=20, color=GOLD).next_to(ax2.c2p(0.004, Vt), UP, buff=0.05).shift(LEFT * 0.6)
        self.play(Create(A2), Create(curve), Create(target), FadeIn(tl), run_time=1.5)
        self.say("Because the springs now depend on the displacements, the model can't be solved in one step. The "
                 "thesis applies the load in increments and solves equilibrium iteratively with the Newton–Raphson "
                 "method of Chapter 2, Algorithm 1. Here's the idea, on our vertical curve.")
        def tangent(s, h=1e-7):
            return (float(nle_vertical(s + h, NU, X, EREF, KAP)) - float(nle_vertical(max(s - h, 0), NU, X, EREF, KAP))) \
                / (2 * h if s > h else h)
        s = Vt / kv
        info = VGroup()
        self.play(FadeIn(Dot(ax2.c2p(s, float(nle_vertical(s, NU, X, EREF, KAP))), color=RED)), run_time=0.5)
        self.say("Guess: use the linear stiffness. That gives this settlement, but at that settlement the soft springs "
                 "only carry this much load. Out of balance.")
        for k in range(3):
            v = float(nle_vertical(s, NU, X, EREF, KAP))
            kt = tangent(s)
            s_new = s + (Vt - v) / kt
            seg = Line(ax2.c2p(s, v), ax2.c2p(s_new, Vt), color=GREEN, stroke_width=3)
            drop = DashedLine(ax2.c2p(s_new, Vt), ax2.c2p(s_new, float(nle_vertical(s_new, NU, X, EREF, KAP))),
                              color=MUTED)
            d = Dot(ax2.c2p(s_new, float(nle_vertical(s_new, NU, X, EREF, KAP))), color=RED)
            self.play(Create(seg), run_time=0.8)
            self.play(Create(drop), FadeIn(d), run_time=0.6)
            line = T(f"iteration {k + 1}: out of balance {100 * abs(Vt - float(nle_vertical(s_new, NU, X, EREF, KAP))) / Vt:.2g} %",
                     size=20, color=GREEN)
            info.add(line)
            s = s_new
        info.arrange(DOWN, aligned_edge=LEFT).next_to(ax2, RIGHT, buff=0.3)
        self.play(FadeIn(info), run_time=0.8)
        self.say("Each iteration follows the tangent of the curve up to the applied load, then reads off the true "
                 "spring force there. The error shrinks very fast: a few iterations and it's balanced to well under "
                 "a thousandth.")
        self.clear_stage()
        self.check("Why can't oxCaisson-NLE be solved in a single linear step like oxCaisson-LE?",
                   options=["The caisson is flexible", "The springs depend on the displacements",
                            "There are too many springs", "The soil is weightless"], correct=1,
                   explanation=["χ depends on ε_q,eq, which depends on the displacement you're solving for.",
                                "So the load is applied in increments and equilibrium is found by Newton–Raphson."])
        self.recap(["Coupling springs don't follow G/G₀, so they get β_c = 1000 and vanish almost at once.",
                    "With ε_q,ref = 0.0005, κ = 0.7: half at 5 × 10⁻⁷, 2.4 % at 10⁻⁴, 0.5 % at 10⁻³.",
                    "Global predictions stay reasonably accurate (validation).",
                    "The springs depend on displacement, so the load is applied in increments and solved by "
                    "Newton–Raphson (Algorithm 1)."],
                   next_up="Where do the β values come from? 180 analyses and two formulas.")
