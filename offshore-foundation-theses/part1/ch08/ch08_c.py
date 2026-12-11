"""Part I, Chapter 8 (scenes 12-17): the right class of functions (Definition 8.4, the ellipsoid Eq. 8.12, the
degree table, sums of squares Definition 8.5), SOS-convex polynomials and semidefinite programming, thermodynamic
consistency (Definitions 8.6-8.7, Eqs 8.13-8.18) and the five-step recipe (Eqs 8.19-8.23).

Source: guide pp. 128-134 (thesis Sections 8.5-8.6). Gram-matrix examples, the 0 <= a <= 6 range, the plastic-work
example and the three-row fit are the guide's worked examples, recomputed in ch08_common.py."""
from ch08_common import *  # noqa: F401,F403


# =====================================================================================
class S12_SumsOfSquares(C8Base):
    SECTION = "8.5 The right class: ellipsoids and sums of squares (Eq. 8.12, Definitions 8.4-8.5)"

    def construct(self):
        self.hook("How do you prove a polynomial is never negative, without checking a single number?",
                  ["Write it as a sum of squares. Done.",
                   "A square of a real number can't be negative, so neither can a sum of them.",
                   "It's the oldest trick in the book, and it's the engine of this whole chapter."])
        self.section("Section 12", "Ellipsoids, degrees, and sums of squares",
                     "thesis Section 8.5 · Eq. 8.12 · Definitions 8.4–8.5 · guide pp. 128–129")
        self.header("8.5 · Three wishes (guide p. 128)")
        self.tag("thesis")
        w = table([["Wish", "Polynomials?"], ["(1) globally convex", "the hard part"],
                   ["(2) well-behaved", "automatic"], ["(3) easy to extend to n loads", "automatic: add a variable"]],
                  [5.4, 5.4], size=24)
        self.play(FadeIn(w), run_time=0.8)
        self.say("Ideally a failure envelope formula is globally convex, well behaved, and easy to extend to any "
                 "number of loads. Polynomials give us the last two for free: they're continuous and real valued "
                 "everywhere, their derivatives are polynomials, and adding a load just adds a variable.")
        self.say("The difficulty is wish one: convexity. We need one more definition.")
        self.clear_stage()
        self.definition("Non-negative polynomial (Definition 8.4)",
                        "A polynomial f(x₁, …, xₙ) is non-negative if f(x₁, …, xₙ) ≥ 0 for all (x₁, …, xₙ) in ℝⁿ.",
                        spoken="Definition 8.4. A polynomial is non negative if its value is at least zero for every "
                               "real input.", note="thesis Def. 8.4 · guide p. 128")
        self.header("8.5 · The ellipsoid, Eq. 8.12 (guide p. 128)")
        self.tag("thesis")
        eq = MathTex(r"\vec x^{\top}\mathbf A\,\vec x=1\qquad(8.12)", font_size=52, color=INK).to_edge(UP, buff=1.3)
        self.play(Write(eq), run_time=1.0)
        self.say("A class that meets all three wishes is the ellipsoid, a homogeneous polynomial of degree two. In "
                 "quadratic form, Equation 8.12: x transpose A x equals one, with A a symmetric positive definite n "
                 "by n matrix, and x holding one component per load.")
        pr = MathTex(r"\nabla(\vec x^{\top}\mathbf A\vec x)=2\mathbf A\vec x\ \Rightarrow\ \nabla^2=2\mathbf A"
                     r"\ \ (\text{constant, PD})", font_size=40, color=GREEN).next_to(eq, DOWN, buff=0.5)
        self.say("Its gradient is two A x, so its Hessian is the constant matrix two A, positive definite. Convex "
                 "everywhere, proved by checking ONE constant matrix.", Write(pr))
        ax = plane_axes((-1.6, 1.6, 1), (-1.6, 1.6, 1), 3.6, 3.6, r"\bar V", r"\bar H", numbers=False
                        ).shift(DOWN * 1.6 + LEFT * 3.5)
        th = np.linspace(0, TAU, 160)
        ell = poly_from_points(ax[0], np.c_[np.cos(th), 0.6 * np.sin(th)], color=ACCENT)
        V = np.linspace(0, 1, 101)
        cig = curve(ax[0], np.r_[2 * V - 1, (2 * V - 1)[::-1]], np.r_[1.2 * 4 * V * (1 - V),
                                                                    -1.2 * (4 * V * (1 - V))[::-1]],
                    color=ORANGE, width=3)
        lim = para("…but too **rigid**: no pointed **tips** of a cigar, no **skewed** caisson shapes. Rarely used.",
                   width_chars=36, size=26).shift(RIGHT * 2.6 + DOWN * 1.6)
        self.play(FadeIn(ax), Create(ell), run_time=1.0)
        self.say("It's well behaved and supports any number of loads. Attractive! Yet it's rarely used.",
                 Create(cig), run_time=1.5)
        self.say("Because it isn't expressive enough. An ellipse can't form the pointed tips of a cigar, or the "
                 "skewed shapes of caisson envelopes.", FadeIn(lim))
        self.clear_stage()
        self.header("8.5 · Raise the degree? Convexity gets hard (Ahmadi et al. 2013)")
        self.tag("thesis")
        deg = table([["Degree", "Proving convexity"], ["1", "always convex: Hessian is zero"],
                     ["2", "easy: one constant matrix PSD?"], ["odd ≥ 3", "never convex"],
                     ["even ≥ 4", "NP-hard: no efficient general algorithm known"]], [3.0, 8.8], size=24)
        self.play(FadeIn(deg), run_time=0.8)
        self.say("Intuitively, raising the degree adds expressiveness, just as a higher degree polynomial fits a curve "
                 "better. But proving convexity then becomes hard, as Ahmadi and colleagues, 2013, showed.")
        self.say("Degree one: always convex, the Hessian is zero. Degree two: straightforward. Odd degree, three or "
                 "more: never convex. Even degree, four or more: proving convexity is N P hard, meaning no known "
                 "algorithm decides it efficiently for every polynomial.")
        self.clear_stage()
        self.why("Why can an odd-degree polynomial of degree 3 or more NEVER be convex?",
                 ["Pick a line on which the **top-degree part** doesn't vanish.",
                  "Along it, f is a one-variable polynomial of **odd degree d**.",
                  "Its second derivative has **odd degree d − 2 ≥ 1**: like t or t³,",
                  "so it **turns negative** far out on one side. Not convex (worked in the guide)."],
                 kind="BUT WHY?")
        self.definition("Sum of squares, SOS (Definition 8.5)",
                        "A polynomial f of degree 2m is SOS if it can be written as a sum of squares of polynomials "
                        "g₁, …, g_k of degree m.",
                        formula=r"f(x_1,\dots,x_n)=\sum_{i=1}^{k}g_i(x_1,\dots,x_n)^2",
                        spoken="Fortunately there's a subset of even degree polynomials whose good behaviour is easy "
                               "to certify. Definition 8.5. A polynomial of degree two m is a sum of squares if it "
                               "can be written as a sum of squares of polynomials of degree m. And then it's "
                               "clearly non negative, because the square of a real number is never negative.",
                        note="thesis Def. 8.5 · guide p. 129")
        self.board("SOS ⇔ a PSD Gram matrix (guide p. 129)",
                   [(r"f=\vec y^{\top}\mathbf B\,\vec y,\quad \vec y=[1,x_1,\dots,x_n,x_1x_2,\dots,x_n^m]",
                     "Equivalently, f is S O S exactly when there's a positive semidefinite matrix B, called a Gram "
                     "matrix, with f equal to y transpose B y, where y lists all monomials of degree up to m."),
                    (r"\mathbf B=\mathbf V^{\top}\mathbf V\ \ (\text{Cholesky})",
                     "Why? Factorise B as V transpose V, a Cholesky factorisation."),
                    (r"f=\vec y^{\top}\mathbf V^{\top}\mathbf V\vec y=(\mathbf V\vec y)^{\top}(\mathbf V\vec y)"
                     r"=\|\mathbf V\vec y\|^2",
                     "Then f is V y transpose V y: the squared length of the vector V y."),
                    (r"\text{each entry of }\mathbf V\vec y\text{ is one }g_i",
                     "And a squared length is the sum of the squared entries. Each entry is one polynomial g i. "
                     "There's your sum of squares.")],
                   kind="thesis")
        self.board("Worked example: is x² − 2xy + 2y² ever negative? (guide p. 129)",
                   [(r"\vec y=[x,\ y],\quad \mathbf B=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}",
                     "It's homogeneous of degree two, so the monomial vector x, y is enough. The Gram matrix has "
                     "diagonal one and two, off diagonal minus one."),
                    (r"\mu=0.38,\ 2.62>0\ \Rightarrow\ \text{positive definite}",
                     "Its eigenvalues are 0.38 and 2.62. Positive definite."),
                    (r"\mathbf V=\begin{bmatrix}1&-1\\0&1\end{bmatrix},\quad \mathbf V\vec y=(x-y,\ y)",
                     "Cholesky gives V with rows one, minus one and zero, one. So V y is x minus y, and y."),
                    (r"f=(x-y)^2+y^2\ \ge\ 0",
                     "So f equals x minus y squared plus y squared. Never negative. Proof complete, no numbers "
                     "checked!")],
                   kind="illustration")
        self.header("8.5 · Two notes (guide p. 129)")
        n1 = self.box("illustration", "For degree 4 and higher the Gram matrix is **not unique**: different pairs of "
                      "monomials multiply to the same monomial (x² · y² = xy · xy). That freedom is what a solver "
                      "searches over.", width_chars=40, size=24).shift(LEFT * 3.4)
        n2 = self.box("background", "Not every non-negative polynomial is SOS. Hilbert proved it in **1888**. "
                      "Classic example, **Motzkin**: x⁴y² + x²y⁴ − 3x²y² + 1 ≥ 0, but not SOS. So SOS is "
                      "**sufficient**, not necessary.", width_chars=40, size=24).shift(RIGHT * 3.4)
        self.say("Two notes. First, for degree four and higher the Gram matrix isn't unique, because different pairs "
                 "of monomials multiply to the same monomial: x squared times y squared equals x y times x y. That "
                 "freedom is exactly what a solver searches over.", FadeIn(n1))
        self.say("Second, a bit of history, not in the thesis. Not every non negative polynomial is a sum of squares. "
                 "Hilbert proved that in 1888, and Motzkin's polynomial is the classic example. So S O S is a "
                 "sufficient condition for non negativity, not a necessary one.", FadeIn(n2))
        self.check("Write 2x² + 2xy + y² as a sum of squares.",
                   ["(x + y)² + x²", "(2x + y)²", "x² + y² + 2xy", "(x − y)² + 3xy"], correct=0,
                   explanation=["x² + (x + y)² = x² + x² + 2xy + y² = 2x² + 2xy + y². Its Gram matrix [[2, 1], "
                                "[1, 1]] has positive diagonal and determinant 1. That's guide question 3."])
        self.recap(["Ellipsoid (Eq. 8.12): Hessian 2A, convex for free, but too rigid.",
                    "Degree 1, 2 easy; odd ≥ 3 never convex; even ≥ 4 NP-hard.",
                    "SOS (Def. 8.5): f = Σ gᵢ² = yᵀBy with B PSD, non-negative by construction.",
                    "SOS is sufficient, not necessary (Hilbert 1888, Motzkin)."],
                   next_up="Put the squares on the Hessian: SOS-convex polynomials.")


# =====================================================================================
class S13_SOSConvex(C8Base):
    SECTION = "8.5 SOS-convex polynomials and semidefinite programming"

    def construct(self):
        self.hook("We can certify 'never negative'. Can we certify 'always curving up'?",
                  ["Convexity asks the Hessian quadratic form to be never negative.",
                   "That form is itself a polynomial. So… ask IT to be a sum of squares!",
                   "One idea, and an NP-hard problem becomes one a laptop solves in seconds."])
        self.section("Section 13", "SOS-convex polynomials",
                     "Ahmadi & Parrilo 2012 · Parrilo 2003 · guide pp. 129–130")
        self.header("8.5 · The key move (guide p. 129)")
        self.tag("thesis")
        c1 = MathTex(r"\text{convex}\iff \vec s^{\top}\nabla^2 f(\vec x)\,\vec s\ \ge0\quad\forall\vec x,\vec s",
                     font_size=42, color=INK).to_edge(UP, buff=1.4)
        c2 = MathTex(r"\vec s^{\top}\nabla^2 f(\vec x)\,\vec s\ \text{ is a polynomial in } (\vec x,\vec s)",
                     font_size=40, color=INK).next_to(c1, DOWN, buff=0.4)
        c3 = MathTex(r"\text{SOS-convex}:\ \ \vec s^{\top}\nabla^2 f(\vec x)\,\vec s\ \text{ is SOS}", font_size=46,
                     color=GOLD).next_to(c2, DOWN, buff=0.5)
        self.play(Write(c1), run_time=1.2)
        self.say("Recall: a necessary and sufficient condition for convexity is a positive semidefinite Hessian, s "
                 "transpose, Hessian, s, at least zero, for all x and s.")
        self.say("For a polynomial f, that expression is itself a polynomial, in two n variables, x and s.",
                 Write(c2))
        self.say("So here's the move: ask it to be a sum of squares. That's a sufficient condition, and much more "
                 "tractable. Such polynomials are called S O S convex, after Ahmadi and Parrilo, 2012.", Write(c3))
        rel = bullets(["**SOS-convex ⇒ convex**; not the reverse, except univariate or quadratic polynomials",
                       "(background, later result) Ahmadi & Parrilo 2013: for **homogeneous** forms they coincide "
                       "for **2 variables**, **degree 2**, or **degree 4 in 3 variables**",
                       "so for the quartic **f₄(V̄, H̄, M̄)** the SOS restriction loses nothing; for **f₆** it may"],
                      width_chars=62, size=25).next_to(c3, DOWN, buff=0.5)
        for i, b in enumerate(rel):
            self.say(["S O S convex implies convex, but convex doesn't imply S O S convex, except for univariate or "
                      "quadratic polynomials. S O S convex polynomials are a subset.",
                      "A later result, not in the thesis: Ahmadi and Parrilo, 2013, showed that for homogeneous "
                      "polynomials the two classes coincide exactly for two variables, for degree two, or for degree "
                      "four in three variables.",
                      "The quartic f four in V, H and M is that last case. So for f four, the restriction loses no "
                      "convex candidate at all. For the sextic f six, it might."][i], FadeIn(b))
        self.clear_stage()
        self.header("8.5 · Semidefinite programming (background, guide p. 130)")
        self.tag("background")
        sdp = bullets(["minimise a **linear** (or convex quadratic) function of unknowns,",
                       "one unknown is a **symmetric matrix** B,",
                       "subject to **linear equations** and **B ⪰ 0** (PSD)",
                       "PSD matrices form a **convex set** (an average of two PSD matrices is PSD)",
                       "⇒ an SDP is **convex**: any local optimum is **global**; interior-point solvers are fast"],
                      width_chars=58, size=27)
        for i, b in enumerate(sdp):
            self.say(["Finding S O S convex polynomials is equivalent to a semidefinite program, as Parrilo showed in "
                      "2003. What's that? A semidefinite program minimises a linear, or convex quadratic, function of "
                      "some unknowns,",
                      "one of which is a symmetric matrix,",
                      "subject to linear equations, and to that matrix being positive semidefinite.",
                      "The set of positive semidefinite matrices is convex: average two of them and you get another.",
                      "So a semidefinite program is a convex optimisation problem. Any local optimum is the global "
                      "one, and interior point solvers find it reliably and quickly."][i], FadeIn(b))
        why = MathTex(r"\text{coefficient of each monomial: }\ a_\alpha=\textstyle\sum B_{ij}\ \ (\text{linear})",
                      font_size=36, color=GOLD).to_edge(DOWN, buff=0.9)
        self.say("And why are the equality constraints linear? Because matching the coefficient of each monomial on "
                 "both sides of f equals y transpose B y sets a coefficient of f equal to a sum of entries of B.",
                 Write(why))
        self.clear_stage()
        self.board("Worked conversion: f = x₁⁴ + a x₁²x₂² + x₂⁴ (guide p. 130)",
                   [(r"\vec s^{\top}\nabla^2f\,\vec s=(12x_1^2+2a x_2^2)s_1^2+8a\,x_1x_2s_1s_2+(2a x_1^2+12x_2^2)"
                     r"s_2^2",
                     "Take the form Step 4 of the recipe will produce. Its Hessian condition is this polynomial in "
                     "x and s."),
                    (r"\vec z=[x_1s_1,\ x_2s_2,\ x_1s_2,\ x_2s_1]",
                     "Use the four products x one s one, x two s two, x one s two, x two s one as the monomial "
                     "vector."),
                    (r"\mathrm{diag}(\mathbf B)=(12,\ 12,\ 2a,\ 2a)",
                     "The Gram matrix's diagonal must be twelve, twelve, two a, two a."),
                    (r"8a\,x_1x_2s_1s_2:\ \ 2c+2d=8a",
                     "The cross term comes from two pairs: x one s one times x two s two, entry c, and x one s two "
                     "times x two s one, entry d. So two c plus two d equals eight a: a linear equation."),
                    (r"\begin{bmatrix}12&c\\c&12\end{bmatrix}\succeq0,\ \begin{bmatrix}2a&d\\d&2a\end{bmatrix}"
                     r"\succeq0\iff|c|\le12,\ |d|\le2a",
                     "The matrix splits into two blocks, positive semidefinite exactly when c is at most twelve and "
                     "d at most two a in size."),
                    (r"c+d=4a\ \text{solvable}\iff 0\le a\le6",
                     "Such c and d exist exactly when a is between zero and six. So f is S O S convex for a from zero "
                     "to six, and with two variables, convex exactly then.")],
                   kind="illustration")
        self.header("8.5 · The two ends of the range (guide p. 130)")
        self.tag("illustration")
        axs = VGroup()
        for k, (a, lab) in enumerate([(0, r"a=0:\ x_1^4+x_2^4"), (2, r"a=2:\ (x_1^2+x_2^2)^2"),
                                      (6, r"a=6:\ \tfrac12[(x_1+x_2)^4+(x_1-x_2)^4]"),
                                      (9, r"a=9:\ \text{not convex}")]):
            ax = plane_axes((-1.3, 1.3, 1), (-1.3, 1.3, 1), 2.6, 2.6, "x_1", "x_2", numbers=False)
            th = np.linspace(0, TAU, 240)
            u = np.c_[np.cos(th), np.sin(th)]
            r = (u[:, 0] ** 4 + a * u[:, 0] ** 2 * u[:, 1] ** 2 + u[:, 1] ** 4) ** -0.25
            col = RED if a > 6 else (GOLD if a == 6 else ACCENT)
            sh = poly_from_points(ax[0], u * r[:, None], color=col)
            t = MathTex(lab, font_size=24, color=col).next_to(ax, DOWN, buff=0.15)
            axs.add(VGroup(ax, sh, t))
        axs.arrange(RIGHT, buff=0.35).shift(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(g) for g in axs], lag_ratio=0.3), run_time=2)
        self.say("Here are the level sets f equals one. At a equals zero: x one to the four plus x two to the four, a "
                 "rounded square. At a equals two: x one squared plus x two squared, all squared, the circle.")
        self.say("At a equals six: a half of x one plus x two to the four, plus x one minus x two to the four. The "
                 "diagonals are pinched as far as convexity allows, to a reach of six plus two, to the minus a "
                 "quarter: 0.595.")
        self.say("And push a to nine: the sides dent inwards. Not convex. You can see the constraint at work.")
        self.check("For f = x₁⁴ + a x₁²x₂² + x₂⁴, which a is NOT allowed by the SOS-convex constraint?",
                   ["a = 0", "a = 3", "a = 6", "a = 8"], correct=3,
                   explanation=["The constraint allows 0 ≤ a ≤ 6, so a = 8 is outside. Its level set dents on the "
                                "diagonals."])
        self.recap(["SOS-convex: sᵀ∇²f(x)s is SOS ⇒ f convex (Ahmadi & Parrilo 2012).",
                    "Finding one is a semidefinite program (Parrilo 2003): convex, global, fast.",
                    "Example: x₁⁴ + a x₁²x₂² + x₂⁴ is SOS-convex exactly for 0 ≤ a ≤ 6."],
                   next_up="Why bother? Thermodynamics.")


# =====================================================================================
class S14_Thermodynamics(C8Base):
    SECTION = "8.5 Thermodynamic consistency (Definitions 8.6-8.7, Eqs 8.13-8.16)"

    def construct(self):
        self.hook("Could a foundation ever hand energy BACK to you by failing?",
                  ["Imagine pushing a caisson sideways, it yields, and the soil pushes your hand harder than you "
                   "pushed. A perpetual motion machine made of mud.",
                   "Physics says no. A good model must say no too.",
                   "Let's turn that 'no' into an inequality."])
        self.section("Section 14", "Thermodynamic consistency",
                     "thesis Definitions 8.6–8.7 · Eqs 8.13–8.16 · guide pp. 130–131")
        self.header("8.5 · Two laws (guide p. 130)")
        self.tag("thesis")
        d6 = self.box("thesis", "**First law (Def. 8.6)**: for an isolated system, the change in internal energy "
                      "equals the heat absorbed plus the work done on it. Energy is conserved.", width_chars=56,
                      size=26).shift(UP * 1.4)
        d7 = self.box("thesis", "**Second law (Def. 8.7)**: for an isolated system, the total entropy (a measure of "
                      "disorder) never decreases. The **Clausius–Duhem inequality** expresses it in continuum "
                      "mechanics.", width_chars=56, size=26).next_to(d6, DOWN, buff=0.4)
        self.say("A constitutive model is thermodynamically consistent if it can never violate the laws of "
                 "thermodynamics. Definition 8.6, the first law: for an isolated system, the change in internal "
                 "energy equals the heat absorbed plus the work done on it. Energy is conserved.", FadeIn(d6))
        self.say("Definition 8.7, the second law: for an isolated system, the total entropy, a measure of disorder, "
                 "can never decrease. The Clausius Duhem inequality expresses it, and it's commonly used to check "
                 "constitutive relations.", FadeIn(d7))
        self.clear_stage()
        self.header("8.5 · Rate-independent + isothermal ⇒ dissipation ≥ 0 (guide p. 130)")
        self.tag("thesis")
        t = para("For **rate-independent** (speed of loading doesn't matter) and **isothermal** (constant temperature) "
                 "deformation, as assumed here, the two laws combine into the **dissipation inequality**: mechanical "
                 "dissipation **γ ≥ 0** (Ottosen & Ristinmaa 2005). For non-hardening elasto-plastic materials, "
                 "γ equals the **rate of plastic work**.", width_chars=62, size=28).shift(UP * 0.6)
        self.play(FadeIn(t), run_time=1.0)
        self.say("For rate independent deformation, where the speed of loading doesn't matter, and isothermal "
                 "deformation, at constant temperature, both assumed in this thesis, the two laws combine into the "
                 "dissipation inequality: the mechanical dissipation must be non negative. That's from Ottosen and "
                 "Ristinmaa, 2005.")
        self.say("And for non hardening elasto plastic materials, the mechanical dissipation is just the rate of "
                 "plastic work.")
        self.clear_stage()
        self.board("Why dissipation = plastic work rate (background, guide p. 131)",
                   [(r"\gamma=\boldsymbol\sigma:\dot{\boldsymbol\varepsilon}-\rho\dot\psi\ \ge0",
                     "For isothermal processes, Clausius Duhem reduces to: input power, stress times strain rate, "
                     "minus the rate of stored free energy, is non negative. Rho is the density and psi the free "
                     "energy per unit mass."),
                    (r"\boldsymbol\varepsilon=\boldsymbol\varepsilon^e+\boldsymbol\varepsilon^p",
                     "Split the strain into elastic and plastic parts."),
                    (r"\text{no hardening: }\ \rho\dot\psi=\boldsymbol\sigma:\dot{\boldsymbol\varepsilon}^e",
                     "Without hardening, energy is stored only elastically."),
                    (r"\Rightarrow\ \gamma=\boldsymbol\sigma:\dot{\boldsymbol\varepsilon}^p\ \ge0",
                     "So gamma is stress times plastic strain rate: the rate of plastic work. In a macro element, "
                     "stress and strain become the global loads and displacements.")],
                   kind="background")
        self.header("8.5 · Eq. 8.13: plastic work can't be negative (guide p. 131)")
        self.tag("thesis")
        mac = para("A **macro-element** describes the whole foundation by its global loads and the **work-conjugate** "
                   "displacements: V with settlement, H with sliding, M with rotation.", width_chars=60, size=27
                   ).to_edge(UP, buff=1.3)
        e13 = MathTex(r"\dot W^p=\vec P\cdot\dot{\vec S}^{\,p}\ \ge\ 0\qquad(8.13)", font_size=50, color=GOLD
                      ).next_to(mac, DOWN, buff=0.5)
        self.play(FadeIn(mac), run_time=0.8)
        self.say("A macro element model describes the whole foundation by its global loads and the work conjugate "
                 "displacements, as if the whole foundation were a single element. Work conjugate means each load "
                 "times its displacement is work: V with settlement, H with sliding, M with rotation.")
        self.say("And the question: can the foundation ever give energy back through plastic flow? Equation 8.13 "
                 "says no: the rate of plastic work, load vector dot plastic displacement rate, is at least zero.",
                 Write(e13))
        self.clear_stage()
        self.header("8.5 · The flow rule, Eq. 8.14 (guide p. 131)")
        self.tag("thesis")
        e14 = MathTex(r"\delta\vec S^{\,p}=\delta\lambda\,\frac{\partial g}{\partial\vec P}\qquad(8.14)",
                      font_size=52, color=INK).to_edge(UP, buff=1.3)
        rows = table([["Symbol", "Meaning"], ["g", "plastic potential: its gradient gives the DIRECTION of plastic "
                                                     "displacement"],
                      ["δλ ≥ 0", "plastic multiplier: the SIZE"], ["g = f", "associated flow: normal to the yield "
                                                                          "surface"]], [2.4, 9.8], size=23
                     ).next_to(e14, DOWN, buff=0.5)
        self.play(Write(e14), run_time=1.0)
        self.say("In macro element models, the plastic displacement increment usually follows a flow rule, Equation "
                 "8.14.")
        self.say("g is the plastic potential, a function of the loads whose gradient gives the direction of plastic "
                 "displacement. Delta lambda is a non negative scalar that gives its size. And if g is the yield "
                 "function f itself, the flow is associated: plastic displacement is normal to the yield surface.",
                 FadeIn(rows))
        self.clear_stage()
        self.board("From Eq. 8.13 to Eq. 8.16 (guide p. 131)",
                   [(r"\tilde{\vec P}\cdot\delta\tilde{\vec S}^{\,p}\ \ge\ 0\qquad(8.15)",
                     "In increments and normalised loads, Equation 8.13 becomes Equation 8.15."),
                    (r"\delta\tilde{\vec S}^{\,p}=\delta\lambda\,\partial g/\partial\tilde{\vec P},\quad"
                     r"\delta\lambda\ge0",
                     "Substitute the flow rule. Delta lambda is never negative,"),
                    (r"\tilde{\vec P}\cdot\frac{\partial g}{\partial\tilde{\vec P}}\ \ge\ 0\qquad(8.16)",
                     "so Equation 8.15 is satisfied if load dot gradient of g is non negative. That's Equation 8.16, "
                     "a condition on the potential alone, no flow history needed!")],
                   kind="thesis")
        self.board("Normalising doesn't change plastic work (derivation in the guide)",
                   [(r"\tilde P_i=P_i/c_i,\quad c_i>0", "Normalise each load by a positive constant c i."),
                    (r"\frac{\partial g}{\partial\tilde P_i}=c_i\frac{\partial g}{\partial P_i}\ \Rightarrow\ "
                     r"\delta\tilde S_{p,i}=c_i\,\delta S_{p,i}",
                     "By the chain rule, the derivative with respect to the normalised load is c i times the real "
                     "one, so the normalised plastic displacement is c i times the real one."),
                    (r"\tilde P_i\,\delta\tilde S_{p,i}=\frac{P_i}{c_i}\,c_i\,\delta S_{p,i}=P_i\,\delta S_{p,i}",
                     "Multiply: the c's cancel. Each term of the normalised dot product equals the real plastic "
                     "work. So Equation 8.15 is exactly Equation 8.13.")],
                   kind="derivation")
        self.check("In the flow rule δS^p = δλ ∂g/∂P, what does δλ control?",
                   ["the direction of plastic flow", "the size of the plastic increment, and it is never negative",
                    "the yield function", "the elastic stiffness"], correct=1,
                   explanation=["g's gradient sets the direction; δλ ≥ 0 sets the size."])
        self.recap(["Rate-independent, isothermal: the two laws ⇒ dissipation ≥ 0 = plastic work rate.",
                    "Eq. 8.13: Ẇᵖ = P·Ṡᵖ ≥ 0; flow rule Eq. 8.14: δSᵖ = δλ ∂g/∂P.",
                    "Eq. 8.16: P̃·∂g/∂P̃ ≥ 0 is enough. Normalising doesn't change the work."],
                   next_up="Why a convex yield function guarantees Eq. 8.16.")


# =====================================================================================
class S15_ConvexIsConsistent(C8Base):
    SECTION = "8.5 Why convexity guarantees Eq. 8.16 (Eqs 8.17-8.18)"

    def construct(self):
        self.hook("Remember the ruler pressed flat against the bowl? Here's where it pays off.",
                  ["A convex envelope lies entirely behind every one of its tangent planes.",
                   "So the outward normal can never point back towards zero load.",
                   "And that one picture IS the proof of thermodynamic consistency."])
        self.section("Section 15", "Convex + associated ⇒ consistent",
                     "thesis Eqs 8.17–8.18 · guide p. 132")
        self.board("The proof (thesis Eqs 8.17–8.18, guide p. 132)",
                   [(r"g(\tilde{\vec P}_0)\ge g(\tilde{\vec P})+\nabla g(\tilde{\vec P})^{\top}(\tilde{\vec P}_0-"
                     r"\tilde{\vec P})",
                     "Apply the first order condition, Equation 8.8, to a convex potential g, with x the current load "
                     "on the surface and y any load state P naught inside or on it."),
                    (r"\nabla g(\tilde{\vec P})^{\top}(\tilde{\vec P}-\tilde{\vec P}_0)\ge g(\tilde{\vec P})-"
                     r"g(\tilde{\vec P}_0)\qquad(8.17)", "Rearrange: that's Equation 8.17."),
                    (r"g=f:\ \ g(\tilde{\vec P})-g(\tilde{\vec P}_0)=0-f(\tilde{\vec P}_0)\ge0",
                     "With associated flow, g is f. The current load is on the surface, f equals zero, and P naught "
                     "is inside or on it, f at most zero. So the right side is at least zero."),
                    (r"\nabla g(\tilde{\vec P})^{\top}(\tilde{\vec P}-\tilde{\vec P}_0)\ge0\qquad(8.18)",
                     "That's Equation 8.18."),
                    (r"\tilde{\vec P}_0=\vec 0:\quad \tilde{\vec P}\cdot\nabla g\ge0\qquad(8.16)\ \checkmark",
                     "Now set P naught to zero load, the origin. Out pops Equation 8.16. So with associated flow, "
                     "8.16 holds whenever the yield function is globally convex.")],
                   kind="thesis")
        self.header("8.5 · In pictures (guide p. 132)")
        self.tag("illustration")
        ax = plane_axes((-1.2, 1.6, 1), (-1.2, 1.4, 1), 5.4, 5.0, r"\tilde P_1", r"\tilde P_2", numbers=False
                        ).shift(LEFT * 3.3 + DOWN * 0.2)
        th = np.linspace(0, TAU, 200)
        pts = np.c_[0.2 + 1.1 * np.cos(th), 0.1 + 0.9 * np.sin(th)]
        sh = poly_from_points(ax[0], pts, color=ACCENT).set_fill(ACCENT, 0.12)
        o = Dot(ax[0].c2p(0, 0), color=INK)
        ol = MathTex(r"\vec 0", font_size=28).next_to(o, DL, buff=0.05)
        self.play(FadeIn(ax), Create(sh), FadeIn(o), FadeIn(ol), run_time=1.2)
        k = ValueTracker(20)

        def bits():
            i = int(k.get_value()) % 200
            p = pts[i]
            n = np.array([(p[0] - 0.2) / 1.1 ** 2, (p[1] - 0.1) / 0.9 ** 2])
            n = n / np.linalg.norm(n)
            P = ax[0].c2p(*p)
            nrm = Arrow(P, ax[0].c2p(*(p + 0.55 * n)), buff=0, color=GREEN, stroke_width=5)
            tg = Line(ax[0].c2p(*(p - 1.3 * np.array([-n[1], n[0]]))), ax[0].c2p(*(p + 1.3 * np.array([-n[1], n[0]]))),
                      color=GOLD, stroke_width=3)
            ray = DashedLine(ax[0].c2p(0, 0), P, color=MUTED)
            ang = np.degrees(np.arccos(np.clip(np.dot(n, p) / np.linalg.norm(p), -1, 1)))
            lab = MathTex(rf"\angle={ang:.0f}^\circ<90^\circ", font_size=30, color=GREEN).move_to(ax.get_corner(UR) +
                                                                                                 DOWN * 0.3 + LEFT)
            return VGroup(tg, ray, nrm, Dot(P, color=GOLD), lab)
        g = always_redraw(bits)
        self.add(g)
        expl = para("A convex envelope lies **behind** each tangent plane. The outward **normal** makes **at most "
                    "90°** with the line from **any safe state** (here zero load) to the point. With associated flow "
                    "the plastic displacement **can't point backwards** against the load.", width_chars=34, size=24
                    ).shift(RIGHT * 3.6)
        self.say("In plain words: a convex envelope lies entirely behind each of its tangent planes.", FadeIn(expl))
        self.say("So at any point, the outward normal makes an angle of at most ninety degrees with the line from any "
                 "safe load state to that point. Watch the angle as I walk round.", k.animate.set_value(190),
                 run_time=6)
        self.say("Zero load is a safe state. So with associated flow, the plastic displacement can never point "
                 "backwards against the applied load, and the foundation can never release energy by yielding.")
        self.remove(g)
        self.clear_stage()
        self.board("Worked example: Eq. 8.5 on M̃ = 0, H̃ > 0 (guide p. 132)",
                   [(r"\tilde H=4\tilde V(1-\tilde V),\quad \nabla f=(8\tilde V-4,\ 1,\ 0)",
                     "Use Equation 8.5 as both g and f, on the section M equals zero, H positive. The surface is H "
                     "equals four V one minus V, and the gradient is eight V minus four, one, zero."),
                    (r"\tilde{\vec P}\cdot\nabla f=\tilde V(8\tilde V-4)+4\tilde V(1-\tilde V)=4\tilde V^2",
                     "Dot with the load: V times eight V minus four, plus H, which is four V one minus V. It "
                     "simplifies to four V squared."),
                    (r"\tilde V=0.5:\ 1;\qquad \tilde V=0.1:\ 0.04",
                     "At V equals a half it's one. At V equals 0.1 it's only 0.04."),
                    (r"\tilde V=0.1:\ \ 8\tilde V-4=-3.2\ (\text{heave}),\ \text{yet total}\ \ge0",
                     "At 0.1 the vertical component is minus 3.2: the foundation heaves up as it slides, so the "
                     "vertical load does negative work. But the horizontal load does slightly more positive work. "
                     "The total is never negative, and vanishes only at the tip, where the envelope touches zero "
                     "load.")],
                   kind="illustration")
        self.header("8.5 · And a dented envelope? (guide p. 132)")
        self.tag("illustration")
        ax = plane_axes((-1.4, 1.6, 1), (-1.4, 1.6, 1), 5.2, 5.2, r"\tilde P_1", r"\tilde P_2", numbers=False
                        ).shift(LEFT * 3.2)
        th = np.linspace(0, TAU, 300)
        rr = 1.1 - 0.75 * np.exp(-((th - np.pi / 4) / 0.28) ** 2)
        pts = np.c_[0.15 + rr * np.cos(th), 0.15 + rr * np.sin(th)]
        sh = poly_from_points(ax[0], pts, color=RED).set_fill(RED, 0.1)
        self.play(FadeIn(ax), Create(sh), FadeIn(Dot(ax[0].c2p(0, 0))), run_time=1.0)
        ray = Line(ax[0].c2p(0, 0), ax[0].c2p(1.3, 1.3), color=GOLD, stroke_width=3)
        self.say("Contrast a non convex envelope with a deep notch. Along a line from zero load, the boundary could be "
                 "crossed outwards, back inwards, and outwards again.", Create(ray))
        i = np.argmin(np.abs(th - np.pi / 4 - 0.33))
        p = pts[i]
        tng = pts[i + 2] - pts[i - 2]
        n = np.array([tng[1], -tng[0]])
        n = n / np.linalg.norm(n)
        bad = Arrow(ax[0].c2p(*p), ax[0].c2p(*(p + 0.6 * n)), buff=0, color=RED, stroke_width=5)
        txt = para("At the **re-entry** the outward normal points **back towards zero load**: Eq. 8.16 fails, "
                   "plastic displacement would **oppose** the load. The second law forbids it.", width_chars=34,
                   size=24).shift(RIGHT * 3.5)
        self.say("At the re entry point the outward normal points back towards zero load. Equation 8.16 fails, and "
                 "the plastic displacement would oppose the load, which the second law forbids.", GrowArrow(bad),
                 FadeIn(txt))
        self.clear_stage()
        w = self.box("caution", "The guarantee needs **three** things: **associated flow**, a **convex** yield "
                     "function, and **zero load inside or on** the envelope (for a foundation with no tension "
                     "capacity, zero load sits **on** the envelope, at the tip). With a shifted centroid (Example 2), "
                     "P̃₀ = 0 means the **zero-load** point, not the centroid.", width_chars=56, size=27)
        self.play(FadeIn(w), run_time=0.8)
        self.say("Watch out. The guarantee needs three things: associated flow, a convex yield function, and zero "
                 "load inside or on the envelope. For a foundation with no tension capacity, zero load sits on the "
                 "envelope, at the tip.")
        self.say("And when the centroid is shifted, as in Example 2 later, P naught equals zero still means the zero "
                 "load point, not the centroid.")
        self.check("Why does a convex yield function with associated flow guarantee non-negative plastic work?",
                   ["because f is a polynomial", "Eq. 8.8 at a point on the surface vs. zero load gives ∇f·P̃ ≥ 0",
                    "because δλ can be negative", "because the Hessian is diagonal"], correct=1,
                   explanation=["Eq. 8.8 gives ∇f(P̃)·P̃ ≥ f(P̃) − f(0) ≥ 0, since f(P̃) = 0 and f(0) ≤ 0. With "
                                "δS̃ᵖ = δλ∇f and δλ ≥ 0, the plastic work is non-negative. That's guide question 4."])
        self.recap(["Eq. 8.17: first-order condition applied to g; Eq. 8.18 with g = f; P̃₀ = 0 gives Eq. 8.16.",
                    "Picture: the normal never points back towards a safe state.",
                    "Needs associated flow, convex f, zero load inside or on the envelope."],
                   next_up="The five-step recipe.")


# =====================================================================================
class S16_RecipeSteps(C8Base):
    SECTION = "8.6 The recipe, Steps 1-4 (Eqs 8.19-8.20)"

    def construct(self):
        self.hook("Five steps from a cloud of points to a certified formula. Ready to cook?",
                  ["Standardise. Choose a form. Pin the axes. Use symmetry. Optimise.",
                   "The first four are bookkeeping, but clever bookkeeping:",
                   "each one throws away unknowns before the computer even starts."])
        self.section("Section 16", "The five-step recipe: Steps 1 to 4",
                     "thesis Section 8.6 · Eqs 8.19–8.20 · guide pp. 132–134")
        self.header("8.6 · The recipe at a glance (guide p. 132)")
        self.tag("thesis")
        steps = table([["Step", "What", "Eq."], ["1", "standardise the data", "8.19"],
                       ["2", "choose an SOS-convex functional form", "8.20"], ["3", "fix the uniaxial coefficients",
                                                                             "–"],
                       ["4", "remove coefficients by symmetry", "–"], ["5", "solve a convex optimisation",
                                                                      "8.21–8.23"]],
                      [1.4, 7.6, 2.2], size=24)
        self.play(FadeIn(steps), run_time=0.8)
        self.say("Here's the recipe, thesis Section 8.6. One: standardise the data. Two: choose an S O S convex "
                 "functional form. Three: fix the uniaxial coefficients. Four: remove coefficients by symmetry. Five: "
                 "solve a convex optimisation problem for the rest.")
        self.clear_stage()
        self.header("8.6 · Step 1: standardise, Eq. 8.19 (guide p. 133)")
        self.tag("thesis")
        e19 = MathTex(r"\bar\chi=\frac{\chi-\chi_c}{\chi_r}\qquad(8.19)", font_size=54, color=INK).to_edge(UP,
                                                                                                         buff=1.3)
        rows = table([["Symbol", "Meaning"], ["χ", "any load: Hx, Hy, Mx, My, V or Q"],
                      ["χ_c", "χ-coordinate of the adopted centroid of the data"],
                      ["χ_r", "distance from χ_c to the envelope along the χ axis"],
                      ["χ̄", "standardised load: crosses each axis at ±1"]], [2.0, 9.6], size=23
                     ).next_to(e19, DOWN, buff=0.4)
        self.play(Write(e19), FadeIn(rows), run_time=1.4)
        self.say("Step one asks: how should each load be shifted and scaled so the envelope crosses every axis at "
                 "plus or minus one? Equation 8.19: chi bar equals chi minus chi c, over chi r.")
        self.say("Chi is any load component. Chi c is the chi coordinate of an adopted centroid of the envelope data. "
                 "Chi r is the distance from that centroid to the envelope along the chi axis, as thesis Figure 8.2 "
                 "draws for an ellipsoid shaped V H M envelope.")
        self.clear_stage()
        ax = plane_axes((-0.2, 1.2, 0.5), (-1.2, 1.2, 0.5), 4.6, 4.0, r"\tilde V", r"\tilde H").shift(LEFT * 3.6)
        cig = cigar_outline(ax[0], cigar_radius, color=ACCENT)
        cdot = Dot(ax[0].c2p(0.5, 0), color=GOLD)
        ax2 = plane_axes((-1.4, 1.4, 1), (-1.4, 1.4, 1), 4.0, 4.0, r"\bar V", r"\bar H").shift(RIGHT * 3.4)
        Vs = np.linspace(0, 1, 121)
        cig2 = curve(ax2[0], np.r_[2 * Vs - 1, (2 * Vs - 1)[::-1]], np.r_[cigar_radius(Vs), -cigar_radius(Vs)[::-1]],
                     color=GREEN)
        arr = Arrow(ax.get_right(), ax2.get_left(), color=MUTED)
        self.play(FadeIn(ax), Create(cig), FadeIn(cdot), run_time=1.0)
        self.say("For example, a cigar from V equals zero to one, with centroid at V equals a half,")
        self.play(GrowArrow(arr), FadeIn(ax2), Create(cig2), run_time=1.4)
        self.say("becomes, in standardised loads, a shape crossing both axes at plus and minus one.")
        self.clear_stage()
        aff = self.box("thesis", "Eq. 8.19 is an **affine** map (scale + shift), and composition with an affine map "
                       "**preserves convexity** (Boyd & Vandenberghe 2004). In matrix form χ̄ = Dχ + b, and the Hessian "
                       "with respect to χ is **Dᵀ ∇²f D**, still PSD (worked in the guide).", width_chars=58, size=26
                       ).shift(UP * 1.4)
        sym = self.box("thesis", "Centroid at the origin and symmetric capacities (χ₀₋ = −χ₀) ⇒ χ_r = χ₀ and **χ̄ = χ̃**. "
                       "Optional: round to 1–2 decimals and **delete duplicate rows**, e.g. (0.4637, 0.2512) and "
                       "(0.4649, 0.2488) both become (0.46, 0.25). This speeds up Step 5.", width_chars=58, size=26
                       ).next_to(aff, DOWN, buff=0.35)
        self.say("Why is it safe to rescale? Because Equation 8.19 is affine, a scale plus a shift, and composition "
                 "with an affine map preserves convexity. In matrix form, the Hessian with respect to the original "
                 "loads is D transpose, Hessian, D, which is still positive semidefinite.", FadeIn(aff))
        self.say("There's freedom in placing the centroid. If it's at the origin and the capacities are symmetric, "
                 "chi r is just chi naught and chi bar equals chi tilde.", FadeIn(sym))
        self.say("And an optional trick for densely packed data like sequential swipes: round to one or two decimals "
                 "and delete duplicate rows. 0.4637, 0.2512 and 0.4649, 0.2488 both become 0.46, 0.25, kept once. "
                 "That speeds up Step 5.")
        self.clear_stage()
        self.header("8.6 · Step 2: choose the form, Eq. 8.20 (guide p. 133)")
        self.tag("thesis")
        e20 = MathTex(r"f(x_1,x_2)=x_1^4a_1+x_1^3x_2a_2+x_1^2x_2^2a_3+x_1x_2^3a_4+x_2^4a_5\qquad(8.20)", font_size=40,
                      color=INK).to_edge(UP, buff=1.3)
        self.play(Write(e20), run_time=1.6)
        self.say("Step two: use an S O S convex polynomial of even degree two m. Non homogeneous ones are allowed, but "
                 "only homogeneous ones are used, for simplicity: it makes the uniaxial coefficients easy to identify. "
                 "For m equals two and two variables, that's Equation 8.20, five unknown coefficients.")
        env = MathTex(r"\text{envelope: }f(\bar x)=1\quad(\text{or }f-1=0)", font_size=40, color=GOLD
                      ).next_to(e20, DOWN, buff=0.5)
        self.say("The envelope is reached when any one standardised load alone reaches plus or minus one. So the "
                 "envelope is f equals one, or f minus one equals zero in the usual yield function convention.",
                 Write(env))
        cnt = table([["degree d", "variables n", "monomials C(d+n−1, n−1)"], ["4", "2", "5 (Eq. 8.20)"],
                     ["4", "3", "15"], ["6", "3", "28"], ["6", "6 (all loads)", "462"]], [2.6, 3.4, 5.4], size=22
                    ).next_to(env, DOWN, buff=0.5)
        self.say("How many coefficients? The number of monomials of degree d in n variables is d plus n minus one, "
                 "choose n minus one. Five for Equation 8.20; fifteen and twenty eight for degrees four and six in "
                 "three variables; and four hundred and sixty two for degree six in all six load components.",
                 FadeIn(cnt))
        self.clear_stage()
        self.why("What does homogeneity buy, and what does it cost?",
                 ["**Buys**: f(t u) = t²ᵐ f(u), so along any ray from the centroid the envelope is crossed "
                  "**exactly once**, at **t = f(u)^(−1/2m)**.",
                  "That gives the **capacity in any direction** directly, no iteration.",
                  "**Costs**: f(−x) = f(x). Every such envelope is **point-symmetric** about its centroid.",
                  "That cost bites in **Example 2** (worked in the guide, p. 133)."],
                 kind="TRADE-OFF")
        self.board("Steps 3 and 4 on Eq. 8.20 (guide p. 134)",
                   [(r"\text{Step 3: on the }x_1\text{ axis only }a_1x_1^4\ \Rightarrow\ a_1=1;\ \text{likewise }a_5=1",
                     "Step three, uniaxial loading. The coefficient of every single variable monomial must be one, so "
                     "that failure under uniaxial loading is predicted correctly. On the x one axis only a one x one "
                     "to the four survives, and it equals one at plus or minus one only if a one is one."),
                    (r"\text{Step 4: }f(x_1,x_2)=f(-x_1,x_2)",
                     "Step four, symmetry. Suppose the physics says flipping the sign of x one changes nothing."),
                    (r"f(x_1,x_2)-f(-x_1,x_2)=2(a_2x_1^3x_2+a_4x_1x_2^3)=0",
                     "Subtract: everything with an odd power of x one is left, twice. It must vanish for all inputs,"),
                    (r"\Rightarrow\ a_2=a_4=0:\quad f=x_1^4+a_3x_1^2x_2^2+x_2^4",
                     "so a two and a four are zero. Five unknowns became one: only a three left for the computer. And "
                     "that's exactly the form we checked a minute ago: S O S convex for a three from zero to six.")],
                   kind="thesis")
        self.check("Step 3 sets the coefficient of every single-variable monomial to 1. Why?",
                   ["to make f convex", "so f = 1 exactly where one load alone reaches ±1, the uniaxial capacity",
                    "to reduce the degree", "because of symmetry"], correct=1,
                   explanation=["On the x₁ axis only a₁x₁⁴ survives, and the standardised envelope must pass "
                                "through x₁ = ±1 there."])
        self.recap(["Step 1 (Eq. 8.19): χ̄ = (χ − χ_c)/χ_r, affine so convexity is kept; drop duplicate rows.",
                    "Step 2 (Eq. 8.20): even-degree homogeneous form; envelope f = 1; C(d+n−1, n−1) terms.",
                    "Step 3: single-variable coefficients = 1. Step 4: symmetry zeroes odd terms."],
                   next_up="Step 5: a convex optimisation with a built-in proof.")


# =====================================================================================
class S17_Step5(C8Base):
    SECTION = "8.6 Step 5: convex optimisation (Eqs 8.21-8.23)"

    def construct(self):
        self.hook("Least squares you know. Least squares that can't break convexity? That's new.",
                  ["Fit the coefficients so f is close to 1 at every data point.",
                   "But only allow coefficients whose Hessian is a sum of squares.",
                   "And because both pieces are convex, the computer finds THE best fit, not just a good one."])
        self.section("Section 17", "Step 5: the convex optimisation",
                     "thesis Eqs 8.21–8.23 · guide p. 134")
        self.header("8.6 · Eqs 8.21–8.23 (guide p. 134)")
        self.tag("thesis")
        e21 = MathTex(r"f_{\rm obj}=\sum_{i=1}^{k}\big(f(\vec x_i)-1\big)^2\qquad(8.21)", font_size=44, color=INK
                      ).to_edge(UP, buff=1.2)
        e22 = MathTex(r"\vec s^{\top}\big(\nabla^2 f(\vec x)\big)\vec s\ \text{ is SOS}\ \ \forall\vec x,\vec s"
                      r"\qquad(8.22)", font_size=40, color=INK).next_to(e21, DOWN, buff=0.4)
        e23 = MathTex(r"\min_{a_1,\dots,a_n} f_{\rm obj}\quad\text{s.t.}\quad \vec s^{\top}\nabla^2 f\,\vec s\ "
                      r"\text{SOS}\qquad(8.23)", font_size=42, color=GOLD).next_to(e22, DOWN, buff=0.5)
        self.play(Write(e21), run_time=1.2)
        self.say("The remaining coefficients are chosen so that f is close to one at every row of standardised data, "
                 "in a least squares sense. That's the objective, Equation 8.21. k is the number of rows, and f of x "
                 "i minus one is the residual, zero when the row lies exactly on the fitted envelope.")
        self.say("To guarantee global convexity, the S O S constraint is applied to the Hessian: Equation 8.22.",
                 Write(e22))
        self.say("Together: minimise f objective over the coefficients, subject to the S O S Hessian constraint. "
                 "Equation 8.23.", Write(e23))
        self.clear_stage()
        self.why("Why is Eq. 8.23 a CONVEX problem, with one global answer?",
                 ["Each **f(xᵢ)** is **linear** in the unknown coefficients (the data are numbers).",
                  "So **f_obj** is a **convex quadratic** in them: a bowl over coefficient space.",
                  "The constraint, a **PSD Gram matrix with linear equalities**, is a **convex set**.",
                  "Convex bowl over a convex set: **one global best fit**, **no initial guess**, **no local minima**."],
                 kind="BUT WHY?")
        self.header("8.6 · Solving it in practice (guide p. 134)")
        self.tag("thesis")
        flow = VGroup(*[VGroup(RoundedRectangle(width=3.3, height=1.2, corner_radius=0.15, color=c,
                                                fill_color=c, fill_opacity=0.12), T(t, size=24))
                        for t, c in [("SOS program\n(Eq. 8.23)", ACCENT), ("YALMIP\n(Löfberg 2004, 2009)", GOLD),
                                     ("SDP solver\n(SeDuMi, Sturm 1999)", GREEN), ("coefficients\n+ certificate",
                                                                                     PURPLE)]])
        flow.arrange(RIGHT, buff=0.55)
        arrs = VGroup(*[Arrow(flow[i].get_right(), flow[i + 1].get_left(), buff=0.05, color=MUTED)
                        for i in range(3)])
        self.play(LaggedStart(*[FadeIn(f) for f in flow], lag_ratio=0.3), Create(arrs), run_time=2)
        self.say("Most solvers can't accept S O S constraints directly. So the MATLAB toolbox YALMIP, by Löfberg, "
                 "2004, converts the S O S program into an equivalent semidefinite program automatically, Löfberg "
                 "2009.")
        self.say("A semidefinite solver, SeDuMi in the examples, Sturm 1999, then finds the coefficients readily. And "
                 "out comes not just the formula, but the Gram matrix: the certificate.")
        self.clear_stage()
        a, res, fo = three_row_fit()
        self.board("Worked example: fit x₁⁴ + a x₁²x₂² + x₂⁴ to three rows (guide p. 134)",
                   [(r"(0.9,0.5),\ (0.5,0.9),\ (0.8,0.8)", "Fit f equals x one to the four plus a x one squared x two "
                                                           "squared plus x two to the four, to three data rows."),
                    (r"r_i=p_i+a\,q_i-1,\quad p_i=x_1^4+x_2^4,\ q_i=x_1^2x_2^2",
                     "Each residual is p i plus a q i minus one: linear in a."),
                    (rf"a=\frac{{\sum q_i(1-p_i)}}{{\sum q_i^2}}={a:.3f}",
                     "Least squares: a equals the sum of q times one minus p, over the sum of q squared: 0.753."),
                    (rf"r=({res[0]:.3f},\ {res[1]:.3f},\ +{res[2]:.3f}),\quad f_{{\rm obj}}={fo:.4f}",
                     "The residuals are minus 0.129, minus 0.129 and plus 0.128, and f objective is 0.0495."),
                    (r"0\le0.753\le6:\ \text{SOS constraint inactive}",
                     "And 0.753 sits comfortably between zero and six, so the S O S constraint is inactive. The "
                     "ordinary least squares answer is already convex.")],
                   kind="illustration")
        self.header("8.6 · When the constraint bites (guide p. 134)")
        self.tag("illustration")
        ax = plane_axes((-1.2, 1.2, 0.5), (-1.2, 1.2, 0.5), 5.2, 5.2, r"x_1", r"x_2").shift(LEFT * 3.0)
        th = np.linspace(0, TAU, 240)
        u = np.c_[np.cos(th), np.sin(th)]

        def shape(a_):
            return u * ((u[:, 0] ** 4 + a_ * u[:, 0] ** 2 * u[:, 1] ** 2 + u[:, 1] ** 4) ** -0.25)[:, None]
        want = poly_from_points(ax[0], shape(1 / 0.55 ** 4 - 2), color=RED, width=3)
        got = poly_from_points(ax[0], shape(6.0), color=GREEN)
        pt = Dot(ax[0].c2p(0.55, 0.55), color=RED)
        info = VGroup(MathTex(r"\text{row }(0.55,0.55)\ \Rightarrow\ a=\tfrac1{0.55^4}-2=8.93", font_size=30,
                              color=RED),
                      MathTex(r"\text{SOS-convex}\Rightarrow a\le6:\ \text{reach }(2+6)^{-1/4}=0.595", font_size=30,
                              color=GREEN),
                      para("the fitted envelope passes **outside** that point; a richer, higher-degree family would be "
                           "needed", width_chars=30, size=24)).arrange(DOWN, aligned_edge=LEFT, buff=0.4
                                                                       ).shift(RIGHT * 3.4)
        self.play(FadeIn(ax), FadeIn(pt), run_time=0.8)
        self.say("Now suppose a row were 0.55, 0.55. Matching it would need a equals one over 0.55 to the four, minus "
                 "two: 8.93.", Create(want), FadeIn(info[0]), run_time=2)
        self.say("That dents the diagonals: not convex. The constraint binds at a equals six. The convex quartic can "
                 "only pinch in to 0.595 along the diagonal,", Create(got), FadeIn(info[1]), run_time=2)
        self.say("so the fitted envelope passes outside that point. The recipe refuses to dent, even if the data ask "
                 "it to. To fit such data, you'd need a richer, higher degree family.", FadeIn(info[2]))
        self.check("Why can't Step 5 get stuck in a local minimum?",
                   ["the data are rounded", "a convex quadratic objective over a convex feasible set",
                    "YALMIP tries many starting points", "the degree is even"], correct=1,
                   explanation=["f(xᵢ) is linear in the coefficients, so f_obj is a convex quadratic, and the SOS "
                                "constraint is a convex set. Every local minimum is global."])
        self.recap(["Eq. 8.21: f_obj = Σ (f(xᵢ) − 1)². Eq. 8.22: Hessian condition SOS. Eq. 8.23: minimise subject "
                    "to it.",
                    "Convex problem: global best fit, no initial guess. YALMIP → SDP → SeDuMi.",
                    "Toy fit: a = 0.753 (constraint inactive); a row at (0.55, 0.55) makes it bind at a = 6."],
                   next_up="Example 1: the Chapter 7 footing and caisson.")
