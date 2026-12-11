"""Part I, Chapter 5 (scenes 8-11): the hypothesis and method of Section 5.2 (reuse the springs, let the skirt
deform with frame elements by removing the rigid body constraint), how the 1D model is assembled and condensed,
the cases analysed, and what the deflected skirt looks like (our mini-model).

Source: guide pp. 88-89 (thesis Section 5.2), with Section 2.6 (guide pp. 39-47) for the frame elements."""
from ch05_common import *  # noqa: F401,F403


def depth_axes(depth, x_range=(0, 1.0, 0.25), x_length=4.2, y_length=3.6, xlab="fraction of lid movement"):
    """Axes with depth pointing DOWN: y runs from -depth (bottom) to 0 (top); labelled 0 ... depth (in D)."""
    ax = Axes(x_range=x_range, y_range=(-depth, 0, depth / 4), x_length=x_length, y_length=y_length,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20),
              x_axis_config=dict(include_numbers=True), y_axis_config=dict(include_numbers=False))
    ax.x_axis.move_to(ax.c2p((x_range[0] + x_range[1]) / 2, -depth), coor_mask=[0, 1, 0])
    labs = VGroup(*[T(f"{d:g}D", size=18, color=MUTED).next_to(ax.c2p(x_range[0], -d), LEFT, buff=0.12)
                    for d in np.linspace(0, depth, 5)])
    xl = T(xlab, size=20, color=INK).next_to(ax.x_axis, DOWN, buff=0.45)
    yl = T("depth z", size=20, color=INK).next_to(ax.y_axis, UP, buff=0.12)
    return VGroup(ax, labs, xl, yl)


# =====================================================================================
class S08_Hypothesis(C5Base):
    SECTION = "5.2 The hypothesis and the method"

    def construct(self):
        self.hook("What's the smallest possible change that turns a rigid caisson model into a flexible one?",
                  ["Here's where the thesis gets elegant.",
                   "No new springs. No new calibration. No new 3D analyses of the soil.",
                   "Just one change to the model. Let's find it."])
        self.section("Section 8", "The hypothesis and the method", "thesis Section 5.2 · guide p. 89 · frame "
                     "elements from Section 2.6")
        self.definition("Hypothesis (thesis Section 5.2)",
                        "The soil reactions on a flexible caisson are **similar to those on a rigid one**. So the "
                        "springs of Chapters 3–4 are **reused unchanged**.",
                        spoken="The hypothesis of the chapter. The soil reactions on a flexible caisson are similar "
                               "to those on a rigid one. So the springs of Chapters 3 and 4 are reused, unchanged.",
                        note="guide p. 89")
        self.why("Is that hypothesis obviously true?",
                 ["No! A bending skirt moves the soil **differently** along its length.",
                  "But a spring only says **how the soil at one slice resists that slice's movement**.",
                  "If that local law doesn't depend on what the slice is attached to, the springs carry over. That's "
                  "exactly what this chapter **tests**."],
                 kind="BUT IS IT?")
        self.header("5.2 Modelling the skirt with frame elements (guide p. 89)")
        self.tag("thesis")
        topy, L = 2.4, 4.4
        nodes = VGroup(*[Dot([-3.5, topy - k * L / 8, 0], radius=0.07, color=INK) for k in range(9)])
        elems = VGroup(*[Line(nodes[k].get_center(), nodes[k + 1].get_center(), color=STEEL, stroke_width=8)
                         for k in range(8)])
        sp = VGroup(*[spring([-3.5, topy - (k + 0.5) * L / 8, 0], [-1.7, topy - (k + 0.5) * L / 8, 0], coils=4,
                             width=0.1, color=GOLD, stroke_width=2) for k in range(8)])
        basesp = spring([-3.5, topy - L, 0], [-3.5, topy - L - 0.8, 0], coils=4, width=0.12, color=ORANGE)
        rp = VGroup(Square(0.22, color=RED, fill_opacity=1).move_to(nodes[0]),
                    T("RP (lid)", size=20, color=RED).next_to(nodes[0], LEFT, buff=0.25))
        self.play(FadeIn(elems), FadeIn(nodes), run_time=1.0)
        lst = bullets(["Skirt = **two-noded Timoshenko beam elements** (“frame elements”, Section 2.6).",
                       "They **stretch, twist, bend and shear** with the stiffness of the steel ring (EA, G_sJ_s, EI, "
                       "κG_sA).",
                       "**Skirt springs** (Chapters 3–4) along each element; **base springs** lumped at the deepest "
                       "node.",
                       "The **lid stays rigid**: it is the reference point RP at the top node."],
                      width_chars=40, size=22).move_to([2.6, 0.3, 0])
        self.say("The skirt is cut into two-noded Timoshenko beam elements. The thesis calls them frame elements, "
                 "and we built them in Chapter 2.", FadeIn(lst[0]))
        self.say("They stretch, twist, bend and shear, with the stiffnesses of the steel ring: E A, G s J s, E I and "
                 "kappa G s A.", FadeIn(lst[1]))
        self.play(FadeIn(sp), FadeIn(basesp))
        self.say("The skirt springs from Chapters 3 and 4 sit along each element, and the base springs are lumped at "
                 "the deepest node.", FadeIn(lst[2]))
        self.play(FadeIn(rp))
        self.say("And the lid stays rigid. It's the reference point R P, at the top node.", FadeIn(lst[3]))
        self.clear_stage()
        self.header("5.2 The one change: remove the rigid body constraint (guide p. 89)")
        self.tag("thesis")
        left = VGroup(T("Chapters 3–4: rigid caisson", size=26, color=ACCENT),
                      MathTex(r"\vec u_{sys}=\mathbf R_{sys}\,\vec S", font_size=40, color=INK),
                      T("every node is tied to RP\n(Eqs 2.52–2.55)", size=22, color=MUTED)
                      ).arrange(DOWN, buff=0.3).move_to([-3.4, 0.6, 0])
        right = VGroup(T("Chapter 5: flexible caisson", size=26, color=GOLD),
                       MathTex(r"\vec u_{sys}\ \text{free (except the lid)}", font_size=40, color=INK),
                       T("the skirt nodes move on their own;\nthe frame elements resist", size=22, color=MUTED)
                       ).arrange(DOWN, buff=0.3).move_to([3.4, 0.6, 0])
        arr = Arrow(left.get_right(), right.get_left(), color=RED, buff=0.3)
        rm = T("remove the constraint", size=22, color=RED).next_to(arr, UP, buff=0.1)
        self.play(FadeIn(left))
        self.say("In the other chapters, a rigid body constraint, Equations 2.52 to 2.55, ties every node to R P. "
                 "Remember: u sys equals R sys times S. The skirt simply cannot deform.")
        self.play(GrowArrow(arr), FadeIn(rm), FadeIn(right))
        self.say("Here that constraint is removed. Now the skirt nodes move on their own, and the frame elements "
                 "resist their stretching, twisting, bending and shearing. That's it. That's the whole change.")
        keep = para("Kept: the lid is rigid, and **each cross section stays rigid in its own plane**: the skirt bends "
                    "as a beam but **does not ovalise**.", width_chars=70, size=24, color=INK).move_to([0, -2.2, 0])
        self.say("Two things are kept. The lid stays rigid. And each cross section stays rigid in its own plane. So "
                 "the skirt bends as a beam, but it doesn't ovalise: the circle never squashes into an oval.",
                 FadeIn(keep))
        self.clear_stage()
        self.why("Is ignoring ovalisation safe?",
                 ["A slice in this 1D model has only **six movements**: three translations and three rotations. An "
                  "oval shape simply **isn't one of them**.",
                  "So the model **can't** represent ovalisation; it's a modelling assumption.",
                  "Whether it's acceptable is decided by the **comparison with Doherty's 3D results**, next. "
                  "(Our interpretation.)"],
                 kind="BUT IS IT?")
        self.check("Which single change turns oxCaisson's rigid caisson into a flexible one?",
                   options=["New springs calibrated on flexible caissons",
                            "Removing the rigid body constraint that ties all skirt nodes to RP",
                            "Making the lid flexible",
                            "Adding shell elements that can ovalise"], correct=1,
                   explanation=["Remove the rigid body constraint; the frame elements can then stretch, twist, bend "
                                "and shear.",
                                "The soil springs stay exactly the same (guide p. 90)."])
        self.recap(["Hypothesis: soil reactions on flexible and rigid caissons are similar; springs reused unchanged.",
                    "Skirt: two-noded Timoshenko frame elements (stretch, twist, bend, shear).",
                    "The one change: remove the rigid body constraint (Eqs 2.52–2.55).",
                    "Lid rigid; cross sections rigid in plane, so no ovalisation."],
                   next_up="Inside the model: how a free skirt is solved and condensed to six numbers.")


# =====================================================================================
class S09_FrameModel(C5Base):
    SECTION = "5.2 Inside the model: assembly and condensation"

    def construct(self):
        self.hook("A hundred unknowns along the skirt, but the answer we want is just a handful of stiffnesses at "
                  "the lid. How do we squeeze them out?",
                  ["Let's open the bonnet of the flexible model.",
                   "Once the skirt is free, every node has its own unknown movements. Dozens of them.",
                   "But a designer wants the stiffness at the lid. There's a neat bit of linear algebra for that, "
                   "called static condensation."])
        self.section("Section 9", "Inside the model: assembly and condensation", "thesis Section 2.6 (Eqs 2.28–2.55, "
                     "guide pp. 39–47) · condensation and our mini-model added in this course")
        self.header("2.6 Recap: the pieces of the stiffness matrix (guide pp. 41–47)")
        self.tag("thesis")
        rc = bullets(["Mesh: m two-noded elements along 0 ≤ z ≤ L (**m = 20** unless stated): 21 nodes × 6 = "
                      "**126 unknowns** (guide p. 41).",
                      "**Frame element** stiffness k_caisson (Eq. 2.40): bending, stretching, twisting and shear terms.",
                      "**Skirt soil elements** share the same nodes; a **lumped element** at the deepest node carries "
                      "the base reactions.",
                      "Assembled: **K_sys u_sys = F**; the loads act at the lid node (RP)."],
                     width_chars=66, size=24)
        for i, ln in enumerate(["A quick recap from Chapter 2. The skirt from zero to L is cut into m two-noded "
                                "elements, twenty unless stated. Twenty-one nodes, six unknowns each: a hundred and "
                                "twenty-six unknowns.",
                                "Each frame element has the stiffness matrix of Equation 2.40, with its bending, "
                                "stretching, twisting and shear terms.",
                                "The skirt soil elements share the same nodes, and a lumped element at the deepest "
                                "node carries the base reactions.",
                                "Assemble them all, and you get K sys times u sys equals F, with the loads acting at "
                                "the lid node."]):
            self.say(ln, FadeIn(rc[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.board("Rigid caisson: Eq. 2.55 (recap)",
                   [(r"\vec u_{sys}=\mathbf R_{sys}\,\vec S", "For the rigid caisson, every nodal movement follows "
                     "from the six movements of R P."),
                    (r"\big(\mathbf R_{sys}^\top\mathbf K_{sys}\mathbf R_{sys}\big)\,\Delta\vec S=\vec F^{\,rigid}_{res}",
                     "Substitute, and the big system collapses to a six by six one. Equation 2.55."),
                    (r"\mathbf K_{\text{rigid}}=\mathbf R_{sys}^\top\mathbf K_{sys}\mathbf R_{sys}",
                     "So the rigid global stiffness is R transpose K R.")],
                   kind="thesis")
        self.board("Background: static condensation (flexible caisson)",
                   [(r"\begin{pmatrix}\mathbf K_{tt}&\mathbf K_{tr}\\\mathbf K_{rt}&\mathbf K_{rr}\end{pmatrix}"
                     r"\begin{pmatrix}\vec u_t\\\vec u_r\end{pmatrix}=\begin{pmatrix}\vec F\\\vec 0\end{pmatrix}",
                     "Now the skirt is free. Split the unknowns into t, the lid, where the loads act, and r, the rest of "
                     "the skirt, where no external load acts."),
                    (r"\vec u_r=-\mathbf K_{rr}^{-1}\mathbf K_{rt}\,\vec u_t",
                     "The second row says the rest must settle into whatever shape balances the lid's movement."),
                    (r"\big(\mathbf K_{tt}-\mathbf K_{tr}\mathbf K_{rr}^{-1}\mathbf K_{rt}\big)\,\vec u_t=\vec F",
                     "Put that into the first row."),
                    (r"\mathbf K_{\text{flex}}=\mathbf K_{tt}-\mathbf K_{tr}\mathbf K_{rr}^{-1}\mathbf K_{rt}",
                     "And there's the flexible caisson's global stiffness at the lid. The subtracted term is the "
                     "stiffness lost because the skirt is allowed to find its own shape.")],
                   kind="background")
        self.why("Why must K_flex be smaller than K_rigid?",
                 ["The rigid caisson **forces** the skirt into one particular shape.",
                  "The flexible one lets it choose the shape that **needs the least energy**.",
                  "Forcing a shape can only **add** stiffness: the same minimum-energy idea as Section 7."])
        self.header("Our mini-model (added in this course): part1/ch05/ch05_common.py")
        self.tag("illustration")
        mm = bullets(["The **y–z plane** only: per node s_y, s_z, θ_x, θ_z (the x–z plane is its mirror image).",
                      "40 Timoshenko elements; EA, EI, G_sJ_s and κG_sA of the thin ring; κ = (1+ν_s)/(2+ν_s).",
                      "Skirt springs of **Eqs 3.12–3.17** along the elements; base springs of **Eqs 3.20–3.25** at the "
                      "tip.",
                      "Shear term evaluated at the element middle (a standard cure for “shear locking”); the guide "
                      "doesn't say how the thesis integrates it.",
                      "Rigid: R^T K R. Flexible: condensation. Same springs in both."],
                     width_chars=66, size=23)
        for i, ln in enumerate(["We built a small version of this model for the course, in about a hundred lines of "
                                "Python. It's in the repository, in chapter five's common file. It works in one plane: "
                                "each node moves sideways and down, rotates, and twists. The other plane is just a "
                                "mirror image.",
                                "Forty Timoshenko elements, with the stiffnesses of the thin steel ring.",
                                "The skirt springs of Chapter 3 along the elements, and the base springs at the tip.",
                                "One honest note: we evaluate the shear term at each element's middle, a standard cure "
                                "for a numerical problem called shear locking. The guide doesn't say how the thesis "
                                "does it, so this detail is ours.",
                                "Rigid caisson: R transpose K R. Flexible caisson: condensation. Same springs in "
                                "both."]):
            self.say(ln, FadeIn(mm[i], shift=RIGHT * 0.2))
        self.clear_stage()
        r, f = global_stiffnesses(0.49, 1.0, 75, rigid=True), global_stiffnesses(0.49, 1.0, 75)
        rows = [["", "K_V/GD", "K_H/GD", "K_M/GD³", "K_Q/GD³", "K_C/GD²"],
                ["rigid (R^T K R)"] + [f"{r[k]:.2f}" for k in ("KV", "KH", "KM", "KQ", "KC")],
                ["flexible, J = 75"] + [f"{f[k]:.2f}" for k in ("KV", "KH", "KM", "KQ", "KC")]]
        self.header("Our calculation: L/D = 1, ν = 0.49, uniform soil")
        self.tag("illustration")
        tb = table(rows, [3.0, 1.7, 1.7, 1.7, 1.7, 1.7], size=24).move_to([0, 0.8, 0])
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's what it gives for L over D of one and nu of 0.49. Top row: rigid. These match the Chapter 3 "
                 "formulas exactly, which is a good check on the code. Bottom row: the same springs, but a flexible "
                 "skirt with J of 75.")
        self.say("Every stiffness drops, just as condensation promised. Keep these numbers in mind. In Section 12 "
                 "we'll put them next to the thesis's Table 5.1.")
        self.check("In static condensation, which unknowns are eliminated?",
                   options=["The lid movements", "The skirt nodes below the lid", "The soil springs",
                            "The loads"], correct=1,
                   explanation=["The skirt nodes carry no external load, so their movements are solved in terms of the "
                                "lid's and eliminated.",
                                "What remains is the stiffness seen at the lid."])
        self.recap(["Thesis FE model: frame elements + skirt soil elements + lumped base element (m = 20, 126 unknowns).",
                    "Rigid: K = RᵀKR (Eq. 2.55). Flexible: K = K_tt − K_tr K_rr⁻¹ K_rt (static condensation).",
                    "A free skirt finds its least-energy shape, so K_flex ≤ K_rigid.",
                    "Our mini-model: same springs, rigid matches Chapter 3 exactly; flexible J = 75 is softer."],
                   next_up="Which caissons did the thesis analyse?")


# =====================================================================================
class S10_CaseSetup(C5Base):
    SECTION = "5.2 The caissons and soils analysed"

    def construct(self):
        self.hook("Thirty millimetres of steel in soil with a G of twenty megapascals. Rigid or flexible?",
                  ["Now the actual analyses of the thesis.",
                   "Let's write down the caisson, the soil, and work out J before the thesis tells us."])
        self.section("Section 10", "The caissons and soils analysed", "thesis Section 5.2 · guide p. 89")
        self.header("5.2 The analysis set (guide p. 89)")
        self.tag("thesis")
        rows = table([["", "Value"],
                      ["Diameter D", "8 m"],
                      ["Skirt thickness d_skirt/D", "0.00375 (30 mm, worked here)"],
                      ["Skirt length L/D", "0.25, 0.5, 1, 2"],
                      ["Skirt steel", "E_skirt = 200 GPa, ν_skirt = 0.25"],
                      ["Soil G_R", "20 MPa"],
                      ["Soil ν", "0.2 and 0.499"],
                      ["Profile α (Eq. 4.27)", "0, 0.2, 0.6, 1"]], [4.4, 5.6], size=24).move_to([0, 0.4, 0])
        self.play(FadeIn(rows), run_time=1.2)
        self.say("Here's the set. An eight metre caisson with a thickness ratio of 0.00375, that's thirty millimetres. "
                 "Four skirt lengths, L over D from a quarter to two. Steel with E of 200 gigapascals and a Poisson's "
                 "ratio of 0.25.")
        self.say("The soil has G R of twenty megapascals, nu of 0.2 or 0.499, and four depth profiles from "
                 "Chapter 4, alpha from zero to one.")
        self.clear_stage()
        self.board("Worked here (guide p. 89): what J is that?",
                   [(r"J=2\times\frac{200\,000\ \text{MPa}}{20\ \text{MPa}}\times0.00375",
                     "J is two, times two hundred thousand over twenty, times 0.00375."),
                    (r"J=2\times10\,000\times0.00375=" + f"{J_rel(200000, 20, 0.00375):.0f}",
                     "Two times ten thousand times 0.00375. Seventy-five."),
                    (r"75\ll1000\ \Rightarrow\ \text{a very flexible skirt}",
                     "Far below a thousand. A very flexible skirt: a demanding test for the hypothesis."),
                    (r"4\times2\times4=32\ \text{combinations of }L/D,\ \nu,\ \alpha",
                     "And four lengths, two Poisson's ratios and four profiles make thirty-two combinations.")],
                   kind="worked")
        self.why("Why test with such a flexible skirt?",
                 ["If the springs work when the skirt bends **a lot**, they'll work when it bends a little.",
                  "A stiff skirt would barely bend, and **any** springs calibrated on rigid caissons would pass.",
                  "A hard test is a **convincing** test."])
        self.header("Doherty et al. (2005): the reference results")
        self.tag("thesis")
        ref = bullets(["The comparison is with the **published** flexible-caisson stiffnesses of **Doherty et al. "
                       "(2005)** for the same profiles (thesis Fig. 5.1, Table 5.2).",
                       "First a single check: their **homogeneous undrained clay** example, **L/D = 1, ν = 0.49, "
                       "α = 0** (thesis Table 5.1)."], width_chars=66, size=25)
        for i, ln in enumerate(["The reference results are the published flexible-caisson stiffnesses of Doherty and "
                                "colleagues, 2005, for the same profiles.",
                                "And there's a first, single check: their homogeneous undrained clay example, with L "
                                "over D of one, nu of 0.49 and uniform soil."]):
            self.say(ln, FadeIn(ref[i], shift=RIGHT * 0.2))
        self.check("In soil with G_R = 10 MPa, the same 30 mm skirt on an 8 m caisson would have J =",
                   options=["37.5", "75", "150", "1500"], correct=2,
                   explanation=["J = 2 × (200,000/10) × 0.00375 = 150.",
                                "Halving G_R doubles J: softer soil makes the same skirt relatively stiffer."])
        self.recap(["D = 8 m, d = 30 mm, L/D = 0.25 to 2, steel E = 200 GPa.",
                    "Soil G_R = 20 MPa, ν = 0.2 or 0.499, α = 0 to 1: 32 combinations.",
                    "J = 75: a very flexible skirt, a demanding test.",
                    "References: Doherty et al. (2005)."],
                   next_up="What does the bending skirt actually look like?")


# =====================================================================================
class S11_DeflectedShapes(C5Base):
    SECTION = "5.2 What the bending skirt looks like (our mini-model)"

    def construct(self):
        self.hook("Move the lid by one millimetre. How far does the skirt tip move?",
                  ["Time to see the skirt bend. The thesis doesn't show these pictures, so we'll use our mini-model.",
                   "We'll hold the lid and move it in one way at a time, just like the 3D tests of Chapter 3: slide, "
                   "settle, tilt, twist.",
                   "Then we'll ask how far the movement gets down the skirt."])
        self.section("Section 11", "What the bending skirt looks like", "our calculation with the mini-model · "
                     "illustration, not a thesis figure")
        modes = [("slide", "slide (S_y = 1)", ACCENT), ("settle", "settle (S_z = 1)", GREEN),
                 ("tilt", "tilt (Θ_x = 1)", GOLD), ("twist", "twist (Θ_z = 1)", PURPLE)]
        for LD in (1.0, 2.0):
            self.header(f"Our calculation: movement along the skirt, L/D = {LD:g}, ν = 0.49, J = 75")
            self.tag("illustration")
            ax = depth_axes(LD, x_range=(0, 1.0, 0.25), x_length=5.0, y_length=4.0).move_to([-2.2, -0.2, 0])
            A = ax[0]
            self.play(FadeIn(ax), run_time=0.8)
            rig = DashedLine(A.c2p(1, 0), A.c2p(1, -LD), color=MUTED, stroke_width=3)
            rl = T("rigid skirt: 1 everywhere", size=20, color=MUTED).next_to(A.c2p(1, 0), UP, buff=0.15)
            self.play(Create(rig), FadeIn(rl))
            if LD == 1.0:
                self.say("Here's the skirt, depth going down, against the fraction of the lid's movement that reaches "
                         "each depth. A rigid skirt is the dashed line: one, all the way down.")
            legend = VGroup()
            curves = VGroup()
            for k, (md, name, col) in enumerate(modes):
                z, u = pushed(0.49, LD, 75, md)
                pts = [A.c2p(float(np.clip(uu, 0, 1)), -float(zz)) for zz, uu in zip(z, u)]
                c = VMobject(stroke_color=col, stroke_width=5).set_points_smoothly(pts)
                curves.add(c)
                lg = T(f"{name}: tip gets {100 * u[-1]:.0f} %", size=21, color=col).move_to([3.6, 1.6 - 0.6 * k, 0])
                legend.add(lg)
                self.play(Create(c), FadeIn(lg), run_time=1.2)
            if LD == 1.0:
                self.say(f"Settle the lid, green, and the tip still gets {100 * pushed(0.49, 1.0, 75, 'settle')[1][-1]:.0f}"
                         " percent. Stretching a steel tube is hard, just as we predicted.")
                self.say("Slide it, blue: the tip gets about eighty percent. Twist it, purple: about eighty-four. Tilt "
                         "it, gold: about eighty-two percent of the lid's rotation.")
                self.say("So for this squat caisson, the skirt loses a fifth of the movement on its way down in bending "
                         "and twisting, and almost nothing in stretching.")
            else:
                self.say("Now double the skirt length. Look at that! Slide the lid, and the tip gets less than half. "
                         "Tilt it, and the tip rotates only about thirty-seven percent as much as the lid.")
                self.say("Even settling now loses about nine percent. A long, thin skirt really is a flexible thing, and "
                         "the deep soil, where a rigid skirt would push hardest, is hardly being asked to work.")
            self.clear_stage()
        self.header("Our calculation: the skirt sliding, L/D = 2, J = 75 (exaggerated)")
        self.tag("illustration")
        g = ground5(width=13, top=1.8, depth=5.2)
        self.add(g)
        z, u = pushed(0.49, 2.0, 75, "slide")
        Lp = 4.4
        rigid_sh = skirt_line(top=(-3.0, 1.8), L=Lp, width=6, color=MUTED)
        flex_sh = skirt_line(top=(2.6, 1.8), L=Lp, width=6, color=GOLD)
        hd = VGroup(T("rigid skirt", size=24, color=MUTED).move_to([-3.0, 2.6, 0]),
                    T("flexible skirt (J = 75)", size=24, color=GOLD).move_to([2.6, 2.6, 0]))
        self.play(FadeIn(rigid_sh), FadeIn(flex_sh), FadeIn(hd))
        amp = 1.1
        rig2 = skirt_line(top=(-3.0, 1.8), L=Lp, width=6, color=MUTED, shape=lambda t: 1.0, amp=amp)
        fsh = lambda t: float(np.interp(t, z / 2.0, u))  # noqa: E731
        flex2 = skirt_line(top=(2.6, 1.8), L=Lp, width=6, color=GOLD, shape=fsh, amp=amp)
        self.play(Transform(rigid_sh, rig2), Transform(flex_sh, flex2), run_time=2.5)
        self.say("Here's the slide on the long skirt, exaggerated so we can see it. The rigid skirt moves across as "
                 "one piece. The flexible one stays behind at the bottom, like a ruler held at one end and pushed "
                 "through sand.")
        self.why("So which soil does a flexible skirt stop using?",
                 ["The **deep** soil, near the tip.",
                  "That's where a rigid skirt gets its **lever arm** for rocking resistance: force × depth.",
                  "So the stiffness that depends most on the deep soil, **K_M**, should drop the most. Keep that in "
                  "mind for Table 5.1."])
        self.check("For our L/D = 2 caisson at J = 75, which lid movement reaches the tip LEAST?",
                   options=["settle", "slide", "tilt", "twist"], correct=2,
                   explanation=["Tilt: only about 37 % of the lid rotation reaches the tip (our calculation).",
                                "Settling reaches about 91 %: the tube is very stiff axially."])
        self.recap(["Rigid skirt: the whole lid movement reaches every depth.",
                    "L/D = 1, J = 75: the tip gets about 80–84 % in slide, tilt and twist, 96 % in settle.",
                    "L/D = 2: slide less than half, tilt about 37 %, settle about 91 %.",
                    "The deep soil, the rocking lever arm, is used least: expect K_M to drop most."],
                   next_up="The verdict: thesis Table 5.1.")
