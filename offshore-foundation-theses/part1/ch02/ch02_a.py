"""Part I, Chapter 2 (scenes 00-05): roadmap, the Winkler hypothesis and 6DoF, axes and work-conjugate
loads, slices and soil reactions with their sign convention, Eqs 2.1-2.2 (tractions to reactions) and
Eq 2.3 (rigid-body kinematics, the matrix J).

Source: guide pp. 25-30 (thesis Sections 2.1-2.2, Defs 2.1-2.4, Eqs 2.1-2.3, Figs 2.1-2.2)."""
from ch02_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C2Base):
    SECTION = "Chapter 2 overview"

    def construct(self):
        self.hook("How do you turn a 3D caisson buried in soil into a problem a laptop solves in a second?",
                  ["Welcome back! Here's today's puzzle.",
                   "A suction caisson sits inside a huge three-dimensional block of soil. A full 3D finite element "
                   "model of it takes hours. So how could we possibly get the same answer in about a second?",
                   "By the end of this lecture you'll know exactly how. And the trick is surprisingly elegant."])
        self.section("Chapter 2", "The Winkler model behind oxCaisson", "thesis Eqs 2.1 to 2.55 · guide pages 25 to 49")
        self.objectives([
            "State the Winkler hypothesis and the 6DoF sign conventions of the thesis.",
            "Derive how a rigid caisson's slices move, using the matrix J.",
            "Use virtual work to derive the equilibrium and the stiffness of the whole caisson.",
            "Derive the elasto-plastic stiffness of a yielding soil spring.",
            "Explain the 1D finite element program that solves the model.",
        ], intro="This is a big chapter, and a really important one, because every later chapter builds on it. "
                 "By the end of it you should be able to do five things.")

        # ---------------- the one-sentence idea
        self.header("Chapter 2: the idea in one picture")
        self.tag("thesis")
        sb = sea_and_seabed(show_sea=False, seabed=1.4, bottom=-3.3, width=6.0).shift(LEFT * 3.6)
        cs = caisson_section(D=2.4, L=3.4, t=0.08, lid=0.16, top_y=1.6).shift(LEFT * 3.6)
        lab3 = T("3D caisson in a soil continuum", size=22, color=MUTED).next_to(sb, UP, buff=0.3)
        self.play(FadeIn(sb), FadeIn(cs), FadeIn(lab3), run_time=1.2)
        self.say("Here's the whole chapter in one picture. On the left, the real problem: a caisson, with its soil "
                 "plug, buried in a three-dimensional block of soil. Six load components act at the top.")
        arrow = Arrow(LEFT * 0.4, RIGHT * 0.9, color=GOLD, stroke_width=6)
        st = slice_stack(top=(3.6, 1.8, 0), L=4.0, n=8, w=1.0)
        lab1 = T("1D line of rigid slices + springs", size=22, color=MUTED).next_to(st, UP, buff=0.2)
        self.say("On the right, what oxCaisson turns it into: a vertical line of rigid horizontal slices. Each "
                 "slice is held by soil reactions, which we think of as springs, and there's one extra spring at "
                 "the base. This is thesis Figure 2.3.",
                 GrowArrow(arrow), LaggedStart(Create(st[0]), Create(st[1]), Create(st[2]), Create(st[3]),
                                               Create(st[4]), FadeIn(st[5]), lag_ratio=0.2), FadeIn(lab1), run_time=3.5)
        self.say("Chapter 2 answers one question. If we know how the soil pushes back on each slice as that slice "
                 "moves, how do we get the response of the whole caisson to the six loads at its top?")
        self.say("And the answer comes in three layers. Let's look at the roadmap.")
        self.clear_stage()

        # ---------------- roadmap
        self.header("Chapter 2 roadmap")
        self.tag("thesis")
        rows = table([["Layer", "What it does", "Equations", "Scenes"],
                      ["1. Rigid caisson", "virtual work gives equilibrium and stiffness", "2.1 – 2.14", "1 – 9"],
                      ["2. Spring laws", "linear, non-linear and elasto-plastic springs", "2.15 – 2.27", "10 – 13"],
                      ["3. Finite elements", "flexible skirt, non-linear soil, Newton–Raphson", "2.28 – 2.55", "14 – 19"]],
                     [2.6, 5.4, 2.0, 1.6], size=22)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Layer one: the virtual-work derivation of equilibrium and stiffness for a rigid caisson. "
                 "Equations 2.1 to 2.14.")
        self.say("Layer two: the spring laws. Linear elastic for oxCaisson-LE, non-linear elastic for "
                 "oxCaisson-NLE, and elasto-plastic for oxCaisson-LEPP, with the elasto-plastic stiffness. "
                 "Equations 2.15 to 2.27.")
        self.say("Layer three: a small one-dimensional finite element program, for flexible skirts and "
                 "non-linear soil. Equations 2.28 to 2.55.")
        self.say("And here's the beautiful part. Once this skeleton is built, later chapters only have to "
                 "supply the springs. Chapter 3 calibrates linear springs, Chapter 6 non-linear ones, "
                 "Chapter 9 yield surfaces. Everything else is reused.")
        self.why("Why bother building one general framework, instead of a separate model for each soil type?",
                 ["Each new soil model then needs only **new springs**, not a new derivation or a new program.",
                  "The equilibrium, stiffness and solver are derived **once**, so they are checked once.",
                  "Results from different soil models can be compared **fairly**, because everything else is "
                  "identical."])
        self.matters("A design office wants one tool, not five. Because oxCaisson's skeleton is shared, the same "
                     "program can check fatigue, serviceability and the ultimate state just by swapping the springs.")
        self.recap(["The 3D caisson becomes a 1D line of rigid slices held by springs (thesis Fig. 2.3).",
                    "Layer 1: virtual work gives equilibrium and stiffness (Eqs 2.1–2.14).",
                    "Layer 2: elastic and elasto-plastic springs (Eqs 2.15–2.27).",
                    "Layer 3: a 1D finite element program (Eqs 2.28–2.55)."],
                   next_up="The one assumption everything rests on: the Winkler hypothesis.")


# =====================================================================================
class S01_WinklerHypothesis(C2Base):
    SECTION = "2.1 The Winkler hypothesis"

    def construct(self):
        self.hook("Is it allowed to model soil as something it obviously isn't?",
                  ["Here's a philosophical one to start.",
                   "Every engineer knows soil is a continuum. So is it ever allowed to model it as a set of "
                   "separate springs?",
                   "The thesis says yes, and gives a very good reason."])
        self.section("Section 1", "The Winkler hypothesis", "Definitions 2.1 and 2.2 · guide pages 25 to 26")
        self.objectives([
            "State Definition 2.1, the Winkler model.",
            "Explain why a calibrated Winkler model can still be accurate.",
            "State Definition 2.2, six degrees of freedom.",
        ])
        self.definition("Winkler model (thesis Definition 2.1)",
                        "A model conforms to the Winkler hypothesis (Winkler 1867) if the reactions at any point "
                        "depend only on the displacements, including rotations, at that point.",
                        formula=r"\vec p(z) = \vec p\big(\vec s(z)\big)",
                        note="Guide p. 26. The formula is our shorthand: the reaction at depth z is a function of "
                             "the movement at depth z only.")
        self.tag("thesis")
        # springs vs jelly side by side
        base_l = Line([-6.0, -1.8, 0], [-1.0, -1.8, 0], color=MUTED)
        xs = np.linspace(-5.7, -1.3, 10)
        dip = ValueTracker(0.0)

        def bed():
            g = VGroup()
            for i, x in enumerate(xs):
                d = dip.get_value() if i == 5 else 0.0
                g.add(spring([x, -1.8, 0], [x, 0.6 - d, 0], coils=4, width=0.08))
                g.add(Line([x - 0.2, 0.6 - d, 0], [x + 0.2, 0.6 - d, 0], color=INK, stroke_width=3))
            return g
        springs_g = always_redraw(bed)
        jelly_x = np.linspace(1.2, 6.0, 60)

        def jelly():
            d = dip.get_value()
            pts = [[x, 0.6 - d * np.exp(-((x - 3.6) / 0.9) ** 2), 0] for x in jelly_x]
            top = VMobject(color=PURPLE, stroke_width=4).set_points_smoothly(pts)
            body = Polygon(*pts, [6.0, -1.8, 0], [1.2, -1.8, 0], stroke_width=0, fill_color=PURPLE, fill_opacity=0.3)
            return VGroup(body, top)
        jelly_g = always_redraw(jelly)
        l1 = T("Winkler: a bed of springs", size=22, color=GOLD).move_to([-3.5, 1.5, 0])
        l2 = T("Real soil: a block of jelly", size=22, color=PURPLE).move_to([3.6, 1.5, 0])
        self.play(Create(base_l), FadeIn(springs_g), FadeIn(jelly_g), FadeIn(l1), FadeIn(l2))
        self.say("Mechanically, this is like replacing the soil volume with independent springs. Push one spring "
                 "down, and only that spring moves.", dip.animate.set_value(0.8), run_time=2.5)
        self.say("Push real soil, and the surface dips around your finger too, because the soil is a continuum. "
                 "Pushing at one depth also strains the soil at neighbouring depths.")
        self.play(dip.animate.set_value(0.0), run_time=1.0)
        self.say("The thesis is honest about this. The Winkler model obviously misrepresents the soil, and it "
                 "may not be universally useful. Yet it underlies many everyday design methods for shallow and "
                 "deep foundations, and its simplicity and efficiency make it an excellent basis for modelling.")
        self.clear_stage()

        self.why("If the springs ignore the interaction between depths, how can oxCaisson still match 3D finite "
                 "elements so closely?",
                 ["oxCaisson does **not** derive its springs from first principles.",
                  "Later chapters **calibrate** the springs against 3DFE results for the same caisson and soil.",
                  "Calibration **folds the average effect** of the missing interaction into the spring values.",
                  "So a simplified mechanical picture can still **reproduce the 3DFE answer** closely "
                  "(guide p. 26, background)."])
        self.definition("Six degrees of freedom, 6DoF (thesis Definition 2.2)",
                        "Freedom of movement in three-dimensional space, made up of six displacement components: "
                        "translations along, and rotations about, three perpendicular axes.",
                        note="Guide p. 26.")
        # 6 dof animation on a box
        self.tag("illustration")
        cube = Square(1.6, color=STEEL, fill_color=STEEL, fill_opacity=0.25).move_to([0, 0.4, 0])
        tri = axes_triad(origin=[-4.5, 0.0, 0], length=1.1)
        self.play(FadeIn(cube), FadeIn(tri))
        names = VGroup(*[T(s, size=24, color=c) for s, c in
                         [("1  slide along x", RED), ("2  slide along y", GREEN), ("3  slide along z", ACCENT),
                          ("4  rotate about x", RED), ("5  rotate about y", GREEN), ("6  rotate about z (twist)", ACCENT)]])
        names.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([4.2, 0.4, 0])
        self.say("Any rigid body in space can do exactly six independent things.", FadeIn(names[0]),
                 cube.animate.shift(RIGHT * 0.6), run_time=1.2)
        self.play(cube.animate.shift(LEFT * 0.6), FadeIn(names[1]), run_time=0.6)
        self.play(cube.animate.shift(UR * 0.3), run_time=0.5)
        self.play(cube.animate.shift(DL * 0.3), FadeIn(names[2]), run_time=0.5)
        self.play(cube.animate.shift(DOWN * 0.5), run_time=0.5)
        self.play(cube.animate.shift(UP * 0.5), run_time=0.5)
        self.say("Three translations, and three rotations. For a caisson, the sixth one, rotation about the "
                 "vertical axis, is a twist, or torsion.",
                 FadeIn(names[3]), FadeIn(names[4]), FadeIn(names[5]),
                 Rotate(cube, angle=PI / 6), run_time=1.5)
        self.play(Rotate(cube, angle=-PI / 6), run_time=0.6)
        self.check("A caisson is loaded by a horizontal force only. How many of the six displacements could be "
                   "non-zero?",
                   options=["Only one: the sliding", "Two: sliding and tilting", "All six, always", "None"],
                   correct=1,
                   explanation=["A horizontal push at the top slides the caisson, but because the soil resists "
                                "lower down, it also tilts it. We'll prove this coupling later, in Scene 9.",
                                "For a symmetric caisson there's no reason for it to settle, twist or move "
                                "sideways in the other direction, so the other four stay zero."])
        self.recap(["Definition 2.1: reactions at a point depend only on displacements at that point (Winkler 1867).",
                    "It ignores soil continuity, but calibration against 3DFE folds that effect into the springs.",
                    "Definition 2.2: 6DoF = three translations + three rotations."],
                   next_up="Axes, signs, and the six loads that pair with the six movements.")


# =====================================================================================
class S02_AxesAndLoads(C2Base):
    SECTION = "2.2 Axes, displacements and work-conjugate loads"

    def construct(self):
        self.hook("Why does the thesis point the z axis DOWN into the ground?",
                  ["Quick question to keep you on your toes.",
                   "Most textbooks point z upwards. Why does the thesis point it down into the ground?",
                   "It's a small choice, but get it wrong and every sign you copy will flip."])
        self.section("Section 2", "Axes, displacements and loads", "thesis Fig. 2.1 · guide pages 26 to 27")
        self.objectives([
            "Locate the reference point RP and the global axes of thesis Fig. 2.1.",
            "Write the displacement vector S and the load vector P.",
            "Explain what work conjugate means, and check the units.",
        ])
        self.tag("thesis")
        sb = sea_and_seabed(show_sea=False, seabed=0.9, bottom=-3.2, width=7.0).shift(LEFT * 3.3)
        cs = caisson_section(D=3.0, L=2.8, t=0.08, lid=0.18, top_y=1.1).shift(LEFT * 3.3)
        rp = Dot([-3.3, 0.92, 0], color=GOLD, radius=0.09)
        rpl = T("RP", size=24, color=GOLD, weight=BOLD).next_to(rp, UL, buff=0.08)
        dim_D = DoubleArrow([-4.8, 1.55, 0], [-1.8, 1.55, 0], buff=0, color=MUTED, stroke_width=2, tip_length=0.15)
        lD = Tex_("D", size=30, color=MUTED).next_to(dim_D, UP, buff=0.05)
        dim_L = DoubleArrow([-1.2, 0.92, 0], [-1.2, -1.88, 0], buff=0, color=MUTED, stroke_width=2, tip_length=0.15)
        lL = Tex_("L", size=30, color=MUTED).next_to(dim_L, RIGHT, buff=0.08)
        self.play(FadeIn(sb), FadeIn(cs), run_time=1.0)
        self.say("Let's set up the geometry, exactly as in thesis Figure 2.1 a. The caisson has diameter D, skirt "
                 "length L, and skirt thickness d skirt.", GrowFromCenter(dim_D), FadeIn(lD), GrowFromCenter(dim_L), FadeIn(lL))
        self.say("Its reference point, RP, is the centre of the underside of the lid. The thesis calls it the lid "
                 "base. Every load and every displacement of the caisson is measured at RP.",
                 FadeIn(rp, scale=2), FadeIn(rpl))
        tri = axes_triad(origin=[1.2, 0.9, 0], length=1.2)
        self.say("Before anything moves, RP sits at the origin of the global x y z system. And here's the key "
                 "choice: z points down, into the ground. Rotations and moments follow the right-hand rule.",
                 FadeIn(tri))
        note = para("z down: settlement and depth come out **positive**", width_chars=28, size=22).next_to(tri, DOWN, buff=0.9)
        self.say("Why down? Because then depth below the lid is a positive z, and a settlement, which is what a "
                 "foundation does under load, is a positive displacement. Every formula with depth in it gets "
                 "simpler.", FadeIn(note))
        self.clear_stage()

        # ---------------- S and P
        self.header("2.2 The global displacements S and loads P")
        self.tag("thesis")
        S = Tex_(r"\vec S = [\,S_x,\ S_y,\ S_z,\ \Theta_x,\ \Theta_y,\ \Theta_z\,]^{\top}", size=46).move_to([0, 2.2, 0])
        P = Tex_(r"\vec P = [\,H_x,\ H_y,\ V,\ M_x,\ M_y,\ Q\,]^{\top}", size=46, color=GOLD).move_to([0, 1.1, 0])
        self.say("The caisson's global displacements, its kinematics, are the six-vector S: three translations of "
                 "RP, S x, S y and S z, in metres, and three rotations, capital theta x, y and z, in radians.", Write(S))
        bl = bullets(["S_z is positive downwards, so it is **settlement**", "Θ_z is **twist** about the vertical axis",
                      "H_x, H_y horizontal forces (kN); V vertical, positive down (kN)",
                      "M_x, M_y overturning moments (kNm); Q torque (kNm)"], width_chars=60, size=24).move_to([0, -0.9, 0])
        self.say("The loads that do work on them form the six-vector P: two horizontal forces H x and H y, the "
                 "vertical force V, positive downwards, two overturning moments M x and M y, and the torque Q.",
                 Write(P), FadeIn(bl), run_time=2.5)
        self.say("S z positive downwards means S z is settlement. And capital theta z is the twist about the "
                 "vertical axis. Source: guide page 26.")
        self.clear_stage()

        # ---------------- work conjugacy
        self.header("2.2 Work conjugate: each load pairs with one movement")
        self.tag("thesis")
        pairs = VGroup()
        for a, b in [("H_x", "S_x"), ("H_y", "S_y"), ("V", "S_z"), ("M_x", r"\Theta_x"), ("M_y", r"\Theta_y"), ("Q", r"\Theta_z")]:
            l = Tex_(a, size=40, color=GOLD)
            r = Tex_(b, size=40, color=ACCENT)
            ln = Line(LEFT * 0.45, RIGHT * 0.45, color=MUTED)
            pairs.add(VGroup(l, ln, r).arrange(RIGHT, buff=0.15))
        pairs.arrange(RIGHT, buff=0.55).move_to([0, 2.1, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in pairs], lag_ratio=0.15), run_time=1.5)
        work = Tex_(r"\vec P\cdot\delta\vec S = H_x\,\delta S_x + H_y\,\delta S_y + V\,\delta S_z"
                    r" + M_x\,\delta\Theta_x + M_y\,\delta\Theta_y + Q\,\delta\Theta_z", size=36).move_to([0, 0.7, 0])
        self.say("Work conjugate means that each load pairs with exactly one displacement: H x with S x, M y with "
                 "theta y, and so on. Then the work done in a small movement is the dot product of P with delta S.",
                 Write(work), run_time=2.5)
        units = VGroup(Tex_(r"\text{force: }\ \mathrm{kN}\times\mathrm{m} = \mathrm{kJ}", size=34),
                       Tex_(r"\text{moment: }\ \mathrm{kNm}\times\mathrm{rad} = \mathrm{kJ}\quad(\mathrm{rad\ is\ dimensionless})",
                            size=34)).arrange(DOWN, buff=0.25).move_to([0, -0.8, 0])
        self.say("Every product has units of work. Kilonewtons times metres for the forces. Kilonewton metres "
                 "times radians for the moments, and a radian is dimensionless. So it all adds up to kilojoules.",
                 FadeIn(units))
        self.say("This pairing is what later lets virtual work hand us one equilibrium equation per load "
                 "component. Keep it in mind. It's the hinge of the whole chapter.")
        self.clear_stage()

        self.box_scene()
        self.check("With z pointing down, is a positive vertical load V pushing the caisson into the ground or "
                   "pulling it out?", options=["Into the ground", "Out of the ground"], correct=0,
                   explanation=["V is positive downwards, the same way as z. So a positive V pushes the caisson "
                                "in, and the matching positive S z is settlement."])
        self.recap(["RP = centre of the lid base; global x-y-z with z pointing down; right-hand rule (thesis Fig. 2.1).",
                    "S = [Sx, Sy, Sz, Θx, Θy, Θz]ᵀ and P = [Hx, Hy, V, Mx, My, Q]ᵀ.",
                    "Work conjugate: P·δS = Hx δSx + … + Q δΘz, every term in kJ."],
                   next_up="Cutting the caisson into slices, and a sign convention that looks backwards but isn't.")

    def box_scene(self):
        self.header("2.2 Watch out: z points down")
        self.tag("derivation")
        b = self.box("caution", "With x and y horizontal and z downwards, the right-hand rule makes a **positive "
                     "torque Q** and a **positive twist Θz** look **clockwise when viewed from above**. A positive V "
                     "pushes the caisson into the ground and a positive Sz is settlement. Many textbooks put z "
                     "upwards, so signs copied from elsewhere can flip. (Guide p. 27, worked there.)", width_chars=64)
        b.move_to(UP * 0.6)
        self.play(FadeIn(b, shift=UP * 0.2))
        self.say("Here's a trap worth a warning box. Curl the fingers of your right hand around the z axis with "
                 "your thumb pointing down into the ground. Looking from above, your fingers curl clockwise. So a "
                 "positive torque and a positive twist look clockwise from above.")
        self.say("If you copy a formula from a textbook with z upwards, the signs of the vertical and twisting "
                 "terms can flip. Always check the axes first.")
        self.clear_stage()


# =====================================================================================
class S03_SlicesAndReactions(C2Base):
    SECTION = "2.2 Slices, soil reactions and their sign convention"

    def construct(self):
        self.hook("Why would anyone count the soil's push as positive in the OPPOSITE direction to the axes?",
                  ["This one looks like a mistake at first.",
                   "The thesis counts the soil reactions as positive in the opposite direction to the axes. Why on "
                   "earth would anyone do that?",
                   "It's actually a very clever trick. Let's find out."])
        self.section("Section 3", "Slices and soil reactions", "Definitions 2.3 and 2.4 · thesis Fig. 2.2 · guide page 27")
        self.objectives([
            "State Definitions 2.3 and 2.4: cross sections and soil reactions.",
            "Write the local kinematics s and the local loads p of one slice.",
            "Explain why the reactions are counted positive against the axes.",
        ])
        self.definition("Skirt and base cross sections (thesis Definition 2.3)",
                        "The skirt cross sections are the horizontal cross sections along the skirt length. The base "
                        "cross section is the horizontal cross section at the base of the caisson, at skirt-tip "
                        "level, including the soil plug.", note="Guide p. 27; thesis Fig. 2.1a.")
        self.definition("Soil reactions (thesis Definition 2.4)",
                        "The resultant forces or moments that the soil applies to each cross section of the "
                        "caisson. Skirt reactions integrate the tractions around the external perimeter, so they "
                        "are per unit length. Base reactions integrate over the whole base area, plug included.",
                        note="Units: skirt kN/m and kNm/m; base kN and kNm. Guide p. 27.")
        # ---------------- slices picture
        self.tag("thesis")
        cz = caisson_3d(center=[-3.4, 2.2, 0], D=2.6, L=4.2)
        self.play(FadeIn(cz), run_time=1.0)
        cuts = VGroup()
        for y in np.linspace(1.6, -1.6, 6):
            cuts.add(Ellipse(width=2.6, height=0.36, color=ACCENT, stroke_width=2).move_to([-3.4, y, 0]))
        base = Ellipse(width=2.6, height=0.36, color=ORANGE, stroke_width=3, fill_color=ORANGE, fill_opacity=0.3).move_to([-3.4, -2.0, 0])
        self.say("Cut the caisson into thin horizontal slices along the skirt. These are the skirt cross sections. "
                 "The soil acting on them gives the skirt soil reactions.", LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.15))
        self.say("At the very bottom, at skirt-tip level, is the base cross section. It's a full disc, soil plug "
                 "included, and the soil acting on it gives the base soil reactions.", FadeIn(base))
        assume = para("Each cross section is **rigid in its own plane**: no warping, no ovalising. "
                      "(Warping was not investigated in the thesis.)", width_chars=36, size=24).move_to([3.3, 1.4, 0])
        self.say("One assumption: each cross section is rigid in its own plane. It can't warp or go oval. The "
                 "thesis notes that the possible influence of warping was not investigated.", FadeIn(assume))
        self.clear_stage()

        # ---------------- local s and p
        self.header("2.2 One slice: its movements s and its reactions p")
        self.tag("thesis")
        s = Tex_(r"\vec s = [\,s_x,\ s_y,\ s_z,\ \theta_x,\ \theta_y,\ \theta_z\,]^{\top}", size=44, color=ACCENT).move_to([0, 2.2, 0])
        p = Tex_(r"\vec p = [\,h_x,\ h_y,\ v,\ m_x,\ m_y,\ q\,]^{\top}", size=44, color=GOLD).move_to([0, 1.2, 0])
        self.say("Each slice has its own local kinematics, measured at its centre, called RC, thesis Figure 2.2. "
                 "Lower-case s x, s y, s z are its translations, and lower-case theta x, y, z its rotations.", Write(s))
        self.say("And the soil reactions on the slice are lower-case p: two horizontal forces h x and h y, a "
                 "vertical force v, two rocking moments m x and m y, and a twisting moment q.", Write(p))
        sup = VGroup(Tex_(r"\vec p^{\,\mathrm{skirt}}:\ \text{per unit skirt length (kN/m, kNm/m)}", size=32),
                     Tex_(r"\vec p^{\,\mathrm{base}}:\ \text{concentrated on the base (kN, kNm)}", size=32, color=ORANGE)
                     ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, -0.3, 0])
        self.say("Superscripts tell the two kinds apart. p skirt holds distributed forces and moments per metre of "
                 "skirt. p base holds concentrated forces and moments on the base.", FadeIn(sup))
        self.clear_stage()

        # ---------------- sign convention animation
        self.header("2.2 The reversed sign convention")
        self.tag("thesis")
        ground = Line([-6, -0.4, 0], [6, -0.4, 0], color=MUTED)
        blk = Square(1.0, color=STEEL, fill_color=STEEL, fill_opacity=0.5).move_to([-2.0, 0.1, 0])
        sp = always_redraw(lambda: spring(blk.get_left(), [-4.8, 0.1, 0], coils=5, width=0.12))
        wall = Line([-4.8, -0.4, 0], [-4.8, 0.7, 0], color=MUTED, stroke_width=5)
        xax = Arrow([2.5, 2.2, 0], [4.0, 2.2, 0], buff=0, color=RED)
        xl = Tex_("+x", size=30, color=RED).next_to(xax, RIGHT)
        self.play(Create(ground), FadeIn(blk), FadeIn(sp), Create(wall), GrowArrow(xax), FadeIn(xl))
        self.play(blk.animate.shift(RIGHT * 1.2), run_time=1.0)
        darr = Arrow(blk.get_top() + UP * 0.25 + LEFT * 0.4, blk.get_top() + UP * 0.25 + RIGHT * 0.9, buff=0, color=ACCENT)
        dl = Tex_(r"s_x>0", size=30, color=ACCENT).next_to(darr, UP, buff=0.05)
        farr = Arrow(blk.get_left() + RIGHT * 0.45, blk.get_left() + LEFT * 0.9, buff=0, color=GOLD).shift(DOWN * 0.15)
        fl = Tex_(r"\text{soil pushes back }(-x)", size=28, color=GOLD).next_to(farr, DOWN, buff=0.1)
        self.say("The slice moves in plus x. Soil resists movement, so the spring pushes back, in minus x.",
                 GrowArrow(darr), FadeIn(dl), GrowArrow(farr), FadeIn(fl))
        bad = Tex_(r"\text{same signs as the axes:}\quad h_x = -k\,s_x", size=36, color=RED).move_to([1.5, -1.5, 0])
        good = Tex_(r"\text{reversed convention:}\quad h_x = +k\,s_x,\qquad \vec p = \mathbf{k}\,\vec s", size=36, color=GREEN).move_to([1.5, -2.4, 0])
        self.say("If reactions used the same signs as displacements, every spring law would read: reaction equals "
                 "minus stiffness times displacement.", FadeIn(bad))
        self.say("Reverse the convention for p, and the minus sign vanishes. A spring becomes simply p equals k "
                 "times s, with a positive stiffness. And the stiffness matrices of the whole caisson come out "
                 "positive too.", FadeIn(good))
        self.clear_stage()
        self.why("Why is the reversed convention worth the confusion it causes at first?",
                 ["Soil **resists** movement, so its push acts **against** the displacement.",
                  "Counting reactions positive against the axes makes **a positive displacement give a positive "
                  "reaction**.",
                  "Spring laws read **p = k s** with positive k, with no minus signs anywhere.",
                  "Positive reactions then act **against positive loads**, which is how the soil holds the caisson, "
                  "and equilibrium (Eq. 2.13) equates them **without minus signs** (guide p. 27)."])
        self.check("A slice settles by s_z = +2 mm into stiff soil. With the thesis's convention, is the vertical "
                   "skirt reaction v positive or negative?", options=["Positive", "Negative", "Zero"], correct=0,
                   explanation=["Positive. A positive displacement gives a positive reaction. Physically, the "
                                "friction acts upwards on the caisson, against the settlement, and that is exactly "
                                "what a positive v means in this convention."])
        self.recap(["Def 2.3: skirt cross sections along the skirt; base cross section at tip level, plug included.",
                    "Def 2.4: reactions integrate soil tractions; skirt per metre, base concentrated.",
                    "Each slice: s = [sx, sy, sz, θx, θy, θz]ᵀ and p = [hx, hy, v, mx, my, q]ᵀ at its centre RC.",
                    "Reactions are positive against the axes, so a spring reads p = k s."],
                   next_up="How a ring of tractions around a slice adds up to just six numbers: Eqs 2.1 and 2.2.")


# =====================================================================================
class S04_TractionsToReactions(C2Base):
    SECTION = "2.2 Eqs 2.1–2.2: from tractions to reactions"

    def construct(self):
        self.hook("Upward friction on one side, downward friction on the other. Does it add up to nothing?",
                  ["Here's a nice one.",
                   "When a caisson tilts, the friction pushes up on one side of the skirt and down on the other. "
                   "Do they just cancel out?",
                   "As forces, yes. But as a moment, they add up beautifully. Let's see why."])
        self.section("Section 4", "From tractions to reactions", "thesis Eqs 2.1 and 2.2 · guide pages 28 to 29")
        self.objectives([
            "Write the six skirt reactions as integrals of the soil traction (Eq. 2.1).",
            "Derive the three moment formulas from one cross product.",
            "Compute the reactions for a simple friction and pressure pattern.",
        ])
        self.definition("Soil traction",
                        "The force per unit area that the soil applies to the caisson, in kPa. It follows the same "
                        "positive directions as the reactions.", formula=r"\vec t = [\,t_x,\ t_y,\ t_z\,]^{\top}",
                        note="On the skirt, tx and ty are the normal pressure and shear on the wall, and tz is the "
                             "vertical shear, the skirt friction. Guide p. 28.")
        # ---------------- ring picture
        self.tag("thesis")
        ring = Circle(radius=1.7, color=STEEL, stroke_width=5).move_to([-3.6, 0.2, 0])
        rc = Dot(ring.get_center(), color=GOLD)
        rcl = T("RC", size=22, color=GOLD).next_to(rc, DL, buff=0.05)
        self.play(Create(ring), FadeIn(rc), FadeIn(rcl))
        arrows = VGroup()
        for a in np.linspace(0, TAU, 16, endpoint=False):
            pnt = ring.get_center() + 1.7 * np.array([np.cos(a), np.sin(a), 0])
            arrows.add(Arrow(pnt + 0.55 * np.array([np.cos(a), np.sin(a), 0]), pnt, buff=0, color=ACCENT,
                             stroke_width=3, max_tip_length_to_length_ratio=0.3))
        self.say("Picture one slice, seen from above. All around its outer perimeter the soil presses on it with "
                 "a traction t. We want to pack this whole ring of pushes into six numbers.",
                 LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.05), run_time=2.0)
        eqs = VGroup(
            Tex_(r"h^{\mathrm{skirt}}_x=\oint t_x\,dl,\quad h^{\mathrm{skirt}}_y=\oint t_y\,dl,\quad v^{\mathrm{skirt}}=\oint t_z\,dl", size=32),
            Tex_(r"m^{\mathrm{skirt}}_x=\oint y\,t_z\,dl,\quad m^{\mathrm{skirt}}_y=\oint -x\,t_z\,dl", size=32),
            Tex_(r"q^{\mathrm{skirt}}=\oint (x\,t_y - y\,t_x)\,dl", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([2.6, 0.9, 0])
        num = eq_label("2.1").next_to(eqs, DOWN, buff=0.2).align_to(eqs, RIGHT)
        self.say("Summing the traction around the external perimeter gives the skirt reactions per unit length. "
                 "This is thesis Equation 2.1.", Write(eqs), FadeIn(num), run_time=3.0)
        expl = bullets(["dl: a small piece of the perimeter (m)", "x, y: position of that piece relative to RC",
                        "kPa × m = kN/m;  kPa × m × m = kNm/m"], width_chars=40, size=22).next_to(eqs, DOWN, buff=0.55).align_to(eqs, LEFT)
        self.say("Here dl is a small piece of the perimeter, and x and y are the coordinates of that piece "
                 "relative to the slice centre. Horizontal pushes add up to h x and h y. Vertical skirt friction "
                 "adds up to v.", FadeIn(expl))
        self.say("Vertical friction times its lever arm, y or minus x, gives the rocking moments. Sideways pushes "
                 "times their lever arms give the twisting moment q. Units: kPa times metres gives kilonewtons "
                 "per metre.")
        self.clear_stage()

        # ---------------- cross product derivation
        self.board("Where the three moment formulas come from", [
            (r"\vec M = \vec r \times \vec t,\qquad \vec r = [\,x,\ y,\ 0\,]^{\top}",
             "The moment of a force about RC is the lever arm crossed with the force. The lever arm from RC to a "
             "perimeter point has no z part, because the slice is horizontal and RC lies in its plane."),
            (r"\begin{pmatrix} x\\ y\\ 0\end{pmatrix}\times\begin{pmatrix} t_x\\ t_y\\ t_z\end{pmatrix}"
             r"=\begin{pmatrix} y\,t_z - 0\cdot t_y\\ 0\cdot t_x - x\,t_z\\ x\,t_y - y\,t_x\end{pmatrix}",
             "Write the cross product out, row by row, with the usual rule: second times third minus third times "
             "second, and so on."),
            (r"\Rightarrow\ m_x \leftarrow y\,t_z,\quad m_y \leftarrow -x\,t_z,\quad q \leftarrow x\,t_y - y\,t_x",
             "And there they are. The three rows are exactly the integrands of m x, m y and q in Equation 2.1. The "
             "odd-looking minus sign in m y is simply the middle row of a cross product."),
        ], intro="Where does that strange minus sign in m y come from? One cross product explains all three moments.",
           kind="derivation")
        self.say("And because forces and moments are both reversed in the reaction convention, the same formula "
                 "holds there. Source: guide page 28, worked there.")

        # ---------------- base reactions
        self.header("2.2 Eq 2.2: the base reactions")
        self.tag("thesis")
        eqb = VGroup(
            Tex_(r"h^{\mathrm{base}}_x=\!\int_A t_x\,dA,\quad h^{\mathrm{base}}_y=\!\int_A t_y\,dA,\quad v^{\mathrm{base}}=\!\int_A t_z\,dA", size=34),
            Tex_(r"m^{\mathrm{base}}_x=\!\int_A y\,t_z\,dA,\quad m^{\mathrm{base}}_y=\!\int_A -x\,t_z\,dA,\quad"
                 r" q^{\mathrm{base}}=\!\int_A (x\,t_y - y\,t_x)\,dA", size=34),
        ).arrange(DOWN, buff=0.3).move_to([0, 1.6, 0])
        self.say("The same sums over the base area, plug included, give the base reactions as concentrated loads. "
                 "This is Equation 2.2. Now dA is a small piece of area, so the results are in kilonewtons and "
                 "kilonewton metres.", Write(eqb), FadeIn(eq_label("2.2").next_to(eqb, RIGHT, buff=0.3)), run_time=3)
        b = self.box("idea", "On the base, **tz is the bearing pressure** and tx, ty are shear stresses on the "
                     "horizontal plane at skirt-tip level. The skirt reactions use only the **external** perimeter, "
                     "and the base reactions act on the **full disc**, plug included. So the caisson and its soil "
                     "plug are treated **together**: the plug is part of the caisson. (Guide pp. 28–29.)", width_chars=70, size=24)
        b.move_to([0, -1.2, 0])
        self.say("Notice which surfaces are used. Only the outer skirt wall, and the full disc at the tip. The "
                 "tractions between the inner skirt wall and the plug never appear. So the caisson and its plug "
                 "are treated together, as one body. Chapter 3 states this explicitly when it extracts the "
                 "reactions from 3D finite elements.", FadeIn(b))
        self.clear_stage()

        # ---------------- worked example (guide p. 29)
        self.board("Worked example: tilting friction on a slice (guide p. 29)", [
            (r"x=R\cos\phi,\ \ y=R\sin\phi,\ \ dl = R\,d\phi", "Write a perimeter point with the angle phi."),
            (r"v^{\mathrm{skirt}}=\oint -\tau\cos\phi\,R\,d\phi = 0",
             "Integrate the friction around the ring. Cosine averages to zero, so the vertical force cancels."),
            (r"m^{\mathrm{skirt}}_y=\oint (-R\cos\phi)(-\tau\cos\phi)\,R\,d\phi=\tau R^2\!\oint\cos^2\!\phi\,d\phi=\pi R^2\tau",
             "But the moment doesn't cancel. Minus x times the friction is R squared tau cos squared phi, and cos "
             "squared averages to a half, so the integral is pi R squared tau."),
            (r"m^{\mathrm{skirt}}_y=\pi(4)^2(10)\approx 503\ \mathrm{kNm\ per\ m\ of\ skirt}",
             "With R equals 4 and tau equals 10 kPa: about 503 kilonewton metres per metre of skirt."),
        ], given=[r"R=4\ \mathrm{m},\quad t_z=-\tau\cos\phi,\quad \tau=10\ \mathrm{kPa}"],
           find=r"v^{\mathrm{skirt}},\ m^{\mathrm{skirt}}_x,\ m^{\mathrm{skirt}}_y",
           intro="Let's do the guide's worked example. A rotation about y lifts the plus x side and pushes down the "
                 "minus x side, so the friction is minus tau cos phi.", kind="illustration")
        self.say("The upward and downward frictions cancel as forces, but add up as a moment. And the moment is "
                 "positive for a positive rotation, just as the sign convention promised. That's the answer to "
                 "our opening puzzle.")
        self.board("Worked example: a tilted bearing pressure on the base (guide p. 29)", [
            (r"v^{\mathrm{base}}=\int_A t_0\,dA - a\!\int_A x\,dA = t_0\,\pi R^2 - 0",
             "The constant part integrates to t zero times the area. The x part integrates to zero, because the disc "
             "is symmetric about its centre."),
            (r"v^{\mathrm{base}} = 100\,\pi\,(4)^2 \approx 5027\ \mathrm{kN}", "That's about 5027 kilonewtons."),
            (r"m^{\mathrm{base}}_y=\int_A -x\,(t_0 - a x)\,dA = a\!\int_A x^2\,dA = a\,\frac{\pi R^4}{4}",
             "For the moment, the constant part drops out by symmetry, and what's left is a times the integral of x "
             "squared: the second moment of area of the disc, pi R to the four over four."),
            (r"m^{\mathrm{base}}_y = 5\times\frac{\pi (4)^4}{4}\approx 1005\ \mathrm{kNm}",
             "Five times pi times 256 over four: about 1005 kilonewton metres."),
        ], given=[r"t_z = t_0 - a\,x,\quad t_0=100\ \mathrm{kPa},\quad a = 5\ \mathrm{kPa/m},\quad R = 4\ \mathrm{m}"],
           intro="Now the base. Suppose the bearing pressure is a bit higher on one side: t z equals t zero minus a x.",
           kind="illustration")
        self.say("So the moment is the pressure gradient times the second moment of area of the disc. Hold on to "
                 "that idea. It's the same mathematics as bending stress in a beam.")
        self.why("Do Equations 2.1 and 2.2 tell us how large the reactions are?",
                 ["**No.** They are **definitions**, not models (guide p. 29).",
                  "They say how to **add up** tractions into six numbers, whatever the tractions are.",
                  "**How large** the tractions are, for a given movement, is the job of the **spring laws** in "
                  "later chapters (Chapters 3, 6 and 9)."])
        self.check("Uniform friction τ acts upward all the way round a slice of radius R. Which reaction is non-zero?",
                   options=["v only", "m_y only", "v and m_y", "none"], correct=0,
                   explanation=["A uniform tz integrates to v = 2πRτ. Its moments cancel by symmetry, because every "
                                "piece at +x has a matching piece at −x with the same friction."])
        self.recap(["Eq 2.1: skirt reactions = tractions summed around the outer perimeter (kN/m, kNm/m).",
                    "The moment integrands are the rows of r × t; the minus in my is the middle row.",
                    "Eq 2.2: base reactions = tractions summed over the base disc, plug included (kN, kNm).",
                    "Tilting friction cancels as a force but gives my = πR²τ; a pressure gradient gives my = aπR⁴/4."],
                   next_up="If RP moves, how does every slice move? Enter the matrix J.")


# =====================================================================================
class S05_RigidKinematics(C2Base):
    SECTION = "2.2.1 Eq 2.3: how the slices of a rigid caisson move"

    def construct(self):
        self.hook("Tilt a rigid caisson slightly. Which slice moves sideways the most?",
                  ["Picture this.",
                   "You tilt a perfectly rigid caisson by a tiny angle. Which slice slides sideways the most: the "
                   "top, the middle, or the bottom?",
                   "One six-by-six matrix answers this, and every other question about rigid movement."])
        self.section("Section 5", "Rigid-body kinematics: the matrix J", "thesis Eq. 2.3 · Section 2.2.1 · guide pages 29 to 30")
        self.objectives([
            "Write Eq. 2.3, s = J S, and read each row of J.",
            "Derive the entries +z and −z from a cross product.",
            "Use J to find how each slice moves, and where the caisson pivots.",
        ])
        self.tag("thesis")
        J = matrix_tex([["1", "0", "0", "0", "z", "0"], ["0", "1", "0", "-z", "0", "0"], ["0", "0", "1", "0", "0", "0"],
                        ["0", "0", "0", "1", "0", "0"], ["0", "0", "0", "0", "1", "0"], ["0", "0", "0", "0", "0", "1"]],
                       size=32, h_buff=0.65, v_buff=0.5)
        lhs = Tex_(r"\vec s = \mathbf{J}\,\vec S,\qquad \mathbf{J}=", size=40)
        grp = VGroup(lhs, J).arrange(RIGHT, buff=0.2).move_to([-1.0, 0.4, 0])
        num = eq_label("2.3").next_to(grp, RIGHT, buff=0.4)
        self.say("For a fully rigid caisson, thesis Section 2.2.1, the movement of every slice follows from the "
                 "movement of RP through one six by six matrix, J. This is Equation 2.3.", Write(grp), FadeIn(num), run_time=3)
        ent = J.get_entries()
        hl = VGroup(SurroundingRectangle(ent[4], color=GOLD), SurroundingRectangle(ent[9], color=GOLD))
        self.say("z is the depth of the slice below RP, from zero at the lid to L at the base. J is the identity, "
                 "except for two entries: plus z and minus z. They turn a rotation in radians into a translation "
                 "in metres.", Create(hl))
        rows = VGroup(Tex_(r"s_x = S_x + z\,\Theta_y", size=34, color=GOLD), Tex_(r"s_y = S_y - z\,\Theta_x", size=34, color=GOLD),
                      Tex_(r"s_z = S_z,\quad \vec\theta = \vec\Theta", size=34)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        rows.to_edge(RIGHT, buff=0.5).shift(DOWN * 2.0)
        self.say("Reading the rows: s x equals S x plus z theta y, and s y equals S y minus z theta x. So when the "
                 "caisson tilts, deeper slices slide further sideways. The vertical movement and all three "
                 "rotations are the same at every depth.", FadeIn(rows))
        self.clear_stage()

        self.board("Where the entries of J come from", [
            (r"\Delta\vec r = \Delta\vec{OP} + \vec\omega\times\vec d,\qquad \vec\omega=[\Theta_x,\Theta_y,\Theta_z]^{\top}",
             "A rigid body moves as a translation of one point plus a rotation about it. A point at position d "
             "relative to RP moves by the translation of RP, plus omega cross d."),
            (r"\vec d = [\,0,\ 0,\ z\,]^{\top}\quad\text{(RC lies on the axis)}",
             "The slice centre lies on the caisson axis, at depth z. So d is zero, zero, z."),
            (r"\vec\omega\times\vec d=\begin{pmatrix}\Theta_y z-\Theta_z\cdot 0\\ \Theta_z\cdot0-\Theta_x z\\ \Theta_x\cdot0-\Theta_y\cdot0\end{pmatrix}"
             r"=\begin{pmatrix} z\,\Theta_y\\ -z\,\Theta_x\\ 0\end{pmatrix}",
             "Write out the cross product. The first row is z theta y, the second is minus z theta x, and the third "
             "is zero."),
            (r"s_x = S_x + z\Theta_y,\quad s_y = S_y - z\Theta_x,\quad s_z = S_z,\quad \vec\theta=\vec\Theta",
             "So s x is S x plus z theta y, s y is S y minus z theta x, and s z is S z. A rigid body has a single "
             "rotation, so every slice rotates by capital theta."),
        ], intro="Let's derive J ourselves. It takes four lines.", kind="derivation")
        b = self.box("reason", "The matrix is the identity (each slice inherits all of RP's motion) plus exactly two "
                     "extra entries: **+z in row 1, column 5** (Θy feeds sx) and **−z in row 2, column 4** (Θx feeds "
                     "sy). Twist does not move the centre of a slice, and tilting does not move it vertically. "
                     "(Guide p. 30.)", width_chars=66)
        b.move_to(UP * 0.4)
        self.play(FadeIn(b))
        self.say("Writing these six relations as a matrix gives the identity plus exactly those two extra entries. "
                 "Twist doesn't move the centre of a slice, and tilting doesn't move it up or down. So the rest of "
                 "the matrix stays empty.")
        self.clear_stage()

        # ---------------- tilt animation: sign check
        self.header("2.2.1 Sign check: tilting about y")
        self.tag("derivation")
        top = np.array([0.0, 2.6, 0])
        Lv = 4.6
        th = ValueTracker(0.0)
        S0 = 0.0

        def rod():
            t = th.get_value()
            g = VGroup()
            ax = Line(top, top + Lv * np.array([np.sin(t), -np.cos(t), 0]), color=GOLD, stroke_width=4)
            g.add(ax)
            for k in range(7):
                z = Lv * (k + 0.5) / 7
                c = top + z * np.array([np.sin(t), -np.cos(t), 0])
                d = np.array([np.cos(t), np.sin(t), 0]) * 0.8
                g.add(Line(c - d, c + d, color=STEEL, stroke_width=5))
            return g
        r = always_redraw(rod)
        ghost = VGroup(Line(top, top + DOWN * Lv, color=MUTED, stroke_width=2))
        xax = Arrow([3.0, 2.6, 0], [4.4, 2.6, 0], buff=0, color=RED)
        zax = Arrow([3.0, 2.6, 0], [3.0, 1.2, 0], buff=0, color=ACCENT)
        lx = Tex_("x", size=30, color=RED).next_to(xax, RIGHT)
        lz = Tex_("z", size=30, color=ACCENT).next_to(zax, DOWN)
        self.add(ghost, r)
        self.play(GrowArrow(xax), GrowArrow(zax), FadeIn(lx), FadeIn(lz))
        self.say("Let's check the sign. With z pointing down, a positive rotation about y swings the bottom of the "
                 "caisson towards plus x.", th.animate.set_value(0.22), run_time=2.5)
        tb = Tex_(r"s_x(z) = S_x + z\,\Theta_y\ \ \Rightarrow\ \ \text{grows linearly with depth}", size=34, color=GOLD).move_to([0, -2.6, 0])
        self.say("So the deeper the slice, the further it slides: s x grows linearly with depth. That answers the "
                 "opening puzzle. The bottom slice moves the most.", FadeIn(tb))
        self.play(th.animate.set_value(0.0), run_time=1.2)
        self.clear_stage()

        b = self.box("caution", "“Translation + ω × d” is the **small-angle** (first-order) form of a rigid rotation "
                     "(background). At 0.01 rad the neglected terms are only about **Θ²/2 = 5 × 10⁻⁵** of the lever "
                     "arm, so it suits foundation rotations well. (Guide p. 30.)", width_chars=64)
        b.move_to(UP * 0.5)
        self.play(FadeIn(b))
        self.say("One caution. Translation plus omega cross d is the small-angle form of a rotation. For a real "
                 "rotation by angle theta, the exact lever-arm terms have cosines and sines. The error is about "
                 "theta squared over two. At a hundredth of a radian, that's five parts in a hundred thousand. "
                 "Perfectly fine for foundations.")
        self.clear_stage()

        self.board("Worked example: where does the caisson pivot? (guide p. 30)", [
            (r"s_x(0) = 4\ \mathrm{mm}", "At the lid, z is zero, so s x is just S x: 4 millimetres."),
            (r"s_x(4\,\mathrm{m}) = 4 + 4000\times0.001 = 8\ \mathrm{mm}",
             "At mid-depth, 4 metres down: 4 plus 4000 millimetres times 0.001. That's 8 millimetres."),
            (r"s_x(8\,\mathrm{m}) = 4 + 8000\times0.001 = 12\ \mathrm{mm}", "At the base: 12 millimetres."),
            (r"s_x = 0\ \Rightarrow\ z = -S_x/\Theta_y = -4\ \mathrm{m}",
             "Where would a slice not move sideways? Set s x to zero: z equals minus S x over theta y, minus 4 "
             "metres. That's 4 metres above the lid, outside the caisson."),
        ], given=[r"L = 8\ \mathrm{m},\quad \vec S = [\,4\ \mathrm{mm},\ 0,\ 2\ \mathrm{mm},\ 0,\ 0.001\ \mathrm{rad},\ 0\,]^{\top}"],
           find=r"s_x\ \text{at the lid, mid-depth and base; the pivot}", kind="illustration",
           intro="Let's put numbers in. L is 8 metres, and RP slides 4 millimetres, settles 2, and rotates a "
                 "thousandth of a radian about y.")
        self.say("Every slice also settles 2 millimetres and rotates 0.001 radians about y. Since the pivot is "
                 "above the lid, the whole skirt both translates and tilts.")
        self.why("Does Eq. 2.3 still hold for a flexible caisson?",
                 ["A flexible caisson (Section 2.2.2) has a **rigid lid** but a **deformable skirt**.",
                  "Its cross sections are still rigid **in their own plane**, but the skirt can **bend, shear, "
                  "stretch and twist**.",
                  "So the slices **no longer follow RP rigidly**, and Eq. 2.3 **no longer holds**.",
                  "That's why the chapter ends with a **finite element model** (Scenes 14–19)."])
        self.check("A rigid caisson twists by Θz = 0.002 rad and nothing else. How far does the CENTRE of a slice at "
                   "depth 5 m move sideways?", options=["0 mm", "10 mm", "5 mm", "2 mm"], correct=0,
                   explanation=["Zero. Twist rotates each slice about the caisson axis, and the slice centre lies on "
                                "that axis, so it doesn't move. Points on the skirt wall do move, as we'll see in "
                                "Eq. 2.4."])
        self.recap(["Eq 2.3: s = J S; J is the identity plus +z (row 1, col 5) and −z (row 2, col 4).",
                    "sx = Sx + zΘy and sy = Sy − zΘx; sz and all rotations are the same at every depth.",
                    "Derived from Δr = ΔOP + ω × d with d = [0, 0, z]ᵀ (small-angle form).",
                    "A flexible skirt breaks Eq 2.3, so a finite element model is needed."],
                   next_up="Virtual work: the principle that turns springs into one equilibrium equation.")
