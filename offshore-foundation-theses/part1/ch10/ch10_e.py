"""Part I, Chapter 10 (scenes 19-22): installability (the 350 kPa suction limit), the guide's rough suction
check, the re-optimised design (Fig. 10.8) and the chapter summary.

Source: guide pp. 185-186 (thesis Section 10.4). The pressure arithmetic and the rough suction formula are
worked in the guide (illustration, not the thesis's Houlsby & Byrne 2005a calculation); the suction-installation
mechanics box is background."""
from ch10_common import *  # noqa: F401,F403


# =====================================================================================
class S19_Installability(C10Base):
    SECTION = "10.4 Installability: how much suction is there?"

    def construct(self):
        self.hook("You can't suck harder than a vacuum. So how much suction can a pump on the seabed really make?",
                  ["Here's the twist I promised at the start.",
                   "Our beautiful slender caisson has to get into the ground first.",
                   "And there's a hard physical ceiling on how hard you can pull."])
        self.section("Section 19", "Installability: the suction ceiling", "thesis Section 10.4 · guide p. 185")
        self.header("10.4 · How a suction caisson goes in (background)")
        self.tag("background")
        bed = Rectangle(width=12, height=2.6, fill_color=SOIL_DARK, fill_opacity=0.6, stroke_width=0).shift(DOWN * 2.1)
        water = Rectangle(width=12, height=4.0, fill_color=SEA, fill_opacity=0.25, stroke_width=0).shift(UP * 1.2)
        cs = caisson_section(D=2.6, L=2.0, t=0.08, lid=0.14, plug=False).move_to(UP * 0.2)
        pump = Rectangle(width=0.4, height=0.3, color=GOLD, fill_opacity=0.8).next_to(cs, UP, buff=0)
        steps = bullets(["**1. self-weight**: the skirt cuts in a little under its own weight",
                         "**2. pump** water out of the space under the lid",
                         "**3.** pressure inside drops: the **pressure difference** on the lid pushes it **down**",
                         "resisted by **skirt friction** (outside and inside) and **tip resistance**"],
                        width_chars=40, size=24).to_edge(RIGHT, buff=0.4).shift(UP * 0.5)
        self.play(FadeIn(water), FadeIn(bed), FadeIn(cs), FadeIn(pump))
        self.say("Quick background on installation. First, the caisson is lowered and its skirt cuts into the "
                 "seabed under its own weight.", cs.animate.shift(DOWN * 0.8), pump.animate.shift(DOWN * 0.8),
                 FadeIn(steps[0]))
        arrows = VGroup(*[Arrow(UP * 0.6 + RIGHT * x, DOWN * 0.1 + RIGHT * x, color=GOLD, buff=0) for x in
                          (-0.8, 0, 0.8)]).move_to(cs.get_top() + UP * 0.6)
        self.play(FadeIn(arrows), FadeIn(steps[1:3]), run_time=0.6)
        self.say("Then a pump removes water from under the lid. The pressure inside drops below the pressure "
                 "outside, and that difference acting on the lid pushes the caisson down.",
                 VGroup(cs, pump, arrows).animate.shift(DOWN * 0.8), run_time=2.5)
        self.say("What resists it? Friction on the outside and inside of the skirt, and the soil at the skirt tip. "
                 "Longer skirts mean more friction, which means more suction needed.", FadeIn(steps[3]))
        self.clear_stage()
        self.header("10.4 · The 350 kPa ceiling (guide p. 185)")
        self.tag("thesis")
        b = self.box("thesis", "In **25 m** of water, the most suction available before **cavitation** is about "
                     "**350 kPa**: a **highly simplified** figure; the real limit depends on things like **pump "
                     "location** and whether the pump can truly reduce the pressure to zero.", width_chars=54,
                     size=26).shift(UP * 1.6)
        self.say("The thesis takes the most suction available in twenty five metres of water, before cavitation, "
                 "as about three hundred and fifty kilopascals. It calls this a highly simplified figure: the real "
                 "limit depends on things like where the pump sits and whether it can truly pull the pressure down "
                 "to zero.", FadeIn(b))
        bar = VGroup()
        ax = NumberLine(x_range=[0, 400, 50], length=10, include_numbers=True, font_size=20,
                        color=MUTED).shift(DOWN * 1.6)
        w = Rectangle(width=ax.n2l(250) - ax.n2l(0), height=0.5, fill_color=WATER, fill_opacity=0.7,
                      stroke_width=0).move_to(ax.n2p(125) + UP * 0.45)
        a = Rectangle(width=ax.n2l(100) - ax.n2l(0), height=0.5, fill_color=PURPLE, fill_opacity=0.7,
                      stroke_width=0).move_to(ax.n2p(300) + UP * 0.45)
        lw = T("water at 25 m ≈ 250 kPa", size=20).next_to(w, UP, buff=0.1)
        la = T("atmosphere ≈ 100 kPa", size=20).next_to(a, UP, buff=0.1)
        unit = T("absolute pressure outside the caisson at the seabed (kPa)", size=20, color=MUTED).next_to(ax, DOWN,
                                                                                                        buff=0.3)
        bar.add(ax, w, a, lw, la, unit)
        self.play(FadeIn(ax), FadeIn(unit))
        self.say("Where does three fifty come from? The guide explains it. The water pressure at twenty five metres "
                 "is about two hundred and fifty kilopascals.", FadeIn(w), FadeIn(lw))
        self.say("Add atmospheric pressure, about a hundred. So the absolute pressure outside is about three fifty. "
                 "The pump can't lower the absolute pressure inside below zero, and near zero the water cavitates: "
                 "it boils into vapour. So the largest possible pressure difference is about three fifty.",
                 FadeIn(a), FadeIn(la))
        self.clear_stage()
        self.board("Water pressure at 25 m (background check)",
                   [(r"p=\rho_w g h\approx 1025\times 9.81\times 25\ \mathrm{Pa}",
                     "Check the water part yourself. Pressure is density times g times depth: about one thousand "
                     "and twenty five, times 9.81, times twenty five."),
                    (r"\approx 251\ \mathrm{kPa}", "That's about two hundred and fifty one kilopascals."),
                    (r"p_{abs}\approx 251+101\approx 350\ \mathrm{kPa}=\text{max. suction}",
                     "Plus about one hundred and one for the atmosphere: about three hundred and fifty. That's the "
                     "ceiling.")],
                   kind="background")
        self.recap(["Suction installation: pump water out, **pressure difference** pushes the lid down",
                    "Resisted by **skirt friction** and **tip resistance**",
                    "Ceiling ≈ **350 kPa** in 25 m of water (≈ 250 water + 100 atmosphere), before **cavitation**"],
                   next_up="Next: how much suction does our optimum need?")


# =====================================================================================
class S20_RequiredSuction(C10Base):
    SECTION = "10.4 Required suction: the 962 kPa problem"

    def construct(self):
        self.hook("Our optimum needs 962 kilopascals of suction. The ceiling is 350. How did we miss that?",
                  ["We didn't miss it; we just hadn't asked yet.",
                   "Equation 10.2 knows nothing about installation.",
                   "So let's estimate the suction ourselves, on the back of an envelope, and see why long skirts "
                   "are the problem."])
        self.section("Section 20", "How much suction is needed?", "thesis Section 10.4, Fig. 10.8a · guide p. 185")
        self.header("10.4 · The thesis's calculation (guide p. 185)")
        self.tag("thesis")
        b = bullets(["required suction from **Houlsby & Byrne (2005a)**",
                     "total vertical load during installation: **3 MN**",
                     "adhesion factors **α_o = α_i = 0.5**: skirt friction = **0.5 sᵤ** outside and inside",
                     "the 6.4 m, L/D = 2 optimum needs **962 kPa**: **far more** than 350"],
                    width_chars=56, size=28)
        self.say("The thesis computes the required suction with the method of Houlsby and Byrne, 2005, assuming a "
                 "total vertical load of three meganewtons during installation, and adhesion factors of a half "
                 "outside and inside: skirt friction equals half the undrained strength.", FadeIn(b[:3]))
        self.say("The answer for our optimum: nine hundred and sixty two kilopascals. Nearly three times the "
                 "ceiling. It simply cannot be installed.", FadeIn(b[3]))
        self.clear_stage()
        self.board("A rough check (illustration, guide p. 185)",
                   [(r"\underbrace{2\,\alpha\,\bar s_u\,\pi D L}_{\text{friction, both faces}}=V+s\,A,\qquad "
                     r"A=\frac{\pi D^2}{4}",
                     "Here's the guide's rough check, ignoring tip resistance. Friction on both faces of the skirt, "
                     "two alpha times the average strength times pi D L, must be overcome by the vertical load V "
                     "plus the suction s acting on the lid area."),
                    (r"\alpha=0.5:\ \ s=\frac{\bar s_u\,\pi D L}{\pi D^2/4}-\frac{V}{A}=4\,\bar s_u\,\frac{L}{D}-"
                     r"\frac{V}{A}",
                     "With alpha a half, divide through by the area: the suction is four times the average strength "
                     "times L over D, minus V over A."),
                    (r"(6.4,\,2):\ \bar s_u\approx 128:\ \ s\approx 4(128)(2)-\frac{3000}{32.2}\approx 930\ "
                     r"\mathrm{kPa}",
                     "For the slender optimum, with an average strength of about 128 from Figure 10.1, that's about "
                     "nine hundred and thirty kilopascals. The thesis's full calculation gives nine sixty two. "
                     "Close!"),
                    (r"(11.2,\,0.74):\ \bar s_u\approx 121:\ \ s\approx 358-30\approx 330\ \mathrm{kPa}",
                     "For a wide, shallow caisson, 11.2 metres and 0.74, the average strength is about 121, giving "
                     "about three hundred and thirty. The thesis gives 349.9.")],
                   kind="illustration", size=32)
        self.why("Why does the required suction grow with L/D, and hardly depend on D?",
                 ["Friction acts on the **skirt area** ∝ **D × L**.",
                  "Suction acts on the **lid area** ∝ **D²**.",
                  "Their ratio is ∝ **L/D**: the **aspect ratio** sets the suction.",
                  "So a **350 kPa** ceiling caps **L/D near 0.7–0.75** in this clay (guide p. 185)."],
                 kind="BUT WHY?")
        self.header("10.4 · Required suction across the design space (rough formula)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        lv = [100, 200, 350, 500, 700, 900]
        cs = VGroup()
        for v in lv:
            pts = []
            for d in np.linspace(6, 18, 60):
                from scipy.optimize import brentq
                g = lambda ld: rough_suction(d, ld) - v
                try:
                    if g(0.05) * g(2.0) < 0:
                        pts.append(ax.c2p(d, brentq(g, 0.05, 2.0)))
                except ValueError:
                    pass
            m = VMobject(color=(RED if v == 350 else MUTED), stroke_width=(5 if v == 350 else 2))
            if len(pts) > 2:
                m.set_points_smoothly(pts)
                cs.add(m)
        labs = VGroup(*[T(f"{v}", size=18, color=(RED if v == 350 else MUTED)).next_to(c.get_end(), RIGHT, buff=0.08)
                        for v, c in zip(lv, cs)])
        cap = VGroup(T("contours of required suction (kPa)", size=20),
                     T("from the guide's rough formula", size=20, color=ORANGE),
                     T("with rough sᵤ from Fig. 10.1", size=20, color=ORANGE),
                     T("red: the 350 kPa ceiling", size=20, color=RED)).arrange(DOWN, aligned_edge=LEFT,
                                                                                buff=0.2).to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(axg), FadeIn(cap))
        self.say("Here's the rough formula drawn across the whole design space. The contours are nearly "
                 "horizontal: required suction depends on L over D, and hardly on D, exactly as we just argued.",
                 LaggedStart(*[Create(c) for c in cs], lag_ratio=0.2), FadeIn(labs), run_time=3)
        self.say("The red contour is three hundred and fifty. Everything above it can't be installed. And our "
                 "slender optimum, in the top left corner, is way above it. Thesis Figure 10.8a shows the real "
                 "version; the unfilled region at the bottom holds caissons so short they'd go in under self weight "
                 "alone.")
        self.recap(["Thesis (Houlsby & Byrne 2005a, **V = 3 MN**, **α = 0.5**): optimum needs **962 kPa**",
                    "Rough check: **s ≈ 4 s̄ᵤ L/D − V/A** gives ≈ **930** and ≈ **330 kPa**",
                    "Suction scales with **L/D**: the ceiling caps **L/D ≈ 0.7–0.75**"],
                   next_up="Next: add installability to the optimiser, and watch the answer flip.")


# =====================================================================================
class S21_Reoptimise(C10Base):
    SECTION = "10.4 Re-optimising with installability (Fig. 10.8b)"

    def construct(self):
        self.hook("Add one more rule, and the cheapest caisson becomes almost twice as wide and a third as deep. "
                  "How can one constraint change so much?",
                  ["Because it cuts off the corner where the old optimum lived.",
                   "The optimiser has to find a new corner.",
                   "And that new corner is in a completely different part of the map."])
        self.section("Section 21", "Re-optimising with installability", "thesis Fig. 10.8b · guide p. 185")
        self.header("10.4 · The new problem (guide p. 185)")
        self.tag("thesis")
        eq = VGroup(Tex_(r"\min\ \pi D^3\left(0.004975\,L/D+0.0125\right)", size=40, color=GOLD),
                    Tex_(r"d_{ULS}\le 1,\quad \theta_M\le 0.5^\circ,", size=38),
                    Tex_(r"s_{\rm required}\le 350\ \mathrm{kPa}", size=40, color=RED)).arrange(DOWN, buff=0.3)
        eq.shift(UP * 1.6)
        self.say("Same objective, same two constraints, plus one more: the required suction must not exceed three "
                 "hundred and fifty kilopascals.", Write(eq))
        tbl = table([["", "D (m)", "L/D", "L (m)", "steel (m³)", "d_ULS", "θ_M", "suction (kPa)"],
                     ["new optimum", "11.2", "0.74", "≈ 8.3", "71.4", "0.9996", "0.22°", "349.9"]],
                    [2.4, 1.2, 1.1, 1.3, 1.6, 1.4, 1.2, 2.1], size=22).next_to(eq, DOWN, buff=0.6)
        self.say("The answer: 11.2 metres wide, L over D of 0.74, so a skirt about 8.3 metres long, with 71.4 cubic "
                 "metres of steel. About four times the 18.5 from before.", FadeIn(tbl))
        self.say("Check the constraints: distance to failure 0.9996, just under one. Rotation 0.22 degrees, well "
                 "under half a degree. Suction 349.9, just under the ceiling.")
        self.clear_stage()
        self.header("10.4 · The flip, on the map (illustration)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        uls = contour_line(ax, toy_dULS, 1.0, color=RED, width=4)
        feas = feasible_region(ax, toy_dULS, 1.0, color=GREEN, opacity=0.15)
        from scipy.optimize import brentq
        pts = []
        for d in np.linspace(6, 18, 60):
            g = lambda ld: rough_suction(d, ld) - SUCTION_LIMIT
            if g(0.05) * g(2.0) < 0:
                pts.append(ax.c2p(d, brentq(g, 0.05, 2.0)))
        inst = VMobject(color=ORANGE, stroke_width=5)
        inst.set_points_smoothly(pts)
        cut = Polygon(*pts, ax.c2p(18, 2), ax.c2p(6, 2), stroke_width=0, fill_color=RED, fill_opacity=0.18)
        old = Star(n=5, outer_radius=0.15, color=WHITE, fill_opacity=1).move_to(ax.c2p(6.4, 2))
        new = Star(n=5, outer_radius=0.17, color=GOLD, fill_opacity=1).move_to(ax.c2p(11.2, 0.74))
        lo = T("old: 6.4 m, 2", size=20).next_to(old, RIGHT, buff=0.1)
        ln = T("new: 11.2 m, 0.74", size=20, color=GOLD).next_to(new, DR, buff=0.05)
        cap = VGroup(T("red: d_ULS = 1 (made-up)", size=20, color=RED),
                     T("orange: suction = 350 kPa", size=20, color=ORANGE),
                     T("(rough formula)", size=18, color=MUTED)).arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT,
                                                                                                         buff=0.3)
        self.play(FadeIn(axg), Create(uls), FadeIn(feas), FadeIn(old), FadeIn(lo))
        self.say("Here's the map again. The old optimum sits in the top left corner.")
        self.say("Now draw the installation limit in orange. Everything above it, shaded red, can't be installed. "
                 "It chops off the whole top of the map, including the old corner.", Create(inst), FadeIn(cut),
                 FadeIn(cap))
        self.say("The new feasible region is the green below the orange line. Its cheapest point is the new "
                 "corner, where the ultimate boundary meets the installation boundary: wide and shallow.",
                 FadeIn(new), FadeIn(ln))
        self.clear_stage()
        self.why("Which constraints are active at the new optimum, and what does that tell you?",
                 ["**ULS** is active: d_ULS = **0.9996**.",
                  "**Installability** is active: suction = **349.9 kPa**.",
                  "**SLS** is slack: θ_M = **0.22°**, less than half the limit.",
                  "Two active constraints in two variables pin a **corner**: installability **flipped** the design "
                  "from **slender and deep** to **wide and shallow**."],
                 kind="BUT HOW?")
        self.header("10.4 · Limitations (guide p. 185)")
        self.tag("thesis")
        lim = self.box("caution", "The study is **highly simplified**. A real design must also check structural "
                       "**fatigue (FLS)**, structural **capacity (ULS)** and **cyclic loading (SLS)**. Still, the "
                       "approach proved **very efficient**: it saves design time and may give **better designs**.",
                       width_chars=56, size=28)
        self.say("The thesis is careful about limitations. A real design must also check structural fatigue, "
                 "structural capacity and cyclic loading. Still, the approach proved very efficient: it saves design "
                 "time, and it may find better designs than a hand loop ever would.", FadeIn(lim))
        self.recap(["With **suction ≤ 350 kPa**: **11.2 m, L/D = 0.74 (L ≈ 8.3 m), 71.4 m³**",
                    "Active: **ULS** (0.9996) and **installability** (349.9 kPa); slack: **SLS** (0.22°)",
                    "About **4× the steel**: installability decides the shape"],
                   next_up="Last: the chapter in one page, and some questions to test yourself.")


# =====================================================================================
class S22_Summary(C10Base):
    SECTION = "Chapter 10 summary"

    def construct(self):
        self.hook("If you had to explain this whole chapter to a friend in thirty seconds, what would you say?",
                  ["Let me have a go, and then you test yourself.",
                   "Design is optimisation. Speed makes it possible. And the ground always gets a vote.",
                   "Now the details."])
        self.section("Summary", "Chapter 10 in one page", "guide pp. 185–186")
        self.header("10 · Chapter summary (guide pp. 185–186)")
        self.tag("thesis")
        pts = bullets(["sizing = **constrained optimisation**: min steel s.t. **θ_M ≤ 0.5°**, **d_ULS ≤ 1** "
                       "(Eqs 10.2–10.3)",
                       "loads: **London Array** (SLS 5.33 MN, 219 MNm; ULS 7.20 MN, 295.65 MNm); soil: **Cowden clay** "
                       "(ε_ref 0.00031, κ 0.77)",
                       "steel **π D³ (0.004975 L/D + 0.0125)**: cubic in D, linear in L/D (Eq. 10.1)",
                       "**ULS governs**: graphical **6.7 m, 2, 21.2 m³**; fmincon **6.4 m, 2, 18.5 m³** in 11 trials, "
                       "13 min",
                       "**3DFE** confirms: rotation < 0.5°, ULS loads inside the envelope",
                       "needs **962 kPa** vs ≈ **350**; with the limit: **11.2 m, 0.74, 71.4 m³** (≈ 4×)",
                       "works **only because oxCaisson is fast**; real design adds FLS, structural ULS, cyclic SLS"],
                      width_chars=70, size=24)
        for i in range(len(pts)):
            self.say(["One: sizing a caisson is a constrained optimisation. Minimise steel subject to a rotation "
                      "limit and a distance to failure limit.",
                      "Two: London Array loads on a hypothetical Cowden clay site.",
                      "Three: steel volume is cubic in D and linear in L over D, so slender caissons are cheap.",
                      "Four: ultimate governs. The picture gives 6.7 metres; fmincon gives 6.4 metres and 18.5 cubic "
                      "metres in thirteen minutes.",
                      "Five: finite elements confirm the optimum is safe.",
                      "Six: but it needs 962 kilopascals of suction against about 350 available. With that limit, "
                      "the optimum becomes 11.2 metres, 0.74, and 71.4 cubic metres.",
                      "Seven: none of this is practical without a fast model, and a real design must add fatigue, "
                      "structural and cyclic checks."][i], FadeIn(pts[i]))
        self.clear_stage()
        self.check("Why is the cheapest caisson, ignoring installation, slender and deep?",
                   ["Deep skirts are cheaper to fabricate",
                    "Steel grows with D³ but only linearly with L/D, so trade diameter for skirt length along "
                    "d_ULS = 1",
                    "Serviceability forces long skirts",
                    "The solver started at L/D = 2"], correct=1,
                   explanation=["Along the ULS boundary a deeper skirt allows a smaller D, and D³ falls faster "
                                "than the linear L/D term rises, until L/D hits its bound of 2.",
                                "Serviceability was slack, so it can't be the reason."])
        self.check("What does d_ULS = 0.8 mean?",
                   ["The loads are 80 % of the moment capacity",
                    "The ULS point is 80 % of the way from the origin to the envelope along its own ray",
                    "There is an 80 % chance of survival",
                    "The rotation is 80 % of the limit"], correct=1,
                   explanation=["So all the loads could grow by 1 / 0.8 = 1.25 times before failure."])
        self.check("Why can't the 6.4 m caisson be installed, and what fixes it?",
                   explanation=["It needs 962 kPa of suction, but only about 350 kPa, water plus atmospheric "
                                "pressure, is available before cavitation.",
                                "A wider, shallower caisson, 11.2 metres with L over D of 0.74, has less skirt "
                                "friction per unit of lid area."])
        self.check("Give two drawbacks of the graphical approach.",
                   explanation=["It isn't automated, and it's less accurate than the solver.",
                                "And it can't handle more than two decision variables."])
        self.recap(["Design = **optimisation**; speed makes it **practical**",
                    "**ULS** drives you to **slender** caissons; **installability** drives you back to **wide** ones",
                    "Optimum with installation: **11.2 m, L/D = 0.74, 71.4 m³**"],
                   next_up="Chapter 11: what the whole thesis contributes, and what's left to do.")
