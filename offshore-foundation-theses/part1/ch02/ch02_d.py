"""Part I, Chapter 2 (scenes 15-20): discretisation and shape functions (Eqs 2.34-2.39), the element stiffness
and reduced integration (Eqs 2.40-2.43), assembly and Newton-Raphson (Eqs 2.44-2.51, Algorithm 1), return
mapping for LEPP (CPPM), the rigid caisson inside the FE model (Eqs 2.52-2.55) and the chapter summary.

Source: guide pp. 41-49 (thesis Section 2.6, Fig. 2.4, Algorithm 1, Eqs 2.34-2.55; summary and questions).
Note: Pango markup is used for paragraphs, so the characters < > & are avoided in paragraph text."""
from ch02_common import *  # noqa: F401,F403


# =====================================================================================
class S15_Discretisation(C2Base):
    SECTION = "2.6 Steps 2–3: elements and shape functions (Eqs 2.34–2.39)"

    def construct(self):
        self.hook("How can a straight line between two points describe a bending skirt?",
                  ["Here's a puzzle about finite elements.",
                   "A skirt bends into a smooth curve. Yet our elements use straight lines between nodes. How can "
                   "that possibly work?",
                   "Short answer: use lots of short straight lines. Long answer: coming up."])
        self.section("Section 15", "Finite elements, steps 2 and 3", "thesis Fig. 2.4 · Eqs 2.34 to 2.39 · guide pages 41 to 42")
        self.objectives([
            "Describe the mesh: 20 frame and skirt soil elements plus a lumped base element.",
            "Write the linear shape functions and the isoparametric mapping (Eqs 2.34–2.35).",
            "Compute values and gradients inside an element (Eqs 2.36–2.39).",
        ])
        # ---------------- the mesh (thesis Fig. 2.4)
        self.header("2.6 Step 2: discretisation (thesis Fig. 2.4)")
        self.tag("thesis")
        top = np.array([-2.5, 2.6, 0])
        m = 10
        Lv = 4.8
        nodes = VGroup(*[Dot(top + DOWN * Lv * i / m, color=GOLD, radius=0.07) for i in range(m + 1)])
        frame = VGroup(*[Line(nodes[i].get_center(), nodes[i + 1].get_center(), color=STEEL, stroke_width=6) for i in range(m)])
        soil = VGroup(*[spring(nodes[i].get_center() * 0 + top + DOWN * Lv * (i + 0.5) / m,
                               top + DOWN * Lv * (i + 0.5) / m + RIGHT * 1.6, coils=3, width=0.08, color=SOIL) for i in range(m)])
        base = VGroup(spring(nodes[-1].get_center(), nodes[-1].get_center() + DOWN * 0.7, coils=3, width=0.12, color=ORANGE))
        self.play(LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.05), run_time=1.0)
        self.say("Cut the skirt, from zero to L, into m equal two-noded elements. In the thesis, m is 20 unless "
                 "stated otherwise. I've drawn ten so you can see them.", Create(frame))
        lab = bullets(["**frame elements**: the flexible skirt", "**skirt soil elements**: the skirt reactions",
                       "**lumped base element** at the deepest node"], width_chars=34, size=24).move_to([3.2, 1.0, 0])
        self.say("There are two types of two-noded element, sharing the same nodes. Frame elements represent the "
                 "flexible skirt. Skirt soil elements represent the skirt reactions. And a lumped element attached "
                 "to the deepest node represents the base reactions. This is thesis Figure 2.4.",
                 FadeIn(soil), FadeIn(base), FadeIn(lab), run_time=2.5)
        cnt = Tex_(r"m=20\ \Rightarrow\ 21\ \text{nodes}\times6 = 126\ \text{unknowns}", size=36, color=ACCENT).move_to([3.2, -1.4, 0])
        self.say("With m equal to 20, there are 21 nodes with six freedoms each. 126 unknowns in all. A laptop "
                 "solves that in a blink.", Write(cnt))
        self.clear_stage()

        # ---------------- shape functions
        self.header("2.6 Step 3: linear shape functions (Eq 2.34)")
        self.tag("thesis")
        ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1.1, 0.5], x_length=5.5, y_length=3.0, tips=False,
                  axis_config={"color": MUTED}).move_to([-2.8, 0.0, 0])
        xl = Tex_(r"\xi", size=34, color=MUTED).next_to(ax.x_axis, RIGHT)
        n1 = ax.plot(lambda x: 1 - x, color=ACCENT)
        n2 = ax.plot(lambda x: x, color=GOLD)
        l1 = Tex_("N_1=1-\\xi", size=32, color=ACCENT).next_to(ax.c2p(0, 1), UR, buff=0.1)
        l2 = Tex_("N_2=\\xi", size=32, color=GOLD).next_to(ax.c2p(1, 1), UL, buff=0.1)
        self.play(Create(ax), FadeIn(xl))
        e = Tex_(r"s = N_1u_1+N_2u_2", size=40).move_to([3.4, 1.8, 0])
        self.say("Any displacement component inside an element is a straight-line blend of its two nodal values. "
                 "s equals N one u one plus N two u two, where N one is one minus xi and N two is xi. Equation "
                 "2.34.", Create(n1), Create(n2), FadeIn(l1), FadeIn(l2), Write(e))
        xi = Tex_(r"\xi:\ 0\text{ at node 1},\ 1\text{ at node 2}", size=30, color=MUTED).move_to([3.4, 0.9, 0])
        self.say("Xi is the local coordinate: zero at the first node, one at the second. These are the classic "
                 "linear shape functions of Hughes 2000 and Reddy 2015.", FadeIn(xi))
        sum1 = Tex_(r"N_1+N_2=1\ \Rightarrow\ \text{rigid translation reproduced exactly}", size=30, color=GREEN).move_to([3.0, -0.2, 0])
        self.say("Because N one plus N two equals one everywhere, equal nodal values give a constant field. So a "
                 "rigid translation is reproduced exactly. Every good element must pass this test.", FadeIn(sum1))
        iso = Tex_(r"z = N_1z_1+N_2z_2\quad(2.35)", size=34).move_to([3.4, -1.2, 0])
        self.say("And the isoparametric mapping uses the same shape functions to interpolate the depth itself. "
                 "Equation 2.35.", Write(iso))
        self.clear_stage()

        self.board("The gradient with depth", [
            (r"\frac{\partial s}{\partial\xi}=\frac{\partial N_1}{\partial\xi}u_1+\frac{\partial N_2}{\partial\xi}u_2=-u_1+u_2",
             "Differentiate with respect to xi. N one has slope minus one and N two has slope plus one. Equation 2.36."),
            (r"\frac{\partial s}{\partial\xi}=\frac{\partial s}{\partial z}\frac{\partial z}{\partial\xi}=\frac{\partial s}{\partial z}(z_2-z_1)",
             "Chain rule. From Equation 2.35, d z by d xi is z two minus z one, the element length."),
            (r"\frac{\partial s}{\partial z}=\frac{1}{L_e}(-u_1+u_2)",
             "So the gradient with depth is rise over run between the two nodes, constant inside the element. "
             "Equation 2.37."),
            (r"\vec s_{el}=\mathbf N\vec u_{el},\quad \frac{\partial\vec s_{el}}{\partial z}=\frac1{L_e}\mathbf B\vec u_{el},\quad "
             r"\mathbf N=[N_1\mathbf I_6\ \ N_2\mathbf I_6],\ \ \mathbf B=[-\mathbf I_6\ \ \mathbf I_6]",
             "In matrix form, for all six components at once: Equations 2.38 and 2.39. N and B are six by twelve. "
             "Each component is interpolated only from its own nodal values."),
        ], intro="Now the gradient, which the strains need.", kind="derivation", size=34)
        self.board("Worked example: inside the top element (guide p. 42)", [
            (r"L_e = 8/20 = 0.4\ \mathrm m", "With L equal to 8 metres and 20 elements, each is 0.4 metres long."),
            (r"\xi=0.25:\ z=0.75\times0+0.25\times0.4=0.1\ \mathrm m",
             "At xi equals a quarter, the depth is 0.1 metres."),
            (r"s_x=0.75\times2+0.25\times5=2.75\ \mathrm{mm}", "And s x is three quarters of 2 plus a quarter of 5: "
             "2.75 millimetres."),
            (r"\frac{\partial s_x}{\partial z}=\frac{5-2}{0.4}=7.5\ \mathrm{mm/m}", "The gradient is 3 over 0.4: 7.5 "
             "millimetres per metre, everywhere in the element."),
        ], given=[r"z_1=0,\ z_2=0.4\ \mathrm m,\quad s_x^{(1)}=2\ \mathrm{mm},\ s_x^{(2)}=5\ \mathrm{mm}"],
           kind="illustration", intro="Let's put numbers in. The top element, with 2 millimetres at its top node and "
                                      "5 at its bottom node.")
        self.why("Linear rotations? Doesn't a bent beam need curved shape functions?",
                 ["In **Timoshenko** theory, rotation is a **separate unknown**, not the slope of the axis.",
                  "So straight-line interpolation of the rotations is **allowed**.",
                  "An **Euler–Bernoulli** element would need **cubic** interpolation to keep the slope continuous "
                  "(guide p. 42, background).",
                  "And a curve is captured by **many short elements**: that's our opening answer."])
        self.check("At ξ = 0.5 in the example element, what is s_x?",
                   options=["3.5 mm", "2.75 mm", "5 mm", "7.5 mm"], correct=0,
                   explanation=["Halfway: 0.5 × 2 + 0.5 × 5 = 3.5 mm. Linear interpolation gives the average."])
        self.recap(["m = 20 two-noded elements: frame + skirt soil, plus a lumped base element (thesis Fig. 2.4); 126 unknowns.",
                    "Eq 2.34: s = N1 u1 + N2 u2 with N1 = 1 − ξ, N2 = ξ; Eq 2.35 maps depth the same way.",
                    "Eq 2.37: ∂s/∂z = (u2 − u1)/Le, constant in the element.",
                    "Eqs 2.38–2.39: s = N u and ∂s/∂z = B u / Le, with 6×12 matrices N and B."],
                   next_up="Element stiffness, Gauss points, and a pathology called shear locking.")


# =====================================================================================
class S16_ElementStiffness(C2Base):
    SECTION = "2.6 Step 4: element work and stiffness (Eqs 2.40–2.43)"

    def construct(self):
        self.hook("How can using FEWER integration points make an element MORE accurate?",
                  ["This one sounds like cheating.",
                   "Normally, computing an integral more carefully gives a better answer. Here, computing it less "
                   "carefully gives a better answer. How?",
                   "It's called shear locking, and it's a classic finite element trap."])
        self.section("Section 16", "Finite elements, step 4: element stiffness", "thesis Eqs 2.40 to 2.43 · guide pages 42 to 44")
        self.objectives([
            "Read the four blocks of the element stiffness, Eq. 2.40.",
            "Explain how soil reactions are shared between nodes, Eqs 2.41 to 2.43.",
            "Explain Gauss points, shear locking, and why Eq. 2.40 uses one point.",
        ])
        self.tag("thesis")
        self.header("2.6 Eq 2.40: the element stiffness of the skirt")
        e = Tex_(r"\delta W_{\mathrm{caisson}}=L_e\!\int_0^1\delta\vec u_{el}^{\top}\,\mathbf k_{\mathrm{caisson}}\,\vec u_{el}\,d\xi", size=40).move_to([0, 2.4, 0])
        k = Tex_(r"\mathbf k_{\mathrm{caisson}}=\frac{1}{L_e^2}\mathbf B^{\top}\mathbf k_B\mathbf B+\mathbf N^{\top}\mathbf k_N\mathbf N"
                 r"+\frac1{L_e}\mathbf B^{\top}\mathbf k_{BN}\mathbf N+\frac1{L_e}\mathbf N^{\top}\mathbf k_{NB}\mathbf B", size=40, color=GOLD).move_to([0, 1.2, 0])
        self.say("Putting the approximation into Equations 2.29 to 2.33, with d z equal to L e d xi, gives the skirt's "
                 "deformation work in one element, and its stiffness: Equation 2.40.", Write(e), Write(k), run_time=3)
        blocks = VGroup(
            Tex_(r"\mathbf k_B=\mathrm{diag}(G_sA_s\kappa,\ G_sA_s\kappa,\ E_sA_s,\ E_sI_s,\ E_sI_s,\ G_sJ_s)", size=32),
            Tex_(r"\mathbf k_N=\mathrm{diag}(0,\ 0,\ 0,\ G_sA_s\kappa,\ G_sA_s\kappa,\ 0)", size=32),
            Tex_(r"\mathbf k_{BN}:\ -G_sA_s\kappa\ \text{at }(1,5),\ \ +G_sA_s\kappa\ \text{at }(2,4);\qquad \mathbf k_{NB}=\mathbf k_{BN}^{\top}", size=32),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -0.6, 0])
        self.say("k B multiplies the gradient terms: shear from the slope, axial strain, the two curvatures, and "
                 "twist. k N multiplies the rotation part of the shear strain. And k B N and k N B are the cross terms "
                 "from expanding the shear energy.", FadeIn(blocks), run_time=2)
        self.clear_stage()
        self.why("Where does every entry come from?",
                 ["Axial strain, twist and the two curvatures are **gradients only**, so they sit on the diagonal of "
                  "**k_B** with E_sA_s, G_sJ_s and E_sI_s.",
                  "The shear strains **mix gradients and values**: γ_yz = g₂ + s₄ and γ_xz = g₁ − s₅.",
                  "Expanding G_sA_sκ(δγ γ) gives gradient×gradient (**k_B**), value×value (**k_N**) and the cross "
                  "terms (**k_BN, k_NB**).",
                  "Powers of L_e: each gradient brings **1/L_e**, and dz brings **L_e** (guide p. 43)."])
        self.board("Sanity check: the axial part alone", [
            (r"\mathbf B_{\mathrm{axial}}=[-1\ \ 1],\qquad k_B=E_sA_s",
             "Keep only the vertical component s z. B reduces to minus one, plus one."),
            (r"L_e\cdot\frac{1}{L_e^2}\begin{pmatrix}-1\\1\end{pmatrix}E_sA_s\begin{pmatrix}-1&1\end{pmatrix}=\frac{E_sA_s}{L_e}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}",
             "Multiply out, with the L e from d z. And out comes the familiar bar stiffness: E A over L, times 1, "
             "minus 1, minus 1, 1. Exactly what you learned in your first structures course."),
        ], intro="Let's check Equation 2.40 against something you already know.", kind="derivation")

        self.header("2.6 Eqs 2.41–2.43: soil reactions and external tractions")
        self.tag("thesis")
        eqs = VGroup(
            Tex_(r"(\delta W^{\mathrm{skirt}}_{\mathrm{soil}})_{\mathrm{elem}}=L_e\!\int_0^1\delta\vec u_{el}^{\top}\mathbf N^{\top}\vec p^{\,\mathrm{skirt}}\,d\xi\quad(2.41)", size=34),
            Tex_(r"(\delta W^{\mathrm{base}}_{\mathrm{soil}})_{\mathrm{elem}}=\delta\vec u_{\mathrm{base}}^{\top}\,\vec p^{\,\mathrm{base}}\quad(2.42)", size=34),
            Tex_(r"L_e\!\int_0^1\delta\vec s_{el}^{\top}\vec t\,d\xi=L_e\!\int_0^1\delta\vec u_{el}^{\top}\mathbf N^{\top}\vec t\,d\xi\quad(2.43)", size=34),
        ).arrange(DOWN, buff=0.3).move_to([0, 1.6, 0])
        self.say("Putting the approximation into Equations 2.8 and 2.11 gives the soil reaction work per element. "
                 "The base reaction acts directly on the deepest node. And the external tractions follow the same "
                 "pattern.", FadeIn(eqs), run_time=2)
        # share between nodes
        ln = Line([-2.5, -1.4, 0], [2.5, -1.4, 0], color=STEEL, stroke_width=6)
        d1, d2 = Dot([-2.5, -1.4, 0], color=GOLD), Dot([2.5, -1.4, 0], color=GOLD)
        load = VGroup(*[Arrow([x, -0.7, 0], [x, -1.35, 0], buff=0, color=SOIL, stroke_width=3) for x in np.linspace(-2.3, 2.3, 9)])
        self.play(Create(ln), FadeIn(d1), FadeIn(d2), LaggedStart(*[GrowArrow(a) for a in load], lag_ratio=0.05))
        half = VGroup(Arrow([-2.5, -0.4, 0], [-2.5, -1.35, 0], buff=0, color=GOLD, stroke_width=7),
                      Arrow([2.5, -0.4, 0], [2.5, -1.35, 0], buff=0, color=GOLD, stroke_width=7))
        hl = VGroup(Tex_(r"pL_e/2", size=30, color=GOLD).next_to(half[0], LEFT), Tex_(r"pL_e/2", size=30, color=GOLD).next_to(half[1], RIGHT))
        self.say("N transposed shares a spread reaction between the element's two nodes, in proportion to the "
                 "shape functions. A uniform reaction p on an element ends up as p L e over two at each node.",
                 FadeOut(load), GrowArrow(half[0]), GrowArrow(half[1]), FadeIn(hl), run_time=2)
        self.clear_stage()

        # ---------------- Gauss and shear locking
        self.header("2.6 Gauss points and shear locking")
        self.tag("background")
        g = bullets(["**Gauss quadrature** replaces an integral by a weighted sum at chosen points; **two points** "
                     "integrate any **cubic** exactly.",
                     "Soil integrals: **2 Gauss points** per element.",
                     "Eq. 2.40: **1 Gauss point** (reduced integration) to prevent **shear locking** "
                     "(Hughes 2000; Reddy 2015)."], width_chars=62, size=26).move_to(UP * 0.8)
        self.say("These integrals are evaluated numerically, with Gauss quadrature: a weighted sum of the integrand "
                 "at chosen points. Two points integrate any cubic exactly. The soil integrals use two Gauss points "
                 "per element. But Equation 2.40 is the exception. It uses just one, to prevent shear locking.", FadeIn(g))
        self.clear_stage()
        self.header("2.6 Shear locking, drawn")
        self.tag("background")
        ax = Axes(x_range=[0, 1, 0.5], y_range=[-1, 1, 1], x_length=6, y_length=3, tips=False,
                  axis_config={"color": MUTED}).move_to([-2.4, 0.2, 0])
        xi = Tex_(r"\xi", size=30, color=MUTED).next_to(ax.x_axis, RIGHT)
        gam = ax.plot(lambda x: 1.6 * (x - 0.5), color=RED)
        gl = Tex_(r"\gamma=\frac{\partial s_y}{\partial z}+\theta_x", size=30, color=RED).next_to(ax, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xi))
        self.say("Under pure bending, the true shear strain is zero. But with linear s y and linear theta x, the shear "
                 "strain varies linearly along the element. It can't be zero everywhere unless the element stops "
                 "bending.", Create(gam), FadeIn(gl))
        shade = ax.get_area(gam, x_range=[0, 1], color=RED, opacity=0.25)
        t1 = para("**Two points**: samples non-zero γ, stores **spurious shear energy**, so the element resists "
                  "bending far too much: it **locks**.", width_chars=30, size=22).move_to([3.6, 1.0, 0])
        gp2 = VGroup(*[Dot(ax.c2p(x, 1.6 * (x - 0.5)), color=ORANGE, radius=0.09) for x in (0.211, 0.789)])
        self.say("With two Gauss points, the element samples a non-zero shear strain. So it stores spurious shear "
                 "energy and resists bending far too much, more so the more slender it is. It locks.",
                 FadeIn(shade), FadeIn(gp2), FadeIn(t1))
        gp1 = Dot(ax.c2p(0.5, 0), color=GREEN, radius=0.12)
        t2 = para("**One point**, at the midpoint, sees **γ = 0**: bending modes pass freely, and locking disappears.",
                  width_chars=30, size=22).move_to([3.6, -1.2, 0])
        self.say("Sample the shear term at a single point, the element midpoint, and the bending modes pass with zero "
                 "shear strain there. The locking disappears. Fewer points, better answer. That's our hook.",
                 FadeOut(gp2), FadeIn(gp1, scale=2), FadeIn(t2))
        self.clear_stage()
        self.check("Why do the SOIL integrals keep two Gauss points?",
                   options=["They have no shear-locking problem, so full integration is accurate",
                            "Because soil is softer", "To save time"], correct=0,
                   explanation=["Locking comes from the skirt's shear term only. The soil integrals have no such "
                                "constraint, so they're integrated properly with two points."])
        self.recap(["Eq 2.40: k_caisson from k_B (gradients), k_N (rotations), k_BN and k_NB (shear cross terms).",
                    "Axial part reduces to the bar stiffness (EA/Le)[1 −1; −1 1].",
                    "Eqs 2.41–2.43: Nᵀ shares spread reactions to nodes (uniform p gives pLe/2 each).",
                    "2 Gauss points for soil; 1 for Eq 2.40 to stop shear locking."],
                   next_up="Assembling the system, and solving it with Newton–Raphson.")


# =====================================================================================
class S17_AssemblyAndNewton(C2Base):
    SECTION = "2.6 Steps 5–6: assembly and Newton–Raphson (Eqs 2.44–2.51)"

    def construct(self):
        self.hook("Why does a linear elastic model solve in ONE step, while a non-linear one needs to iterate?",
                  ["Two models, same caisson.",
                   "The linear one solves in a single step. The non-linear one needs to go round and round. Why?",
                   "It's all about a Taylor series, and what we throw away."])
        self.section("Section 17", "Assembly and Newton–Raphson", "thesis Eqs 2.44 to 2.51 · Algorithm 1 · guide pages 44 to 46")
        self.objectives([
            "Assemble the element contributions into F_int and F_ext (Eqs 2.44–2.48).",
            "Linearise equilibrium into K_sys Δu = F_res (Eqs 2.49–2.51).",
            "Run Newton–Raphson by hand, and see why the tangent matters.",
        ])
        self.board("Step 5: assembly", [
            (r"\delta\vec u_{\mathrm{base}}^{\top}\vec p^{\,\mathrm{base}}+\sum\delta\vec u_{el}^{\top}L_e\!\int_0^1(\mathbf k_{\mathrm{caisson}}\vec u_{el}+\mathbf N^{\top}\vec p^{\,\mathrm{skirt}})d\xi"
             r"=\sum\delta\vec u_{el}^{\top}L_e\!\int_0^1\mathbf N^{\top}\vec t\,d\xi",
             "Put Equations 2.40 to 2.43 into the weak form and sum over all elements. Equation 2.44."),
            (r"\delta\vec u_{sys}^{\top}\vec F_{int}=\delta\vec u_{sys}^{\top}\vec F_{ext}\iff\delta\vec u_{sys}^{\top}(\vec F_{ext}-\vec F_{int})=0",
             "Collect everything in terms of the virtual displacements of all the nodes. Equation 2.45."),
            (r"\vec F_{int}=\mathbb A\Big(\vec p^{\,\mathrm{base}}+\sum L_e\!\int_0^1\mathbf k_{\mathrm{caisson}}\vec u_{el}+\mathbf N^{\top}\vec p^{\,\mathrm{skirt}}d\xi\Big),\ \ "
             r"\vec F_{ext}=\mathbb A\Big(\sum L_e\!\int_0^1\mathbf N^{\top}\vec t\,d\xi\Big)",
             "The internal and external equivalent nodal forces: Equations 2.46 and 2.47. The blackboard A is the "
             "assembly operator."),
            (r"\vec F_{ext}-\vec F_{int}=\vec 0", "Since this holds for any virtual displacement, internal forces "
             "balance external ones at every node and in every direction. Equation 2.48."),
        ], intro="First, assembly. We add up every element.", kind="derivation", size=30)
        # assembly animation
        self.header("2.6 What the assembly operator does")
        self.tag("illustration")
        cells = VGroup(*[Square(0.55, color=MUTED, stroke_width=2) for _ in range(5)]).arrange(DOWN, buff=0).move_to([2.6, 0.2, 0])
        gl = T("global vector", size=22, color=MUTED).next_to(cells, UP, buff=0.2)
        e1 = VGroup(Square(0.55, color=ACCENT, fill_color=ACCENT, fill_opacity=0.4), Square(0.55, color=ACCENT, fill_color=ACCENT, fill_opacity=0.4)).arrange(DOWN, buff=0).move_to([-3.2, 1.2, 0])
        e2 = VGroup(Square(0.55, color=GOLD, fill_color=GOLD, fill_opacity=0.4), Square(0.55, color=GOLD, fill_color=GOLD, fill_opacity=0.4)).arrange(DOWN, buff=0).move_to([-1.6, 0.65, 0])
        l1 = T("element 1", size=20, color=ACCENT).next_to(e1, UP, buff=0.15)
        l2 = T("element 2", size=20, color=GOLD).next_to(e2, UP, buff=0.15)
        self.play(FadeIn(cells), FadeIn(gl), FadeIn(e1), FadeIn(e2), FadeIn(l1), FadeIn(l2))
        self.say("The assembly operator slots each element's force vector into the global vector, at the positions of "
                 "the element's two nodes.", e1.animate.move_to(cells[0:2].get_center()), run_time=1.5)
        shared = Tex_(r"+", size=40, color=INK).next_to(cells[1], RIGHT, buff=0.2)
        self.say("Neighbouring elements share a node, so their contributions there add up, just as the forces of two "
                 "springs meeting at a joint add.", e2.animate.move_to(cells[1:3].get_center()).set_opacity(0.6), FadeIn(shared), run_time=1.5)
        ext = para("All loads in this thesis act at RP, the **first node**: F_ext is zero everywhere except there, "
                   "where it equals **P**.", width_chars=36, size=22).move_to([-2.4, -1.8, 0])
        self.say("F int collects what the skirt and soil push back with at each node. F ext collects the applied loads. "
                 "And in this thesis all loads act at RP, the first node, so F ext is zero everywhere except there, "
                 "where it equals P.", FadeIn(ext))
        self.clear_stage()

        self.board("Step 6: linearise and solve", [
            (r"\vec F_{res}=\vec F_{ext}-\vec F_{int}:\qquad \vec F^{(j)}_{res}+\Big(\frac{\partial\vec F_{res}}{\partial\vec u_{sys}}\Big)^{(j)}\Delta\vec u_{sys}=\vec 0",
             "The residual is the out-of-balance force. A first-order Taylor expansion around iteration j, with "
             "second-order terms dropped, linearises equilibrium. Equation 2.49."),
            (r"\frac{\partial\vec F_{res}}{\partial\vec u_{sys}}=-\frac{\partial\vec F_{int}}{\partial\vec u_{sys}}",
             "F ext doesn't depend on the displacements, so only F int is differentiated. Equation 2.50."),
            (r"\mathbf K^{(j)}_{sys}\,\Delta\vec u_{sys}=\vec F^{(j)}_{res}",
             "And we get the familiar stiffness times displacement equals force system. Equation 2.51."),
        ], intro="Now we solve. The trick is to straighten out the problem, one step at a time.", kind="derivation")
        self.why("So why does oxCaisson-LE need only one iteration?",
                 ["For **LE**, F_int is **linear** in u_sys, so the Taylor expansion is **exact**: nothing was dropped.",
                  "One solve of Eq. 2.51 gives the **exact** answer.",
                  "For **NLE and LEPP**, F_int is non-linear: the load goes on in **increments**, and Eq. 2.51 is "
                  "solved **iteratively** with **Newton–Raphson** (Algorithm 1)."])
        self.header("2.6 Algorithm 1: Newton–Raphson")
        self.tag("thesis")
        algo = VGroup(*[T(s, size=24, color=c) for s, c in [
            ("1  Add the next load increment to F_ext.", INK),
            ("2  While  max |F_res|  ≥  10⁻⁴ × max |F_ext| :", GOLD),
            ("      a. compute K_sys", INK), ("      b. solve Δu = K_sys⁻¹ F_res", INK),
            ("      c. update u_sys = u_sys + Δu", INK), ("      d. update F_int, then F_res", INK),
            ("3  Repeat until the whole load is on.", INK)]]).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([0, 0.2, 0])
        self.say("Here's the algorithm in words. Add the next load increment. Then, while the largest out-of-balance "
                 "force is still at least one hundredth of a percent of the largest applied force: compute the "
                 "stiffness, solve, update the displacements, update the forces. Repeat until the whole load is on.",
                 LaggedStart(*[FadeIn(a, shift=RIGHT * 0.2) for a in algo], lag_ratio=0.15), run_time=4)
        self.clear_stage()

        # ---------------- NR animation
        self.header("2.6 Worked example: why the right tangent matters (guide pp. 45–46)")
        self.tag("illustration")
        ax = Axes(x_range=[0, 1.6, 0.4], y_range=[0, 80, 20], x_length=6.0, y_length=4.2, tips=False,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 20}).move_to([-2.6, -0.3, 0])
        xl = T("u (mm)", size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.4)
        yl = T("F (kN)", size=20, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        Fi = lambda u: 100 * (1 - np.exp(-u))
        curve = ax.plot(Fi, x_range=[0, 1.6], color=GOLD)
        fext = DashedLine(ax.c2p(0, 50), ax.c2p(1.6, 50), color=RED)
        fl = Tex_(r"F_{ext}=50", size=28, color=RED).next_to(ax.c2p(1.6, 50), UR, buff=0.05)
        cl = Tex_(r"F_{int}=100(1-e^{-u})", size=28, color=GOLD).next_to(ax.c2p(1.2, 70), UP, buff=0.05)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(curve), Create(fext), FadeIn(fl), FadeIn(cl))
        self.say("One spring, F int equals 100 times one minus e to the minus u. Apply 50 kilonewtons. The exact "
                 "answer is u equals log two, 0.693 millimetres.")
        u = 0.0
        tbl = VGroup(T("Newton (true tangent)", size=22, color=ACCENT))
        steps = VGroup()
        for i in range(4):
            r = 50 - Fi(u)
            kt = 100 * np.exp(-u)
            un = u + r / kt
            tl = Line(ax.c2p(u, Fi(u)), ax.c2p(un, 50), color=ACCENT, stroke_width=3)
            vl = DashedLine(ax.c2p(un, 50), ax.c2p(un, Fi(un)), color=ACCENT, stroke_width=2)
            steps.add(VGroup(tl, vl))
            tbl.add(T(f"residual {r:.4g} kN", size=20, color=INK))
            u = un
        tbl.add(T("4 solves  ✓", size=20, color=GREEN))
        tbl.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.6, 1.0, 0])
        self.play(FadeIn(tbl[0]))
        for i in range(4):
            self.play(Create(steps[i]), FadeIn(tbl[i + 1]), run_time=1.0)
        self.say("With the true tangent, 100 e to the minus u, the residuals go 50, 10.7, 0.88, 0.0076, and then about "
                 "a millionth. The criterion of 0.005 kilonewtons is met after 4 solves. The error is roughly squared "
                 "each time. That's quadratic convergence.", FadeIn(tbl[-1]))
        t2 = VGroup(T("Initial stiffness only", size=22, color=PURPLE),
                    T("50, 10.7, 4.5, 2.1, 1.0, 0.5 …", size=20),
                    T("roughly halving: 12 solves", size=20, color=RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.6, -1.6, 0])
        self.say("Keep the initial stiffness of 100 instead, and the residuals go 50, 10.7, 4.5, 2.1, 1.0, 0.5. They "
                 "only halve each time. It needs 12 solves.", FadeIn(t2))
        self.clear_stage()
        self.check("For oxCaisson-LE, how many Newton–Raphson iterations does one load case need?",
                   options=["One", "About four", "About twelve"], correct=0,
                   explanation=["One. F_int is linear, so the Taylor expansion of Eq. 2.49 is exact and the first "
                                "solve lands exactly on equilibrium."])
        self.recap(["Eqs 2.44–2.48: assemble element forces with 𝔸; equilibrium is F_ext − F_int = 0 at every node.",
                    "F_ext is non-zero only at the first node (RP), where it equals P.",
                    "Eqs 2.49–2.51: linearise: K_sys Δu = F_res. LE: one solve.",
                    "Newton–Raphson with the true tangent converges quadratically (4 solves vs 12)."],
                   next_up="Yielding springs inside the loop: return mapping.")


# =====================================================================================
class S18_ReturnMapping(C2Base):
    SECTION = "2.6 Updating LEPP reactions: return mapping"

    def construct(self):
        self.hook("If a trial step throws the reaction outside the yield surface, how do you bring it back?",
                  ["Okay, Newton–Raphson proposes a step. The springs try it elastically, and the reaction lands "
                   "outside the yield surface. Not allowed!",
                   "How do we bring it back?",
                   "We project it home. Let's see the geometry."])
        self.section("Section 18", "Updating the reactions: return mapping", "Section 2.6 · guide page 46")
        self.objectives([
            "Say how LE, NLE and LEPP reactions are updated inside the loop.",
            "Explain the closest point projection method, CPPM, geometrically.",
            "Apply a radial return, and see why convexity and the consistent tangent matter.",
        ])
        self.tag("thesis")
        self.header("2.6 Updating the soil reactions inside the loop")
        bl = bullets(["**LE and NLE**: reactions are **explicit** functions of the displacements: computed directly.",
                      "**LEPP**: reactions must be **integrated incrementally** with the elasto-plastic relations.",
                      "Default: implicit **closest point projection method, CPPM** (Simo and Taylor 1985; Huang and "
                      "Griffiths 2009).",
                      "Alternative: explicit **Runge–Kutta (4,5)** (Dormand and Prince 1980)."],
                     width_chars=62, size=26).move_to(UP * 0.3)
        self.say("How the reactions are updated depends on the spring law. LE and NLE are easy: the reactions are "
                 "explicit functions of the displacements. LEPP is harder. The reactions must be integrated step by "
                 "step. Two algorithms are coded: the implicit closest point projection method, CPPM, used by "
                 "default, and the explicit Runge Kutta four five method.", FadeIn(bl))
        self.clear_stage()

        self.header("2.6 Return mapping, drawn")
        self.tag("background")
        c0 = np.array([-2.4, -0.4, 0])
        R = 2.2
        axes = VGroup(Arrow(c0 + LEFT * 0.4, c0 + RIGHT * 3.4, buff=0, color=MUTED, stroke_width=2),
                      Arrow(c0 + DOWN * 0.4, c0 + UP * 3.4, buff=0, color=MUTED, stroke_width=2))
        lx = Tex_("h_x", size=28, color=MUTED).next_to(axes[0].get_end(), RIGHT, buff=0.05)
        ly = Tex_("h_y", size=28, color=MUTED).next_to(axes[1].get_end(), UP, buff=0.05)
        circ = Arc(radius=R, start_angle=-0.1, angle=PI / 2 + 0.2, arc_center=c0, color=RED, stroke_width=4)
        self.play(FadeIn(axes), FadeIn(lx), FadeIn(ly), Create(circ))
        scale = R / 100
        trial = c0 + scale * np.array([90, 90, 0]) * 1.0
        start = Dot(c0, color=INK)
        tr = Dot(trial, color=PURPLE, radius=0.1)
        arr = Arrow(c0, trial, buff=0, color=PURPLE)
        tl = Tex_(r"\vec p^{\,\mathrm{trial}}=(90,\,90)", size=28, color=PURPLE).next_to(tr, UR, buff=0.05)
        self.say("Step one: elastic prediction. p trial equals the old reaction plus k e times the step. Here, "
                 "starting at the origin, the prediction is 90, 90 kilonewtons per metre.", FadeIn(start), GrowArrow(arr), FadeIn(tr), FadeIn(tl))
        chk = Tex_(r"|\vec p^{\,\mathrm{trial}}|=127.3>100=h_{\mathrm{ult}}", size=30, color=RED).move_to([3.4, 1.8, 0])
        self.say("Step two: check. Its length is 127.3, more than the radius of 100. So the step was plastic, and the "
                 "trial state is outside.", Write(chk))
        ret = c0 + scale * np.array([70.7, 70.7, 0])
        rd = Dot(ret, color=GREEN, radius=0.11)
        rarr = Arrow(trial, ret, buff=0, color=GREEN, stroke_width=5)
        rl = Tex_(r"\vec p_{n+1}=(70.7,\,70.7)", size=28, color=GREEN).move_to([3.4, 0.8, 0])
        self.say("Step three: return. For a circle with k e equal to k times identity, the closest point is straight "
                 "back towards the centre: a radial return. Scale by 100 over 127.3, and land on 70.7, 70.7.",
                 GrowArrow(rarr), FadeIn(rd), Write(rl))
        pl = para("The difference, (19.3, 19.3) divided by k, is the **plastic displacement** of the step, and it "
                  "points along the **outward normal**, as associated flow requires.", width_chars=34, size=22).move_to([3.4, -0.9, 0])
        self.say("The difference, 19.3, 19.3, divided by k, is the plastic displacement of the step. And it points "
                 "along the outward normal, just as associated flow requires.", FadeIn(pl))
        self.clear_stage()
        self.board("CPPM in one equation (background)", [
            (r"\vec p^{\,\mathrm{trial}}=\vec p_n+\mathbf k_e\,\Delta\vec s", "Elastic prediction."),
            (r"f(\vec p^{\,\mathrm{trial}})\le0\ \Rightarrow\ \text{accept: the step was elastic}",
             "If the trial lies inside or on the surface, accept it."),
            (r"\vec p_{n+1}=\vec p^{\,\mathrm{trial}}-\Delta\lambda\,\mathbf k_e\frac{\partial g}{\partial\vec p}\Big|_{n+1},\qquad f(\vec p_{n+1})=0",
             "Otherwise find the new reaction on f equal to zero, with the flow direction evaluated at the end "
             "point. That's why it's called implicit. For associated flow, it's the closest point on the surface, "
             "with distance measured using k e inverse as a weight."),
        ], intro="Here's the general recipe, in three lines.", kind="derivation")
        self.header("2.6 Two practical warnings")
        self.tag("background")
        b1 = self.box("idea", "**Convexity.** Section 8.2 of the thesis explains why later yield surfaces are made "
                      "**convex**: convexity allows efficient implicit algorithms such as CPPM, and instabilities have "
                      "been reported when f is not convex everywhere (Panteghini and Lagioia 2014). (Guide p. 46.)",
                      width_chars=64, size=23)
        b2 = self.box("caution", "**The tangent must match the update.** Newton–Raphson converges quadratically only if "
                      "K_sys is the **exact** derivative of F_int as computed. With a return mapping that is the "
                      "**consistent (algorithmic) tangent** of Simo and Taylor (1985), which differs from k_ep. Using "
                      "k_ep still converges, but more slowly. Chapter 2 does not state which tangent oxCaisson "
                      "assembles. (Guide p. 46.)", width_chars=64, size=23)
        VGroup(b1, b2).arrange(DOWN, buff=0.3).move_to(DOWN * 0.2)
        self.say("Two practical warnings. First, convexity. Later chapters make their yield surfaces convex, because "
                 "convexity allows efficient implicit algorithms like CPPM, and instabilities have been reported "
                 "with non-convex surfaces.", FadeIn(b1))
        self.say("Second, the tangent must match the update. Remember the Newton example: quadratic convergence needs "
                 "the exact derivative of what the program computes. With a return mapping, that's the consistent "
                 "tangent of Simo and Taylor. Using k e p still works, just more slowly. The thesis chapter doesn't "
                 "say which one oxCaisson uses.", FadeIn(b2))
        self.clear_stage()
        self.board("Displacement boundary conditions", [
            (r"\text{row } i\text{ of }\mathbf K_{sys}\ \to\ [0\ \cdots\ 0\ \ 1\ \ 0\ \cdots\ 0]",
             "To prescribe the value of freedom i, set row i of the stiffness to zeros, with one on the diagonal."),
            (r"F_{ext,i}=\text{prescribed},\quad F_{int,i}=\text{current}",
             "Set the i-th entries of F ext and F int to the prescribed value and the current nodal value."),
            (r"\Delta u_i=\text{prescribed}-\text{current}",
             "Then row i of Equation 2.51 simply reads: delta u i equals prescribed minus current. The solver moves "
             "that freedom exactly onto its prescribed value and keeps it there."),
        ], intro="One more practical detail: how to prescribe a displacement instead of a load.", kind="thesis")
        self.check("A trial reaction (60, 80) kN/m is tested against a circle of radius 50. Where does the radial "
                   "return put it?", options=["(30, 40)", "(36, 48)", "(50, 50)", "(60, 80)"], correct=0,
                   explanation=["Its length is 100, twice the radius, so scale by 50/100: (30, 40), on the circle "
                                "and in the same direction."])
        self.recap(["LE, NLE: reactions computed directly; LEPP: integrated incrementally.",
                    "CPPM: elastic prediction, then return to the closest point on f = 0 (radial for a circle).",
                    "Convex yield surfaces keep CPPM stable; the consistent tangent keeps Newton quadratic.",
                    "Prescribed displacements: unit diagonal row, Δu_i = prescribed − current."],
                   next_up="Rigid caisson inside the FE program: does it agree with Eq 2.14?")


# =====================================================================================
class S19_RigidInFE(C2Base):
    SECTION = "2.6 Eqs 2.52–2.55: a rigid caisson inside the FE model"

    def construct(self):
        self.hook("Can one program handle both a rigid and a flexible caisson, and agree with the hand formula?",
                  ["Final technical puzzle of the chapter.",
                   "We built a finite element program for a flexible skirt. Can the same program do a rigid caisson, "
                   "and give exactly the answer of Equation 2.14?",
                   "Yes. And proving it ties the whole chapter together."])
        self.section("Section 19", "A rigid caisson inside the FE model", "thesis Eqs 2.52 to 2.55 · guide page 47")
        self.objectives([
            "Tie every node to RP with the constraint matrix R_sys (Eq. 2.52).",
            "Condense the system to six equations (Eqs 2.53–2.55).",
            "Show that the rigid FE model reproduces Eq. 2.14.",
        ])
        self.tag("thesis")
        self.header("2.6 Eq 2.52: tying every node to RP")
        e = Tex_(r"\vec u_{sys}=\mathbf R_{sys}\,\vec S,\qquad \mathbf R_{sys}=\frac{\partial\vec u_{sys}}{\partial\vec S}=\begin{pmatrix}\mathbf J(z_1)\\ \mathbf J(z_2)\\ \vdots\\ \mathbf J(z_{21})\end{pmatrix}",
                 size=40).move_to([0, 1.2, 0])
        self.say("To model a fully rigid caisson, whose only freedoms are those of RP, rigid body constraints are "
                 "added. All nodal displacements are tied to S through the constraint matrix R sys. Equation 2.52.", Write(e))
        sz = Tex_(r"m=20:\quad \mathbf R_{sys}\ \text{is}\ 126\times6", size=34, color=ACCENT).move_to([0, -1.3, 0])
        self.say("In practice, R sys is the matrix J of Equation 2.3, evaluated at each node depth and stacked. With "
                 "20 elements, it's 126 by 6.", FadeIn(sz))
        self.clear_stage()
        self.board("Condensing to six equations", [
            (r"(\mathbf R_{sys}\delta\vec S)^{\top}(\vec F_{ext}-\vec F_{int})=0\iff\delta\vec S^{\top}\mathbf R_{sys}^{\top}(\vec F_{ext}-\vec F_{int})=0",
             "Apply Equation 2.52 to the virtual displacements and put it into Equation 2.45. Equation 2.53."),
            (r"\mathbf R_{sys}^{\top}(\vec F_{ext}-\vec F_{int})=\vec 0",
             "Since delta S is arbitrary: Equation 2.54. Only six equations remain. The out-of-balance nodal forces, "
             "carried up to RP by R transpose, as J transpose did in Equation 2.13, must vanish."),
            (r"(\mathbf R_{sys}^{\top}\mathbf K_{sys}\mathbf R_{sys})\,\Delta\vec S=\vec F^{\,\mathrm{rigid}}_{res}\quad\Rightarrow\quad \mathbf K^{\mathrm{rigid}}_{sys}\,\Delta\vec S=\vec F^{\,\mathrm{rigid}}_{res}",
             "Linearise as before, with delta u sys equal to R sys delta S. The system stiffness is condensed onto "
             "the six freedoms of RP. Equation 2.55. The rigid problem shrinks to a 6 by 6 system."),
        ], intro="Now put the constraint into the weak form.", kind="derivation", size=34)
        self.why("Why don't the individual nodes have to balance any more?",
                 ["The **rigid caisson transmits forces between nodes**.",
                  "Only the **resultant**, carried up to RP by **R_sysᵀ**, has to vanish.",
                  "That's exactly the **six equilibrium equations** of Eq. 2.13 again (guide p. 47)."])
        self.board("Consistency check: the rigid FE model is Eq 2.14 in disguise", [
            (r"\frac{\partial s_x}{\partial z}-\theta_y=\Theta_y-\Theta_y=0", "A rigid motion strains nothing. With s x "
             "linear in depth and theta y constant, the shear strain is zero. Axial strain, twist and curvature are "
             "zero too."),
            (r"\Rightarrow\ \text{frame elements add nothing to }\mathbf R^{\top}\mathbf K\mathbf R",
             "So the frame elements contribute nothing to the condensed stiffness."),
            (r"\mathbf N\mathbf R_{el}=\mathbf J(z)\ \Rightarrow\ L_e\!\int_0^1\mathbf J^{\top}\mathbf k^{\mathrm{skirt}}\mathbf J\,d\xi\ \ \text{per element}",
             "Because J is linear in z, linear shape functions reproduce it exactly. So each soil element contributes "
             "the integral of J transpose k J over its length."),
            (r"\mathbf K^{\mathrm{rigid}}_{sys}=\mathbf J_{\mathrm{base}}^{\top}\mathbf k^{\mathrm{base}}\mathbf J_{\mathrm{base}}+\int_0^L\mathbf J^{\top}\mathbf k^{\mathrm{skirt}}\mathbf J\,dz\ \ (\text{Gauss})",
             "Plus the base element. The sum is Equation 2.14, evaluated by Gauss quadrature."),
        ], intro="Let's prove the program agrees with the hand formula.", kind="derivation", size=32)
        self.say("So one program covers both the rigid and the flexible caisson, and the rigid answers agree with the "
                 "closed-form integral. That's the answer to our hook.")
        self.check("How big is the system oxCaisson solves for a rigid caisson with m = 20?",
                   options=["6 × 6", "126 × 126", "21 × 21", "12 × 12"], correct=0,
                   explanation=["6 × 6. All 126 nodal freedoms are tied to the six freedoms of RP, so "
                                "R_sysᵀ K_sys R_sys is 6 by 6."])
        self.recap(["Eq 2.52: u_sys = R_sys S, with R_sys = J stacked at each node (126 × 6).",
                    "Eqs 2.53–2.54: R_sysᵀ(F_ext − F_int) = 0: six equations, nodes need not balance.",
                    "Eq 2.55: (R_sysᵀ K_sys R_sys) ΔS = F_res^rigid: a 6 × 6 system.",
                    "Rigid FE = Eq 2.14 evaluated by Gauss quadrature: one program for both cases."],
                   next_up="The chapter summary, and your check questions.")


# =====================================================================================
class S20_Summary(C2Base):
    SECTION = "Chapter 2 summary"

    def construct(self):
        self.hook("Could you rebuild oxCaisson from a blank page now?",
                  ["We made it! That was a big chapter.",
                   "Here's the real test. Could you rebuild oxCaisson's skeleton from a blank page now?",
                   "Let's run through the fourteen key points, and then I'll quiz you."])
        self.section("Summary", "Chapter 2 in fourteen points", "guide pages 48 to 49")
        pts1 = ["Winkler (1867): reaction at a point depends only on the displacement there; regains accuracy by "
                "calibrating against 3DFE.",
                "RP = centre of lid base, z down, right-hand rule; S and P work-conjugate; p positive opposite to s.",
                "Skirt reactions: tractions around the outer perimeter (Eq 2.1); base: over the area incl. plug (Eq 2.2).",
                "Rigid caisson: s = J S (Eq 2.3), identity plus +z and −z from ω × [0, 0, z].",
                "Virtual work: P = J_baseᵀ p_base + ∫ Jᵀ p_skirt dz (Eqs 2.4–2.13).",
                "Stiffness: K = J_baseᵀ k_base J_base + ∫ Jᵀ k J dz (Eq 2.14): a 1D integral solving a 3D problem.",
                "LE (Ch 3) linear; NLE (Ch 6) path-independent; neither gives failure interaction or permanent movement."]
        pts2 = ["Elasto-plastic: yield surface f, flow rule, consistency ⇒ δλ (Eq 2.23) and k_ep (Eqs 2.26–2.27). "
                "LEPP is Ch 9.",
                "FE starts from the weak form (Eq 2.28); axial, torsion, bending, shear (Eqs 2.29–2.33; Timoshenko).",
                "Mesh: 20 two-noded elements + base element; linear shape functions (Eqs 2.34–2.39).",
                "Element stiffness from k_B, k_N, k_BN, k_NB (Eq 2.40); one Gauss point to stop shear locking.",
                "Assembly: F_ext = F_int (Eq 2.48); Newton–Raphson K_sys Δu = F_res (Eq 2.51); LE needs one iteration.",
                "LEPP reactions by CPPM (default) or Runge–Kutta (4,5).",
                "Rigid caisson: u_sys = R_sys S ⇒ 6 × 6 system with R_sysᵀ K_sys R_sys (Eqs 2.52–2.55)."]
        for k, pts in enumerate((pts1, pts2)):
            self.header(f"Chapter 2 summary ({k + 1} of 2)")
            self.tag("thesis")
            lst = VGroup(*[para(f"**{7 * k + i + 1}.** {p}", width_chars=80, size=21) for i, p in enumerate(pts)])
            lst.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(DOWN * 0.2)
            if lst.height > 5.6:
                lst.scale_to_fit_height(5.6)
            self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in lst], lag_ratio=0.12), run_time=2.5)
            for i, p in enumerate(pts):
                self.say(f"Point {7 * k + i + 1}. " + p.replace("ᵀ", " transpose").replace("∫", "the integral of")
                         .replace("⇒", "so").replace("(Eq", "(Equation").replace("Eqs", "Equations"))
            self.clear_stage()

        qs = [
            ("Why are the slice reactions p counted positive opposite to the slice displacements s?",
             ["So a positive displacement gives a positive reaction: p = k s with positive k, and t·δr is directly "
              "the work done on the soil."]),
            ("Where do the entries z and −z in J come from?",
             ["Translation plus ω × d with d = [0, 0, z]: ω × d = [zΘy, −zΘx, 0], so sx = Sx + zΘy and sy = Sy − zΘx."]),
            ("Why does Eq. 2.13 contain Jᵀ rather than J?",
             ["P·δS = Σ p·J δS = δSᵀ Σ Jᵀ p. J carries movements down; Jᵀ carries reactions back up, adding lever-arm "
              "moments like z h_x to M_y."]),
            ("A uniform horizontal skirt spring k_h over L: find K_HH, K_HM, K_MM.",
             ["K_HH = k_h L, K_HM = k_h L²/2, K_MM = k_h L³/3. The non-zero K_HM is why a horizontal load also "
              "rotates the caisson."]),
            ("What does consistency mean geometrically, and what does k_ep do along the flow direction?",
             ["δp is perpendicular to the outward normal: the reaction slides along f. And k_ep ∂g/∂p = 0: pure "
              "plastic flow, no change in reaction."]),
            ("Why does Eq. 2.40 use one Gauss point, but the soil integrals two?",
             ["Linear displacement and rotation can't give zero shear strain everywhere in bending, so full "
              "integration locks. One midpoint removes it; the soil integrals have no such problem."]),
            ("Why does LE need one iteration, and what tangent makes LEPP converge fast?",
             ["LE: F_int is linear, so Eq. 2.49 is exact. LEPP: quadratic convergence needs the exact derivative "
              "of F_int as computed: the consistent tangent."]),
            ("How does the FE program represent a rigid caisson, and how big is the system?",
             ["u_sys = R_sys S, with J stacked at each node; it solves R_sysᵀ K_sys R_sys ΔS = F_res^rigid: 6 × 6."]),
        ]
        for i, (q, a) in enumerate(qs):
            self.check(f"Question {i + 1}. {q}", explanation=a, think=6)
        self.matters("This skeleton is why oxCaisson is fast enough for design. Every later chapter only supplies "
                     "springs, and the same 6 × 6 solve answers fatigue, serviceability and ultimate checks in about "
                     "a second, instead of hours of 3D finite elements.")
        self.recap(["The 3D caisson became a 1D line of slices with springs, linked to RP by J.",
                    "Virtual work gave equilibrium (Eq 2.13) and stiffness (Eq 2.14).",
                    "Yield surfaces gave elasto-plastic springs (Eqs 2.15–2.27).",
                    "A small FE program handles flexible skirts and non-linear soil (Eqs 2.28–2.55)."],
                   next_up="Chapter 3: calibrating the linear elastic springs of oxCaisson-LE against 3D finite elements.")
