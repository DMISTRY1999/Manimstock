"""Part I, Chapter 10 (scenes 5-9): the London Array design loads (Table 10.1), the Cowden clay site
(Figs 10.1-10.2), and the cost model, Eq. 10.1, with what its D-cubed scaling means.

Source: guide pp. 181-182 (thesis Section 10.2). The ratio column, the lever arm, the rough profile readings,
the G/G0 value at 0.1 % and the volume checks are worked in the guide; the profile drawings are rough
readings (illustration)."""
from ch10_common import *  # noqa: F401,F403


# =====================================================================================
class S05_Loads(C10Base):
    SECTION = "10.2 Design loads: London Array (Table 10.1)"

    def construct(self):
        self.hook("Two hundred and ninety five meganewton metres of moment on one foundation. Where does a number "
                  "like that come from?",
                  ["Every design starts with loads, and these are real ones.",
                   "They come from an actual wind farm in the Thames estuary.",
                   "And hiding in the table is a little pattern the thesis never mentions. Let's find it."])
        self.section("Section 5", "The design loads: London Array", "thesis Table 10.1 · guide p. 181")
        self.header("10.2 · The source of the loads (guide p. 181)")
        self.tag("thesis")
        tb = turbine(scale=0.8, hub=(-4.0, 2.0), tower_base=(-4.0, -0.6), rotor_r=1.0)
        sea = Line(LEFT * 6.5 + DOWN * 0.1, LEFT * 1.5 + DOWN * 0.1, color=WATER, stroke_width=3)
        bed = Line(LEFT * 6.5 + DOWN * 0.6, LEFT * 1.5 + DOWN * 0.6, color=SOIL, stroke_width=4)
        mp = monopile(top=(-4.0, -0.6), seabed=-0.6, embed=2.0, d=0.3)
        info = bullets(["**Doherty & Lehane (2017)**: London Array case history",
                        "water depth about **25 m**",
                        "**3.6 MW** turbine",
                        "driven steel **monopile**: **5.7 m** diameter, about **40 m** embedded",
                        "**vertical load ignored** (e.g. self-weight)"], width_chars=40, size=26).to_edge(RIGHT,
                                                                                                    buff=0.6)
        self.play(FadeIn(sea), FadeIn(bed), FadeIn(tb), FadeIn(mp))
        self.say("The design loads are the ones Doherty and Lehane used in 2017, from a case history at the London "
                 "Array wind farm: water about twenty five metres deep, and a 3.6 megawatt turbine standing on a "
                 "driven steel monopile, 5.7 metres in diameter, embedded about forty metres.", FadeIn(info[:4]))
        self.say("Vertical load, such as the turbine's self weight, is ignored. So we only have a horizontal load "
                 "and a bending moment, both at ground level.", FadeIn(info[4]))
        self.clear_stage()
        self.header("10.2 · Thesis Table 10.1, plus a ratio column (guide p. 181)")
        self.tag("thesis")
        tbl = table([["Load at ground level", "SLS", "ULS", "ULS/SLS (worked here)"],
                     ["Maximum lateral load H", "5.33 MN", "7.20 MN", "1.35"],
                     ["Maximum bending moment M", "219 MNm", "295.65 MNm", "1.35"]],
                    [4.6, 2.4, 2.8, 3.6], size=24).shift(UP * 1.2)
        self.play(FadeIn(tbl), run_time=0.8)
        self.say("Here's thesis Table 10.1. Serviceability: 5.33 meganewtons of lateral load and 219 meganewton "
                 "metres of moment. Ultimate: 7.2 meganewtons and 295.65 meganewton metres.")
        self.say("The guide added the last column. Both ultimate loads are exactly 1.35 times the serviceability "
                 "loads. One point three five times 219 is 295.65, to the digit. It looks as if a single load "
                 "factor of 1.35 was applied. The thesis doesn't comment on it.")
        self.clear_stage()
        self.board("The hidden lever arm (worked in the guide, p. 181)",
                   [(r"\frac{M_{SLS}}{H_{SLS}}=\frac{219}{5.33}=41.1\ \mathrm{m}",
                     "Divide the moment by the horizontal load. For serviceability, 219 over 5.33 is 41.1 metres."),
                    (r"\frac{M_{ULS}}{H_{ULS}}=\frac{295.65}{7.20}=41.1\ \mathrm{m}",
                     "For ultimate, 295.65 over 7.2: also 41.1 metres."),
                    (r"\Rightarrow\ \text{resultant } H \text{ acts about } 41\ \mathrm{m} \text{ above the mudline}",
                     "So the resultant horizontal force acts about forty one metres above the seabed. That makes "
                     "sense: wind on the rotor high up, waves lower down."),
                    (r"(H,M)_{ULS}=1.35\,(H,M)_{SLS}\ \Rightarrow\ \text{same ray in the } H\text{--}M \text{ plane}",
                     "And because ultimate is just 1.35 times serviceability, both load points lie on one ray from "
                     "the origin of the H M plane, with H and M of the same sign. Remember that ray. It comes back "
                     "when we define the distance to failure.")],
                   kind="worked")
        self.header("10.2 · The load ray (worked here)")
        self.tag("worked")
        ax = Axes(x_range=[0, 9, 1], y_range=[0, 360, 60], x_length=6.5, y_length=4.3,
                  axis_config=dict(color=MUTED, include_tip=False, include_numbers=True, font_size=20)).shift(
            DOWN * 0.2 + LEFT * 1.5)
        xl = MathTex(r"H\ (\mathrm{MN})", font_size=28).next_to(ax.x_axis, DOWN, buff=0.4)
        yl = MathTex(r"M\ (\mathrm{MNm})", font_size=28).next_to(ax.y_axis, UP, buff=0.2)
        ray = Line(ax.c2p(0, 0), ax.c2p(8.6, 8.6 * LEVER_ULS), color=MUTED, stroke_width=2)
        s = Dot(ax.c2p(5.33, 219), color=GREEN, radius=0.1)
        u = Dot(ax.c2p(7.2, 295.65), color=RED, radius=0.1)
        ls = T("SLS", size=22, color=GREEN).next_to(s, RIGHT)
        lu = T("ULS", size=22, color=RED).next_to(u, RIGHT)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(yl))
        self.say("Here they are. Serviceability in green, ultimate in red, both on the grey ray of slope forty one "
                 "metres.", Create(ray), FadeIn(s), FadeIn(ls), FadeIn(u), FadeIn(lu))
        self.recap(["Loads from **London Array** (Doherty & Lehane 2017); **V ignored**",
                    "SLS **5.33 MN, 219 MNm**; ULS **7.20 MN, 295.65 MNm**",
                    "ULS = **1.35 × SLS**; **M/H ≈ 41 m**: one load **ray**"],
                   next_up="Next: the ground. And a surprising swap of soil.")


# =====================================================================================
class S06_Soil(C10Base):
    SECTION = "10.2 The site: Cowden clay (Fig. 10.1)"

    def construct(self):
        self.hook("The real London Array sits on sand. So why does this case study pretend it's on clay?",
                  ["A fair question! Shouldn't we use the real soil?",
                   "The answer is honest and practical.",
                   "oxCaisson L E P P was only calibrated for clay. So the thesis picks a clay site to show off the "
                   "method, not to redesign London Array."])
        self.section("Section 6", "The site: Cowden stiff clay", "thesis Fig. 10.1 · guide p. 181")
        self.header("10.2 · A hypothetical site (guide p. 181)")
        self.tag("thesis")
        b1 = self.box("thesis", "Real site: **silica sand**. But **oxCaisson-LEPP** is calibrated only for "
                      "**cohesive soil (clay)** (Chapter 9).", width_chars=30, size=26)
        b2 = self.box("thesis", "So use the **Cowden stiff clay** profile of the **PISA** project (Byrne et al. "
                      "2017): a **hypothetical** site, to **demonstrate the method**.", width_chars=30, size=26)
        VGroup(b1, b2).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        self.say("The real site is silica sand. But oxCaisson L E P P, from Chapter 9, was calibrated only for "
                 "cohesive soil, that is, clay.", FadeIn(b1))
        self.say("So the thesis uses the Cowden stiff clay profile from the PISA research project, Byrne and "
                 "colleagues, 2017. It's a hypothetical site: London Array's loads on Cowden's clay. The aim is to "
                 "demonstrate the method, not to redesign a real wind farm.", FadeIn(b2))
        self.clear_stage()
        self.header("10.2 · Design profiles, read roughly from Fig. 10.1 (illustration)")
        self.tag("illustration")
        ax1 = Axes(x_range=[0, 260, 50], y_range=[-20, 0, 5], x_length=4.6, y_length=4.6,
                   axis_config=dict(color=MUTED, include_tip=False, include_numbers=True, font_size=18)).shift(
            LEFT * 3.4 + DOWN * 0.4)
        ax2 = Axes(x_range=[0, 200, 50], y_range=[-20, 0, 5], x_length=4.6, y_length=4.6,
                   axis_config=dict(color=MUTED, include_tip=False, include_numbers=True, font_size=18)).shift(
            RIGHT * 3.0 + DOWN * 0.4)
        t1 = MathTex(r"G_0\ (\mathrm{MPa})", font_size=28, color=ACCENT).next_to(ax1, UP, buff=0.2)
        t2 = MathTex(r"s_u\ (\mathrm{kPa})", font_size=28, color=GOLD).next_to(ax2, UP, buff=0.2)
        z = np.linspace(0, 20, 200)
        g = curve(ax1, G0_at(z), -z, color=ACCENT)
        su = curve(ax2, su_at(z), -z, color=GOLD)
        zl = T("depth (m), shown negative", size=18, color=MUTED).next_to(ax1, DOWN, buff=0.3)
        self.play(FadeIn(ax1), FadeIn(ax2), FadeIn(t1), FadeIn(t2), FadeIn(zl))
        self.say("Thesis Figure 10.1 gives two design profiles, both uniform below fourteen metres. I've drawn "
                 "them from the guide's rough readings, so treat the shapes as approximate.")
        self.say("On the left, the small strain shear modulus G nought rises from about fifteen megapascals at the "
                 "surface to about two hundred and forty five at fourteen metres.", Create(g), run_time=2)
        self.say("On the right, the undrained shear strength. It starts near fifty kilopascals, peaks at about one "
                 "hundred and sixty five near two metres, dips to about one hundred and ten at four to five metres, "
                 "and climbs back to one hundred and sixty five at fourteen metres.", Create(su), run_time=2)
        self.clear_stage()
        self.why("Why would a clay be strong near the top, weaker below, then strong again?",
                 ["Near the surface, stiff clays are often **overconsolidated** or **desiccated**: dried and "
                  "compressed in the past.",
                  "That crust can be **stronger** than the soil just beneath it.",
                  "Deeper down, strength grows again with **confining stress** and depth.",
                  "This is general background, not a claim of the thesis about Cowden."],
                 kind="BUT WHY?")
        self.matters("The dip at 4–5 m matters for caissons. A skirt of length **L** feels the **average** strength "
                     "over its depth, so short and long skirts see quite different soil. That average comes back "
                     "when we estimate the **installation suction**.")
        self.recap(["Real site is sand; oxCaisson-LEPP is **clay-only**, so use **Cowden clay** (PISA)",
                    "**G₀**: about **15 → 245 MPa** over 14 m; uniform below",
                    "**sᵤ**: about **50 → 165 → 110 → 165 kPa**; uniform below 14 m"],
                   next_up="Next: how fast does this clay lose its stiffness?")


# =====================================================================================
class S07_Degradation(C10Base):
    SECTION = "10.2 Stiffness degradation (Fig. 10.2, Eq. 6.8)"

    def construct(self):
        self.hook("By how much must you strain a stiff clay before it loses half its stiffness? Ten percent? One "
                  "percent?",
                  ["Take a guess before I tell you.",
                   "Most people guess something like one percent.",
                   "The real answer is about thirty times smaller. Let's see."])
        self.section("Section 7", "How fast the clay softens", "thesis Fig. 10.2 · Eq. 6.8 · guide p. 182")
        self.header("10.2 · Fitting Chapter 6's law (guide p. 182)")
        self.tag("thesis")
        eq = Tex_(r"\frac{G}{G_0}=\frac{1}{1+\left(\varepsilon_q/\varepsilon_{q,\mathrm{ref}}\right)^{\kappa}}",
                  size=48, color=GOLD).shift(UP * 1.6)
        lab = src("Eq. 6.8 (Chapter 6) · least-squares fit to Cowden data (Zdravković et al. 2015)", size=22)
        lab.next_to(eq, DOWN, buff=0.3)
        vals = Tex_(r"\varepsilon_{q,\mathrm{ref}}=0.00031,\qquad \kappa=0.77", size=44, color=INK).next_to(
            lab, DOWN, buff=0.5)
        self.say("oxCaisson N L E needs to know how the clay's shear modulus falls with strain. Chapter 6 gave the "
                 "law: G over G nought equals one over one plus strain over a reference strain, to the power "
                 "kappa.", Write(eq), FadeIn(lab))
        self.say("A least squares fit of published Cowden data, from Zdravkovic and colleagues 2015, gives a "
                 "reference strain of 0.00031 and a curvature kappa of 0.77. That's thesis Figure 10.2.",
                 Write(vals))
        self.clear_stage()
        self.header("10.2 · The degradation curve (our calculation from Eq. 6.8)")
        self.tag("worked")
        ax = Axes(x_range=[-6, -1, 1], y_range=[0, 1, 0.25], x_length=8, y_length=4.2,
                  axis_config=dict(color=MUTED, include_tip=False, font_size=20),
                  y_axis_config=dict(include_numbers=True, decimal_number_config=dict(num_decimal_places=2,
                                                                                    color=MUTED))).shift(DOWN * 0.3)
        ticks = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=24, color=MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.15)
                         for k in range(-6, 0)])
        xl = MathTex(r"\varepsilon_q", font_size=30).next_to(ax.x_axis, RIGHT, buff=0.2)
        yl = MathTex(r"G/G_0", font_size=30).next_to(ax.y_axis, UP, buff=0.2)
        lx = np.linspace(-6, -1, 200)
        c = curve(ax, lx, G_ratio(10 ** lx), color=GOLD)
        self.play(FadeIn(ax), FadeIn(ticks), FadeIn(xl), FadeIn(yl))
        self.say("Here's the curve, with strain on a log scale from one in a million to ten percent.", Create(c),
                 run_time=2)
        p1 = Dot(ax.c2p(np.log10(EPS_REF), 0.5), color=ACCENT, radius=0.09)
        l1 = MathTex(r"0.031\%:\ G/G_0=0.5", font_size=28, color=ACCENT).next_to(p1, RIGHT, buff=0.2)
        self.say("At a strain of 0.031 percent, exactly the reference strain, the clay has lost half its "
                 "stiffness. That's by definition of the reference strain: the bracket equals one.", FadeIn(p1),
                 FadeIn(l1))
        p2 = Dot(ax.c2p(-3, float(G_ratio(1e-3))), color=RED, radius=0.09)
        l2 = MathTex(r"0.1\%:\ G/G_0\approx 0.29", font_size=28, color=RED).next_to(p2, RIGHT, buff=0.2)
        self.say("At 0.1 percent, the guide works out G over G nought of about 0.29. So roughly seventy percent "
                 "of the stiffness is gone at a strain you couldn't see with your eye.", FadeIn(p2), FadeIn(l2))
        self.clear_stage()
        self.board("Checking 0.29 (worked in the guide, p. 182)",
                   [(r"\frac{\varepsilon_q}{\varepsilon_{q,\mathrm{ref}}}=\frac{0.001}{0.00031}=3.23",
                     "The strain ratio is 0.001 over 0.00031, about 3.23."),
                    (r"3.23^{0.77}=e^{0.77\ln 3.23}=e^{0.902}=2.46",
                     "Raise it to the power 0.77: about 2.46."),
                    (r"G/G_0=\frac{1}{1+2.46}=0.29",
                     "So G over G nought is one over 3.46, which is 0.29.")],
                   kind="worked")
        self.why("Why does the optimiser care how quickly the clay softens?",
                 ["The **SLS check** is a **rotation** under working loads.",
                  "Rotation depends on **stiffness**, and stiffness falls as strains grow.",
                  "A linear-elastic model would **under-predict** the rotation.",
                  "So oxCaisson-**NLE** (non-linear elastic) is used to check **θ_M**."],
                 kind="BUT WHY?")
        self.recap(["Eq. 6.8 fitted to Cowden data: **ε_q,ref = 0.00031**, **κ = 0.77** (Fig. 10.2)",
                    "Half the stiffness gone at **0.031 %** strain; about **70 %** gone at **0.1 %**",
                    "This softening feeds the **SLS rotation** check"],
                   next_up="Next: what does a caisson cost? Counting the steel.")


# =====================================================================================
class S08_Eq101(C10Base):
    SECTION = "10.3 Cost: steel volume (Eq. 10.1)"

    def construct(self):
        self.hook("How much steel is in a caisson ten metres wide? Can you work it out on the back of an envelope?",
                  ["You can, and we're about to.",
                   "The thesis assumes cost is set mainly by material, that is, by steel volume.",
                   "Two shapes: a ring for the skirt, a disc for the lid. That's all."])
        self.section("Section 8", "The cost: steel volume", "thesis Eq. 10.1 · guide p. 182")
        self.header("10.3 · The geometry (guide p. 182)")
        self.tag("thesis")
        cs = caisson_section(D=3.6, L=2.4, t=0.1, lid=0.22).shift(LEFT * 3 + UP * 0.2)
        txt = bullets(["cost ≈ **material cost** ≈ **steel volume**",
                       "skirt wall: **d_skirt / D = 0.005** (Houlsby, Kelly, Huxtable & Byrne 2005)",
                       "lid: **d_lid / D = 0.05**",
                       "both thicknesses **scale with D**"], width_chars=38, size=26).to_edge(RIGHT, buff=0.6)
        self.play(FadeIn(cs))
        self.say("Cost is assumed to be set mainly by material cost, which means steel volume. The skirt wall "
                 "thickness is half a percent of the diameter, following Houlsby, Kelly, Huxtable and Byrne 2005. "
                 "The lid is five percent of the diameter thick.", FadeIn(txt[:3]))
        self.say("Notice: both thicknesses are fixed fractions of D. That one choice shapes the whole answer, as "
                 "you'll see in a moment.", FadeIn(txt[3]))
        self.clear_stage()
        self.header("10.3 · The skirt is a ring (derivation, guide p. 182)")
        self.tag("derivation")
        outer = Circle(radius=1.6, color=STEEL, stroke_width=3)
        inner = Circle(radius=1.42, color=STEEL, stroke_width=3)
        ring = Difference(Circle(radius=1.6), Circle(radius=1.42), fill_color=STEEL, fill_opacity=0.6,
                          stroke_width=0)
        g = VGroup(ring, outer, inner).shift(LEFT * 4)
        lD = MathTex("D", font_size=30, color=ACCENT).next_to(outer, UP, buff=0.1)
        lDi = MathTex(r"D-2d_{\rm skirt}", font_size=26, color=MUTED).move_to(g)
        self.play(FadeIn(g), FadeIn(lD), FadeIn(lDi))
        self.say("Seen from above, the skirt is a thin ring. Its outer diameter is D, and its inner diameter is D "
                 "minus twice the wall thickness.")
        self.clear_stage(keep_header=True)
        self.board("Eq. 10.1, step by step",
                   [(r"A_{\rm ring}=\frac{\pi}{4}\left(D^2-(D-2d_{\rm skirt})^2\right)=\pi\left(Dd_{\rm skirt}-"
                     r"d_{\rm skirt}^2\right)",
                     "The ring's area is pi over four times D squared minus the inner diameter squared. Expand the "
                     "bracket and the D squared terms cancel, leaving pi times D d skirt minus d skirt squared."),
                    (r"=\pi D^2\left(\frac{d_{\rm skirt}}{D}-\left(\frac{d_{\rm skirt}}{D}\right)^2\right)",
                     "Pull out D squared, so the thickness appears only as the ratio d skirt over D."),
                    (r"\mathrm{Vol}_{\rm skirt}=L\,\pi D^2\,(0.005-0.000025)=\pi D^3\,(0.004975)\,\frac{L}{D}",
                     "Multiply by the skirt length L. With the ratio 0.005, the bracket is 0.004975, and L times D "
                     "squared is D cubed times L over D."),
                    (r"\mathrm{Vol}_{\rm lid}=\frac{\pi D^2}{4}\cdot 0.05\,D=\pi D^3\,(0.0125)",
                     "The lid is a disc of area pi D squared over four and thickness 0.05 D, so pi D cubed times "
                     "0.0125."),
                    (r"\mathrm{Vol}_{\rm caisson}=\pi D^3\left(0.004975\,\frac{L}{D}+0.0125\right)\quad(10.1)",
                     "Add them, and you have thesis Equation 10.1: pi D cubed, times 0.004975 L over D plus 0.0125.")],
                   kind="derivation", size=34)
        self.recap(["Cost ≈ steel volume; **d_skirt = 0.005 D**, **d_lid = 0.05 D**",
                    "Skirt ring + lid disc gives **Eq. 10.1**",
                    "**Vol = π D³ (0.004975 L/D + 0.0125)**"],
                   next_up="Next: what this formula is telling us about the best shape.")


# =====================================================================================
class S09_VolumeInsight(C10Base):
    SECTION = "10.3 What Eq. 10.1 tells us"

    def construct(self):
        self.hook("Halve the diameter of a caisson but keep its shape. How much steel do you save? Half? A quarter?",
                  ["Think about it in terms of the formula we just built.",
                   "Every dimension scales with D, including the thicknesses.",
                   "So the answer is: seven eighths. Let's see why that drives the whole design."])
        self.section("Section 9", "Cubic in D, linear in L/D", "thesis Eq. 10.1 · guide p. 182")
        self.header("10.3 · In plain words (guide p. 182)")
        self.tag("worked")
        idea = self.box("idea", "Both thicknesses are fixed fractions of **D**, so **every dimension scales with D** "
                        "and the volume grows with **D³**. **L/D** only adds skirt steel **linearly**. Halving D at "
                        "the same L/D cuts the steel **eightfold**, so **slender** caissons (small D, large L/D) are "
                        "**cheapest**.", width_chars=56, size=28)
        self.say("Here's the guide's reading of Equation 10.1. Every dimension scales with D, so the volume grows "
                 "with D cubed. The aspect ratio L over D only adds skirt steel linearly.", FadeIn(idea))
        self.say("Halve D at the same L over D, and the steel drops by a factor of eight. So, if steel were the "
                 "only thing that mattered, slender caissons, small and deep, would win.")
        self.clear_stage()
        self.header("10.3 · Contours of steel volume (Eq. 10.1, exact)")
        self.tag("worked")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        levels = [10, 20, 40, 70, 100, 150, 220]
        cs = VGroup(*[vol_contour(ax, v, color=interpolate_color(ManimColor(GOLD), ManimColor(RED), i / 6))
                      for i, v in enumerate(levels)])
        labs = VGroup()
        for v, c in zip(levels, cs):
            if len(c.points):
                labs.add(T(f"{v}", size=18, color=MUTED).next_to(c.get_end(), UP, buff=0.05))
        unit = T("contours in m³", size=20, color=MUTED).next_to(axg, RIGHT, buff=0.3).shift(UP * 1.5)
        self.play(FadeIn(axg), FadeIn(unit))
        self.say("Here's the design space: diameter from six to eighteen metres across, L over D from zero to two "
                 "up. The curves are contours of steel volume, from ten to two hundred and twenty cubic metres, "
                 "straight from Equation 10.1.", LaggedStart(*[Create(c) for c in cs], lag_ratio=0.2),
                 FadeIn(labs), run_time=3)
        self.say("See how nearly vertical they are? Moving right, increasing D, crosses contours quickly. Moving up, "
                 "increasing L over D, barely changes the cost. That's cubic versus linear in a picture.")
        self.clear_stage()
        self.header("10.3 · The lid is a big share (worked in the guide, p. 182)")
        self.tag("worked")
        tbl = table([["L/D", "lid share of steel", "skirt share"],
                     ["2", f"{lid_share(2) * 100:.0f} %", f"{(1 - lid_share(2)) * 100:.0f} %"],
                     ["0.74", f"{lid_share(0.74) * 100:.0f} %", f"{(1 - lid_share(0.74)) * 100:.0f} %"],
                     ["0 (a footing)", "100 %", "0 %"]], [3.2, 4.2, 3.2], size=26).shift(UP * 0.8)
        self.play(FadeIn(tbl))
        self.say("A surprise: the lid is a large share of the steel. At L over D of two, it's about fifty six "
                 "percent. At 0.74, about seventy seven percent. That's because the lid is ten times thicker than "
                 "the skirt wall.")
        f = Tex_(r"\text{lid share}=\frac{0.0125}{0.004975\,L/D+0.0125}", size=38, color=GOLD).next_to(tbl, DOWN,
                                                                                                       buff=0.6)
        self.say("The share is just the lid term over the whole bracket.", Write(f))
        self.clear_stage()
        self.board("Checking the two optima (worked in the guide, p. 182)",
                   [(r"D=6.4,\ L/D=2:\ \ \pi(6.4)^3(0.00995+0.0125)=\pi(262.1)(0.02245)=18.5\ \mathrm{m^3}",
                     "Let's check the thesis's two answers with Equation 10.1. Six point four metres and L over D of "
                     "two: pi times 262.1 times 0.02245 is 18.5 cubic metres. Matches."),
                    (r"D=11.2,\ L/D=0.74:\ \ \pi(1404.9)(0.00368+0.0125)=71.4\ \mathrm{m^3}",
                     "Eleven point two metres and 0.74: pi times 1404.9 times 0.0162 is 71.4. Also matches."),
                    (r"D=12,\ L/D=1\ (\text{start}):\ \ \pi(1728)(0.017475)=94.9\ \mathrm{m^3}",
                     "And the optimiser's starting guess, twelve metres and L over D of one, would use 94.9 cubic "
                     "metres. Keep that number for later.")],
                   kind="worked", size=32)
        self.check("Two caissons have the same L/D. One has D = 8 m, the other D = 12 m. Roughly how much more "
                   "steel does the bigger one use?",
                   ["1.5 times", "2.25 times", "about 3.4 times", "9 times"], correct=2,
                   explanation=["Volume scales with D cubed at fixed L/D: 1.5 cubed is 3.375, so about 3.4 times.",
                                "Not 1.5, that's linear; not 2.25, that's area. Thicknesses scale too, so it's a "
                                "full cube."])
        self.recap(["Volume **∝ D³** at fixed L/D; **linear** in L/D",
                    "Lid ≈ **56 %** of steel at L/D = 2, **77 %** at 0.74",
                    "Checks: **18.5 m³** (6.4, 2), **71.4 m³** (11.2, 0.74), **94.9 m³** (12, 1)"],
                   next_up="Next: the two constraints. First, how much may the caisson tilt?")
