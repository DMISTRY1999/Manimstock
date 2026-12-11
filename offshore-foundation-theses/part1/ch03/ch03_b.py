"""Part I, Chapter 3 (scenes 05-09): why a new model was needed (earlier back-calculated models), the 3DFE
model (Section 3.2, Table 3.1), its validation (Table 3.2), how the soil reactions are pulled out of 3DFE
(Section 3.2.5) and converted to local springs with J^-1 (Eq. 3.10), and what the 3DFE results show
(Section 3.3: thickness, local coupling, idealisation, trends).

Source: guide pp. 54-58 (thesis Sections 3.1-3.3, Eq. 3.10, Tables 3.1-3.2, Figs 3.1-3.7)."""
from ch03_common import *  # noqa: F401,F403


# =====================================================================================
class S05_WhyNewModel(C3Base):
    SECTION = "3.1 Why a new model was needed"

    def construct(self):
        self.hook("If a set of springs reproduces the right global stiffness, are they the right springs?",
                  ["Here's a trap that catches a lot of modellers.",
                   "Suppose a set of springs gives exactly the right stiffness for the whole caisson. Does that "
                   "mean the springs themselves are right?",
                   "Spoiler: not necessarily. And this one idea drives the whole method of this chapter."])
        self.section("Section 5", "Why a new model was needed", "thesis Section 3.1 · guide pages 54 to 55")
        self.objectives(["Name the two earlier caisson Winkler models and the PISA method.",
                         "List their three limitations.",
                         "Show why back-calculated springs are not unique."])
        self.header("3.1 What already existed")
        self.tag("thesis")
        rows = table([["Model", "Reactions", "How the springs were obtained"],
                      ["Gerolymos & Gazetas (2006c)", "2 distributed + 2 at the base",
                       "back-calculated from published global stiffness (Gazetas 1991)"],
                      ["Varun et al. (2009)", "2 distributed + 2 at the base",
                       "back-calculated from 3DFE global stiffness"],
                      ["PISA (Byrne et al. 2015, 2017)", "same four, for monopiles",
                       "**computed directly** from 3DFE local soil stresses"]],
                     [3.6, 3.2, 5.0], size=20)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Two Winkler models already existed for caissons in linear elastic soil under lateral and moment "
                 "load: Gerolymos and Gazetas, 2006, and Varun and colleagues, 2009.")
        self.say("They resemble the PISA design method for laterally loaded monopiles. Each has two distributed "
                 "reactions along the length, a lateral force and a rotational moment, and two concentrated "
                 "reactions at the base, a shear force and a moment.")
        self.say("The crucial difference is in the last column. PISA computes its reactions directly from the 3D "
                 "local soil stresses. Gerolymos and Gazetas back-calculated theirs from published global stiffness "
                 "solutions, and Varun and colleagues back-calculated theirs from 3D global stiffness results.",
                 Indicate(rows, color=GOLD))
        self.clear_stage()
        self.header("3.1 Three limitations (guide p. 54)")
        self.tag("thesis")
        lims = bullets(["**1. No skirts.** Calibrated for **solid** caissons, so the deformable soil plug inside "
                        "a suction caisson is missing.",
                        "**2. Incomplete.** Lateral and moment loads only, not all six degrees of freedom.",
                        "**3. Not true reactions.** “Equivalent” springs back-calculated to hit a target global "
                        "behaviour; they change a lot with the model's assumptions."],
                       width_chars=62, size=26)
        self.say("The guide lists three limitations.", FadeIn(lims[0]))
        self.say("One: they were calibrated for solid caissons without skirts, so the deformability of the soil "
                 "plug inside a suction caisson is missing.")
        self.say("Two: they're incomplete. They cover only lateral and moment loads, not all six degrees of "
                 "freedom.", FadeIn(lims[1]))
        self.say("Three, and this is the deep one: their reactions are not the true soil reactions. They're "
                 "equivalent springs, back-calculated to hit a target. For the same target, a model with lateral "
                 "springs only gives different numbers from one with lateral and rotational springs.", FadeIn(lims[2]))
        self.clear_stage()

        # ---------------- non-uniqueness: animated line
        self.header("3.1 Why back-calculation is not unique (worked here)")
        self.tag("derivation")
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=5.0, y_length=4.0,
                  axis_config=dict(color=MUTED, include_tip=False)).move_to([-3.0, -0.3, 0])
        xl = Tex_(r"k^{s}_h L", size=28, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.2)
        yl = Tex_(r"k^{b}_h", size=28, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        line = ax.plot(lambda t: 5 - t, x_range=[0, 5], color=GOLD, stroke_width=5)
        eq = Tex_(r"K_H = k^s_h L + k^b_h", size=38, color=GOLD).move_to([3.0, 2.2, 0])
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        self.say("Here's a clean way to see it. Suppose we only know K H, and our model has one constant skirt spring "
                 "and one base spring.", Write(eq))
        self.say("Equation 3.6 gives one equation for two unknowns. Every point on this line reproduces K H "
                 "exactly.", Create(line), run_time=2)
        t = ValueTracker(0.5)
        dot = always_redraw(lambda: Dot(ax.c2p(t.get_value(), 5 - t.get_value()), color=RED, radius=0.1))
        lab_all_skirt = T("all skirt", size=20, color=MUTED).next_to(ax.c2p(5, 0), UP, buff=0.15)
        lab_all_base = T("all base", size=20, color=MUTED).next_to(ax.c2p(0, 5), RIGHT, buff=0.15)
        self.add(dot)
        self.say("From all skirt, down here, to all base, up there, and everything between.",
                 t.animate.set_value(4.8), FadeIn(lab_all_skirt), FadeIn(lab_all_base), run_time=3)
        txt = para("Extra assumptions pick **one** pair. Different assumptions pick **different** pairs, which "
                   "**disagree on where the soil actually pushes**.", width_chars=34, size=24).move_to([3.0, 0.0, 0])
        self.say("Extra assumptions pick one pair. Different assumptions pick different pairs, and they disagree on "
                 "where the soil actually pushes, even though they all give the same K H.",
                 t.animate.set_value(1.5), FadeIn(txt), run_time=2.5)
        self.clear_stage()
        self.header("3.1 The method of this chapter (guide p. 55)")
        self.tag("thesis")
        steps = VGroup()
        for i, s in enumerate(["Run 3DFE analyses of a suction caisson under 6DoF loading in linear elastic soil.",
                               "Compute the soil reactions **directly** from the local soil stresses.",
                               "Fit formulas for the reactions p: the calibrated model is **oxCaisson-LE**.",
                               "Compare oxCaisson-LE's predictions with the 3DFE results."]):
            num = T(str(i + 1), size=26, color=BG, weight=BOLD)
            chip = VGroup(Circle(radius=0.28, fill_color=ACCENT, fill_opacity=1, stroke_width=0), num)
            p = para(s, width_chars=52, size=26)
            steps.add(VGroup(chip, p).arrange(RIGHT, buff=0.35))
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        for i, s in enumerate(steps):
            self.say(["One: run 3D analyses of a suction caisson under six-degree-of-freedom loading, in linear "
                      "elastic soil.",
                      "Two: compute the soil reactions directly from the local soil stresses. No back-calculation.",
                      "Three: use them to derive formulas for the reactions. That's oxCaisson-LE.",
                      "Four: compare oxCaisson-LE with the 3D results, as a check."][i], FadeIn(s, shift=RIGHT * 0.2))
        self.clear_stage()
        self.matters("If the springs put the soil resistance in the wrong place, the model can still match a "
                     "uniform soil and then fail badly in layered soil, or for a flexible skirt. Measuring the "
                     "springs directly avoids that trap.")
        self.recap(["Earlier models: Gerolymos & Gazetas (2006c), Varun et al. (2009); PISA for monopiles.",
                    "Limits: no skirts, lateral and moment only, back-calculated springs.",
                    "One global number cannot fix two springs: back-calculation is not unique.",
                    "This chapter measures the springs directly from 3DFE stresses."],
                   next_up="The 3D finite element model itself.")


# =====================================================================================
class S06_3DFEModel(C3Base):
    SECTION = "3.2 The 3DFE model"

    def construct(self):
        self.hook("Why would anyone build a mesh a hundred diameters wide for a one-metre caisson?",
                  ["Let's walk into the 3D finite element lab.",
                   "The caisson in these analyses is one unit wide. The soil block around it is a hundred units "
                   "wide and a hundred deep.",
                   "That looks wasteful. It isn't. By the end of this scene you'll know why."])
        self.section("Section 6", "The 3DFE model", "thesis Section 3.2 · Table 3.1 · guide pages 55 to 56")
        self.objectives(["Describe the geometry, soil, elements and boundaries of the 3DFE model.",
                         "Explain the reasoning behind each choice.",
                         "Explain why four displacement modes give all 6DoF reactions (Table 3.1)."])
        self.header("3.2 A rigid suction caisson in homogeneous elastic soil (thesis Fig. 3.1)")
        self.tag("thesis")
        g = ground(width=6.0, top=1.4, depth=4.4, x0=-3.6)
        cs = caisson_section(D=1.6, L=2.0, t=0.06, lid=0.12, top_y=1.6).shift(LEFT * 3.6)
        self.play(FadeIn(g), FadeIn(cs), run_time=1.0)
        rows = table([["Item", "Choice (guide p. 55)"],
                      ["Diameter", "D = 1 (unit length)"],
                      ["Skirt length", "L/D = 0, 0.125, 0.25, 0.5, 1, 2"],
                      ["Skirt thickness", "d/D = 0.001, 0.005, 0.01"],
                      ["Domain", "100 D wide, 100 D deep"],
                      ["Soil", "weightless, homogeneous, isotropic, linear elastic; E = 100 MPa; "
                               "ν = 0, 0.1, 0.2, 0.3, 0.4, 0.49"],
                      ["Elements", "C3D8 linear bricks; C3D8H hybrid for ν = 0.49"],
                      ["Caisson", "rigid body constraint at RP; tie constraints at the interface"],
                      ["Boundaries", "bottom fixed; radial displacement fixed on the side"]],
                     [2.4, 5.0], size=18).move_to([2.6, -0.1, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's the 3D model. A fully rigid suction caisson, in homogeneous linear elastic soil, thesis "
                 "Figure 3.1.")
        self.say("The diameter is one unit. Six skirt lengths, from L over D of zero, which is just a circular "
                 "surface footing, up to two. And three skirt thicknesses. Because every caisson is rigid, varying "
                 "the thickness tests the effect of geometry, not of skirt stiffness.")
        self.say("The soil is weightless, homogeneous, isotropic and linear elastic, with a Young's modulus of a "
                 "hundred megapascals and six Poisson's ratios, from zero up to 0.49.")
        self.say("The elements are first-order linear bricks, C3D8, or the hybrid C3D8H for nu equal to 0.49, which "
                 "is nearly incompressible. Higher-order elements gave insignificant differences.")
        self.say("The caisson is made rigid by rigid body constraints at RP. Tie constraints at the soil–caisson "
                 "interface stop soil and caisson separating. And the mesh bottom is fixed, with radial "
                 "displacement fixed on its side.")
        self.clear_stage()

        self.why("Why weightless soil, and why does E = 100 MPa not matter?",
                 ["In linear elasticity, **self-weight only adds an initial stress**; it does not change the "
                  "stiffness.",
                  "Every stiffness **scales with G = E / 2(1 + ν)**, so results are reported divided by G, and "
                  "the value of E drops out.",
                  "(Background reasoning from the guide, p. 55.)"])
        self.why("Why a domain 100 D wide and deep?",
                 ["**Elastic displacements decay slowly** with distance from a loaded footing.",
                  "If the fixed boundaries were close, they would hold the soil back and make the caisson look "
                  "**stiffer** than it is.",
                  "So the boundaries must be **far away**; mesh convergence studies then set the mesh fineness "
                  "(guide p. 55)."])
        self.why("Why switch to hybrid elements at ν = 0.49?",
                 ["Ordinary bricks **lock**, becoming artificially stiff, as ν approaches 0.5: they cannot "
                  "deform without changing volume.",
                  "**Hybrid** elements carry the **pressure as a separate unknown**, which avoids this.",
                  "It's the same family of problem as shear locking in Chapter 2, a mismatch between what the "
                  "element can represent and a constraint (background, guide p. 55)."])
        self.why("What do tie constraints imply about the interface?",
                 ["The soil and caisson **cannot separate or slip**.",
                  "So the interface is **fully rough** and can even **carry tension**.",
                  "That's fine for small elastic movements; Chapters 6 to 9 deal with real failure "
                  "(background, guide p. 55)."])

        # ---------------- Table 3.1
        self.header("3.2 Table 3.1: only four displacement modes")
        self.tag("thesis")
        rows = table([["Mode", "S_x/D", "S_y/D", "S_z/D", "Θ_x", "Θ_y", "Θ_z"],
                      ["Rigid axial translation", "0", "0", "u₀", "0", "0", "0"],
                      ["Rigid lateral translation", "0", "u₀", "0", "0", "0", "0"],
                      ["Rigid rotation", "0", "0", "0", "u₀", "0", "0"],
                      ["Rigid torsion", "0", "0", "0", "0", "0", "u₀"]],
                     [4.0, 1.2, 1.2, 1.2, 1.1, 1.1, 1.1], size=20).move_to([0, 0.8, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("By symmetry, only four displacement modes, prescribed at RP, are needed to get the soil reactions "
                 "under six-degree-of-freedom loading. Thesis Table 3.1. And u nought was 0.1.")
        why4 = bullets(["**Axial** and **torsion** modes: everything vertical and torsional.",
                        "**Slide along y** gives a force **and** a moment about x; **rotation about x** gives a "
                        "moment **and** a force: together K_H, K_M and both couplings.",
                        "The x-direction pair is the **mirror image**.",
                        "Linear response: every reaction ∝ u₀, so dividing by u₀ removes it."],
                       width_chars=70, size=22).next_to(rows, DOWN, buff=0.45)
        self.say("Why do four runs suffice? The axial and torsion modes give everything vertical and torsional.",
                 FadeIn(why4[0]))
        self.say("A slide along y produces both a horizontal force and a moment about x. And a rotation about x "
                 "produces both a moment and a horizontal force. Together they give K H, K M and both coupling "
                 "terms.", FadeIn(why4[1]))
        self.say("The x-direction pair is just the mirror image. And because the response is linear, every reaction "
                 "is proportional to u nought, so any non-zero value works, and dividing by it removes it.",
                 FadeIn(why4[2]), FadeIn(why4[3]))
        self.clear_stage()
        self.check("Why can the 3DFE model use any non-zero value of u₀?",
                   options=["Because the caisson is rigid", "Because the soil is linear elastic, so reactions "
                            "scale with u₀", "Because the mesh is 100 D wide", "Because the soil is weightless"],
                   correct=1,
                   explanation=["Linear elasticity: double the displacement and every reaction doubles. Dividing "
                                "by u nought gives the same stiffness whatever value was used."])
        self.recap(["Rigid caisson, D = 1, L/D = 0 to 2, three thicknesses, ν = 0 to 0.49.",
                    "Weightless elastic soil: weight and E drop out; results scale with G.",
                    "100 D domain (slow decay), hybrid elements at ν = 0.49 (locking), tie constraints (rough).",
                    "Four displacement modes (Table 3.1) give all 6DoF reactions by symmetry."],
                   next_up="Is the 3D model right? Checking it against Doherty et al. (2005).")


# =====================================================================================
class S07_Validation(C3Base):
    SECTION = "3.2 Validation against Doherty et al. (2005)"

    def construct(self):
        self.hook("How do you know a 3D model with a million unknowns is right?",
                  ["Before trusting any numbers from the model, we need to check it.",
                   "How do you know a big 3D model is right?",
                   "You compare it with a trusted, independent solution. Let's look at the scoreboard."])
        self.section("Section 7", "Validating the 3DFE model", "thesis Section 3.2.4 · Table 3.2 · guide p. 56")
        self.objectives(["Read thesis Table 3.2 and compute a percentage deviation.",
                         "Explain two patterns in the table: K_Q and K_V against ν."])
        self.header("3.2 Table 3.2: 3DFE against Doherty et al. (2005), L/D = 0.5, d/D = 0.005")
        self.tag("thesis")
        rows = table([["Stiffness", "ν", "Doherty", "3DFE", "Dev. %"],
                      ["K_V/GD", "0.2", "3.88", "3.94", "1.81"],
                      ["K_Q/GD³", "0.2", "2.43", "2.45", "0.82"],
                      ["K_H/GD", "0.2", "4.55", "4.66", "2.42"],
                      ["K_M/GD³", "0.2", "2.10", "2.14", "1.90"],
                      ["K_C/GD²", "0.2", "−1.58", "−1.63", "3.16"],
                      ["K_V/GD", "0.49", "5.39", "5.43", "0.74"],
                      ["K_Q/GD³", "0.49", "2.43", "2.45", "0.82"],
                      ["K_H/GD", "0.49", "5.45", "5.56", "2.02"],
                      ["K_M/GD³", "0.49", "2.50", "2.42", "3.20"],
                      ["K_C/GD²", "0.49", "−1.73", "−1.73", "0.00"]],
                     [2.4, 1.1, 1.6, 1.6, 1.4], size=19).move_to([-2.4, -0.2, 0])
        self.play(FadeIn(rows), run_time=1.0)
        self.say("The 3D global stiffnesses were compared with Doherty and colleagues, 2005, for a caisson with L "
                 "over D of 0.5, in compressible soil, nu 0.2, and nearly incompressible soil, nu 0.49.")
        self.say("The agreement is excellent. The largest deviation is 3.2 percent.")
        calc = Tex_(r"\frac{2.14-2.10}{2.10}=1.90\%", size=38, color=GOLD).move_to([3.6, 1.6, 0])
        self.say("The deviation is the difference divided by the Doherty value. For K M at nu 0.2: 2.14 minus "
                 "2.10, over 2.10, is 1.90 percent.", Write(calc))
        note = self.box("worked", "Checked in the guide: all deviations follow from the rounded values **except "
                        "the first**. (3.94 − 3.88)/3.88 = 1.55%, not 1.81%, presumably because unrounded "
                        "stiffnesses were used. The largest deviation is still 3.2%.", width_chars=30, size=20)
        note.move_to([3.6, -0.9, 0])
        self.say("A little detective note from the guide. Every deviation follows from the rounded values except the "
                 "first one. 3.94 minus 3.88, over 3.88, gives 1.55 percent, not 1.81. Probably the thesis used "
                 "unrounded stiffnesses. Either way, the largest deviation is still 3.2 percent.", FadeIn(note))
        self.clear_stage()
        self.why("Why is K_Q exactly the same, 2.45, for ν = 0.2 and ν = 0.49?",
                 ["Twisting a circular caisson **shears the soil without changing its volume**.",
                  "Poisson's ratio controls how the soil responds to **volume change**.",
                  "So only the shear modulus G matters, and **K_Q / GD³ does not depend on ν** "
                  "(background reasoning, guide p. 56)."])
        self.why("Why does K_V jump from 3.94 to 5.43 GD as ν goes from 0.2 to 0.49?",
                 ["Pushing a caisson down **squeezes** the soil underneath it.",
                  "Compressible soil can partly give way by **changing volume**.",
                  "Nearly incompressible soil **cannot squeeze out of the way**, so it must flow around, which "
                  "takes more force: the caisson is **stiffer** (guide p. 56)."])
        self.check("Using Table 3.2, what is the deviation for K_H at ν = 0.2?",
                   options=["1.1%", "2.42%", "4.66%", "0.11%"], correct=1,
                   explanation=["4.66 minus 4.55 is 0.11. Divided by 4.55 that's 2.42 percent."])
        self.recap(["3DFE agrees with Doherty et al. (2005) within 3.2% (Table 3.2).",
                    "Deviation = (3DFE − Doherty) / Doherty; the first entry uses unrounded values.",
                    "K_Q independent of ν: twisting is volume-preserving shear.",
                    "K_V rises with ν: incompressible soil cannot squeeze away."],
                   next_up="How the springs are pulled out of the 3D model, ring by ring.")


# =====================================================================================
class S08_ExtractingReactions(C3Base):
    SECTION = "3.2 Extracting the springs (Eq. 3.10)"

    def construct(self):
        self.hook("The 3D model moves RP. The springs live on each slice. How do you translate between them?",
                  ["Now the clever bit of bookkeeping.",
                   "Each 3D run moves the reference point RP. But the springs are defined by how each slice moves.",
                   "In a rotation, a slice doesn't just rotate. It also slides! So how do we untangle the two?"])
        self.section("Section 8", "Pulling the springs out of 3DFE", "thesis Sections 3.2.5–3.2.6 · Eq. 3.10 · guide "
                     "pages 56 to 57")
        self.objectives(["Explain how contact nodal forces give tractions and reactions, ring by ring.",
                         "Derive Eq. 3.10, the change from global to local displacements.",
                         "Show on the rotation mode why J⁻¹ is needed."])
        self.header("3.2 From contact nodal forces to reactions (thesis Fig. 3.2)")
        self.tag("thesis")
        rs = ring_stack(top=(-3.6, 2.2, 0), L=3.4, n=8, D=2.2)
        plug = Rectangle(width=2.1, height=3.4, fill_color=SOIL, fill_opacity=0.35, stroke_width=0).move_to(
            [-3.6, 0.5, 0])
        base = Ellipse(width=2.4, height=0.36, color=ORANGE, stroke_width=4).move_to([-3.6, -1.2, 0])
        self.play(FadeIn(plug), Create(rs), run_time=1.5)
        self.say("The soil reactions are built from contact nodal forces: the forces at the nodes on the "
                 "interface between the caisson and the soil elements.")
        self.say("In this definition, the soil plug counts as part of the caisson, so the plug's response appears in "
                 "the base reaction, not in the skirt reaction. Same as Chapter 2.", Indicate(plug, color=GOLD))
        pts = bullets(["**Skirt:** soil elements touching the **outer** skirt surface, one **ring** per depth.",
                       "**Base:** soil elements directly **below** the base: under the skirt tip **and** the plug.",
                       "**Traction** = element's total contact nodal force ÷ its contact area (exact for "
                       "first-order elements: constant stress).",
                       "**Reactions** from tractions with **Eqs 2.1–2.2**: per metre for rings, concentrated for "
                       "the base."],
                      width_chars=40, size=22).move_to([2.8, 0.4, 0])
        self.say("Skirt reactions come from the soil elements touching the outer surface of the skirt. At each depth "
                 "these form one ring of elements, and there are many rings down the skirt.",
                 FadeIn(pts[0]), Indicate(rs[3], color=ACCENT))
        self.say("Base reactions come from the soil elements directly below the caisson base, so they include the "
                 "response under the skirt tip and under the plug.", FadeIn(pts[1]), Create(base))
        self.say("The traction in each element is its total contact nodal force divided by its contact area. That "
                 "assumes constant stress in each element, which is exactly true for first-order linear elements.",
                 FadeIn(pts[2]))
        self.say("Then the reactions follow from the tractions with Equations 2.1 and 2.2 from Chapter 2.",
                 FadeIn(pts[3]))
        self.clear_stage()

        # ---------------- Eq 3.10
        self.board("Eq. 3.10: from global to local derivatives",
                   [(r"\text{each run: } \vec S = u_0\,\vec e_i\ \Rightarrow\ \frac{\vec p}{u_0} = \frac{\partial\vec p}{\partial\vec S}",
                     "Each 3D run imposes one global displacement. Dividing the reactions by u nought gives the "
                     "derivatives of p with respect to S."),
                    (r"\text{local springs are } \frac{\partial\vec p}{\partial\vec s}", "But the local stiffness "
                     "coefficients are the derivatives with respect to the slice movements s."),
                    (r"\vec s=\mathbf J\vec S\ \Rightarrow\ \frac{\partial\vec s}{\partial\vec S}=\mathbf J",
                     "From Equation 2.3, s equals J S, so the derivative of s with respect to S is J."),
                    (r"\frac{\partial\vec p}{\partial\vec S}=\frac{\partial\vec p}{\partial\vec s}\,\frac{\partial\vec s}{\partial\vec S}=\frac{\partial\vec p}{\partial\vec s}\,\mathbf J",
                     "The chain rule links the two."),
                    (r"\therefore\quad \frac{\partial\vec p}{\partial\vec s}=\frac{\partial\vec p}{\partial\vec S}\,\mathbf J^{-1}\qquad(3.10)",
                     "And multiplying by J inverse gives thesis Equation 3.10. J is evaluated at the depth of the "
                     "slice, or at L for the base.")],
                   intro="Here's the change of variables. Thesis Section 3.2.6, guide page 57.", kind="thesis")
        # ---------------- worked rotation example
        self.header("3.2 Why the conversion is needed (worked here)")
        self.tag("derivation")
        piv = np.array([-3.6, 2.0, 0])
        col = spring_column(top=tuple(piv), L=3.4, n=6, w=1.0)
        self.play(FadeIn(col), run_time=0.8)
        self.say("Take the rigid rotation mode, theta x equal to u nought.")
        self.play(Rotate(col, angle=-0.18, about_point=piv), run_time=1.5)
        mark = Arrow(piv + DOWN * 3.1 + RIGHT * 0.1, piv + DOWN * 3.1 + RIGHT * 0.65, buff=0, color=RED, stroke_width=5)
        self.say("Look at a slice at depth z. It doesn't only rotate. By Equation 2.3, it also slides: s y equals "
                 "minus z times u nought.", GrowArrow(mark))
        eqs = VGroup(
            Tex_(r"\text{rotation mode: } h_y = k_h s_y + k_{ch}\theta_x = (k_{ch}-k_h z)\,u_0", size=30),
            Tex_(r"\text{a mixture of two springs!}", size=30, color=RED),
            Tex_(r"\text{lateral mode: } h_y/u_0 = k_h,\quad m_x/u_0 = k_{cm}", size=30),
            Tex_(r"\text{add } z\,k_h \text{ back}\ \Rightarrow\ k_{ch}", size=30, color=GREEN),
            Tex_(r"\mathbf J^{-1} = \mathbf J\big|_{z\to -z}", size=34, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([2.6, 0.2, 0])
        self.say("So its measured horizontal reaction is k h times s y plus k c h times theta x, which is k c h "
                 "minus k h z, times u nought. A mixture of two springs!", Write(eqs[0]), FadeIn(eqs[1]))
        self.say("But the lateral translation mode gives h y over u nought equal to k h directly, and m x over u "
                 "nought equal to k c m.", Write(eqs[2]))
        self.say("So adding z k h back to the rotation result isolates k c h. Multiplying by J inverse does this "
                 "bookkeeping for all six components at once.", Write(eqs[3]))
        self.say("And the inverse always exists: it's just J with z replaced by minus z. Undo a rotation's lever "
                 "arm by applying the opposite lever arm.", Write(eqs[4]))
        self.clear_stage()
        self.why("Why is J⁻¹ simply J with z replaced by −z?",
                 ["J moves RP's displacement **down** by a lever arm z: s_x = S_x + zΘ_y.",
                  "To go back, take away the same lever-arm term: **S_x = s_x − zθ_y**, using θ_y = Θ_y.",
                  "That's J with **−z** in place of z, and multiplying the two gives the identity (guide p. 57)."])
        self.check("In the rigid rotation mode, the horizontal reaction of a deep slice measures...",
                   options=["k_ch only", "k_h only", "a mixture: k_ch − k_h z", "nothing; it is zero"],
                   correct=2,
                   explanation=["A mixture, k c h minus k h z, because the deep slice also slides. Equation 3.10 "
                                "separates them."])
        self.recap(["Reactions from contact nodal forces: rings on the outer skirt, plus the base.",
                    "The plug belongs to the caisson: its response sits in the base reaction.",
                    "Each run gives ∂p/∂S; springs are ∂p/∂s = ∂p/∂S · J⁻¹ (Eq. 3.10).",
                    "J⁻¹ is J with z → −z; it untangles slide and tilt."],
                   next_up="What the measured springs actually look like.")


# =====================================================================================
class S09_WhatResultsShow(C3Base):
    SECTION = "3.3 What the 3DFE results show"

    def construct(self):
        self.hook("If you replace a spring by its average, can you lose a large share of the rocking stiffness?",
                  ["Time to look at the measured springs.",
                   "Most springs get replaced by their average value down the skirt. Harmless, right?",
                   "For one spring, doing that would throw away a large share of the rocking stiffness. Let's "
                   "find out which, and why."])
        self.section("Section 9", "What the 3DFE results show", "thesis Section 3.3 · Figs 3.3–3.7 · guide pages 57 "
                     "to 58")
        self.objectives(["State the four findings of Section 3.3.",
                         "Explain why k_ch alone varies linearly with depth.",
                         "Describe the trends with L/D and ν."])
        self.header("3.3 Four findings")
        self.tag("thesis")
        f = bullets(["**Skirt thickness barely matters.** Other thicknesses change the global stiffness by at most "
                     "**0.81%**; the 0.005 results are used for 0.001 ≤ d/D ≤ 0.01.",
                     "**Local coupling springs exist.** k_ch and k_cm, skirt and base, are clearly non-zero "
                     "(Fig. 3.4).",
                     "**Idealisation.** Each skirt spring = its **average** down the skirt, except **k_ch**, which "
                     "is **linear**: k_ch/GD = A(z/L) + B.",
                     "**Trends.** Every spring's size **falls, then levels off** as L/D grows; most rise with ν, "
                     "but **k_q(skirt) does not depend on ν** (Figs 3.6, 3.7)."],
                    width_chars=66, size=24)
        for i, line in enumerate(["One: skirt thickness barely matters. Compared with 0.005, the other thicknesses "
                                  "change the global stiffness by at most 0.81 percent. So the reactions are taken "
                                  "as independent of thickness over the range of most real caissons.",
                                  "Two: local coupling springs exist. Thesis Figure 3.4 shows k c h and k c m for "
                                  "the skirt and the base are clearly non-zero. The earlier models ignored them.",
                                  "Three: the idealisation. Each skirt spring is taken as constant with depth, equal "
                                  "to its average, except k c h, which varies linearly with depth.",
                                  "Four: the trends. The size of every local spring falls, then levels off, as L "
                                  "over D grows. Most rise with nu, but the skirt torsion spring doesn't depend on "
                                  "nu at all."]):
            self.say(line, FadeIn(f[i], shift=RIGHT * 0.2))
        self.clear_stage()

        # ---------------- idealisation picture
        self.header("3.3 Constant versus true springs (thesis Fig. 3.5 idea)")
        self.tag("illustration")
        x0, y_top, H, sx = -5.2, 2.0, 4.2, 0.4   # origin of the plot, depth axis length, scale of the spring
        z_axis = Arrow([x0, y_top, 0], [x0, y_top - H - 0.3, 0], buff=0, color=MUTED, stroke_width=3)
        k_axis = Arrow([x0, y_top, 0], [x0 + 5.0, y_top, 0], buff=0, color=MUTED, stroke_width=3)
        xl = T("spring →", size=22, color=MUTED).next_to(k_axis, UP, buff=0.1)
        yl = T("depth ↓", size=22, color=MUTED).next_to(z_axis, LEFT, buff=0.15)

        def depth_pt(k, zeta):
            return np.array([x0 + sx * k, y_top - zeta * H, 0])
        zs = np.linspace(0, 1, 40)
        true_k = [7 - 3.5 * z + 5.0 * z ** 6 for z in zs]   # schematic only
        true_curve = VMobject(color=ACCENT, stroke_width=4).set_points_smoothly([depth_pt(k, z) for k, z in zip(true_k, zs)])
        avg = float(np.mean(true_k))
        avg_line = Line(depth_pt(avg, 0), depth_pt(avg, 1), color=GOLD, stroke_width=4)
        self.play(GrowArrow(z_axis), GrowArrow(k_axis), FadeIn(xl), FadeIn(yl), run_time=0.6)
        self.say("Here's a schematic of what thesis Figure 3.5 shows. In blue, a true skirt spring down the skirt. "
                 "Notice the jump near the skirt tip, where stress concentrates.", Create(true_curve), run_time=2)
        self.say("In gold, the constant idealisation: its average.", Create(avg_line))
        txt = bullets(["Constant **over**-estimates near the surface", "and **under**-estimates deeper down",
                       "By Eqs 3.4–3.6 these **cancel** when integrated…", "**…but only for a homogeneous "
                       "half-space**"], width_chars=34, size=23).move_to([3.0, 0.4, 0])
        self.say("The constant version overestimates the true spring near the surface, and underestimates it deeper "
                 "down. When you integrate, as in Equations 3.4 to 3.6, those errors cancel.",
                 FadeIn(txt[0]), FadeIn(txt[1]), FadeIn(txt[2]))
        self.say("But only for a homogeneous elastic half-space! In layered soil, Chapter 4, they won't cancel. "
                 "Remember this.", FadeIn(txt[3]))
        tag = src("schematic shape for illustration; the measured curves are in thesis Fig. 3.5").to_edge(DOWN, buff=1.35)
        self.play(FadeIn(tag))
        self.clear_stage()

        self.why("Why does k_ch need a linear profile when all the others are constant?",
                 ["In Eq. 3.7 k_ch enters K_M as **−k_ch z**: it is **weighted by depth**.",
                  "A constant k_ch with the right average **under-predicts K_M**.",
                  "And Fig. 3.5e,f shows **k_ch ≠ k_cm locally**, even though K_CH = K_CM globally; that puzzle is "
                  "resolved in Section 15 (guide p. 58)."])
        self.board("Worked example: how much rocking stiffness the k_ch profile carries",
                   [(r"A\approx -13.3,\quad B\approx 7.05\quad(\text{from Eq. 3.15})",
                     "Using the fitted Equation 3.15, which we'll meet soon, for L over D equal to one and nu 0.2: the "
                     "slope A is about minus 13.3 and the intercept B about 7.05."),
                    (r"k_{ch}/GD:\ +7.05 \text{ at the top}\ \to\ -6.24\text{ at the tip},\quad \text{average }+0.41",
                     "So k c h runs from plus 7.05 at the top to minus 6.24 at the tip. Its average is only plus "
                     "0.41."),
                    (r"-\int_0^1 (A\zeta+B)\,\zeta\,d\zeta = -\Big(\frac{A}{3}+\frac{B}{2}\Big)\approx +0.90",
                     "In K M it enters as minus k c h times z. With L equal to D, the linear profile contributes "
                     "minus A over three plus B over two: about plus 0.90 to K M over G D cubed."),
                    (r"\text{average only: } -0.41/2\approx -0.20", "Its constant average would contribute only minus "
                     "0.20."),
                    (r"\text{difference}\approx 1.1\,GD^3\text{ of rocking stiffness}", "Replacing the linear profile "
                     "by its average would lose about 1.1 G D cubed of rocking stiffness. That's a large share of "
                     "the total, which is about 6.")],
                   given=[r"L/D=1,\ \nu=0.2,\ L=D"], intro="This example is worked in the guide, page 58.",
                   kind="worked")
        self.why("Why can a spring with a small average still matter so much?",
                 ["Its top half and bottom half have **opposite signs**, so they nearly cancel in the plain sum.",
                  "But K_M weights each depth by **z**, so the **deep negative part counts more** than the shallow "
                  "positive part.",
                  "Averages hide **where** the resistance is; lever arms care exactly about where "
                  "(our interpretation)."])
        self.check("Which skirt spring does NOT depend on Poisson's ratio?",
                   options=["k_v", "k_h", "k_q", "k_m"], correct=2,
                   explanation=["The torsion spring k q. Twisting is shear without volume change, the same reason "
                                "K Q in Table 3.2 was the same for both Poisson's ratios."])
        self.recap(["Thickness changes global stiffness by at most 0.81%: reactions independent of d/D.",
                    "Local coupling springs are clearly non-zero (Fig. 3.4).",
                    "Springs idealised as constant, except a linear k_ch = A z/L + B.",
                    "Over- and under-estimates cancel only in homogeneous soil.",
                    "Every spring falls then plateaus with L/D; k_q(skirt) is independent of ν."],
                   next_up="Turning the measured springs into simple formulas.")
