"""Part I, Chapter 8 (scenes 18-21): Example 1 (the Chapter 7 footing and caisson, Eqs 8.24-8.25, Tables 8.1-8.3),
Example 2 (Model B made globally convex, Tables 8.4-8.6), the certificates (Eqs 8.26-8.27) and the summary.

Source: guide pp. 135-142 (thesis Sections 8.7-8.8). Every number on screen is recomputed in ch08_common.py from the
thesis tables; the worked uses of the fitted formulas, the symmetry watch-out and the f_obj scaling are the guide's
own worked additions, marked as such."""
from ch08_common import *  # noqa: F401,F403


def _hm_curve(ax, fun, V, deg, color, width=3):
    pts = hm_section(fun, V, deg, n=240)
    return poly_from_points(ax, pts, color=color, width=width)


# =====================================================================================
class S18_Example1(C8Base):
    SECTION = "8.7 Example 1: the Chapter 7 footing and caisson (Eqs 8.24-8.25, Tables 8.1-8.3)"

    def construct(self):
        self.hook("Remember the footing and the caisson from Chapter 7? Time to give them a formula each.",
                  ["Hundreds of finite element points, two very different shapes.",
                   "Same five steps for both. No hand-crafting.",
                   "Let's see if the recipe really is a recipe."])
        self.section("Section 18", "Example 1: the Chapter 7 envelopes",
                     "thesis Section 8.7.1 · Eqs 8.24–8.25 · Tables 8.1–8.3 · guide pp. 135–137")
        self.header("8.7 · Step 1: the data (guide p. 135)")
        self.tag("thesis")
        s1 = bullets(["data: **sequential swipe** results for the VHM envelopes of Chapter 7",
                      "swipe test: drive to failure in one direction, then **swipe** in another displacement "
                      "direction, so the load path **traces the envelope**",
                      "capacities symmetric (χ₀₋ = −χ₀): centroid **[0, 0, 0]**, reach **[V₀, H₀, M₀]**, so **χ̄ = χ̃**",
                      "two datasets (surface, caisson); rounded to **2 decimals**, duplicates removed"],
                     width_chars=62, size=26)
        for i, b in enumerate(s1):
            self.say(["Thesis Section 8.7 applies the recipe to two envelopes of very different shapes. First, the "
                      "surface footing and the suction caisson analysed in Chapter 7. The data are the sequential "
                      "swipe results for their V H M envelopes.",
                      "A reminder: a sequential swipe test first drives the foundation to failure in one direction, "
                      "then swipes it in another displacement direction, so that the load path traces the envelope.",
                      "In these examples the capacities are symmetric, so the centroid is zero load and the reaches are "
                      "the uniaxial capacities. Standardised loads are just the normalised loads.",
                      "Two datasets, one per foundation. Values rounded to two decimals and duplicate rows removed, "
                      "to speed up the optimisation."][i], FadeIn(b))
        self.clear_stage()
        self.header("8.7 · Step 2: two forms, Eqs 8.24–8.25 (guide p. 135)")
        self.tag("thesis")
        e24 = MathTex(r"f_4=\bar H^4a_1+\bar H^3\bar Ma_2+\bar H^2\bar M^2a_3+\bar H\bar M^3a_4+\bar M^4a_5"
                      r"+\bar H^3\bar Va_6+\dots+\bar V^4a_{15}\qquad(8.24)", font_size=34, color=INK
                      ).to_edge(UP, buff=1.3)
        e25 = MathTex(r"f_6=\bar H^6a_1+\bar H^5\bar Ma_2+\dots+\bar M^6a_7+\dots+\bar V^6a_{28}\qquad(8.25)",
                      font_size=34, color=INK).next_to(e24, DOWN, buff=0.4)
        self.play(Write(e24), run_time=1.6)
        self.say("Step two: two homogeneous forms in three variables. Equation 8.24, the quartic f four, with fifteen "
                 "terms, H to the four, H cubed M, and so on down to V to the four.")
        self.say("Equation 8.25, the sextic f six, with twenty eight terms.", Write(e25))
        cnt = table([["", "f₄", "f₆"], ["terms", "15", "28"], ["Step 3 fixes", "a₁ = a₅ = a₁₅ = 1",
                                                                "a₁ = a₇ = a₂₈ = 1"],
                     ["Step 4 removes", "a₆ a₇ a₈ a₉ a₁₃ a₁₄", "12 coefficients"], ["unknowns left", "6", "13"]],
                    [3.4, 4.2, 4.2], size=23).next_to(e25, DOWN, buff=0.5)
        self.say("Step three fixes the pure H, M and V terms to one. Step four: reversing horizontal load and moment "
                 "together is the same problem seen from the other side, so f of V, minus M, minus H equals f of V, "
                 "M, H. Terms with an odd combined power of H and M vanish. f four keeps six unknowns; f six keeps "
                 "thirteen.", FadeIn(cnt))
        self.clear_stage()
        self.header("8.7 · The reduced quartic (guide p. 135)")
        self.tag("thesis")
        red = MathTex(r"f_4=\bar H^4+a_2\bar H^3\bar M+a_3\bar H^2\bar M^2+a_4\bar H\bar M^3+\bar M^4"
                      r"+a_{10}\bar H^2\bar V^2+a_{11}\bar H\bar M\bar V^2+a_{12}\bar M^2\bar V^2+\bar V^4",
                      font_size=36, color=GOLD).to_edge(UP, buff=1.4)
        self.play(Write(red), run_time=1.8)
        self.say("After Steps three and four, f four reduces to this: six unknowns, a two, a three, a four, a ten, a "
                 "eleven, a twelve.")
        nt = self.box("illustration", "Total degree even, combined power of H̄ and M̄ even ⇒ **every surviving term has "
                      "an even power of V̄**. So the fitted envelope is **symmetric between compression and tension**, "
                      "which suits these symmetric-capacity data (worked in the guide).", width_chars=58, size=26
                      ).next_to(red, DOWN, buff=0.6)
        self.say("A note worked in the guide: the total degree is even and the combined power of H and M is even, so "
                 "every surviving term has an even power of V. The fitted envelopes are symmetric between "
                 "compression and tension, which suits these data.", FadeIn(nt))
        self.clear_stage()
        self.header("8.7 · Step 5: Tables 8.1 and 8.3 (guide p. 136)")
        self.tag("thesis")
        t81 = table([["", "a₂", "a₃", "a₄", "a₁₀", "a₁₁", "a₁₂"]] +
                    [[k] + [f"{TABLE_81[k][c]:g}" for c in ("a2", "a3", "a4", "a10", "a11", "a12")]
                     for k in ("Surface", "Caisson")], [2.2] + [1.45] * 6, size=24).to_edge(UP, buff=1.4)
        t83 = table([["Table 8.3: minimised f_obj", "f₄", "f₆"]] +
                    [[k, f"{TABLE_83[k][0]:g}", f"{TABLE_83[k][1]:g}"] for k in ("Surface", "Caisson")],
                    [5.2, 2.2, 2.2], size=24).next_to(t81, DOWN, buff=0.6)
        self.play(FadeIn(t81), run_time=0.8)
        self.say("Step five: the S O S program of Equation 8.23, solved with YALMIP and SeDuMi. Table 8.1 gives the "
                 "best fit coefficients of f four. For the surface footing: minus 0.36, 0.9, minus 1.43, 0.4, 0.84, "
                 "1.64. For the caisson: 3.55, 5.12, 3.51, 1.72, 3.59, 2.07.")
        self.say("Table 8.2, too long for one screen, lists the thirteen f six coefficients; they're in the notes. And "
                 "Table 8.3 gives the minimised objective values. Smaller is better: surface 36.96 for f four and "
                 "31.05 for f six; caisson 20.3 and 20.35.", FadeIn(t83))
        self.clear_stage()
        self.header("8.7 · HM sections of the fitted f₄ (Figs 8.3–8.5)")
        self.tag("illustration")
        grp = VGroup()
        for name, col in (("Surface", ACCENT), ("Caisson", ORANGE)):
            ax = plane_axes((-2.2, 2.2, 1), (-2.2, 2.2, 1), 4.6, 4.6, r"\bar H", r"\bar M", numbers=False)
            fun = (lambda tab: (lambda V, H, M: f4(tab, V, H, M)))(TABLE_81[name])
            secs = VGroup(*[_hm_curve(ax[0], fun, V, 4, interpolate_color(ManimColor(col), ManimColor(INK), k / 4), width=3)
                            for k, V in enumerate((0.0, 0.25, 0.5, 0.75))])
            lab = T(name, size=26, color=col).next_to(ax, UP, buff=0.1)
            grp.add(VGroup(ax, secs, lab))
        grp.arrange(RIGHT, buff=1.0).shift(DOWN * 0.3)
        key = MathTex(r"\bar V=0,\ 0.25,\ 0.5,\ 0.75\ (\text{outer to inner})", font_size=28, color=MUTED
                      ).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(grp[0][0]), FadeIn(grp[1][0]), FadeIn(grp[0][2]), FadeIn(grp[1][2]), FadeIn(key))
        self.say("Here are H M sections of the two fitted quartics, computed from Table 8.1, at V bar equals zero, a "
                 "quarter, a half and three quarters. Thesis Figures 8.3 to 8.5 compare such sections with the "
                 "finite element points.", Create(grp[0][1]), Create(grp[1][1]), run_time=3)
        self.say("The footing's sections are mildly tilted. The caisson's are long, thin and strongly tilted, as in "
                 "Chapter 7, because a skirted caisson resists a combination of H and M much better one way round "
                 "than the other. Both formulas are properly defined in all four quadrants.")
        self.say("The thesis reports that both approximate the finite element envelopes reasonably well, with a "
                 "slight under prediction of the caisson's V M envelope. f six fits the footing better; f four is "
                 "marginally better for the caisson, as Table 8.3 shows.")
        self.clear_stage()
        hs, hc = h_at_v(TABLE_81["Surface"], 0.5), h_at_v(TABLE_81["Caisson"], 0.5)
        self.board("Using the fitted formula: H̄ at V̄ = 0.5 (worked in the guide, p. 136)",
                   [(r"\bar V=0.5,\ \bar M=0:\quad \bar H^4+0.25\,a_{10}\bar H^2+0.0625-1=0",
                     "Put V bar equals a half and M bar equals zero into f four equals one. Only the H to the four, "
                     "the a ten term and V to the four survive."),
                    (r"u=\bar H^2:\ \ u^2+0.25a_{10}u-0.9375=0",
                     "Call H squared u. It's a quadratic in u."),
                    (rf"\text{{footing }}a_{{10}}=0.4:\ \bar H={hs:.3f}",
                     f"For the footing, a ten is 0.4, and the positive root gives H bar equals {hs:.3f}."),
                    (rf"\text{{caisson }}a_{{10}}=1.72:\ \bar H={hc:.3f}",
                     f"For the caisson, a ten is 1.72, giving {hc:.3f}. A bigger a ten pulls the envelope in at "
                     "mid V.")],
                   kind="worked")
        ps, ms, rps, rms = hm_diagonals(TABLE_81["Surface"])
        pc, mc, rpc, rmc = hm_diagonals(TABLE_81["Caisson"])
        self.board("The tilt at V̄ = 0, from the diagonals (worked in the guide, p. 136)",
                   [(r"\bar H=\bar M=t:\ f_4=t^4(2+a_2+a_3+a_4);\quad \bar H=-\bar M=t:\ f_4=t^4(2-a_2+a_3-a_4)",
                     "Along the diagonal H equals M equals t, f four is t to the four times two plus a two plus a "
                     "three plus a four. Along the other diagonal, the signs of a two and a four flip."),
                    (r"\text{reach}=\text{bracket}^{-1/4}",
                     "Setting f four to one, the envelope is reached at the bracket to the minus one quarter."),
                    (rf"\text{{footing: }}{ps:.2f},\ {ms:.2f}\ \Rightarrow\ {rps:.3f},\ {rms:.3f}",
                     f"For the footing the brackets are {ps:.2f} and {ms:.2f}, so the reaches are {rps:.3f} and "
                     f"{rms:.3f}. Mildly tilted."),
                    (rf"\text{{caisson: }}{pc:.2f},\ {mc:.2f}\ \Rightarrow\ {rpc:.3f},\ {rmc:.2f}",
                     f"For the caisson, {pc:.2f} and {mc:.2f}, giving {rpc:.3f} and {rmc:.2f}: a long, thin, strongly "
                     "tilted envelope, consistent with the plus or minus two axes of thesis Figure 8.4c.")],
                   kind="worked")
        lhs, rhs = euler_check(lambda V, H, M: f4(TABLE_81["Caisson"], V, H, M), (0.3, 0.4, -0.2), 4)
        self.board("A direct check of Eq. 8.16: Euler's theorem (worked in the guide, p. 137)",
                   [(r"f(t\vec x)=t^{2m}f(\vec x)", "A homogeneous f of degree two m satisfies f of t x equals t to the "
                                                    "two m, times f of x."),
                    (r"\frac{d}{dt}\Big|_{t=1}:\ \ \vec x\cdot\nabla f=2m\,f",
                     "Differentiate with respect to t at t equals one: x dot gradient f equals two m f. That's "
                     "Euler's theorem."),
                    (r"\text{on the envelope }f=1:\ \ \tilde{\vec P}\cdot\nabla f=4\ (f_4),\ 6\ (f_6)",
                     "Here the centroid is zero load, so on the envelope, load dot gradient is four for f four and "
                     "six for f six, at every point. Positive, so Equation 8.16 holds directly."),
                    (rf"\text{{numerical check: }}{lhs:.4f}\ \text{{vs}}\ 4f={rhs:.4f}",
                     "And a numerical check at a random point of the caisson quartic: both sides agree.")],
                   kind="worked")
        self.check("At V̄ = 0.5, M̄ = 0, why does the caisson have a SMALLER H̄ than the footing?",
                   ["its a₁₀ (H̄²V̄² coefficient) is larger: 1.72 vs 0.4", "its f_obj is smaller",
                    "it has more unknowns", "a₁₅ differs"], correct=0,
                   explanation=["H̄⁴ + 0.25a₁₀H̄² − 0.9375 = 0: a larger a₁₀ makes the positive root smaller "
                                "(0.881 vs 0.959)."])
        self.recap(["Example 1: f₄ (15 terms → 6 unknowns), f₆ (28 → 13); Tables 8.1–8.2.",
                    "f_obj (Table 8.3): footing 36.96 / 31.05; caisson 20.3 / 20.35.",
                    "Using f₄: H̄ = 0.959 / 0.881 at V̄ = 0.5; caisson diagonals 0.515 and 2.02.",
                    "Euler: P̃·∇f = 2m on the envelope, a direct check of Eq. 8.16."],
                   next_up="Example 2: rebuilding Model B.")


# =====================================================================================
class S19_Example2(C8Base):
    SECTION = "8.7 Example 2: Model B made globally convex (Tables 8.4-8.6)"

    def construct(self):
        self.hook("Model B: famous, well fitted, and NOT globally convex. Can we fix it without starting over?",
                  ["Feed the recipe Model B's own envelope as data.",
                   "Out comes a polynomial that looks like Model B…",
                   "…but is convex everywhere and has proper vertical tips. With one catch."])
        self.section("Section 19", "Example 2: Model B made globally convex",
                     "thesis Section 8.7.2 · Tables 8.4–8.6 · guide pp. 137–138")
        self.header("8.7 · Step 1: a shifted centroid (guide p. 137)")
        self.tag("thesis")
        s1 = bullets(["data generated from **Eq. 8.3**: VH and VM envelopes + HM sections at Ṽ = 0.125, 0.25, …, 0.875",
                      "centroid **[0.5, 0, 0]**, reach **[0.5, 0.995, 0.995]**: now **χ̄ ≠ χ̃**",
                      "V̄ = (Ṽ − 0.5)/0.5, H̄ = H̃/0.995, M̄ = M̃/0.995",
                      "so Ṽ = 0, 0.25, 1 become V̄ = −1, −0.5, 1"], width_chars=62, size=26).to_edge(UP, buff=1.3)
        for i, b in enumerate(s1):
            self.say(["The second example redefines Model B, Equation 8.3, within the framework. Envelope data were "
                      "generated from Equation 8.3 itself: the V H and V M envelopes, plus H M sections at V tilde "
                      "from 0.125 to 0.875 in steps of an eighth.",
                      "Unlike the first example, the centroid is shifted: half way along V, at 0.5, 0, 0. The reach is "
                      "0.5 along V and 0.995 along H and M.",
                      "So V bar is V tilde minus a half, over a half; H bar and M bar are divided by 0.995.",
                      "V tilde equals zero, a quarter and one become V bar equals minus one, minus a half and one."][i],
                     FadeIn(b))
        chk = self.box("worked", f"Checked in the guide: with Model B's constants, β̄ = {beta_bar():.3f} and Eq. 8.3 "
                       f"gives H̃ = {float(modelB_radius(0.5)):.4f} at Ṽ = 0.5, quoted as 0.995. The peak of exactly 1 "
                       f"is at Ṽ = β₁/(β₁ + β₂) = {v_star():.3f}, slightly left of the centroid.", width_chars=58,
                       size=25).next_to(s1, DOWN, buff=0.5)
        self.say("A check worked in the guide: with Model B's constants, beta bar is 3.116, and Equation 8.3 gives H "
                 "tilde equals 0.9958 at V tilde equals a half, quoted as 0.995. Model B's peak of exactly one is at "
                 "V tilde equals 0.464, slightly left of the centroid. Remember that; it matters soon.", FadeIn(chk))
        self.clear_stage()
        self.header("8.7 · Tables 8.4–8.6 (guide p. 137)")
        self.tag("thesis")
        t84 = table([["Table 8.4 (f₄)", "a₂", "a₃", "a₄", "a₁₀", "a₁₁", "a₁₂"],
                     ["Model B"] + [f"{TABLE_84[c]:g}" for c in ("a2", "a3", "a4", "a10", "a11", "a12")]],
                    [3.0] + [1.4] * 6, size=24).to_edge(UP, buff=1.3)
        t85 = table([["Table 8.5 (f₆)", "value", "mirror partner"],
                     ["a₂ / a₆", "−1.35 / −1.35", "swap H̄, M̄"], ["a₃ / a₅", "3.59 / 3.59", "swap H̄, M̄"],
                     ["a₁₄ / a₁₈", "3.56 / 3.56", "swap H̄, M̄"], ["a₁₅ / a₁₇", "−4.94 / −4.94", "swap H̄, M̄"],
                     ["a₂₃ / a₂₅", "7.37 / 7.37", "swap H̄, M̄"],
                     ["a₄, a₁₆, a₂₄", "−2.74, 8.94, −6.59", "themselves"]], [3.2, 4.4, 3.4], size=22
                    ).next_to(t84, DOWN, buff=0.4)
        t86 = MathTex(r"\text{Table 8.6: } f_{\rm obj}=8.23\ (f_4),\ \ 11.22\ (f_6)", font_size=34, color=GOLD
                      ).next_to(t85, DOWN, buff=0.35)
        self.play(FadeIn(t84), run_time=0.8)
        self.say("Steps two to five are exactly as before. Table 8.4: f four's coefficients for Model B. Minus 0.86, "
                 "2, minus 0.86, 3.48, minus 2.93, 3.48.")
        self.say("Table 8.5: f six's thirteen coefficients, grouped here with their mirror partners, the coefficient "
                 "you get by swapping H and M.", FadeIn(t85))
        self.say("And Table 8.6: the minimised objective is 8.23 for f four and 11.22 for f six. So f four agrees "
                 "better with Model B.", Write(t86))
        self.clear_stage()
        self.why("Why do the coefficients come out MIRROR-symmetric (a₁₀ = a₁₂, a₂ = a₄)?",
                 ["Model B treats **H̃ and M̃ alike**: swap them and Eq. 8.3 is unchanged.",
                  "So the data are symmetric under H̄ ↔ M̄,",
                  "and a least-squares fit to symmetric data, with a convex objective and convex constraint, has a "
                  "**symmetric best answer**.",
                  "The optimiser found that **without being told**."],
                 kind="BUT WHY?")
        self.header("8.7 · VH section: Model B vs f₄ (Fig. 8.6)")
        self.tag("illustration")
        ax = plane_axes((-0.1, 1.1, 0.25), (-1.2, 1.2, 0.5), 9.0, 5.0, r"\tilde V", r"\tilde H"
                        ).shift(DOWN * 0.3)
        Vs = np.linspace(0, 1, 201)
        mb = curve(ax[0], np.r_[Vs, Vs[::-1]], np.r_[modelB_radius(Vs), -modelB_radius(Vs)[::-1]], color=ORANGE,
                   width=4)
        fb = lambda V, H, M: f4(TABLE_84, V, H, M)  # noqa: E731
        pts = vh_section(fb, n=241)
        f4pts = np.c_[0.5 + 0.5 * pts[:, 0], 0.995 * pts[:, 1]]
        fit = poly_from_points(ax[0], f4pts, color=ACCENT, width=4)
        leg = VGroup(T("Model B (Eq. 8.3)", size=24, color=ORANGE), T("f₄, Table 8.4", size=24, color=ACCENT)
                     ).arrange(DOWN, aligned_edge=LEFT).to_corner(UR, buff=0.8)
        self.play(FadeIn(ax), FadeIn(leg), run_time=0.8)
        self.say("Here's the V H section. Model B in orange,", Create(mb), run_time=1.5)
        self.say("and the fitted quartic, mapped back from standardised loads, in blue. A reasonable approximation, "
                 "as the thesis reports. But look at the ends.", Create(fit), run_time=1.8)
        self.say("At V tilde equals zero and one, the quartic's ends are more rounded than Model B's, and the "
                 "gradient there points straight along the V axis.")
        self.clear_stage()
        self.board("Why the tips have vertical normals (worked in the guide, p. 138)",
                   [(r"\text{every term except }\bar V^4\text{ has }\bar H,\bar M\text{ to combined power}\ge2",
                     "After Step 4, every term except V to the four contains H and M to a combined power of at least "
                     "two."),
                    (r"\Rightarrow\ \partial f_4/\partial\bar H=\partial f_4/\partial\bar M=0\ \text{on the }\bar V"
                     r"\text{ axis}", "So its derivatives with respect to H and M vanish on the V axis."),
                    (r"\nabla f_4=(4\bar V^3,0,0)\ne\vec 0\ \text{at }\bar V=\pm1",
                     "There the gradient is four V cubed, zero, zero: pointing along the axis, and non zero at the "
                     "tips."),
                    (r"\text{associated flow: pure }V\Rightarrow\text{purely vertical plastic displacement}",
                     "With associated flow, pure vertical loading gives purely vertical plastic displacement. That's "
                     "physically right, and it took much effort to achieve with Model B, Martin 1994. Model B's "
                     "gradient vanishes at the tip, and Equation 8.5's is undefined on the axis.")],
                   kind="worked")
        mb25, f425, f625 = modelB_vs_f4(0.25)
        mb75, f475, f675 = modelB_vs_f4(0.75)
        self.header("8.7 · Watch out: forced symmetry (worked in the guide, p. 138)")
        self.tag("worked")
        tb = table([["M̃ = 0", "Ṽ = 0.25", "Ṽ = 0.75"], ["Model B", f"{mb25:.3f}", f"{mb75:.3f}"],
                    ["f₄ (Table 8.4)", f"{f425:.3f}", f"{f475:.3f}"], ["f₆ (Table 8.5)", f"{f625:.3f}", f"{f675:.3f}"]],
                   [4.0, 3.0, 3.0], size=26).to_edge(UP, buff=1.4)
        self.play(FadeIn(tb), run_time=0.8)
        self.say(f"Now the catch. A homogeneous envelope is point symmetric about its centroid, and after Step 4 it's "
                 f"symmetric in V bar too. So f four and f six are necessarily symmetric about V tilde equals a half. "
                 f"Model B isn't, because beta one isn't beta two.")
        self.say(f"With M equal to zero, Model B's horizontal capacity is {mb25:.3f} at V tilde equals a quarter, but "
                 f"{mb75:.3f} at three quarters. f four gives {f425:.3f} at both, and f six {f625:.3f} at both, "
                 "splitting the difference.")
        fx = self.box("idea", "No choice of centroid avoids this. A **non-homogeneous** SOS-convex polynomial, which the "
                      "theory allows, would. Step 3 then becomes **linear equality constraints** instead of "
                      "coefficients fixed at 1.", width_chars=56, size=26).next_to(tb, DOWN, buff=0.6)
        self.say("No choice of centroid avoids this. A non homogeneous S O S convex polynomial, which the theory "
                 "allows, would; Step 3 then becomes a set of linear equality constraints instead of coefficients "
                 "fixed at one.", FadeIn(fx))
        self.check("Why can't f₄ reproduce Model B's 0.838 at Ṽ = 0.25 and 0.737 at Ṽ = 0.75?",
                   ["too few data points", "a homogeneous form is point-symmetric about the centroid Ṽ = 0.5",
                    "the SOS constraint is too strict", "the solver stopped early"], correct=1,
                   explanation=["f(−x̄) = f(x̄) and, after Step 4, even powers of V̄ only: the envelope must be the "
                                "same at V̄ = ±0.5. Model B's peak sits at Ṽ = 0.464, not 0.5."])
        self.recap(["Centroid [0.5, 0, 0], reach [0.5, 0.995, 0.995].",
                    "Tables 8.4–8.5: mirror-symmetric in H̄, M̄ without being told; f_obj 8.23 (f₄), 11.22 (f₆).",
                    "Tips: ∇f₄ = (4V̄³, 0, 0), vertical plastic flow under pure V.",
                    "Catch: forced symmetry about Ṽ = 0.5 (0.788 at both ends vs 0.838 / 0.737)."],
                   next_up="Is higher degree better? And the proofs by squares.")


# =====================================================================================
class S20_Certificates(C8Base):
    SECTION = "8.7.3 Higher degree isn't always better; proof by squares (Eqs 8.26-8.27)"

    def construct(self):
        self.hook("Twenty-eight knobs lost to fifteen. How?",
                  ["f₆ has almost twice the coefficients of f₄, yet fits the caisson and Model B worse.",
                   "In ordinary curve fitting, more terms never hurt.",
                   "Homogeneous polynomials play by different rules."])
        self.section("Section 20", "Degree, fairness, and certificates",
                     "thesis Section 8.7.3 · Eqs 8.26–8.27 · guide pp. 138–140")
        self.header("8.7.3 · Higher degree is not automatically better (guide p. 138)")
        self.tag("thesis")
        tx = bullets(["general polynomials: a lower degree is a special case of a higher one (**set extras to zero**)",
                      "homogeneous polynomials: **no lower-degree terms allowed**",
                      "so a degree-6 form can't in general reproduce a quartic envelope",
                      "thesis advice: **try a lower degree first** in Step 2"], width_chars=62, size=27
                     ).to_edge(UP, buff=1.3)
        for i, b in enumerate(tx):
            self.say(["A key observation: f six beats f four for the footing, but the opposite for the caisson. That "
                      "seems odd from one dimensional curve fitting, where a lower degree polynomial is always a "
                      "special case of a higher degree one: just set the extra coefficients to zero.",
                      "But a homogeneous polynomial can't contain lower degree terms.",
                      "So a degree six homogeneous form can't, in general, reproduce a quartic envelope.",
                      "The thesis's advice: in Step 2, try a lower degree before going higher."][i], FadeIn(b))
        cor = self.box("worked", "**Correction** to the thesis's example (worked in the guide): the circle x² + y² = 1 "
                       "**can** be written as the quartic (x² + y²)² = 1. The trick works whenever the higher degree is "
                       "a **multiple**. For 4 → 6 it isn't: a sextic equal to 1 on the envelope of f₄ would have to be "
                       "**f₄^(3/2)**, generally not a polynomial. E.g. x⁴ + y⁴ = 1 has no degree-6 homogeneous form.",
                       width_chars=60, size=24).next_to(tx, DOWN, buff=0.4)
        self.say("The thesis illustrates this with the unit circle, saying it can't be represented by a degree four "
                 "homogeneous polynomial. The guide corrects that: x squared plus y squared, all squared, equals one, "
                 "is a quartic whose level set is exactly the circle. That trick works whenever the higher degree is "
                 "a multiple of the lower.", FadeIn(cor))
        self.say("For four to six it isn't a multiple. By homogeneity along each ray, a sextic equal to one on f "
                 "four's envelope would have to equal f four to the three halves everywhere, generally not a "
                 "polynomial. So x to the four plus y to the four equals one has no degree six homogeneous form. The "
                 "conclusion stands.")
        self.clear_stage()
        self.board("Comparing f_obj across degrees (worked in the guide, rough estimate)",
                   [(r"f\big((1+\varepsilon)\vec u\big)=(1+\varepsilon)^{2m}\approx1+2m\varepsilon",
                     "A data row a small fraction epsilon outside the fitted envelope, along the ray from the centroid, "
                     "has f equal to one plus epsilon, to the two m, roughly one plus two m epsilon."),
                    (r"\text{residual}\approx2m\varepsilon\ \Rightarrow\ f_{\rm obj}\propto(2m)^2",
                     "So the residual is about two m epsilon, and its square scales with two m squared."),
                    (r"(6/4)^2=2.25", "The same geometric misfit costs 2.25 times more in f objective for f six than "
                                      "for f four."),
                    (r"\sqrt{f_{\rm obj}}/2m:\ \ f_6/f_4\approx0.61,\ 0.67,\ 0.78",
                     "Dividing root f objective by two m as a rough correction makes f six's misfit the smaller in all "
                     "three cases: factors of about 0.61 for the footing, 0.67 for the caisson, 0.78 for Model B. So "
                     "Tables 8.3 and 8.6 aren't like for like; the figures are the fairer guide.")],
                   kind="worked")
        self.header("8.7.3 · Eq. 8.26: the convexity certificate (guide p. 139)")
        self.tag("thesis")
        e26 = MathTex(r"\vec s^{\top}\nabla^2f_4(\vec x)\,\vec s=(-3.2753\bar V\bar V_1-3.0429\bar M\bar M_1+"
                      r"0.9482\bar M\bar H_1+\dots)^2",
                      r"+(-2.0892\bar V\bar M_1+\dots)^2+\dots\ \ (9\text{ squares})\qquad(8.26)",
                      font_size=32, color=INK).arrange(DOWN, aligned_edge=LEFT).to_edge(UP, buff=1.3)
        self.play(Write(e26), run_time=2)
        self.say("Now the proofs. For Model B's f four, YALMIP decomposes the Hessian condition into nine squares. "
                 "That's Equation 8.26, with x equals V bar, M bar, H bar, and s equals V one, M one, H one.")
        ex = bullets(["left side: a polynomial in **6 variables**, quadratic in x and quadratic in s",
                      "each bracket combines the **9 products xᵢsⱼ** ⇒ a **9 × 9 Gram matrix**, factorised",
                      "a sum of squares is never negative ⇒ **sᵀ∇²f₄s ≥ 0 everywhere** ⇒ f₄ convex"],
                     width_chars=60, size=26).next_to(e26, DOWN, buff=0.5)
        for i, b in enumerate(ex):
            self.say(["The left side is a polynomial in six variables, quadratic in the load point and quadratic in the "
                      "direction.",
                      "Each bracket combines the nine products x i s j, such as V V one or M H one. So the nine squares "
                      "come from factorising a nine by nine Gram matrix.",
                      "A sum of squares can never be negative, so the Hessian condition holds everywhere, and f four "
                      "is convex. Not at a million points. Everywhere."][i], FadeIn(b))
        self.clear_stage()
        v = sum(sq.get((0, 0), 0.0) ** 2 for sq in EQ826)
        rng = np.random.default_rng(3)
        err = 0.0
        for _ in range(200):
            x, s = rng.uniform(-1, 1, 3), rng.uniform(-1, 1, 3)
            Hm = hess_f4(TABLE_84, x[0], x[2], x[1])
            err = max(err, abs(s @ Hm @ s - eq826_value(x, s)))
        self.board("Check it yourself (worked in the guide, p. 139)",
                   [(r"[\bar V^2\bar V_1^2]:\ \ \partial^2(\bar V^4)/\partial\bar V^2=12\bar V^2",
                     "The coefficient of V squared V one squared must be the second derivative of V to the four: "
                     "twelve."),
                    (rf"3.2753^2+0.1446^2+1.1186^2={v:.3f}",
                     "From the squares: 3.2753 squared plus 0.1446 squared plus 1.1186 squared: twelve. It matches."),
                    (rf"\text{{our check, 200 random }}(\vec x,\vec s):\ \max|\text{{diff}}|={err:.4f}",
                     f"Our own check: at two hundred random points and directions, the nine squares match the true "
                     f"Hessian condition of the Table 8.4 quartic to within {err:.4f}, which is just the rounding of "
                     "the printed coefficients.")],
                   kind="worked")
        self.header("8.7.3 · Eq. 8.27: f₄ itself is a sum of squares (guide p. 139)")
        self.tag("thesis")
        e27 = MathTex(r"f_4=(1.4695\bar H\bar V-1.4695\bar M\bar V)^2+(-0.4415\bar H^2+1.3770\bar H\bar M-0.4415"
                      r"\bar M^2-0.3958\bar V^2)^2", r"+(1.0047\bar H\bar V+1.0047\bar M\bar V)^2+(0.7205\bar H^2-"
                      r"0.7205\bar M^2)^2+\dots\ (6\text{ squares})\qquad(8.27)", font_size=30, color=INK
                      ).arrange(DOWN, aligned_edge=LEFT).to_edge(UP, buff=1.3)
        self.play(Write(e27), run_time=2)
        self.say("And a bonus. The S O S constraint was put on the Hessian, not on f four itself. Yet the resulting f "
                 "four is itself a sum of six squares: Equation 8.27. So not only is its Hessian positive "
                 "semidefinite; f four itself is never negative.")
        cf = eq827_expand()
        c_v4, c_h4, c_h2v2 = cf.get((4, 0, 0), 0), cf.get((0, 4, 0), 0), cf.get((2, 2, 0), 0)
        ck = VGroup(MathTex(rf"[\bar V^4]=0.3958^2+0.8867^2+0.2390^2={c_v4:.3f}\ =a_{{15}}", font_size=32,
                            color=GREEN),
                    MathTex(rf"[\bar H^4]=0.4415^2+0.7205^2+0.1189^2+0.5214^2={c_h4:.3f}", font_size=32, color=GREEN),
                    MathTex(rf"[\bar H^2\bar V^2]={c_h2v2:.2f}=a_{{10}}", font_size=32, color=GREEN)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(e27, DOWN, buff=0.6)
        for i, m in enumerate(ck):
            self.say([f"Quick check: the V to the four coefficient is 0.3958 squared plus 0.8867 squared plus 0.2390 "
                      f"squared, about {c_v4:.3f}, matching a fifteen equals one from Step 3.",
                      f"The H to the four coefficient: {c_h4:.3f}.",
                      f"And the H squared V squared coefficient comes out {c_h2v2:.2f}, which is a ten in Table 8.4. "
                      "A full expansion reproduces all nine coefficients of the reduced f four to three decimals."][i],
                     Write(m))
        self.clear_stage()
        self.board("Why this is no accident (background, not in the thesis)",
                   [(r"f(\vec 0)=0,\ \ f(-\vec x)=f(\vec x)", "A convex homogeneous polynomial of even degree has f of "
                                                              "zero equals zero and f of minus x equals f of x."),
                    (r"0=f(\vec 0)\le\tfrac12[f(\vec x)+f(-\vec x)]=f(\vec x)",
                     "So Equation 8.7 with lambda a half gives zero at most f of x: it's automatically non negative."),
                    (r"\text{Hilbert 1888: non-negative ternary quartic}\Rightarrow\text{SOS (of 3)}",
                     "And Hilbert proved in 1888 that every non negative homogeneous quartic in three variables is a "
                     "sum of squares, in fact of three."),
                    (r"\Rightarrow\ \text{any convex }f_4(\bar V,\bar M,\bar H)\text{ is SOS};\ f_6:\text{ no guarantee}",
                     "So any convex f four in V, M, H must be S O S. The solver's version has six squares because it "
                     "factorises a six by six Gram matrix, one row per degree two monomial. For f six there's no "
                     "such guarantee.")],
                   kind="background")
        key = self.box("idea", "Eqs 8.26 and 8.27 are **certificates**: anyone can expand them and check, "
                       "**without trusting the solver**.", width_chars=50, size=30)
        self.play(FadeIn(key), run_time=0.8)
        self.say("Either way, Equations 8.26 and 8.27 are certificates. Anyone can expand them and check, without "
                 "trusting the solver. That's the beauty of it.")
        self.clear_stage()
        self.check("A student checks a quartic's Hessian at a million random points: always PSD. Proved convex?",
                   ["yes, a million is plenty", "no; a certificate like Eq. 8.26 proves it for every x and s",
                    "yes, if the points are uniform", "only for degree 2"], correct=1,
                   explanation=["A finite sample can miss a non-convex pocket between samples. A sum-of-squares "
                                "certificate covers every point and direction. That's guide question 2."])
        self.recap(["Homogeneous: higher degree can't contain lower terms, so f₆ may lose to f₄. Try low first.",
                    "f_obj penalises the same misfit (6/4)² = 2.25× more for f₆: compare with care.",
                    "Eq. 8.26: 9 squares ⇒ f₄ convex. Eq. 8.27: 6 squares ⇒ f₄ ≥ 0. Check them yourself."],
                   next_up="Strengths, limitations, and the big summary.")


# =====================================================================================
class S21_Summary(C8Base):
    SECTION = "8.8 Strengths, limitations, summary and check questions"

    def construct(self):
        self.hook("We started with formulas that were hand-crafted, dented, and sometimes complex-valued.",
                  ["We end with a recipe that is systematic, general, and comes with a proof.",
                   "Let's count the wins, and be honest about the costs."])
        self.section("Section 21", "Strengths, limitations, and summary",
                     "thesis Section 8.8 · guide pp. 140–142")
        self.header("8.8 · Five strengths (guide p. 140)")
        self.tag("thesis")
        st = bullets(["**systematic**: the same five steps for any envelope, little guesswork",
                      "**general**: any number of load dimensions; a general convex hypersurface fit for any point "
                      "cloud",
                      "**globally convex**, guaranteed: SOS Hessian certificate + affine standardisation",
                      "**thermodynamically consistent** as plastic potentials (associated flow), by Eqs 8.17–8.18",
                      "**well-behaved**: polynomials, easily differentiated and integrated"], width_chars=62, size=27)
        for i, b in enumerate(st):
            self.say(["The framework resolves the issues raised at the start of the chapter and offers five key "
                      "advantages. One: it's systematic, and removes much of the guesswork.",
                      "Two: it's general. Any number of load dimensions, and once data are standardised it's a general "
                      "multi dimensional convex hypersurface fitting method for any point cloud.",
                      "Three: its formulas are guaranteed globally convex, because the S O S constraint certifies the "
                      "Hessian and standardisation is affine.",
                      "Four: they're guaranteed thermodynamically consistent when used as plastic potentials with "
                      "associated flow, by Equations 8.17 and 8.18.",
                      "Five: they're well behaved polynomials, easy to differentiate and integrate."][i], FadeIn(b))
        self.clear_stage()
        self.header("8.8 · Limitations (worked in the guide, not in the thesis)")
        self.tag("worked")
        lim = bullets(["homogeneous forms are **point-symmetric** about the centroid (Example 2)",
                       "SOS-convexity is **stricter** than convexity for degree ≥ 6 in ≥ 3 variables",
                       "f_obj measures an **algebraic**, not geometric, misfit",
                       "the thermodynamic guarantee assumes **associated flow**; a separate plastic potential needs "
                       "its own check"], width_chars=62, size=27)
        for i, b in enumerate(lim):
            self.say(["The thesis section is titled strengths and limitations, but lists only strengths. The guide "
                      "adds four limitations to keep in mind. One: homogeneous forms are point symmetric about the "
                      "centroid, as Example 2 showed.",
                      "Two: S O S convexity is stricter than convexity for degree six or more in three or more "
                      "variables, so some convex candidates are excluded.",
                      "Three: f objective measures an algebraic misfit, not a geometric one.",
                      "Four: the thermodynamic guarantee assumes associated flow. A model with a separate plastic "
                      "potential needs its own check."][i], FadeIn(b))
        self.clear_stage()
        self.header("Chapter 8 in one picture")
        self.tag("interpretation")
        chain = VGroup(*[VGroup(RoundedRectangle(width=2.6, height=1.3, corner_radius=0.15, color=c, fill_color=c,
                                                 fill_opacity=0.12), T(t, size=21))
                         for t, c in [("envelope\ndata", MUTED), ("standardise\n(8.19)", ACCENT),
                                      ("SOS-convex\nform (8.20)", GOLD), ("Steps 3–4\nfix / zero", ORANGE),
                                      ("SDP fit\n(8.21–8.23)", GREEN), ("certified\nformula", PURPLE)]])
        chain.arrange(RIGHT, buff=0.3)
        arr = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.03, color=MUTED)
                       for i in range(5)])
        gu = VGroup(T("convex everywhere ⇒ safe CPPM", size=24, color=GREEN),
                    T("+ associated flow ⇒ P̃·δS̃ᵖ ≥ 0 (Eq. 8.16)", size=24, color=GREEN),
                    T("vertical tips, well-behaved, any n", size=24, color=GREEN)
                    ).arrange(DOWN, buff=0.2).next_to(chain, DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(c) for c in chain], lag_ratio=0.25), Create(arr), run_time=2.5)
        self.say("So here's Chapter 8 in one picture. Envelope data, standardised with Equation 8.19, an S O S convex "
                 "form, Equation 8.20, Steps three and four to fix and zero coefficients, then a semidefinite fit, "
                 "Equations 8.21 to 8.23. Out comes a certified formula.")
        self.say("Convex everywhere, so implicit integration like C P P M is safe. With associated flow, plastic work "
                 "can't be negative. Vertical tips, well behaved, and any number of loads.", FadeIn(gu))
        self.clear_stage()
        self.header("Chapter summary (guide pp. 140–141)")
        self.tag("thesis")
        summ = bullets(["old formulas (Eqs 8.2–8.6) hand-crafted; none systematic, globally convex and consistent",
                        "convex: chords above (8.7), tangents below (8.8), Hessian PSD (8.9); one counterexample "
                        "disproves, only a proof proves",
                        "Eq. 8.2 convex only for 0.21 ≤ Ṽ ≤ 0.79; Eq. 8.5 convex; Eq. 8.11 complex for M̃ < 0",
                        "SOS (∑gᵢ² = yᵀBy, B ⪰ 0) ⇒ non-negative; SOS-convex ⇒ convex; an SDP finds it",
                        "Eq. 8.16 from associated flow + convex f containing zero load (8.15–8.18)",
                        "recipe 8.19–8.23; Ex. 1 f_obj 36.96/31.05, 20.3/20.35; Ex. 2 8.23/11.22",
                        "higher degree not automatically better; Eqs 8.26–8.27 are checkable certificates"],
                       width_chars=66, size=23)
        for i, b in enumerate(summ):
            self.say(["To sum up. The existing formulas are hand crafted. None is systematic for n dimensional "
                      "loading, globally convex and guaranteed thermodynamically consistent.",
                      "A function is convex when chords lie above its graph, tangent planes below, or its Hessian is "
                      "positive semidefinite everywhere. One counterexample disproves convexity; only an analytical "
                      "argument proves it.",
                      "Equation 8.2 is convex only for V tilde between 0.21 and 0.79; Equation 8.5 is convex; and "
                      "Equation 8.11 goes complex for negative M.",
                      "A sum of squares is non negative by construction. S O S convex polynomials are convex, and "
                      "finding them is a semidefinite program.",
                      "Thermodynamics requires non negative plastic work, which holds for associated flow and a convex "
                      "yield function containing zero load.",
                      "The recipe is Equations 8.19 to 8.23. Example 1 gave objectives of 36.96 and 31.05 for the "
                      "footing, 20.3 and 20.35 for the caisson. Example 2 gave 8.23 and 11.22.",
                      "Higher degree isn't automatically better for homogeneous polynomials, and Equations 8.26 and "
                      "8.27 are certificates anyone can check."][i], FadeIn(b))
        self.clear_stage()
        self.check("Eqs 8.2 and 8.5 give the same envelope for 0 ≤ Ṽ ≤ 1. Why does it matter which is coded?",
                   ["it doesn't; only the surface matters",
                    "integrators use values, gradient and Hessian off the surface too; Eq. 8.2 is non-convex outside "
                    "0.21 ≤ Ṽ ≤ 0.79", "Eq. 8.5 is faster to evaluate", "Eq. 8.2 has complex values"], correct=1,
                   explanation=["CPPM evaluates f where f > 0. Eq. 8.2's eigenvalue −32(6Ṽ² − 6Ṽ + 1) turns negative "
                                "outside 0.21–0.79 (Eq. 8.10). Guide question 1."])
        self.check("With f(V̄, M̄, H̄) = f(V̄, −M̄, −H̄), which term of f₄ SURVIVES?",
                   ["H̄³V̄ (a₆)", "M̄V̄³ (a₁₄)", "H̄M̄V̄² (a₁₁)", "H̄V̄³ (a₁₃)"], correct=2,
                   explanation=["H̄M̄V̄² has an even combined power of H̄ and M̄, so it survives; so does H̄²M̄². "
                                "a₁₅ = 1 because f = 1 at V̄ = ±1 on the V̄ axis. Guide question 5."])
        self.check("How would you fit an envelope clearly asymmetric about its centroid, like Model B?",
                   ["use a higher-degree homogeneous form", "move the centroid",
                    "use a non-homogeneous SOS-convex polynomial, keeping the SOS Hessian constraint",
                    "drop the SOS constraint"], correct=2,
                   explanation=["Homogeneous forms are point-symmetric whatever the degree or centroid. A "
                                "non-homogeneous one, with Step 3 as linear equality constraints, can be asymmetric "
                                "and still certified convex. Guide question 7."])
        self.recap(["Strengths: systematic, general, globally convex, consistent, well-behaved.",
                    "Limitations: point symmetry, SOS stricter at degree ≥ 6, algebraic misfit, associated flow.",
                    "The recipe turns a cloud of points into a formula with a proof attached."],
                   next_up="Chapter 9: putting these envelopes to work in a macro-element.")
