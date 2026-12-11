"""Part I, Chapter 4 (scenes 0-4): why soil stiffness changes with depth (Def 4.1, Eq. 4.1), the vertical
stiffness of a surface footing (Eq. 4.2), and the two competing design methods of Mayne & Poulos (1999, Eq. 4.3)
and Gao et al. (1992, Eq. 4.4).

Source: guide pp. 66-70 (thesis Section 4.1, Eqs 4.1-4.4, Appendix A.1)."""
from ch04_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C4Base):
    SECTION = "Chapter 4: soil whose stiffness changes with depth"

    def construct(self):
        self.hook("Two respected design methods. The same footing. Answers forty percent apart. Who's right?",
                  ["Welcome to Chapter 4!",
                   "Here's a puzzle that has bothered designers for decades. Take one circular footing on soil that "
                   "gets stiffer with depth. Ask two well-known, widely cited methods for its stiffness.",
                   "In our example later, they disagree by forty-one percent. Same soil, same footing.",
                   "By the end of this chapter you'll know exactly why, which one is right, and how the answer "
                   "rescues our caisson springs."])
        self.section("Chapter 4", "Soil whose stiffness changes with depth",
                     "thesis Sections 4.1–4.2 · Eqs 4.1–4.43 · guide pages 66 to 86")
        self.header("4 · Where we are")
        self.tag("thesis")
        recap = bullets(["**Chapter 3** built oxCaisson-LE: springs for a rigid caisson in **homogeneous** elastic "
                         "soil, where G is the same everywhere.",
                         "But real seabed soil almost always **gets stiffer with depth**.",
                         "**Chapter 4** asks: how should a Winkler (spring) model treat soil whose stiffness "
                         "changes with depth?"], width_chars=64, size=26)
        for i, ln in enumerate(["Quick reminder. Chapter 3 built oxCaisson-LE: springs calibrated against 3D finite "
                                "elements, for a rigid caisson in homogeneous linear elastic soil, where the shear "
                                "modulus G is the same everywhere.",
                                "But real seabed soil almost always gets stiffer with depth.",
                                "So Chapter 4 asks: how should a spring model treat soil whose stiffness changes with "
                                "depth?"]):
            self.say(ln, FadeIn(recap[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("The obvious answer: give each spring the G of the soil at its own depth. What's wrong with that?",
                 ["It sounds perfectly sensible. Each slice, its own soil.",
                  "But it turns out to be **badly wrong** for some springs, above all the **vertical** ones.",
                  "We'll measure exactly how wrong in Section 15 (guide p. 66)."],
                 kind="BUT WHY?")
        self.header("4 · The plan of the chapter (guide p. 66)")
        self.tag("thesis")
        rows = table([["Step", "Question it answers", "Equations", "Scenes"],
                      ["Depth and stiffness", "why does G grow with depth?", "4.1", "1"],
                      ["Surface footing", "two published methods disagree: why?", "4.2 – 4.4", "2 – 4"],
                      ["Work-equivalence", "what does an “equivalent” uniform soil mean?", "4.5 – 4.26", "5 – 9"],
                      ["3DFE test", "which hidden assumption is true?", "4.27 – 4.32", "10 – 13"],
                      ["Caissons", "does the naive spring idea work? which average for which spring?", "—",
                       "14 – 16"],
                      ["Modulus weighting", "the new method, calibrated and checked", "4.33 – 4.43", "17 – 20"]],
                     [3.0, 5.2, 1.9, 1.4], size=20)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's the route. First, why soil stiffness grows with depth at all. Then a classic special case: "
                 "a circular footing sitting on the surface, which is just a caisson with no skirt.")
        self.say("Two published methods for it disagree. An energy argument, called work-equivalence, shows that "
                 "both are weighted averages of G, resting on opposite hidden assumptions.")
        self.say("3D finite elements then tell us which assumption holds. And finally the same idea gives the new "
                 "modulus weighting method for caissons.")
        self.clear_stage()
        self.header("4 · Big ideas you'll meet (guide p. 66)")
        self.tag("thesis")
        ideas = bullets(["Even “uniform” clay or sand has a G that **rises with depth**.",
                         "Mayne & Poulos average **flexibilities** (springs in **series**); Gao et al. average "
                         "**stiffnesses** (springs in **parallel**).",
                         "**Work-equivalence:** same work, same displacement ⇒ an equivalent uniform modulus G_eq.",
                         "The **naive assumption** fails, most of all for the vertical skirt spring.",
                         "**Base** springs follow the series average; **skirt** springs the parallel average."],
                        width_chars=66, size=24)
        self.play(FadeIn(ideas, lag_ratio=0.25), run_time=2.0)
        self.say("Five big ideas. Keep an eye out for the words series and parallel. They're the heart of the whole "
                 "chapter, and I promise they'll make complete sense by the end.")
        self.matters("Offshore sites are surveyed with cone tests that show stiffness rising with depth, often in "
                     "layers. A spring model that only works for uniform soil can't be trusted there; this chapter "
                     "gives oxCaisson a rule for real profiles.")
        self.recap(["Chapter 3: springs for homogeneous soil only.",
                    "Real soil stiffens with depth; the naive “local G” idea fails for some springs.",
                    "Route: surface footing → work-equivalence → 3DFE test → modulus weighting for caissons."],
                   next_up="Why does soil get stiffer with depth?")


# =====================================================================================
class S01_WhyDepth(C4Base):
    SECTION = "4.1 Def 4.1 and Eq. 4.1: why stiffness grows with depth"

    def construct(self):
        self.hook("Why would a perfectly uniform sand be stiffer at 8 metres than at 2 metres?",
                  ["Imagine a sand deposit that looks perfectly uniform. Same grains, top to bottom.",
                   "Is it equally stiff at every depth?",
                   "Nope. And the reason is something you can feel with your own hands."])
        self.section("Section 1", "Why soil stiffness grows with depth", "thesis Def. 4.1 · Eq. 4.1 · guide page 67")
        self.objectives(["State what “non-homogeneous” means in this chapter (Definition 4.1).",
                         "Explain the empirical law G₀ ∝ (p′)^m (Eq. 4.1).",
                         "Show why it makes G grow as a power of depth."])
        self.definition("Definition 4.1: non-homogeneous, linear elastic soil",
                        "Linear elastic soil whose shear modulus G varies with depth z but is uniform across each "
                        "horizontal (x–y) plane. Poisson's ratio ν is uniform everywhere.",
                        formula=r"G = G(z),\qquad \nu=\text{const}",
                        spoken="Definition 4.1. Non-homogeneous, linear elastic soil: soil whose shear modulus G "
                               "varies with depth z, but is uniform across each horizontal plane. Poisson's ratio is "
                               "the same everywhere.",
                        note="So “non-homogeneous” means layered or graded in the vertical direction only (guide p. "
                             "67).")
        self.header("4.1 What the definition buys us")
        self.tag("thesis")
        col = soil_column(x=-3.6, top=2.4, depth=4.8, width=2.6, alpha=0.5)
        zarr = Arrow([-5.2, 2.4, 0], [-5.2, -2.4, 0], buff=0, color=MUTED, stroke_width=3)
        zl = Tex_(r"z", size=32, color=MUTED).next_to(zarr, LEFT, buff=0.1)
        plane = DashedLine([-4.9, 0.6, 0], [-2.3, 0.6, 0], color=GOLD, stroke_width=4)
        pl = T("same G all along this plane", size=20, color=GOLD).next_to(plane, UP, buff=0.08)
        self.play(FadeIn(col), GrowArrow(zarr), FadeIn(zl), run_time=1.0)
        self.say("Picture the seabed as a column. Darker means stiffer. The soil changes from one depth to the "
                 "next, but at any one depth it's the same everywhere.", Create(plane), FadeIn(pl))
        pts = bullets(["The usual picture of a seabed **built up by deposition**.",
                       "It makes the energy argument possible: **G can be taken outside any integral over a "
                       "horizontal plane** (Eq. 4.8, Section 7)."], width_chars=36, size=24).move_to([2.6, 0.4, 0])
        self.say("That's the usual picture of a seabed built up layer by layer, by deposition.", FadeIn(pts[0]))
        self.say("And it's the key that makes the energy argument later in the chapter possible: on any horizontal "
                 "plane, G is a constant, so it can be pulled outside an integral over that plane. Remember that "
                 "for Section 7.", FadeIn(pts[1]))
        self.clear_stage()
        self.header("4.1 Eq. 4.1: stiffness depends on stress")
        self.tag("thesis")
        eq = Tex_(r"\frac{G_0}{p_r}\ \propto\ \left(\frac{p'}{p_r}\right)^{m}", size=58).move_to([0, 1.7, 0])
        lab = T("(4.1)", size=24, color=MUTED).next_to(eq, RIGHT, buff=0.5)
        self.play(Write(eq), FadeIn(lab), run_time=1.5)
        self.say("Here's the empirical law, thesis Equation 4.1. It answers: how does the small-strain stiffness of "
                 "soil depend on the stress it carries?")
        terms = bullets(["**G₀**: initial (small-strain) shear modulus, before the soil softens (Chapter 6).",
                         "**p′**: mean effective stress, the average of the three principal effective stresses; it "
                         "grows with depth.",
                         "**p_r**: reference stress, usually atmospheric pressure (about 100 kPa), to make both sides "
                         "dimensionless.",
                         "**m**: empirical exponent. **m = 0.5** suits most clays and sands (Hardin & Black 1966, "
                         "1968; Shibuya et al. 1997; Wroth et al. 1979); some argue **m = 1** for normally "
                         "consolidated clays (Gourvenec 2007)."], width_chars=70, size=22).next_to(eq, DOWN, buff=0.5)
        for i, ln in enumerate(["G nought is the initial, small-strain shear modulus: the stiffness before the soil "
                                "starts to soften. That softening is Chapter 6.",
                                "p prime is the mean effective stress, the average of the three principal effective "
                                "stresses. It grows with depth.",
                                "p r is a reference stress, usually atmospheric pressure, about 100 kilopascals. It "
                                "just makes both sides dimensionless.",
                                "And m is an empirical exponent. A half suits most clays and sands, according to "
                                "Hardin and Black, Shibuya and colleagues, and Wroth and colleagues. Some researchers, "
                                "for example Gourvenec, 2007, argue that m equals one suits normally consolidated "
                                "clays better."]):
            self.say(ln, FadeIn(terms[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("But why should pressing the grains harder make the soil stiffer?",
                 ["Soil is a **packing of grains**; its stiffness comes from the **contacts** between them.",
                  "Press two grains harder and their contact **flattens and grows**, so it resists more.",
                  "Deeper soil carries more weight above it, so its grains are pressed harder: **stiffer soil** "
                  "(guide p. 67)."])
        self.header("4.1 Feel it with your hands")
        self.tag("illustration")
        g1 = grain_column(n_cols=4, n_rows=3, r=0.3, origin=np.array([-4.6, 1.2, 0]))
        g2 = grain_column(n_cols=4, n_rows=3, r=0.3, origin=np.array([1.4, 1.2, 0]))
        a2 = VGroup(*[Arrow([1.4 + i * 0.6, 2.6, 0], [1.4 + i * 0.6, 1.7, 0], buff=0, color=RED, stroke_width=6)
                      for i in range(4)])
        l1 = T("shallow: lightly pressed", size=24, color=MUTED).next_to(g1, DOWN, buff=0.4)
        l2 = T("deep: pressed hard", size=24, color=RED).next_to(g2, DOWN, buff=0.4)
        self.play(FadeIn(g1), FadeIn(l1), run_time=0.8)
        self.say("Think of a bag of vacuum-packed coffee. Loose, it squishes easily. Suck the air out, so the "
                 "grains are pressed together, and it becomes hard as a brick.")
        self.play(FadeIn(g2), FadeIn(l2), *[GrowArrow(a) for a in a2], run_time=1.0)
        self.play(g2.animate.stretch(0.9, 1), run_time=0.6)
        self.say("Soil is the same. The deep grains are squeezed by everything above them, so every contact is "
                 "stiffer.")
        self.clear_stage()
        self.board("Background: why G grows as a power of depth (guide p. 67)",
                   [(r"\sigma'_v=\gamma' z,\qquad \sigma'_h=K_0\gamma' z",
                     "Take a deposit with submerged unit weight gamma prime and earth-pressure coefficient K nought. "
                     "The vertical effective stress is gamma prime z, and the horizontal one is K nought times that."),
                    (r"p'=\frac{\sigma'_v+2\sigma'_h}{3}=\frac{(1+2K_0)\,\gamma'}{3}\,z\ \propto\ z",
                     "So the mean effective stress is proportional to depth."),
                    (r"G_0\ \propto\ (p')^m\ \propto\ z^{m}",
                     "Put that into Equation 4.1, and G nought grows like z to the power m."),
                    (r"m=0.5:\ \sqrt z\ \text{(steep, then flattens)},\qquad m=1:\ \text{straight line}",
                     "With m a half, it's a square-root curve: rising steeply near the surface, then flattening. With "
                     "m equal to one, a straight line. The profile we'll use later, Equation 4.27, has exactly this "
                     "form, with alpha in the role of m.")],
                   kind="background")
        self.header("4.1 Profiles G ∝ z^m")
        self.tag("illustration")
        # G across, depth drawn downwards: a point at depth z sits at height (8 - z) on the axes
        axg = Axes(x_range=[0, 1.2, 0.5], y_range=[0, 8, 2], x_length=4.0, y_length=4.4,
                   axis_config=dict(color=MUTED, include_tip=False, font_size=22),
                   x_axis_config=dict(numbers_to_include=[0, 0.5, 1.0])).move_to([-2.6, -0.2, 0])
        zlabs = VGroup(*[T(f"{z} m", size=20, color=MUTED).next_to(axg.c2p(0, 8 - z), LEFT, buff=0.15)
                         for z in (0, 2, 4, 6, 8)])
        xl = T("G / G(8 m)", size=22, color=MUTED).next_to(axg, UP, buff=0.15)
        yl = T("depth z", size=22, color=MUTED).next_to(zlabs, LEFT, buff=0.2)
        self.play(Create(axg), FadeIn(zlabs), FadeIn(xl), FadeIn(yl), run_time=0.8)

        def curve(m, col):
            pts = [axg.c2p((z / 8) ** m, 8 - z) for z in np.linspace(0.001, 8, 60)]
            return VMobject(color=col, stroke_width=5).set_points_smoothly(pts)
        c5, c1 = curve(0.5, GOLD), curve(1.0, ACCENT)
        k5 = T("m = 0.5", size=24, color=GOLD).move_to([1.2, 1.4, 0])
        k1 = T("m = 1", size=24, color=ACCENT).move_to([1.2, 0.8, 0])
        self.play(Create(c5), FadeIn(k5), run_time=1.2)
        self.play(Create(c1), FadeIn(k1), run_time=1.2)
        self.say("Here both are drawn with depth going down. Gold is m equals a half: steep near the surface, then "
                 "flattening. Blue is m equals one: a straight line from zero.")
        ex = self.box("illustration", "Between **2 m** and **8 m**, p′ rises **4 times** (it is ∝ depth). With m = 0.5, "
                      "G₀ rises √4 = **2 times**; with m = 1, **4 times**. One “representative” G for an 8 m caisson "
                      "is clearly a guess.", width_chars=30, size=22, title="Worked example (guide p. 67)")
        ex.move_to([3.6, -1.2, 0])
        self.play(FadeIn(ex), run_time=0.8)
        self.say("A quick number. Between 2 and 8 metres the mean stress rises four times, because it's proportional "
                 "to depth. With m a half, G rises by the square root of four: two times. With m equal to one, four "
                 "times.")
        self.say("So choosing one representative G for a whole 8 metre caisson is clearly a guess. We need a rule.")
        self.check("If p′ doubles and m = 0.5, by what factor does G₀ change?",
                   options=["×0.5", "×1.41", "×2", "×4"], correct=1,
                   explanation=["By the square root of two, about 1.41. G nought goes as p prime to the power a "
                                "half."])
        self.recap(["Def 4.1: G varies with depth only; ν uniform.",
                    "Eq 4.1: G₀/p_r ∝ (p′/p_r)^m, m ≈ 0.5 for most clays and sands.",
                    "p′ ∝ z, so G ∝ z^m: steep near the surface, then flattening.",
                    "One representative G for a whole caisson is a guess."],
                   next_up="The test case: a circular footing on the surface.")


# =====================================================================================
class S02_SurfaceFooting(C4Base):
    SECTION = "4.1 Eq. 4.2: vertical stiffness of a surface footing"

    def construct(self):
        self.hook("Double the diameter of a footing. Does its vertical stiffness double, or quadruple?",
                  ["Quick gut check.",
                   "Double the diameter of a circular footing. Its area goes up four times.",
                   "So is it four times stiffer? Hold that thought."])
        self.section("Section 2", "The surface footing: our test bed", "thesis Eq. 4.2 · guide page 68")
        self.why("Why study a surface footing in a chapter about caissons?",
                 ["A circular surface footing is a **degenerate caisson** with **L/D = 0**: no skirt, only a base.",
                  "Any method meant for caissons must also work here.",
                  "And it has a long literature and **exact reference solutions**: an ideal test bed (guide p. 67)."])
        self.header("4.1 Eq. 4.2: the reference solution for uniform soil")
        self.tag("thesis")
        ground_ = ground(width=8, top=0.0, depth=2.8, x0=-2.6)
        ft = Rectangle(width=2.4, height=0.3, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([-2.6, 0.15, 0])
        v = Arrow([-2.6, 1.9, 0], [-2.6, 0.35, 0], buff=0, color=RED, stroke_width=7)
        vl = Tex_(r"V", size=34, color=RED).next_to(v, RIGHT, buff=0.1)
        dl = BraceBetweenPoints([-3.8, 0.35, 0], [-1.4, 0.35, 0], UP).shift(UP * 0.05)
        dt = Tex_(r"D", size=30).next_to(dl, UP, buff=0.05).shift(LEFT * 0.6)
        self.play(FadeIn(ground_), FadeIn(ft), GrowArrow(v), FadeIn(vl), run_time=1.0)
        eq = Tex_(r"K_V=\frac{V}{S_z}=\frac{2DG}{1-\nu}", size=52).move_to([3.4, 1.4, 0])
        lab = T("(4.2)", size=22, color=MUTED).next_to(eq, DOWN, buff=0.2)
        self.say("The starting point: how stiff, vertically, is a rigid circular footing on uniform elastic soil? "
                 "For a smooth, rigid footing on a homogeneous elastic half-space, Boussinesq, 1885, and Poulos and "
                 "Davis, 1974, give thesis Equation 4.2.", Write(eq), FadeIn(lab), run_time=3)
        self.play(FadeIn(dl), FadeIn(dt), run_time=0.5)
        self.play(ft.animate.shift(DOWN * 0.15), run_time=0.8)
        terms = bullets(["K_V: load per unit settlement (kN/m)", "V: vertical load (kN); S_z: settlement (m)",
                         "D: diameter (m); G: shear modulus (kPa); ν: Poisson's ratio"],
                        width_chars=34, size=21).next_to(lab, DOWN, buff=0.35)
        self.say("K V is the load per unit settlement. V is the load, S z the settlement, D the diameter, G the "
                 "shear modulus and nu Poisson's ratio.", FadeIn(terms))
        hs = self.box("background", "A **half-space** fills all the space below a flat surface and extends without "
                      "limit sideways and downwards: the standard idealisation of deep, wide ground.", width_chars=40,
                      size=21, title="Half-space (guide p. 68)")
        hs.to_edge(DOWN, buff=0.55).shift(LEFT * 2.6)
        self.play(FadeIn(hs), run_time=0.6)
        self.say("And a half-space is a body that fills all the space below a flat surface and goes on without limit "
                 "sideways and downwards: the standard idealisation of deep, wide ground.")
        self.clear_stage()
        self.why("So does doubling D make the footing four times stiffer?",
                 ["No: **twice** as stiff. K_V grows with **D**, not with the area **D²**.",
                  "A wider footing presses on more soil, but it also **stresses deeper soil**: the pressure bulb "
                  "grows with D.",
                  "More area pushes stiffness up, a longer column of strained soil pulls it down: the net is ∝ D "
                  "(guide p. 68)."])
        self.why("And why does the factor 1/(1 − ν) make undrained clay stiffer?",
                 ["From ν = 0 to ν = 0.5 the stiffness **doubles**.",
                  "Soil that **cannot change volume** must be pushed **sideways** out from under the footing.",
                  "That mobilises much more shearing, so the footing settles less (guide p. 68)."])
        self.board("Worked example (illustration, guide p. 68)",
                   [(r"D=8\ \text{m},\ G=20\ \text{MPa},\ \nu=0.2", "Take a footing 8 metres across, on soil with G "
                     "of 20 megapascals and nu of 0.2."),
                    (r"K_V=\frac{2\times8\times20}{0.8}=400\ \text{MN/m}", "Equation 4.2 gives two times eight times "
                     "twenty, over 0.8: 400 meganewtons per metre."),
                    (r"V=10\ \text{MN}\ \Rightarrow\ S_z=\frac{10}{400}=0.025\ \text{m}=25\ \text{mm}",
                     "So a 10 meganewton load settles it by 25 millimetres."),
                    (r"\nu=0.5:\ K_V=640\ \text{MN/m},\ S_z\approx16\ \text{mm}", "In undrained clay, nu of a half, "
                     "the same footing has 640 meganewtons per metre and settles only about 16 millimetres.")],
                   kind="illustration")
        self.header("4.1 Note: smooth versus rough footings (worked in the guide, p. 68)")
        self.tag("derivation")
        rows = table([["Footing", "K_V/GD formula", "ν = 0.2", "ν = 0.49"],
                      ["Smooth (Eq. 4.2)", "2/(1 − ν)", "2.50", "3.92"],
                      ["Rough (Spence 1968, Table 3.3)", "2 ln(3 − 4ν)/(1 − 2ν)", "2.63", "3.92"]],
                     [4.0, 4.0, 1.6, 1.6], size=22).move_to([0, 1.0, 0])
        self.play(FadeIn(rows), run_time=0.8)
        self.say("One subtlety. Equation 4.2 is for a smooth footing, one that transmits no shear. But the 3D "
                 "footings here are tied to the soil: they're rough.")
        self.say("For a rough footing, Spence's formula from Table 3.3 gives 2.63 at nu 0.2, against 2.5 for a "
                 "smooth one. The two agree as nu approaches a half: both about 3.92 at 0.49.")
        nb = para("That is why the homogeneous rows of thesis Table 4.1 (Section 10) show about **2.65** for ν = 0.2, "
                  "not 2.5.", width_chars=56, size=24).next_to(rows, DOWN, buff=0.6)
        self.say("That's why, in Section 10, the uniform-soil rows of thesis Table 4.1 show about 2.65 for nu 0.2, "
                 "rather than 2.5.", FadeIn(nb))
        self.clear_stage()
        self.header("4.1 But what if G changes with depth?")
        self.tag("thesis")
        lit = para("Many studies tackled this, with varying rigour: Gibson (1967); Carrier & Christian (1973); Kassir "
                   "& Chuaprasert (1974); Boswell & Scott (1975); Vrettos (1991); Selvadurai (1996). The thesis "
                   "compares the **two most widely cited design methods**: Mayne & Poulos (1999) and Gao et al. "
                   "(1992).", width_chars=60, size=26)
        self.play(FadeIn(lit), run_time=0.8)
        self.say("Now the real question. What if G changes with depth? Many studies tackled this, from Gibson in "
                 "1967 to Selvadurai in 1996. Rather than review them all, the thesis compares the two most widely "
                 "cited design methods. Let's meet them.")
        self.check("A footing's diameter doubles in uniform elastic soil. Its vertical stiffness...",
                   options=["halves", "stays the same", "doubles", "quadruples"], correct=2,
                   explanation=["Doubles. K V is proportional to D, not to the area, because a wider footing also "
                                "strains a deeper zone of soil."])
        self.recap(["Surface footing = caisson with L/D = 0: the ideal test bed.",
                    "Eq 4.2: K_V = 2DG/(1 − ν) for a smooth rigid footing on a uniform half-space.",
                    "K_V ∝ D (not D²); ν → 0.5 doubles it.",
                    "Rough footing: 2.63 GD at ν = 0.2 (Spence), smooth 2.5 GD."],
                   next_up="Method 1: Mayne and Poulos.")


# =====================================================================================
class S03_MaynePoulos(C4Base):
    SECTION = "4.1 Eq. 4.3: the method of Mayne & Poulos (1999)"

    def construct(self):
        self.hook("How do you measure a footing's settlement? Add up every little squash below it.",
                  ["Method one is beautifully simple.",
                   "The settlement of a footing is just the sum of all the little vertical squashes in the soil "
                   "underneath it.",
                   "Add them up, and you have the settlement. Let's see where that leads."])
        self.section("Section 3", "Method 1: Mayne & Poulos (1999)", "thesis Eq. 4.3 · Appendix A.1 · guide pages 68 "
                     "to 69")
        self.header("4.1 Eq. 4.3: a weighted average of G")
        self.tag("thesis")
        e1 = Tex_(r"K_V=\frac{2D}{1-\nu}\,G_{\text{mayne}},\qquad "
                  r"G_{\text{mayne}}=\frac{1-\nu^2}{\displaystyle\int_0^\infty \frac{1}{G}\,(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z}",
                  size=40).move_to([0, 1.9, 0])
        e2 = Tex_(r"\tilde\sigma_z=1-\frac{1}{\big(1+(0.5/\tilde z)^2\big)^{1.5}},\qquad "
                  r"\tilde\sigma_r=\frac12+\nu-\frac{1+\nu}{\big((0.5/\tilde z)^2+1\big)^{0.5}}+\frac{0.5}{\big((0.5/\tilde z)^2+1\big)^{1.5}},"
                  r"\qquad \tilde z=\frac zD", size=30).next_to(e1, DOWN, buff=0.5)
        self.say("Mayne and Poulos answer the question: what single average shear modulus should go into Equation "
                 "4.2 when G varies with depth? Their answer is a weighted average, G mayne. Thesis Equation 4.3.",
                 Write(e1), run_time=3)
        self.say("The weights come from the stresses under the centre of the footing.", Write(e2), run_time=2.5)
        terms = bullets(["σ̃_z = σ_z/q_z: normalised **vertical** stress below the centre (Boussinesq 1885).",
                         "σ̃_r = σ_r/q_z: normalised **radial** stress below the centre of a uniform circular load "
                         "(Poulos & Davis 1974).",
                         "q_z = V/(πD²/4): average contact stress; G = G(z): the actual profile."],
                        width_chars=72, size=22).next_to(e2, DOWN, buff=0.45)
        self.say("Sigma z tilde is the vertical stress below the centre, from Boussinesq, divided by the average "
                 "contact pressure q z. Sigma r tilde is the radial stress there, from Poulos and Davis. And G of z "
                 "is the actual profile.", FadeIn(terms))
        self.say("The method assumes that the settlement of the footing's centre equals the sum, the integral, of "
                 "the vertical strains directly beneath it.")
        self.clear_stage()
        self.board("Derivation of Eq. 4.3 (following thesis Appendix A.1; guide p. 69)",
                   [(r"\varepsilon_z=\frac{\sigma_z-2\nu\sigma_r}{E}",
                     "On the centreline the two horizontal stresses are equal, both sigma r. So Hooke's law gives the "
                     "vertical strain: sigma z minus two nu sigma r, over E."),
                    (r"(S_z)_{\text{flexible}}=\int_0^\infty\varepsilon_z\,dz=\frac{q_zD}{2(1+\nu)}\int_0^\infty"
                     r"\frac{\tilde\sigma_z-2\nu\tilde\sigma_r}{G}\,d\tilde z",
                     "Add up the strains below a flexible, uniformly loaded footing. Use E equals two times one plus "
                     "nu times G, and d z equals D d z tilde."),
                    (r"S_z^{\text{rigid}}=\tfrac{\pi}{4}(S_z)_{\text{flexible}}",
                     "A rigid footing settles pi over four times as much as the centre of a flexible one carrying the "
                     "same load. That's from Mayne and Poulos."),
                    (r"K_V=\frac{V}{(\pi/4)(S_z)_{\text{flex}}}=\frac{2D(1+\nu)}{\int_0^\infty\frac1G(\tilde\sigma_z"
                     r"-2\nu\tilde\sigma_r)\,d\tilde z}",
                     "With V equals q z times pi D squared over four, the pi over fours cancel."),
                    (r"1+\nu=\frac{1-\nu^2}{1-\nu}\ \Rightarrow\ K_V=\frac{2D}{1-\nu}\,G_{\text{mayne}}",
                     "And writing one plus nu as one minus nu squared, over one minus nu, gives exactly Equation 4.3.")],
                   kind="derivation")
        self.board("Two checks (worked in the guide, p. 69)",
                   [(r"\text{uniform }G:\ \int_0^\infty(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z=1-\nu^2",
                     "First, uniform soil. Then that integral equals one minus nu squared."),
                    (r"\Rightarrow\ G_{\text{mayne}}=G\ \Rightarrow\ \text{Eq. 4.3 returns Eq. 4.2 exactly}",
                     "So G mayne equals G, and Equation 4.3 gives back Equation 4.2 exactly. That's why the numerator "
                     "is one minus nu squared."),
                    (r"\tilde z\to0:\ \tilde\sigma_z=1,\quad \tilde\sigma_r=\tfrac12+\nu",
                     "Second, at the surface: the vertical stress is the full applied pressure, and the radial stress "
                     "is a half plus nu.")],
                   kind="derivation")
        self.header("4.1 What the weight looks like (ν = 0.2)")
        self.tag("illustration")
        ax = weight_axes(x_range=(0, 3, 1), y_range=(0, 1.5, 0.5), x_length=6.0, y_length=3.4,
                         ylab=r"(\tilde\sigma_z-2\nu\tilde\sigma_r)/(1-\nu^2)").move_to([-1.8, -0.1, 0])
        A = ax[0]
        cur = A.plot(lambda z: float(w_mayne(z, 0.2)), x_range=[0.005, 3, 0.01], color=GOLD, stroke_width=5)
        self.play(Create(ax), run_time=0.8)
        self.play(Create(cur), run_time=1.5)
        area = A.get_area(cur, x_range=[0.005, 0.5], color=GOLD, opacity=0.3)
        self.say("Here's the Mayne and Poulos weight for nu 0.2, drawn with our code. It starts at 0.75 at the "
                 "surface and decays with depth.")
        self.play(FadeIn(area), run_time=0.8)
        note = para("About **40%** of the weight lies in the top **0.5 D** (our calculation, consistent with guide p. "
                    "70).", width_chars=26, size=22).move_to([4.4, 0.8, 0])
        self.say("About forty percent of the weight sits in the top half diameter. Shallow soil matters most.",
                 FadeIn(note))
        why1 = para("The integrand (σ̃_z − 2νσ̃_r)/G is the **vertical strain** per unit q_z: layers that carry "
                    "**high stress**, or that are **soft**, contribute most to the settlement.", width_chars=30,
                    size=21).move_to([4.4, -1.4, 0])
        self.say("And notice what the integrand means: it's the vertical strain at each depth, per unit pressure. "
                 "Layers that carry high stress, or that are soft, contribute most to the settlement.", FadeIn(why1))
        self.clear_stage()
        self.why("1/G sits inside the integral. Why does that make soft layers so powerful?",
                 ["Settlement = sum of strains, and each strain is **stress ÷ G**.",
                  "A very soft layer has a **huge 1/G**, so it alone can create a big settlement.",
                  "So G_mayne is an average of **flexibilities 1/G**, pulled towards the **soft** layers. Hold on to "
                  "that: it's the “series” idea (Section 7)."])
        self.check("For uniform soil, what does G_mayne equal?",
                   options=["G (1 − ν²)", "G", "2G/(1 − ν)", "G π/4"], correct=1,
                   explanation=["Exactly G, because the stress integral equals one minus nu squared, which cancels "
                                "the numerator."])
        self.recap(["Eq 4.3: K_V = 2D G_mayne/(1 − ν), with G_mayne a weighted average built on 1/G.",
                    "Weights: centreline Boussinesq stresses, (σ̃_z − 2νσ̃_r)/(1 − ν²).",
                    "Settlement = sum of strains; rigid = π/4 × flexible centre.",
                    "Uniform soil: G_mayne = G, so Eq 4.2 is recovered.",
                    "Soft, highly stressed layers dominate."],
                   next_up="Method 2: Gao and colleagues.")


# =====================================================================================
class S04_Gao(C4Base):
    SECTION = "4.1 Eq. 4.4: the method of Gao et al. (1992), and the clash"

    def construct(self):
        self.hook("Same problem, different branch of mechanics. Will it give the same answer?",
                  ["Method two comes from a completely different direction: contact mechanics.",
                   "Same footing, same soil. If both methods are good, they should agree. Right?",
                   "Let's put them head to head."])
        self.section("Section 4", "Method 2: Gao et al. (1992), and the clash", "thesis Eq. 4.4 · guide pages 69 to "
                     "70")
        self.header("4.1 Eq. 4.4: a rigid punch on a non-homogeneous half-space")
        self.tag("thesis")
        e = Tex_(r"K_V=\frac{2D}{1-\nu}\,G_{\text{gao}},\qquad G_{\text{gao}}=\int_0^\infty G\,\frac{dI_0}{d\tilde z}\,d\tilde z",
                 size=44).move_to([0, 2.0, 0])
        e2 = Tex_(r"I_0=\frac2\pi\arctan(2\tilde z)+\frac{(1-2\nu)(2\tilde z)\ln\!\Big(\frac{1+(2\tilde z)^2}{(2\tilde z)^2}\Big)"
                  r"-\frac{2\tilde z}{1+(2\tilde z)^2}}{2\pi(1-\nu)}", size=36).next_to(e, DOWN, buff=0.5)
        self.say("For a rigid cylindrical punch on a non-homogeneous elastic half-space, Gao and colleagues, 1992, "
                 "proposed thesis Equation 4.4. Same front, 2 D over one minus nu, but a different average: G gao.",
                 Write(e), run_time=3)
        self.say("I nought is an influence function of the normalised depth and of nu.", Write(e2), run_time=2.5)
        nt = para("It was derived with a first-order accurate **moduli-perturbation** method: displacements and stresses "
                  "in the non-homogeneous body are estimated from the known solution for a **reference homogeneous** "
                  "body.", width_chars=64, size=23).next_to(e2, DOWN, buff=0.5)
        self.say("It was derived with a first-order moduli-perturbation method: the displacements and stresses in "
                 "the non-homogeneous body are estimated from the known solution of a reference homogeneous body. "
                 "Keep that phrase in mind. It's a clue.", FadeIn(nt))
        self.clear_stage()
        self.board("Checking the ends of I₀ (worked in the guide, p. 70)",
                   [(r"\tilde z=0:\ \ I_0=0", "At the surface, every term is zero."),
                    (r"\tilde z\to\infty:\ \arctan\to\tfrac\pi2,\ \text{fraction}\to0\ \Rightarrow\ I_0\to1",
                     "Deep down the arctangent tends to pi over two, and the fraction to zero. So I nought rises from "
                     "zero to one."),
                    (r"\int_0^\infty\frac{dI_0}{d\tilde z}\,d\tilde z=I_0(\infty)-I_0(0)=1",
                     "So its derivative is a weight that adds up to one."),
                    (r"G_{\text{gao}}=\int_0^\infty G\,w\,d\tilde z:\ \text{an ordinary weighted average of }G",
                     "And G gao is an ordinary weighted average of G itself. Not of one over G. Of G.")],
                   kind="derivation")
        self.header("4.1 How deep does Gao's weight reach? (ν = 0.2)")
        self.tag("illustration")
        ax = weight_axes(x_range=(0, 3, 1), y_range=(0, 1, 0.5), x_length=6.0, y_length=3.2,
                         ylab=r"I_0(\tilde z)").move_to([-1.8, 0.0, 0])
        A = ax[0]
        cur = A.plot(lambda z: float(I0(z, 0.2)), x_range=[0.005, 3, 0.01], color=ACCENT, stroke_width=5)
        self.play(Create(ax), Create(cur), run_time=1.5)
        dots = VGroup()
        for z, val in [(0.5, 0.48), (1.0, 0.68), (2.0, 0.83)]:
            d = Dot(A.c2p(z, float(I0(z, 0.2))), color=GOLD, radius=0.08)
            lab = T(f"{val:.2f}", size=22, color=GOLD).next_to(d, UP, buff=0.12)
            dots.add(d, lab)
        self.say("For nu 0.2, I nought is 0.48 at half a diameter, 0.68 at one diameter and 0.83 at two diameters. "
                 "Those are the guide's values; our code agrees.", FadeIn(dots))
        nb = para("About **half** of Gao's weight lies within **D/2** of the surface.", width_chars=24,
                  size=24).move_to([4.5, 0.3, 0])
        self.say("So about half of the weight lies within half a diameter of the surface.", FadeIn(nb))
        self.clear_stage()
        self.header("4.1 The two methods side by side (guide p. 70)")
        self.tag("thesis")
        left = self.box("thesis", "Average of the **flexibility 1/G**: a **harmonic** mean, dominated by **soft** "
                        "layers.", width_chars=26, size=24, title="Mayne & Poulos (1999)")
        right = self.box("thesis", "Average of **G itself**: an **arithmetic** mean, dominated by **stiff** layers.",
                         width_chars=26, size=24, title="Gao et al. (1992)")
        VGroup(left, right).arrange(RIGHT, buff=0.7).move_to([0, 1.2, 0])
        self.play(FadeIn(left), run_time=0.7)
        self.say("Side by side. Both keep the uniform-soil formula, two D over one minus nu, and only replace G by an "
                 "average.")
        self.say("Mayne and Poulos average the flexibility, one over G. That's a harmonic mean, dominated by soft "
                 "layers.")
        self.play(FadeIn(right), run_time=0.7)
        self.say("Gao and colleagues average G itself. That's an arithmetic mean, dominated by stiff layers.")
        self.clear_stage()
        self.header("4.1 Head to head: a two-layer soil")
        self.tag("illustration")
        lay = layer_stack(-4.4, 2.2, [1.2, 3.4], [10, 40], width=2.6, size=24)
        ft = Rectangle(width=2.4, height=0.25, fill_color=STEEL, fill_opacity=1, stroke_width=0).next_to(lay, UP,
                                                                                                          buff=0)
        br = BraceBetweenPoints([-5.8, 2.2, 0], [-5.8, 1.0, 0], LEFT)
        brt = Tex_(r"0.5D", size=26).next_to(br, LEFT, buff=0.1)
        self.play(FadeIn(lay), FadeIn(ft), FadeIn(br), FadeIn(brt), run_time=1.0)
        self.say("Let's make it concrete. Nu 0.2. Soft soil, G of 10 megapascals, in the top half diameter. Stiffer "
                 "soil, 40 megapascals, below.")
        self.board("Worked example (illustration; weights from Eqs 4.3–4.4, guide p. 70)",
                   [(r"\text{Mayne weight in top }0.5D=0.40", "The Mayne and Poulos weight in the top half diameter "
                     "is 0.40."),
                    (r"\frac{1}{G_{\text{mayne}}}=\frac{0.40}{10}+\frac{0.60}{40}\approx0.055\ \Rightarrow\ G_{\text{mayne}}"
                     r"\approx18.1\ \text{MPa}", "So one over G mayne is 0.40 over 10, plus 0.60 over 40: about 0.055. "
                     "G mayne is about 18.1 megapascals."),
                    (r"\text{Gao weight in top layer}=I_0(0.5)=0.48", "Gao's weight in the top layer is I nought at a "
                     "half: 0.48."),
                    (r"G_{\text{gao}}=0.48\times10+0.52\times40\approx25.5\ \text{MPa}", "So G gao is 0.48 times 10 "
                     "plus 0.52 times 40: about 25.5 megapascals."),
                    (r"\frac{25.5}{18.1}\approx1.41:\ \text{the predicted stiffnesses differ by }41\%",
                     "The two predicted stiffnesses differ by forty-one percent. For the same footing on the same "
                     "soil!")],
                   kind="illustration")
        self.why("Both are elegant, both are published, both are cited. So which do we trust?",
                 ["Despite different derivations, they are **conceptually alike**: both weight the G profile.",
                  "But their weightings rest on **somewhat opposite assumptions**, and design codes give little "
                  "guidance (API 2002).",
                  "The thesis's move: put **both** inside **one energy framework**, expose the hidden assumptions, "
                  "and **test them with 3DFE** (guide p. 70)."],
                 kind="BUT HOW?")
        self.check("Which mean is pulled more strongly towards the soft layer?",
                   options=["The arithmetic mean (Gao)", "The harmonic mean (Mayne & Poulos)", "Neither",
                            "Both equally"], correct=1,
                   explanation=["The harmonic mean. Averaging one over G gives a soft layer, with its large one over "
                                "G, a big say."])
        self.recap(["Eq 4.4: G_gao = ∫ G dI₀/dz̃ dz̃, from a moduli-perturbation method.",
                    "I₀ rises from 0 to 1, so dI₀/dz̃ is a weight that adds up to 1.",
                    "Mayne & Poulos: harmonic mean (soft layers dominate); Gao: arithmetic (stiff dominate).",
                    "Two-layer example: 18.1 vs 25.5 MPa, a 41% clash."],
                   next_up="What should “equivalent soil” even mean? Work-equivalence.")
