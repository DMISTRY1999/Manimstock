"""Part I, Chapter 7 (scenes 9-12): the sequential swipe and Eq. 7.1, the strip footing test against Green's (1954)
exact envelope, the 3D test set-up (FEA and FELA), and the loading plan with the probe counts.

Source: guide pp. 110-113 (thesis Sections 7.3-7.4, Eq. 7.1, Figs 7.3-7.6). Green's formula, point A, the bound
theorems and the property-value explanations are background added here; the toy swipe paths are our own
calculation (ch07_common.ToyFoundation)."""
from ch07_common import *  # noqa: F401,F403

MCOL = {1: RED, 2: ORANGE, 4: PURPLE, 8: GREEN, 16: ACCENT}


# =====================================================================================
class S09_SequentialSwipe(C7Base):
    SECTION = "7.3 Procedure 4: the sequential swipe (Eq. 7.1)"

    def construct(self):
        self.hook("Turning a corner in one go throws you off the road. What if you turn the wheel a little at a time?",
                  ["We just found the cure for the sag: turn gradually.",
                   "The sequential swipe is exactly that, and Equation 7.1 is its recipe.",
                   "It's one line long, and by the end of this scene you'll be able to plan a swipe by hand."])
        self.section("Section 9", "Procedure 4: the sequential swipe", "thesis Section 7.3 · Eq. 7.1 · guide pp. 110–111")
        self.header("7.3 · A rarely used procedure with many names (guide p. 110)")
        self.tag("thesis")
        names = table([["Name", "Where", "Idea"],
                       ["loop test", "physical tests: Martin 1994; Byrne 2000; Martin & Houlsby 2000",
                        "a closed loop of displacements"],
                       ["modified swipe test", "Taiebat & Carter 2010; Shen et al. 2017",
                        "first DoF eased off with a sine, second eased in with a cosine"],
                       ["sequential swipe", "this thesis", "a discrete version: you choose the number of swipes"]],
                      [3.0, 5.6, 5.0], size=19)
        self.play(FadeIn(names), run_time=1.0)
        self.say("The sequential swipe is a rarely used procedure that removes the possible under-prediction of the "
                 "single swipe. It's a multi swipe test: it changes the displacement direction gradually, through a "
                 "series of steps, instead of in one abrupt turn.")
        self.say("It first appeared in physical experiments as the loop test, a closed loop of displacements. More "
                 "recently, Taiebat and Carter, and Shen and colleagues, used a modified swipe test, easing off the "
                 "first degree of freedom with a sine function while easing in the other with a cosine.")
        self.say("Whatever the name, the key principle is the same: change the direction of displacement gradually. "
                 "The sequential swipe is a discrete version, where you control how gradual the change is through the "
                 "number of swipes.")
        self.clear_stage()
        self.header("7.3 · Start with two swipes (guide p. 110)")
        self.tag("thesis")
        ax = Axes(x_range=(0, 1.2, 0.5), y_range=(0, 1.2, 0.5), x_length=4.6, y_length=4.6,
                  axis_config=dict(color=MUTED, stroke_width=2, include_tip=False),
                  x_axis_config=dict(include_numbers=False), y_axis_config=dict(include_numbers=False)
                  ).shift(LEFT * 3.4 + DOWN * 0.4)
        xl = MathTex("S_z", font_size=30, color=INK).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex("S_y", font_size=30, color=INK).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        o = ax.c2p(0, 0)
        a0 = Arrow(o, ax.c2p(1.0, 0), buff=0, color=MUTED, stroke_width=5)
        a1 = Arrow(o, ax.c2p(np.cos(PI / 4), np.sin(PI / 4)), buff=0, color=GOLD, stroke_width=5)
        a2 = Arrow(o, ax.c2p(0, 1.0), buff=0, color=GREEN, stroke_width=5)
        self.say("Let psi be the angle between the current displacement increment and the previous one, kept the "
                 "same for every step. Start from a pure S z push.", GrowArrow(a0))
        arc1 = Arc(radius=0.9, start_angle=0, angle=PI / 4, arc_center=o, color=GOLD)
        p1 = MathTex(r"\psi=\tfrac{\pi}{4}", font_size=28, color=GOLD).next_to(arc1, RIGHT, buff=0.1)
        self.say("A two swipe test in the first quadrant uses psi equal to pi over four. Swipe one: delta S y over "
                 "delta S z is tan of pi over four, which is one.", GrowArrow(a1), Create(arc1), FadeIn(p1))
        self.say("Swipe two: tan of pi over two, infinity, a pure S y push.", GrowArrow(a2))
        rhs = bullets(["swipe 1: δS_y/δS_z = tan(π/4) = 1", "swipe 2: δS_y/δS_z = tan(π/2) = ∞ (pure S_y)"],
                      width_chars=34, size=24).to_edge(RIGHT, buff=0.6)
        self.play(FadeIn(rhs), run_time=0.6)
        self.clear_stage()
        self.board("Eq. 7.1: in which direction is swipe i?",
                   [(r"\psi=\frac{\psi_t}{m}\qquad(\text{e.g. }\psi_t=\pi/2\ \Rightarrow\ \psi=\pi/(2m))",
                     "Equation 7.1 answers: in which direction should the foundation be pushed during each step of an "
                     "m step swipe? If the whole swipe turns through a total angle psi t, here pi over two, each step "
                     "turns by psi t over m."),
                    (r"\left(\frac{\delta S_y}{\delta S_z}\right)_i=\tan\!\left(\frac{i\,\psi_t}{m}\right),"
                     r"\qquad 1\le i\le m\qquad(7.1)",
                     "So the direction of the i-th swipe is: delta S y over delta S z equals tan of i psi t over m, for "
                     "i from one to m."),
                    (r"\theta_i=\frac{i\,\psi_t}{m}\ \text{ is the angle of swipe } i \text{ to the } S_z\text{ axis}",
                     "In other words, swipe i makes the angle theta i equals i psi t over m with the S z axis, and tan "
                     "theta i is the ratio of the two components."),
                    (r"m=1:\ \ \tan(\psi_t)\ \Rightarrow\ \text{the single swipe is the special case } m=1",
                     "The bigger m is, the gentler each turn. And set m to one: a single abrupt turn. So the single "
                     "swipe is just the special case m equals one.")],
                   kind="derivation")
        self.header("7.3 · Worked example: m = 8, ψ_t = π/2 (guide p. 111)")
        self.tag("worked")
        th, tn = swipe_angles(8)
        ax = Axes(x_range=(0, 1.15, 0.5), y_range=(0, 1.15, 0.5), x_length=4.4, y_length=4.4,
                  axis_config=dict(color=MUTED, stroke_width=2, include_tip=False),
                  x_axis_config=dict(include_numbers=False), y_axis_config=dict(include_numbers=False)
                  ).shift(LEFT * 4.0 + DOWN * 0.5)
        self.play(Create(ax), FadeIn(MathTex("S_z", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1)),
                  FadeIn(MathTex("S_y", font_size=28).next_to(ax.y_axis, UP, buff=0.1)), run_time=0.6)
        arrows = VGroup(*[Arrow(ax.c2p(0, 0), ax.c2p(np.cos(t), np.sin(t)), buff=0, color=GOLD, stroke_width=4,
                                max_tip_length_to_length_ratio=0.12) for t in th])
        rows = [["i", "θᵢ", "δS_y/δS_z"]] + [[str(i + 1), f"{np.degrees(t):.2f}°",
                                              "∞" if np.isinf(v) else f"{v:.3f}"] for i, (t, v) in enumerate(zip(th, tn))]
        tb = table(rows, [0.8, 1.9, 2.2], size=20).to_edge(RIGHT, buff=0.8)
        self.say("Let's do one. m equals eight, total turn pi over two. Each step turns by ninety over eight, which is "
                 "11.25 degrees.", FadeIn(tb), run_time=1.0)
        self.say("The directions are 11.25, 22.5, 33.75, 45, 56.25, 67.5, 78.75 and 90 degrees.",
                 LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=4.0)
        self.say("And the ratios: 0.199, 0.414, 0.668, one, 1.497, 2.414, 5.027, and infinity, a pure S y push.")
        self.clear_stage()
        a, b = swipe_increment(2, 8)
        self.board("Writing each step as length × unit direction",
                   [(r"\tan 90^\circ=\infty\ \Rightarrow\ \text{use }(\delta S_z,\delta S_y)=\ell\,(\cos\theta_i,"
                     r"\sin\theta_i)",
                     "Since tan of 90 degrees is infinite, it's best to write each increment as a length times a unit "
                     "direction: cos theta and sin theta."),
                    (r"\ell=0.1D\ \ (\text{the length used later})",
                     "With the length used later in the chapter, 0.1 D,"),
                    (rf"\text{{swipe 2: }}\delta S_z=0.1D\cos 22.5^\circ={a:.3f}D,\quad \delta S_y=0.1D\sin 22.5^\circ"
                     rf"={b:.3f}D",
                     f"swipe two is delta S z equals 0.1 D times cos 22.5 degrees, that's 0.092 D, and delta S y equals "
                     f"0.1 D times sin 22.5 degrees, that's 0.038 D.")],
                   kind="worked")
        self.header("7.3 · How many swipes? Our toy says ... (our calculation)")
        self.tag("illustration")
        ax = load_axes(xr=(0, 1.1, 0.25), yr=(0, 1.15, 0.25), xl=5.4, yl=4.4).shift(LEFT * 3.0 + DOWN * 0.3)
        env = toy_envelope(ax[0], color=INK, width=5)
        self.play(FadeIn(ax), Create(env), run_time=0.8)
        gaps = {}
        legend = VGroup()
        for m in (1, 2, 8, 16):
            path, k = toy_swipe(m)
            gaps[m] = max(gap(p) for p in path[k:])
            pl = path_line(ax[0], path[k - 1:], color=MCOL[m], width=3)
            lab = T(f"m = {m}: biggest drop {gaps[m]:.3f}", size=22, color=MCOL[m])
            legend.add(lab)
            legend.arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.5).shift(UP * 0.8)
            spoken = {1: "First the single swipe, m equals one: the deep sag we met before.",
                      2: "Two swipes: the sag roughly halves.",
                      8: "Eight swipes: you can barely see it.",
                      16: "Sixteen: essentially on the envelope."}[m]
            self.say(spoken, Create(pl), FadeIn(lab), run_time=3.0)
        self.say(f"The numbers, from our toy: the biggest drop below the envelope falls from {gaps[1]:.2f} with one "
                 f"swipe to {gaps[16]:.3f} with sixteen. More swipes, gentler turns, a path that hugs the envelope.")
        self.say("Every one of them ends at the same place, at the top of the parabola, where the normal points "
                 "straight along H, just as normality predicts for a final pure S y push.")
        self.clear_stage()
        self.check("Using Eq. 7.1, list the swipe directions of a 4-swipe test with ψ_t = π/2.",
                   options=["11.25°, 22.5°, 33.75°, 45°", "22.5°, 45°, 67.5°, 90°", "0°, 30°, 60°, 90°",
                            "45°, 90°, 135°, 180°"], correct=1,
                   explanation=["ψ = π/8 = 22.5°, so θᵢ = 22.5°, 45°, 67.5°, 90°, with δS_y/δS_z = 0.414, 1, 2.414 and "
                                "∞ (guide p. 117, question 3)."])
        self.recap(["Sequential swipe = loop test = modified swipe test: change the direction gradually.",
                    "Eq. 7.1: (δS_y/δS_z)ᵢ = tan(i ψ_t / m), 1 ≤ i ≤ m; each step turns by ψ = ψ_t/m.",
                    "m = 1 is the single swipe; m = 8, ψ_t = π/2 turns 11.25° per step.",
                    "Write each step as ℓ(cos θᵢ, sin θᵢ): swipe 2 of 8 with ℓ = 0.1D is (0.092D, 0.038D)."],
                   next_up="How many swipes are enough? A test against an exact answer.")


# =====================================================================================
class S10_StripFooting(C7Base):
    SECTION = "7.3 Testing m on a strip footing (Figs 7.3-7.4)"

    def construct(self):
        self.hook("To test a measuring tape, you measure something whose length you already know.",
                  ["Toys are fun, but the thesis wants real evidence.",
                   "So it tests the sequential swipe on a problem with an exact, textbook answer: a strip footing on "
                   "clay.",
                   "If the swipe can trace that, we can trust it."])
        self.section("Section 10", "Testing m on a strip footing",
                     "thesis Figs 7.3–7.4 · Green (1954) · guide pp. 111–112")
        self.header("7.3 · The test problem (thesis Fig. 7.3, guide p. 111)")
        self.tag("thesis")
        dom = Rectangle(width=8.0, height=4.0, stroke_color=MUTED, fill_color=SOIL, fill_opacity=0.25
                        ).shift(LEFT * 2.0 + DOWN * 0.8)
        grid = VGroup(*[Line(dom.get_corner(UL) + RIGHT * x, dom.get_corner(DL) + RIGHT * x, color=MUTED,
                             stroke_width=0.5) for x in np.linspace(0, 8, 21)[1:-1]],
                      *[Line(dom.get_corner(UL) + DOWN * y, dom.get_corner(UR) + DOWN * y, color=MUTED,
                             stroke_width=0.5) for y in np.linspace(0, 4, 11)[1:-1]])
        ft = Rectangle(width=0.8, height=0.12, fill_color=STEEL, fill_opacity=1, stroke_width=0
                       ).next_to(dom.get_top(), UP, buff=0)
        b1 = Brace(dom, DOWN, color=MUTED)
        b1t = MathTex("10D", font_size=28, color=MUTED).next_to(b1, DOWN, buff=0.1)
        b2 = Brace(dom, LEFT, color=MUTED)
        b2t = MathTex("5D", font_size=28, color=MUTED).next_to(b2, LEFT, buff=0.1)
        self.play(FadeIn(dom), Create(grid), FadeIn(ft), run_time=1.2)
        self.say("A surface strip footing: a long footing whose cross section deforms identically along its length, "
                 "so a two dimensional plane strain analysis is enough.")
        self.say("The domain is five D deep and ten D wide, meshed with 7200 quadratic, hybrid quadrilateral elements, "
                 "called C P E 8 H. The caption calls the strip's width the diameter, D.", FadeIn(b1), FadeIn(b1t),
                 FadeIn(b2), FadeIn(b2t))
        props = bullets(["von Mises, **k = sᵤ**, uniform", "**ν = 0.49**", "**E = 1000√3 sᵤ**", "**weightless** soil",
                         "footing: **rigid body** constraint"], width_chars=24, size=22).to_edge(RIGHT, buff=0.4)
        self.say("The soil is von Mises with k equal to s u everywhere, nu equals 0.49, Young's modulus is one "
                 "thousand root three s u, the soil is weightless, and the footing is a rigid body constraint on the "
                 "soil nodes beneath it.", FadeIn(props))
        self.clear_stage()
        self.why("Why those strange property values?",
                 ["**E = 1000√3 sᵤ**: a von Mises material with shear strength k has **uniaxial strength √3 k**, so E is "
                  "**1000 × the uniaxial strength** (G = E/(2(1+ν)) ≈ **580 sᵤ**).",
                  "**ν = 0.49**: nearly incompressible, as **undrained** clay is, while avoiding the **numerical "
                  "locking** of ν = 0.5; **hybrid** elements are designed for this.",
                  "**Weightless**: an all-round stress growing with depth balances gravity **without changing any "
                  "shear stress**, so the yield criterion doesn't see it (thesis)."],
                 kind="BUT WHY?")
        self.header("7.3 · The exact answer: Green (1954) (guide p. 112)")
        self.tag("background")
        ax = load_axes(xr=(0, 1.1, 0.25), yr=(0, 1.2, 0.25), xl=5.4, yl=4.2).shift(LEFT * 3.0 + DOWN * 0.4)
        self.play(FadeIn(ax), run_time=0.6)
        gf = MathTex(r"\frac{V}{Bs_u}=1+\pi-\arcsin h+\sqrt{1-h^2},\quad h=\frac{H}{Bs_u}\le1", font_size=30,
                     color=INK).to_edge(RIGHT, buff=0.3).shift(UP * 2.3)
        self.say("For a strip of width B on uniform undrained clay, Green's 1954 solution gives V over B s u equals "
                 "one plus pi, minus arc sine h, plus root of one minus h squared, where h is H over B s u, at most one.",
                 Write(gf))
        g = green_curve()
        gc = path_line(ax[0], g, color=GREEN, width=5)
        self.say("Normalise by the vertical capacity and draw it.", Create(gc), run_time=2.5)
        pts = bullets(["h = 0: V = (2 + π) B sᵤ = **5.14 B sᵤ** (Prandtl)",
                       "h = 1: V = (1 + π/2) B sᵤ, **exactly half**",
                       "below Ṽ = 0.5: the flat line **H̃ = 1**",
                       "they meet smoothly at **A = (0.5, 1)**"], width_chars=34, size=21
                      ).next_to(gf, DOWN, buff=0.4).align_to(gf, LEFT)
        self.say("At h equals zero, it's the Prandtl value, two plus pi, 5.14.", FadeIn(pts[0]))
        self.say("At h equals one, where the base slides at full adhesion, it's one plus pi over two: exactly half.",
                 FadeIn(pts[1]))
        A = Dot(ax[0].c2p(*POINT_A), color=GOLD, radius=0.09)
        Al = T("A", size=26, color=GOLD, weight=BOLD).next_to(A, UP, buff=0.1)
        self.say("Below V tilde equals one half, the envelope is the flat line H tilde equals one, the sliding limit, "
                 "and the curve meets it smoothly at point A, at one half, one.", FadeIn(pts[2]), FadeIn(pts[3]),
                 FadeIn(A), FadeIn(Al))
        self.clear_stage()
        self.why("Why does every swipe towards maximum H end exactly at point A?",
                 ["A swipe **ends** with a **pure S_y push**: its direction points along **H**.",
                  "By **normality**, the load stops changing where the **outward normal** points along **H**.",
                  "Along the curve, the normal **turns** towards H as you climb; it first becomes **vertical** at **A**.",
                  "From A on (the flat line), all further displacement can be **plastic**, so the load **stays at A**."],
                 kind="BUT WHY?")
        self.header("7.3 · What the thesis found (thesis Fig. 7.4, guide p. 111)")
        self.tag("thesis")
        res = bullets(["Swipes from **max V → max H** (Fig. 7.4a) and the **reverse** (Fig. 7.4b), with **m = 2, 8, 16** "
                       "besides the single swipe.",
                       "**All** swipes towards max H **end at point A**.",
                       "The **single swipe** under-predicts **slightly** on the first route and **badly** on the "
                       "second.",
                       "The **sequential** swipes track the envelope accurately **from either end**.",
                       "For **m ≥ 8** the path is **indistinguishable** from the exact envelope."], width_chars=64,
                      size=24)
        for i, ln in enumerate(["The thesis ran swipes from maximum V to maximum H, Figure 7.4a, and the reverse, "
                                "Figure 7.4b, with two, eight and sixteen swipes besides the single swipe.",
                                "Finding one: all swipes towards maximum H end at point A, just as we reasoned.",
                                "Finding two: the single swipe under-predicts slightly on the first route, and badly on "
                                "the second.",
                                "But the sequential swipes track the envelope accurately whichever end they start "
                                "from.",
                                "And finding three: for m of eight or more, the path is indistinguishable from the "
                                "exact envelope. So below some critical psi, the load path tracks the envelope with "
                                "negligible deviation."]):
            self.say(ln, FadeIn(res[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("7.3 · And the cost? (guide p. 112)")
        self.tag("thesis")
        ax = load_axes(xr=(0, 17, 4), yr=(0, 30, 10), xl=7.0, yl=3.6, xlab=r"m\ (\text{swipes})",
                       ylab=r"\text{extra time vs single swipe (\%)}").shift(LEFT * 1.4 + DOWN * 0.4)
        self.play(FadeIn(ax), run_time=0.6)
        pts = [(2, 19), (8, 24), (16, 28)]
        bars = VGroup(*[Rectangle(width=0.5, height=ax[0].y_axis.unit_size * p, fill_color=GOLD, fill_opacity=0.8,
                                  stroke_width=0).move_to(ax[0].c2p(m, p / 2)) for m, p in pts])
        labs = VGroup(*[T(f"{p}%", size=22, color=GOLD).next_to(b, UP, buff=0.1) for b, (m, p) in zip(bars, pts)])
        self.say("Compared with the single swipe, the extra total computing time was about 19 percent for two swipes, "
                 "24 for eight, and 28 for sixteen.", LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars],
                                                                  lag_ratio=0.3), FadeIn(labs), run_time=2.5)
        self.say("Eight times as many swipes as two, for five more percent. It grows ever more slowly with m, because "
                 "smaller turns need fewer increment cutbacks and equilibrium iterations: the solver isn't shocked by "
                 "each turn.")
        moral = self.box("thesis", "So it's more practical to pick an **arbitrary large number of swipes** (small ψ) "
                         "than to hunt for the **optimal ψ**, which would vary with the problem and the load state "
                         "anyway.", width_chars=60, size=22).to_edge(DOWN, buff=0.2)
        self.say("So the moral: don't hunt for the perfect psi, which would vary with the problem and the current load "
                 "state anyway. Just pick a large number of swipes.", FadeIn(moral))
        self.clear_stage()
        self.header("7.3 · A limitation (guide p. 112)")
        self.tag("thesis")
        lim = bullets(["**Taiebat & Carter (2010)** used **full displacement control** for the VHM envelope of a "
                       "surface footing.",
                       "With **no control over the load paths**, some **segments** of the envelope were **never "
                       "reached**; extra load-controlled tests were needed.",
                       "So: use the sequential swipe in **two dimensions only**, with **load control** on the others.",
                       "It's a tool for tracing **2D contours** of an envelope with **n ≥ 3** dimensions."],
                      width_chars=64, size=24)
        for i, ln in enumerate(["One limitation. Taiebat and Carter used full displacement control to find the V H M "
                                "envelope of a surface footing.",
                                "With no control over where the load paths went, some segments of the envelope were "
                                "never reached, and they needed extra load controlled tests.",
                                "So the sequential swipe should be used in two dimensions only, with load control on "
                                "any other dimensions.",
                                "Think of it as a tool for tracing two dimensional contours of an envelope that has "
                                "three or more dimensions, like slicing a rugby ball and tracing each slice."]):
            self.say(ln, FadeIn(lim[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Why is it sensible to choose a large number of swipes rather than search for the best ψ?",
                   options=["Large m is always exact", "Extra swipes cost little, and the best ψ varies anyway",
                            "Small m is unstable", "The thesis didn't test small m"], correct=1,
                   explanation=["16 swipes cost 28% extra against 19% for 2 (relative to a single swipe), and the "
                                "optimal ψ varies with the problem and the load state (guide p. 117, question 4)."])
        self.recap(["Strip footing in plane strain FEA: 7200 CPE8H elements, 5D × 10D, k = sᵤ, ν = 0.49, E = 1000√3 sᵤ.",
                    "Green (1954): Ṽ from 1 (Prandtl, 5.14) to 0.5 at point A (0.5, 1), then the flat line H̃ = 1.",
                    "All swipes to max H end at A; single swipe under-predicts; m ≥ 8 matches the exact envelope.",
                    "Cost: +19%, +24%, +28% for m = 2, 8, 16. Use it in 2D, with load control on other loads."],
                   next_up="Now the real test: two foundations in 3D.")


# =====================================================================================
class S11_SetUp(C7Base):
    SECTION = "7.4 Test set-up: circular footing and caisson on clay"

    def construct(self):
        self.hook("Two foundations, two computer programs, four procedures. How do you make it a fair race?",
                  ["A comparison is only as good as its set-up.",
                   "Same soil, same foundations, meshes of similar size, and a referee you can trust.",
                   "Let's build the race track."])
        self.section("Section 11", "Test set-up", "thesis Section 7.4 · Figs 7.5–7.6 · guide pp. 112–113")
        self.header("7.4 · Two very different foundations (guide p. 112)")
        self.tag("thesis")
        g1 = ground7(width=5.0, top=0.3, depth=3.0, x0=-3.4)
        f1 = footing_mini(D=2.0, top_y=0.3).shift(LEFT * 3.4)
        g2 = ground7(width=5.0, top=0.3, depth=3.0, x0=3.4)
        c2 = caisson_mini(D=2.0, L=2.0, top_y=0.3).shift(RIGHT * 3.4)
        t1 = T("rigid circular surface footing", size=24, color=INK).next_to(g1, UP, buff=0.6)
        t2 = T("rigid suction caisson", size=24, color=INK).next_to(g2, UP, buff=0.6)
        self.play(FadeIn(g1), FadeIn(f1), FadeIn(t1), run_time=0.8)
        self.say("Each procedure is used to find the planar V H M envelopes of two shallow foundations on undrained "
                 "clay, chosen because their envelopes are very different. On the left, a rigid circular surface "
                 "footing of diameter D.")
        self.play(FadeIn(g2), FadeIn(c2), FadeIn(t2), run_time=0.8)
        bL = Brace(c2[1], LEFT, color=GOLD)
        bLt = MathTex("L=D", font_size=28, color=GOLD).next_to(bL, LEFT, buff=0.1)
        ts = MathTex("t_s=0.005D", font_size=28, color=GOLD).next_to(c2, DOWN, buff=0.2).shift(RIGHT * 1.0)
        self.say("On the right, a rigid suction caisson of the same diameter, with skirt length L equal to D and skirt "
                 "thickness only 0.005 D: half a percent of the diameter. Thin!", FadeIn(bL), FadeIn(bLt), FadeIn(ts))
        self.clear_stage()
        self.header("7.4 · The soil (guide p. 112)")
        self.tag("thesis")
        soil = table([["", "FEA (Abaqus)", "FELA (OxLim)"],
                      ["yield criterion", "von Mises, k = sᵤ, uniform, associated flow", "same"],
                      ["before yield", "linear elastic: ν = 0.49, E = 1000√3 sᵤ", "rigid (no elastic properties)"],
                      ["weight", "weightless soil and foundations", "same"]], [2.8, 5.6, 4.2], size=20)
        self.play(FadeIn(soil), run_time=0.8)
        self.say("The soil is von Mises with associated flow, k equal to s u, uniform. F E A treats it as linear "
                 "elastic, perfectly plastic, with nu 0.49 and E one thousand root three s u.")
        self.say("F E L A treats it as rigid, perfectly plastic, since limit analysis needs no elastic properties. And "
                 "soil and foundations are weightless, because weight doesn't affect these capacities.")
        self.clear_stage()
        self.header("7.4 · The FEA models (thesis Fig. 7.5, guide p. 112)")
        self.tag("thesis")
        fea = table([["", "Surface footing", "Caisson"],
                     ["domain", "2.5D deep, radius 3D", "4.5D deep, radius 3D"],
                     ["elements", "about 40,000", "about 44,000"],
                     ["soil / foundation", "C3D8RH / C3D8R bricks", "same"],
                     ["model", "half model (symmetry)", "same"]], [3.2, 4.6, 4.0], size=21)
        self.play(FadeIn(fea), run_time=0.8)
        self.say("F E A in Abaqus. Brick elements, C 3 D 8 R for the foundation and their hybrid versions, C 3 D 8 R H, "
                 "for the nearly incompressible soil. A rigid body constraint makes the foundation rigid, and no "
                 "separation between foundation and soil is allowed.")
        self.say("Half models exploit symmetry: no radial movement on the curved outer faces, no out of plane "
                 "movement on the symmetry plane, and the base fixed. The surface footing's domain is 2.5 D deep with "
                 "radius 3 D, about forty thousand elements; the caisson's is 4.5 D deep, about forty four thousand.")
        self.say("And boundary effects are negligible: a larger domain hardly changes the uniaxial capacities.")
        slip = self.box("caution", "The thesis calls the elements **first-order, fully integrated**, but in Abaqus "
                        "naming the **“R”** means **reduced** integration. Name and description disagree: a slip that "
                        "doesn't affect the comparison (guide p. 112).", width_chars=60, size=22
                        ).to_edge(DOWN, buff=0.3)
        self.say("A small detective note from the guide: the thesis describes these elements as first order and fully "
                 "integrated, but in Abaqus naming the R stands for reduced integration. Name and description "
                 "disagree. It's a slip that doesn't affect the comparison, but now you know to read element names "
                 "carefully.", FadeIn(slip))
        self.clear_stage()
        self.header("7.4 · The FELA models (thesis Fig. 7.6, guide pp. 112–113)")
        self.tag("thesis")
        fl = table([["", "Surface footing", "Caisson"],
                    ["mesh refinement", "twice: about 6,500 → 25,000", "once: about 14,000 → 30,000"],
                    ["domain (deep × wide × thick)", "3.5D × 7D × 3.5D", "4.5D × 9D × 4.5D"],
                    ["extras", "“singularity facets” at the footing edge", "count kept close to FEA mesh"]],
                   [4.2, 4.6, 4.2], size=20)
        self.play(FadeIn(fl), run_time=0.8)
        self.say("F E L A in OxLim. TetGen builds a tetrahedral mesh, and the mesh adapts to where the maximum shear "
                 "strain rate of the upper bound velocity field varies: it refines where the mechanism is.")
        self.say("The surface footing's mesh, mostly unstructured with extra singularity facets around the footing "
                 "edge to help the bounds converge, is refined twice, from about 6500 to 25000 elements.")
        self.say("The caisson's is refined once, from about fourteen thousand to thirty thousand, keeping the count "
                 "comparable with the F E A mesh. The average of the bounds, the main thing compared with F E A, "
                 "typically changes little as the bounds converge.")
        self.clear_stage()
        self.board("How FELA brackets the answer (background)",
                   [(r"\text{Lower bound: stress field in equilibrium, nowhere above yield}\ \Rightarrow\ "
                     r"\lambda_{LB}\le\lambda^*",
                     "Lower bound theorem: any stress field that's in equilibrium with the loads and nowhere exceeds "
                     "the yield criterion carries a load no larger than the true collapse load. So F E L A maximises "
                     "over such fields."),
                    (r"\text{Upper bound: mechanism with work rate = dissipation}\ \Rightarrow\ "
                     r"\lambda_{UB}\ge\lambda^*",
                     "Upper bound theorem: any mechanism, a velocity field that fits the boundary conditions, gives, by "
                     "equating the external work rate to the internal dissipation, a load no smaller than the true one. "
                     "So F E L A minimises over mechanisms."),
                    (r"\lambda:\ \text{load multiplier (factor on the live loads that causes collapse)}",
                     "Lambda is the load multiplier: the factor by which the specified live loads must be increased to "
                     "cause collapse."),
                    (r"\text{LB: piecewise linear stresses; UB: piecewise linear velocities; both SOCPs (Mosek)}",
                     "In OxLim the lower bound uses a piecewise linear stress field and the upper bound a piecewise "
                     "linear velocity field. The von Mises criterion is a quadratic, cone shaped constraint, so both "
                     "problems are second order cone programs, solved with Mosek."),
                    (r"\text{best estimate}=\tfrac12(\lambda_{LB}+\lambda_{UB})",
                     "And the best estimate is the average of the two.")],
                   kind="background")
        self.check("Why does the FELA model need no Young's modulus or Poisson's ratio?",
                   options=["They're taken from the FEA model", "Limit analysis treats the soil as rigid, perfectly "
                            "plastic and finds the collapse load directly", "The soil is weightless",
                            "Because k = sᵤ"], correct=1,
                   explanation=["Collapse loads of a perfectly plastic body don't depend on its elastic properties, so "
                                "FELA treats the soil as rigid, perfectly plastic (guide p. 112)."])
        self.recap(["Rigid circular surface footing and suction caisson (L = D, t_s = 0.005D) on undrained clay.",
                    "Von Mises, k = sᵤ, associated flow; FEA: ν = 0.49, E = 1000√3 sᵤ; FELA: rigid-plastic; weightless.",
                    "FEA: Abaqus half models, about 40,000 / 44,000 bricks; note the C3D8R(H) naming slip.",
                    "FELA: OxLim adaptive meshes; LB (stresses) and UB (mechanisms) as cone programs; estimate = average."],
                   next_up="The loading plan, and where the numbers 120 and 22 come from.")


# =====================================================================================
class S12_LoadingPlan(C7Base):
    SECTION = "7.4 The loading plan"

    def construct(self):
        self.hook("120 probes and 22 increments. Where on earth do those numbers come from?",
                  ["The loading plan looks like bookkeeping. It isn't.",
                   "It decides what each procedure has to do, and so how fair the timing comparison is.",
                   "And there's a little correction to the thesis hiding in here too."])
        self.section("Section 12", "The loading plan", "thesis Section 7.4 · Fig. 7.7 · guide p. 113")
        self.header("7.4 · In order of increasing dimension (guide p. 113)")
        self.tag("thesis")
        order = VGroup(T("V, H, M alone", size=28, color=ACCENT), T("→", size=28, color=MUTED),
                       T("VH, VM, HM", size=28, color=GOLD), T("→", size=28, color=MUTED),
                       T("HM at fixed Ṽ", size=28, color=GREEN)).arrange(RIGHT, buff=0.35).shift(UP * 1.8)
        self.play(FadeIn(order), run_time=0.8)
        self.say("The envelopes were explored in order of increasing dimension. First the uniaxial loads, V, H and M on "
                 "their own. Then the two dimensional envelopes V H, V M and H M. Then the full V H M space, as H M "
                 "slices at fixed values of V tilde.")
        sym = bullets(["**VH, VM**: one **quadrant** suffices, by symmetry.",
                       "**HM**: two **adjoining quadrants** suffice."], width_chars=50, size=26).shift(DOWN * 0.4)
        self.say("Symmetry saves work. For V H and V M, one quadrant is enough: pushing left or right is the same.",
                 FadeIn(sym[0]))
        self.say("For H M, you need two adjoining quadrants, because H and M interact: the envelope is tilted, so "
                 "positive H with positive M is not the same as positive H with negative M.", FadeIn(sym[1]))
        self.clear_stage()
        self.header("7.4 · What each procedure does (guide p. 113)")
        self.tag("thesis")
        plan = table([["Procedure", "VH, VM (per quadrant)", "HM (two quadrants)"],
                      ["Displacement probe", "9 equally spaced directions", "17 directions"],
                      ["Sequential swipe", "Eq. 7.1: m = 8, ψ_t = π/2", "Eq. 7.1: m = 16, ψ_t = π"],
                      ["Single swipe", "Eq. 7.1: m = 1, ψ_t = π/2", "Eq. 7.1: m = 2, ψ_t = π"],
                      ["Load probe (FELA)", "9 equally spaced load directions", "17 load directions"]],
                     [3.4, 4.8, 4.2], size=20)
        self.play(FadeIn(plan), run_time=0.8)
        self.say("Displacement probes: nine equally spaced directions per quadrant. The sequential swipe takes the same "
                 "directions in sequence: an eight swipe sequence per quadrant, from Equation 7.1 with m equals eight "
                 "and psi t pi over two for V H and V M, or sixteen swipes through pi for H M.")
        self.say("The single swipe: Equation 7.1 with m equals one, or m equals two for H M. And the load probes in "
                 "F E L A: nine equally spaced load directions per quadrant.")
        inc = self.box("thesis", "Every displacement increment in the three FEA procedures had length **0.1D**, large "
                       "enough for the load to reach a **steady state**.", width_chars=60, size=22
                       ).to_edge(DOWN, buff=0.3)
        self.say("Every displacement increment in the three F E A procedures had length 0.1 D, chosen large enough for "
                 "the load to reach a steady state.", FadeIn(inc))
        self.clear_stage()
        self.header("7.4 · A correction, checked against thesis p. 129 (guide p. 113)")
        self.tag("worked")
        ax = Axes(x_range=(-1.2, 1.2, 0.5), y_range=(0, 1.2, 0.5), x_length=6.0, y_length=3.2,
                  axis_config=dict(color=MUTED, stroke_width=2, include_tip=False),
                  x_axis_config=dict(include_numbers=False), y_axis_config=dict(include_numbers=False)
                  ).shift(DOWN * 0.9 + LEFT * 2.2)
        xl = MathTex("S_y", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex(r"D\Theta_x", font_size=28).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.6)
        th = np.linspace(0, PI, 17)
        fan = VGroup(*[Arrow(ax.c2p(0, 0), ax.c2p(np.cos(t), np.sin(t)), buff=0, color=GOLD, stroke_width=3,
                             max_tip_length_to_length_ratio=0.12) for t in th])
        rule = MathTex(r"\tan\theta_i=\frac{\delta(D\Theta_x)}{\delta S_y}\quad\text{(not }"
                       r"\frac{\delta S_y}{D\,\delta\Theta_x}\text{)}", font_size=30, color=INK
                       ).to_edge(RIGHT, buff=0.3).shift(UP * 1.6)
        self.say("For H M loading, the thesis replaces delta S y over delta S z in Equation 7.1 by delta of D theta x "
                 "over delta S y, checked against the thesis's own page 129. Not the other way up.", Write(rule))
        self.say("So the angle is measured from the S y axis, and the sixteen swipes turn from plus S y, through pure "
                 "rotation, to minus S y, covering D theta x greater than or equal to zero, as in thesis Figure 7.7.",
                 LaggedStart(*[GrowArrow(a) for a in fan], lag_ratio=0.1), run_time=3.0)
        dn = para("Why D Θ_x? Multiplying the rotation by the diameter gives it **units of length**, comparable with "
                  "S_y.", width_chars=30, size=22).next_to(rule, DOWN, buff=0.5)
        self.say("And why D times theta x? Rotation is an angle, with no units. Multiplying by the diameter gives it "
                 "units of length, so it's comparable with S y, and an angle between them makes sense.", FadeIn(dn))
        self.clear_stage()
        p, s = probe_counts()
        self.board("Where the counts in Table 7.2 come from (worked here)",
                   [(r"\text{directions } i=0..m:\ \ \text{VH: }9,\ \ \text{VM: }9,\ \ \text{HM: }17",
                     "With directions i from zero to m, a V H or V M quadrant has nine directions, zero to eight, and the "
                     "H M half plane has seventeen, zero to sixteen."),
                    (rf"9+9+17+5\times17={p}\ \text{{probes}}",
                     "Add the H M slices at five values of V tilde, seventeen each. Nine plus nine plus seventeen plus "
                     "eighty five: one hundred and twenty probes."),
                    (r"\text{single swipe: only the first and last direction of each quadrant}",
                     "The single swipe uses only the first and last direction of each quadrant:"),
                    (rf"2+2+3+5\times3={s}\ \text{{increments}}",
                     "two plus two plus three plus fifteen: twenty two increments. Both match Table 7.2.")],
                   kind="worked")
        self.header("7.4 · Full VHM: mixed control (guide p. 113)")
        self.tag("thesis")
        ax = load_axes(xr=(-1.2, 1.2, 0.5), yr=(-1.2, 1.2, 0.5), xl=4.6, yl=4.6, xlab=r"\tilde H",
                       ylab=r"\tilde M", numbers=False).shift(LEFT * 3.2 + DOWN * 0.3)
        self.play(FadeIn(ax), run_time=0.6)
        rings = VGroup()
        cols = [ACCENT, GREEN, GOLD, ORANGE, RED]
        for lev, c in zip(HM_LEVELS, cols):
            sc = float(np.interp(lev, [0.25, 0.5, 0.625, 0.75, 0.875], [1.0, 0.9, 0.78, 0.6, 0.38]))
            t = np.linspace(0, 2 * PI, 120)
            h = sc * np.cos(t)
            mm = sc * 0.8 * np.sin(t + 0.5)
            rings.add(VMobject(color=c, stroke_width=3).set_points_smoothly([ax[0].c2p(a, b) for a, b in zip(h, mm)]))
        labs = VGroup(*[T(f"Ṽ = {lev}", size=22, color=c) for lev, c in zip(HM_LEVELS, cols)]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=1.0)
        self.say("For the full V H M space, F E A uses mixed control: V under load control, held at a fixed level, "
                 "while H and M are under displacement control and swiped.")
        self.say("That gives H M contours at V tilde equal to 0.25, 0.5, 0.625, 0.75 and 0.875. F E L A probes H M "
                 "load space at the same fixed V levels. Sketch only: the shapes here are illustrative.",
                 LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), FadeIn(labs), run_time=3.0)
        self.say("Notice this is exactly the limitation from the strip footing test, put into practice: swipe in two "
                 "dimensions, and hold the third under load control.")
        self.clear_stage()
        self.check("Where do the 22 single-swipe increments of Table 7.2 come from?",
                   options=["22 random directions", "2 + 2 + 3 + 5 × 3: first and last direction of each quadrant",
                            "120 / 5.5", "9 + 9 + 4"], correct=1,
                   explanation=["VH and VM need 2 each, HM needs 3 (it spans two quadrants), and HM is repeated at five "
                                "Ṽ levels: 2 + 2 + 3 + 15 = 22 (guide p. 117, question 6)."])
        self.recap(["Order: uniaxial → VH, VM, HM → HM at fixed Ṽ; symmetry: one quadrant (VH, VM), two (HM).",
                    "Probes: 9 directions per quadrant (17 for HM); sequential swipe m = 8 (π/2) or 16 (π); single "
                    "swipe m = 1 or 2.",
                    "HM uses tan θ = δ(DΘ_x)/δS_y, from +S_y through pure rotation to −S_y (corrected, thesis p. 129).",
                    "120 = 9 + 9 + 17 + 85 probes; 22 = 2 + 2 + 3 + 15 increments; 0.1D per increment."],
                   next_up="The results: first, pure V, H and M (Table 7.1).")
