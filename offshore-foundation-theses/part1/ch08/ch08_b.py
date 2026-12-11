"""Part I, Chapter 8 (scenes 6-11): convexity. The chord definition (Eq. 8.7), the first-order condition
(Eq. 8.8), the second-order (Hessian) condition (Eq. 8.9), why convexity matters for implicit integration and how a
yield surface differs from a yield function, Model A's Hessian (Eq. 8.10) and why proving convexity is hard, and
well-behaved functions (Eq. 8.11).

Source: guide pp. 122-127 (thesis Section 8.4). The chord and tangent animations, the CPPM sketch and the
eigenvalue plot are drawn here from the guide's worked examples; the CPPM explainer is background."""
from ch08_common import *  # noqa: F401,F403


def bowl_axes(xr=(-1.5, 3.5, 1), yr=(-0.5, 9.5, 2), xl=6.0, yl=4.2):
    return plane_axes(xr, yr, xl, yl, "x", "f(x)")


# =====================================================================================
class S06_ConvexDefinition(C8Base):
    SECTION = "8.4 Convex sets and convex functions (Eq. 8.7)"

    def construct(self):
        self.hook("Stretch a string between two points on a curve. Does it ever dip below?",
                  ["That one question is the whole definition of convexity.",
                   "A bowl: never. A hill, a wave, a saddle: yes, somewhere.",
                   "And a single pair of points can prove a function is NOT convex. Watch Model A fail."])
        self.section("Section 6", "What 'convex' means",
                     "thesis Eq. 8.7 (Boyd & Vandenberghe 2004) · guide pp. 122–123")
        self.header("8.4 · Convex sets (guide p. 122)")
        self.tag("thesis")
        shapes = VGroup()
        good = [Circle(radius=0.9), Ellipse(width=2.6, height=1.0), RoundedRectangle(width=1.8, height=1.2,
                                                                                    corner_radius=0.4)]
        bad = [Annulus(inner_radius=0.5, outer_radius=0.9).set_fill(opacity=0),
               Difference(Circle(radius=0.9), Circle(radius=0.75).shift(RIGHT * 0.55)),
               Union(Circle(radius=0.6).shift(LEFT * 0.45), Circle(radius=0.6).shift(RIGHT * 0.45 + UP * 0.3))]
        for k, s in enumerate(good):
            s.set_stroke(GREEN, 4).set_fill(GREEN, 0.15).move_to(LEFT * 4.5 + RIGHT * k * 2.9 + UP * 1.2)
            shapes.add(s)
        for k, s in enumerate(bad):
            s.set_stroke(RED, 4).set_fill(RED, 0.15).move_to(LEFT * 4.5 + RIGHT * k * 2.9 + DOWN * 1.4)
            shapes.add(s)
        self.play(LaggedStart(*[DrawBorderThenFill(s) for s in shapes[:3]], lag_ratio=0.3), run_time=1.5)
        self.say("A convex set contains the whole straight segment between any two of its points. A disc, a ball, a "
                 "smooth cigar: all convex.")
        self.play(LaggedStart(*[DrawBorderThenFill(s) for s in shapes[3:]], lag_ratio=0.3), run_time=1.5)
        seg = Line(shapes[4].get_center() + UP * 0.6 + LEFT * 0.1, shapes[4].get_center() + DOWN * 0.6 + LEFT * 0.1,
                   color=GOLD, stroke_width=5)
        seg2 = Line(shapes[4].get_top() + DOWN * 0.15 + RIGHT * 0.25, shapes[4].get_bottom() + UP * 0.15 +
                    RIGHT * 0.25, color=GOLD, stroke_width=5)
        self.say("A ring, a crescent, a kidney, anything with a dent: not convex. You can always find two points "
                 "whose segment leaves the shape.", Create(seg2))
        self.remove(seg)
        self.clear_stage()
        self.header("8.4 · Convex function, Eq. 8.7 (guide p. 122)")
        self.tag("thesis")
        eq = MathTex(r"f\big(\lambda\vec x+(1-\lambda)\vec y\big)\ \le\ \lambda f(\vec x)+(1-\lambda)f(\vec y)",
                     font_size=42, color=INK).to_edge(UP, buff=1.25)
        eqn = MathTex(r"\forall\,\vec x,\vec y\in\text{dom}f,\ 0\le\lambda\le1\qquad(8.7)", font_size=34,
                      color=MUTED).next_to(eq, DOWN, buff=0.2)
        self.play(Write(eq), FadeIn(eqn), run_time=1.6)
        self.say("A convex function is defined through its graph. Equation 8.7, the standard definition from Boyd "
                 "and Vandenberghe, 2004, the reference text on convex optimisation used throughout the chapter.")
        ax = bowl_axes().shift(DOWN * 1.2 + LEFT * 2.6)
        g = ax[0].plot(lambda x: x * x, x_range=[-1.3, 3.0], color=ACCENT, stroke_width=4)
        self.play(FadeIn(ax), Create(g), run_time=1.2)
        x0, y0 = -1.0, 3.0
        chord = Line(ax[0].c2p(x0, x0 ** 2), ax[0].c2p(y0, y0 ** 2), color=GOLD, stroke_width=4)
        d1 = Dot(ax[0].c2p(x0, 1), color=GOLD)
        d2 = Dot(ax[0].c2p(y0, 9), color=GOLD)
        lam = ValueTracker(0.5)
        pg = always_redraw(lambda: Dot(ax[0].c2p(lam.get_value() * x0 + (1 - lam.get_value()) * y0,
                                                 (lam.get_value() * x0 + (1 - lam.get_value()) * y0) ** 2),
                                       color=ACCENT, radius=0.09))
        pc = always_redraw(lambda: Dot(ax[0].c2p(lam.get_value() * x0 + (1 - lam.get_value()) * y0,
                                                 lam.get_value() * 1 + (1 - lam.get_value()) * 9), color=GOLD,
                                       radius=0.09))
        gap = always_redraw(lambda: DashedLine(pg.get_center(), pc.get_center(), color=GREEN))
        notes = bullets(["**x, y**: two load states", "**λ** slides from y (λ = 0) to x (λ = 1)",
                         "**left side**: height of the graph", "**right side**: height of the chord",
                         "the domain must be **convex** itself"], width_chars=30, size=24
                        ).shift(RIGHT * 3.8 + DOWN * 0.9)
        self.say("x and y are any two points in the domain. In this chapter, two load states, vectors of normalised "
                 "V, H and M.", Create(chord), FadeIn(d1), FadeIn(d2), FadeIn(notes[0]))
        self.add(pg, pc, gap)
        self.say("Lambda is a weight between zero and one. As it runs from zero to one, the point slides along the "
                 "segment from y to x.", lam.animate.set_value(0.95), FadeIn(notes[1]), run_time=2.5)
        self.say("The left side is the height of the graph above that point. The right side is the height of the "
                 "chord, the straight line joining the two graph points.", lam.animate.set_value(0.1),
                 FadeIn(notes[2]), FadeIn(notes[3]), run_time=2.5)
        self.say("And the domain itself must be a convex set, otherwise the segment could leave it and the left side "
                 "wouldn't even be defined.", lam.animate.set_value(0.5), FadeIn(notes[4]), run_time=1.5)
        self.remove(pg, pc, gap)
        self.clear_stage()
        b = self.box("idea", "Stretch a string between any two points on the graph. For a convex function the string "
                     "never passes below the graph. The graph is a bowl, possibly with flat parts, but never a hill, "
                     "a saddle or a wave.", width_chars=56, size=30)
        self.play(FadeIn(b), run_time=0.8)
        self.say("In plain words: stretch a string between any two points on the graph. For a convex function, the "
                 "string never passes below the graph. A bowl, maybe with flat parts, but never a hill, a saddle or "
                 "a wave.")
        self.clear_stage()
        self.board("Worked example 1: f(x) = x² (guide p. 123)",
                   [(r"x=-1,\ y=3,\ \lambda=0.5\ \Rightarrow\ \text{midpoint }1",
                     "Take x equals minus one, y equals three, lambda a half. The midpoint is one."),
                    (r"f(1)=1", "The graph at the midpoint has height one."),
                    (r"\tfrac12 f(-1)+\tfrac12 f(3)=\tfrac12(1)+\tfrac12(9)=5",
                     "The chord at the midpoint has height five."),
                    (r"1\le5\quad\checkmark", "One is below five, so Equation 8.7 holds, as it does for every "
                                              "choice. x squared is convex.")],
                   kind="illustration")
        self.header("8.4 · Worked example 2: Model A along the V axis (guide p. 123)")
        self.tag("illustration")
        ax = plane_axes((0, 1, 0.25), (-1.1, 0.1, 0.5), 7.0, 4.2, r"\tilde V", r"f").shift(DOWN * 0.4 + LEFT * 1.6)
        Vs = np.linspace(0, 1, 200)
        g = curve(ax[0], Vs, modelA_82(Vs, 0 * Vs), color=ACCENT)
        self.play(FadeIn(ax), Create(g), run_time=1.4)
        self.say("Now Model A, Equation 8.2, along the vertical axis, with H and M zero. There f is minus sixteen V "
                 "squared, one minus V squared: a valley shaped like a W, upside down.")
        p0, p2 = ax[0].c2p(0, 0), ax[0].c2p(0.2, modelA_82(0.2, 0))
        mid_g = Dot(ax[0].c2p(0.1, modelA_82(0.1, 0)), color=RED, radius=0.09)
        mid_c = Dot(ax[0].c2p(0.1, (0 + modelA_82(0.2, 0)) / 2), color=GOLD, radius=0.09)
        ch = Line(p0, p2, color=GOLD, stroke_width=4)
        vals = MathTex(r"f(0)=0,\ \ f(0.2)=-0.4096", r"\\ \text{chord at }0.1:\ -0.2048", r"\\ f(0.1)=-0.1296",
                       font_size=32, color=INK).shift(RIGHT * 4.0 + UP * 0.6)
        vals[2].set_color(RED)
        self.say("Take V equals zero and V equals 0.2. f of zero is zero; f of 0.2 is minus 0.4096.",
                 Create(ch), FadeIn(vals[0]))
        self.say("At the midpoint, 0.1, the chord is at minus 0.2048.", FadeIn(mid_c), FadeIn(vals[1]))
        self.say("But the graph is at minus 0.1296, which is ABOVE the chord.", FadeIn(mid_g), FadeIn(vals[2]))
        self.play(Indicate(mid_g, color=RED, scale_factor=1.6), run_time=1.0)
        self.say("So Equation 8.7 fails. Equation 8.2 is not a convex function, and this one pair of points proves "
                 "it. One counterexample is enough to sink convexity. Remember that.")
        self.check("To prove a function is NOT convex, you need…",
                   ["checks at infinitely many points", "one pair of points whose chord dips below the graph",
                    "its Hessian at the origin", "a plot of the level set"], correct=1,
                   explanation=["A single counterexample to Eq. 8.7 is a complete proof of non-convexity. Proving "
                                "convexity is the hard direction."])
        self.recap(["Convex set: contains every segment between its points.",
                    "Convex function (Eq. 8.7): every chord lies on or above the graph.",
                    "x² passes; Model A (Eq. 8.2) fails between Ṽ = 0 and 0.2."],
                   next_up="Two easier tests: tangents and curvature.")


# =====================================================================================
class S07_FirstOrder(C8Base):
    SECTION = "8.4 The first-order condition (Eq. 8.8)"

    def construct(self):
        self.hook("Put a ruler flat against a bowl, anywhere. Where is the rest of the bowl?",
                  ["Above the ruler. Always.",
                   "That's the second way to say 'convex', and it will turn out to be the key to thermodynamics.",
                   "And inside it hides the trick of the whole chapter: a perfect square."])
        self.section("Section 7", "Tangents stay below: the first-order condition",
                     "thesis Eq. 8.8 · guide pp. 123–124")
        self.header("8.4 · Eq. 8.8 (guide p. 123)")
        self.tag("thesis")
        eq = MathTex(r"f(\vec y)\ \ge\ f(\vec x)+\nabla f(\vec x)^{\top}(\vec y-\vec x)\qquad(8.8)", font_size=46,
                     color=INK).to_edge(UP, buff=1.3)
        self.play(Write(eq), run_time=1.4)
        self.say("If f is differentiable, an equivalent test asks: does every tangent plane stay on or below the "
                 "graph? That's Equation 8.8, the first order condition.")
        rows = table([["Symbol", "Meaning"],
                      ["∇f(x)", "gradient: steepest increase; on a yield surface, the outward normal"],
                      ["∇f(x)ᵀ(y − x)", "slope towards y, times the distance (a dot product)"],
                      ["right side", "the tangent plane at x, evaluated at y (first-order Taylor)"]],
                     [3.4, 9.0], size=22).next_to(eq, DOWN, buff=0.5)
        self.play(FadeIn(rows), run_time=0.8)
        self.say("Nabla f is the gradient, the column of first partial derivatives. It points where f increases "
                 "fastest, and on a yield surface it's the outward normal.")
        self.say("The transpose makes a dot product: the slope of f towards y, times the distance. And the whole "
                 "right side is the tangent plane at x, evaluated at y.")
        self.clear_stage()
        self.header("8.4 · Tangent lines under x² (illustration)")
        self.tag("illustration")
        ax = bowl_axes().shift(DOWN * 0.4)
        g = ax[0].plot(lambda x: x * x, x_range=[-1.3, 3.0], color=ACCENT, stroke_width=4)
        self.play(FadeIn(ax), Create(g), run_time=1.0)
        xt = ValueTracker(-0.8)
        tan = always_redraw(lambda: ax[0].plot(lambda y: xt.get_value() ** 2 + 2 * xt.get_value() *
                                               (y - xt.get_value()), x_range=[max(-1.5, xt.get_value() - 1.1),
                                                                          min(3.4, xt.get_value() + 1.1)], color=GOLD,
                                               stroke_width=3))
        dot = always_redraw(lambda: Dot(ax[0].c2p(xt.get_value(), xt.get_value() ** 2), color=GOLD))
        self.add(tan, dot)
        self.say("Slide a tangent line along x squared. However you move it, the graph stays on or above it.",
                 xt.animate.set_value(2.6), run_time=4)
        self.remove(tan, dot)
        self.clear_stage()
        self.board("Why Eq. 8.8 follows from Eq. 8.7 (derivation in the guide, p. 123)",
                   [(r"f(\vec x+t(\vec y-\vec x))\le(1-t)f(\vec x)+t f(\vec y),\quad 0<t\le1",
                     "Write the point on the segment as x plus t times y minus x. That's Equation 8.7 with lambda "
                     "equal to one minus t."),
                    (r"\frac{f(\vec x+t(\vec y-\vec x))-f(\vec x)}{t}\le f(\vec y)-f(\vec x)",
                     "Subtract f of x from both sides and divide by t."),
                    (r"t\to0:\quad \nabla f(\vec x)^{\top}(\vec y-\vec x)\le f(\vec y)-f(\vec x)",
                     "Now let t shrink to zero. The left side becomes the directional derivative: gradient dot y "
                     "minus x. And that's Equation 8.8. The reverse also holds, so for differentiable functions the "
                     "two definitions are equivalent.")],
                   kind="derivation")
        self.board("The gap is a perfect square (guide p. 124)",
                   [(r"f(x)=x^2,\quad x=1:\ \text{tangent }1+2(y-1)=2y-1",
                     "Take x squared at x equals one. Its tangent line is one plus two times y minus one, which is "
                     "two y minus one."),
                    (r"y^2-(2y-1)=(y-1)^2\ \ge\ 0",
                     "The gap between the graph and the tangent is y squared minus two y plus one. That's y minus "
                     "one, squared. And a square can never be negative!"),
                    (r"\text{square }\Rightarrow\ \text{never negative}",
                     "Writing a quantity as a square, or a sum of squares, is the simplest possible proof that it's "
                     "never negative. That idea drives this entire chapter.")],
                   kind="illustration")
        b = self.box("thesis", "Eq. 8.8 returns in Eq. 8.17, where it shows that a convex yield function keeps the "
                     "whole elastic region on one side of the tangent plane at any point of the yield surface: the "
                     "geometric heart of thermodynamic consistency.", width_chars=56, size=28, title="Coming back later")
        self.play(FadeIn(b), run_time=0.8)
        self.say("And file Equation 8.8 away carefully. It comes back in Equation 8.17, where it shows that a convex "
                 "yield function keeps the whole elastic region on one side of the tangent plane. That's the heart "
                 "of thermodynamic consistency.")
        self.clear_stage()
        self.recap(["First-order condition (Eq. 8.8): every tangent plane lies on or below the graph.",
                    "It follows from Eq. 8.7 by letting the chord shrink (t → 0).",
                    "For x²: graph minus tangent = (y − 1)², a square, so never negative."],
                   next_up="The most practical test of all: the Hessian.")


# =====================================================================================
class S08_Hessian(C8Base):
    SECTION = "8.4 The second-order condition and the Hessian (Eq. 8.9)"

    def construct(self):
        self.hook("In one variable, convex means f'' ≥ 0. What's the 3D version?",
                  ["You can't just take 'the' second derivative of a function of three loads.",
                   "There are nine of them, arranged in a matrix: the Hessian.",
                   "And 'curving up in every direction' turns into a statement about that matrix."])
        self.section("Section 8", "Curving up in every direction: the Hessian",
                     "thesis Eq. 8.9 · guide pp. 124–125")
        self.header("8.4 · The Hessian (guide p. 124)")
        self.tag("thesis")
        hm = MathTex(r"\nabla^2 f(\vec x)=\begin{bmatrix}\frac{\partial^2 f}{\partial x_1^2}&\cdots&"
                     r"\frac{\partial^2 f}{\partial x_1\partial x_n}\\\vdots&\ddots&\vdots\\"
                     r"\frac{\partial^2 f}{\partial x_n\partial x_1}&\cdots&\frac{\partial^2 f}{\partial x_n^2}"
                     r"\end{bmatrix}", font_size=40, color=INK).shift(UP * 0.9 + LEFT * 2.8)
        txt = para("an n × n **symmetric** matrix of second partial derivatives: how f **curves** in each direction",
                   width_chars=28, size=26).next_to(hm, RIGHT, buff=0.6)
        self.play(Write(hm), FadeIn(txt), run_time=1.6)
        self.say("If f is twice differentiable, the most practical test uses its Hessian, nabla squared f: the n by n "
                 "symmetric matrix whose entry in row i, column j is the second partial derivative of f with respect "
                 "to x i and x j. It describes how the function curves.")
        eq = MathTex(r"\vec y^{\top}\,\nabla^2 f(\vec x)\,\vec y\ \ge\ 0\qquad\forall\,\vec x,\ \vec y\qquad(8.9)",
                     font_size=46, color=GOLD).shift(DOWN * 1.6)
        self.say("And the test, Equation 8.9: y transpose, Hessian, y, at least zero, for every point x and every "
                 "direction y. Here y is a direction in load space, not a second load state.", Write(eq))
        self.clear_stage()
        self.definition("Positive semidefinite (PSD)",
                        "A symmetric matrix A is positive semidefinite if yᵀAy ≥ 0 for every vector y, and positive "
                        "definite if yᵀAy > 0 for every non-zero y.",
                        formula=r"\vec y^{\top}\mathbf A\vec y\ge0\ \ \forall\vec y\iff\text{all eigenvalues}\ "
                                r"\mu_i\ge0",
                        spoken="A symmetric matrix is positive semidefinite if the quadratic form y transpose A y is "
                               "never negative, and positive definite if it's strictly positive for every non zero "
                               "y. So Equation 8.9 says: the Hessian is positive semidefinite everywhere. One way to "
                               "check it: all eigenvalues non negative.",
                        note="thesis Eq. 8.9, the second-order condition (Boyd & Vandenberghe 2004) · guide p. 124")
        self.why("Why on earth does a MATRIX being positive semidefinite mean the function is a BOWL?",
                 ["Restrict f to a **straight line** through x in direction y: **φ(t) = f(x + t y)**.",
                  "The **chain rule** gives **φ″(t) = yᵀ ∇²f(x + t y) y**.",
                  "One variable: convex ⇔ **φ″ ≥ 0**. Many variables: convex ⇔ convex along **every line**.",
                  "So Eq. 8.9 is just **f″ ≥ 0** applied along **every line through every point** (background)."],
                 kind="BUT WHY?")
        self.board("Why the eigenvalue check works (background, guide p. 124)",
                   [(r"\mathbf A=\mathbf Q\,\mathrm{diag}(\mu_1,\dots,\mu_n)\,\mathbf Q^{\top}",
                     "A symmetric matrix can always be diagonalised by rotating to its eigenvectors."),
                    (r"\vec y=\textstyle\sum_i c_i\vec q_i\ \Rightarrow\ \vec y^{\top}\mathbf A\vec y="
                     r"\sum_i\mu_i c_i^2",
                     "Write y in terms of the eigenvectors with components c i. The quadratic form becomes a "
                     "weighted sum of squares: mu i times c i squared."),
                    (r"\sum_i\mu_ic_i^2\ge0\ \ \forall c\iff\mu_i\ge0\ \ \forall i",
                     "That's non negative for every choice of the c's exactly when every eigenvalue mu is non "
                     "negative. Squares again!")],
                   kind="background")
        self.header("8.4 · Two matrices (worked example in the guide, p. 124)")
        self.tag("illustration")
        mL = MathTex(r"\begin{bmatrix}2&1\\1&2\end{bmatrix}", font_size=54, color=GREEN).shift(LEFT * 4 + UP * 1.4)
        mR = MathTex(r"\begin{bmatrix}1&2\\2&1\end{bmatrix}", font_size=54, color=RED).shift(RIGHT * 1.5 + UP * 1.4)
        tL = para("eigenvalues **1** and **3** → positive definite", width_chars=22, size=24).next_to(mL, DOWN)
        tR = para("eigenvalues **3** and **−1** → NOT PSD. y = (1, −1): 1 − 2 − 2 + 1 = **−2**", width_chars=30,
                  size=24).next_to(mR, DOWN)
        self.play(Write(mL), Write(mR), run_time=1.2)
        self.say("The left matrix has eigenvalues one and three, so it's positive definite.", FadeIn(tL))
        self.say("The right one has eigenvalues three and minus one, so it's not positive semidefinite. The "
                 "direction one, minus one gives one minus two minus two plus one: minus two.", FadeIn(tR))
        sad = MathTex(r"f=0.5x_1^2+2x_1x_2+0.5x_2^2:\quad x_1=x_2=t\Rightarrow3t^2,\quad x_1=-x_2=t\Rightarrow-t^2",
                      font_size=32, color=INK).shift(DOWN * 1.3)
        self.say("The right matrix is the Hessian of a saddle: along x one equals x two it curves up, three t "
                 "squared, but along x one equals minus x two it curves down, minus t squared.", Write(sad))
        rule = MathTex(r"\begin{bmatrix}a&b\\b&c\end{bmatrix}\ \text{PSD}\iff a\ge0,\ c\ge0,\ ac-b^2\ge0",
                       font_size=36, color=GOLD).shift(DOWN * 2.5)
        self.say("A quick rule for two by two: positive semidefinite exactly when both diagonal entries are non "
                 "negative and the determinant, a c minus b squared, is non negative.", Write(rule))
        self.clear_stage()
        self.header("8.4 · 'Globally convex' (guide p. 125)")
        self.tag("thesis")
        gl = table([["Loads", "n"], ["(V, H, M)", "3"], ["(V, Hx, Hy, Mx, My, Q)", "up to 6"]], [6.0, 2.4], size=26)
        self.play(FadeIn(gl), run_time=0.8)
        self.say("In this thesis, a globally convex function is one that's convex in the whole of R to the n, where n "
                 "is the number of load and moment components: three for V, H, M, and up to six with both "
                 "horizontal loads, both moments and the torsion Q.")
        self.check("Is the matrix [[4, 3], [3, 2]] positive semidefinite?",
                   ["Yes, both diagonal entries are positive", "No, ac − b² = 8 − 9 < 0",
                    "Yes, it is symmetric", "Only if 4 > 3"], correct=1,
                   explanation=["The diagonal test alone isn't enough. The determinant is 4 times 2 minus 9, which "
                                "is minus 1, so one eigenvalue is negative."])
        self.recap(["Hessian ∇²f: the symmetric matrix of second derivatives.",
                    "Second-order condition (Eq. 8.9): yᵀ∇²f y ≥ 0 for all x and y, i.e. PSD everywhere.",
                    "Same as f″ ≥ 0 along every line; check with eigenvalues ≥ 0.",
                    "2×2 rule: a ≥ 0, c ≥ 0, ac − b² ≥ 0."],
                   next_up="Why convexity matters to a computer, and why a convex surface isn't enough.")


# =====================================================================================
class S09_WhyConvexity(C8Base):
    SECTION = "8.4 Why convexity matters; yield surface versus yield function"

    def construct(self):
        self.hook("The envelope looks perfectly convex. So the yield function must be convex too… right?",
                  ["Wrong! And the difference trips up computers.",
                   "A computer's iterations wander OUTSIDE the envelope, where you never look.",
                   "Let's see why the function has to behave there too."])
        self.section("Section 9", "Why computers need convexity",
                     "thesis Section 8.4 · guide p. 125")
        self.header("8.4 · Implicit integration (guide p. 125)")
        self.tag("thesis")
        rows = table([["f < 0", "elastic"], ["f = 0", "yielding"], ["f > 0", "not admissible"]], [2.4, 4.2],
                     size=26).shift(UP * 1.6 + LEFT * 3.6)
        self.play(FadeIn(rows), run_time=0.6)
        self.say("In a macro element model the envelope becomes a yield function: f below zero is elastic, f equal "
                 "to zero is yielding, f above zero is not admissible.")
        th = para("A convex yield function allows efficient **implicit** elasto-plastic integration, such as the "
                  "**closest point projection method (CPPM)**, Simo & Taylor 1985. Panteghini & Lagioia (2014) "
                  "reported **instabilities** with yield functions **not convex in their entire domain**, f > 0 "
                  "included.", width_chars=40, size=24).shift(RIGHT * 3.0 + UP * 1.0)
        self.say("A convex yield function allows efficient implicit integration algorithms, such as the closest "
                 "point projection method, C P P M, from Simo and Taylor, 1985.", FadeIn(th))
        self.say("And Panteghini and Lagioia, 2014, reported numerical instabilities with yield functions that are "
                 "not convex in their entire domain: that is, where f is above zero as well as on the surface.")
        self.clear_stage()
        self.header("8.4 · How CPPM uses convexity (background, guide p. 125)")
        self.tag("background")
        ax = plane_axes((-1.6, 2.2, 1), (-1.4, 1.8, 1), 5.6, 4.6, r"P_1", r"P_2", numbers=False).shift(LEFT * 3)
        th_ = np.linspace(0, TAU, 160)
        surf = poly_from_points(ax[0], np.c_[1.1 * np.cos(th_), 0.8 * np.sin(th_)], color=ACCENT)
        self.play(FadeIn(ax), Create(surf), run_time=1.0)
        start = Dot(ax[0].c2p(0.6, 0.4), color=INK)
        trial = Dot(ax[0].c2p(1.8, 1.4), color=RED)
        arr = Arrow(start.get_center(), trial.get_center(), buff=0.1, color=RED, stroke_width=4)
        s1 = bullets(["**1** assume elastic → **trial** state", "**2** trial outside (f > 0)? correct it",
                      "**3** Newton iterations, using **∇f** and **∇²f**", "iterates often lie **outside** the surface",
                      "convex everywhere → **unique** closest point, good iterations"], width_chars=34, size=24
                     ).shift(RIGHT * 3.4)
        self.say("In each load step, the algorithm first assumes an elastic response and computes a trial state.",
                 FadeIn(start), GrowArrow(arr), FadeIn(trial), FadeIn(s1[0]))
        # closest point (with identity metric) on the ellipse to the trial point
        tt = np.linspace(0, TAU, 2000)
        pts = np.c_[1.1 * np.cos(tt), 0.8 * np.sin(tt)]
        k = np.argmin(np.sum((pts - [1.8, 1.4]) ** 2, axis=1))
        cp = Dot(ax[0].c2p(*pts[k]), color=GREEN)
        it = VGroup(*[Dot(ax[0].c2p(*(np.array([1.8, 1.4]) * (1 - w) + pts[k] * w)), color=GOLD, radius=0.05)
                      for w in (0.35, 0.65, 0.88)])
        self.say("If the trial state lies outside the surface, a plastic correction returns it to the surface, by "
                 "solving non linear equations, usually with Newton's method. C P P M looks for the closest point, "
                 "measured with the elastic stiffness.", FadeIn(s1[1]), FadeIn(s1[2]))
        self.say("Those equations use the gradient and the Hessian of f, and look where the Newton iterates are: "
                 "outside the surface, in the region f greater than zero.", LaggedStart(*[FadeIn(d) for d in it],
                                                                                     lag_ratio=0.4),
                 FadeIn(s1[3]), run_time=2)
        self.say("If f is convex everywhere, the closest point is unique and the iterations behave. If f is not "
                 "convex outside the surface, the iterates can be pushed the wrong way, or converge to a wrong "
                 "point.", FadeIn(cp), FadeIn(s1[4]))
        self.say("That's why convexity is needed where f is positive, not only on the envelope.")
        self.clear_stage()
        self.header("8.4 · Yield surface versus yield function (guide p. 125)")
        self.tag("thesis")
        a1 = para("**Yield surface** = 0-level set {f = 0}. Elastic region + surface = 0-sublevel set {f ≤ 0}.",
                  width_chars=60, size=28).to_edge(UP, buff=1.3)
        imp = MathTex(r"f\ \text{convex}\ \Rightarrow\ \text{yield surface convex}", font_size=44, color=GREEN)
        nimp = MathTex(r"\text{yield surface convex}\ \not\Rightarrow\ f\ \text{convex}", font_size=44, color=RED)
        VGroup(imp, nimp).arrange(DOWN, buff=0.5).next_to(a1, DOWN, buff=0.6)
        self.play(FadeIn(a1), run_time=0.6)
        self.say("A yield surface is the zero level set of a yield function. And f less than or equal to zero is a "
                 "sublevel set: the envelope plus the elastic region inside it.")
        self.say("Now the key facts, from convex analysis. If f is convex, the yield surface is necessarily convex.",
                 Write(imp))
        self.say("But a convex yield surface does not mean f is convex.", Write(nimp))
        self.clear_stage()
        self.board("Why a convex f has a convex sublevel set (derivation in the guide)",
                   [(r"f(\vec x)\le0,\quad f(\vec y)\le0", "Take two points inside or on the surface."),
                    (r"f(\lambda\vec x+(1-\lambda)\vec y)\le\lambda f(\vec x)+(1-\lambda)f(\vec y)",
                     "Apply Equation 8.7."),
                    (r"\le\lambda\cdot0+(1-\lambda)\cdot0=0",
                     "Both terms on the right are at most zero, so the whole right side is at most zero."),
                    (r"\Rightarrow\ \text{every point between them is inside}",
                     "So every point between them is inside too. The set is convex.")],
                   kind="derivation")
        self.why("Why does the converse fail?",
                 ["The surface only records **where f = 0**.",
                  "Convexity of the **function** concerns its values **everywhere**.",
                  "**Eqs 8.2 and 8.5** draw the **same cigar** (a convex set) for 0 ≤ Ṽ ≤ 1,",
                  "yet **Eq. 8.2 is not convex** (our chord example), while **Eq. 8.5 is**. Next scene proves it."],
                 kind="BUT WHY?")
        self.check("A computer only ever evaluates f at load states inside or on the envelope. True or false?",
                   ["True", "False: Newton iterates often lie outside, where f > 0"], correct=1,
                   explanation=["Trial states and iterates of an implicit algorithm sit outside the surface, so f "
                                "must behave there as well."])
        self.recap(["Implicit algorithms (CPPM) need f convex everywhere, including f > 0.",
                    "Convex f ⇒ convex yield surface; not the other way round.",
                    "Eqs 8.2 and 8.5: same cigar, different convexity."],
                   next_up="Model A's Hessian, and why proving convexity is hard.")


# =====================================================================================
class S10_ModelAHessian(C8Base):
    SECTION = "8.4 Model A fails the Hessian test (Eq. 8.10)"

    def construct(self):
        self.hook("Model A curves up nicely in the middle. What happens near the tips, where wind turbines live?",
                  ["We'll compute its Hessian by hand: it's surprisingly friendly, a diagonal matrix.",
                   "Then we'll find the exact loads where it stops being convex.",
                   "Spoiler: offshore wind foundations sit right in the bad zone."])
        self.section("Section 10", "Model A's Hessian, and Eq. 8.5",
                     "thesis Eq. 8.10, Fig. 8.1 · guide p. 126")
        self.board("Hessian of Eq. 8.2, order (H̃, M̃, Ṽ) (derivation in the guide)",
                   [(r"f=\tilde H^2+\tilde M^2-16\tilde V^2(1-\tilde V)^2",
                     "Each variable sits in its own term, so all the mixed second derivatives vanish. The Hessian is "
                     "diagonal."),
                    (r"\frac{\partial^2f}{\partial\tilde H^2}=\frac{\partial^2f}{\partial\tilde M^2}=2",
                     "The H and M entries are both two."),
                    (r"\frac{d^2}{d\tilde V^2}\big[16(\tilde V^2-2\tilde V^3+\tilde V^4)\big]="
                     r"16(2-12\tilde V+12\tilde V^2)",
                     "For the vertical term, expand V squared times one minus V squared, and differentiate twice."),
                    (r"=32(6\tilde V^2-6\tilde V+1)", "That's thirty two times six V squared minus six V plus one."),
                    (r"\nabla^2f=\begin{bmatrix}2&0&0\\0&2&0\\0&0&-32(6\tilde V^2-6\tilde V+1)\end{bmatrix}"
                     r"\quad(8.10)",
                     "With the minus sign in f, we get Equation 8.10.")],
                   kind="derivation")
        self.header("8.4 · Its eigenvalue against Ṽ (thesis Fig. 8.1, values worked in the guide)")
        self.tag("worked")
        ax = plane_axes((0, 1, 0.25), (-34, 20, 10), 7.6, 4.4, r"\tilde V", r"\mu_3").shift(DOWN * 0.5 + LEFT * 1.6)
        Vs = np.linspace(0, 1, 200)
        g = curve(ax[0], Vs, modelA_eig(Vs), color=ACCENT)
        zero = DashedLine(ax[0].c2p(0, 0), ax[0].c2p(1, 0), color=MUTED)
        self.play(FadeIn(ax), Create(zero), run_time=0.8)
        self.say("A diagonal matrix's eigenvalues are its diagonal entries: two, two, and minus thirty two, six V "
                 "squared minus six V plus one. Let's plot that third one.", Create(g), run_time=2)
        r1, r2 = A_ROOTS
        good = Rectangle(width=ax[0].c2p(r2, 0)[0] - ax[0].c2p(r1, 0)[0], height=4.2, fill_color=GREEN,
                         fill_opacity=0.12, stroke_width=0).move_to(ax[0].c2p((r1 + r2) / 2, -7))
        bad1 = Rectangle(width=ax[0].c2p(r1, 0)[0] - ax[0].c2p(0, 0)[0], height=4.2, fill_color=RED,
                         fill_opacity=0.15, stroke_width=0).move_to(ax[0].c2p(r1 / 2, -7))
        bad2 = bad1.copy().move_to(ax[0].c2p((1 + r2) / 2, -7))
        info = VGroup(MathTex(r"\mu_3(0)=\mu_3(1)=-32", font_size=30, color=RED),
                      MathTex(r"\mu_3(0.5)=+16", font_size=30, color=GREEN),
                      MathTex(r"\text{roots }\tilde V=\tfrac{3\pm\sqrt3}{6}=0.2113,\ 0.7887", font_size=30,
                              color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 4.3 + UP * 0.5)
        self.say("It's minus thirty two at both ends, V equals zero and one,", FadeIn(info[0]))
        self.say("and peaks at plus sixteen at V equals a half.", FadeIn(info[1]))
        self.say("The quadratic six V squared minus six V plus one has roots three plus or minus root three, over "
                 "six: 0.2113 and 0.7887.", FadeIn(info[2]), FadeIn(good), FadeIn(bad1), FadeIn(bad2))
        self.say("So Equation 8.2 is convex only for V between 0.21 and 0.79. That's why Equation 8.5 is generally "
                 "recommended for numerical modelling.")
        wind = self.box("caution", "Offshore wind foundations usually carry vertical loads small compared with their "
                        "capacity: exactly the red zone Ṽ < 0.21, where the test fails.", width_chars=34, size=24,
                        title="In plain words (guide)").shift(RIGHT * 4.2 + DOWN * 1.9)
        self.say("In plain words: along H and M, Equation 8.2 is a bowl everywhere. Along V it's a bowl only in the "
                 "middle, and curves the wrong way near both tips.", FadeIn(wind))
        self.say("And here's the sting. Offshore wind turbine foundations usually carry vertical loads that are "
                 "small compared with their capacity. That's exactly the region below 0.21 where the test fails.")
        self.clear_stage()
        self.board("Eq. 8.5's eigenvalues: 0, 8 and 1/r (derivation in the guide)",
                   [(r"f=r-4\tilde V+4\tilde V^2,\quad r=\sqrt{\tilde H^2+\tilde M^2}",
                     "Now Equation 8.5. Write r for root H squared plus M squared."),
                    (r"\frac{d^2}{d\tilde V^2}(-4\tilde V+4\tilde V^2)=8",
                     "The vertical part has second derivative eight, and no coupling with H or M."),
                    (r"\frac{\partial^2 r}{\partial\tilde H^2}=\frac{\tilde M^2}{r^3},\ "
                     r"\frac{\partial^2 r}{\partial\tilde M^2}=\frac{\tilde H^2}{r^3},\ "
                     r"\frac{\partial^2 r}{\partial\tilde H\partial\tilde M}=-\frac{\tilde H\tilde M}{r^3}",
                     "For r, the second derivatives are M squared over r cubed, H squared over r cubed, and minus H M "
                     "over r cubed."),
                    (r"\det=0,\ \ \text{trace}=\frac1r\ \Rightarrow\ \mu=0,\ \frac1r",
                     "That two by two block has determinant zero and trace one over r, so its eigenvalues are zero "
                     "and one over r."),
                    (r"\text{eigenvalues: }0,\ 8,\ 1/r\ \ge0",
                     "So the three eigenvalues are zero, eight and one over r. All non negative! The zero belongs to "
                     "the radial direction, along which r grows linearly, like the side of a cone.")],
                   kind="derivation")
        self.why("But at H̃ = M̃ = 0, r = 0 and 1/r is undefined. Is Eq. 8.5 still convex on the axis?",
                 ["Use the **definition**, Eq. 8.7, instead of the Hessian.",
                  "r is the **length** of the vector (H̃, M̃).",
                  "**Triangle inequality**: ‖λa + (1 − λ)b‖ ≤ λ‖a‖ + (1 − λ)‖b‖. That **is** Eq. 8.7 for r.",
                  "So **Eq. 8.5 is convex everywhere**. Its weak spot is elsewhere: on the axis its **gradient** "
                  "is undefined (Section 11)."],
                 kind="BUT HOW?")
        self.header("8.4 · Proving convexity is the hard direction (guide pp. 126–127)")
        self.tag("thesis")
        hard = bullets(["Eqs **8.3, 8.4, 8.6** can be shown **not** globally convex.",
                        "**Non-convexity**: one counterexample is enough.",
                        "**Convexity**: the Hessian must be PSD at **infinitely many** points.",
                        "No **finite** set of checks, however large, is a proof.",
                        "A few 2D sections that '**look** convex' prove nothing either.",
                        "An **analytical** approach is needed: the rest of the chapter builds one, with the proof "
                        "produced **together with** the formula."], width_chars=60, size=27)
        for i, b in enumerate(hard):
            self.say(["As for the other formulas, Equations 8.3, 8.4 and 8.6 can all be shown not to be globally "
                      "convex.",
                      "And notice the asymmetry. Proving non convexity is easy: one counterexample, like our chord.",
                      "Proving convexity is much harder, especially when the Hessian isn't constant, like Equation "
                      "8.10. It has to be positive semidefinite over the entire domain, infinitely many points.",
                      "A check at some finite number of points, no matter how many, cannot rigorously prove it.",
                      "And a plot of a few two dimensional sections that look convex proves neither that the full "
                      "surface is convex, nor that the function behind it is.",
                      "An analytical approach is required. And the rest of the chapter builds one in which the proof "
                      "comes out automatically, together with the formula."][i], FadeIn(b, shift=RIGHT * 0.2))
        self.check("A student checks a quartic's Hessian at a million random load states and finds it PSD every "
                   "time. Has she proved convexity?",
                   ["Yes", "No: a non-convex patch could hide between samples"], correct=1,
                   explanation=["A finite sample can't cover infinitely many points. A certificate, such as writing "
                                "sᵀ∇²f s as a sum of squares, proves it for every x and s. That's guide question 2."])
        self.recap(["Eq. 8.10: Model A's Hessian is diag(2, 2, −32(6Ṽ² − 6Ṽ + 1)).",
                    "Convex only for 0.21 ≤ Ṽ ≤ 0.79 (Fig. 8.1): not where wind foundations work.",
                    "Eq. 8.5: eigenvalues 0, 8, 1/r, and the triangle inequality covers the axis: convex.",
                    "Non-convexity needs one counterexample; convexity needs an analytical proof."],
                   next_up="Well-behaved functions, and the complex-number bug in Eq. 8.11.")


# =====================================================================================
class S11_WellBehaved(C8Base):
    SECTION = "8.5 Well-behaved functions (Eq. 8.11)"

    def construct(self):
        self.hook("Is the load state inside or outside the envelope? The formula answers: 0.018 − 0.042i.",
                  ["That's not a joke. It's what a real published formula returns for an ordinary load.",
                   "A complex number can't be compared with zero. Inside? Outside? Nobody knows.",
                   "Time to define 'well-behaved' properly."])
        self.section("Section 11", "Well-behaved functions",
                     "thesis Eq. 8.11 · guide p. 127")
        self.definition("Well-behaved function (this chapter)",
                        "Continuous and real-valued in all of ℝⁿ, with a gradient and Hessian that are also continuous "
                        "and real-valued in ℝⁿ.",
                        spoken="In this chapter, a well behaved function is continuous and real valued in all of R "
                               "to the n, with a gradient and Hessian that are also continuous and real valued "
                               "everywhere.",
                        note="thesis Section 8.5 · guide p. 127")
        self.header("8.5 · Why each part is needed (guide p. 127)")
        self.tag("thesis")
        need = table([["Requirement", "Because"],
                      ["continuous", "ease of numerical implementation"],
                      ["real-valued", "inside or outside means comparing f with 0: impossible if f is complex"],
                      ["gradient and Hessian", "integration algorithms use them, wherever their iterates go"]],
                     [4.0, 8.6], size=23)
        self.play(FadeIn(need), run_time=0.8)
        self.say("Continuity is needed for ease of numerical implementation. Real values are needed to evaluate the "
                 "yield surface at all: deciding inside or outside means comparing f with zero, which is impossible "
                 "if f is a complex number.")
        self.say("And the gradient and Hessian must behave wherever an integration algorithm's iterates go, which, as "
                 "we just saw, includes outside the surface.")
        self.clear_stage()
        self.header("8.5 · Eq. 8.11: the HM-based form for Ṽ > 0.5 (guide p. 127)")
        self.tag("thesis")
        eq = MathTex(r"f=|\tilde H^*|^{1.63}+(\tilde M^*)^{1.63}-0.1\,\tilde H^*\tilde M^*-1,\quad"
                     r"\tilde H^*=\frac{\tilde H}{1-\tilde V^{4.69}},\ \tilde M^*=\frac{\tilde M}{1-\tilde V^{2.12}}"
                     r"\quad(8.11)", font_size=34, color=INK).to_edge(UP, buff=1.3)
        self.play(Write(eq), run_time=1.6)
        self.say("Unfortunately, the HM based formulas tend not to be well behaved. Take Equation 8.6 above V equals a "
                 "half, with a equal to 1.63 and two b equal to minus 0.1. That's Equation 8.11.")
        d1 = self.box("caution", "**Not real-valued** for M̃ < 0 or Ṽ < 0: a negative number to a fractional power "
                      "is complex. The absolute value protects H̃* but not M̃*; Ṽ^4.69 and Ṽ^2.12 are complex for "
                      "negative Ṽ.", width_chars=40, size=23, title="Defect 1").shift(LEFT * 3.3 + DOWN * 0.7)
        d2 = self.box("caution", "**Singular** at Ṽ = 1: both denominators vanish, so the function and its gradient "
                      "blow up there.", width_chars=34, size=23, title="Defect 2").shift(RIGHT * 3.6 + DOWN * 0.7)
        self.say("Two defects follow. One: it's not real valued for negative M or negative V, because raising a "
                 "negative number to a fractional power gives a complex value. The absolute value protects H star, "
                 "but not M star. This is a common theme in the HM based group, which uses fractional exponents "
                 "extensively.", FadeIn(d1))
        self.say("Two: the scaling creates a singularity in the function and its gradient at V equals one, where both "
                 "denominators vanish.", FadeIn(d2))
        self.clear_stage()
        d, ms, z = guide_complex_example()
        self.board("Worked example: Ṽ = 0.6, M̃ = −0.1 (guide p. 127)",
                   [(rf"1-0.6^{{2.12}}={d:.3f}", "Take V equals 0.6 and M equals minus 0.1. The denominator for M "
                                                 "is one minus 0.6 to the 2.12: 0.661."),
                    (rf"\tilde M^*=-0.1/{d:.3f}={ms:.3f}", "So M star is minus 0.151."),
                    (rf"(-0.151)^{{1.63}}={z.real:.3f}{z.imag:+.3f}\,i",
                     "Raise that to the power 1.63 and you get the complex number 0.018 minus 0.042 i. That's the "
                     "principal value a program such as MATLAB returns."),
                    (r"f\in\mathbb C\ \Rightarrow\ \text{inside or outside? undefined}",
                     "So f is complex, and it can't tell you whether this perfectly ordinary load state is inside or "
                     "outside the envelope.")],
                   kind="illustration")
        self.header("8.5 · The blow-up at Ṽ = 1 (illustration)")
        self.tag("illustration")
        ax = plane_axes((0.5, 1.2, 0.1), (-12, 12, 4), 7.0, 4.4, r"\tilde V", r"1/(1-\tilde V^{4.69})")
        ax.shift(DOWN * 0.4)
        V1 = np.linspace(0.5, 0.985, 120)
        V2 = np.linspace(1.012, 1.2, 80)
        g1 = curve(ax[0], V1, 1 / (1 - V1 ** 4.69), color=ACCENT)
        g2 = curve(ax[0], V2, 1 / (1 - V2 ** 4.69), color=RED)
        asy = DashedLine(ax[0].c2p(1, -12), ax[0].c2p(1, 12), color=RED)
        self.play(FadeIn(ax), run_time=0.6)
        self.say("Here's the scaling factor for H. As V approaches one, one minus V to the 4.69 goes to zero, so H "
                 "star grows without bound for any non zero H.", Create(g1), run_time=2)
        self.say("And just beyond V equals one the denominator changes sign: the scaled load flips to minus infinity. "
                 "Hardly something you want inside a yield function.", Create(asy), Create(g2), run_time=2)
        self.clear_stage()
        b = self.box("caution", "By this definition even Eq. 8.5, which is convex, is not quite well-behaved. On the Ṽ "
                     "axis its derivative ∂f/∂H̃ = H̃/√(H̃² + M̃²) jumps from −1 to +1, so the gradient is undefined "
                     "exactly under pure vertical loading. Example 2 returns to this.", width_chars=56, size=28,
                     title="Watch out (worked in the guide)")
        self.play(FadeIn(b), run_time=0.8)
        self.say("One more catch, worked in the guide. Even Equation 8.5, which is convex, isn't quite well behaved. "
                 "On the V axis its derivative with respect to H, H over root H squared plus M squared, jumps from "
                 "minus one to plus one.")
        self.say("So the gradient is undefined exactly under pure vertical loading, which is the most common load "
                 "case of all. Example 2 at the end of the chapter fixes it.")
        self.check("Why is Eq. 8.11 complex for M̃ < 0?",
                   ["because 0.1 is small", "a negative number raised to the fractional power 1.63",
                    "because V > 0.5", "because of the absolute value"], correct=1,
                   explanation=["M̃* has no absolute value around it, and a negative base to a non-integer power has "
                                "no real value."])
        self.recap(["Well-behaved: f, ∇f and ∇²f continuous and real-valued on all of ℝⁿ.",
                    "Eq. 8.11: complex for M̃ < 0 or Ṽ < 0 (e.g. 0.018 − 0.042i), singular at Ṽ = 1.",
                    "Even Eq. 8.5 has an undefined gradient on the Ṽ axis."],
                   next_up="The right class of functions: ellipsoids, and sums of squares.")
