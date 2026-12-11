"""Part I, Chapter 5 (scenes 12-16): the results of Section 5.3 (Tables 5.1-5.2, Fig. 5.1) next to our
mini-model, stiffness against J, the K_C error in non-uniform soil, what it means (Section 5.4: why springs from
true soil stresses transfer and back-calculated ones might not), and the chapter summary.

Source: guide pp. 89-90 (thesis Sections 5.3-5.4 and the chapter summary)."""
from ch05_common import *  # noqa: F401,F403

NAMES = {"KV": "K_V", "KH": "K_H", "KM": "K_M", "KQ": "K_Q", "KC": "K_C"}


# =====================================================================================
class S12_Table51(C5Base):
    SECTION = "5.3 Table 5.1: Doherty's clay example"

    def construct(self):
        self.hook("Same springs, bending skirt, and a published answer to beat. Within two percent, or not?",
                  ["The moment of truth.",
                   "Doherty and colleagues' homogeneous undrained clay example: L over D of one, nu of 0.49, uniform "
                   "soil.",
                   "Thesis Table 5.1 puts their flexible-caisson stiffnesses next to oxCaisson-LE with the deformable "
                   "skirt. And we'll add a third column: our own mini-model."])
        self.section("Section 12", "Table 5.1: Doherty's clay example", "thesis Section 5.3, Table 5.1 · guide p. 89")
        self.header("5.3 Thesis Table 5.1: flexible caisson, L/D = 1, ν = 0.49, α = 0")
        self.tag("thesis")
        rows = [["Stiffness", "Doherty et al. (2005)", "oxCaisson-LE", "Deviation (%)"]] + [
            [n, f"{a:g}", f"{b:g}", f"{c:g}"] for n, a, b, c in TABLE_51]
        tb = table(rows, [2.8, 3.6, 2.8, 2.6], size=24).move_to([0, 0.9, 0])
        self.play(FadeIn(tb), run_time=1.2)
        self.say("Here's thesis Table 5.1. Vertical: Doherty 6.39, oxCaisson 6.29. One and a half percent apart.")
        self.say("Horizontal: 6.34 against 6.45, 1.8 percent. Rocking: 5.26 against 5.25. Torsion: 3.58 against 3.63. "
                 "Coupling: minus 3.19 against minus 3.18.")
        big = T("largest deviation: 1.8 %", size=34, color=GREEN, weight=BOLD).next_to(tb, DOWN, buff=0.5)
        self.play(FadeIn(big, scale=1.2))
        self.say("The largest deviation is 1.8 percent. Excellent agreement, with springs that were never calibrated "
                 "on a flexible caisson.")
        self.clear_stage()
        f, r = global_stiffnesses(0.49, 1.0, 75), global_stiffnesses(0.49, 1.0, 75, rigid=True)
        keys = ("KV", "KH", "KM", "KQ", "KC")
        self.header("Our calculation next to the thesis (L/D = 1, ν = 0.49, α = 0, J = 75)")
        self.tag("illustration")
        rows = [["Stiffness", "Doherty", "oxCaisson-LE (thesis)", "our mini-model", "our rigid", "loss"]]
        for (n, a, b, _), k in zip(TABLE_51, keys):
            rows.append([n, f"{a:g}", f"{b:g}", f"{f[k]:.2f}", f"{r[k]:.2f}", f"{100 * (1 - f[k] / r[k]):.0f} %"])
        tb = table(rows, [2.3, 1.6, 3.2, 2.5, 1.8, 1.3], size=22).move_to([0, 0.9, 0])
        self.play(FadeIn(tb), run_time=1.2)
        self.say("Now our own mini-model, built from the thesis's description and Chapter 3's springs. Six point two "
                 "nine, six point five, five point two nine, three point six four, minus three point two. Within "
                 "about one percent of the thesis's oxCaisson-LE in every case. That's a lovely confirmation that we "
                 "understood the method.")
        self.say("And because our model can also switch the skirt to rigid, we can see what flexibility cost. The "
                 "last column: the loss compared with the rigid caisson.")
        self.clear_stage()
        self.why("Why does K_V lose only 3 %, but K_M 21 % and K_C 27 %?",
                 ["**Stretching** a steel tube is very hard: EA/G_RD² ≈ 118 against a few G_R of soil, so the whole "
                  "skirt settles together.",
                  "**Bending** is far easier (EI/G_RD⁴ ≈ 15), and rocking resistance relies on the **deep** soil's "
                  "lever arm, which a bending skirt barely moves (Section 11).",
                  "Coupling links sliding and rocking, so it is hit hardest of all."])
        self.box_n = self.box("illustration", "**A word of care.** Doherty et al. found **29 %** less rotational "
                              "stiffness than a rigid caisson of the same size (guide p. 87); our model gives "
                              "**21 %** against **its own** rigid caisson. Doherty's rigid-caisson value isn't given "
                              "in the guide, so the two percentages use different references: don't read much into "
                              "the gap.", width_chars=64, size=23)
        self.play(FadeIn(self.box_n), run_time=0.8)
        self.say("A word of care. Doherty found twenty-nine percent less rotational stiffness than a rigid caisson. "
                 "Our model gives twenty-one percent, but against its own rigid caisson. The guide doesn't give "
                 "Doherty's rigid value, so the two percentages use different yardsticks. Let's not read much into "
                 "the gap.")
        self.clear_stage()
        self.check("In Table 5.1, which global stiffness shows the largest deviation from Doherty et al.?",
                   options=["K_V (1.55 %)", "K_H (1.8 %)", "K_M (0.31 %)", "K_C (0.26 %)"], correct=1,
                   explanation=["K_H, at 1.8 %.", "And even that is tiny: the agreement is excellent."])
        self.recap(["Table 5.1: oxCaisson-LE with a deformable skirt within 1.8 % of Doherty et al. (2005).",
                    "Our mini-model reproduces the thesis's numbers within about 1 %.",
                    "Against the rigid caisson: K_V −3 %, K_Q −11 %, K_H −14 %, K_M −21 %, K_C −27 % (our model).",
                    "Stretching is hard, bending is easy: rocking and coupling lose most."],
                   next_up="How does the stiffness change as J grows?")


# =====================================================================================
class S13_StiffnessVsJ(C5Base):
    SECTION = "Our calculation: stiffness against J"

    def construct(self):
        self.hook("Where exactly does a skirt stop being flexible? Let's turn the J dial ourselves.",
                  ["The thesis analyses one J, 75. With our mini-model we can turn the dial: make the steel stiffer and "
                   "stiffer, and watch each stiffness climb towards the rigid value.",
                   "This is our exploration, not a thesis figure. But it shows Equation 5.1's S-curve and the "
                   "thousand rule with our own eyes."])
        self.section("Section 13", "Stiffness against J", "our calculation with the mini-model · illustration, not a "
                     "thesis figure")
        for LD in (1.0, 2.0):
            self.header(f"Our calculation: K(J)/K_rigid, L/D = {LD:g}, ν = 0.49, uniform soil")
            self.tag("illustration")
            ax = plot_axes(x_range=(1, 4, 1), y_range=(0, 1.0, 0.25), x_length=8.0, y_length=4.0,
                           xlab=r"J", ylab=r"K/K_{\text{rigid}}", log_x=True).move_to([-1.0, -0.3, 0])
            A = ax[0]
            self.play(Create(ax), run_time=0.8)
            band = Rectangle(width=A.c2p(4, 0)[0] - A.c2p(3, 0)[0], height=A.c2p(0, 1)[1] - A.c2p(0, 0)[1],
                             fill_color=GREEN, fill_opacity=0.12, stroke_width=0
                             ).move_to([(A.c2p(3, 0)[0] + A.c2p(4, 0)[0]) / 2, (A.c2p(0, 0)[1] + A.c2p(0, 1)[1]) / 2, 0])
            j75 = DashedLine(A.c2p(np.log10(75), 0), A.c2p(np.log10(75), 1), color=RED)
            j75l = T("J = 75", size=20, color=RED).next_to(A.c2p(np.log10(75), 1), UP, buff=0.1)
            bl = T("J above 1000", size=20, color=GREEN).next_to(A.c2p(3.5, 0.1), UP, buff=0.05)
            self.play(FadeIn(band), FadeIn(bl), Create(j75), FadeIn(j75l))
            es = np.linspace(1, 4, 31)
            cols = {"KV": GREEN, "KQ": PURPLE, "KH": ACCENT, "KM": GOLD, "KC": ORANGE}
            ratios = {k: [] for k in cols}
            for e in es:
                f, r = global_stiffnesses(0.49, LD, 10 ** e), global_stiffnesses(0.49, LD, 10 ** e, rigid=True)
                for k in cols:
                    ratios[k].append(f[k] / r[k])
            leg = VGroup()
            for i, (k, c) in enumerate(cols.items()):
                pts = [A.c2p(e, float(v)) for e, v in zip(es, ratios[k])]
                cv = VMobject(stroke_color=c, stroke_width=4).set_points_smoothly(pts)
                at1000 = ratios[k][20]
                lg = T(f"{NAMES[k]}: {100 * at1000:.0f} % at J = 1000", size=19, color=c
                       ).move_to([4.9, 1.7 - 0.5 * i, 0])
                leg.add(lg)
                self.play(Create(cv), FadeIn(lg), run_time=0.9)
            if LD == 1.0:
                self.say("Here's L over D of one. Each curve is one stiffness divided by its rigid value, against J on "
                         "a log scale. The red line is the thesis's J of 75; the green band is J above a thousand.")
                self.say("Every curve climbs smoothly towards one: Equation 5.1's S-shape, seen from the rigid end. "
                         "Vertical, in green, is almost one already at J of ten. Coupling and rocking take the "
                         "longest.")
                self.say("And in the green band, every stiffness is within about two and a half percent of rigid. So "
                         "for this squat caisson, the thousand rule works nicely.")
            else:
                self.say("Now L over D of two. Everything shifts to the right: a longer skirt needs a stiffer tube to "
                         "act rigid.")
                self.say("Look at J of a thousand. Rocking and coupling still lose about ten percent! That's exactly why "
                         "the thesis says to check carefully before ignoring skirt deformation. A long skirt has more "
                         "to lose.")
            self.clear_stage()
        self.box_l = self.box("illustration", "**Limits of our sketch.** Our 1D mini-model has **no separate soil "
                              "plug**: the base springs hang on the skirt tip. As J → 0 it therefore does **not** tend "
                              "to the surface footing K₀ of Eq. 5.1, so we only plot J from 10 upwards. In the real "
                              "3D problem (Doherty et al. 2005) the lid would still bear on the soil and K → K₀.",
                              width_chars=64, size=23)
        self.play(FadeIn(self.box_l), run_time=0.8)
        self.say("One honest limitation of our sketch. Our mini-model has no separate soil plug: the base springs hang "
                 "on the skirt tip. So if J went all the way to zero, it would not tend to the surface footing of "
                 "Equation 5.1. That's why we only plotted J from ten upwards. The real 3D caisson, with its lid "
                 "bearing on the soil, does tend to K nought.")
        self.clear_stage()
        self.check("Our L/D = 2 caisson at J = 1000 keeps about what fraction of its rigid rocking stiffness K_M?",
                   options=["about 50 %", "about 75 %", "about 90 %", "about 100 %"], correct=2,
                   explanation=["About 90 % (our calculation).",
                                "Longer skirts have more to lose: the 1000 rule needs checking for them."])
        self.recap(["Each stiffness climbs smoothly to its rigid value as J grows: Eq. 5.1's S-curve.",
                    "L/D = 1: within about 2.5 % of rigid when J is above 1000.",
                    "L/D = 2: rocking and coupling still lose about 10 % at J = 1000.",
                    "Our sketch has no soil plug, so it isn't valid as J → 0."],
                   next_up="All 32 cases: where the method struggles.")


# =====================================================================================
class S14_AllProfiles(C5Base):
    SECTION = "5.3 All cases: Table 5.2 and the K_C error"

    def construct(self):
        self.hook("Four stiffnesses behave beautifully. One jumps from 7 % error to 24 %. Who's the culprit?",
                  ["Now all thirty-two cases, including the soils that stiffen with depth.",
                   "Most of it is good news. But one stiffness misbehaves, and the thesis does a nice bit of detective "
                   "work to find out why."])
        self.section("Section 14", "All cases: Table 5.2", "thesis Section 5.3, Fig. 5.1, Table 5.2 · guide p. 89")
        self.header("5.3 Thesis Table 5.2: errors relative to Doherty et al. (2005)")
        self.tag("thesis")
        rows = [["Stiffness", "Uniform: avg diff (%)", "Uniform: RMSPE (%)", "All profiles: avg diff (%)",
                 "All: RMSPE (%)"]] + [[n, f"{a:g}", f"{b:g}", f"{c:g}", f"{d:g}"]
                                       for n, a, b, c, d in TABLE_52]
        tb = table(rows, [2.0, 3.0, 2.8, 3.4, 2.4], size=22).move_to([0, 0.9, 0])
        self.play(FadeIn(tb), run_time=1.2)
        self.say("Thesis Table 5.2. Two kinds of error, for uniform soil and for all profiles. Average difference "
                 "shows bias: does the model lean high or low? RMSPE, the root mean square percentage error from "
                 "Chapter 3, shows the typical size of the error.")
        self.say("In uniform soil, the RMSPE runs from 1.6 percent for torsion to 7.1 percent for coupling. Very "
                 "good, especially torsion.")
        self.say("Over all profiles, vertical, torsional, horizontal and rocking stay under about eight percent. But "
                 "coupling jumps: average 17.6 percent, RMSPE 24.2.")
        hl = T("K_C: 1.71 % and 7.09 % in uniform soil → 17.58 % and 24.20 % over all profiles", size=24,
               color=RED).next_to(tb, DOWN, buff=0.45)
        self.play(FadeIn(hl))
        self.wait(1.5)
        self.clear_stage()
        self.header("5.3 The detective work (guide p. 89)")
        self.tag("thesis")
        sus = VGroup(T("Suspect 1: the flexible-skirt model", size=26, color=INK),
                     T("Suspect 2: the modulus weighting of Chapter 4", size=26, color=INK)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 1.6, 0])
        self.play(FadeIn(sus, lag_ratio=0.4))
        self.say("Two suspects. The new flexible-skirt model, or the modulus weighting method from Chapter 4, which "
                 "turns a depth-varying soil into springs.")
        ev = bullets(["Clue 1: K_C is **excellent in uniform soil** (RMSPE 7.09 %), where **no weighting** is used.",
                      "Clue 2: the error appears only **when G varies with depth**, exactly when the weighting is "
                      "switched on.",
                      "Clue 3: the weighting **already overestimates K_C** for **rigid** caissons in non-uniform soil "
                      "(thesis Fig. 4.18e)."], width_chars=66, size=24).move_to([0, -0.6, 0])
        for i, ln in enumerate(["Clue one. Coupling is excellent in uniform soil, where the weighting method isn't "
                                "used at all. If the skirt model were wrong, it would be wrong there too.",
                                "Clue two. The error only appears when G varies with depth: exactly when the weighting "
                                "is switched on.",
                                "Clue three. Back in Chapter 4, the weighting method already overestimated coupling "
                                "for rigid caissons in non-uniform soil. Thesis Figure 4.18 e."]):
            self.say(ln, FadeIn(ev[i], shift=RIGHT * 0.2))
        verdict = T("Verdict: most likely the modulus weighting, not the skirt model", size=28, color=GOLD,
                    weight=BOLD).move_to([0, -2.6, 0])
        self.play(FadeIn(verdict, scale=1.1))
        self.say("Verdict: the coupling error most likely comes from the weighting, not from the skirt model. Note the "
                 "words most likely. It's a strong inference from the evidence, not a proof.")
        self.clear_stage()
        self.why("Why is coupling the stiffness that suffers most?",
                 ["K_C mixes sliding and rocking: it's a **difference** of contributions (Chapter 3: K_C = ∫(k_ch − z "
                  "k_h)dz + …).",
                  "Differences of similar numbers **amplify** small errors in either part.",
                  "So a modest error in how the weighting places stiffness along the depth shows up **most** in K_C. "
                  "(Our interpretation.)"],
                 kind="BUT WHY?")
        self.check("Why is the large K_C error in non-uniform soil NOT blamed on the flexible-skirt model?",
                   options=["Because K_C doesn't matter in design",
                            "Because K_C is excellent in uniform soil, and the weighting already overestimates K_C for "
                            "rigid caissons in non-uniform soil",
                            "Because Doherty et al. made a mistake",
                            "Because the skirt is rigid in non-uniform soil"], correct=1,
                   explanation=["Excellent in uniform soil (no weighting), and the weighting is known to overestimate "
                                "K_C even for rigid caissons (thesis Fig. 4.18e; guide p. 90)."])
        self.recap(["Uniform soil: RMSPE 1.64–7.09 %; very good, especially K_Q.",
                    "All profiles: reasonable, except K_C (avg 17.58 %, RMSPE 24.20 %).",
                    "K_C is excellent where no weighting is used; the weighting already overestimates K_C for rigid "
                    "caissons.",
                    "So the error most likely comes from the weighting, not the skirt model."],
                   next_up="The big lesson: why does it work at all?")


# =====================================================================================
class S15_WhyItWorks(C5Base):
    SECTION = "5.4 What it means: springs from true soil stresses"

    def construct(self):
        self.hook("Two sets of springs. Identical rigid-caisson stiffness. Different flexible-caisson stiffness. How "
                  "is that even possible?",
                  ["Back in Chapter 3 the thesis insisted on measuring the springs from the true local soil stresses, "
                   "rather than back-calculating them from the global stiffness. It was a lot of extra work.",
                   "Here's the pay-off. And we can show it with numbers."])
        self.section("Section 15", "What it means", "thesis Section 5.4 · guide p. 90 · the demonstration is our "
                     "calculation")
        self.header("5.4 Why it works (guide p. 90)")
        self.tag("thesis")
        pts = bullets(["It works because the springs were calibrated from the **true local soil stresses**.",
                       "**Back-calculated** springs could put the soil resistance in the **wrong places** along the "
                       "skirt.",
                       "Then the skirt's **bending**, and so the stiffness, would be wrong."],
                      width_chars=64, size=26)
        for i, ln in enumerate(["It works because the springs were calibrated from the true local soil stresses.",
                                "Springs back-calculated from global stiffness could put the soil resistance in the "
                                "wrong places along the skirt.",
                                "And then the skirt's bending, and so its stiffness, would be wrong."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Worked here (guide p. 90): why a rigid caisson can't tell the difference",
                   [(r"K_H=\int_0^Lk_h\,dz+k_h^{b},\quad K_M=\int_0^L\big(z^2k_h+k_m-z(k_{ch}+k_{cm})\big)dz+\ldots",
                     "For a rigid caisson, only integrals of the springs matter: Equations 3.4 to 3.9. The total, the "
                     "first moment, the second moment."),
                    (r"\text{many different distributions}\ \to\ \text{the same integrals}",
                     "Lots of different spring distributions share the same integrals. A rigid caisson can't tell "
                     "them apart."),
                    (r"\text{flexible skirt: shape depends on }where\ \text{the soil pushes}",
                     "But a flexible skirt's deflected shape depends on where the soil pushes. So it can tell them "
                     "apart."),
                    (r"\Rightarrow\ \text{the practical pay-off of Chapter 3's warning (Eq. 3.30)}",
                     "That's the practical pay-off of Chapter 3's warning about back-calculated springs, Equation "
                     "3.30.")],
                   kind="worked")
        self.header("Our demonstration: “back-calculated” springs (L/D = 2, ν = 0.49, J = 75)")
        self.tag("illustration")
        expl = para("We move a fraction **f** of the skirt's horizontal spring into the base springs, and adjust the "
                    "base springs so that the **rigid** K_H, K_M and K_C are **exactly unchanged**. A global "
                    "back-calculation could not tell these springs apart.", width_chars=72, size=23
                    ).move_to([0, 2.0, 0])
        self.play(FadeIn(expl))
        self.say("Here's our demonstration. Take the springs and move a fraction f of the skirt's horizontal "
                 "resistance down into the base springs. Then adjust the base springs so that the rigid caisson's "
                 "horizontal, rocking and coupling stiffnesses are exactly unchanged. A back-calculation from global "
                 "stiffness could never tell these springs apart.")
        rows = [["f", "rigid K_H", "rigid K_M", "flexible K_H", "flexible K_M", "flexible K_C"]]
        for fr in (0.0, 0.5, 0.9):
            r = global_stiffnesses(0.49, 2.0, 75, rigid=True, shift=fr)
            fl = global_stiffnesses(0.49, 2.0, 75, shift=fr)
            rows.append([f"{fr:g}", f"{r['KH']:.2f}", f"{r['KM']:.2f}", f"{fl['KH']:.2f}", f"{fl['KM']:.2f}",
                         f"{fl['KC']:.2f}"])
        tb = table(rows, [1.0, 2.0, 2.0, 2.4, 2.4, 2.4], size=24).move_to([0, -0.4, 0])
        self.play(FadeIn(tb), run_time=1.0)
        f0, f9 = global_stiffnesses(0.49, 2.0, 75), global_stiffnesses(0.49, 2.0, 75, shift=0.9)
        self.say("Look at the rigid columns: identical in every row. Now the flexible columns. With the true "
                 f"springs, flexible K H is {f0['KH']:.2f}. Move half the resistance to the base: "
                 f"{global_stiffnesses(0.49, 2.0, 75, shift=0.5)['KH']:.2f}. Move ninety percent: {f9['KH']:.2f}. "
                 f"That's {100 * (1 - f9['KH'] / f0['KH']):.0f} percent softer, from springs a rigid caisson says are "
                 "identical!")
        self.say("Why softer? Because resistance placed at the tip can only be reached through the bending skirt, and "
                 "the tip barely moves.")
        self.clear_stage()
        self.why("So what does the success of Chapter 5 really prove?",
                 ["The **hypothesis is indirectly confirmed**: springs from rigid-caisson 3DFE are **fairly "
                  "independent of caisson stiffness**.",
                  "So they can predict caissons of **any** stiffness.",
                  "But a **direct** look at the soil reactions from flexible-caisson 3DFE is **still needed** to "
                  "confirm it (guide p. 90)."],
                 kind="SO WHAT?")
        self.matters("Designers can choose the skirt thickness to save steel and help installation, and still use "
                     "the same calibrated springs to predict the foundation's stiffness, and so the turbine's natural "
                     "frequency, without new 3D analyses for every skirt.")
        self.check("A rigid caisson's global stiffness depends only on...",
                   options=["the shape of the skirt's deflection", "integrals (moments) of the springs along the skirt",
                            "the steel's Young's modulus", "the skirt thickness"], correct=1,
                   explanation=["Only integrals of the springs, Eqs 3.4–3.9: totals and moments.",
                                "That's why many spring distributions look identical to a rigid caisson, but not to a "
                                "flexible one."])
        self.recap(["It works because the springs come from true local soil stresses.",
                    "Rigid caissons see only spring integrals; flexible skirts see where the soil pushes.",
                    "Our demo: identical rigid stiffness, but flexible K_H up to about 27 % softer with misplaced "
                    "springs (L/D = 2).",
                    "Hypothesis confirmed indirectly; a direct 3DFE check of flexible-caisson reactions is still "
                    "needed."],
                   next_up="Chapter summary.")


# =====================================================================================
class S16_Summary(C5Base):
    SECTION = "Chapter 5 summary"

    def construct(self):
        self.hook("Six ideas, four questions, and then we leave linear elasticity behind.",
                  ["Let's pull Chapter 5 together.",
                   "Six key points, then four check questions straight from the guide. Ready?"])
        self.section("Summary", "Chapter 5 in six points", "guide pp. 89–90")
        self.header("5 · Chapter summary (guide pp. 89–90)")
        self.tag("thesis")
        pts = bullets(["Real skirts are thin and bend; a flexible caisson lies **between a rigid caisson and a rigid "
                       "surface footing** (Doherty et al. 2005: 29 % less rotational stiffness, d/D = 0.00375, "
                       "L/D = 1).",
                       "**Eq. 5.1** blends K₀ and K∞ through **J = 2(E_skirt/G_R)(d_skirt/D)**; K is halfway at J_m. "
                       "Skirt deformation can typically be ignored if **J is above 1000** (e.g. 1050), not at 420.",
                       "oxCaisson models a flexible skirt by **removing the rigid body constraint** on its frame "
                       "elements and **keeping the rigid-caisson springs**.",
                       "For D = 8 m, d/D = 0.00375, G_R = 20 MPa (**J = 75**): within **1.8 %** of Doherty et al. in "
                       "their clay example; uniform-soil RMSPE **1.64–7.09 %**.",
                       "Non-uniform soil is reasonable **except K_C** (RMSPE 24.20 %), most likely an artefact of "
                       "**modulus weighting**.",
                       "Springs from **true soil stresses** transfer to caissons of **any stiffness**; back-calculated "
                       "springs might not."], width_chars=70, size=21)
        for i, ln in enumerate(["One. Real skirts are thin and bend. A flexible caisson lies between a rigid caisson "
                                "and a rigid surface footing. Doherty found twenty-nine percent less rotational "
                                "stiffness in his clay example.",
                                "Two. Equation 5.1 blends the two limits through J. K is halfway at J m. Skirt "
                                "deformation can typically be ignored when J is above a thousand, like 1050, but not "
                                "at 420.",
                                "Three. oxCaisson models a flexible skirt by removing the rigid body constraint on its "
                                "frame elements, and keeping the rigid-caisson springs.",
                                "Four. For the thesis caisson, with J of 75, agreement with Doherty is within 1.8 "
                                "percent in the clay example, and the uniform-soil RMSPE is 1.6 to 7.1 percent.",
                                "Five. Non-uniform soil is reasonable, except coupling, most likely because of the "
                                "modulus weighting.",
                                "Six. Springs measured from true soil stresses transfer to caissons of any stiffness. "
                                "Back-calculated springs might not."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Why is a flexible caisson softer than a rigid one of the same size?",
                   explanation=["The skirt deforms, so the deeper slices move less than the lid and the deep soil is "
                                "only partly mobilised.",
                                "In the limit the caisson acts like a surface footing (guide p. 90)."])
        self.check("A steel skirt (E = 210,000 MPa) with d/D = 0.004 sits in clay with G_R = 5 MPa. Can its "
                   "deformation be ignored?",
                   explanation=["J = 2 × (210,000/5) × 0.004 = 336, well below 1000.",
                                "So no: assuming a rigid skirt would overestimate the stiffness (guide p. 90)."])
        self.check("What single change turns oxCaisson's rigid caisson into a flexible one?",
                   explanation=["Removing the rigid body constraint that ties all skirt nodes to RP, so the frame "
                                "elements can stretch, twist, bend and shear.",
                                "The soil springs stay the same (guide p. 90)."])
        self.check("Why is the large K_C error in non-uniform soil not blamed on the flexible-skirt model?",
                   explanation=["K_C is excellent in uniform soil, and the modulus weighting method already "
                                "overestimates K_C for rigid caissons in non-uniform soil (thesis Fig. 4.18e; guide "
                                "p. 90)."])
        self.header("What's next")
        self.tag(None)
        nxt = para("So far the soil has been **linear elastic**: double the load, double the movement. Real soil "
                   "softens as it strains, even at small strains. **Chapter 6** makes the springs **non-linear**.",
                   width_chars=64, size=28)
        self.play(FadeIn(nxt), run_time=1.0)
        self.say("So far, through five chapters, the soil has been linear elastic: double the load, double the "
                 "movement. But real soil softens as it strains, even at very small strains. Chapter 6 makes the "
                 "springs non-linear. See you there!")
        self.recap(["Flexible caissons: between K₀ and K∞; J controls where.",
                    "Same springs + deformable frame elements = accurate flexible-caisson stiffness.",
                    "True-stress springs transfer; back-calculated ones might not."],
                   next_up="Chapter 6: small-strain, non-linear elastic soil.")
