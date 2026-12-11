"""Part I, Chapter 2 (scenes 06-10): the principle of virtual work, the movement of a skirt point
(Eqs 2.4-2.5), the work done on the soil (Eqs 2.6-2.11), equilibrium of the whole caisson (Eqs 2.12-2.13),
the global stiffness K = J^T k J (Def 2.6, Eq 2.14) and the two elastic Winkler models (Sections 2.4.1-2.4.2).

Source: guide pp. 30-36 (thesis Sections 2.2-2.4, Def 2.5-2.6, Eqs 2.4-2.14, Fig. 2.3)."""
from ch02_common import *  # noqa: F401,F403


# =====================================================================================
class S06_VirtualWorkPrimer(C2Base):
    SECTION = "2.3 Virtual work, and how a skirt point moves"

    def construct(self):
        self.hook("Can you find every equilibrium equation of a body without drawing a single free-body diagram?",
                  ["Here's a party trick for engineers.",
                   "Can you write down every equilibrium equation of a body without drawing a single free-body "
                   "diagram?",
                   "You can. It's called virtual work, and it's the engine of this whole chapter."])
        self.section("Section 6", "The principle of virtual work", "Definition 2.5 · Eqs 2.4 and 2.5 · guide pages 30 to 31")
        self.objectives([
            "State the principle of virtual work, and see why it is the same as equilibrium.",
            "Derive Eq. 2.4, the movement of a point on the skirt wall.",
            "State Definition 2.5, a virtual displacement, and write Eq. 2.5.",
        ])
        self.definition("Principle of virtual work",
                        "A body is in equilibrium if, and only if, for every small imagined movement that respects "
                        "its constraints, the work done by the external loads equals the work absorbed internally.",
                        formula=r"\delta W_{\mathrm{ext}} = \delta W_{\mathrm{int}}\quad\text{for every admissible }\delta",
                        note="Guide p. 30. It gives equilibrium equations without free-body diagrams.")
        self.tag("background")
        # ---------------- toy example: a rigid bar held by two springs
        self.header("Background: virtual work on a toy problem")
        bar_top = np.array([-3.0, 2.0, 0])
        bar = Line(bar_top, bar_top + DOWN * 4.0, color=STEEL, stroke_width=10)
        p_arr = Arrow(bar_top + LEFT * 2.0, bar_top, buff=0, color=GOLD, stroke_width=6)
        p_lab = Tex_("P", size=40, color=GOLD).next_to(p_arr, UP, buff=0.05)
        y1, y2 = 1.0, 3.5
        s1 = spring(bar_top + DOWN * y1, bar_top + DOWN * y1 + RIGHT * 2.0, coils=4, width=0.12)
        s2 = spring(bar_top + DOWN * y2, bar_top + DOWN * y2 + RIGHT * 2.0, coils=4, width=0.12)
        f1 = Tex_("f_1", size=34, color=ACCENT).next_to(s1, UP, buff=0.05)
        f2 = Tex_("f_2", size=34, color=ACCENT).next_to(s2, UP, buff=0.05)
        d1 = Tex_("z_1", size=30, color=MUTED).move_to(bar_top + DOWN * y1 + LEFT * 0.5)
        d2 = Tex_("z_2", size=30, color=MUTED).move_to(bar_top + DOWN * y2 + LEFT * 0.5)
        self.play(Create(bar), GrowArrow(p_arr), FadeIn(p_lab), FadeIn(s1), FadeIn(s2), FadeIn(f1), FadeIn(f2),
                  FadeIn(d1), FadeIn(d2))
        self.say("Let's try it on a toy problem first. A rigid bar is pushed at its top by a force P, and held by "
                 "two springs at depths z one and z two, which push back with forces f one and f two.")
        e1 = Tex_(r"\delta u:\quad P\,\delta u = f_1\,\delta u + f_2\,\delta u\ \Rightarrow\ P = f_1+f_2",
                  size=36).move_to([2.6, 1.2, 0])
        self.say("Imagine sliding the whole bar sideways by a tiny amount delta u. The load does work P delta u. "
                 "The springs absorb f one delta u plus f two delta u. Equate them, cancel delta u, and you get "
                 "horizontal force equilibrium.", self.ghost_slide(bar, p_arr), Write(e1), run_time=3)
        e2 = Tex_(r"\delta\theta:\quad 0 = f_1 z_1\,\delta\theta + f_2 z_2\,\delta\theta\ \Rightarrow\ "
                  r"\textstyle\sum f_i z_i = 0", size=36).move_to([2.6, -0.2, 0])
        self.say("Now imagine tilting the bar by a tiny angle about its top. The load at the top doesn't move, so it "
                 "does no work. Each spring moves by its depth times delta theta. And out pops moment equilibrium "
                 "about the top.", Write(e2))
        msg = para("**One imagined movement → one equilibrium equation.** Pick all the independent movements and "
                   "you have all the equations.", width_chars=40, size=24).move_to([2.6, -1.9, 0])
        self.say("So each imagined movement hands you one equilibrium equation. Pick all the independent movements, "
                 "and you get all the equations. For a caisson there are six independent movements, so we'll get "
                 "six equations.", FadeIn(msg))
        self.clear_stage()
        self.why("Why is “external work = internal work for every movement” the same as equilibrium?",
                 ["If every part is in equilibrium, its net force is zero, so net force **times any small movement** "
                  "is zero too.",
                  "Adding this over the body and separating external from internal forces gives **δW_ext = δW_int**.",
                  "Conversely, if the balance holds for **every** admissible movement, choose the movements **one "
                  "component at a time**: each choice returns one equilibrium equation.",
                  "So “for all virtual movements” means “**all six equilibrium equations hold**” (guide p. 30, "
                  "background)."])

        # ---------------- Eq 2.4: a point on the skirt
        self.header("2.3 Eq 2.4: how a point C on the skirt wall moves")
        self.tag("thesis")
        cz = caisson_3d(center=[-3.6, 2.2, 0], D=2.8, L=3.8)
        C = Dot([-2.2, 0.4, 0], color=PURPLE, radius=0.09)
        Cl = T("C", size=26, color=PURPLE, weight=BOLD).next_to(C, RIGHT, buff=0.1)
        pc = Arrow(cz[-1].get_center(), C.get_center(), buff=0, color=PURPLE, stroke_width=3)
        pcl = Tex_(r"\vec{PC}=[x,y,z]^{\top}", size=30, color=PURPLE).next_to(pc, LEFT, buff=0.1).shift(DOWN * 0.4)
        self.play(FadeIn(cz))
        self.say("Take a point C on the outer surface of the skirt. Relative to RP its position is x, y, z. Unlike a "
                 "slice centre, C is off the axis.", FadeIn(C), FadeIn(Cl), GrowArrow(pc), FadeIn(pcl))
        eq = Tex_(r"\vec r = \Delta\vec{OP} + \vec\omega\times\vec{PC} = "
                  r"\begin{pmatrix} S_x + z\Theta_y - y\Theta_z\\ S_y + x\Theta_z - z\Theta_x\\ S_z + y\Theta_x - x\Theta_y\end{pmatrix}",
                  size=38).move_to([2.6, 1.0, 0])
        num = eq_label("2.4").next_to(eq, DOWN, buff=0.15).align_to(eq, RIGHT)
        self.say("Ignoring any deformation of the caisson, C moves by the translation of RP plus the rotation "
                 "acting on its lever arm. Writing out the cross product gives thesis Equation 2.4.", Write(eq), FadeIn(num), run_time=3)
        extra = bullets(["**−yΘz, +xΘz**: twisting carries C **around** the circumference",
                         "**yΘx − xΘy**: tilting lifts one side and lowers the other"],
                        width_chars=40, size=22).move_to([2.6, -1.6, 0])
        self.say("Compared with the slice centre, two new kinds of term appear. The terms with theta z carry C "
                 "around the circumference when the caisson twists. And y theta x minus x theta y lifts one side "
                 "of the slice and lowers the other when it tilts.", FadeIn(extra))
        self.say("These extra movements are exactly what the slice rotations stand for. That's why each slice needs "
                 "rotations as well as translations.")
        self.clear_stage()

        self.definition("Virtual displacement (thesis Definition 2.5)",
                        "Any arbitrary, infinitesimally small change in a point's position that is consistent with "
                        "the constraints on its motion. It only has to be kinematically admissible; it need not be "
                        "related to the real displacement.",
                        formula=r"\delta\vec r = \begin{pmatrix} \delta S_x + z\,\delta\Theta_y - y\,\delta\Theta_z\\"
                                r" \delta S_y + x\,\delta\Theta_z - z\,\delta\Theta_x\\ \delta S_z + y\,\delta\Theta_x - x\,\delta\Theta_y\end{pmatrix}"
                                r"\quad(2.5)",
                        note="Guide p. 31. A virtual δS at RP gives point C the virtual movement of Eq. 2.5.")
        self.why("The real caisson may be flexible. So why are we allowed to imagine it moving rigidly?",
                 ["A virtual movement only has to be **kinematically admissible**: allowed by the supports.",
                  "A flexible caisson **can** also move rigidly; nothing stops it.",
                  "And a virtual displacement **need not be the real one**.",
                  "So Eq. 2.5 holds for **rigid and flexible caissons alike**. This freedom to pick a convenient "
                  "movement is the main power of the method (guide p. 31)."])
        self.check("In the toy bar problem, which imagined movement gives the MOMENT equation?",
                   options=["Sliding the bar sideways", "Tilting the bar about its top", "Stretching the springs only"],
                   correct=1,
                   explanation=["Tilting about the top. The load at the top does no work, and each spring force is "
                                "multiplied by its own lever arm, which is precisely a moment balance."])
        self.recap(["Virtual work: δW_ext = δW_int for every admissible movement ⇔ equilibrium.",
                    "Each independent imagined movement gives one equilibrium equation.",
                    "Eq 2.4: a skirt point moves by RP's translation plus ω × [x, y, z].",
                    "Def 2.5 and Eq 2.5: a virtual rigid movement is admissible for rigid and flexible caissons."],
                   next_up="Adding up the work the caisson does on the soil, ring by ring.")

    def ghost_slide(self, bar, arrow):
        return Succession(AnimationGroup(bar.animate.shift(RIGHT * 0.3), arrow.animate.shift(RIGHT * 0.3)),
                          AnimationGroup(bar.animate.shift(LEFT * 0.3), arrow.animate.shift(LEFT * 0.3)))


# =====================================================================================
class S07_WorkOnSoil(C2Base):
    SECTION = "2.3 Eqs 2.6–2.11: the work done on the soil"

    def construct(self):
        self.hook("When we squash a whole ring of tractions into six numbers, do we lose any of their work?",
                  ["Here's something that should worry you a little.",
                   "In Scene 4 we squashed a whole ring of tractions into just six numbers. Did we throw away "
                   "some of their work?",
                   "Let's count the work carefully, and find out."])
        self.section("Section 7", "The work done on the soil", "thesis Eqs 2.6 to 2.11 · guide pages 31 to 33")
        self.objectives([
            "Write the virtual work on the soil along the skirt, Eq. 2.6.",
            "Regroup it into slice movements, Eq. 2.7, and reduce it to p·δs, Eq. 2.8.",
            "Repeat the steps for the base, Eqs 2.9 to 2.11.",
        ])
        self.board("Work done on the soil along the skirt", [
            (r"\delta W^{\mathrm{skirt}}_{\mathrm{soil}}=\int\vec t\cdot\delta\vec r\,dA=\int_0^L\!\!\oint \vec t\cdot\delta\vec r\,dl\,dz",
             "The work done on the soil by the tractions on the outer skirt is traction times virtual movement, "
             "summed over the outer surface. A small piece of area is dl times dz."),
            (r"=\int_0^L\!\!\oint t_x(\delta S_x+z\delta\Theta_y-y\delta\Theta_z)+t_y(\delta S_y+x\delta\Theta_z-z\delta\Theta_x)"
             r"+t_z(\delta S_z+y\delta\Theta_x-x\delta\Theta_y)\,dl\,dz",
             "Put in Equation 2.5 for delta r. This is thesis Equation 2.6."),
            (r"=\int_0^L\!\!\oint t_x\delta s_x+t_y\delta s_y+t_z\delta s_z+(y t_z)\delta\theta_x+(-x t_z)\delta\theta_y"
             r"+(x t_y-y t_x)\delta\theta_z\,dl\,dz",
             "Now regroup. Using Equation 2.3, delta S x plus z delta theta y is just delta s x, the slice's own "
             "movement, and so on. Then collect every term that multiplies each rotation. This is Equation 2.7."),
            (r"=\int_0^L h_x\delta s_x+h_y\delta s_y+v\,\delta s_z+m_x\delta\theta_x+m_y\delta\theta_y+q\,\delta\theta_z\,dz"
             r"=\int_0^L \vec p^{\,\mathrm{skirt}}\cdot\delta\vec s\,dz",
             "Now the key step. The slice movements depend only on depth, so they are constant around the ring "
             "and come outside the inner integral. What's left inside is exactly Equation 2.1. So the skirt work "
             "is reaction per metre times slice movement, added down the skirt. Equation 2.8."),
        ], intro="Let's count the work, one line at a time.", kind="derivation", size=30)
        self.say("Look at the brackets that appeared: y t z, minus x t z, and x t y minus y t x. They are exactly "
                 "the integrands of Equation 2.1. That's no accident. Equation 2.1 was defined that way on purpose.")
        self.why("Why is t · δr the work done ON the soil, with a plus sign?",
                 ["The traction t is the soil's push on the caisson, counted **positive against the axes**.",
                  "By **Newton's third law**, the caisson pushes the soil with the same force counted **along** the "
                  "axes.",
                  "So **t · δr** is the work the caisson does on the soil, with **no minus sign**: the reversed "
                  "convention pays off again.",
                  "A rigid caisson stores no energy, so **all** the work put in at RP passes through it into the soil "
                  "(guide p. 31, interpretation)."])
        self.header("2.3 In plain words")
        self.tag("thesis")
        b = self.box("idea", "**Packing a ring of tractions into six reactions per slice loses none of their work.** "
                     "The six reactions are the **work-conjugate partners** of the six slice movements, just as P "
                     "pairs with S. This is why the reactions were defined as they were in Eq. 2.1. (Guide p. 32.)",
                     width_chars=64)
        b.move_to(UP * 0.5)
        self.play(FadeIn(b))
        self.say("So, the answer to our opening worry: no, nothing was lost. Packing the ring into six reactions "
                 "keeps all of its work, because the reactions are the work-conjugate partners of the slice "
                 "movements.")
        self.clear_stage()

        # ---------------- base
        self.board("The same steps for the base (z = L)", [
            (r"\delta W^{\mathrm{base}}_{\mathrm{soil}}=\int_A \vec t\cdot\delta\vec r^{\,\mathrm{base}}\,dA",
             "Ignoring any deformation of the caisson or plug, a virtual delta S moves the base cross section, at "
             "depth L, by delta r base. Work is traction times movement over the base area. Equation 2.9 writes it "
             "out with z equal to L."),
            (r"=\int_A t_x\delta s^{\mathrm{b}}_x+t_y\delta s^{\mathrm{b}}_y+t_z\delta s^{\mathrm{b}}_z+(y t_z)\delta\theta^{\mathrm{b}}_x"
             r"+(-x t_z)\delta\theta^{\mathrm{b}}_y+(x t_y-y t_x)\delta\theta^{\mathrm{b}}_z\,dA",
             "Regroup using Equation 2.3 evaluated at z equals L. That's Equation 2.10."),
            (r"\delta W^{\mathrm{base}}_{\mathrm{soil}}=\vec p^{\,\mathrm{base}}\cdot\delta\vec s^{\,\mathrm{base}}",
             "The base movements are constant over the area, so they leave the integral, and Equation 2.2 turns "
             "what remains into the base reactions. Equation 2.11. No integral over depth, because the base is a "
             "single cross section."),
        ], intro="Now the base. Same three moves.", kind="derivation", size=32)
        self.say("Equation 2.11 holds for rigid and flexible caissons, and for rigid or deformable plugs, because "
                 "the virtual movement is admissible in all these cases.")
        self.check("Why could the slice movements δs be taken OUTSIDE the perimeter integral in Eq. 2.8?",
                   options=["Because the slice is rigid in its plane, so δs is the same all round the ring",
                            "Because tractions are small", "Because the soil is elastic"], correct=0,
                   explanation=["The slice movements depend only on depth z, not on where you are around the ring. "
                                "That's the in-plane rigidity assumption of Definition 2.4 doing its job."])
        self.recap(["Eq 2.6: skirt work = ∫∫ t·δr dl dz with δr from Eq 2.5.",
                    "Eq 2.7: regroup into slice movements; the brackets are the integrands of Eq 2.1.",
                    "Eq 2.8: skirt work = ∫ p_skirt·δs dz. Nothing is lost by packing.",
                    "Eqs 2.9–2.11: base work = p_base·δs_base (no depth integral)."],
                   next_up="Balance the books: internal work = external work. Out comes equilibrium.")


# =====================================================================================
class S08_Equilibrium(C2Base):
    SECTION = "2.3 Eqs 2.12–2.13: equilibrium of the whole caisson"

    def construct(self):
        self.hook("Why does a horizontal reaction deep down help to stop the caisson toppling over?",
                  ["Quick intuition check.",
                   "A sideways push from the soil, deep down near the tip. Does it only resist sliding, or does it "
                   "also help stop the caisson toppling?",
                   "The equilibrium equation will tell us, with a lever arm."])
        self.section("Section 8", "Equilibrium of the whole caisson", "thesis Eqs 2.12 and 2.13 · Fig. 2.3 · guide pages 33 to 34")
        self.objectives([
            "Derive Eq. 2.12 from internal work = external work.",
            "Explain the transpose step, and why the bracket must vanish.",
            "Write out the six rows of Eq. 2.13 and use them in an example.",
        ])
        self.board("Balancing the books", [
            (r"\delta W_{\mathrm{int}}=\delta W_{\mathrm{ext}}:\quad \vec p^{\,\mathrm{base}}\cdot\delta\vec s^{\,\mathrm{base}}"
             r"+\int_0^L\vec p^{\,\mathrm{skirt}}\cdot\delta\vec s\,dz=\vec P\cdot\delta\vec S",
             "The internal virtual work is the skirt work plus the base work. The external work is done by the "
             "loads P at RP. Virtual work says they are equal."),
            (r"\vec p\cdot\mathbf J\,\delta\vec S=\vec p^{\top}\mathbf J\,\delta\vec S=\delta\vec S^{\top}\mathbf J^{\top}\vec p",
             "Substitute delta s equals J delta S. A dot product is a scalar, and a scalar equals its own transpose. "
             "So p dot J delta S can be written delta S transpose, J transpose, p."),
            (r"\delta\vec S^{\top}\Big(\mathbf J_{\mathrm{base}}^{\top}\vec p^{\,\mathrm{base}}+\int_0^L\mathbf J^{\top}\vec p^{\,\mathrm{skirt}}dz-\vec P\Big)=\vec 0",
             "The same delta S applies at every depth, so it moves outside the integral, and P joins the bracket "
             "with a minus sign. This is Equation 2.12. J base is J evaluated at z equals L."),
            (r"\vec P=\mathbf J_{\mathrm{base}}^{\top}\vec p^{\,\mathrm{base}}+\int_0^L\mathbf J^{\top}\vec p^{\,\mathrm{skirt}}\,dz",
             "Since delta S is arbitrary, the bracket must be zero. This is Equation 2.13, the equilibrium equation "
             "of the whole model."),
        ], intro="Internal work equals external work. Let's turn that into an equation.", kind="derivation", size=32)
        self.why("Why must the bracket be zero, just because δSᵀ times it is zero?",
                 ["δS is **arbitrary**: we may choose any of the six movements.",
                  "Choose δS = **first unit vector** [1, 0, 0, 0, 0, 0]: only the **first entry** of the bracket "
                  "survives, so it must vanish.",
                  "Then the second unit vector, and so on: **all six entries** vanish.",
                  "Six choices, six equations: exactly the toy-bar trick of Scene 6 (guide p. 33)."])

        # ---------------- six rows
        self.header("2.3 Eq 2.13 written out, row by row")
        self.tag("illustration")
        jtp = Tex_(r"\mathbf J^{\top}\vec p=[\,h_x,\ h_y,\ v,\ m_x - z\,h_y,\ m_y + z\,h_x,\ q\,]^{\top}", size=38, color=GOLD).move_to([0, 2.4, 0])
        self.say("The thesis prints only the matrix form. Let's multiply it out. J transpose times p is h x, h y, v, "
                 "m x minus z h y, m y plus z h x, and q.", Write(jtp))
        rows = VGroup(
            Tex_(r"H_x = h^{\mathrm b}_x+\int_0^L h_x\,dz,\qquad H_y = h^{\mathrm b}_y+\int_0^L h_y\,dz,\qquad V = v^{\mathrm b}+\int_0^L v\,dz", size=32),
            Tex_(r"M_x = m^{\mathrm b}_x - L\,h^{\mathrm b}_y+\int_0^L (m_x - z\,h_y)\,dz", size=32),
            Tex_(r"M_y = m^{\mathrm b}_y + L\,h^{\mathrm b}_x+\int_0^L (m_y + z\,h_x)\,dz", size=32, color=ACCENT),
            Tex_(r"Q = q^{\mathrm b}+\int_0^L q\,dz", size=32),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
        self.say("And the six rows read like this. The forces simply add: the base reaction plus all the skirt "
                 "reactions down the length.", FadeIn(rows[0]))
        self.say("But look at M y. It collects the rocking moments, and also every horizontal reaction times its "
                 "depth. Moment about RP equals moment at the slice, plus force times lever arm. Familiar statics.",
                 FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), run_time=2.5)
        ans = para("So a horizontal reaction **deep down** also resists **overturning**, through its lever arm z.",
                   width_chars=60, size=26).move_to([0, -2.2, 0])
        self.say("So, the answer to our hook: a horizontal reaction deep down also resists overturning, through its "
                 "lever arm z. This is thesis Figure 2.3: the caisson as a line of reference points, with the "
                 "skirt reactions spread along it and the base reactions at its tip.", FadeIn(ans))
        self.clear_stage()

        # ---------------- transported forces animation
        self.header("2.3 Carrying each reaction up to RP")
        self.tag("illustration")
        st = slice_stack(top=(-3.0, 2.4, 0), L=4.2, n=7, w=1.0, springs=False, base=True)
        self.play(FadeIn(st))
        arrs = VGroup()
        for k in range(7):
            y = 2.4 - (0.25 + k * (4.2 - 0.5) / 6)
            arrs.add(Arrow([-1.2, y, 0], [-2.4, y, 0], buff=0, color=ACCENT, stroke_width=4, max_tip_length_to_length_ratio=0.25))
        self.say("Here are the skirt reactions, each pushing back at its own depth.", LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.1))
        top_dot = st[-1]
        moved = VGroup()
        for a in arrs:
            moved.add(Arrow(top_dot.get_center() + RIGHT * 1.0, top_dot.get_center(), buff=0, color=ACCENT,
                            stroke_width=3, max_tip_length_to_length_ratio=0.25))
        curl = Arc(radius=0.5, start_angle=PI / 2, angle=-1.5 * PI, color=GOLD, stroke_width=4).move_to(top_dot.get_center() + UP * 0.05)
        curl.add_tip(tip_length=0.15)
        lbl = Tex_(r"+\ z\,h_x\ \text{(lever arm)}", size=32, color=GOLD).next_to(curl, RIGHT, buff=0.3)
        self.say("Carry each one up to RP. As a force, it just adds. But carried up a lever arm z, it also adds a "
                 "moment z times h x. That's what the J transpose does.",
                 *[TransformFromCopy(a, m) for a, m in zip(arrs, moved)], Create(curl), FadeIn(lbl), run_time=3)
        self.clear_stage()
        self.why("Why does the force map up to RP use J TRANSPOSED?",
                 ["**J** carries the **movement** of RP **down** to a slice.",
                  "Virtual work forces the **force** map back **up** to be **Jᵀ**, so the work is the same counted "
                  "at RP or at the slice.",
                  "Here it reproduces familiar statics: **moment about RP = moment at the slice + force × lever arm** "
                  "(guide p. 34, background)."])
        self.board("Worked example: how much load can these reactions hold? (guide p. 34)", [
            (r"H_x = h^{\mathrm b}_x+\int_0^8 50\,dz = 100 + 400 = 500\ \mathrm{kN}",
             "Horizontal force: the base's 100 plus 50 per metre over 8 metres. 500 kilonewtons."),
            (r"M_y = L\,h^{\mathrm b}_x + \int_0^8 50\,z\,dz = 8\times100 + 50\cdot\tfrac{8^2}{2} = 800+1600",
             "Moment: the base reaction times its lever arm, 8 times 100, plus the integral of 50 z, which is 50 "
             "times 64 over 2, so 1600."),
            (r"M_y = 2400\ \mathrm{kNm}", "Total: 2400 kilonewton metres."),
        ], given=[r"L=8\ \mathrm m,\quad h^{\mathrm{skirt}}_x = 50\ \mathrm{kN/m}\ \text{(uniform)},\quad h^{\mathrm{base}}_x=100\ \mathrm{kN}",
                  r"\text{all other reactions zero}"],
           find=r"H_x,\ M_y", kind="illustration",
           intro="Let's put numbers in. A uniform skirt reaction of 50 kilonewtons per metre, and 100 kilonewtons at "
                 "the base.")
        self.say("So horizontal reactions alone could hold the caisson against 500 kilonewtons of horizontal load "
                 "combined with a 2400 kilonewton metre overturning moment.")
        self.header("2.3 Two further readings of Eq 2.13")
        self.tag("interpretation")
        b = self.box("idea", "**1.** Eq. 2.13 is just the six overall equilibrium equations (force, and moment about "
                     "RP) of the caisson and its plug. **2.** Because the virtual movement was chosen rigid, the "
                     "skirt's own strain energy does no virtual work, so the balance **also holds for a flexible "
                     "caisson**. What fails for a flexible caisson is the next step, the stiffness. (Guide p. 34.)",
                     width_chars=66)
        b.move_to(UP * 0.4)
        self.play(FadeIn(b))
        self.say("Two more readings worth noting. First, Equation 2.13 is just the six overall equilibrium "
                 "equations of the caisson and its plug. Second, because the imagined movement was rigid, the "
                 "skirt's own strain energy does no virtual work. So the balance holds for a flexible caisson too. "
                 "What fails for a flexible caisson is the next step: the stiffness.")
        self.clear_stage()
        self.check("A uniform skirt reaction h_x = 30 kN/m acts over L = 10 m, with no base reaction. What is M_y?",
                   options=["300 kNm", "1500 kNm", "3000 kNm", "0"], correct=1,
                   explanation=["M_y = ∫ 30 z dz from 0 to 10 = 30 × 100 / 2 = 1500 kNm. The resultant 300 kN acts "
                                "at mid-depth, 5 m below RP, and 300 × 5 = 1500."])
        self.recap(["Eq 2.12: δSᵀ( J_baseᵀ p_base + ∫ Jᵀ p_skirt dz − P ) = 0 for every δS.",
                    "Eq 2.13: P = J_baseᵀ p_base + ∫ Jᵀ p_skirt dz: load = base + skirt reactions carried up to RP.",
                    "Row My: my + z hx, so deep horizontal reactions resist overturning (thesis Fig. 2.3).",
                    "Equilibrium also holds for a flexible caisson; the stiffness doesn't."],
                   next_up="How stiff is the whole caisson? The famous J-transpose-k-J.")


# =====================================================================================
class S09_GlobalStiffness(C2Base):
    SECTION = "2.3 Def 2.6 and Eq 2.14: the global stiffness"

    def construct(self):
        self.hook("Push a caisson purely sideways. Why on earth does it also rotate?",
                  ["Try this thought experiment.",
                   "You push a caisson purely sideways, with no moment at all. And yet it rotates. Why?",
                   "The answer is one off-diagonal number in a stiffness matrix."])
        self.section("Section 9", "The global stiffness matrix", "Definition 2.6 · Eq. 2.14 · guide pages 34 to 35")
        self.objectives([
            "State Definition 2.6: global and local tangent stiffness.",
            "Derive Eq. 2.14, K = J_baseᵀ k_base J_base + ∫ Jᵀ k J dz.",
            "Compute K_HH, K_HM and K_MM for a uniform horizontal spring.",
        ])
        self.definition("Global and local stiffness (thesis Definition 2.6)",
                        "The global stiffness matrix K is the instantaneous change in the global loads P per unit "
                        "change in the global displacements S. The local stiffness matrix k is the instantaneous "
                        "change in the local loads p on a cross section per unit change in its local displacements s.",
                        formula=r"\mathbf K = \frac{\partial\vec P}{\partial\vec S},\qquad \mathbf k = \frac{\partial\vec p}{\partial\vec s}",
                        note="Guide p. 34. “Instantaneous” means tangent stiffness: the current slope of the "
                             "load–displacement curve.")
        self.tag("thesis")
        # tangent slope animation
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 4, 1], x_length=6, y_length=4, axis_config={"color": MUTED},
                  tips=False).move_to([-2.2, -0.2, 0])
        xl = Tex_("S", size=30, color=MUTED).next_to(ax.x_axis, RIGHT)
        yl = Tex_("P", size=30, color=MUTED).next_to(ax.y_axis, UP)
        curve = ax.plot(lambda x: 3.6 * (1 - np.exp(-0.7 * x)), x_range=[0, 5], color=GOLD)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(curve))
        xt = ValueTracker(0.4)

        def tangent():
            x0 = xt.get_value()
            y0 = 3.6 * (1 - np.exp(-0.7 * x0))
            m = 3.6 * 0.7 * np.exp(-0.7 * x0)
            p1 = ax.c2p(max(0, x0 - 0.9), y0 - m * min(0.9, x0))
            p2 = ax.c2p(min(5, x0 + 0.9), y0 + m * 0.9)
            return VGroup(Line(p1, p2, color=ACCENT, stroke_width=4), Dot(ax.c2p(x0, y0), color=ACCENT))
        tg = always_redraw(tangent)
        self.add(tg)
        kt = T("tangent stiffness = slope NOW", size=24, color=ACCENT).move_to([3.6, 1.6, 0])
        self.say("Instantaneous means tangent. The stiffness is the slope of the load displacement curve at the "
                 "current state. As the soil goes non-linear, the slope drops.", FadeIn(kt),
                 xt.animate.set_value(3.8), run_time=4)
        ent = para("Entry **K_ij** = change in load i per unit change in displacement j, with the others held "
                   "fixed. **Off-diagonal** entries mean **coupling**.", width_chars=30, size=22).move_to([3.6, -0.6, 0])
        self.say("Entry K i j is the change in load i per unit change in displacement j, with the other "
                 "displacements held fixed. So the off-diagonal entries describe coupling. For example, a "
                 "horizontal load that also produces rotation.", FadeIn(ent))
        self.clear_stage()

        self.board("Deriving Eq 2.14 (rigid caisson)", [
            (r"\mathbf K = \frac{\partial\vec P}{\partial\vec S} = \mathbf J_{\mathrm{base}}^{\top}\frac{\partial\vec p^{\,\mathrm b}}{\partial\vec s^{\,\mathrm b}}"
             r"\frac{\partial\vec s^{\,\mathrm b}}{\partial\vec S}+\int_0^L\mathbf J^{\top}\frac{\partial\vec p}{\partial\vec s}\frac{\partial\vec s}{\partial\vec S}\,dz",
             "Differentiate Equation 2.13 with the chain rule. J depends only on depth, not on S, so it passes "
             "through the derivative unchanged."),
            (r"\frac{\partial\vec s}{\partial\vec S}=\mathbf J\quad\text{(from Eq. 2.3)}",
             "For a rigid caisson, Equation 2.3 says s equals J S, so the derivative of s with respect to S is just J."),
            (r"\mathbf K=\mathbf J_{\mathrm{base}}^{\top}\,\mathbf k^{\mathrm{base}}\,\mathbf J_{\mathrm{base}}+\int_0^L\mathbf J^{\top}\,\mathbf k^{\mathrm{skirt}}\,\mathbf J\,dz",
             "And there it is: Equation 2.14. The global stiffness is J transpose k J, added down the skirt, plus "
             "the same at the base."),
        ], intro="Now let's derive the stiffness. Three lines, and the chain rule does all the work.",
           kind="derivation", size=32)
        units = bullets(["**k_skirt**: per unit skirt length (e.g. kN/m per m = kPa for a horizontal spring)",
                         "**k_base**: concentrated (e.g. kN/m)"], width_chars=60, size=24).move_to(UP * 0.6)
        self.header("2.3 Units, and what Eq 2.14 means")
        self.tag("thesis")
        self.play(FadeIn(units))
        self.say("Units: k skirt is per unit length of skirt, so a horizontal spring is in kilonewtons per metre per "
                 "metre, which is kilopascals. k base is concentrated, in kilonewtons per metre.")
        m = para("oxCaisson gets the global behaviour from a **one-dimensional integral** down the skirt, yet it still "
                 "solves a **3D** soil–caisson problem, because the 3D tractions on each cross section are **packed "
                 "inside** the reactions.", width_chars=60, size=24).move_to(DOWN * 1.4)
        self.say("So oxCaisson gets the global behaviour of the caisson from a one-dimensional integral down the "
                 "skirt. And it still solves a three-dimensional problem, because the 3D tractions on each cross "
                 "section are packed inside the soil reactions.", FadeIn(m))
        self.clear_stage()
        self.why("Why the sandwich “J transposed, k, J”?",
                 ["The elastic energy in a slice's springs is **½ sᵀ k s**.",
                  "With **s = J S** this becomes **½ Sᵀ (Jᵀ k J) S**, so **Jᵀ k J** is the slice's stiffness **as "
                  "seen from RP**.",
                  "The right-hand **J** carries RP's movement **down** to the slice; the left-hand **Jᵀ** carries "
                  "the reaction **back up**.",
                  "Adding these transported stiffnesses is exactly how a structural engineer **assembles element "
                  "stiffnesses** (guide p. 35)."])

        self.board("Worked example: one uniform horizontal spring (guide p. 35)", [
            (r"s_x = S_x + z\,\Theta_y\ \Rightarrow\ \mathbf J^{\top}\mathbf k\mathbf J\big|_{S_x,\Theta_y}=k_h\begin{pmatrix}1 & z\\ z & z^2\end{pmatrix}",
             "Keep only a horizontal skirt spring k h, uniform with depth. Since s x is S x plus z theta y, the "
             "sandwich has, in the S x and theta y block, the entries k h, k h z, k h z, and k h z squared."),
            (r"K_{HH}=\int_0^L k_h\,dz=k_hL,\quad K_{HM}=\int_0^L k_h z\,dz=\frac{k_hL^2}{2},\quad K_{MM}=\int_0^L k_h z^2dz=\frac{k_hL^3}{3}",
             "Integrate down the skirt: K H H is k h L, K H M is k h L squared over 2, and K M M is k h L cubed "
             "over 3."),
            (r"K_{HH}=160\ \mathrm{MN/m},\quad K_{HM}=640\ \mathrm{MN/rad},\quad K_{MM}\approx3.4\ \mathrm{GNm/rad}",
             "With k h equal to 20 megapascals and L equal to 8 metres: 160 meganewtons per metre, 640 meganewtons "
             "per radian, and about 3.4 giganewton metres per radian."),
        ], given=[r"k_h = 20\ \mathrm{MPa},\quad L = 8\ \mathrm m"], find=r"K_{HH},\ K_{HM},\ K_{MM}",
           kind="illustration", intro="Now some numbers that answer our hook.")
        self.header("2.3 Why a sideways push makes it rotate")
        self.tag("illustration")
        kmat = Tex_(r"\begin{pmatrix}H_x\\ M_y\end{pmatrix}=\begin{pmatrix}K_{HH} & K_{HM}\\ K_{HM} & K_{MM}\end{pmatrix}"
                    r"\begin{pmatrix}S_x\\ \Theta_y\end{pmatrix}", size=40).move_to([0, 1.8, 0])
        self.play(Write(kmat))
        self.say("Here's the two by two block. With a pure horizontal load, M y is zero. But K H M is not zero. So "
                 "solving the two equations, both S x and theta y come out non-zero. The coupling term is why a pure "
                 "horizontal push makes a caisson rotate.")
        z2 = para("And the **z²** in K_MM shows that **deep springs** resist rotation far more effectively than shallow "
                  "ones.", width_chars=56, size=26).move_to([0, -0.6, 0])
        self.say("And the factor z squared in K M M shows that deep springs resist rotation far more effectively "
                 "than shallow ones. A spring twice as deep counts four times as much against rotation.", FadeIn(z2))
        self.clear_stage()
        self.why("Does Eq. 2.14 work for a flexible caisson?",
                 ["**No.** For a flexible caisson, ∂s/∂S must include the **skirt deformation**, so it is no longer J.",
                  "K is then computed with the **finite element method** of Section 2.6 (Scenes 14 to 19)."])
        self.check("If the skirt length L doubles (same uniform k_h), by what factor does K_MM grow?",
                   options=["2", "4", "8", "16"], correct=2,
                   explanation=["K_MM = k_h L³/3, so doubling L multiplies it by 2³ = 8. That's why longer skirts "
                                "are so effective against rotation."])
        self.recap(["Def 2.6: K = ∂P/∂S and k = ∂p/∂s are tangent stiffnesses.",
                    "Eq 2.14: K = J_baseᵀ k_base J_base + ∫ Jᵀ k_skirt J dz (rigid caisson).",
                    "Jᵀ k J is a slice's stiffness seen from RP; off-diagonal K_HM couples sliding and rotation.",
                    "Uniform k_h: K_HH = k_h L, K_HM = k_h L²/2, K_MM = k_h L³/3."],
                   next_up="The first two spring laws: linear and non-linear elastic.")


# =====================================================================================
class S10_ElasticModels(C2Base):
    SECTION = "2.4 Elastic Winkler models: oxCaisson-LE and -NLE"

    def construct(self):
        self.hook("If you unload an elastic spring, where does it end up?",
                  ["Short one.",
                   "You load an elastic spring, then unload it completely. Where does it end up?",
                   "Back at zero. And that's both the beauty and the weakness of elastic models."])
        self.section("Section 10", "Elastic Winkler models", "Sections 2.4.1 and 2.4.2 · guide pages 35 to 36")
        self.objectives([
            "Describe oxCaisson-LE and oxCaisson-NLE.",
            "Explain what path-independent means, and why it makes a model elastic.",
            "Name the two weaknesses that motivate elasto-plasticity.",
        ])
        self.tag("thesis")
        ax1 = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=4.5, y_length=3.4, tips=False,
                   axis_config={"color": MUTED}).move_to([-3.4, 0.0, 0])
        ax2 = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=4.5, y_length=3.4, tips=False,
                   axis_config={"color": MUTED}).move_to([3.4, 0.0, 0])
        l1 = ax1.plot(lambda x: 0.9 * x, x_range=[0, 4], color=ACCENT)
        l2 = ax2.plot(lambda x: 3.6 * (1 - np.exp(-0.8 * x)), x_range=[0, 4], color=GOLD)
        t1 = T("oxCaisson-LE: p = k s, k constant", size=22, color=ACCENT).next_to(ax1, UP, buff=0.3)
        t2 = T("oxCaisson-NLE: p = p(s), non-linear", size=22, color=GOLD).next_to(ax2, UP, buff=0.3)
        for ax in (ax1, ax2):
            self.add(Tex_("s", size=28, color=MUTED).next_to(ax.x_axis, RIGHT), Tex_("p", size=28, color=MUTED).next_to(ax.y_axis, UP))
        self.play(Create(ax1), Create(ax2), FadeIn(t1), FadeIn(t2))
        self.say("The framework works for any spring law. The thesis first uses two elastic ones.")
        self.say("oxCaisson LE, linear elastic. The reactions are linear functions of the slice displacements, p "
                 "equals k s with constant k, so the whole caisson behaves linear elastically. And K from Equation "
                 "2.14 is then a constant matrix. That's Chapter 3.", Create(l1))
        self.say("oxCaisson NLE, non-linear elastic. The reactions are explicit, path-independent, non-linear "
                 "functions of s. So the caisson behaves non-linear elastically. That's Chapter 6.", Create(l2))
        dot = Dot(ax2.c2p(0, 0), color=RED)
        xt = ValueTracker(0)
        dot.add_updater(lambda d: d.move_to(ax2.c2p(xt.get_value(), 3.6 * (1 - np.exp(-0.8 * xt.get_value())))))
        self.add(dot)
        self.say("Path-independent means the reaction depends only on the current displacement, not on how it got "
                 "there. Load up the curve...", xt.animate.set_value(3.2), run_time=2.5)
        self.say("...and unload, and you come back down the very same curve. No permanent displacement is left "
                 "behind. That's what makes these models elastic.", xt.animate.set_value(0), run_time=2.5)
        dot.clear_updaters()
        self.clear_stage()
        self.why("If elastic springs are so convenient, why does the thesis need anything else?",
                 ["Elastic models **can't easily account for combined loading at failure**: the capacity in one "
                  "direction should drop when another component is large.",
                  "They are **unsuited to cyclic loading**: they can't leave a **permanent displacement**, which is "
                  "exactly what storms do to foundations.",
                  "So the thesis develops an **elasto-plastic** Winkler model, with a **yield surface** on each slice "
                  "(Section 2.5; guide p. 36)."])
        self.header("2.4 Where this leads")
        self.tag("interpretation")
        rows = table([["Model", "Spring law", "Caisson behaves", "Chapter"],
                      ["oxCaisson-LE", "p = k s (constant k)", "linear elastic", "3"],
                      ["oxCaisson-NLE", "p = p(s), path-independent", "non-linear elastic", "6"],
                      ["oxCaisson-LEPP", "elastic inside a yield surface", "elasto-plastic", "9"]],
                     [3.0, 4.2, 3.0, 1.6], size=22)
        self.play(FadeIn(rows))
        self.say("Here's the family. LE in Chapter 3, NLE in Chapter 6, and the elasto-plastic LEPP in Chapter 9. "
                 "All three share the skeleton we just built. Only the springs change.")
        self.clear_stage()
        self.check("A non-linear elastic spring is loaded to s = 5 mm and fully unloaded. What is the permanent "
                   "displacement?", options=["0 mm", "5 mm", "It depends on the loading path"], correct=0,
                   explanation=["Zero. Elastic means path-independent, so unloading retraces the loading curve back "
                                "to zero. Permanent displacement needs plasticity."])
        self.recap(["oxCaisson-LE: p = k s with constant k; K is constant (Chapter 3).",
                    "oxCaisson-NLE: explicit, path-independent non-linear p(s) (Chapter 6).",
                    "Path-independent ⇒ unloading retraces loading ⇒ no permanent displacement.",
                    "Weaknesses: combined-load failure and cyclic loading ⇒ elasto-plastic springs."],
                   next_up="Yield surfaces: a boundary around the allowed reactions.")
