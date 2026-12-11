"""Part I, Chapter 6 (scenes 16-21): the 180-analysis dataset behind beta (Table 6.1) and why eps_ref drops out,
the trends (Figs 6.7-6.10), the two fitting formulas (Eqs 6.13-6.14, Tables 6.2-6.3) with a worked example and the
calibration-range warning, validation and speed (Fig. 6.11), the discussion (Bransby, Zhang & Andersen, lab
parameters), the limitations, and the chapter summary with the guide's check questions.

Source: guide pp. 99-104 (thesis Sections 6.3-6.4). Every beta value is computed from the thesis's own Tables 6.2
and 6.3 by beta() in ch06_common.py."""
from ch06_common import *  # noqa: F401,F403

NU, X, EREF, KAP = 0.2, 0.5, 0.0005, 0.7
NAMES = [("v", "skirt"), ("q", "skirt"), ("h", "skirt"), ("m", "skirt"),
         ("v", "base"), ("q", "base"), ("h", "base"), ("m", "base")]


# =====================================================================================
class S16_BetaDataset(C6Base):
    SECTION = "6.3 The dataset behind β (Table 6.1)"

    def construct(self):
        self.hook("180 three-dimensional analyses. And one parameter turned out not to matter at all.",
                  ["To use β in design you need a formula, not a curve fit for one case.",
                   "So the thesis ran a big parametric study.",
                   "And one of the four parameters dropped out. Let's prove why."])
        self.section("Section 16", "The scaling-factor dataset", "thesis Table 6.1, Figs 6.7–6.10 · guide pp. "
                     "99–100")
        self.header("6.3 · Thesis Table 6.1: the 3DFE inputs (guide p. 100)")
        self.tag("thesis")
        tb = table([["parameter", "values analysed"],
                    ["L/D", "0, 0.25, 0.5, 1, 2"],
                    ["ν", "0, 0.2, 0.4, 0.49"],
                    ["κ (table header says α)", "0.4, 0.7, 1"],
                    ["ε_q,ref", "0.0001, 0.0005, 0.002"]], [4.4, 5.0], size=26).move_to(UP * 0.6)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Thesis Table 6.1. Five slenderness ratios from zero to two, four Poisson's ratios, three values of "
                 "kappa, and three reference strains. A small typo to note: the table's header says alpha, but these "
                 "are the kappa values.")
        cnt = MathTex(r"5\times4\times3\times3=180\ \text{combinations}", color=GOLD, font_size=44
                      ).next_to(tb, DOWN, buff=0.5)
        self.play(Write(cnt), run_time=1.2)
        self.say("Five times four times three times three: a hundred and eighty combinations. Each one a full 3D "
                 "non-linear analysis.")
        self.clear_stage()
        self.box_r = self.box("thesis", "**Result (guide p. 100):** ε_q,ref was found to have a **negligible** effect "
                              "on β. So the factors depend only on **L/D, ν and κ**.", width_chars=60, size=27)
        self.play(FadeIn(self.box_r), run_time=0.8)
        self.say("And the result: the reference strain had a negligible effect on beta. The factors depend only on L "
                 "over D, nu and kappa.")
        self.clear_stage()
        self.why("But WHY would the reference strain drop out?", [
            "Think of it as a **scaling** argument. Let's prove it on the board.",
            "If the soil's moduli depend on strain **only through ε_q/ε_q,ref**, then doubling ε_q,ref and doubling "
            "every displacement leaves **every modulus unchanged**."], kind="BUT WHY?")
        self.board("Why ε_q,ref drops out (worked in the guide, p. 100)",
                   [(r"\text{take a solution: displacements }u,\ \text{reference strain }\varepsilon_{q,\text{ref}}",
                     "Take any solution of the caisson problem: displacement field u, in soil with reference strain "
                     "epsilon q ref."),
                    (r"u\to c\,u,\quad \varepsilon_{q,\text{ref}}\to c\,\varepsilon_{q,\text{ref}}",
                     "Now multiply all displacements by a constant c, and use c times the reference strain."),
                    (r"\varepsilon\to c\,\varepsilon\ \Rightarrow\ \varepsilon_q/\varepsilon_{q,\text{ref}}\ "
                     r"\text{unchanged}\ \Rightarrow\ G,\,K\ \text{unchanged}",
                     "Every strain is multiplied by c, so epsilon q over epsilon q ref is unchanged, and so is every "
                     "current modulus."),
                    (r"\sigma=\mathbf{D}(G,K)\,\varepsilon\to c\,\sigma,\quad \nabla\cdot\sigma=0\ \text{still holds "
                     r"(weightless soil)}",
                     "So the stresses are multiplied by c too, and equilibrium still holds, because the soil is "
                     "weightless: no gravity term that refuses to scale."),
                    (r"\text{reaction at }c\,s\ \text{(new soil)}=c\times\text{reaction at }s\ \text{(old soil)}",
                     "So the reaction at displacement c s in the new soil is c times the reaction at s in the old one."),
                    (r"\Rightarrow\ \chi/\chi_{LE}\ \text{depends on }s\ \text{only through }s/\varepsilon_{q,\text{ref}}",
                     "Which means the secant stiffness depends on the displacement only through s over epsilon q ref. "
                     "Exactly the form of Equation 6.9, with a beta that has no epsilon q ref in it."),
                    (r"G_0\ \text{only scales every stress}",
                     "In the same way, G nought only scales all the stresses. The small residual effect the thesis saw "
                     "is numerical.")],
                   kind="derivation")
        self.clear_stage()
        self.header("6.3 · Trends of the best-fit β (Figs 6.7–6.10, guide p. 100)")
        self.tag("thesis")
        tr = bullets(["Skirt and base alike: **β_v, β_q, β_h fall** as L/D grows; **β_m rises**. **All four rise "
                      "with κ.**",
                      "**Skirt (Fig. 6.7):** β_v and β_h generally rise with ν; β_q doesn't depend on ν; β_m has no "
                      "consistent trend.",
                      "**Base (Fig. 6.8):** β_v falls with ν; β_q doesn't depend on ν; β_h rises marginally with ν; "
                      "β_m no consistent trend.",
                      "(κ = 0.7 for the ν trends and ν = 0.2 for the κ trends.)"], width_chars=70, size=24)
        for i, ln in enumerate(["The trends. For skirt and base alike, beta v, beta q and beta h fall as L over D grows, "
                                "while beta m rises. And all four rise with kappa.",
                                "On the skirt, beta v and beta h generally rise with nu, beta q doesn't depend on nu, "
                                "and beta m shows no consistent trend.",
                                "On the base, beta v falls with nu, beta q again doesn't depend on nu, and beta h rises "
                                "marginally with nu. The thesis text writes beta h skirt at this point, but the sentence "
                                "is about the base factors.",
                                "Those nu trends are at kappa 0.7, and the kappa trends at nu 0.2."]):
            self.say(ln, FadeIn(tr[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6.3 · Why those trends? A physical reading (interpretation, guide p. 101)")
        self.tag("interpretation")
        A = lin_axes((0, 2, 0.5), (0, 1.6, 0.4), x_length=7.0, y_length=3.8, xlab=r"L/D", ylab=r"\beta"
                     ).shift(LEFT * 1.3 + DOWN * 0.3)
        ax = A[0]
        cols = {("v", "skirt"): ACCENT, ("m", "skirt"): GOLD, ("q", "base"): PURPLE, ("m", "base"): ORANGE}
        cs = VGroup()
        for (m, w), c in cols.items():
            lo = 0.05 if w == "skirt" else 0.0
            cs.add(ax.plot(lambda x, m=m, w=w: beta(m, w, NU, KAP, x), x_range=[lo, 2, 0.02], color=c,
                           stroke_width=4))
        names = VGroup(*[T(f"β_{m} {w}", size=20, color=c) for (m, w), c in cols.items()]
                       ).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.2)
        self.play(Create(A), run_time=0.8)
        self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.2), FadeIn(names), run_time=2.0)
        self.say("Here are four of the factors against L over D, from the thesis's fitted formulas at nu 0.2 and kappa "
                 "0.7. The vertical skirt and torsional base factors fall, the rotational ones rise. Why?")
        self.clear_stage()
        pr = bullets(["**Short caisson:** loads a **compact zone** of soil, so a given s/D strains it hard. As L/D "
                      "grows, the deformation **spreads over more soil**: β_v, β_q, β_h settle towards a long-caisson "
                      "value, like a pile slice.",
                      "**Rotation:** a slice at depth z also moves sideways by about **θz**, so the strain per unit "
                      "rotation **grows with L/D**: a rising, straight-line β_m.",
                      "**Torsion:** strains a **thin zone** next to the wall. Round a twisted cylinder the shear "
                      "strain decays like **1/r²**, round an axially pushed one only like **1/r**: so torsional "
                      "factors are **large**."], width_chars=70, size=24)
        for i, ln in enumerate(["A short caisson loads a compact zone of soil, so a given settlement strains it hard. "
                                "As L over D grows, the deformation spreads over more soil, and beta v, q and h settle "
                                "towards a long-caisson value, like a pile slice.",
                                "In rotation, a slice at depth z also moves sideways by about theta z, so the strain per "
                                "unit rotation grows with L over D. That fits the rising, straight-line beta m.",
                                "And torsion strains a thin zone next to the wall. In elasticity, the shear strain round "
                                "a twisted cylinder decays like one over r squared, but round an axially pushed one "
                                "only like one over r. That's why the torsional factors are large."]):
            self.say(ln, FadeIn(pr[i], shift=RIGHT * 0.2))
        self.say("This reading is ours, not the thesis's, but it hangs together nicely.")
        self.clear_stage()
        self.check("Why can the β formulas ignore ε_q,ref?",
                   options=["It was held constant in the analyses",
                            "Scaling ε_q,ref and all displacements together leaves every modulus unchanged",
                            "ε_q,ref only affects the base springs", "Because κ = 0.7"], correct=1,
                   explanation=["In weightless soil whose moduli depend only on ε_q/ε_q,ref, the normalised stiffness "
                                "depends only on s/ε_q,ref (guide p. 104, question 5)."])
        self.recap(["Table 6.1: L/D 0–2, ν 0–0.49, κ 0.4–1, ε_q,ref 0.0001–0.002: 180 analyses.",
                    "ε_q,ref has negligible effect: a scaling argument in weightless soil shows why.",
                    "β_v, β_q, β_h fall with L/D; β_m rises; all rise with κ (Figs 6.7–6.10).",
                    "Physically: spreading deformation, θz lever arm, and torsion's thin strained zone."],
                   next_up="Two formulas that capture all of it: Eqs 6.13 and 6.14.")


# =====================================================================================
class S17_BetaFormulas(C6Base):
    SECTION = "6.3 Eqs 6.13–6.14 and Tables 6.2–6.3"

    def construct(self):
        self.hook("Nine constants. Eight springs. One worked example to make it real.",
                  ["Two functional forms fit every scaling factor.",
                   "They look busy, but they're built from very simple pieces.",
                   "And there's a trap in them if you step outside the calibration range."])
        self.section("Section 17", "Formulas for β", "thesis Eqs 6.13–6.14, Tables 6.2–6.3 · guide pp. 100–101")
        self.board("Eqs 6.13–6.14 (guide p. 100)",
                   [(r"\hat\beta_1=(a_1+a_2\nu+a_3\kappa)+\frac{a_4+a_5\nu+a_6\kappa}{(a_7+a_8\nu+a_9\kappa)\,L/D+1}"
                     r"\qquad(6.13)",
                     "Equation 6.13, used for beta v, beta q and beta h. A first bracket, plus a second bracket divided "
                     "by a third bracket times L over D, plus one."),
                    (r"\hat\beta_2=(a_1+a_2\nu+a_3\kappa)+(a_4+a_5\nu+a_6\kappa)\,L/D\qquad(6.14)",
                     "Equation 6.14, used for beta m, skirt and base: a straight line in L over D."),
                    (r"a_1,\dots,a_9:\ \text{LS-fitted constants (Tables 6.2, 6.3); every bracket linear in }\nu,\kappa",
                     "The a's are constants fitted by least squares, listed in Tables 6.2 and 6.3. Every bracket is "
                     "linear in nu and kappa.")],
                   kind="thesis")
        self.board("How to read Eq. 6.13 (worked in the guide, p. 100)",
                   [(r"L/D=0:\ \ \hat\beta_1=\text{bracket 1}+\text{bracket 2}",
                     "At L over D equals zero, Equation 6.13 is the sum of the first two brackets."),
                    (r"L/D\to\infty:\ \ \hat\beta_1\to\text{bracket 1}",
                     "As L over D grows, it falls towards the first bracket alone."),
                    (r"\text{second term halved at }L/D=1/(a_7+a_8\nu+a_9\kappa)",
                     "And the second term has halved when L over D is one over the third bracket. That's a falling "
                     "curve: exactly what beta v, q and h do."),
                    (r"\text{Eq. 6.14: straight line}\ \Rightarrow\ \text{rising }\beta_m",
                     "Equation 6.14 is a straight line, matching the rising beta m.")],
                   kind="derivation")
        self.header("6.3 · Thesis Table 6.2: constants for Eq. 6.13 (guide p. 101)")
        self.tag("thesis")
        rows = [["factor", "a₁, a₂, a₃", "a₄, a₅, a₆", "a₇, a₈, a₉"]]
        for (m, w) in [("v", "skirt"), ("q", "skirt"), ("h", "skirt"), ("v", "base"), ("q", "base"), ("h", "base")]:
            a = TABLE_62[(m, w)]
            rows.append([f"β_{m} {w}"] + [", ".join(f"{v:g}" for v in grp) for grp in a])
        tb = table(rows, [2.0, 3.3, 3.3, 3.3], size=22).move_to(UP * 0.2)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Table 6.2 gives the nine constants for each of the six factors that use Equation 6.13. Each cell is "
                 "one bracket: its constant, its nu coefficient and its kappa coefficient.")
        self.clear_stage()
        self.header("6.3 · Thesis Table 6.3: constants for Eq. 6.14 (guide p. 101)")
        rows3 = [["factor", "a₁", "a₂", "a₃", "a₄", "a₅", "a₆"]]
        for w in ("skirt", "base"):
            rows3.append([f"β_m {w}"] + [f"{v:g}" for v in TABLE_63[("m", w)]])
        tb3 = table(rows3, [2.0, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3], size=24).move_to(UP * 0.5)
        self.play(FadeIn(tb3), run_time=1.0)
        self.say("And Table 6.3 the six constants for the two rotational factors. The fitted curves match the computed "
                 "factors reasonably well, shown dashed in Figures 6.7 to 6.10.")
        self.clear_stage()
        bv = beta("v", "skirt", NU, KAP, X)
        self.board("Worked example: β_v skirt for L/D = 0.5, ν = 0.2, κ = 0.7 (guide p. 101)",
                   [(r"\text{bracket 1}=0.066+0.072(0.2)+0.032(0.7)=0.066+0.0144+0.0224=0.1028",
                     "First bracket: 0.066 plus 0.072 times 0.2 plus 0.032 times 0.7: 0.1028."),
                    (r"\text{numerator}=0.158+0.252(0.2)+0.82(0.7)=0.158+0.0504+0.574=0.7824",
                     "Numerator: 0.158 plus 0.0504 plus 0.574: 0.7824."),
                    (r"\text{denominator}=(7.63-1.17(0.2)-6.16(0.7))(0.5)+1=(7.63-0.234-4.312)(0.5)+1=2.542",
                     "Denominator: 7.63 minus 0.234 minus 4.312, times a half, plus one: 2.542."),
                    (r"\beta_v=0.1028+\frac{0.7824}{2.542}=" + f"{bv:.3f}",
                     "So beta v is 0.1028 plus 0.7824 over 2.542: 0.411."),
                    (r"s_z/D=\frac{0.0005}{0.411}=0.0012\ \Rightarrow\ \approx10\ \text{mm for an 8 m caisson}",
                     "So the skirt's vertical springs halve their stiffness at s z over D of 0.0005 over 0.411: 0.0012. "
                     "About ten millimetres for an eight-metre caisson.")],
                   kind="worked")
        self.header("6.3 · All eight factors at ν = 0.2, κ = 0.7 (computed in the guide, p. 101)")
        self.tag("illustration")
        rows4 = [["factor", "L/D = 0", "0.5", "1", "2", "half-stiffness at L/D = 0.5"]]
        for m, w in NAMES:
            vals = ["n/a" if (w == "skirt" and x == 0) else f"{beta(m, w, NU, KAP, x):.3f}" for x in (0, 0.5, 1, 2)]
            rows4.append([f"β_{m} {w}"] + vals + [f"{half_stiffness_disp(EREF, beta(m, w, NU, KAP, 0.5)):.5f}"])
        tb4 = table(rows4, [1.9, 1.4, 1.2, 1.2, 1.2, 3.8], size=21).move_to(UP * 0.1)
        self.play(FadeIn(tb4), run_time=1.2)
        self.say("Here are all eight factors for nu 0.2 and kappa 0.7, at four slenderness ratios, plus the "
                 "displacement or rotation at which each spring halves its stiffness for a reference strain of 0.0005. "
                 "There's no skirt at L over D of zero.")
        self.say("Notice the torsional skirt springs halve first, at about 0.0006 radians, and the vertical base "
                 "springs last, at about 0.002 of D. Large beta, early softening, just as we said.")
        self.clear_stage()
        self.header("6.3 · Watch out: the calibration range (guide p. 102)")
        self.tag("derivation")
        k0 = [(7.63 - 1.17 * nu) / 6.16 for nu in (0.49, 0)]
        A = lin_axes((0.4, 1.4, 0.2), (0, 4, 1), x_length=7.0, y_length=3.6, xlab=r"\kappa",
                     ylab=r"7.63-1.17\nu-6.16\kappa").shift(LEFT * 1.0 + DOWN * 0.2)
        ax = A[0]
        line = ax.plot(lambda k: 7.63 - 1.17 * 0.2 - 6.16 * k, x_range=[0.4, 1.4, 0.01], color=RED, stroke_width=4)
        zero = DashedLine(ax.c2p(0.4, 0), ax.c2p(1.4, 0), color=MUTED)
        band = Rectangle(width=ax.c2p(1, 0)[0] - ax.c2p(0.4, 0)[0], height=3.6, stroke_width=0, fill_color=GREEN,
                         fill_opacity=0.12).move_to(ax.c2p(0.7, 2))
        bl = T("calibrated: κ = 0.4–1", size=20, color=GREEN).next_to(band, UP, buff=0.05)
        self.play(Create(A), FadeIn(band), FadeIn(bl), Create(zero), run_time=1.0)
        self.play(Create(line), run_time=1.2)
        self.say("A warning. The thesis lists alpha among the arguments of these formulas, but the formulas use kappa. "
                 "And use them only inside the calibrated ranges: L over D up to two, kappa 0.4 to 1, nu 0 to 0.49.")
        self.say(f"Here's why. The decay coefficient of the vertical skirt factor, 7.63 minus 1.17 nu minus 6.16 kappa, "
                 f"falls to zero at kappa of about {k0[1]:.2f} to {k0[0]:.2f}. Beyond that the denominator can pass "
                 "through zero and Equation 6.13 blows up.")
        self.clear_stage()
        self.check("Using Table 6.2, β_v base at L/D = 0 (ν = 0.2, κ = 0.7) is the sum of which brackets?",
                   options=["bracket 1 only", "brackets 1 and 2", "bracket 3 only", "all three"], correct=1,
                   explanation=["At L/D = 0 the denominator is 1, so β = bracket 1 + bracket 2 = "
                                f"{beta('v', 'base', NU, KAP, 0):.3f}."])
        self.recap(["Eq. 6.13 (falling, for β_v, β_q, β_h) and Eq. 6.14 (straight line, for β_m).",
                    "Tables 6.2 and 6.3 give the constants; every bracket is linear in ν and κ.",
                    "Example: β_v skirt = 0.411 at L/D = 0.5, ν = 0.2, κ = 0.7; half stiffness at s/D ≈ 0.0012.",
                    "Stay in range (L/D ≤ 2, κ 0.4–1, ν 0–0.49): outside, Eq. 6.13 can blow up."],
                   next_up="Does the whole thing actually work? Validation.")


# =====================================================================================
class S18_Validation(C6Base):
    SECTION = "6.3.5 Validation and speed (Fig. 6.11)"

    def construct(self):
        self.hook("Five hours against two seconds.",
                  ["We've built non-linear springs out of a soil law and eight scaling factors.",
                   "Now the moment of truth: does oxCaisson-NLE reproduce the 3D analyses?",
                   "And how much faster is it?"])
        self.section("Section 18", "Validation and speed", "thesis Section 6.3.5, Fig. 6.11 · guide p. 102")
        self.header("6.3.5 · oxCaisson-NLE (guide p. 102)")
        self.tag("thesis")
        v = bullets(["**oxCaisson-NLE** = the non-linear elastic version of oxCaisson: springs follow **Eq. 6.10**, "
                     "with equivalent strains from the β of **Eqs 6.13–6.14** and **Tables 6.2–6.3**.",
                     "**Fig. 6.11:** its global predictions against the 3DFE results of Fig. 6.2 (L/D = 0.5, ν = 0.2, "
                     "ε_q,ref = 0.0005, κ = 0.7).",
                     "They agree **very well**; a little less so for the **H-coupling** response (Fig. 6.11f)."],
                    width_chars=68, size=25)
        for i, ln in enumerate(["oxCaisson-NLE is the non-linear elastic version of oxCaisson. Its springs follow "
                                "Equation 6.10, with equivalent strains from the beta of Equations 6.13 and 6.14.",
                                "Figure 6.11 compares its global predictions with the 3D results of Figure 6.2: the "
                                "same case as before.",
                                "And they agree very well. A little less so for the H-coupling response, panel f."]):
            self.say(ln, FadeIn(v[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Why would the H-coupling response be the weakest?",
                 ["That's the response built from the **coupling springs**, the ones we gave **β_c = 1000**.",
                  "Throwing them away almost at once is a **crude** treatment, so this is exactly where you'd **expect** "
                  "it to show (interpretation, guide p. 102).",
                  "A good habit: when a model has a known simplification, **look for its fingerprint** in the "
                  "validation."], kind="BUT WHY?")
        self.header("6.3.5 · The key advantage: speed (guide p. 102)")
        self.tag("thesis")
        bars = VGroup(Rectangle(width=10.0, height=0.7, fill_color=RED, fill_opacity=0.8, stroke_width=0),
                      Rectangle(width=10.0 * 2 / 18000 + 0.02, height=0.7, fill_color=GREEN, fill_opacity=1,
                                stroke_width=0)).arrange(DOWN, aligned_edge=LEFT, buff=0.7).shift(UP * 0.6 + RIGHT * 0.8)
        labs = VGroup(T("3DFE: 5 hours = 18 000 s", size=24, color=RED).next_to(bars[0], UP, buff=0.1,
                                                                                aligned_edge=LEFT),
                      T("oxCaisson-NLE: 2 s (the sliver is to scale)", size=24, color=GREEN).next_to(bars[1], UP,
                                                                                                  buff=0.1,
                                                                                                  aligned_edge=LEFT))
        self.play(GrowFromEdge(bars[0], LEFT), FadeIn(labs[0]), run_time=1.5)
        self.play(GrowFromEdge(bars[1], LEFT), FadeIn(labs[1]), run_time=0.5)
        self.say("The key advantage is efficiency. The 3D results of Figure 6.11 took five hours. The oxCaisson-NLE "
                 "predictions took two seconds. That green sliver is drawn to scale.")
        eq = MathTex(r"1-\frac{2}{18\,000}=0.9999\ \Rightarrow\ 99.99\,\%\ \text{time saved}", color=GOLD,
                     font_size=44).next_to(bars, DOWN, buff=0.8)
        self.play(Write(eq), run_time=1.2)
        self.say("One minus two over eighteen thousand: a computational time saving of 99.99 percent.")
        self.clear_stage()
        self.matters("In design you don't run one analysis, you run **hundreds**: load cases, soil profiles, sizes. At "
                     "5 hours each that's weeks; at 2 seconds it's minutes, so you can **explore** the design instead "
                     "of checking one guess.")
        self.check("Roughly how many oxCaisson-NLE runs fit in the time of one 3DFE run here?",
                   options=["90", "900", "9 000", "90 000"], correct=2,
                   explanation=["18 000 s / 2 s = 9 000 runs."])
        self.recap(["oxCaisson-NLE: Eq. 6.10 springs with β from Eqs 6.13–6.14.",
                    "Fig. 6.11: very good agreement with 3DFE; H-coupling a little less, where β_c = 1000 shows.",
                    "5 hours against 2 seconds: a 99.99 % time saving."],
                   next_up="How does this compare with earlier work, and with the lab?")


# =====================================================================================
class S19_Discussion(C6Base):
    SECTION = "6.4 Discussion: previous work and laboratory parameters"

    def construct(self):
        self.hook("Three studies, three answers for the same factor. Who's right?",
                  ["Others have proposed scaling factors for piles before.",
                   "Ours come out different. Let's compare honestly.",
                   "And then: how do you go from a lab test to a spring?"])
        self.section("Section 19", "Discussion", "thesis Section 6.4 · guide p. 102")
        self.header("6.4 · The springs are scaled soil curves (guide p. 102)")
        self.tag("thesis")
        d = para("The non-linear springs are simply **scaled versions of the soil element's stress–strain behaviour**: "
                 "Eqs 6.8 and 6.9 share one functional form. So **site-specific springs** can be built **directly from "
                 "laboratory tests** on soil samples, which should give more realistic predictions in the field.",
                 width_chars=62, size=27)
        self.say("The discussion opens with the big idea. The non-linear springs are simply scaled versions of the "
                 "soil element's stress–strain behaviour: Equations 6.8 and 6.9 share one functional form. So "
                 "site-specific springs can be built directly from laboratory tests on soil samples.", FadeIn(d))
        self.clear_stage()
        self.header("6.4.1 · Comparison with previous work (guide p. 102)")
        self.tag("thesis")
        vals = [beta("h", "skirt", 0.49, k, 2.0) for k in (0.4, 0.7, 1.0)]
        A = lin_axes((0, 0.6, 0.1), (0, 3, 1), x_length=9.0, y_length=3.0, xlab=r"\beta_h^{\text{skirt}}",
                     ylab=r"\text{study}", y_numbers=False).shift(DOWN * 0.2)
        ax = A[0]
        rows = [(1.0, 0.14, 0.5, PURPLE, "Bransby (1999): 0.14–0.5"),
                (2.0, 0.357, 0.357, GOLD, "Zhang & Andersen (2017): 1/2.8 = 0.36"),
                (0.0 + 2.6, min(vals), max(vals), ACCENT, f"Eq. 6.13: {min(vals):.2f}–{max(vals):.2f}")]
        g = VGroup()
        for y, lo, hi, c, t in rows:
            if hi > lo:
                g.add(Line(ax.c2p(lo, y), ax.c2p(hi, y), color=c, stroke_width=12))
            else:
                g.add(Dot(ax.c2p(lo, y), color=c, radius=0.12))
            g.add(T(t, size=22, color=c).next_to(ax.c2p(hi, y), RIGHT, buff=0.2))
        self.play(Create(A), run_time=0.8)
        self.say("For laterally loaded piles in undrained soil, nu 0.49, Bransby proposed a lateral factor of 0.14 to "
                 "0.5, depending on the non-linearity of the soil law.", FadeIn(g[0:2]))
        self.say("Zhang and Andersen proposed a constant one over 2.8, 0.36, assuming elastic displacement only.",
                 FadeIn(g[2:4]))
        self.say(f"Equation 6.13 with Table 6.2, for nu 0.49 and L over D of two, gives {vals[0]:.3f}, {vals[1]:.3f} "
                 f"and {vals[2]:.3f} for kappa 0.4, 0.7 and 1. Closer to Bransby's values.", FadeIn(g[4:6]))
        self.say("The disparity is probably due to the very different constitutive laws used in the three studies.")
        self.clear_stage()
        self.why("So who's right?",
                 ["**All of them, for their own soil law.** A scaling factor only has meaning **together with the "
                  "stress–strain law** it was derived with.",
                  "Bransby used **Eq. 6.3** (a power law), Zhang & Andersen an **elastic displacement** assumption, "
                  "the thesis **Eq. 6.8**.",
                  "Comparing the numbers alone is like comparing **prices in different currencies**."],
                 kind="BUT WHO'S RIGHT?")
        self.header("6.4.2 · Strength: lab data carry over directly (guide p. 102)")
        self.tag("thesis")
        s = bullets(["To use **any** set of scaling factors, the lab data must first be expressed in **the soil law the "
                     "factors were derived with**. Bransby's need the **a** and **b** of Eq. 6.3 fitted first.",
                     "Here Eq. 6.8 is **nearly the laboratory-standard Eq. 6.2**, so only a **strain conversion** to "
                     "ε_q is needed (Appendix A.2).",
                     "Eq. 6.2 describes **sand and clay** test results, so Eq. 6.10 works for **both**."],
                    width_chars=68, size=25)
        for i, ln in enumerate(["And here's a strength of this approach. To use any set of scaling factors, the lab "
                                "data must first be expressed in the soil law the factors were derived with. Bransby's "
                                "need the a and b of Equation 6.3 fitted first.",
                                "Here Equation 6.8 is nearly the laboratory-standard Equation 6.2, so you only need to "
                                "convert the triaxial or simple shear strains to epsilon q.",
                                "And because Equation 6.2 describes both sand and clay test results, Equation 6.10 "
                                "works for both sand and clay profiles."]):
            self.say(ln, FadeIn(s[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Worked: from a lab test to spring parameters (guide p. 102)",
                   [(r"\text{simple shear: }\kappa=0.7,\ \gamma_{\text{ref}}=0.0006",
                     "An example from the thesis: simple shear results with a best-fit kappa of 0.7 and gamma ref "
                     "0.0006."),
                    (r"\varepsilon_q=|\gamma|/\sqrt3\ \Rightarrow\ \varepsilon_{q,\text{ref}}=0.0006/\sqrt3\approx"
                     + f"{0.0006 / np.sqrt(3):.5f}",
                     "In simple shear, epsilon q is gamma over root three. So the spring parameters are kappa 0.7 and "
                     "epsilon q ref equals 0.0006 over root three: about 0.00035."),
                    (r"\text{undrained triaxial, fitted against }\varepsilon_a:\ \varepsilon_q=\varepsilon_a\ "
                     r"\Rightarrow\ \text{reference strain unchanged}",
                     "And for an undrained triaxial test fitted against axial strain, epsilon q equals epsilon a, so "
                     "the reference strain carries over unchanged.")],
                   kind="worked")
        self.check("A simple shear test gives γ_ref = 0.0009 and κ = 0.8. What goes into oxCaisson-NLE?",
                   options=["κ = 0.8, ε_q,ref = 0.0009", "κ = 0.8, ε_q,ref = 0.00052", "κ = 0.46, ε_q,ref = 0.0009",
                            "κ = 0.8, ε_q,ref = 0.0016"], correct=1,
                   explanation=["Same κ; ε_q,ref = 0.0009/√3 = 0.00052 (guide p. 104, question 3)."])
        self.recap(["The springs are scaled soil curves: build them straight from lab tests.",
                    f"β_h skirt (ν = 0.49, L/D = 2): {min(vals):.2f}–{max(vals):.2f} here, Bransby 0.14–0.5, "
                    "Zhang & Andersen 0.36.",
                    "Different soil laws explain the disparity: a factor belongs with its law.",
                    "Lab carry-over: same κ; ε_q,ref = γ_ref/√3 from simple shear, = ε_a,ref from undrained triaxial."],
                   next_up="And what can't this model do?")


# =====================================================================================
class S20_Limitations(C6Base):
    SECTION = "6.4.2 Limitations"

    def construct(self):
        self.hook("A model that never fails. Is that good news?",
                  ["oxCaisson-NLE is fast, accurate at working loads, and fed straight from the lab.",
                   "But it has three blind spots.",
                   "And the third one sets up the rest of the thesis."])
        self.section("Section 20", "Limitations", "thesis Section 6.4.2 · guide p. 103")
        items = [("1 · Uniaxial loading only",
                  ["The β factors were **calibrated in single-mode tests**.",
                   "Each spring softens with **its own displacement only**,",
                   "but real soil softens under the **combined strains of all movements** (reasoning added, guide p. "
                   "103)."],
                  "The first limitation. The displacement scaling factors suit individual, uniaxial loading only. They "
                  "were calibrated in single-mode tests, and each spring softens with its own displacement only, "
                  "whereas real soil softens under the combined strains of all the movements."),
                 ("2 · Monotonic loading only",
                  ["A **non-linear elastic** spring **unloads back down its loading curve**:",
                   "**no hysteresis**, **no permanent displacement** (background).",
                   "So **cyclic** loading, waves, wind, can't be assessed."],
                  "Second: only monotonic loading can be assessed, not cyclic. A non-linear elastic spring unloads "
                  "back down its loading curve, with no hysteresis and no permanent displacement."),
                 ("3 · No upper bound: no ULS",
                  ["κ < 1: reactions **keep rising**; κ = 1: they level off at a value **unrelated to strength**.",
                   "So the **ultimate limit state** can't be assessed.",
                   "And most data used to calibrate Eq. 6.2 lie in the **small-strain range**, well before failure."],
                  "Third, and most important: there's no upper bound to the response, so ultimate limit state "
                  "conditions can't be assessed. Remember the asymptotes from Equation 6.10. And most of the data used "
                  "to calibrate Equation 6.2 lie in the small-strain range, well before failure.")]
        for title, pts, spoken in items:
            self.header("6.4.2 · " + title)
            self.tag("thesis")
            b = bullets(pts, width_chars=66, size=27)
            self.say(spoken, FadeIn(b, shift=RIGHT * 0.2))
            if title.startswith("2"):
                A = lin_axes((0, 1, 0.5), (0, 1, 0.5), x_length=4.0, y_length=2.4, xlab="s", ylab="F",
                             x_numbers=False, y_numbers=False).to_corner(DR).shift(UP * 0.3)
                ax = A[0]
                up = ax.plot(lambda s: 1 - (1 - s) ** 2, x_range=[0, 1, 0.02], color=ACCENT, stroke_width=4)
                dn = ax.plot(lambda s: 1 - (1 - s) ** 2, x_range=[0, 1, 0.02], color=GOLD, stroke_width=4)
                self.play(FadeOut(b), Create(A), run_time=0.6)
                self.play(Create(up), run_time=1.0)
                self.play(Create(dn, rate_func=lambda t: 1 - t), run_time=1.0)
                self.say("Load it up the blue curve, unload it, and it slides straight back down the same curve, ending "
                         "at zero. A real soil would leave a loop and a permanent offset.")
            self.clear_stage()
        self.why("So how do we get failure into a Winkler model?",
                 ["Keep the **linear elastic** soil reactions,",
                  "and **couple them with plastic yield surfaces** that represent the **local failure states** of the "
                  "soil.",
                  "That's the **new class of Winkler models** explored in the next chapters (guide p. 103)."],
                 kind="SO WHAT NEXT?")
        self.check("Why can't oxCaisson-NLE check ULS or cyclic loading?",
                   options=["It is too slow", "Its reactions have no strength cap, and it unloads along its loading "
                            "curve", "It ignores κ", "The base springs are linear"], correct=1,
                   explanation=["κ < 1: reactions keep rising; κ = 1: they level off at a value unrelated to strength.",
                                "Being elastic, there's no hysteresis or permanent displacement (guide p. 104, "
                                "question 7)."])
        self.recap(["Uniaxial only: each spring softens with its own displacement.",
                    "Monotonic only: elastic unloading, no hysteresis, no permanent displacement.",
                    "No upper bound, so no ULS; calibration data are mostly small-strain.",
                    "Next: linear springs coupled with plastic yield surfaces (Chapter 7 onwards)."])


# =====================================================================================
class S21_Summary(C6Base):
    SECTION = "Chapter 6 summary"

    def construct(self):
        self.section("Section 21", "Summary of Chapter 6", "guide pp. 103–104")
        pts = ["Small strain: ε_e ≈ 10⁻⁶ ≤ ε ≤ 10⁻³; stiffness falls most here, so oxCaisson-LE is reliable only at "
               "low loads.",
               "G/G₀ = 1/[1 + (γ/γ_ref)^κ] (Darendeli 2001); κ = 1 is Hardin & Drnevich (1972). γ_ref: half "
               "stiffness; κ: steepness, typically 0.5–1.",
               "p-y curves are scaled soil curves (Bransby 1999; Zhang & Andersen 2017), but plane-strain and "
               "lateral-only.",
               "3D model: q = √(3J₂), ε_q = √(4J₂ᵉ/3); triaxial ε_q = (2/3)|ε_a − ε_r|, simple shear |γ|/√3. "
               "Constant ν: K degrades with G.",
               "3DFE dataset: L/D 0–2, ν 0–0.49, ε_q,ref 0.0001–0.002, κ 0.4–1; one C3D8 element reproduces Eq. 6.8.",
               "Global responses are non-linear; the HM-coupling responses are no longer equal.",
               "χ/χ_LE = G/G₀ at ε_q,eq = β × normalised displacement, separate β for skirt and base; coupling "
               "springs get β_c = 1000.",
               "Non-linear spring: χ = χ_LE/[1 + (ε_q,eq/ε_q,ref)^κ], e.g. k_v^skirt from ĥ₁(10.8, 14.4, 4.2, 5.2, "
               "5, 5.8) G₀.",
               "β depends only on L/D, ν, κ: Eq. 6.13 (Table 6.2) for β_v, β_q, β_h; Eq. 6.14 (Table 6.3) for β_m.",
               "β_v, β_q, β_h fall with L/D, β_m rises; all rise with κ.",
               "oxCaisson-NLE matches 3DFE very well (less so H-coupling): 2 s against 5 h, a 99.99 % saving.",
               "β_h skirt (ν = 0.49, L/D = 2): 0.13–0.26, against 0.14–0.5 (Bransby) and 0.36 (Zhang & Andersen).",
               "Lab parameters carry over: same κ, ε_q,ref = γ_ref/√3 from simple shear (0.0006 → about 0.00035).",
               "Limits: uniaxial, monotonic, no ULS; Chapters 7 onwards add plastic yield surfaces."]
        self.header("Chapter 6 in fourteen points (guide p. 103)")
        self.tag("thesis")
        for half in (pts[:7], pts[7:]):
            b = bullets(half, width_chars=78, size=21, buff=0.16)
            self.play(FadeIn(b), run_time=0.8)
            for p in half:
                self.say(p.replace("≈", "about").replace("→", "to"))
            self.play(FadeOut(b), run_time=0.5)
        qs = [("Why do all the curves of Eq. 6.2 pass through one point, and what does κ change?",
               ["At γ = γ_ref, (γ/γ_ref)^κ = 1 for any κ, so G/G₀ = 0.5.",
                "κ sets the steepness there (slope −κ/4 per unit of ln γ): small κ softens earlier but more gradually."]),
              ("Why is the 3D soil model written with ε_q rather than γ?",
               ["γ depends on the chosen axes; ε_q is an invariant, so stiffness doesn't depend on the coordinates.",
                "It also converts simply from triaxial and simple shear strains."]),
              ("What does a large β mean physically?",
               ["A large representative strain per unit normalised displacement: deformation concentrated in a small "
                "zone,",
                "so the spring softens early; its stiffness halves at s/D = ε_q,ref/β."]),
              ("Why were the coupling springs given β_c = 1000?",
               ["Their 3DFE secant stiffness doesn't follow G/G₀ (k_cm^skirt even changes sign), so no single β fits.",
                "Degrading them almost at once removes them at larger displacements; validation stays reasonable."])]
        for q, ans in qs:
            self.check(q, explanation=ans)
        self.recap(["Soil stiffness degrades with strain: Eq. 6.8, with ε_q,ref and κ straight from the lab.",
                    "Each spring is its Chapter 3 linear spring times G/G₀ at ε_q,eq = β × displacement.",
                    "Eqs 6.13–6.14 give β from L/D, ν, κ; oxCaisson-NLE is 99.99 % faster than 3DFE.",
                    "But no failure: next, plasticity."],
                   next_up="Chapter 7: putting failure into the springs with plastic yield surfaces.")
