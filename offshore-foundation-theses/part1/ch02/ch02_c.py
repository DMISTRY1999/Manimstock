"""Part I, Chapter 2 (scenes 11-14): yield surfaces (Def 2.7, Eq 2.15), the elastic/plastic split, flow rule
and consistency (Eqs 2.16-2.19), the elasto-plastic stiffness (Eqs 2.20-2.27, LEPP) and the weak form of
the flexible caisson with Timoshenko beam terms (Eqs 2.28-2.33).

Source: guide pp. 36-41 (thesis Sections 2.5-2.6, Def 2.7, Eqs 2.15-2.33).
Note: Pango markup is used for paragraphs, so the characters < > & are avoided in paragraph text."""
from ch02_common import *  # noqa: F401,F403


def circle_axes(center=ORIGIN, r=2.0, unit=2.2):
    """Axes for the (hx, hy) reaction plane with a yield circle of radius r (scene units)."""
    c = np.array(center, dtype=float)
    ax = VGroup(Arrow(c + LEFT * unit * 1.25, c + RIGHT * unit * 1.25, buff=0, color=MUTED, stroke_width=2),
                Arrow(c + DOWN * unit * 1.25, c + UP * unit * 1.25, buff=0, color=MUTED, stroke_width=2))
    lx = Tex_("h_x", size=30, color=MUTED).next_to(ax[0].get_end(), RIGHT, buff=0.08)
    ly = Tex_("h_y", size=30, color=MUTED).next_to(ax[1].get_end(), UP, buff=0.08)
    circ = Circle(radius=r, color=RED, stroke_width=4).move_to(c)
    return VGroup(ax, lx, ly), circ


# =====================================================================================
class S11_YieldSurface(C2Base):
    SECTION = "2.5 Def 2.7: yield surfaces for soil reactions"

    def construct(self):
        self.hook("Push a slice sideways in x and in y at the same time. Can it still carry its full capacity in x?",
                  ["Here's a really practical question.",
                   "A slice can resist a certain maximum sideways push in x. Now push it in x and y at the same time. "
                   "Can it still carry its full capacity in x?",
                   "Elastic springs would say yes. Real soil says no. And a yield surface is how we teach that to "
                   "the model."])
        self.section("Section 11", "Yield surfaces for soil reactions", "Definition 2.7 · Eq. 2.15 · Section 2.5 · guide page 36")
        self.objectives([
            "State Definition 2.7, the yield surface.",
            "Read a yield surface: inside, on it, and outside.",
            "Write Eq. 2.15, the elastic response inside the surface.",
        ])
        self.definition("Yield surface (thesis Definition 2.7)",
                        "In an elasto-plastic Winkler model, a yield surface f is an n-dimensional hypersurface in "
                        "soil-reaction space (n is the number of reaction components, six for 6DoF loading) that "
                        "restricts the allowable reaction states to within it. It represents the ultimate soil "
                        "reactions.", formula=r"f(\vec p) = 0",
                        note="Guide p. 36. Inside: linear elastic. On it: elasto-plastic. Outside: inadmissible.")
        self.tag("thesis")
        self.header("2.5 The same idea, three different spaces")
        tbl = table([["Theory", "Written in terms of"],
                     ["Continuum mechanics", "stresses and strains, σij and εij"],
                     ["Winkler model (this thesis)", "soil reactions and slice displacements, p and s"],
                     ["Macro-element models (Chapter 1)", "global loads and displacements, P and S"]],
                    [5.0, 6.6], size=24)
        self.play(FadeIn(tbl))
        self.say("This is standard elasto-plasticity theory, as used in continuum mechanics. The difference is the "
                 "space it's written in. Continuum mechanics uses stresses and strains. The Winkler model uses soil "
                 "reactions and slice displacements. And most macro-element models of Chapter 1 use global loads "
                 "and displacements.")
        self.clear_stage()

        # ---------------- circle illustration
        self.header("2.5 A yield surface you can see: a circle")
        self.tag("illustration")
        axes, circ = circle_axes(center=[-2.6, -0.2, 0], r=2.0)
        lab = Tex_(r"f=\sqrt{h_x^2+h_y^2}-h_{\mathrm{ult}}=0", size=34, color=RED).move_to([3.2, 2.2, 0])
        self.play(FadeIn(axes), Create(circ), Write(lab))
        self.say("Picture only two reaction components on one slice, h x and h y. The yield surface could be this "
                 "circle: the square root of h x squared plus h y squared equals h ult.")
        c0 = np.array([-2.6, -0.2, 0])
        p1 = Dot(c0 + RIGHT * 2.0, color=GOLD, radius=0.1)
        a1 = Arrow(c0, c0 + RIGHT * 2.0, buff=0, color=GOLD)
        t1 = Tex_(r"h_x=h_{\mathrm{ult}}", size=30, color=GOLD).next_to(p1, DR, buff=0.05)
        self.say("Push in x alone, and the slice can carry h ult.", GrowArrow(a1), FadeIn(p1), FadeIn(t1))
        d = 2.0 / np.sqrt(2)
        p2 = Dot(c0 + d * (RIGHT + UP), color=ACCENT, radius=0.1)
        a2 = Arrow(c0, c0 + d * (RIGHT + UP), buff=0, color=ACCENT)
        proj = DashedLine(c0 + d * (RIGHT + UP), c0 + d * RIGHT, color=ACCENT)
        t2 = Tex_(r"h_x=h_y=\frac{h_{\mathrm{ult}}}{\sqrt2}\approx0.71\,h_{\mathrm{ult}}", size=30, color=ACCENT).move_to([3.2, 0.6, 0])
        self.say("Push equally in x and y, and the circle says each component can only reach h ult over root two. "
                 "About 71 percent. The capacity in x has dropped, because y is busy.",
                 GrowArrow(a2), FadeIn(p2), Create(proj), Write(t2), run_time=2.5)
        msg = para("That's how a yield surface makes the capacity of one component **depend on the others**, which "
                   "elastic springs cannot do.", width_chars=34, size=24).move_to([3.2, -1.2, 0])
        self.say("So that's the answer to our hook. A yield surface makes the capacity of one component depend on "
                 "the others. Elastic springs simply can't do that.", FadeIn(msg))
        self.clear_stage()

        # ---------------- inside / on / outside
        self.header("2.5 Inside, on, and outside")
        self.tag("thesis")
        axes, circ = circle_axes(center=[-2.6, -0.2, 0], r=2.0)
        inside = Circle(radius=2.0, stroke_width=0, fill_color=GREEN, fill_opacity=0.15).move_to([-2.6, -0.2, 0])
        self.play(FadeIn(axes), Create(circ), FadeIn(inside))
        st = VGroup(Tex_(r"f(\vec p) < 0", size=36, color=GREEN), T("inside: elastic", size=24, color=GREEN),
                    Tex_(r"f(\vec p) = 0", size=36, color=RED), T("on it: yielding", size=24, color=RED),
                    Tex_(r"f(\vec p) > 0", size=36, color=MUTED), T("outside: not allowed", size=24, color=MUTED))
        grid = VGroup(*[VGroup(st[2 * i], st[2 * i + 1]).arrange(RIGHT, buff=0.4) for i in range(3)]).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        grid.move_to([3.4, 0.6, 0])
        self.say("By convention, f less than zero is inside: the response is elastic. f equal to zero is on the "
                 "surface: the soil is yielding. And f greater than zero is outside: not allowed.", FadeIn(grid))
        mover = Dot([-2.6, -0.2, 0], color=GOLD, radius=0.11)
        self.add(mover)
        self.play(mover.animate.move_to([-2.6 + 1.0, -0.2 + 0.6, 0]), run_time=1.2)
        self.play(mover.animate.move_to([-2.6 + 2.0 * np.cos(0.55), -0.2 + 2.0 * np.sin(0.55), 0]), run_time=1.2)
        path = Arc(radius=2.0, start_angle=0.55, angle=0.9, arc_center=[-2.6, -0.2, 0])
        self.say("Intuitively, f is the local yield state of the soil. When a slice's reaction reaches f, the soil "
                 "deforms plastically. Further displacement keeps the reaction on f, sliding along it, while "
                 "permanent displacement builds up.", MoveAlongPath(mover, path), run_time=3)
        self.clear_stage()

        self.header("2.5 Eq 2.15: inside the surface")
        self.tag("thesis")
        e = Tex_(r"\delta\vec p = \mathbf k_e\,\delta\vec s", size=56).move_to(UP * 1.0)
        n = eq_label("2.15").next_to(e, RIGHT, buff=0.5)
        self.say("Inside the yield surface, a small change in displacement produces an elastic change in reaction. "
                 "Delta p equals k e delta s. This is Equation 2.15, where k e is the six by six linear elastic "
                 "stiffness matrix of the soil reactions.", Write(e), FadeIn(n))
        self.clear_stage()
        self.check("With the yield circle above, a slice carries h_x = 0.8 h_ult. What is the most h_y it can add "
                   "before yielding?", options=["0.2 h_ult", "0.6 h_ult", "0.8 h_ult", "h_ult"], correct=1,
                   explanation=["On the circle, h_y = √(1 − 0.8²) h_ult = √0.36 h_ult = 0.6 h_ult. A 3-4-5 "
                                "triangle in disguise."])
        self.recap(["Def 2.7: the yield surface f bounds the allowable reactions; it is the ultimate soil reaction.",
                    "f below 0: elastic; f = 0: yielding; f above 0: not allowed.",
                    "A circle in (hx, hy) cuts each component to h_ult/√2 at 45°: capacities interact.",
                    "Eq 2.15: inside the surface, δp = k_e δs."],
                   next_up="On the surface: splitting a step into elastic and plastic parts.")


# =====================================================================================
class S12_FlowAndConsistency(C2Base):
    SECTION = "2.5 Eqs 2.16–2.19: flow rule and consistency"

    def construct(self):
        self.hook("Once the soil is yielding, which way does the permanent movement go?",
                  ["Okay, the slice is on its yield surface and you push it further.",
                   "It moves permanently. But which way? The way you pushed, or somewhere else?",
                   "Surprisingly, the soil decides that, not you. Let's see how."])
        self.section("Section 12", "Flow rule and consistency", "thesis Eqs 2.16 to 2.19 · guide page 37")
        self.objectives([
            "Split a displacement step into elastic and plastic parts (Eqs 2.16, 2.17).",
            "State the flow rule, Eq. 2.18, with the plastic potential g and multiplier δλ.",
            "State the consistency condition, Eq. 2.19, and read it geometrically.",
        ])
        self.board("On the surface: elastic and plastic parts", [
            (r"\delta\vec s = \delta\vec s_e + \delta\vec s_p", "A displacement step splits into an elastic, "
             "recoverable, part and a plastic, permanent, part. Equation 2.16."),
            (r"\delta\vec s_e = \mathbf k_e^{-1}\,\delta\vec p", "The elastic part is whatever the spring needs to "
             "produce the change in reaction: Equation 2.15 run backwards. Equation 2.17."),
            (r"\delta\vec s_p = \delta\lambda\,\frac{\partial g}{\partial\vec p}",
             "And the plastic part follows the flow rule, Equation 2.18. g is the plastic potential, a function "
             "whose gradient sets the direction of plastic flow. Delta lambda, never negative, is the plastic "
             "multiplier, and it sets the size."),
        ], intro="Once the reaction reaches the yield surface, elasto-plastic yielding occurs. Three equations "
                 "describe what happens.", kind="derivation", box_last=True)
        self.header("2.5 The flow rule, drawn")
        self.tag("illustration")
        axes, circ = circle_axes(center=[-2.4, -0.2, 0], r=2.0)
        self.play(FadeIn(axes), Create(circ))
        c0 = np.array([-2.4, -0.2, 0])
        ang = 0.6
        pt = c0 + 2.0 * np.array([np.cos(ang), np.sin(ang), 0])
        dot = Dot(pt, color=GOLD, radius=0.1)
        nrm = Arrow(pt, pt + 1.3 * np.array([np.cos(ang), np.sin(ang), 0]), buff=0, color=PURPLE, stroke_width=5)
        nl = Tex_(r"\frac{\partial g}{\partial\vec p}", size=34, color=PURPLE).next_to(nrm.get_end(), UR, buff=0.05)
        self.say("Here's the slice on its surface. The gradient of g, drawn here as the outward normal, sets the "
                 "direction of the permanent movement.", FadeIn(dot), GrowArrow(nrm), FadeIn(nl))
        pushes = VGroup()
        for a in (0.2, 0.6, 1.0):
            v = np.array([np.cos(a), np.sin(a), 0])
            pushes.add(Arrow(pt, pt + 1.0 * v, buff=0, color=ACCENT, stroke_width=3))
        txt = para("Whatever the step that caused it, the **direction** of plastic flow comes from the **reaction "
                   "state alone**. Only the **size**, δλ, is left open.", width_chars=34, size=24).move_to([3.4, 0.6, 0])
        self.say("And here's the surprise. Whatever the displacement step that caused it, the direction of permanent "
                 "movement comes from the reaction state alone. Only its size is left open. The consistency "
                 "condition will fix that.", LaggedStart(*[GrowArrow(p) for p in pushes], lag_ratio=0.3), FadeIn(txt), run_time=3)
        self.clear_stage()
        self.header("2.5 Background: the Kuhn–Tucker conditions")
        self.tag("background")
        kt = Tex_(r"\delta\lambda\ \ge 0,\qquad f\le 0,\qquad \delta\lambda\,f = 0", size=50).move_to(UP * 1.2)
        expl = bullets(["Inside the surface (f below 0): δλ must be **zero**, so no plastic flow.",
                        "Plastic flow (δλ above 0) needs **f = 0**: only **on** the surface.",
                        "During **unloading** from the surface, δλ = 0 again."], width_chars=56, size=26).move_to(DOWN * 0.8)
        self.say("Textbooks package this as the Kuhn Tucker conditions. Delta lambda is never negative, f is never "
                 "positive, and their product is zero. In words: delta lambda is zero inside the surface and during "
                 "unloading, and positive only during plastic loading.", Write(kt), FadeIn(expl))
        self.clear_stage()

        self.header("2.5 Eq 2.19: staying on the surface")
        self.tag("thesis")
        e = Tex_(r"\delta f = \Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\delta\vec p = 0", size=50).move_to([0, 2.0, 0])
        n = eq_label("2.19").next_to(e, RIGHT, buff=0.4)
        self.say("While yielding, the reaction must stay on the yield surface. For a non-hardening, fixed surface, "
                 "that's enforced by the consistency condition: the change in f is zero. Equation 2.19.", Write(e), FadeIn(n))
        axes, circ = circle_axes(center=[-2.6, -1.0, 0], r=1.5, unit=1.7)
        c0 = np.array([-2.6, -1.0, 0])
        ang = 0.7
        pt = c0 + 1.5 * np.array([np.cos(ang), np.sin(ang), 0])
        nv = Arrow(pt, pt + 1.0 * np.array([np.cos(ang), np.sin(ang), 0]), buff=0, color=PURPLE)
        tv = Arrow(pt, pt + 1.0 * np.array([-np.sin(ang), np.cos(ang), 0]), buff=0, color=GOLD)
        ra = RightAngle(Line(pt, pt + np.array([np.cos(ang), np.sin(ang), 0])), Line(pt, pt + np.array([-np.sin(ang), np.cos(ang), 0])),
                        length=0.2, color=INK)
        self.play(FadeIn(axes), Create(circ), FadeIn(Dot(pt, color=GOLD)))
        geo = para("∂f/∂p is the **outward normal**. Eq. 2.19 says δp is **at right angles** to it: the reaction "
                   "**slides along** the surface and never leaves it.", width_chars=34, size=24).move_to([3.3, -1.0, 0])
        self.say("Geometrically, the gradient of f is the outward normal to the surface, and Equation 2.19 says the "
                 "change in reaction is at right angles to it. So the reaction slides along the surface, and never "
                 "leaves it.", GrowArrow(nv), GrowArrow(tv), Create(ra), FadeIn(geo))
        self.clear_stage()
        self.check("A slice is on its yield surface and the next step points back INSIDE. What is δλ?",
                   options=["Zero: elastic unloading", "Positive: more plastic flow", "Negative"], correct=0,
                   explanation=["Zero. Plastic flow only happens while loading on the surface. Unloading is elastic, "
                                "and δλ can never be negative."])
        self.recap(["Eq 2.16: δs = δs_e + δs_p.",
                    "Eq 2.17: δs_e = k_e⁻¹ δp (elastic part).",
                    "Eq 2.18: δs_p = δλ ∂g/∂p; g sets the direction, δλ ≥ 0 the size.",
                    "Eq 2.19: (∂f/∂p)ᵀ δp = 0: the reaction slides along the surface."],
                   next_up="Putting it together: how stiff is a yielding spring?")


# =====================================================================================
class S13_ElastoPlasticStiffness(C2Base):
    SECTION = "2.5 Eqs 2.20–2.27: the elasto-plastic stiffness"

    def construct(self):
        self.hook("When a spring yields, does it lose ALL of its stiffness?",
                  ["Here's a subtle one.",
                   "When a spring yields, does it go completely floppy, in every direction?",
                   "The answer is a beautiful no. It goes floppy in exactly one direction."])
        self.section("Section 13", "The elasto-plastic stiffness", "thesis Eqs 2.20 to 2.27 · Section 2.5.2 · guide pages 37 to 39")
        self.objectives([
            "Derive the plastic multiplier δλ, Eq. 2.23.",
            "Derive the elasto-plastic stiffness k_ep, Eq. 2.26.",
            "Check what k_ep does, with associated flow (Eq. 2.27) and a worked example.",
        ])
        self.board("Finding the plastic multiplier", [
            (r"\delta\vec s = \mathbf k_e^{-1}\delta\vec p + \delta\lambda\,\frac{\partial g}{\partial\vec p}",
             "Put Equations 2.17 and 2.18 into Equation 2.16. That's Equation 2.20."),
            (r"\Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\mathbf k_e\,\delta\vec s=\Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\delta\vec p"
             r"+\delta\lambda\Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\mathbf k_e\frac{\partial g}{\partial\vec p}",
             "Multiply from the left by the normal transposed times k e. That turns the vector equation into a "
             "scalar one, and makes the consistency term appear. Equation 2.21."),
            (r"\Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\mathbf k_e\,\delta\vec s=\delta\lambda\Big(\frac{\partial f}{\partial\vec p}\Big)^{\!\top}\mathbf k_e\frac{\partial g}{\partial\vec p}",
             "The first term on the right is zero, by consistency, Equation 2.19. That's Equation 2.22."),
            (r"\delta\lambda=\frac{(\partial f/\partial\vec p)^{\top}\,\mathbf k_e\,\delta\vec s}{(\partial f/\partial\vec p)^{\top}\,\mathbf k_e\,(\partial g/\partial\vec p)}",
             "Both sides are scalars now, so divide. The plastic multiplier: Equation 2.23."),
        ], intro="Four lines to find the size of the plastic flow.", kind="derivation", size=34)
        self.why("What does the numerator of δλ mean?",
                 ["**k_e δs** is the reaction change the step **would** cause if it were purely elastic: the trial "
                  "change.",
                  "Its component **along the normal** says how hard the step pushes **outwards**.",
                  "**Positive** numerator: plastic loading. **Negative**: the step points back inside, so it's "
                  "**elastic unloading** with δλ = 0 (guide p. 38)."])
        self.board("The elasto-plastic stiffness", [
            (r"\delta\vec s=\mathbf k_e^{-1}\delta\vec p+\frac{\partial g}{\partial\vec p}\,\frac{(\partial f/\partial\vec p)^{\top}\mathbf k_e\delta\vec s}{(\partial f/\partial\vec p)^{\top}\mathbf k_e(\partial g/\partial\vec p)}",
             "Put delta lambda back into Equation 2.20. Equation 2.24."),
            (r"\mathbf k_e\delta\vec s=\delta\vec p+\frac{\mathbf k_e\frac{\partial g}{\partial\vec p}\big(\frac{\partial f}{\partial\vec p}\big)^{\!\top}\mathbf k_e\,\delta\vec s}"
             r"{(\partial f/\partial\vec p)^{\top}\mathbf k_e(\partial g/\partial\vec p)}",
             "Multiply through by k e. Equation 2.25."),
            (r"\delta\vec p=\Bigg(\mathbf k_e-\frac{\mathbf k_e\frac{\partial g}{\partial\vec p}\big(\frac{\partial f}{\partial\vec p}\big)^{\!\top}\mathbf k_e}"
             r"{\big(\frac{\partial f}{\partial\vec p}\big)^{\!\top}\mathbf k_e\frac{\partial g}{\partial\vec p}}\Bigg)\delta\vec s=\mathbf k_{ep}\,\delta\vec s",
             "And solve for delta p. The bracket is the elasto-plastic stiffness matrix, k e p. Equation 2.26."),
        ], intro="Now substitute back to find the stiffness of a yielding spring.", kind="derivation", size=32)
        self.say("In words: while yielding, the spring is softer than its elastic stiffness. The subtracted term "
                 "removes stiffness in the direction in which the soil is flowing plastically.")

        # ---------------- rank-one checks
        self.header("2.5 What the subtracted term does")
        self.tag("derivation")
        short = Tex_(r"\vec n_f=\frac{\partial f}{\partial\vec p},\ \ \vec n_g=\frac{\partial g}{\partial\vec p}:\qquad "
                     r"\mathbf k_{ep}=\mathbf k_e-\frac{(\mathbf k_e\vec n_g)(\vec n_f^{\top}\mathbf k_e)}{\vec n_f^{\top}\mathbf k_e\vec n_g}",
                     size=38).move_to([0, 2.2, 0])
        self.say("Write n f and n g for the two gradients. Then the subtracted part is a column times a row: a "
                 "rank-one matrix. Two checks follow, one line each.", Write(short))
        c1 = Tex_(r"\mathbf k_{ep}\vec n_g=\mathbf k_e\vec n_g-\mathbf k_e\vec n_g\,\frac{\vec n_f^{\top}\mathbf k_e\vec n_g}{\vec n_f^{\top}\mathbf k_e\vec n_g}=\vec 0",
                  size=36, color=ACCENT).move_to([0, 0.8, 0])
        self.say("First: k e p times n g is zero. A displacement step along the flow direction changes the reaction "
                 "not at all. That's perfect plasticity.", Write(c1))
        c2 = Tex_(r"\vec n_f^{\top}\mathbf k_{ep}=\vec n_f^{\top}\mathbf k_e-\vec n_f^{\top}\mathbf k_e=\vec 0^{\top}",
                  size=36, color=GOLD).move_to([0, -0.4, 0])
        self.say("Second: n f transposed times k e p is zero. Every reaction change is tangent to the surface, so "
                 "consistency holds automatically.", Write(c2))
        c3 = para("In **every other direction** the spring keeps its stiffness.", width_chars=60, size=28).move_to([0, -1.7, 0])
        self.say("And in every other direction, the spring keeps its stiffness. So, the answer to our hook: it goes "
                 "floppy in exactly one direction.", FadeIn(c3))
        self.clear_stage()

        self.board("Worked example: two springs on a circle at 45° (guide p. 39)", [
            (r"\vec n=\tfrac{1}{\sqrt2}[1,\,1]^{\top},\qquad \vec n^{\top}\mathbf k_e\vec n = k",
             "At 45 degrees the normal points along 1, 1 over root two. With k e equal to k times the identity, "
             "n transposed k e n is just k."),
            (r"\mathbf k_{ep}=k\mathbf I_2-k\,\vec n\vec n^{\top}=\frac k2\begin{pmatrix}1&-1\\-1&1\end{pmatrix}",
             "So k e p is k times identity minus k n n transposed: k over two times the matrix 1, minus 1, minus 1, 1."),
            (r"\delta\vec s\propto[1,1]^{\top}\Rightarrow\delta\vec p=\vec 0;\qquad \delta\vec s\propto[1,-1]^{\top}\Rightarrow\delta\vec p=k\,\delta\vec s",
             "A step straight outwards, along 1, 1, gives no change in reaction: the slice just flows. A step "
             "along the circle, 1, minus 1, gives full elastic stiffness."),
            (r"\text{1D: }\ k_{ep}=k-\frac{k\cdot k}{k}=0",
             "And in one dimension the same formula gives k minus k, which is zero: the flat plateau of an "
             "elastic, perfectly plastic spring."),
        ], given=[r"\mathbf k_e = k\,\mathbf I_2,\ \ f:\ \sqrt{h_x^2+h_y^2}=h_{\mathrm{ult}},\ \ g=f,\ \ h_x=h_y=h_{\mathrm{ult}}/\sqrt2"],
           kind="illustration", intro="Let's see it with numbers. Our circle again, with associated flow and a state "
                                      "at 45 degrees.")
        self.header("2.5 Eq 2.27: associated flow")
        self.tag("thesis")
        e = Tex_(r"\mathbf k_{ep}=\mathbf k_e-\frac{\mathbf k_e\frac{\partial f}{\partial\vec p}\big(\frac{\partial f}{\partial\vec p}\big)^{\!\top}\mathbf k_e}"
                 r"{\big(\frac{\partial f}{\partial\vec p}\big)^{\!\top}\mathbf k_e\frac{\partial f}{\partial\vec p}}", size=44).move_to(UP * 1.6)
        n = eq_label("2.27").next_to(e, RIGHT, buff=0.4)
        self.say("With associated flow, g equals f, so plastic flow is normal to the yield surface. Then Equation "
                 "2.26 becomes Equation 2.27.", Write(e), FadeIn(n))
        b = self.box("idea", "**Practical bonus (background):** if k_e is symmetric, the associated k_ep is symmetric "
                     "too, because the subtracted term is k_e n times its own transpose. A non-associated k_ep is "
                     "generally **unsymmetric**, which makes the global system more expensive to solve. (Guide p. 39.)",
                     width_chars=64, size=24)
        b.move_to(DOWN * 1.3)
        self.say("And there's a practical bonus. If k e is symmetric, the associated k e p is symmetric too. A "
                 "non-associated one is generally unsymmetric, and that makes the global system more expensive to "
                 "solve.", FadeIn(b))
        self.clear_stage()
        self.header("2.5 oxCaisson-LEPP")
        self.tag("thesis")
        lp = bullets(["Rigid caisson: global stiffness is again **Eq. 2.14**, with **k_ep** in place of the elastic k.",
                      "**oxCaisson-LEPP** (linear elastic, perfectly plastic; Section 2.5.2) couples linear elastic "
                      "skirt and base reactions with yield surfaces **f_skirt** and **f_base** (Chapter 9).",
                      "**Perfectly plastic**: the surfaces do not harden or soften, exactly the fixed-surface case for "
                      "which Eq. 2.19 was written."], width_chars=64, size=26).move_to(UP * 0.2)
        self.say("For a rigid caisson, the global stiffness is again Equation 2.14, with k e p in place of the "
                 "elastic matrices. And oxCaisson LEPP, linear elastic perfectly plastic, couples linear elastic "
                 "reactions with yield surfaces on the skirt and the base. Perfectly plastic means the surfaces "
                 "don't harden or soften. Chapter 9 builds them.", FadeIn(lp))
        self.clear_stage()
        self.check("For the 45° example, a step δs ∝ [1, 0] (pure x). Which reaction change results?",
                   options=["δp ∝ [1, −1]: it slides along the circle", "δp = 0", "δp = k δs"], correct=0,
                   explanation=["k_ep [1, 0]ᵀ = (k/2)[1, −1]ᵀ. The outward part of the step becomes plastic flow, "
                                "and only the part along the circle produces a reaction change, tangent to the surface."])
        self.recap(["Eq 2.23: δλ = n_fᵀ k_e δs / n_fᵀ k_e n_g (positive numerator ⇒ plastic loading).",
                    "Eq 2.26: k_ep = k_e − (k_e n_g)(n_fᵀ k_e)/(n_fᵀ k_e n_g): a rank-one softening.",
                    "k_ep n_g = 0 (perfect plasticity) and n_fᵀ k_ep = 0 (consistency built in).",
                    "Eq 2.27: associated flow (g = f) keeps k_ep symmetric; LEPP uses it (Chapter 9)."],
                   next_up="When the skirt bends: the weak form and Timoshenko beams.")


# =====================================================================================
class S14_WeakForm(C2Base):
    SECTION = "2.6 Step 1: the weak form (Eqs 2.28–2.33)"

    def construct(self):
        self.hook("A caisson skirt is a steel tube 25 mm thick. Can we just ignore shear deformation?",
                  ["Engineering intuition test.",
                   "A caisson skirt is a thin steel tube. In a beam course you probably ignored shear deformation. "
                   "Can we ignore it here?",
                   "We'll calculate it. And the answer might surprise you."])
        self.section("Section 14", "Finite elements, step 1: the weak form", "thesis Eqs 2.28 to 2.33 · Section 2.6 · guide pages 39 to 41")
        self.objectives([
            "Explain why oxCaisson needs a finite element model.",
            "Write the weak form, Eq. 2.28, and its four parts, Eq. 2.29.",
            "Write the Timoshenko beam terms, Eqs 2.30 to 2.33, and compute them for a real skirt.",
        ])
        self.tag("thesis")
        self.header("2.6 Why a finite element program?")
        why_fe = bullets(["**Flexible skirt**: slices no longer follow RP rigidly, so Eq. 2.3 and Eq. 2.14 fail.",
                          "**Non-linear soil**: springs change stiffness as the caisson moves, so we must iterate.",
                          "The thesis builds a small **1D finite element program** in **six steps**."],
                         width_chars=60, size=28).move_to(UP * 0.4)
        self.say("This section turns the Winkler model into a small one-dimensional finite element program. It's "
                 "needed whenever Equation 2.14 isn't enough: for a flexible skirt, whose slices don't follow RP "
                 "rigidly, and for non-linear soil, whose springs change stiffness as the caisson moves. The thesis "
                 "builds it in six steps.", FadeIn(why_fe))
        steps = VGroup(*[T(s, size=22, color=c) for s, c in
                         [("1 weak form", GOLD), ("2 discretise", MUTED), ("3 approximate", MUTED),
                          ("4 element work", MUTED), ("5 assemble", MUTED), ("6 solve", MUTED)]]).arrange(RIGHT, buff=0.45).move_to(DOWN * 2.4)
        self.play(FadeIn(steps))
        self.clear_stage()

        self.header("2.6 Eq 2.28: the weak form")
        self.tag("thesis")
        e = Tex_(r"\delta W_{\mathrm{caisson}}+\delta W^{\mathrm{skirt}}_{\mathrm{soil}}+\delta W^{\mathrm{base}}_{\mathrm{soil}}=\int_0^L\delta\vec s^{\top}\,\vec t\,dz",
                 size=44).move_to([0, 2.1, 0])
        n = eq_label("2.28").next_to(e, DOWN, buff=0.15).align_to(e, RIGHT)
        self.say("Virtual work for a flexible caisson, ignoring body forces such as self-weight, gives the weak form "
                 "of the model. Equation 2.28.", Write(e), FadeIn(n))
        wh = bullets(["δs: now **any** admissible virtual displacement field along the skirt, not just a rigid one",
                      "δW_caisson: virtual work done by the **deformation of the skirt** (new!)",
                      "t here: **external** surface tractions along the caisson, **not** the soil tractions of Eq. 2.1"],
                     width_chars=64, size=24).move_to([0, 0.1, 0])
        self.say("Three things changed. Delta s can now be any admissible field, not just a rigid one. The skirt can "
                 "deform, so it absorbs virtual work of its own. And careful: t here means external tractions "
                 "applied along the caisson, not the soil tractions of Equation 2.1.", FadeIn(wh))
        self.clear_stage()
        self.why("Why is it called the WEAK form?",
                 ["It states equilibrium in an **averaged, integral** way, rather than as differential equations that "
                  "must hold **point by point** (the **strong form**).",
                  "It needs only **first derivatives** of the displacements.",
                  "So **piecewise straight-line** approximations become usable.",
                  "**Every** finite element method starts from one (guide p. 40)."])

        # ---------------- four deformation modes
        self.header("2.6 Eq 2.29: four ways a tube can deform")
        self.tag("thesis")
        e = Tex_(r"\delta W_{\mathrm{caisson}}=\delta W^{a}+\delta W^{q}+\delta W^{b}+\delta W^{s}", size=44).move_to(UP * 2.4)
        self.play(Write(e), FadeIn(eq_label("2.29").next_to(e, RIGHT, buff=0.3)))
        modes = VGroup()
        names = [("a: axial", "stretch / squash"), ("q: torsion", "twist"), ("b: bending", "curve"), ("s: shear", "slide sections")]
        for i, (a, b) in enumerate(names):
            x = -5.1 + i * 3.4
            tube = Rectangle(width=0.7, height=2.2, color=STEEL, fill_color=STEEL, fill_opacity=0.3).move_to([x, -0.2, 0])
            modes.add(VGroup(tube, T(a, size=22, color=GOLD).next_to(tube, UP, buff=0.2), T(b, size=20, color=MUTED).next_to(tube, DOWN, buff=0.2)))
        self.play(FadeIn(modes))
        tubes = [m[0] for m in modes]
        self.say("The skirt's work splits into the four ways a tube can deform. Axial: stretching or squashing.",
                 tubes[0].animate.stretch(1.25, 1), run_time=1.2)
        self.say("Torsion: twisting.", Rotate(tubes[1], angle=0.25), run_time=1.0)
        bent = tubes[2].copy().apply_function(lambda p: p + np.array([0.35 * ((p[1] + 0.2) / 1.1) ** 2, 0, 0]))
        self.say("Bending.", Transform(tubes[2], bent), run_time=1.0)
        sheared = tubes[3].copy().apply_function(lambda p: p + np.array([0.25 * (p[1] + 0.2), 0, 0]))
        self.say("And shearing: cross sections slide past each other, like a deck of cards.", Transform(tubes[3], sheared), run_time=1.2)
        self.clear_stage()

        self.header("2.6 Timoshenko vs Euler–Bernoulli")
        self.tag("thesis")
        txt = bullets(["The skirt is assumed **linear elastic**.",
                       "**Timoshenko** beam theory: a cross section can **shear as well as bend**, so the slice "
                       "rotation is **not tied** to the slope of the axis.",
                       "**Euler–Bernoulli** (simple) beam theory: rotation = slope, no shear deformation.",
                       "Standard structural theory for the axial and torsional parts."], width_chars=60, size=26).move_to(UP * 0.3)
        self.say("The skirt is assumed linear elastic. Timoshenko beam theory describes its bending and shearing. "
                 "Unlike simple Euler Bernoulli theory, it lets a cross section shear as well as bend, so the slice "
                 "rotation isn't tied to the slope of the axis. Shear matters most for short, stocky members, like "
                 "a caisson skirt.", FadeIn(txt))
        self.clear_stage()

        self.header("2.6 Eqs 2.30–2.33: virtual strain × stiffness × real strain")
        self.tag("thesis")
        eqs = VGroup(
            Tex_(r"\delta W^{a}=\int_0^L\Big(\frac{\partial\delta s_z}{\partial z}\Big)E_sA_s\,\frac{\partial s_z}{\partial z}\,dz", size=34),
            Tex_(r"\delta W^{q}=\int_0^L\Big(\frac{\partial\delta\theta_z}{\partial z}\Big)G_sJ_s\,\frac{\partial\theta_z}{\partial z}\,dz", size=34),
            Tex_(r"\delta W^{b}=\int_0^L\Big(\frac{\partial\delta\theta_x}{\partial z}\Big)E_sI_s\,\frac{\partial\theta_x}{\partial z}\,dz", size=34),
            Tex_(r"\delta W^{s}=\int_0^L\Big(\frac{\partial\delta s_y}{\partial z}+\delta\theta_x\Big)G_sA_s\kappa\Big(\frac{\partial s_y}{\partial z}+\theta_x\Big)dz", size=34, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([-0.6, 0.9, 0])
        labs = VGroup(*[eq_label(f"2.{k}") for k in (30, 31, 32, 33)])
        for l, q in zip(labs, eqs):
            l.next_to(q, RIGHT, buff=0.3)
        self.say("Each term is virtual strain, times stiffness, times real strain, summed down the skirt. Axial strain "
                 "with E A. Twist per metre with G J. Bending curvature with E I. And the shear strain with kappa G "
                 "A. Equations 2.30 to 2.33.", LaggedStart(*[Write(q) for q in eqs], lag_ratio=0.3), FadeIn(labs), run_time=4)
        props = Tex_(r"A_s=\pi(R_{\mathrm{ext}}^2-R_{\mathrm{int}}^2),\ \ J_s=\tfrac\pi2(R_{\mathrm{ext}}^4-R_{\mathrm{int}}^4),\ \ "
                     r"I_s=\tfrac\pi4(R_{\mathrm{ext}}^4-R_{\mathrm{int}}^4),\ \ \kappa=\frac{1+\nu}{2+\nu}", size=30, color=ACCENT).move_to([0, -1.4, 0])
        self.say("The ring's area, polar moment, second moment of area, and the Timoshenko shear correction factor, "
                 "kappa, from Hutchinson 2001. J is twice I for any circular section, by the perpendicular axis "
                 "theorem.", Write(props))
        self.clear_stage()
        self.why("Why is the shear strain written as ∂s_y/∂z + θ_x?",
                 ["Shear strain is the part of the slope **not explained** by the slice rotation.",
                  "For a **rigid** rotation, Eq. 2.3 gives s_y = S_y − z Θ_x, so **∂s_y/∂z = −θ_x**.",
                  "Then ∂s_y/∂z + θ_x = **0**: a slice that simply rotates rigidly is **not sheared**, as it should be.",
                  "In the x–z plane use θ_y = −θ_x and s_x = s_y, so the shear strain is **∂s_x/∂z − θ_y** (guide p. 41)."])
        self.board("Worked example: is shear negligible for a real skirt? (guide p. 41)", [
            (r"A_s=0.626\ \mathrm{m^2},\quad I_s=4.98\ \mathrm{m^4},\quad J_s=9.96\ \mathrm{m^4}",
             "The ring has area 0.626 square metres, second moment 4.98 metres to the fourth, and polar moment twice "
             "that."),
            (r"G_s=\frac{E_s}{2(1+\nu)}=80.8\ \mathrm{GPa},\qquad \kappa=\frac{1.3}{2.3}=0.565",
             "The shear modulus is E over 2 times 1 plus nu: 80.8 gigapascals. And kappa is 1.3 over 2.3: 0.565."),
            (r"E_sI_s\approx1.0\times10^9\ \mathrm{kNm^2},\qquad \kappa G_sA_s\approx2.9\times10^7\ \mathrm{kN}",
             "So the bending stiffness is about 10 to the 9 kilonewton square metres, and the shear stiffness about "
             "2.9 times 10 to the 7 kilonewtons."),
            (r"\frac{HL/(\kappa G_sA_s)}{HL^3/(3E_sI_s)}=\frac{3E_sI_s}{\kappa G_sA_s L^2}\approx1.7",
             "For an 8 metre cantilever of this tube, shear deflection divided by bending deflection is 3 E I over "
             "kappa G A L squared: about 1.7."),
        ], given=[r"R_{\mathrm{ext}}=4\ \mathrm m,\ \ t=25\ \mathrm{mm},\ \ E_s=210\ \mathrm{GPa},\ \ \nu=0.3,\ \ L=8\ \mathrm m"],
           find=r"\text{shear vs bending deflection}", kind="illustration",
           intro="Let's answer our hook. A steel skirt, 4 metre outer radius, 25 millimetre wall.")
        self.say("The shear deflection is bigger than the bending deflection! So shear certainly cannot be ignored. "
                 "That's why the thesis uses Timoshenko beams. A short, fat tube is not a slender beam.")
        self.check("For a rigid rotation of the skirt, what is the Timoshenko shear strain ∂s_y/∂z + θ_x?",
                   options=["Zero", "θ_x", "−2θ_x"], correct=0,
                   explanation=["Zero. With s_y = S_y − zΘ_x, ∂s_y/∂z = −Θ_x = −θ_x, which cancels θ_x exactly."])
        self.recap(["A 1D FE program is needed for flexible skirts and non-linear soil (six steps).",
                    "Eq 2.28: weak form: δW_caisson + δW_soil^skirt + δW_soil^base = ∫ δsᵀ t dz.",
                    "Eq 2.29: axial + torsion + bending + shear; Eqs 2.30–2.33 are virtual strain × stiffness × strain.",
                    "Real skirt: shear deflection ≈ 1.7 × bending, so Timoshenko is essential."],
                   next_up="Cutting the skirt into elements, and straight-line shape functions.")
