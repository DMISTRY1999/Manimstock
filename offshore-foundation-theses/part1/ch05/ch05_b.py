"""Part I, Chapter 5 (scenes 4-7): the relative skirt stiffness J, Doherty et al.'s Eq. 5.1, worked examples of
J and the J = 1000 rule, and the related virtual-work methods for piles.

Source: guide pp. 87-88 (thesis Section 5.1, Eq. 5.1). Derivations marked "worked here" and the Rayleigh-Ritz
toy example are added in this course."""
from ch05_common import *  # noqa: F401,F403


# =====================================================================================
class S04_RelativeStiffness(C5Base):
    SECTION = "5.1 The relative skirt stiffness J"

    def construct(self):
        self.hook("Steel modulus, soil modulus, wall thickness, diameter. Four numbers. Why does only ONE "
                  "combination of them matter?",
                  ["Last section ended with a question: the skirt is stiff, but stiff compared with what?",
                   "The answer is one number, J, the relative stiffness of the skirt.",
                   "And I want to show you why it has to be exactly that combination, and not some other one."])
        self.section("Section 4", "The relative skirt stiffness J", "thesis Eq. 5.1 · guide p. 88 · "
                     "derivation of the ratios added in this course")
        self.definition("Relative skirt stiffness J",
                        "The skirt's Young's modulus over the soil's reference shear modulus, times the thickness "
                        "ratio, times 2. Dimensionless: E_skirt and G_R must share units.",
                        formula=r"J=2\,\frac{E_{\text{skirt}}}{G_R}\,\frac{d_{\text{skirt}}}{D}",
                        spoken="Definition. The relative stiffness of the skirt, J, is two, times the skirt's Young's "
                               "modulus over the soil's reference shear modulus, times the thickness ratio d skirt "
                               "over D. It has no units, so E skirt and G R must be in the same units.",
                        note="thesis Eq. 5.1 (Doherty et al. 2005) · guide p. 88 · G_R from Eq. 4.27: G at depth D/2")
        self.why("Why the product of E/G_R and d/D? Why not each one separately?",
                 ["For a **thin** ring, the area and the second moments are all **proportional to d**: A ≈ πDd, "
                  "I ≈ (π/8)D³d.",
                  "So every skirt stiffness is **E × d × (a power of D)**: stretching EA, bending EI, shear κG_sA, "
                  "twisting G_sJ_s.",
                  "The skirt therefore enters the problem **only through E·d**. Divide by soil stiffness and size: "
                  "(E/G_R)(d/D). That's J, up to the factor 2."])
        self.board("Worked here: every skirt-to-soil ratio is proportional to J",
                   [(r"\frac{EA}{G_RD^2}=\frac{E\,\pi Dd}{G_RD^2}=\pi\,\frac{E}{G_R}\frac{d}{D}=\frac{\pi}{2}\,J",
                     "Axial stiffness over a soil stiffness with matching units, G R D squared: pi times E over G R "
                     "times d over D, which is pi over two times J."),
                    (r"\frac{EI}{G_RD^4}=\frac{E\,\frac{\pi}{8}D^3d}{G_RD^4}=\frac{\pi}{16}\,J",
                     "Bending over G R D to the fourth: pi over sixteen times J."),
                    (r"\frac{G_sJ_s}{G_RD^4}=\frac{\pi\,J}{16(1+\nu_s)},\qquad G_s=\frac{E}{2(1+\nu_s)}",
                     "Twisting: the same, divided by two times one plus the skirt's Poisson's ratio, because the "
                     "steel's shear modulus is E over two, one plus nu s."),
                    (r"J=75:\quad \frac{EA}{G_RD^2}\approx" + f"{skirt_to_soil(75)['axial']:.0f}" +
                     r",\ \ \frac{EI}{G_RD^4}\approx" + f"{skirt_to_soil(75)['bending']:.1f}" +
                     r",\ \ \frac{G_sJ_s}{G_RD^4}\approx" + f"{skirt_to_soil(75)['torsion']:.1f}",
                     "For the thesis caisson, J is 75. So the axial ratio is about 118, the bending ratio about 15, "
                     "and the twisting ratio about 12. Compare the soil springs, a few G R each: stretching is very "
                     "stiff, bending and twisting much less so.")],
                   kind="derivation")
        self.box_note = self.box("background", "The guide notes the same thing (background, not from the thesis): "
                                 "E_skirt πDd_skirt and E_skirt(π/8)D³d_skirt, divided by G_RD² and G_RD⁴, are both "
                                 "proportional to J, the usual “structure over soil stiffness” ratio of pile design "
                                 "(guide p. 88). The guide does not explain the factor 2; any constant factor would "
                                 "only rescale the J_m of Eq. 5.1.", width_chars=66, size=23)
        self.play(FadeIn(self.box_note), run_time=0.8)
        self.say("The guide makes exactly this point as background: the thin tube's axial and bending stiffnesses, "
                 "divided by soil stiffnesses with matching units, are both proportional to J. It's the usual "
                 "structure over soil stiffness ratio of pile design.")
        self.say("What about the factor two? The guide doesn't explain it. And honestly it doesn't matter much: any "
                 "constant factor just rescales the fitted constant J m that we'll meet in Equation 5.1.")
        self.clear_stage()
        self.board("Worked here: J sets the natural lengths of Section 3",
                   [(r"\lambda L=\Big(\frac{k_h}{4EI}\Big)^{1/4}L\ \propto\ J^{-1/4}",
                     "Bending natural length: lambda L goes like J to the minus one quarter."),
                    (r"\mu L=\sqrt{\frac{k_v}{EA}}\,L\ \propto\ J^{-1/2}",
                     "Stretching: mu L goes like J to the minus one half."),
                    (r"J\uparrow\ \Rightarrow\ \lambda L,\ \mu L\downarrow\ \Rightarrow\ \text{acts more rigid}",
                     "So a larger J means shorter decay numbers: the skirt acts more rigid. A smaller J: more "
                     "flexible. One number, one dial.")],
                   kind="derivation")
        self.why("Stiffer soil, same skirt. Does the skirt become more rigid or more flexible?",
                 ["J = 2(E/G_R)(d/D): G_R is in the **denominator**.",
                  "Stiffer soil ⇒ **smaller J** ⇒ the skirt is **relatively more flexible**.",
                  "Flexibility is always **relative**: the same steel tube is rigid in soft clay and flexible in "
                  "dense sand (guide p. 88)."],
                 kind="BUT WHICH?")
        self.check("Which change makes a caisson skirt behave MORE like a rigid one?",
                   options=["A thinner wall", "Stiffer soil", "A thicker wall", "A larger diameter with the same wall"],
                   correct=2,
                   explanation=["A thicker wall raises d/D and so raises J.",
                                "Thinner walls, stiffer soil, or a bigger D with the same wall all lower J."])
        self.recap(["J = 2(E_skirt/G_R)(d_skirt/D): skirt stiffness relative to soil stiffness, no units.",
                    "Thin ring: every skirt stiffness ∝ E·d, so only this product matters.",
                    "EA/G_RD² = (π/2)J, EI/G_RD⁴ = (π/16)J; for J = 75: about 118 and 15.",
                    "Stiffer soil ⇒ smaller J ⇒ a relatively more flexible skirt."],
                   next_up="Doherty's Equation 5.1: how much stiffness does a flexible caisson keep?")


# =====================================================================================
class S05_Eq51(C5Base):
    SECTION = "5.1 Eq. 5.1: how skirt flexibility changes stiffness"

    def construct(self):
        self.hook("One formula that slides smoothly from a surface footing to a rigid caisson. How does it know "
                  "where to stop?",
                  ["We know the two limits. We know the dial, J.",
                   "Now Doherty and colleagues give us the curve that joins them: Equation 5.1.",
                   "It looks a bit fierce at first. By the end of this section you'll be able to read it like a "
                   "sentence."])
        self.section("Section 5", "Equation 5.1", "thesis Eq. 5.1 (Doherty et al. 2005) · guide p. 88")
        self.board("Eq. 5.1 (Doherty et al. 2005)",
                   [(r"K(J)=\frac{K_0+\left(J/J_m\right)^p\,K_\infty}{1+\left(J/J_m\right)^p}",
                     "Here it is. K of J is K nought plus J over J m to the power p times K infinity, all over one "
                     "plus J over J m to the power p."),
                    (r"K\in\Big\{\tfrac{K_V}{G_RD},\ \tfrac{K_H}{G_RD},\ \tfrac{K_M}{G_RD^3},\ \tfrac{K_Q}{G_RD^3},\ "
                     r"\tfrac{K_C}{G_RD^2}\Big\}", "K can be any of the five normalised global stiffnesses: vertical, "
                     "horizontal, rocking, torsional or coupling."),
                    (r"K_0:\ \text{rigid surface footing},\quad K_\infty:\ \text{rigid caisson (same }D,L)",
                     "K nought is the rigid surface footing and K infinity the rigid caisson of the same diameter and "
                     "skirt length."),
                    (r"J_m,\ p:\ \text{best-fit parameters, separately for each stiffness}",
                     "And J m and p are best-fit parameters, found separately for each stiffness.")],
                   kind="thesis")
        self.board("Worked here: the limits and the halfway point",
                   [(r"J\to0:\quad (J/J_m)^p\to0\ \Rightarrow\ K\to\frac{K_0}{1}=K_0",
                     "Let J go to zero, a floppy skirt. J over J m to the p vanishes, and K tends to K nought, the "
                     "surface footing. Exactly as our thought experiment said."),
                    (r"J\to\infty:\quad \text{divide by }(J/J_m)^p\ \Rightarrow\ K\to K_\infty",
                     "Let J go to infinity. Divide top and bottom by J over J m to the p, and K tends to K infinity, "
                     "the rigid caisson."),
                    (r"J=J_m:\quad K=\frac{K_0+K_\infty}{2}", "And at J equal to J m, that bracket is one, so K is "
                     "exactly halfway between the two limits. That's what J m means: the halfway stiffness.")],
                   kind="derivation")
        self.board("Worked here (guide p. 88): Eq. 5.1 as a weighted average",
                   [(r"w=\frac{(J/J_m)^p}{1+(J/J_m)^p}", "Call w this fraction."),
                    (r"1-w=\frac{1}{1+(J/J_m)^p}", "Then one minus w is the other fraction."),
                    (r"K=(1-w)\,K_0+w\,K_\infty", "So K is one minus w times K nought plus w times K infinity: a "
                     "blend of the two rigid limits, with w between zero and one."),
                    (r"p=1:\quad w(0.1J_m)=" + f"{blend_w(0.1, 1, 1):.2f}" + r",\ \ w(J_m)=0.5,\ \ w(10J_m)="
                     + f"{blend_w(10, 1, 1):.2f}", "With p equal to one: w is 0.09 at a tenth of J m, a half at J m, "
                     "and 0.91 at ten times J m.")],
                   kind="worked")
        self.header("Illustration: the effect of p (made-up K₀ = 1, K∞ = 3, J_m = 100)")
        self.tag("illustration")
        ax = plot_axes(x_range=(0, 4, 1), y_range=(0, 3.5, 1), x_length=8.0, y_length=3.8,
                       xlab=r"J\ (\log\ \text{scale})", ylab="K", log_x=True).move_to([-0.6, -0.3, 0])
        A = ax[0]
        self.play(Create(ax), run_time=0.8)
        ptr = ValueTracker(1.0)
        curve = always_redraw(lambda: A.plot(lambda e: float(K_eq51(10 ** e, 1.0, 3.0, 100.0, ptr.get_value())),
                                             x_range=[0, 4, 0.02], color=GOLD, stroke_width=5))
        lims = VGroup(DashedLine(A.c2p(0, 1), A.c2p(4, 1), color=MUTED),
                      DashedLine(A.c2p(0, 3), A.c2p(4, 3), color=MUTED),
                      T("K₀", size=22, color=MUTED).next_to(A.c2p(4, 1), RIGHT, buff=0.1),
                      T("K∞", size=22, color=MUTED).next_to(A.c2p(4, 3), RIGHT, buff=0.1),
                      Dot(A.c2p(2, 2), color=RED), T("J = J_m: halfway", size=20, color=RED
                                                        ).next_to(A.c2p(2, 2), RIGHT, buff=0.15))
        plab = always_redraw(lambda: T(f"p = {ptr.get_value():.1f}", size=26, color=GOLD).move_to([4.6, 1.8, 0]))
        self.play(FadeIn(lims), Create(curve), FadeIn(plab), run_time=1.5)
        self.say("Here's Equation 5.1 with made-up numbers, just to see its shape: K nought one, K infinity three, J m "
                 "a hundred. J on a log scale. It climbs from the lower limit to the upper one, passing through "
                 "halfway exactly at J m.")
        self.play(ptr.animate.set_value(3.0), run_time=3.0)
        self.say("Now turn up p. The S-curve gets sharper: the change from footing-like to caisson-like happens over "
                 "a narrower range of J.")
        self.play(ptr.animate.set_value(0.5), run_time=3.0)
        self.say("Turn p down, and the transition spreads over many decades of J. Every curve still passes through "
                 "the same halfway point.")
        self.play(ptr.animate.set_value(1.0), run_time=1.5)
        self.clear_stage()
        self.why("Which stiffnesses can lose the most when the skirt is flexible?",
                 ["The most flexibility can remove is **K∞ − K₀** (guide p. 88).",
                  "**K∞ grows with skirt length** (a longer rigid skirt engages more soil); **K₀ doesn't** (no skirt).",
                  "So **longer skirts have more to lose**, and the rocking stiffness K_M, which grows fastest with "
                  "L, can lose the most."])
        self.box_r = self.box("thesis", "**So, according to Eq. 5.1**, the deformation of a caisson depends on two "
                              "main factors: the skirt-to-soil stiffness ratio **E_skirt/G_R** and the normalised "
                              "skirt thickness **d_skirt/D**. Skirt deformation can typically be ignored when "
                              "**J is above 1000**, but this must be checked carefully before it is ignored "
                              "(guide p. 88).", width_chars=64, size=24)
        self.play(FadeIn(self.box_r), run_time=0.8)
        self.say("And that's the practical message. The deformation of a caisson depends on two factors: the skirt to "
                 "soil stiffness ratio and the normalised skirt thickness. Skirt deformation can typically be ignored "
                 "when J is above a thousand. But, and the thesis is firm about this, check carefully before you "
                 "ignore it.")
        self.clear_stage()
        self.check("At J = J_m, what is K(J)?",
                   options=["K₀", "K∞", "(K₀ + K∞)/2", "It depends on p"], correct=2,
                   explanation=["(J/J_m)^p = 1 for any p, so K = (K₀ + K∞)/2.",
                                "p only changes how quickly K moves away from halfway."])
        self.recap(["Eq. 5.1: K(J) = (K₀ + (J/J_m)^p K∞)/(1 + (J/J_m)^p).",
                    "J → 0 gives the surface footing; J → ∞ the rigid caisson; J = J_m halfway.",
                    "It is a weighted average (1 − w)K₀ + wK∞; p sets the sharpness.",
                    "Maximum loss K∞ − K₀ grows with skirt length. Ignore deformation only if J is above about 1000, "
                    "after checking."],
                   next_up="Real numbers: is your skirt above or below 1000?")


# =====================================================================================
class S06_WorkedJ(C5Base):
    SECTION = "5.1 Worked examples: J and the 1000 rule"

    def construct(self):
        self.hook("Same skirt, soft clay or stiff clay. Rigid in one, flexible in the other?",
                  ["Time to get our hands dirty with real numbers.",
                   "We'll compute J for the thesis's own examples, and then use our mini-model to see what each J "
                   "actually costs in stiffness."])
        self.section("Section 6", "Worked examples: J and the 1000 rule", "thesis Section 5.1 · guide p. 88 · "
                     "stiffness ratios from our mini-model")
        self.board("Worked example (the thesis's numbers, guide p. 88)",
                   [(r"E_{\text{skirt}}=210\,000\ \text{MPa},\quad G_R=2\ \text{MPa (soft clay)},\quad "
                     r"d/D=0.002", "A steel skirt, 210 thousand megapascals, in soft clay with G R of two megapascals, "
                     "thickness ratio 0.002."),
                    (r"J=2\times\frac{210\,000}{2}\times0.002=" + f"{J_rel(210000, 2, 0.002):.0f}",
                     "J is two times 105 thousand times 0.002: 420."),
                    (r"420<1000\ \Rightarrow\ \text{ignoring skirt deformation overestimates stiffness}",
                     "Below a thousand. So ignoring skirt deformation would overestimate the global stiffness."),
                    (r"d/D=0.005:\quad J=" + f"{J_rel(210000, 2, 0.005):.0f}" + r">1000\ \Rightarrow\ "
                     r"\text{can be ignored}", "Make the skirt thicker, 0.005, and J is 1050. Above a thousand: its "
                     "deformation can be ignored.")],
                   kind="thesis")
        self.board("Worked here (guide p. 88): the same skirts in stiffer soil",
                   [(r"G_R=20\ \text{MPa}:\quad J=" + f"{J_rel(210000, 20, 0.002):.0f}" + r"\ \text{and}\ "
                     + f"{J_rel(210000, 20, 0.005):.0f}", "Now put the same two skirts in soil ten times stiffer, G R "
                     "of twenty. J drops ten times: 42 and 105."),
                    (r"\text{both far below }1000", "Both far below a thousand. The thick skirt that was rigid in soft "
                     "clay is now clearly flexible."),
                    (r"\text{the thesis caisson: }J=2\times\frac{200\,000}{20}\times0.00375=" +
                     f"{J_rel(200000, 20, 0.00375):.0f}", "And the caisson the thesis analyses in Section 5.2: J is "
                     "75. Very flexible.")],
                   kind="worked")
        self.header("Our calculation: how much stiffness is kept at each J? (L/D = 1, ν = 0.49, uniform soil)")
        self.tag("illustration")
        Js = [42, 75, 105, 420, 1000]
        rows = [["J", "K_V", "K_H", "K_M", "K_Q", "K_C"]]
        for J in Js:
            f, r = global_stiffnesses(0.49, 1.0, J), global_stiffnesses(0.49, 1.0, J, rigid=True)
            rows.append([f"{J}"] + [f"{100 * f[k] / r[k]:.0f} %" for k in ("KV", "KH", "KM", "KQ", "KC")])
        tb = table(rows, [1.4, 1.6, 1.6, 1.6, 1.6, 1.6], size=24).move_to([0, 0.6, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's what our mini-model says: the flexible stiffness as a percentage of the rigid one, for an L "
                 "over D of one in uniform soil. These are our numbers, not the thesis's.")
        self.say("At J of 42, the rocking stiffness K M keeps only about two thirds, and coupling even less. At 75, "
                 "about eighty percent. At 420, around ninety-five percent. And at a thousand, everything keeps "
                 "ninety-seven to a hundred percent.")
        note = para("Vertical stiffness barely changes at any J: stretching a steel tube is very hard (Section 3: "
                    "μL ≈ 0.19). **Bending-related** stiffnesses, K_M and K_C, lose the most.",
                    width_chars=70, size=24, color=GOLD).next_to(tb, DOWN, buff=0.5)
        self.say("Notice the vertical column. It barely moves at any J. That's the prediction from Section 3: "
                 "stretching a steel tube is very hard. The stiffnesses that involve bending, rocking and coupling, "
                 "lose the most.", FadeIn(note))
        self.clear_stage()
        self.why("So why does the thesis say “check carefully” even above 1000?",
                 ["At J = 1000 our L/D = 1 caisson keeps about **98 %** of K_M, but our **L/D = 2** caisson keeps only "
                  "about **90 %**: longer skirts have more to lose.",
                  "Soil stiffness varies, and **G_R** is only one number for the whole profile.",
                  "And the threshold is a **rule of thumb**, not a law of nature."],
                 kind="BUT WHY?")
        self.check("A steel skirt (E = 210,000 MPa) with d/D = 0.004 sits in clay with G_R = 5 MPa. Can its "
                   "deformation be ignored?",
                   options=["Yes, J = 3360", "Yes, J = 1050", "No, J = 336", "No, J = 42"], correct=2,
                   explanation=["J = 2 × (210,000/5) × 0.004 = 336.",
                                "Well below 1000, so assuming a rigid skirt would overestimate the stiffness "
                                "(guide p. 90)."])
        self.recap(["Soft clay, G_R = 2 MPa: J = 420 (d/D = 0.002) and 1050 (d/D = 0.005).",
                    "Ten times stiffer soil: J = 42 and 105, both flexible.",
                    "The thesis caisson: J = 75.",
                    "Our model: at J = 1000 about 97–100 % of the rigid stiffness is kept; K_V barely changes at all."],
                   next_up="How do pile engineers handle flexible piles? Virtual work.")


# =====================================================================================
class S07_PilesVirtualWork(C5Base):
    SECTION = "5.1 Related work on piles: virtual work estimates"

    def construct(self):
        self.hook("Guess the shape, get the stiffness. And the guess is always on the stiff side. Why?",
                  ["Pile engineers have dealt with flexible foundations for decades.",
                   "The thesis mentions two of them: Dobry and colleagues, 1982, and Karatzia and Mylonakis, 2017.",
                   "They use a lovely trick: the principle of virtual work. Let's see how it works, with a toy example "
                   "built from our own skirt numbers."])
        self.section("Section 7", "Related work on piles", "thesis Section 5.1 · guide p. 88 · the toy Rayleigh–Ritz "
                     "example is added in this course")
        self.header("5.1 Related work (guide p. 88)")
        self.tag("thesis")
        rel = bullets(["Related work on piles (**Dobry et al. 1982; Karatzia & Mylonakis 2017**) uses the "
                       "**principle of virtual work** to estimate the **pile-head stiffness** from the pile's bending "
                       "stiffness and the soil stiffness.",
                       "It **does not apply directly to caissons**."], width_chars=64, size=26)
        for i, ln in enumerate(["The thesis notes related work on piles. Dobry and colleagues in 1982, and Karatzia "
                                "and Mylonakis in 2017, use the principle of virtual work to estimate the stiffness "
                                "at the pile head from the pile's bending stiffness and the soil stiffness.",
                                "And it notes that this does not apply directly to caissons. We'll see why in a "
                                "moment."]):
            self.say(ln, FadeIn(rel[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Background: the energy idea (Rayleigh–Ritz)",
                   [(r"\text{guess a shape }\psi(z),\ \ \psi(0)=1\ \text{(unit movement at the head)}",
                     "Here's the general idea, as background. Guess the shape psi of the deflected pile, scaled so the "
                     "head moves by one."),
                    (r"K_{\text{est}}=\int_0^L EI\,(\psi'')^2\,dz+\int_0^L k\,\psi^2\,dz",
                     "Then the stiffness estimate is the bending energy plus the spring energy for that shape. For a "
                     "unit movement, stiffness equals twice the stored energy, and the halves cancel."),
                    (r"K_{\text{est}}\ \ge\ K_{\text{true}}", "The estimate is always at least the true stiffness."),
                    (r"\text{best guess: choose }\psi\ \text{to make }K_{\text{est}}\ \text{as small as possible}",
                     "So the best guess is the one that makes the estimate smallest. That's the Rayleigh–Ritz method.")],
                   kind="background")
        self.why("Why is a guessed shape always too stiff?",
                 ["It's the **theorem of minimum potential energy** again (Chapter 4, Section 9).",
                  "For a prescribed movement, the **true** shape stores the **least** energy of all shapes that fit "
                  "the supports.",
                  "Any other shape is **forced**: like adding a constraint, and constraints only ever stiffen."])
        c_opt = (2 / 3 * 5.06 * 2) / (0.4 * 5.06 * 2 + 8 * 14.73 / 8)
        Kr = 5.06 * 2 * (1 - 2 * c_opt / 3 + c_opt ** 2 / 5) + 14.73 * (2 * c_opt / 4) ** 2 * 2
        self.board("Worked here: a toy beam from our skirt numbers (k = 5.06, EI = 14.7, L = 2, lid held level)",
                   [(r"\psi=1:\quad K_{\text{est}}=kL=5.06\times2=10.1", "Toy example. Lateral springs of 5.06, the "
                     "horizontal skirt spring for L over D of two, bending stiffness 14.7, length two, top held "
                     "level, no base spring. First guess: psi equals one, the rigid shape. Estimate: k L, about 10.1."),
                    (r"\psi=1-c\,(z/L)^2:\quad K_{\text{est}}=kL\Big(1-\tfrac{2c}{3}+\tfrac{c^2}{5}\Big)+EI\,"
                     r"\frac{4c^2}{L^3}", "Better guess: one minus c times z over L squared. It keeps the top level, "
                     "and lets the bottom swing back. The two energies are a quadratic in c."),
                    (r"\frac{dK_{\text{est}}}{dc}=0\ \Rightarrow\ c\approx" + f"{c_opt:.2f}" +
                     r",\quad K_{\text{est}}\approx" + f"{Kr:.1f}", f"Set the derivative to zero: c is about "
                     f"{c_opt:.2f}, and the estimate drops to about {Kr:.1f}."),
                    (r"\text{exact (fine FE mesh)}:\ K\approx8.2", "The exact answer, from a fine finite element mesh, "
                     "is about 8.2. The guesses came down from above, 10.1, then 8.9, towards the truth. Just as the "
                     "theorem promised."),
                    (r"\Rightarrow\ \text{the rigid guess overestimates by about }24\,\%",
                     "And notice: the rigid shape overestimates this toy's stiffness by about a quarter. That's "
                     "exactly the mistake of treating a flexible skirt as rigid.")],
                   kind="illustration")
        self.why("Then why doesn't the pile method carry over to caissons directly?",
                 ["Pile methods were built for **long, slender** piles held mainly by **lateral** springs.",
                  "A caisson is **short and wide**: **base** reactions, slice **rotation** springs and **coupling** "
                  "springs all matter (Chapter 3).",
                  "Its thin skirt also **shears** a lot, and the rigid **lid** constrains the top. "
                  "(Our interpretation; the guide only says it does not apply directly.)"],
                 kind="BUT WHY?")
        self.check("A Rayleigh–Ritz estimate with a guessed shape gives K_est = 9.0. The true stiffness is...",
                   options=["exactly 9.0", "at most 9.0", "at least 9.0", "unknown"], correct=1,
                   explanation=["A guessed shape always overestimates (or equals) the true stiffness.",
                                "So the true stiffness is at most 9.0."])
        self.recap(["Piles: virtual work / energy methods estimate the head stiffness from EI and the soil.",
                    "A guessed shape always gives K_est ≥ K_true (minimum potential energy).",
                    "Toy example: rigid guess 10.1, one-parameter guess 8.9, exact 8.2.",
                    "Caissons are short, wide and have base, rotation and coupling springs: the pile methods don't carry "
                    "over directly."],
                   next_up="So how does the thesis do it? Keep the springs, let the skirt bend.")
