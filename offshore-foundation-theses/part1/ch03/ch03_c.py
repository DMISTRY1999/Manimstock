"""Part I, Chapter 3 (scenes 10-14): function approximation (Def. 3.2) and the shape of Eq. 3.11, the six
fitted skirt springs (Eqs 3.12-3.17), the base springs anchored on surface-footing solutions (Eqs 3.18-3.25,
Table 3.3), oxCaisson-LE worked by hand, and its accuracy against 3DFE (Section 3.3.6, Table 3.4).

Source: guide pp. 58-61 (thesis Sections 3.3.5-3.3.6, Def. 3.2, Eqs 3.11-3.25, Tables 3.3-3.4, Figs 3.6-3.8)."""
from ch03_common import *  # noqa: F401,F403


# =====================================================================================
class S10_FunctionApprox(C3Base):
    SECTION = "3.3 Function approximation and the shape of Eq. 3.11"

    def construct(self):
        self.hook("Can one formula with six numbers describe six completely different springs?",
                  ["Here's something that surprised the author.",
                   "We have six skirt springs: vertical, torsional, lateral, rocking and two couplings. They look "
                   "quite different.",
                   "Yet one single formula, with six constants, fits all of them. Let's see why that shape is so "
                   "clever."])
        self.section("Section 10", "Function approximation", "Definition 3.2 · Eq. 3.11 · guide pages 58 to 59")
        self.objectives(["State Definition 3.2, function approximation, and the idea of parametric model learning.",
                         "Explain overfitting and why simple forms are preferred.",
                         "Read every part of Eq. 3.11: start value, plateau and half-way point."])
        self.definition("Function approximation (thesis Definition 3.2)",
                        "Selecting a function ĥ that closely matches the output of a target function h. The "
                        "formula of h is usually unknown, but a finite set of data points it generates is known, and "
                        "techniques such as regression then identify ĥ.",
                        note="Guide p. 58. Here the target is each local spring as a function of L/D and ν; the "
                             "3DFE springs of Figs 3.6 and 3.7 are the training data.")
        self.header("3.3 Parametric model learning (Russell & Norvig 2005)")
        self.tag("thesis")
        st = bullets(["**Step 1:** select a **form** for the function.",
                      "**Step 2:** **learn** its coefficients from the data."], width_chars=44, size=28)
        st.move_to([-2.6, 1.6, 0])
        self.say("The process has two steps, together called parametric model learning, after Russell and Norvig. "
                 "First select a form for the function. Then learn its coefficients from the data.", FadeIn(st))
        # overfitting picture
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 5, 1], x_length=5.4, y_length=3.0,
                  axis_config=dict(color=MUTED, include_tip=False)).move_to([-2.8, -1.3, 0])
        xs = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5]
        ys = [4.2, 2.9, 2.5, 2.1, 2.05, 1.9]
        dots = VGroup(*[Dot(ax.c2p(x, y), color=INK, radius=0.07) for x, y in zip(xs, ys)])
        simple = ax.plot(lambda x: 1.85 + 2.9 / (1 + 0.9 * x), x_range=[0, 6], color=GREEN, stroke_width=4)
        coeffs = np.polyfit(xs, ys, 5)
        wiggly = ax.plot(lambda x: float(np.polyval(coeffs, x)), x_range=[0.3, 5.9], color=RED, stroke_width=3)
        self.play(Create(ax), FadeIn(dots), run_time=0.8)
        self.say("Many functions could fit the same data. Here's a simple one, in green.", Create(simple))
        self.say("And here's a complicated one, in red, that passes exactly through every point.", Create(wiggly))
        txt = para("**Overfitting:** a formula that follows the quirks of its training points so closely that it "
                   "behaves badly **between or beyond** them. So simple forms are preferred (guide p. 58).",
                   width_chars=34, size=23).move_to([3.4, -0.6, 0])
        self.say("The red one is overfitted: it follows the quirks of its training points so closely that it "
                 "behaves badly between or beyond them. So the thesis prefers simple forms, to minimise overfitting.",
                 FadeIn(txt))
        self.clear_stage()

        # ---------------- Eq 3.11
        self.header("3.3 Eq. 3.11: one form for all six skirt springs")
        self.tag("thesis")
        eq = Tex_(r"\hat h_1(a_1,\dots,a_6)=(a_1+a_2\nu)\left(1-\frac{(a_3+a_4\nu)\,\frac{L}{D}}{(a_5+a_6\nu)\,\frac{L}{D}+1}\right)",
                  size=42).move_to([0, 2.0, 0])
        n = eq_label("3.11").next_to(eq, DOWN, buff=0.15).align_to(eq, RIGHT)
        self.say("Here it is, thesis Equation 3.11. Six dimensionless fitting constants, a one to a six, Poisson's "
                 "ratio nu, and the skirt length ratio L over D.", Write(eq), FadeIn(n), run_time=3)
        sub = Tex_(r"x=\tfrac{L}{D},\quad A_0=a_1+a_2\nu,\quad b=a_3+a_4\nu,\quad c=a_5+a_6\nu", size=34,
                   color=ACCENT).next_to(eq, DOWN, buff=0.6)
        self.say("Let's give the pieces short names. x for L over D. A nought for a one plus a two nu. b for a three "
                 "plus a four nu. And c for a five plus a six nu.", Write(sub))
        eq2 = Tex_(r"\hat h_1 = A_0\left(1-\frac{b\,x}{c\,x+1}\right)", size=44, color=GOLD).next_to(sub, DOWN,
                                                                                                buff=0.5)
        self.say("Then the formula is just A nought times one minus b x over c x plus one. Much friendlier.",
                 Write(eq2))
        self.clear_stage()
        self.board("Why this shape fits (worked in the guide, p. 58)",
                   [(r"x=0:\ \ \hat h_1 = A_0 = a_1+a_2\nu", "At L over D equal to zero, the bracket is one, so the "
                     "spring starts at a one plus a two nu."),
                    (r"x\to\infty:\ \ \frac{b x}{c x+1}\to\frac{b}{c}\ \Rightarrow\ \hat h_1\to A_0\Big(1-\frac{b}{c}\Big)",
                     "As L over D grows, the fraction tends to b over c, so the function levels off at A nought "
                     "times one minus b over c."),
                    (r"\text{drop at }x = \text{full drop}\times\frac{c\,x}{c\,x+1}", "And the drop at any x is the "
                     "full drop times c x over c x plus one."),
                    (r"\text{half the drop by } x = 1/c", "So half of the change has happened by L over D equal to one "
                     "over c."),
                    (r"a_2=a_4=a_6=0\ \Rightarrow\ \text{no }\nu\text{ dependence}", "Each group is linear in nu, the "
                     "simplest way to let a spring rise with nu. Setting a two, a four and a six to zero removes nu "
                     "altogether.")],
                   intro="Now let's see what this shape does.", kind="derivation")
        # animated curve with c slider
        self.header("3.3 The “fall, then plateau” shape, live")
        self.tag("illustration")
        fa = fit_axes(x_range=(0, 2, 0.5), y_range=(0, 15, 5), x_length=6.4, y_length=3.8, ylab=r"\hat h_1")
        fa.move_to([-2.4, -0.3, 0])
        ax = fa[0]
        c = ValueTracker(6.16)
        A0, b = 13.68, 5.24
        curve = always_redraw(lambda: ax.plot(lambda x: A0 * (1 - b * x / (c.get_value() * x + 1)),
                                              x_range=[0, 2], color=GOLD, stroke_width=5))
        plateau = always_redraw(lambda: DashedLine(ax.c2p(0, A0 * (1 - b / c.get_value())),
                                                   ax.c2p(2, A0 * (1 - b / c.get_value())), color=MUTED))
        half = always_redraw(lambda: DashedLine(ax.c2p(1 / c.get_value(), 0), ax.c2p(1 / c.get_value(), 15),
                                                color=ACCENT, stroke_width=2))
        self.play(FadeIn(fa), run_time=0.6)
        self.add(curve)
        self.say("Here's the shape for real numbers: the skirt vertical spring at nu 0.2, which we'll compute next. "
                 "It starts at 13.68 and falls.")
        self.add(plateau, half)
        self.say("The grey dashed line is the plateau, and the blue line marks one over c, where half the drop has "
                 "happened.")
        lab = always_redraw(lambda: Tex_(rf"c={c.get_value():.1f}", size=34, color=ACCENT).move_to([3.6, 1.6, 0]))
        self.add(lab)
        self.say("Now watch what c does. Make c smaller, and the spring falls more slowly, and to a lower plateau, "
                 "because the plateau depends on b over c.", c.animate.set_value(5.4), run_time=2.5)
        self.say("Make it larger, and the drop happens almost at once.", c.animate.set_value(12.0), run_time=2.5)
        self.play(c.animate.set_value(6.16), run_time=1.5)
        txt = para("**Fall, then plateau**: exactly the trend of thesis Fig. 3.6.", width_chars=28,
                   size=24).move_to([3.6, -0.6, 0])
        self.say("Fall, then plateau: exactly the trend the 3D springs showed in thesis Figure 3.6. That's why one "
                 "shape fits them all.", FadeIn(txt))
        self.clear_stage()
        self.check("In Eq. 3.11, which value of L/D marks the point where half the total change has happened?",
                   options=["L/D = 1", "L/D = b/c", "L/D = 1/c", "L/D = a₁"], correct=2,
                   explanation=["One over c. The drop at x is the full drop times c x over c x plus one, which "
                                "is one half when c x equals one."])
        self.recap(["Def 3.2: choose ĥ to match a target h known only through data points.",
                    "Parametric model learning: pick a form, then fit its coefficients.",
                    "Prefer simple forms: overfitted ones misbehave between or beyond the data.",
                    "Eq 3.11 starts at a₁ + a₂ν, plateaus at A₀(1 − b/c), half-way at L/D = 1/c."],
                   next_up="The six fitted skirt springs, with real numbers.")


# =====================================================================================
class S11_SkirtFits(C3Base):
    SECTION = "3.3 Eqs 3.12–3.17: the fitted skirt springs"

    def construct(self):
        self.hook("How stiff is one metre of caisson skirt against settlement?",
                  ["Let's get a number you can feel.",
                   "How many kilonewtons does one metre of caisson skirt resist, per millimetre of settlement?",
                   "In a few minutes we'll have the answer from one line of the thesis."])
        self.section("Section 11", "The fitted skirt springs", "thesis Eqs 3.12 to 3.17 · guide pages 59 to 60")
        self.objectives(["Read the six skirt formulas, Eqs 3.12–3.17.",
                         "Explain the two features built into them: the linear k_ch and the ν-free k_q.",
                         "Evaluate k_v(skirt) by hand."])
        self.header("3.3 Least squares (LS) regression")
        self.tag("thesis")
        ls = Tex_(r"\min_{a_1,\dots,a_6}\ \sum_i\Big(\hat h_1(a;\,\nu_i,x_i)-k^{\mathrm{3DFE}}_i\Big)^2", size=44)
        ls.move_to([0, 1.0, 0])
        self.say("The six sets of constants were found by least squares regression, which picks the constants that "
                 "minimise the sum of squared differences between formula and data.", Write(ls))
        note = para("Squared, so positive and negative misfits can't cancel, and large misfits count most "
                    "(background).", width_chars=50, size=24, color=MUTED).next_to(ls, DOWN, buff=0.5)
        self.say("The differences are squared, so positive and negative misfits can't cancel each other out, and "
                 "large misfits count the most.", FadeIn(note))
        self.clear_stage()
        self.header("3.3 Eqs 3.12–3.17: all six skirt springs")
        self.tag("thesis")
        eqs = VGroup(
            Tex_(r"\frac{k^{s}_v}{G}=\hat h_1(10.8,\ 14.4,\ 4.2,\ 5.2,\ 5,\ 5.8)", size=32),
            Tex_(r"\frac{k^{s}_q}{GD^2}=\hat h_1(10.7,\ 0,\ 10.4,\ 0,\ 14.9,\ 0)", size=32),
            Tex_(r"\frac{k^{s}_h}{G}=\hat h_1(23.3,\ 7.6,\ 10.5,\ -8.9,\ 12.2,\ -10.5)", size=32),
            Tex_(r"\frac{k^{s}_{ch}}{GD}=\hat h_1(-170,-20,360,-470,387,-500)\,\frac{z}{L}+\hat h_1(51,-8.7,71,-80.4,80.5,-87)",
                 size=30),
            Tex_(r"\frac{k^{s}_m}{GD^2}=\hat h_1(3.8,\ 1.6,\ 9.55,\ -3,\ 13.4,\ -6.8)", size=32),
            Tex_(r"\frac{k^{s}_{cm}}{GD}=\hat h_1(-2.4,\ 8.8,\ 21,\ -27.4,\ 21,\ -26.5)", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([-0.3, 0.1, 0])
        if eqs.width > 12.0:
            eqs.scale_to_fit_width(12.0)
        nums = VGroup(*[eq_label(f"3.{12 + i}").next_to(eqs[i], RIGHT, buff=0.2).set_x(6.3) for i in range(6)])
        self.play(LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.3), FadeIn(nums), run_time=5)
        self.say("Here are all six, thesis Equations 3.12 to 3.17. Vertical, torsion, lateral, the linear coupling "
                 "k c h, rocking, and the other coupling k c m.")
        self.say("Two features are built in. Look at Equation 3.15. It has two h hats: the first is the slope A and "
                 "the second the intercept B of the linear profile, k c h over G D equals A z over L plus B.",
                 Indicate(eqs[3], color=GOLD))
        self.say("And look at Equation 3.13. All three nu coefficients are zero. That builds in the finding that "
                 "the skirt torsion spring doesn't depend on Poisson's ratio.", Indicate(eqs[1], color=GOLD))
        self.say("Thesis Figure 3.6 shows these formulas match the 3D springs closely.")
        self.clear_stage()
        self.board("Worked example: k_v(skirt) at ν = 0.2, L/D = 0.5",
                   [(r"A_0 = 10.8+14.4\times 0.2 = 13.68", "A nought: 10.8 plus 14.4 times 0.2 is 13.68."),
                    (r"b = 4.2+5.2\times0.2=5.24,\qquad c = 5+5.8\times0.2=6.16", "b is 5.24 and c is 6.16."),
                    (r"k^s_v/G = 13.68\Big(1-\frac{5.24\times0.5}{6.16\times0.5+1}\Big)=13.68\Big(1-\frac{2.62}{4.08}\Big)=4.90",
                     "At L over D of 0.5: 13.68 times one minus 2.62 over 4.08. That's 4.90."),
                    (r"\text{plateau}=13.68\,(1-5.24/6.16)=2.04,\qquad\text{half-way at }L/D\approx 1/6.16\approx0.16",
                     "The plateau is 2.04, and half the drop has happened by L over D of about 0.16. Very quickly!"),
                    (r"G=10\ \mathrm{MPa}:\ k^s_v\approx 49\ \mathrm{MPa}=49\ \mathrm{kN\ per\ mm\ per\ metre\ of\ skirt}",
                     "With G equal to ten megapascals, k v is about 49 megapascals: each metre of skirt resists about "
                     "49 kilonewtons per millimetre of settlement.")],
                   intro="Let's evaluate the vertical skirt spring. This is worked in the guide, page 60.",
                   kind="worked")
        # plot of several skirt springs
        self.header("3.3 How the skirt springs change with L/D (ν = 0.2, from the formulas)")
        self.tag("illustration")
        fa = fit_axes(x_range=(0, 2, 0.5), y_range=(0, 15, 5), x_length=7.0, y_length=3.8,
                      ylab=r"k^{s}/G\ \text{or}\ k^s/GD^2").move_to([-1.6, -0.3, 0])
        ax = fa[0]
        self.play(FadeIn(fa), run_time=0.6)
        cols = {"v": ACCENT, "h": GOLD, "q": GREEN, "m": PURPLE}
        names = {"v": r"k_v/G", "h": r"k_h/G", "q": r"k_q/GD^2", "m": r"k_m/GD^2"}
        labels = VGroup()
        for key in ["h", "v", "q", "m"]:
            cur = ax.plot(lambda x, k=key: h1(SKIRT[k], 0.2, x), x_range=[0, 2], color=cols[key], stroke_width=4)
            lab = Tex_(names[key], size=28, color=cols[key])
            labels.add(lab)
            self.play(Create(cur), run_time=1.0)
        labels.arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([4.6, 0.6, 0])
        self.say("Plotting four of the formulas at nu 0.2. Every one starts high and falls, then levels off. The "
                 "lateral spring is the largest; the rocking spring the smallest.", FadeIn(labels))
        self.say("And notice how flat they all are beyond L over D of about one. For much longer skirts they're "
                 "probably nearly independent of length, which matches the p-y curves used for long piles. "
                 "We'll come back to that.")
        self.clear_stage()
        self.why("Why do the skirt springs fall as the skirt gets longer?",
                 ["Each spring is a reaction **per metre of skirt** for a **rigid** movement of the whole caisson.",
                  "With a short skirt, the soil around a slice is also strained by the **ends nearby**, so each "
                  "metre works hard.",
                  "With a long skirt, the movement is spread over more soil and each metre's share levels off "
                  "(our interpretation of the trend in thesis Fig. 3.6)."])
        self.check("At ν = 0.2, the skirt vertical spring starts at 13.68 G at L/D = 0. Roughly what does it level "
                   "off at for long skirts?",
                   options=["13.68 G", "6.8 G", "2.0 G", "0"], correct=2,
                   explanation=["About 2.04 G: 13.68 times one minus 5.24 over 6.16."])
        self.recap(["Constants found by least squares regression.",
                    "Eqs 3.12–3.17: one form ĥ₁ with six constants per spring.",
                    "k_ch (Eq. 3.15) = A z/L + B, with A and B each given by ĥ₁.",
                    "k_q (Eq. 3.13) has no ν terms.",
                    "Example: k_v(skirt) = 4.90 G at L/D = 0.5, ν = 0.2; plateau 2.04 G."],
                   next_up="The base springs, built on classical surface-footing solutions.")


# =====================================================================================
class S12_BaseFits(C3Base):
    SECTION = "3.3 Eqs 3.18–3.25: the base springs"

    def construct(self):
        self.hook("What should a caisson with no skirt at all reduce to?",
                  ["A good formula should pass a sanity check.",
                   "If you shrink the skirt to zero length, a caisson becomes a flat circular footing on the "
                   "seabed.",
                   "And for that, there are classical solutions going back to the 1940s. A good formula should hit "
                   "them exactly."])
        self.section("Section 12", "The base springs", "thesis Eqs 3.18 to 3.25 · Table 3.3 · guide pages 59 to 60")
        self.objectives(["Write the two base forms, Eqs 3.18 and 3.19, and say how they differ.",
                         "Read Table 3.3, the surface-footing stiffnesses k₀.",
                         "Check Spence's solution in the incompressible limit."])
        self.header("3.3 Two forms for the base springs")
        self.tag("thesis")
        e1 = Tex_(r"\hat h_2(k_0,a_1,\dots,a_4)=k_0\left(1-\frac{(a_1+a_2\nu)\,\frac LD}{(a_3+a_4\nu)\frac LD+1}\right)",
                  size=38)
        e2 = Tex_(r"\hat h_3(k_0,a_1,a_2,a_3)=k_0+\left(a_1+\frac{a_2}{1-\nu}\right)\left(1-\frac{1}{a_3\frac LD+1}\right)",
                  size=38)
        g = VGroup(VGroup(e1, eq_label("3.18")).arrange(RIGHT, buff=0.3),
                   VGroup(e2, eq_label("3.19")).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.6).move_to([0, 1.3, 0])
        self.play(Write(g[0]), run_time=2)
        self.say("Two forms are used for the base. Equation 3.18, h hat two, scales k nought by a factor that falls "
                 "and levels off, just like h hat one.")
        self.play(Write(g[1]), run_time=2)
        self.say("Equation 3.19, h hat three, instead adds a change that grows from zero to a one plus a two over "
                 "one minus nu, half of it by L over D equal to one over a three.")
        pts = bullets(["Both give **exactly k₀ at L/D = 0**: no skirt ⇒ the classical surface footing.",
                       "ĥ₂ **multiplies** k₀; ĥ₃ **adds** to it: additive suits the coupling and rocking springs, "
                       "whose change need not be proportional to k₀ (the coupling k₀ is small).",
                       "Its **1/(1 − ν)** term mirrors the surface solutions for K_M and K_C."],
                      width_chars=66, size=23).next_to(g, DOWN, buff=0.5)
        self.say("Here's the key design idea. Both forms give exactly k nought at L over D of zero. So a caisson with "
                 "no skirt reproduces the classical surface-footing solutions.", FadeIn(pts[0]))
        self.say("The multiplicative form suits springs that scale with k nought. The additive form suits the "
                 "coupling and rocking springs, whose change need not be proportional to k nought. The coupling k "
                 "nought is small, so multiplying it would get you nowhere.", FadeIn(pts[1]))
        self.say("And the one over one minus nu term mirrors the surface solutions for K M and K C. That's the "
                 "guide's interpretation.", FadeIn(pts[2]))
        self.clear_stage()
        # ---------------- Table 3.3
        self.header("3.3 Table 3.3: rigid circular footing on an elastic half-space")
        self.tag("thesis")
        rows = table([["Stiffness", "k₀ formula", "Source"],
                      ["K_V/GD", "2 ln(3 − 4ν) / (1 − 2ν)", "Spence (1968)"],
                      ["K_H/GD", "4 / (2 − ν)", "Mindlin (1949)"],
                      ["K_M/GD³", "1 / 3(1 − ν)", "Borowicka (1943)"],
                      ["K_Q/GD³", "2/3", "Reissner (1944)"],
                      ["K_C/GD²", "0.185/(1 − ν) − 0.37", "3DFE results (this study)"]],
                     [2.4, 4.4, 4.2], size=22).move_to([0, 0.6, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here are the k nought values, thesis Table 3.3. Analytical solutions, most summarised in Poulos and "
                 "Davis, 1974. Spence for vertical, Mindlin for horizontal, Borowicka for rocking, Reissner for "
                 "torsion.")
        self.say("Except the coupling, which was fitted from the 3D results of this study. All are for a rough "
                 "footing, except K M, which is for a smooth one. Remember that: it will matter for accuracy.")
        nums = Tex_(r"\nu=0.2:\quad k_0^V=2.63,\ \ k_0^H=2.22,\ \ k_0^M=0.417,\ \ k_0^Q=0.667,\ \ k_0^C=-0.139",
                    size=30, color=GOLD).next_to(rows, DOWN, buff=0.5)
        self.say("At nu 0.2 those are 2.63, 2.22, 0.417, 0.667, and minus 0.139. We computed these from the "
                 "formulas.", Write(nums))
        self.clear_stage()
        self.board("Background check: Spence's K_V as ν → 0.5 (worked in the guide, p. 60)",
                   [(r"\frac{K_V}{GD}=\frac{2\ln(3-4\nu)}{1-2\nu}\ \to\ \frac{0}{0}\ \text{at }\nu=0.5",
                     "At nu equal to one half, Spence's formula gives nought over nought: ln of one over zero."),
                    (r"\text{L'H\^opital: }\ \frac{2\cdot\frac{-4}{3-4\nu}}{-2}\Big|_{\nu=0.5}=\frac{-8}{-2}=4",
                     "So we use L'Hôpital's rule: differentiate top and bottom. The top gives minus eight, the "
                     "bottom minus two. The limit is four."),
                    (r"\text{smooth punch: } \frac{2}{1-\nu}\Big|_{\nu=0.5}=4", "And the smooth-punch value, two over "
                     "one minus nu, is also four at nu one half."),
                    (r"\Rightarrow\ \text{incompressible soil: roughness stops mattering}", "Why do they agree? "
                     "Incompressible soil has no tendency to slip radially under the footing, so roughness stops "
                     "mattering."),
                    (r"k_0^C=0.185/(1-\nu)-0.37:\ \ -0.185\text{ at }\nu=0,\ \ 0\text{ at }\nu=0.5",
                     "And the fitted coupling is minus 0.185 G D squared at nu zero, and exactly zero at nu one half.")],
                   intro="A lovely check on Table 3.3.", kind="background")
        # ---------------- Eqs 3.20-3.25
        self.header("3.3 Eqs 3.20–3.25: the six fitted base springs")
        self.tag("thesis")
        eqs = VGroup(
            Tex_(r"\frac{k^b_v}{GD}=\hat h_2\Big(\frac{2\ln(3-4\nu)}{1-2\nu},\ 5,\ -5.5,\ 9,\ -9.5\Big)", size=31),
            Tex_(r"\frac{k^b_q}{GD^3}=\hat h_2\Big(\frac23,\ 12.2,\ 0,\ 28.2,\ 0\Big)", size=31),
            Tex_(r"\frac{k^b_h}{GD}=\hat h_2\Big(\frac{4}{2-\nu},\ 5.3,\ 6.7,\ 9.6,\ 8.4\Big)", size=31),
            Tex_(r"\frac{k^b_{ch}}{GD^2}=\hat h_3\Big(\frac{0.185}{1-\nu}-0.37,\ -0.9,\ -0.02,\ 2.7\Big)", size=31),
            Tex_(r"\frac{k^b_m}{GD^3}=\hat h_3\Big(\frac{1}{3(1-\nu)},\ 0.01,\ -0.15,\ 12\Big)", size=31),
            Tex_(r"\frac{k^b_{cm}}{GD^2}=\hat h_3\Big(\frac{0.185}{1-\nu}-0.37,\ 0.52,\ -0.314,\ 25.7\Big)", size=31),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-0.4, 0.1, 0])
        nums = VGroup(*[eq_label(f"3.{20 + i}").next_to(eqs[i], RIGHT, buff=0.2).set_x(6.2) for i in range(6)])
        self.play(LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.3), FadeIn(nums), run_time=5)
        self.say("And here are the six base springs, thesis Equations 3.20 to 3.25. Vertical, torsion and "
                 "horizontal use the multiplicative form h hat two, each anchored on its classical k nought.")
        self.say("The two couplings and rocking use the additive form h hat three.")
        self.say("They agree well with the 3D results, thesis Figure 3.7. And with Equations 3.12 to 3.17 for the "
                 "skirt, this completes oxCaisson-LE.")
        self.clear_stage()
        self.why("Why anchor the base formulas on surface-footing solutions rather than fit them freely?",
                 ["At L/D = 0 the caisson **is** a surface footing, so the formula **must** give the known answer.",
                  "Building that in means the fit only has to learn **how the skirt changes** the base response.",
                  "Fewer free constants, a physically correct end point, **less risk of overfitting** "
                  "(our interpretation, building on guide p. 59)."])
        self.check("What do both base forms, ĥ₂ and ĥ₃, give at L/D = 0?",
                   options=["zero", "k₀, the surface-footing stiffness", "a₁ + a₂ν", "half of k₀"], correct=1,
                   explanation=["Exactly k nought. With no skirt, the caisson reproduces the classical rigid "
                                "circular footing on an elastic half-space."])
        self.recap(["Base forms: ĥ₂ = k₀ × (falling factor), ĥ₃ = k₀ + (growing change).",
                    "Both give exactly k₀ at L/D = 0 (Table 3.3: Spence, Mindlin, Borowicka, Reissner, 3DFE).",
                    "K_M's k₀ is for a smooth footing; the others are rough.",
                    "Spence → 4 as ν → 0.5, like the smooth punch.",
                    "Eqs 3.12–3.17 and 3.20–3.25 complete oxCaisson-LE."],
                   next_up="oxCaisson-LE, by hand, for a real caisson.")


# =====================================================================================
class S13_ByHand(C3Base):
    SECTION = "3.3 oxCaisson-LE by hand"

    def construct(self):
        self.hook("Can we reproduce a 3D finite element result with a calculator?",
                  ["This is my favourite part of the chapter.",
                   "We're going to take the formulas, a calculator, and nothing else, and try to reproduce the 3D "
                   "finite element stiffnesses of Table 3.2.",
                   "Ready? Let's see how close we get."])
        self.section("Section 13", "oxCaisson-LE by hand", "worked example · L/D = 0.5, ν = 0.2 · guide p. 60")
        self.objectives(["Compute K_V and K_H by hand and compare with 3DFE.",
                         "See how much of the stiffness the skirt supplies.",
                         "Check all six stiffnesses against Table 3.2."])
        self.board("Vertical stiffness, by hand (guide p. 60)",
                   [(r"\text{Eq. 3.12: } k^s_v/G = 4.90", "From Equation 3.12, which we did a moment ago, k v skirt "
                     "over G is 4.90."),
                    (r"\text{Eq. 3.20: } k_0=\frac{2\ln 2.2}{0.6}=2.63,\quad \frac{k^b_v}{GD}=2.63\Big(1-\frac{1.95}{4.55}\Big)=1.50",
                     "From Equation 3.20: k nought is 2 ln 2.2 over 0.6, which is 2.63, and the base spring is 2.63 "
                     "times one minus 1.95 over 4.55: 1.50."),
                    (r"\text{Eq. 3.4: } \frac{K_V}{GD} = 4.90\times0.5+1.50=3.95", "Equation 3.4 with constant springs: "
                     "4.90 times 0.5 plus 1.50 is 3.95."),
                    (r"\text{3DFE (Table 3.2): } 3.94", "And the 3D model gave 3.94. Agreement to one in the last "
                     "digit!")],
                   given=[r"L/D=0.5,\ \nu=0.2,\ D=1,\ L=0.5"], kind="worked")
        self.board("Horizontal stiffness, by hand (guide p. 60)",
                   [(r"\text{Eq. 3.14: } k^s_h/G = 6.93", "Equation 3.14 gives the lateral skirt spring: 6.93 G."),
                    (r"\text{Eq. 3.22: } k^b_h/GD = 2.22\times 0.5 = 1.11", "Equation 3.22 gives the base: 2.22 "
                     "times its factor of 0.5, so 1.11."),
                    (r"\text{Eq. 3.6: } K_H/GD = 6.93\times0.5+1.11 = 3.47+1.11=4.58", "Equation 3.6: 3.47 from the "
                     "skirt plus 1.11 from the base: 4.58."),
                    (r"\text{3DFE: } 4.66\quad(1.8\%\ \text{low})", "Against 4.66 from 3D: 1.8 percent low. Still very "
                     "good.")],
                   kind="worked")
        # skirt shares
        self.header("3.3 How much does the skirt do?")
        self.tag("worked")
        bars = VGroup()
        data = [("K_V", 2.45, 1.50), ("K_H", 3.47, 1.11)]
        for i, (nm, sk, bs) in enumerate(data):
            tot = sk + bs
            y = 0.9 - i * 1.6
            r1 = Rectangle(width=7.0 * sk / tot, height=0.7, fill_color=ACCENT, fill_opacity=0.9, stroke_width=0)
            r2 = Rectangle(width=7.0 * bs / tot, height=0.7, fill_color=ORANGE, fill_opacity=0.9, stroke_width=0)
            r1.move_to([-3.5 + r1.width / 2, y, 0])
            r2.next_to(r1, RIGHT, buff=0)
            lab = Tex_(nm, size=34).next_to(r1, LEFT, buff=0.3)
            pct = T(f"skirt {100 * sk / tot:.0f}%", size=22, color=BG, weight=BOLD).move_to(r1)
            bars.add(VGroup(lab, r1, r2, pct))
        leg = VGroup(T("skirt", size=22, color=ACCENT), T("base (incl. plug)", size=22, color=ORANGE)).arrange(
            RIGHT, buff=0.6).move_to([0, -2.0, 0])
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.4), FadeIn(leg), run_time=2)
        self.say("Here's a striking thing. Even this short skirt, only half a diameter long, supplies about sixty-two "
                 "percent of the vertical stiffness, and seventy-six percent of the lateral stiffness.")
        self.say("The skirt is not a detail. It's most of the foundation.")
        self.clear_stage()
        # all six, computed with the formulas
        gs = global_stiffness(0.2, 0.5)
        self.header("3.3 All six stiffnesses: formulas against 3DFE (worked in this course)")
        self.tag("worked")
        rows = table([["Stiffness", "oxCaisson-LE (our calc.)", "3DFE (Table 3.2)"],
                      ["K_V/GD", f"{gs['KV']:.2f}", "3.94"],
                      ["K_Q/GD³", f"{gs['KQ']:.2f}", "2.45"],
                      ["K_H/GD", f"{gs['KH']:.2f}", "4.66"],
                      ["K_M/GD³", f"{gs['KM']:.2f}", "2.14"],
                      ["K_CH/GD²", f"{gs['KCH']:.2f}", "−1.63"],
                      ["K_CM/GD²", f"{gs['KCM']:.2f}", "−1.63"]],
                     [2.6, 4.0, 3.2], size=22).move_to([-1.0, 0.2, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("For fun, we pushed the calculation through all six, using Equations 3.4 to 3.9 with the linear k "
                 "c h. These are our own numbers from the thesis formulas, not printed in the thesis.")
        self.say("Vertical, torsion, horizontal and rocking all land within about two percent of the 3D model.")
        self.say("But look at the couplings. K C H comes out at about minus 1.70 and K C M at about minus 1.48. "
                 "Different! The 3D model has them equal, minus 1.63. Hold on to that; it's the puzzle of Section "
                 "15.", Indicate(rows, color=GOLD))
        self.clear_stage()
        self.matters("Six stiffnesses from a few lines of arithmetic, within a few percent of a 3D model. That's "
                     "fast enough to check every caisson in a wind farm layout, for every soil profile, many times "
                     "over.")
        self.check("For L/D = 0.5 and ν = 0.2, roughly what share of the lateral stiffness K_H comes from the skirt?",
                   options=["about a quarter", "about half", "about three quarters", "all of it"], correct=2,
                   explanation=["About three quarters: 3.47 out of 4.58, about 76 percent."])
        self.recap(["K_V/GD = 4.90×0.5 + 1.50 = 3.95 (3DFE 3.94).",
                    "K_H/GD = 3.47 + 1.11 = 4.58 (3DFE 4.66, 1.8% low).",
                    "The short skirt gives about 62% of K_V and 76% of K_H.",
                    "Our full calculation: K_CH ≈ −1.70 but K_CM ≈ −1.48, though 3DFE has both −1.63."],
                   next_up="How good is oxCaisson-LE overall? Two error measures.")


# =====================================================================================
class S14_Accuracy(C3Base):
    SECTION = "3.3 How good is it? (Table 3.4)"

    def construct(self):
        self.hook("Can a model have an average error of zero and still be wrong everywhere?",
                  ["A statistics question before we judge the model.",
                   "Can a model have an average error of exactly zero, and still be wrong at every single point?",
                   "Yes! And that's why the thesis uses two error measures."])
        self.section("Section 14", "How good is oxCaisson-LE?", "thesis Section 3.3.6 · Table 3.4 · Fig. 3.8 · "
                     "guide pages 60 to 61")
        self.objectives(["Define the percentage difference, the average difference and the RMSPE.",
                         "Read thesis Table 3.4.",
                         "Explain the two reasons K_M is under-predicted, and the coupling mismatch."])
        self.header("3.3 Two error measures")
        self.tag("thesis")
        e = VGroup(Tex_(r"PD_i = 100\left(\frac{K_{\mathrm{pred}}(i)}{K_{\mathrm{3DFE}}(i)}-1\right)", size=38),
                   Tex_(r"\text{Avg. Diff}=\frac1n\sum_{i=1}^n PD_i,\qquad \mathrm{RMSPE}=\sqrt{\frac1n\sum_{i=1}^n PD_i^2}",
                        size=38)).arrange(DOWN, buff=0.45).move_to([0, 1.4, 0])
        self.say("The global stiffnesses were compared with 3D for six skirt lengths and six Poisson's ratios. For "
                 "each point i, the percentage difference P D is a hundred times the prediction over the 3D value, "
                 "minus one.", Write(e[0]))
        self.say("Then two measures. The average difference, and the root-mean-square percentage error, RMSPE.",
                 Write(e[1]))
        ex = bullets(["**Avg. diff** shows **bias**: negative means too soft on average.",
                      "**RMSPE** shows the **typical size** of the error: squaring stops opposite errors cancelling.",
                      "Example: errors of **+3%** and **−3%** → Avg. diff = **0**, RMSPE = **3%**."],
                     width_chars=60, size=24).next_to(e, DOWN, buff=0.5)
        self.say("The average difference shows bias. Negative means the model is too soft on average.",
                 FadeIn(ex[0]))
        self.say("The RMSPE approximates the typical size of the error, positive or negative, because squaring stops "
                 "opposite errors cancelling.", FadeIn(ex[1]))
        self.say("So two points with errors of plus three and minus three percent have an average difference of zero, "
                 "but an RMSPE of three percent. That's the answer to the opening puzzle.", FadeIn(ex[2]))
        self.clear_stage()
        self.header("3.3 Table 3.4: errors before the symmetry fix")
        self.tag("thesis")
        rows = table([["Stiffness", "Avg. diff (%)", "RMSPE (%)"],
                      ["K_V", "−0.47", "2.06"], ["K_Q", "0.057", "0.9"], ["K_H", "−0.37", "2.62"],
                      ["K_M", "−3.96", "5.43"], ["K_CH", "−0.98", "6.47"], ["K_CM", "−6.50", "7.89"]],
                     [2.4, 2.6, 2.4], size=22).move_to([-3.2, 0.0, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's thesis Table 3.4. K V, K Q and K H are more accurate than K M and the two couplings. On "
                 "average all differences are minor, though less so for the last three.")
        pts = bullets(["**K_M low at L/D = 0:** the Borowicka k₀ is for a **smooth** footing; 3DFE is rough.",
                       "**K_M low at larger L/D:** a constant k_h misses the **large lateral reaction near the "
                       "tip**, on a **long lever arm** (z² in Eq. 3.7).",
                       "**K_CH ≠ K_CM**, unlike 3DFE: an “unfortunate limitation”, fixed next.",
                       "**Caution:** matching in a homogeneous half-space can hide **over-counting shallow** and "
                       "**under-counting deep** soil."],
                      width_chars=40, size=21).move_to([3.0, 0.0, 0])
        self.say("Why is K M under-predicted? Two reasons. At L over D of zero, because the Borowicka solution used "
                 "for k nought is for a smooth footing, and the 3D footing is rough.", FadeIn(pts[0]))
        self.say("And at larger L over D, because a constant lateral spring misses the large lateral reaction near "
                 "the skirt tip, which acts on a long lever arm. Remember the z squared weighting!", FadeIn(pts[1]))
        self.say("Third: predicted K C H isn't equal to K C M, unlike 3D. The thesis calls this an unfortunate "
                 "limitation, and fixes it next.", FadeIn(pts[2]))
        self.say("And a caution. Matching the global stiffness in a homogeneous half-space may hide over-counting "
                 "the shallow soil and under-counting the deep soil. That matters in Chapter 4.", FadeIn(pts[3]))
        self.clear_stage()
        self.why("Why would the deep tip reaction hurt K_M much more than K_H?",
                 ["In K_H every metre of skirt counts **once**.",
                  "In K_M each metre counts with its **depth squared**, so the tip region counts the **most**.",
                  "A constant spring that under-states the tip therefore barely moves K_H but **pulls K_M down** "
                  "(guide p. 61)."])
        self.check("Two predictions have errors of +4% and −4%. What are the average difference and the RMSPE?",
                   options=["0% and 0%", "0% and 4%", "4% and 4%", "4% and 0%"], correct=1,
                   explanation=["The average is zero, but the RMSPE is the square root of the mean of 16 and 16, "
                                "which is 4 percent."])
        self.recap(["PD = 100 (pred/3DFE − 1); Avg. diff shows bias; RMSPE shows typical size.",
                    "Table 3.4: K_V, K_Q, K_H RMSPE ≤ 2.62%; K_M 5.43%; K_CH 6.47%; K_CM 7.89%.",
                    "K_M low: smooth Borowicka k₀ at L/D = 0; missed tip reaction at large L/D.",
                    "K_CH ≠ K_CM: to be fixed with energy."],
                   next_up="An energy argument that forces the two couplings to match.")
