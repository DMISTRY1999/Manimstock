"""Part I, Chapter 3 (scenes 15-18): energy and the symmetric coupling (Eqs 3.26-3.29), comparison with the
earlier models (Section 3.4.1, Table 3.5), why back-calculated springs mislead (Eq. 3.30), strengths and limits
(Section 3.4.2), and the chapter summary with check questions.

Source: guide pp. 61-65 (thesis Section 3.4, Eqs 3.26-3.30, Table 3.5, Figs 3.9-3.12)."""
from ch03_common import *  # noqa: F401,F403


# =====================================================================================
class S15_Symmetry(C3Base):
    SECTION = "3.4 Eqs 3.26–3.29: making the coupling symmetric"

    def construct(self):
        self.hook("Could a caisson in elastic soil be used as a perpetual motion machine?",
                  ["Here's a wild idea.",
                   "Our oxCaisson-LE has K C H different from K C M. Suppose we push the caisson round a closed loop "
                   "of movements. Could it hand back more work than we put in?",
                   "If it could, we'd have a perpetual motion machine. Something must be wrong. Let's find it."])
        self.section("Section 15", "Energy forces a symmetric coupling", "thesis Section 3.4 · Eqs 3.26 to 3.29 · "
                     "guide pages 61 to 62")
        self.objectives(["Show why a strain energy makes the stiffness matrix symmetric.",
                         "Compute the net work round a closed loop when K_CH ≠ K_CM.",
                         "State the fix, Eqs 3.26–3.29, and why K_M does not change."])
        self.board("Why energy demands symmetry (worked in the guide, p. 62)",
                   [(r"P_i=\frac{\partial U}{\partial S_i}", "If a strain energy U of S exists, the loads are its "
                     "slopes."),
                    (r"K_{ij}=\frac{\partial P_i}{\partial S_j}=\frac{\partial^2U}{\partial S_i\,\partial S_j}",
                     "So each stiffness is a second derivative of U."),
                    (r"\frac{\partial^2U}{\partial S_i\,\partial S_j}=\frac{\partial^2U}{\partial S_j\,\partial S_i}\ "
                     r"\Rightarrow\ K_{ij}=K_{ji}", "And the order of differentiation doesn't matter. So K i j equals "
                     "K j i: the stiffness matrix must be symmetric."),
                    (r"\text{rows 1, 5 of Eq. 3.1: } -K_{CH}\ \text{and}\ -K_{CM}\ \Rightarrow\ K_{CH}=K_{CM}",
                     "In Equation 3.1 the two off-diagonal places hold minus K C H and minus K C M. So they must be "
                     "equal.")],
                   intro="First the mathematical argument.", kind="derivation")
        # ---------------- closed loop animation
        self.header("3.4 The closed loop: slide, rotate, slide back, rotate back")
        self.tag("derivation")
        ax = Axes(x_range=[0, 1.2, 1], y_range=[0, 1.2, 1], x_length=4.2, y_length=4.2,
                  axis_config=dict(color=MUTED, include_tip=True)).move_to([-3.6, -0.3, 0])
        xl = Tex_(r"S_x", size=32, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = Tex_(r"\Theta_y", size=32, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        corners = [ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(1, 1), ax.c2p(0, 1), ax.c2p(0, 0)]
        legs = [
            (r"W_1=\tfrac12K_Ha^2", "Leg one: slide by a, with no rotation. The work is a half K H a squared."),
            (r"W_2=-K_{CM}ab+\tfrac12K_Mb^2", "Leg two: rotate by b, at S x equal to a. Row five gives M y, so the "
                                             "work is minus K C M a b, plus a half K M b squared."),
            (r"W_3=-\tfrac12K_Ha^2+K_{CH}ab", "Leg three: slide back to zero, holding the rotation b. Row one gives "
                                             "H x, so the work is minus a half K H a squared, plus K C H a b."),
            (r"W_4=-\tfrac12K_Mb^2", "Leg four: rotate back to zero. Minus a half K M b squared."),
        ]
        dot = Dot(corners[0], color=GOLD, radius=0.1)
        self.add(dot)
        texs = VGroup()
        for i, (tx, narr) in enumerate(legs):
            seg = Arrow(corners[i], corners[i + 1], buff=0, color=GOLD, stroke_width=5)
            m = Tex_(tx, size=32).move_to([2.6, 2.0 - i * 0.8, 0])
            texs.add(m)
            self.say(narr, GrowArrow(seg), dot.animate.move_to(corners[i + 1]), Write(m), run_time=2)
        tot = Tex_(r"W_{\mathrm{net}}=(K_{CH}-K_{CM})\,a\,b", size=40, color=GOLD).move_to([2.6, -1.4, 0])
        bx = SurroundingRectangle(tot, color=GOLD, buff=0.15)
        self.say("Add them up. The K H terms cancel, the K M terms cancel, and what's left is K C H minus K C M, "
                 "times a b.", Write(tot), Create(bx), run_time=2)
        msg = para("An elastic body that returns to its start must give back **exactly** the work put in: "
                   "W_net = 0 for every a and b ⇒ **K_CH = K_CM**.", width_chars=40, size=22).next_to(bx, DOWN,
                                                                                                   buff=0.3)
        self.say("An elastic body that returns to its starting point must give back exactly the work put in. So the "
                 "net work must be zero for every a and b, and that requires K C H to equal K C M. Otherwise, run "
                 "the loop backwards and you'd extract energy for free.", FadeIn(msg))
        self.clear_stage()
        self.why("So where does oxCaisson-LE's mismatch come from?",
                 ["From the **local** coupling springs: **k_ch ≠ k_cm** for the skirt (Eq. 3.15 vs 3.17) and for "
                  "the base (Eq. 3.23 vs 3.25).",
                  "It is **not** an artefact of the idealisation: the true 3DFE base reactions also have "
                  "k_ch(base) ≠ k_cm(base), except at L/D = 0 (Fig. 3.7e,f).",
                  "It exposes a **limit of the Winkler assumption**: defining reactions only by local displacements "
                  "gives relationships that do not respect energy (guide p. 62)."])
        self.why("Why would measured local springs fail to be symmetric?",
                 ["In a continuum each slice is also pushed by its **neighbours' movement**.",
                  "Springs measured in **rigid-body** modes absorb those neighbour effects into each slice.",
                  "Nothing then forces each **local** matrix to be symmetric, even though the **global** one is "
                  "(background interpretation, guide p. 62)."])
        # ---------------- the fix
        self.header("3.4 The fix: one symmetric coupling spring (Eqs 3.26–3.29)")
        self.tag("thesis")
        e = VGroup(
            Tex_(r"k^{s}_c=0.5\,(k^s_{ch}+k^s_{cm})\quad(3.28),\qquad k^{b}_c=0.5\,(k^b_{ch}+k^b_{cm})\quad(3.29)",
                 size=34, color=GOLD),
            Tex_(r"K_M=\int_0^L\big[k^s_hz^2+k^s_m-2k^s_cz\big]dz+k^b_hL^2+k^b_m-2k^b_cL\quad(3.26)", size=32),
            Tex_(r"K_C=K_{CH}=K_{CM}=\int_0^L\big(k^s_c-k^s_hz\big)dz+k^b_c-k^b_hL\quad(3.27)", size=32),
        ).arrange(DOWN, buff=0.45).move_to([0, 1.0, 0])
        self.say("To guarantee symmetry in any soil profile, including one where G varies with depth, the model sets "
                 "k c h equal to k c m, for the skirt and the base, using one symmetric coupling spring each: simply "
                 "the average of the two measured ones. Equations 3.28 and 3.29.", Write(e[0]), run_time=3)
        self.say("Then Equations 3.7 to 3.9 become Equations 3.26 and 3.27.", Write(e[1]), Write(e[2]), run_time=3)
        pts = bullets(["**K_M unchanged:** it depends only on k_ch + k_cm, and 2k_c = k_ch + k_cm.",
                       "**K_C = average** of the old K_CH and K_CM (they differ only in their coupling spring).",
                       "Fig. 3.9: k_ch **dominates** both averages."], width_chars=60, size=24).next_to(e, DOWN,
                                                                                                         buff=0.5)
        self.say("What changes and what doesn't? K M is unchanged, because it depends on the coupling springs only "
                 "through their sum. Remember Section 4!", FadeIn(pts[0]))
        self.say("And K C becomes the average of the old K C H and K C M, because those two differ only in which "
                 "coupling spring they contain.", FadeIn(pts[1]))
        self.say("Comparing thesis Figure 3.9 with Figures 3.6 and 3.7 shows that k c h dominates both averages.",
                 FadeIn(pts[2]))
        self.clear_stage()
        self.board("Quick check of the new error (worked in the guide, p. 62)",
                   [(r"K_{CH}^{3DFE}=K_{CM}^{3DFE}\ \Rightarrow\ PD^{new}_i=\tfrac12\big(PD^{CH}_i+PD^{CM}_i\big)",
                     "Because the 3D values of K C H and K C M are equal, the new percentage difference at every "
                     "point is just the mean of the old two."),
                    (r"\text{Avg. diff}=\tfrac12(-0.98-6.50)=-3.74\%", "So the new average difference must be minus "
                     "0.98 minus 6.50, over two: minus 3.74 percent. Exactly the value in Table 3.5."),
                    (r"\mathrm{RMSPE}=5.49\%\ \ (\text{below both }6.47\text{ and }7.89)", "And the RMSPE, 5.49 percent, "
                     "is lower than both old values, because the two old errors partly cancel.")],
                   kind="worked")
        self.board("Our own numbers for L/D = 0.5, ν = 0.2 (from Section 13)",
                   [(r"K_{CH}\approx-1.70,\quad K_{CM}\approx-1.48", "Back to our hand calculation: K C H was about "
                     "minus 1.70 and K C M about minus 1.48."),
                    (r"K_C=\tfrac12(-1.70-1.48)\approx-1.59", "With the fix, K C is their average: about minus 1.59."),
                    (r"\text{3DFE: }-1.63\ \Rightarrow\ \text{about }2\%\ \text{low}", "Against minus 1.63 from 3D. "
                     "About two percent, and now symmetric.")],
                   kind="worked")
        self.check("After averaging the local coupling springs, what happens to K_M?",
                   options=["It drops by half", "It does not change", "It doubles", "It becomes symmetric"],
                   correct=1,
                   explanation=["It doesn't change. K M sees the couplings only as k c h plus k c m, and two k c "
                                "equals exactly that sum."])
        self.recap(["Strain energy ⇒ K_ij = ∂²U/∂S_i∂S_j = K_ji: the matrix is symmetric.",
                    "Closed loop: net work = (K_CH − K_CM) a b, so K_CH must equal K_CM.",
                    "The mismatch comes from local k_ch ≠ k_cm: a limit of the Winkler idea.",
                    "Fix: k_c = average (Eqs 3.28–3.29); K_M unchanged, K_C = average; RMSPE 5.49%."],
                   next_up="How oxCaisson-LE compares with the earlier models.")


# =====================================================================================
class S16_Comparison(C3Base):
    SECTION = "3.4 Comparison with earlier models (Table 3.5)"

    def construct(self):
        self.hook("An error of 67 percent in rocking stiffness. Which model, and why?",
                  ["Let's see how the new model stacks up.",
                   "One of the earlier models gets the rocking stiffness wrong by about sixty-seven percent, "
                   "typically.",
                   "Which one? And what single feature of its springs caused it?"])
        self.section("Section 16", "Comparison with earlier models", "thesis Section 3.4.1 · Table 3.5 · Figs "
                     "3.10–3.11 · guide pages 62 to 63")
        self.objectives(["Read thesis Table 3.5.",
                         "Explain the Gerolymos & Gazetas K_M error.",
                         "Connect the springs to p-y curves for long piles and to Kraft et al. (1981)."])
        self.header("3.4 Table 3.5: errors relative to 3DFE (earlier models shown for L/D ≥ 0.5)")
        self.tag("thesis")
        rows = table([["Prediction ÷ 3DFE", "Avg. diff (%)", "RMSPE (%)"],
                      ["K_C, oxCaisson-LE", "−3.74", "5.49"],
                      ["K_C, Gerolymos & Gazetas", "6.10", "9.41"],
                      ["K_C, Varun et al.", "1.00", "10.77"],
                      ["K_H, oxCaisson-LE", "−0.37", "2.62"],
                      ["K_H, Gerolymos & Gazetas", "0.85", "5.10"],
                      ["K_H, Varun et al.", "−1.28", "8.97"],
                      ["K_M, oxCaisson-LE", "−3.96", "5.43"],
                      ["K_M, Gerolymos & Gazetas", "**30.90**", "**67.41**"],
                      ["K_M, Varun et al.", "7.09", "11.43"]],
                     [4.6, 2.4, 2.2], size=20).move_to([-2.4, -0.1, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's thesis Table 3.5. The earlier models are shown only for their calibrated range, L over D "
                 "of 0.5 and above. And for all the symmetric models, K C is one number.")
        self.say("oxCaisson-LE has the lowest RMSPE in every row. But remember the earlier models were calibrated for "
                 "solid caissons without skirts, so higher errors are expected.")
        pts = bullets(["**K_H:** earlier models reasonable (RMSPE 5.10%, 8.97%).",
                       "**K_M:** Varun et al. satisfactory (11.43%).",
                       "**Gerolymos & Gazetas over-predict K_M badly**, especially at L/D = 0.5: their "
                       "**k_m(skirt) → ∞ as L/D → 0** (Fig. 3.11b)."],
                      width_chars=34, size=22).move_to([3.6, 0.0, 0])
        self.say("For K H, the earlier models are reasonable: RMSPE of 5.10 and 8.97 percent. Varun and colleagues "
                 "are satisfactory for K M too, at 11.43.", FadeIn(pts[0]), FadeIn(pts[1]))
        self.say("But Gerolymos and Gazetas over-predict K M badly, an RMSPE of 67 percent, especially at L over D "
                 "of 0.5. The reason: their skirt rocking spring tends to infinity as L over D tends to zero.",
                 FadeIn(pts[2]))
        self.clear_stage()
        self.why("Why is a spring that blows up as L/D → 0 so harmful near L/D = 0.5?",
                 ["A spring per metre that grows without bound for short skirts is **far too stiff** for the shorter "
                  "caissons in the range.",
                  "Short skirts are exactly where real suction caissons live (L/D around 0.5 to 1).",
                  "So the error is largest **where the model is most used** (our interpretation of guide p. 63)."])
        self.header("3.4 Three links to wider practice (guide p. 63)")
        self.tag("thesis")
        items = bullets(["**Long piles:** the springs' sensitivity to L/D shrinks as L/D grows; for L/D ≫ 2 they are "
                         "likely nearly independent of L/D, agreeing with the p-y curves for long, flexible "
                         "monopiles, which ignore pile length (API 2002; DNV 2013).",
                         "**Kraft et al. (1981):** base axial reaction of a long pile ≈ **half** the rigid-punch "
                         "solution. Check: plateau factor of Eq. 3.20 = 1 − (5 − 5.5ν)/(9 − 9.5ν) = **0.44 to "
                         "0.47** for ν = 0 to 0.49.",
                         "**Short monopiles** (0.5 ≤ L/D ≤ 2), as plugged open-ended piles: the same springs apply "
                         "(extra 3DFE not shown in the thesis). The lid has negligible effect for elastic soil with no "
                         "separation."],
                        width_chars=70, size=23)
        for i, ln in enumerate(["First, long piles. The springs' sensitivity to L over D shrinks as L over D grows, so "
                                "for much longer skirts they're likely nearly independent of L over D. That agrees "
                                "with the p-y design curves for long flexible monopiles, which ignore pile length.",
                                "Second, Kraft and colleagues, 1981, take the base axial reaction of a long pile as "
                                "half the elastic rigid-punch value. The guide checks this: the plateau factor of "
                                "Equation 3.20 is 0.44 to 0.47 across the Poisson's ratios. Close to one half!",
                                "Third, the same springs apply to short monopiles, treated as plugged open-ended "
                                "piles. Extra 3D analyses, not shown in the thesis, confirmed this. The lid has a "
                                "negligible effect on the soil outside the skirt or at the base, as long as the soil "
                                "is elastic and can't separate."]):
            self.say(ln, FadeIn(items[i], shift=RIGHT * 0.2))
        note = src("Guide note: the thesis cites Fig. 3.6a for the Kraft agreement; Fig. 3.7a (base axial spring) is "
                   "probably meant.").to_edge(DOWN, buff=1.35)
        self.say("A small note from the guide: the thesis cites Figure 3.6a for the Kraft agreement, but that shows "
                 "the skirt spring. The base axial spring is in Figure 3.7a, which is probably what's meant.",
                 FadeIn(note))
        self.clear_stage()
        self.check("Which earlier model has a skirt rocking spring that tends to infinity as L/D → 0?",
                   options=["Varun et al. (2009)", "Gerolymos & Gazetas (2006c)", "PISA", "Doherty et al. (2005)"],
                   correct=1,
                   explanation=["Gerolymos and Gazetas, which is why their K M is badly over-predicted near L over "
                                "D of 0.5."])
        self.recap(["oxCaisson-LE has the lowest RMSPE for K_C, K_H and K_M (Table 3.5).",
                    "Gerolymos & Gazetas K_M RMSPE 67.41%: k_m(skirt) → ∞ as L/D → 0.",
                    "Springs flatten with L/D, like length-independent p-y curves for long piles.",
                    "Base axial plateau ≈ 0.44–0.47 of the surface value, close to Kraft's one half."],
                   next_up="Why back-calculated springs can tell the wrong story.")


# =====================================================================================
class S17_BackCalculation(C3Base):
    SECTION = "3.4 Eq. 3.30: why back-calculated springs mislead"

    def construct(self):
        self.hook("Two sets of springs, identical global stiffness. Can one of them be wrong?",
                  ["The final lesson of the chapter, and maybe the most important.",
                   "Imagine two sets of springs that give exactly the same global stiffness. Can one of them still be "
                   "wrong?",
                   "Absolutely. And it can even invent physics that isn't there."])
        self.section("Section 17", "Why back-calculated springs mislead", "thesis Eq. 3.30 · Figs 3.11–3.12 · guide "
                     "pages 63 to 64")
        self.objectives(["Describe the spurious “trench effect”.",
                         "Derive Eq. 3.30 and show its solution is unique.",
                         "State the lesson: get the location of the resistance right."])
        self.header("3.4 Two back-calculations, two answers (thesis Fig. 3.11)")
        self.tag("thesis")
        pts = bullets(["True k_h(skirt) and k_m(skirt) (Eqs 3.14, 3.16, ν = 0.2) compared with **Novak et al. "
                       "(1978)** plane strain and the earlier models.",
                       "Gerolymos & Gazetas and Varun et al. back-calculated **vastly different k_m(skirt)**, using "
                       "the **same** four-spring framework.",
                       "Novak's plane-strain solution matches the true k_m **better** than Varun's back-calculation.",
                       "Varun et al. found k_m(skirt) and k_h(base) **rising** with L/D (a “**trench effect**”); the "
                       "true reactions (Figs 3.6d, 3.7c) show **no such rise**."],
                      width_chars=66, size=23)
        for i, ln in enumerate(["The true lateral and rocking skirt springs were compared with the plane-strain "
                                "solution of Novak and colleagues, 1978, and with the earlier models.",
                                "Gerolymos and Gazetas, and Varun and colleagues, back-calculated vastly different "
                                "skirt rocking springs, even though they used the same four-spring framework.",
                                "In fact Novak's simple plane-strain solution matches the true spring better than "
                                "Varun's back-calculated value.",
                                "And Varun and colleagues found two springs rising with L over D, and gave it a name: "
                                "a trench effect. The true reactions show no such rise. A spurious conclusion, "
                                "straight from back-calculation."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Eq. 3.30: back-calculating the coupling springs",
                   [(r"\text{known: } K_M,\ K_C\ (\text{3DFE}),\ \ \text{unknown: } k^s_c,\ k^b_c\ (\text{constant})",
                     "To show the risk, the thesis back-calculates the two coupling springs as if only the global K M "
                     "and K C were known. Two equations, two unknowns, with the assumption that the skirt coupling is "
                     "constant with depth."),
                    (r"\int_0^L z^2dz=\tfrac{L^3}{3},\quad \int_0^L z\,dz=\tfrac{L^2}{2},\quad \int_0^L 2k_c(-z)\,dz=-k_cL^2",
                     "The integrals come straight from constant springs: L cubed over three, L squared over two, and "
                     "minus k c L squared."),
                    (r"\begin{pmatrix}K_M-k^s_h\frac{L^3}{3}-k^s_mL-k^b_hL^2-k^b_m\\ K_C+k^s_h\frac{L^2}{2}+k^b_hL\end{pmatrix}"
                     r"=\begin{pmatrix}-L^2&-2L\\ L&1\end{pmatrix}\begin{pmatrix}k^s_c\\ k^b_c\end{pmatrix}",
                     "Putting the known springs on the left gives thesis Equation 3.30, a two by two linear system."),
                    (r"\det=-L^2\cdot1-(-2L)\cdot L=L^2\ \ne 0\ \ (L>0)", "Its determinant is minus L squared plus two L "
                     "squared, which is L squared. Not zero for any skirt, so the solution is unique.")],
                   intro="Here's the experiment. Thesis Equation 3.30, guide pages 63 to 64.", kind="thesis")
        self.header("3.4 Same global answer, wrong location (thesis Fig. 3.12)")
        self.tag("interpretation")
        left = spring_column(top=(-3.6, 2.3, 0), L=3.4, n=6, w=0.9, kh_color=ACCENT)
        right = spring_column(top=(3.0, 2.3, 0), L=3.4, n=6, w=0.9, kh_color=ACCENT)
        left[3].set_color(ORANGE)
        right[3].scale(1.8, about_point=right[3].get_top()).set_color(RED)
        right[2].set_opacity(0.4)
        lt = T("true springs", size=24, color=GREEN).next_to(left, DOWN, buff=0.25)
        rt = T("back-calculated", size=24, color=RED).next_to(right, DOWN, buff=0.25)
        self.play(FadeIn(left), FadeIn(lt), run_time=1.0)
        self.say("On the left, the true coupling springs: shared between the skirt and the base.")
        self.play(FadeIn(right), FadeIn(rt), run_time=1.0)
        self.say("On the right, the back-calculated ones. They give the base coupling a much larger share than the "
                 "true springs do. This is a schematic of what thesis Figure 3.12 shows.")
        eq = Tex_(r"K_M,\ K_C\ \text{reproduced exactly}", size=32, color=GOLD).move_to([0, -2.6, 0])
        self.say("And here's the sting: the back-calculated values reproduce K M and K C exactly. The global check "
                 "passes perfectly. Yet the coupling is in the wrong place.", Write(eq))
        self.clear_stage()
        self.why("If the global stiffness is exactly right, why care where the springs are?",
                 ["In **homogeneous** soil, errors in location cancel; the global check cannot see them.",
                  "In **layered** soil (Chapter 4), a spring placed in the wrong layer takes the wrong **G**, so "
                  "the global answer goes wrong too.",
                  "For a **flexible** skirt (Chapter 5), where the reaction acts changes how the skirt **bends**.",
                  "So **getting the location of the resistance right matters** (guide p. 64)."])
        self.header("3.4 The lesson")
        self.tag("thesis")
        box = self.box("thesis", "Back-calculated springs are **artificial constructs** that change with the model's "
                       "assumptions; they are **not obtained from the governing physics**. Averaging the true local "
                       "coupling springs (Eqs 3.28–3.29) is not ideal, but it agrees **better** with the true values "
                       "than back-calculation does (Fig. 3.9b against Figs 3.7e,f).", width_chars=60, size=26)
        self.play(FadeIn(box), run_time=1.0)
        self.say("The lesson, in the thesis's own spirit: back-calculated springs are artificial constructs that "
                 "change with the model's assumptions. They're not obtained from the governing physics.")
        self.say("Taking the average of the true local coupling springs isn't ideal either. But it agrees better with "
                 "the true values than back-calculation does.")
        self.clear_stage()
        self.check("Why does Eq. 3.30 have exactly one solution for any skirt?",
                   options=["Because K_M is positive", "Because its determinant is L², which is non-zero for L > 0",
                            "Because the soil is homogeneous", "Because k_c is averaged"],
                   correct=1,
                   explanation=["The determinant of the two by two matrix is L squared, so for any skirt longer "
                                "than zero it's invertible. A unique answer, but unique only given the constant-spring "
                                "assumption."])
        self.recap(["Same framework, vastly different back-calculated k_m(skirt).",
                    "Varun et al.'s “trench effect” does not appear in the true reactions.",
                    "Eq 3.30: 2×2 system, determinant L², unique solution for constant k_c.",
                    "It reproduces K_M and K_C exactly but over-loads the base coupling.",
                    "Lesson: get the location of the resistance right; it matters for layers and bending."],
                   next_up="Strengths, limits, and the whole chapter in ten points.")


# =====================================================================================
class S18_Summary(C3Base):
    SECTION = "Chapter 3 summary"

    def construct(self):
        self.hook("36 hours against one second. What's the catch?",
                  ["We're nearly at the end of Chapter 3.",
                   "We've built a model that matches 36 hours of 3D analysis in under a second.",
                   "So what's the catch? Every good engineer asks that. Let's be honest about it."])
        self.section("Section 18", "Strengths, limits and summary", "thesis Section 3.4.2 · guide pages 64 to 65")
        self.header("3.4 Strengths and limits (Section 3.4.2)")
        self.tag("thesis")
        g = VGroup(
            self.box("thesis", "**Speed with accuracy.** 3DFE took **36 hours** for the 144 analyses behind Fig. 3.8 "
                     "(6 skirt lengths × 6 Poisson's ratios × 4 modes); oxCaisson-LE took **under a second** in "
                     "total. Rapid design turnover, e.g. optimising a large foundation layout.", width_chars=36,
                     size=22, title="Strength"),
            self.box("interpretation", "**Validated only for homogeneous elastic soil.** Real profiles are usually "
                     "non-homogeneous or layered. oxCaisson-LE **can** be run with such inputs, but its **accuracy "
                     "there is unproven**: that is Chapter 4.", width_chars=36, size=22, title="Limit"),
        ).arrange(RIGHT, buff=0.5, aligned_edge=UP).move_to([0, 0.2, 0])
        self.play(FadeIn(g[0]), run_time=0.8)
        self.say("The strength: speed with accuracy. The 3D model took thirty-six hours to run the 144 analyses "
                 "behind thesis Figure 3.8. That's six skirt lengths, times six Poisson's ratios, times four "
                 "displacement modes. oxCaisson-LE took under a second in total.")
        self.say("That allows rapid design turnover for time-critical tasks, such as optimising a large foundation "
                 "layout.")
        self.play(FadeIn(g[1]), run_time=0.8)
        self.say("The catch: it was validated only for homogeneous elastic soil. Real soil profiles are usually "
                 "non-homogeneous or layered. You can run oxCaisson-LE with such inputs, but its accuracy there is "
                 "unproven. And remember the warning signs we collected: shallow springs over-counted, deep springs "
                 "under-counted. Chapter 4 tackles exactly this.")
        self.clear_stage()
        pts = ["Eq 3.1: 6×6 stiffness with K_V, K_Q, K_H, K_M and K_C; K_C negative because RP is above the soil "
               "resistance.",
               "Eqs 3.4–3.9: global = skirt springs integrated + base spring; K_M adds k_h z² lever-arm terms.",
               "3DFE: rigid caisson, 100 D domain, L/D 0–2, ν 0–0.49, four modes; within 3.2% of Doherty et al.",
               "Springs from contact nodal forces, ring by ring; ∂p/∂s = ∂p/∂S · J⁻¹ (Eq. 3.10).",
               "Thickness ≤ 0.81% effect; local coupling exists; constant springs except linear k_ch; fall then "
               "plateau.",
               "ĥ₁ fits all six skirt springs; ĥ₂ and ĥ₃, anchored on Table 3.3, fit the base springs.",
               "RMSPE: K_V 2.06%, K_Q 0.9%, K_H 2.62%, K_M 5.43%, K_CH 6.47%, K_CM 7.89%.",
               "Energy ⇒ K_CH = K_CM; averaging the couplings leaves K_M unchanged, K_C RMSPE 5.49%.",
               "Back-calculated models do worse (G&G K_M 67.41%) and can misplace resistance (Eq. 3.30).",
               "Under a second against 36 hours, but validated only for homogeneous soil (Chapter 4 next)."]
        self.header("Chapter 3 in ten points (guide pp. 64–65)")
        self.tag("thesis")
        for half in (pts[:5], pts[5:]):
            lst = bullets(half, width_chars=78, size=23)
            self.play(FadeIn(lst, lag_ratio=0.2), run_time=1.5)
            for p in half:
                self.say(p.replace("K_", "K ").replace("k_", "k ").replace("≤", "at most").replace("⇒", "so"))
            self.play(FadeOut(lst), run_time=0.5)
        self.check("Why does a horizontal force at RP also rotate the caisson?",
                   explanation=["RP is at the lid, while the soil resisting the push acts lower down, along the skirt "
                                "and under the base. The force and the resistance form a moment, so sliding and "
                                "rocking are coupled through K C."])
        self.check("Why does a deep lateral spring matter more for K_M than for K_H?",
                   explanation=["In K H each lateral spring counts once, but in K M it is multiplied by its lever arm "
                                "squared, z squared. For constant springs the skirt adds k h L cubed over three to "
                                "K M."])
        self.check("Why is the change of variables of Eq. 3.10 needed?",
                   explanation=["Each 3D run moves RP, so it gives d p by d S, where a slice's reaction mixes several "
                                "springs, because a rotation also slides the deeper slices. Multiplying by J inverse "
                                "separates them into the local springs d p by d s."])
        self.check("Why must K_CH equal K_CM, and how is this enforced without spoiling K_M?",
                   explanation=["With a strain energy the stiffness matrix is symmetric; otherwise a closed loading "
                                "cycle would create or lose work. The local coupling springs are replaced by their "
                                "average, and since K M depends only on k c h plus k c m, it is unchanged."])
        self.check("What is risky about back-calculated springs?",
                   explanation=["Many spring sets reproduce the same global stiffness, so the chosen set depends on "
                                "assumptions, not physics. Such springs can misplace the resistance, as in Equation "
                                "3.30 and Varun and colleagues' trench effect."])
        self.matters("For a fatigue check of an offshore wind turbine, the foundation's elastic stiffness sets the "
                     "natural frequency. oxCaisson-LE gives all six stiffnesses of a caisson in under a second, so "
                     "frequency checks can be repeated for every turbine position and every soil scenario.")
        self.recap(["Stiffness matrix, local springs and how they add up (Eqs 3.1–3.9).",
                    "Springs measured directly from 3DFE and converted with J⁻¹ (Eq. 3.10).",
                    "Simple fitted formulas, anchored on classical solutions (Eqs 3.11–3.25).",
                    "Energy symmetry and the averaged coupling (Eqs 3.26–3.29).",
                    "Back-calculation misleads (Eq. 3.30); homogeneous soil only, so far."],
                   next_up="Chapter 4: soil whose stiffness changes with depth, and layered soil.")
