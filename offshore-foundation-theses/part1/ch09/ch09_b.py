"""Part I, Chapter 9 (scenes 6-10): the 3DFE model of the surface footing, the swipe-test programme
(Definition 9.1), the direction angle alpha_HM' (Definition 9.2), validation (Table 9.1, Appendix A.3) and the
trends of the footing envelopes (thesis Figs 9.4-9.7).

Source: guide pp. 148-151 (thesis Sections 9.1.2-9.1.3). The finite element background (locking, hybrid
elements, limit theorems), the percentage observations on Table 9.1 and the mirror argument for alpha = pi/2
are the guide's own additions. The envelope drawings in S10 are our plots of Eq. 9.5 (the thesis figures are
not reproduced)."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S06_FootingFE(C9Base):
    SECTION = "9.1.2 The 3DFE model of the surface footing"

    def construct(self):
        self.hook("Clay is meant to be incompressible. So why does the model tell it to have a Poisson's ratio of "
                  "0.49, and not 0.5?",
                  ["Before trusting any envelope, we need to trust the model that traced it.",
                   "So let's build the finite element model piece by piece: the mesh, the soil, the elements, the "
                   "footing.",
                   "And for each choice, we'll ask the question every examiner loves: why that, and not something "
                   "else?"])
        self.section("Section 6", "The finite element model of the footing",
                     "thesis Section 9.1.2 · guide pp. 148–149")
        self.header("9.1.2 · The mesh (guide p. 148)")
        self.tag("thesis")
        soil = Rectangle(width=9.0, height=3.75, color=SOIL, fill_color=SOIL, fill_opacity=0.25,
                         stroke_width=3).shift(DOWN * 0.9)
        foot = Rectangle(width=1.5, height=0.18, color=STEEL, fill_color=STEEL, fill_opacity=1).next_to(
            soil, UP, buff=0).shift(UP * 0.0)
        grid = VGroup(*[Line(soil.get_corner(UL) + RIGHT * (9.0 * i / 24), soil.get_corner(DL) + RIGHT * (9.0 * i / 24),
                             stroke_width=0.6, color=MUTED) for i in range(1, 24)],
                      *[Line(soil.get_corner(UL) + DOWN * (3.75 * j / 10), soil.get_corner(UR) + DOWN * (3.75 * j / 10),
                             stroke_width=0.6, color=MUTED) for j in range(1, 10)])
        dW = DoubleArrow(soil.get_corner(DL) + DOWN * 0.3, soil.get_corner(DR) + DOWN * 0.3, buff=0, color=INK,
                         stroke_width=3, tip_length=0.2)
        lW = MathTex(r"6D", font_size=34, color=INK).next_to(dW, DOWN, buff=0.1)
        dH = DoubleArrow(soil.get_corner(UR) + RIGHT * 0.3, soil.get_corner(DR) + RIGHT * 0.3, buff=0, color=INK,
                         stroke_width=3, tip_length=0.2)
        lH = MathTex(r"2.5D", font_size=34, color=INK).next_to(dH, RIGHT, buff=0.1)
        lF = T("rigid footing, diameter D", size=22, color=STEEL).next_to(foot, UP, buff=0.25)
        self.say("Here's the model, in Abaqus. A cylinder of soil, six footing diameters wide and two and a half "
                 "diameters deep, with the circular footing sitting on top.", FadeIn(soil), FadeIn(grid),
                 GrowFromCenter(dW), FadeIn(lW), GrowFromCenter(dH), FadeIn(lH))
        self.say("The domain is big enough that its boundaries don't interfere with the failure mechanism under the "
                 "footing. The mesh is refined near the footing, where the action is.", FadeIn(foot), FadeIn(lF))
        self.clear_stage()
        self.header("9.1.2 · Soil, elements and footing (guide p. 148)")
        self.tag("thesis")
        t = table([["Ingredient", "Choice in the thesis"],
                   ["Soil", "homogeneous, isotropic, linear elastic–perfectly plastic"],
                   ["Strength", "uniform sᵤ, von Mises, associated flow"],
                   ["Weight", "soil and footing weightless"],
                   ["Elastic constants", "ν = 0.49,  E = 1000√3 sᵤ"],
                   ["Elements", "C3D8H: 8-node bricks, fully integrated, hybrid"],
                   ["Footing", "rigid body constraint, reference point at base centre"],
                   ["Interface", "tie constraints: no separation, no slip"]],
                  [3.4, 8.4], size=22)
        self.play(FadeIn(t), run_time=1.0)
        self.say("Now the ingredients. The soil is homogeneous, isotropic and linear elastic perfectly plastic, with "
                 "a uniform undrained shear strength s u, the von Mises yield criterion and an associated flow rule.")
        self.say("Soil and footing are weightless, because soil weight doesn't affect the failure states of this "
                 "undrained, cohesive problem. Poisson's ratio is 0.49 and Young's modulus is one thousand root three "
                 "s u. The elements are C 3 D 8 H: first order, fully integrated, linear brick elements.")
        self.say("And the footing is made fully rigid with a rigid body constraint, with its reference point at the "
                 "centre of its base. Tie constraints stop the soil separating from the footing.")
        self.clear_stage()
        self.why("So why ν = 0.49 and hybrid elements, when clay is incompressible?",
                 ["Undrained clay **cannot change volume**, so ideally **ν = 0.5**.",
                  "Then the bulk modulus **K = E / (3(1 − 2ν))** is **infinite**.",
                  "Ordinary displacement elements then **lock**: they become far too stiff and predict loads that are "
                  "**far too high**.",
                  "So use **ν just below 0.5** and **hybrid** elements (the **H** in C3D8H), which carry the "
                  "**pressure** as a separate unknown.",
                  "Background: standard finite element practice, not from the thesis."],
                 kind="BUT WHY?",
                 narration=["Great question. Undrained clay can't change volume, so ideally Poisson's ratio would be "
                            "exactly a half.",
                            "But look at the bulk modulus, E over three times one minus two nu. At nu equals a half, "
                            "that's E over zero: infinite.",
                            "And ordinary displacement elements, asked to be perfectly incompressible, lock. They "
                            "become far too stiff and predict loads that are far too high. A bit like trying to fold "
                            "a sheet of steel.",
                            "So the standard trick is a Poisson's ratio just below a half, together with hybrid "
                            "elements, the H in C 3 D 8 H, which carry the pressure as a separate unknown and stay "
                            "well behaved.",
                            "That's standard finite element practice, which the guide adds as background."])
        self.board("Why E can be anything (background, guide p. 148)",
                   [(r"K=\frac{E}{3(1-2\nu)}=\frac{E}{3(0.02)}\approx 17E",
                     "First, with nu equals 0.49, the bulk modulus is about seventeen times Young's modulus. Very "
                     "stiff in volume, but finite. Nearly incompressible, without locking."),
                    (r"\text{collapse load of an EPP body: independent of }E",
                     "Second, the limit theorems of plasticity say the collapse load of an elastic perfectly plastic "
                     "body doesn't depend on its elastic stiffness. Stiffness only changes how much displacement you "
                     "need to reach collapse. That's why the thesis could set E arbitrarily, citing Chen and Liu, "
                     "1990."),
                    (r"\sigma_Y^{\rm vM}=\sqrt3\,k=\sqrt3\,s_u\ \Rightarrow\ E=1000\,\sigma_Y",
                     "And why the odd looking one thousand root three s u? The von Mises uniaxial yield stress is "
                     "root three k, which is root three s u. So E is simply a thousand times the yield stress. A "
                     "tidy, stiff choice.")],
                   kind="background")
        self.why("Why a rigid body constraint, and why tie the interface?",
                 ["Steel is **far stiffer** than soft clay, so the footing **moves as a block**: 3 translations + 3 "
                  "rotations of **one reference point**.",
                  "Loads and displacements are then **six numbers** at the RP: exactly the **6DoF** of a macro "
                  "element.",
                  "Ties: **no separation**, so the footing can carry **tension** (suction), matching the assumption "
                  "in **Section 1**."],
                 kind="BUT WHY?")
        self.check("Which of these would change the 3DFE collapse load of this footing?",
                   ["Doubling Young's modulus E", "Doubling the undrained shear strength sᵤ",
                    "Changing ν from 0.49 to 0.48", "Halving the soil's unit weight"], correct=1,
                   explanation=["Only s u. Collapse loads scale directly with s u. E only changes the displacement "
                                "needed to reach collapse, a small change in nu barely matters, and the soil is "
                                "weightless anyway."])
        self.recap(["mesh **6D × 2.5D**, von Mises EPP soil with **associated** flow, weightless",
                    "**ν = 0.49** + hybrid **C3D8H**: nearly incompressible **without locking**",
                    "**E** doesn't change collapse loads; rigid footing, **tied** interface"],
                   next_up="Next: what loads were actually applied, and how.")


# =====================================================================================
class S07_SwipeProgram(C9Base):
    SECTION = "9.1.2 The test programme: Definition 9.1"

    def construct(self):
        self.hook("You can't draw a shape in six dimensions. So how do you explore one?",
                  ["The failure envelope of the footing lives in a six dimensional load space.",
                   "Nobody can see that. Not even your lecturer, sadly.",
                   "So the thesis slices it, like a loaf of bread. Here's how."])
        self.section("Section 7", "The swipe-test programme",
                     "thesis Section 9.1.2 · Definition 9.1 · guide p. 148")
        self.definition("Definition 9.1 — m-swipe sequential swipe test",
                        "A sequential swipe test with m equally spaced displacement increments in each quadrant of "
                        "displacement space, as described in Chapter 7.",
                        spoken="Definition 9.1. An m swipe sequential swipe test is a sequential swipe test with m "
                               "equally spaced displacement increments in each quadrant of displacement space, as in "
                               "Chapter 7.",
                        note="A sequential swipe turns the direction of the imposed displacement a little at each step, "
                             "so the load point travels along the failure envelope instead of probing it point by "
                             "point. [S18 Def. 9.1; G p. 148]")
        self.header("9.1.2 · How a swipe walks round the envelope (illustration)")
        self.tag("worked")
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 5.0, 5.0, r"\tilde H", r"\tilde M").shift(LEFT * 3 +
                                                                                                     DOWN * 0.2)
        env = poly_from_points(ax[0], section_HM(lambda h, m: f4_footing(0, 0, h, m)), color=MUTED, width=3)
        self.play(FadeIn(ax), Create(env))
        pts = section_HM(lambda h, m: f4_footing(0, 0, h, m), n=65)
        dots = VGroup(*[Dot(ax[0].c2p(x, y), color=GOLD, radius=0.05) for x, y in pts[:17]])
        txt = bullets(["**1.** push in one displacement direction until the load **stops growing**: a point on the "
                       "envelope",
                       "**2.** turn the displacement direction a little (one of **m** steps per quadrant)",
                       "**3.** the load **slides along** the envelope to the next point",
                       "**16 swipes** per quadrant ⇒ a dense HM contour in **one run**"],
                      width_chars=30, size=23).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.2)
        self.say("Here's the idea from Chapter 7. Push the footing in one displacement direction until the load stops "
                 "growing. That gives a point on the envelope.", FadeIn(txt[0]), FadeIn(dots[0]))
        self.say("Then turn the displacement direction a little, and keep pushing. The load doesn't drop back inside; "
                 "it slides along the envelope to a new point.", FadeIn(txt[1]), FadeIn(txt[2]))
        self.say("Repeat, sixteen steps per quadrant, and you trace a whole H M contour in a single run.",
                 LaggedStart(*[FadeIn(d) for d in dots[1:]], lag_ratio=0.15), FadeIn(txt[3]), run_time=3)
        self.clear_stage()
        self.header("9.1.2 · Part 1: uniaxial capacities (guide p. 148)")
        self.tag("thesis")
        u = table([["Capacity", "What was prescribed", "Size"],
                   ["Q₀", "twist Θ_z", "0.1 rad"],
                   ["V₀", "vertical settlement S_z", "0.1 D"],
                   ["H₀", "horizontal slide S_H", "0.1 D"],
                   ["M₀", "rotation Θ", "0.1 rad"]], [2.4, 5.4, 2.6], size=24)
        self.play(FadeIn(u))
        self.say("The test programme had two parts. First, the uniaxial capacities, Q nought, V nought, H nought and "
                 "M nought. A translation of a tenth of a diameter, or a rotation of a tenth of a radian, was "
                 "prescribed along the relevant axis. For example the vertical settlement S z for V nought.")
        self.say("That's large enough for the load to reach a steady value. And a steady value under increasing "
                 "displacement is exactly what capacity means for an elastic perfectly plastic body.")
        self.clear_stage()
        self.header("9.1.2 · Part 2: sixteen HM slices (guide p. 148)")
        self.tag("thesis")
        g = VGroup()
        for i, Qv in enumerate([0, 0.25, 0.5, 0.75]):
            for j, Vv in enumerate([0, 0.25, 0.5, 0.75]):
                sq = Square(0.9, color=ACCENT, stroke_width=2, fill_opacity=0.08).move_to(
                    RIGHT * (j - 1.5) * 1.15 + DOWN * (i - 1.5) * 1.05 + LEFT * 2.6 + DOWN * 0.4)
                c = poly_from_points(Axes(x_range=[-1.3, 1.3], y_range=[-1.3, 1.3], x_length=0.8,
                                          y_length=0.8).move_to(sq),
                                     section_HM(lambda h, m, Q=Qv, V=Vv: f4_footing(Q, V, h, m), n=60),
                                     color=GOLD, width=2)
                g.add(VGroup(sq, c))
        colV = VGroup(*[MathTex(r"\tilde V=%s" % v, font_size=22, color=INK).next_to(g[j], UP, buff=0.1)
                        for j, v in enumerate(["0", "0.25", "0.5", "0.75"])])
        rowQ = VGroup(*[MathTex(r"\tilde Q=%s" % q, font_size=22, color=INK).next_to(g[4 * i], LEFT, buff=0.15)
                        for i, q in enumerate(["0", "0.25", "0.5", "0.75"])])
        self.say("Second, the H M envelopes. Sixteen swipe sequential swipe tests in the H M plane, while the torque "
                 "and the vertical load were held constant by load control.", FadeIn(colV), FadeIn(rowQ))
        self.say("Four torque levels, zero, a quarter, a half and three quarters, times four vertical load levels, "
                 "gives sixteen combinations. Here they are, drawn from the formula we'll fit later. Notice how they "
                 "shrink going right, with V, and going down, with Q.",
                 LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.08), run_time=3)
        side = self.box("idea", "Think of the 6DoF envelope as a closed **shell**. Hold Q and V fixed and trace its "
                        "**outline** in the HM plane. **16 slices** give a good picture of the whole shell.",
                        width_chars=24, size=23).to_edge(RIGHT, buff=0.4)
        self.say("In plain words: think of the six dimensional envelope as a closed shell. Hold the torque and the "
                 "vertical load fixed and trace its outline in the plane of horizontal load and moment. Sixteen "
                 "slices give a good picture of the whole shell.", FadeIn(side))
        self.clear_stage()
        self.why("Why hold Q and V by load control, but drive H and M by displacement?",
                 ["Load control fixes **where** you slice: exactly **Q̃ = 0.25**, **Ṽ = 0.5**, and so on.",
                  "Displacement control can **reach** the envelope and **stay on it**: under load control the "
                  "solution would **run away** at capacity.",
                  "So: **load** on the axes you slice at, **displacement** on the axes you swipe in."],
                 kind="BUT WHY?")
        self.recap(["**Def. 9.1**: m-swipe = m displacement increments per quadrant",
                    "uniaxial runs: **0.1D** or **0.1 rad** until the load is steady",
                    "**16-swipe** HM tests at **4 × 4** levels of Q̃ and Ṽ = **16 slices** of the shell"],
                   next_up="Next: when H and M aren't in one plane, how do we say which way they point?")


# =====================================================================================
class S08_AlphaHM(C9Base):
    SECTION = "9.1.2 Definition 9.2: the direction angle alpha_HM'"

    def construct(self):
        self.hook("A horizontal load and a moment, at right angles. Is that one loading case, or two? Or three?",
                  ["Under six degree of freedom loading, H and M don't have to lie in one plane.",
                   "So we need a way to describe their relative direction.",
                   "The obvious angle turns out to be useless. Let's find out why."])
        self.section("Section 8", "Which way do H and M point?",
                     "thesis Section 9.1.2 · Definition 9.2 · Fig. 9.2 · guide pp. 148–149")
        self.definition("Definition 9.2 — Hᵢ, Mⱼ, M′ⱼ, α_HM′",
                        "Hᵢ and Mⱼ are the lateral load and the moment along general horizontal axes i and j. Only "
                        "their relative direction matters. α_HM′ is the angle between the Hᵢ axis and the M′ⱼ axis, "
                        "where M′ⱼ is clockwise orthogonal to the Mⱼ axis.",
                        formula=r"\alpha_{HM'}=\angle\big(H_i,\ M'_j\big),\qquad M'_j\perp M_j\ \text{(clockwise)}",
                        spoken="Definition 9.2. H i and M j are the lateral load and the moment along some general "
                               "horizontal axes i and j. Only their relative direction matters, and it's measured by "
                               "alpha H M prime: the angle between the H i axis and the M prime j axis, where M prime "
                               "j is clockwise orthogonal, at right angles, to the M j axis.",
                        note="α_HM′ = 0 is the standard planar HM case of Butterfield et al. (1997). [S18 Def. 9.2, "
                             "Fig. 9.2; G pp. 148–149]")
        self.clear_stage()
        self.why("Why not just use the angle between H and M?",
                 ["In planar HM loading that angle is **always 90°**, whether H and M are **positive or negative**.",
                  "So it would say all **four HM quadrants** behave the same. They **don't** (Eq. 9.1: **1.10 vs "
                  "0.81**).",
                  "With M′ instead: H with M′ is **0°**, −H with M′ is **180°**.",
                  "The new angle **tells the quadrants apart**."],
                 kind="BUT WHY?")
        self.header("9.1.2 · Seeing M′ (guide p. 149)")
        self.tag("interpretation")
        disk = Ellipse(width=4.6, height=1.5, color=STEEL, fill_color=STEEL, fill_opacity=0.3).shift(DOWN * 0.4)
        o = disk.get_center()
        Mv = Arrow(o, o + RIGHT * 2.4, buff=0, color=GOLD, stroke_width=7)
        Ml = MathTex(r"\vec M_j", font_size=36, color=GOLD).next_to(Mv, RIGHT, buff=0.1)
        rot = Arc(radius=0.55, start_angle=-PI / 2, angle=1.6 * PI, color=GOLD, stroke_width=4).move_to(
            o + RIGHT * 1.3).stretch(0.45, 1)
        Mp = Arrow(o, o + DOWN * 0.0 + UP * 1.0 + LEFT * 0.0, buff=0, color=PURPLE, stroke_width=7)
        Mp.put_start_and_end_on(o, o + np.array([0.0, 1.2, 0]))
        Mpl = MathTex(r"\vec M'_j", font_size=36, color=PURPLE).next_to(Mp, UP, buff=0.1)
        self.play(FadeIn(disk))
        self.say("A moment is drawn as a vector along the axis the footing rocks about. Here, the gold arrow: the "
                 "footing rocks about this axis.", GrowArrow(Mv), FadeIn(Ml), Create(rot))
        self.say("Turn that vector through a right angle and you get M prime, in purple: the horizontal direction in "
                 "which the rocking actually moves the footing. The plane of rocking.", GrowArrow(Mp), FadeIn(Mpl))
        H0 = Arrow(o, o + np.array([0, 1.9, 0]), buff=0, color=ACCENT, stroke_width=5).shift(LEFT * 0.25)
        H0l = MathTex(r"\alpha_{HM'}=0", font_size=32, color=ACCENT).to_corner(UL, buff=0.9).shift(DOWN * 0.5)
        self.say("If the horizontal load points along M prime, alpha is zero. H acts in the plane of rocking, in the "
                 "same sense. That's ordinary planar loading.", GrowArrow(H0), FadeIn(H0l))
        Hpi = Arrow(o, o + np.array([0, -1.9, 0]), buff=0, color=RED, stroke_width=5).shift(LEFT * 0.25)
        Hpil = MathTex(r"\alpha_{HM'}=\pi", font_size=32, color=RED).next_to(H0l, DOWN, buff=0.2, aligned_edge=LEFT)
        self.say("Point it the other way and alpha is pi: still in the plane of rocking, but in the opposite sense.",
                 GrowArrow(Hpi), FadeIn(Hpil))
        Hh = Arrow(o, o + np.array([-2.3, 0, 0]), buff=0, color=GREEN, stroke_width=5)
        Hhl = MathTex(r"\alpha_{HM'}=\pi/2", font_size=32, color=GREEN).next_to(Hpil, DOWN, buff=0.2,
                                                                                aligned_edge=LEFT)
        self.say("And point it along the rocking axis itself, across the plane of rocking, and alpha is pi over two.",
                 GrowArrow(Hh), FadeIn(Hhl))
        self.clear_stage()
        self.header("9.1.2 · A signed measure (guide p. 149)")
        self.tag("interpretation")
        e = MathTex(r"\tilde H_i\,\tilde M_j\cos\alpha_{HM'}", font_size=56, color=GOLD).shift(UP * 1.4)
        self.play(Write(e))
        t = table([["α_HM′", "cos α", "Meaning"],
                   ["0", "+1", "in plane, same sense: the full product HM"],
                   ["π/2", "0", "H along the rocking axis: no in-plane interaction"],
                   ["π", "−1", "in plane, opposite sense: −HM"]], [1.8, 1.6, 8.0], size=22).next_to(e, DOWN, buff=0.5)
        self.say("So the product H times M times cos alpha is a signed measure of how much, and in which sense, H and "
                 "M work in the same plane. Plus the full product at zero, nothing at pi over two, minus the full "
                 "product at pi. It'll be the single most important variable in the new formulas.", FadeIn(t))
        self.clear_stage()
        self.header("9.1.2 · How non-planar points were made (guide p. 149, Fig. 9.3)")
        self.tag("thesis")
        b = bullets(["rotation **Θ_x** about the x-axis", "lateral displacement **S_H** along **α_SΘ = 0, π/4, π/2**",
                     "but the resulting **H** need not point along **S_H**: **α_SΘ ≠ α_HM′** in general",
                     "so runs at **α_SΘ = π/4** give a **spread** of α_HM′; each failure point carries its **own "
                     "measured** α_HM′"], width_chars=58, size=26)
        for i, x in enumerate(b):
            self.say(["To get failure points at different alphas, the swipe applied a rotation theta x about the x "
                      "axis,",
                      "while the lateral displacement S H was applied along three directions: alpha S theta equals "
                      "zero, pi over four and pi over two.",
                      "But here's the subtlety. The resulting horizontal load need not point along the displacement. "
                      "So alpha S theta and alpha H M prime are generally different.",
                      "That's why the runs at pi over four produce a spread of alpha H M prime values, and every "
                      "finite element failure point carries its own measured alpha."][i], FadeIn(x))
        self.why("How can the load point away from the displacement?",
                 ["Load and displacement are linked by a **stiffness matrix**: **dF = K dU**.",
                  "If **K** has **off-diagonal** terms, a displacement in one direction calls up loads in **others**.",
                  "Here, **yielding couples** sliding and rocking.",
                  "So a sideways push at 45° to the rocking axis gives an H whose direction depends on **how far "
                  "yielding has gone**.",
                  "Background, worked in the guide (p. 149)."],
                 kind="BUT HOW?")
        self.check("A footing rocks about the y-axis and is pushed horizontally along the y-axis. What is α_HM′?",
                   ["0", "π/4", "π/2", "π"], correct=2,
                   explanation=["Pi over two. Rocking about y moves the footing along x, so M prime is along x. A "
                                "horizontal load along y is at right angles to that: it acts along the rocking axis."])
        self.recap(["**M′ⱼ**: the moment axis turned clockwise by 90°, the **plane of rocking**",
                    "**α_HM′ = 0** planar same sense, **π** opposite sense, **π/2** along the rocking axis",
                    "**H̃ M̃ cos α_HM′**: signed in-plane interaction; measured per failure point"],
                   next_up="Next: does the model give the right answers where we know them?")


# =====================================================================================
class S09_Table91(C9Base):
    SECTION = "9.1.2 Validation: Table 9.1 and Appendix A.3"

    def construct(self):
        self.hook("Before you believe a finite element model, it has to pass an exam where you already know the "
                  "answers. So, how did this one do?",
                  ["We have exact answers for twisting and sliding a footing on clay, and very good bounds for the "
                   "rest.",
                   "Let's mark the model's homework.",
                   "And then do a bit of detective work on why it scores a few per cent high."])
        self.section("Section 9", "Validation: Table 9.1",
                     "thesis Section 9.1.2 · Table 9.1 · Appendix A.3 (Eqs A.10–A.13) · guide pp. 149–150")
        self.header("9.1.2 · Table 9.1 (guide p. 149)  ·  A = πD²/4")
        self.tag("thesis")
        rows = [["Method", "Q₀/(ADsᵤ)", "V₀/(Asᵤ)", "H₀/(Asᵤ)", "M₀/(ADsᵤ)"]]
        for k, v in TABLE_91.items():
            rows.append([k] + ["–" if x is None else ("1/3" if abs(x - 1 / 3) < 1e-9 else f"{x:g}") for x in v])
        t = table(rows, [3.6, 2.2, 2.0, 2.0, 2.2], size=22)
        self.play(FadeIn(t), run_time=1.0)
        self.say("Table 9.1 compares the finite element uniaxial capacities with analytical solutions, and with the "
                 "three dimensional finite element limit analysis, FELA, of Chapter 7. Remember, FELA brackets the "
                 "exact collapse load between a lower bound and an upper bound. A is the area of the base.")
        self.say("The 3DFE gives 0.344 for torsion, 5.63 vertically, 1.04 horizontally and 0.73 for moment. The "
                 "thesis concludes that these agree well, which validates the model. Torsion is slightly above the "
                 "analytical value because the model doesn't allow contact breaking at the interface.")
        self.clear_stage()
        self.board("Where does 1/3 come from? Torsion (Appendix A.3, guide p. 150)",
                   [(r"\text{LB: } Q_0=\int_0^{2\pi}\!\!\int_0^{D/2} s_u\,r\cdot r\,dr\,d\theta=\frac{s_u\pi D^3}{12}"
                     r"\quad(A.10)",
                     "Lower bound. At capacity the shear stress on the interface has magnitude s u and acts in the "
                     "direction of twisting. Its moment about the centre is s u times r per unit area. Integrate over "
                     "the disc and you get s u pi D cubed over twelve."),
                    (r"\text{UB: slip }=r\,\delta\Theta_z,\ \ \int s_u\,r\,\delta\Theta_z\,dA=Q_0\,\delta\Theta_z\ "
                     r"\Rightarrow\ \frac{s_u\pi D^3}{12}\quad(A.11)",
                     "Upper bound. A virtual twist delta theta makes the interface slip by r delta theta, dissipating "
                     "s u r delta theta per unit area. Equate internal and external work: exactly the same answer."),
                    (r"\text{LB}=\text{UB}\ \Rightarrow\ \text{exact};\quad \frac{Q_0}{ADs_u}="
                     r"\frac{\pi D^3/12}{\pi D^3/4}=\frac13",
                     "When the lower and upper bounds meet, the answer is exact. Dividing by A D s u, which is pi D "
                     "cubed s u over four, gives exactly a third.")],
                   kind="derivation")
        self.board("Sliding (Appendix A.3, guide p. 150)",
                   [(r"\text{LB: } H_0=\int_A s_u\,dA=s_uA\quad(A.12)",
                     "Sliding is even simpler. Lower bound: the whole interface at its shear strength gives H nought "
                     "equals s u A."),
                    (r"\text{UB: } H_0\,\delta S_H=\int_A s_u\,\delta S_H\,dA\ \Rightarrow\ s_uA\quad(A.13)",
                     "Upper bound: a virtual slide of the whole footing dissipates s u per unit area times the slide. "
                     "Same answer again."),
                    (r"\frac{H_0}{As_u}=1",
                     "So H nought over A s u is exactly one. The model's 1.04 is four per cent high.")],
                   kind="derivation")
        self.header("9.1.2 · Reading the table more closely (worked in the guide, p. 150)")
        self.tag("worked")
        cmp = table([["Capacity", "3DFE", "Reference", "Difference"],
                     ["Q₀/(ADsᵤ)", "0.344", "exact 1/3", "+3 %"],
                     ["H₀/(Asᵤ)", "1.04", "exact 1.00", "+4 %"],
                     ["M₀/(ADsᵤ)", "0.73", "FELA UB 0.715", "+2 %"],
                     ["V₀/(Asᵤ)", "5.63", "FELA 5.45 – 5.77", "inside the bounds"]], [3.0, 1.8, 3.6, 3.2], size=24)
        self.play(FadeIn(cmp))
        self.say("Now the detective work. Torsion, sliding and moment are all a few per cent high: three, four and "
                 "two per cent, and the moment even sits above the FELA upper bound.")
        self.say("Besides the reason the thesis gives, that's typical of displacement based finite elements: a "
                 "finite mesh is slightly too stiff, so it slightly over predicts collapse. That's background the "
                 "guide adds.")
        self.why("And V₀ = 5.63, below the rough-footing Tresca answer 6.05. Is that a problem?",
                 ["Exact Tresca solutions: **5.69** smooth (Shield 1955), **6.05** rough (Eason & Shield 1960).",
                  "The tied footing is **rough**, so you might expect ~6.05.",
                  "But the soil is **von Mises**, matched in **pure shear**: never **stronger** than Tresca "
                  "(Section 1).",
                  "So a value **below 6.05** is exactly what to expect. And 5.63 sits **inside** the FELA bounds."],
                 kind="BUT WHY?")
        self.check("The exact sliding capacity of a tied circular footing of diameter 4 m on clay with sᵤ = 20 kPa is…",
                   ["80 kN", "251 kN", "1005 kN", "20 kPa × 4 m = 80 kN/m"], correct=1,
                   explanation=["H nought equals s u times A. The area is pi times 4 squared over 4, about 12.6 square "
                                "metres, times 20 kilopascals: about 251 kilonewtons."])
        self.recap(["3DFE: **0.344, 5.63, 1.04, 0.73**; exact **Q̃₀ = 1/3**, **H̃₀ = 1** (LB = UB)",
                    "a few per cent high: finite meshes are **slightly too stiff**",
                    "V₀ inside FELA bounds, below **6.05** as von Mises soil should be"],
                   next_up="Next: what do the traced envelopes actually look like?")


# =====================================================================================
class S10_FootingTrends(C9Base):
    SECTION = "9.1.3 What the footing envelopes look like (Figs 9.4-9.7)"

    def _panel(self, title, cases, pos, note=None):
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 4.4, 4.4, r"\tilde H", r"\tilde M",
                        numbers=False).move_to(pos)
        lab = T(title, size=22, color=INK).next_to(ax, UP, buff=0.1)
        cs = VGroup(*[poly_from_points(ax[0], section_HM(lambda h, m, a=a: f4_footing(*a[:2], h, m, a[2]), n=180),
                                       color=col, width=3) for a, col in cases])
        return ax, lab, cs

    def construct(self):
        self.hook("Vertical load and torque both shrink the envelope. But only one of them changes its shape. "
                  "Which one, and why?",
                  ["Now we look at the traced envelopes, the thesis's Figures 9.4 to 9.7.",
                   "Four effects: vertical load, the direction angle alpha, torque, and all of them together.",
                   "I'll draw each with the formula fitted in the next scene, so you can watch the trends happen."])
        self.section("Section 10", "What the footing envelopes look like",
                     "thesis Section 9.1.3 · Figs 9.4–9.7 · guide pp. 150–151")
        self.header("9.1.3 · Reading the figures (guide p. 150)")
        self.tag("thesis")
        b = bullets(["shown as **HM contours** at fixed Q and V: the **HM failure envelopes**",
                     "3DFE points obtained in **one or two quadrants** (symmetry), formulas drawn in **all four**",
                     "black dashed: **Eq. 9.5**; black solid: **Eq. 9.6**; grey dotted: **Eq. 9.4** (undefined for "
                     "negative M)",
                     "the plots below are **our** drawings of **Eq. 9.5**, not the thesis figures"],
                    width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["The four dimensional Q V H M envelope is shown mainly through its H M contours at fixed torque "
                      "and vertical load, the H M failure envelopes, in normalised loads.",
                      "Because of the symmetry from Section 1, 3DFE results were obtained for only one or two "
                      "quadrants, but the fitted formulas are drawn in all four.",
                      "In the thesis figures, black dashed lines are Equation 9.5, black solid lines are Equation 9.6, "
                      "and grey dotted lines are Equation 9.4 of Shen and colleagues, which is undefined for negative "
                      "M.",
                      "The pictures I'll show are our own drawings of Equation 9.5, so you can see the same trends."
                      ][i], FadeIn(x))
        self.clear_stage()
        self.header("9.1.3 · Effect of vertical load (Fig. 9.4; α_HM′ = 0, Q̃ = 0)")
        self.tag("worked")
        cols = [ACCENT, GREEN, GOLD, RED]
        ax, lab, cs = self._panel("Ṽ = 0, 0.25, 0.5, 0.75", [((0, v, 1.0), c) for v, c in
                                                            zip([0, 0.25, 0.5, 0.75], cols)], LEFT * 3 + DOWN * 0.4)
        self.play(FadeIn(ax), FadeIn(lab))
        self.say("First, vertical load, at alpha zero and no torque. As V grows, the available H M capacity falls and "
                 "the envelopes get smaller.", LaggedStart(*[Create(c) for c in cs], lag_ratio=0.5), run_time=3)
        tx = bullets(["drop **minor for Ṽ ≤ 0.5**, **rapid for Ṽ > 0.5**",
                      "HM **asymmetry fades** at Ṽ = 0.75",
                      "so **V strongly changes how H and M interact**"], width_chars=26, size=24
                     ).to_edge(RIGHT, buff=0.6)
        self.say("The drop is minor up to V equals a half, but rapid above it. Just as Vulpe's shrink factors "
                 "suggested.", FadeIn(tx[0]))
        self.say("And watch the shape: the lopsided tilt is clear at zero vertical load but becomes negligible at "
                 "three quarters. So V strongly influences how H and M interact.", FadeIn(tx[1]), FadeIn(tx[2]))
        self.clear_stage()
        self.header("9.1.3 · Effect of direction (Fig. 9.5; Ṽ = Q̃ = 0)")
        self.tag("worked")
        angs = [0, np.pi / 8, np.pi / 4, np.pi / 2]
        ax, lab, cs = self._panel("α_HM′ = 0, π/8, π/4, π/2", [((0, 0, np.cos(a)), c) for a, c in zip(angs, cols)],
                                  LEFT * 3 + DOWN * 0.4)
        self.play(FadeIn(ax), FadeIn(lab))
        self.say("Next, the direction angle, at zero V and Q. Blue is alpha zero, green pi over eight, gold pi over "
                 "four, and red pi over two.", LaggedStart(*[Create(c) for c in cs], lag_ratio=0.5), run_time=3)
        tx = bullets(["asymmetry **shrinks** as α_HM′ grows", "and **vanishes** at **α_HM′ = π/2**",
                      "fewer 3DFE points at π/8 and π/4 (the **spread** from α_SΘ = π/4)"], width_chars=26, size=24
                     ).to_edge(RIGHT, buff=0.6)
        self.say("The asymmetry shrinks as alpha grows from zero, and vanishes completely at pi over two, where the "
                 "red envelope is symmetric about the M axis.", FadeIn(tx[0]), FadeIn(tx[1]))
        self.say("The thesis has fewer finite element points in the middle panels, because the pi over four runs "
                 "spread over a range of alphas.", FadeIn(tx[2]))
        self.clear_stage()
        self.why("Why must the asymmetry vanish at α_HM′ = π/2?",
                 ["Moment about **x**; horizontal load along **x**, the rocking axis.",
                  "**Mirror** the problem in the vertical plane **x = 0**: footing and soil unchanged.",
                  "H along x **reverses**. The moment about x does **not**: a rotation looks the same in a mirror "
                  "**perpendicular** to its axis.",
                  "So **(H, M)** and **(−H, M)** must have the **same capacity**: symmetric about the M axis.",
                  "At **α = 0** the only available mirror flips **H and M together**, so HM > 0 and HM < 0 can "
                  "differ. And they do."],
                 kind="BUT WHY?",
                 narration=["Here's the mirror argument worked in the guide. Let the moment act about the x axis, and "
                            "the horizontal load act along x, along the rocking axis.",
                            "Reflect the whole problem in the vertical plane x equals zero. The footing and the soil "
                            "are unchanged by this mirror.",
                            "The horizontal load along x reverses. But the moment about x doesn't: a rotation about "
                            "an axis looks the same in a mirror perpendicular to that axis. Try it with a spinning "
                            "coin and a mirror.",
                            "So H M and minus H M must have the same capacity, and the envelope is symmetric about "
                            "the M axis.",
                            "When the load acts in the plane of rocking, at alpha zero, the only mirror available "
                            "flips H and M together. So the quadrants with H M positive and H M negative are free to "
                            "differ, and they do."])
        self.header("9.1.3 · Effect of torque (Fig. 9.6; α_HM′ = 0, Ṽ = 0)")
        self.tag("worked")
        ax, lab, cs = self._panel("Q̃ = 0, 0.25, 0.5, 0.75", [((q, 0, 1.0), c) for q, c in
                                                            zip([0, 0.25, 0.5, 0.75], cols)], LEFT * 3 + DOWN * 0.4)
        self.play(FadeIn(ax), FadeIn(lab))
        self.say("Now torque, at alpha zero and no vertical load. As Q grows, the envelopes shrink...",
                 LaggedStart(*[Create(c) for c in cs], lag_ratio=0.5), run_time=3)
        tx = bullets(["envelopes **shrink**", "but **keep their shape**",
                      "so torque has **minimal influence** on the **H–M interaction**"], width_chars=26, size=24
                     ).to_edge(RIGHT, buff=0.6)
        self.say("...but they keep their general shape. So, unlike V, torque has minimal influence on the interaction "
                 "between H and M. That answers the opening question.", FadeIn(tx))
        self.say("Finally, Figure 9.7 combines everything at alpha equals pi over four, over all the torque and "
                 "vertical load levels. The trends are in line with the three we've just seen.")
        self.check("Which statement matches Figs 9.4–9.6?",
                   ["Torque shrinks the HM envelope and removes its asymmetry",
                    "Vertical load shrinks the HM envelope and removes its asymmetry at high Ṽ",
                    "The asymmetry is largest at α_HM′ = π/2",
                    "The envelope grows with vertical load up to Ṽ = 0.5"], correct=1,
                   explanation=["Vertical load shrinks the envelope, slowly then fast, and the asymmetry fades at "
                                "high V. Torque shrinks it but keeps the shape, and the asymmetry vanishes, not "
                                "peaks, at pi over two."])
        self.recap(["**V**: shrinks slowly then fast (**> 0.5**), **removes the asymmetry**",
                    "**α_HM′**: asymmetry fades, **zero at π/2** (mirror argument)",
                    "**Q**: shrinks but **keeps the shape**"],
                   next_up="Next: a formula that captures all of this: f₄.")
