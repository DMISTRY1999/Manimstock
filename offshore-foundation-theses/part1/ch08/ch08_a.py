"""Part I, Chapter 8 (scenes 0-5): what the chapter is for, polynomial vocabulary (Definitions 8.1-8.3, Eq. 8.1),
and the two existing families of envelope formulas: quasi-ellipsoid Models A and B (Eqs 8.2-8.5) and HM-based
formulas (Eq. 8.6), with their four shortcomings and the five properties the new framework wants.

Source: guide pp. 118-122 (thesis Sections 8.1-8.3). The cigar animations, the beta-bar derivation, the "same
envelope, different function" comparison and the spurious funnels of Eq. 8.2 are worked in the guide and redrawn
here; the bridge/recipe metaphors are ours."""
from ch08_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C8Base):
    SECTION = "Chapter 8: a recipe for convex failure envelopes"

    def construct(self):
        self.hook("You have a cloud of points. Can you draw a smooth shell round them that is GUARANTEED never to "
                  "dent inwards?",
                  ["Welcome to Chapter 8!",
                   "Chapter 7 handed us failure envelopes as clouds of computed points. Lovely, but a computer model "
                   "can't use a cloud. It needs a formula.",
                   "For decades engineers hand-crafted those formulas, one shape at a time. And quite a few of them "
                   "quietly misbehave: they dent, they turn into complex numbers, or they blow up.",
                   "Today we replace the craft with a recipe. And the recipe comes with a proof attached, built out "
                   "of nothing more than squares. Yes, squares. Like x squared."])
        self.section("Chapter 8", "A recipe for convex failure envelopes",
                     "thesis Sections 8.1–8.8 · Definitions 8.1–8.7 · Eqs 8.1–8.27 · Tables 8.1–8.6 · "
                     "guide pp. 118–142")
        self.header("8 · Where we are (guide p. 118)")
        self.tag("thesis")
        road = table([["Chapter", "Tool", "Output"],
                      ["7", "compute an envelope (sequential swipe)", "a cloud of points"],
                      ["8", "fit a formula to the cloud", "f(P) with f = 0 on the envelope"],
                      ["9", "yield surfaces of the oxCaisson springs", "uses both tools"]],
                     [1.6, 6.0, 4.6], size=22)
        self.play(FadeIn(road), run_time=1.0)
        self.say("Here's where we stand. Chapter 7 gave us tool one: a reliable way to compute a failure envelope, "
                 "as a cloud of points.")
        self.say("But to use an envelope in a design method, as the yield surface of a spring or of a macro element "
                 "model, you must write it as a formula, f of P, with f equal to zero on the envelope.")
        self.say("That's tool two, and it's this chapter. Chapter 9 then uses both tools for the oxCaisson springs.")
        self.clear_stage()
        self.header("8 · The promise of the chapter (guide p. 118)")
        self.tag("thesis")
        prom = bullets(["fit a special polynomial, an **SOS-convex** polynomial, to the envelope data",
                        "by **convex optimisation**: one global best fit, no starting guess",
                        "the result is **globally convex** and **smooth**",
                        "used as a plastic potential with associated flow, it is **thermodynamically consistent**"],
                       width_chars=60, size=28)
        for i, b in enumerate(prom):
            self.say(["The recipe fits a special kind of polynomial to the data, an S O S convex polynomial. "
                      "S O S stands for sum of squares.",
                      "It does the fitting by convex optimisation, which means the computer finds the one global "
                      "best fit, with no starting guess and no false minima to get stuck in.",
                      "The answer is guaranteed to be globally convex and smooth.",
                      "And if you use it as a plastic potential with associated flow, it can never break the laws "
                      "of thermodynamics."][i], FadeIn(b, shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Four big words just flew past: convex, smooth, thermodynamically consistent, sum of squares. "
                 "Why would an engineer care about any of them?",
                 ["**Convex**: the computer's yield algorithms (Chapter 9's springs) **converge reliably**.",
                  "**Smooth and real-valued**: the formula never turns into a **complex number** or **blows up**.",
                  "**Thermodynamic consistency**: the model can never **create energy** out of plastic flow.",
                  "**Sum of squares**: the **proof** of convexity that the computer **hands you with the formula**."],
                 kind="WHY CARE?")
        self.objectives(["Say what a **monomial**, a **homogeneous polynomial** and an **ellipsoid** are "
                         "(**Defs 8.1–8.3**).",
                         "Explain the two families of existing formulas, **Models A/B** and **HM-based**, and what "
                         "is wrong with them (**Eqs 8.2–8.6**).",
                         "Test convexity three ways: **chords**, **tangents**, **Hessian** (**Eqs 8.7–8.10**).",
                         "Explain **well-behaved** functions and **sums of squares** (**Eqs 8.11–8.12, Def. 8.5**).",
                         "Show why convexity plus associated flow gives **non-negative plastic work** "
                         "(**Eqs 8.13–8.18**).",
                         "Apply the **five-step recipe** (**Eqs 8.19–8.23**) and read **Tables 8.1–8.6**.",
                         "Check a **certificate** of convexity by hand (**Eqs 8.26–8.27**)."],
                        intro="Here's what you'll be able to do by the end.")
        self.header("8 · The plan of the chapter")
        self.tag(None)
        rows = table([["Step", "Question it answers", "Thesis", "Scenes"],
                      ["Vocabulary", "what is a polynomial, exactly?", "Eq. 8.1, Defs 8.1–8.3", "1 – 2"],
                      ["Old formulas", "what do engineers use now?", "Eqs 8.2–8.6", "3 – 5"],
                      ["Convexity", "what is it, and how do we test it?", "Eqs 8.7–8.10", "6 – 10"],
                      ["Right class", "well-behaved, sums of squares", "Eqs 8.11–8.12, Def. 8.5", "11 – 13"],
                      ["Thermodynamics", "why convex means no free energy", "Eqs 8.13–8.18", "14 – 15"],
                      ["The recipe", "five steps", "Eqs 8.19–8.23", "16 – 17"],
                      ["Examples, proofs", "does it work?", "Eqs 8.24–8.27, Tables 8.1–8.6", "18 – 21"]],
                     [2.9, 4.6, 4.2, 1.2], size=19)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's the route. Vocabulary first, then the formulas people use today and what's wrong with them.")
        self.say("Then the heart of the maths: convexity, how to test it, and why it's hard to prove. Then sums of "
                 "squares, which make the proof easy, and thermodynamics, which tells us why we need convexity at all.")
        self.say("Then the five step recipe, two worked examples with the thesis's tables, and the proofs themselves, "
                 "written out as squares you can check with a calculator.")
        self.say("It's the most mathematical chapter in Part One. But I promise, every step has a picture, and the big "
                 "idea is tiny: a square can never be negative.")
        self.matters("Chapter 9 turns every slice of the caisson skirt into a spring with a yield surface. A "
                     "computer checks those yield surfaces millions of times in one analysis. If even one formula "
                     "dents, goes complex or blows up, the analysis can stall or give nonsense. A formula with a "
                     "built-in proof of good behaviour is worth a lot.")
        self.recap(["Chapter 7 gave clouds of points; Chapter 8 turns them into formulas.",
                    "The recipe fits SOS-convex polynomials by convex optimisation.",
                    "Results are globally convex, smooth and thermodynamically consistent.",
                    "The proof comes as a sum of squares."],
                   next_up="Vocabulary: monomials, degrees and homogeneous polynomials.")


# =====================================================================================
class S01_Polynomials(C8Base):
    SECTION = "8.2 Polynomial vocabulary (Eq. 8.1, Definitions 8.1-8.2)"

    def construct(self):
        self.hook("Why build a yield function out of nothing but adding and multiplying?",
                  ["Square roots, fractional powers, absolute values, division: engineers love them.",
                   "But each of them hides a trap: a negative under a root, a zero in a denominator.",
                   "Polynomials have no traps at all. Let's pin down exactly what one is."])
        self.section("Section 1", "Polynomial vocabulary",
                     "thesis Eq. 8.1 · Definitions 8.1–8.2 · guide p. 119")
        self.definition("Polynomial (Definition 8.1)",
                        "A finite linear combination of monomials, products of powers of the variables with "
                        "non-negative integer exponents.",
                        formula=r"f(x_1,\dots,x_n)=\sum_{a_1,\dots,a_n} b_{a_1\dots a_n}\,x_1^{a_1}\cdots x_n^{a_n}"
                                r"\qquad(8.1)",
                        spoken="Definition 8.1. A polynomial in n variables is a finite linear combination of "
                               "monomials. That's Equation 8.1: add up a finite number of terms, each a real "
                               "coefficient b times a product of the variables raised to whole number powers.",
                        note="thesis Def. 8.1, Eq. 8.1 · guide p. 119")
        self.header("8.2 · Reading Eq. 8.1 (guide p. 119)")
        self.tag("thesis")
        rows = table([["Symbol", "Meaning"],
                      ["x₁ … xₙ", "the variables (later: the standardised loads)"],
                      ["a₁ … aₙ", "non-negative whole-number exponents; finitely many tuples"],
                      ["b_{a₁…aₙ}", "the real coefficient of that monomial"]],
                     [3.0, 8.8], size=24).shift(UP * 1.2)
        self.play(FadeIn(rows), run_time=0.8)
        self.say("The x's are the variables. Later in the chapter they'll be the standardised loads, V bar, H bar, "
                 "M bar.")
        self.say("The a's are the exponents: non negative whole numbers. And b is the real coefficient sitting in "
                 "front of each monomial.")
        mono = MathTex(r"x_1^{2}\,x_3\,x_5^{3}", font_size=60, color=GOLD).shift(DOWN * 1.2 + LEFT * 2.5)
        deg = MathTex(r"\text{degree}=2+1+3=6", font_size=44, color=INK).next_to(mono, RIGHT, buff=0.8)
        self.say("A monomial is one single product of powers, like x one squared times x three times x five cubed.",
                 Write(mono))
        self.say("Its degree is the sum of its exponents: two plus one plus three, six. And the degree of a "
                 "polynomial is the degree of its highest degree monomial.", Write(deg))
        self.clear_stage()
        self.header("8.2 · Why polynomials? (guide p. 119)")
        self.tag("thesis")
        yes = bullets(["only **add**, **subtract**, **multiply**", "defined for **every** load, + or −",
                       "always **real-valued**", "**infinitely smooth**", "derivatives are **polynomials again**"],
                      width_chars=30, size=28, bullet_color=GREEN)
        no = bullets(["√ (negative inside?)", "x^{1.63} (negative base?)", "|x| (a kink at 0)",
                      "1/(1 − V) (zero below?)"], width_chars=30, size=28, bullet_color=RED)
        hy = T("Polynomials", size=30, color=GREEN, weight=BOLD)
        hn = T("Not allowed", size=30, color=RED, weight=BOLD)
        L = VGroup(hy, yes).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        R = VGroup(hn, no).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        VGroup(L, R).arrange(RIGHT, buff=1.4, aligned_edge=UP).shift(DOWN * 0.2)
        self.play(FadeIn(hy), FadeIn(hn), run_time=0.6)
        self.say("In plain words, a polynomial is built only from adding, subtracting and multiplying the variables. "
                 "No square roots, no fractional powers, no absolute values, no division.",
                 LaggedStart(*[FadeIn(b) for b in no], lag_ratio=0.3))
        self.say("And that is exactly why polynomials are attractive as envelope formulas. They are defined and real "
                 "valued for every possible load, positive or negative. They're infinitely smooth, and their "
                 "derivatives are polynomials too.", LaggedStart(*[FadeIn(b) for b in yes], lag_ratio=0.3))
        self.say("Hold on to that red list. Every item on it will come back later in this chapter as a real bug in a "
                 "published formula.")
        self.clear_stage()
        self.definition("Homogeneous polynomial (Definition 8.2)",
                        "A polynomial in which every monomial has the same degree.",
                        formula=r"x^4+x^2yz+xy^2z+x^2z^2+y^2z^2+z^4\quad(\text{degree }4)",
                        spoken="Definition 8.2. A homogeneous polynomial is one in which every monomial has the "
                               "same degree. In this example every term's exponents add up to four, so it's "
                               "homogeneous of degree four.",
                        note="thesis Def. 8.2 · guide p. 119")
        self.why("Every term has the same degree. So what? What does that buy us?",
                 ["**Scaling** (background): scale every variable by t and f scales by **tᵈ**: "
                  "f(t x) = tᵈ f(x).",
                  "So once you know f in **one direction**, you know it **all along that ray**.",
                  "**Even degree**: f(−x) = f(x). The level set is always **centrally symmetric** about the origin.",
                  "Both facts shape the **recipe** in Section 8.6. Keep them in your pocket."],
                 kind="SO WHAT?")
        self.board("Homogeneity along a ray (background)",
                   [(r"f(x,y)=x^4+x^2y^2+y^4", "Take a homogeneous quartic."),
                    (r"f(tx,ty)=t^4x^4+t^4x^2y^2+t^4y^4=t^4 f(x,y)",
                     "Scale both variables by t. Every term picks up exactly t to the four, because every term has "
                     "degree four."),
                    (r"f(1,1)=3\ \Rightarrow\ f(t,t)=3t^4",
                     "So along the diagonal direction, one, one, the function is simply three t to the four."),
                    (r"f(t,t)=1\ \iff\ t=3^{-1/4}=0.760",
                     "Where does the level set f equals one cross that ray? At t equals three to the minus a "
                     "quarter, about 0.76. One number, one division, done."),
                    (r"f(-x,-y)=f(x,y)",
                     "And because the degree is even, minus x gives the same value as x. The shape is centrally "
                     "symmetric.")],
                   kind="background")
        self.check("Which of these is homogeneous of degree 4?",
                   ["x⁴ + x²y² + y⁴", "x⁴ + x² + 1", "x³y + xy", "x⁴ + y³"], correct=0,
                   explanation=["Only A: every term has degree four. In B the degrees are four, two and zero; in C "
                                "four and two; in D four and three."])
        self.recap(["Polynomial: a finite sum of monomials (Eq. 8.1, Def. 8.1).",
                    "Degree of a monomial: sum of its exponents.",
                    "Homogeneous (Def. 8.2): all monomials share one degree; f(tx) = tᵈ f(x).",
                    "Even degree: centrally symmetric about the origin."],
                   next_up="The simplest homogeneous shape of all: the ellipsoid.")


# =====================================================================================
class S02_Ellipsoid(C8Base):
    SECTION = "8.2 The ellipsoid (Definition 8.3)"

    def construct(self):
        self.hook("A rugby ball, an egg, a squashed sphere. What one formula draws them all?",
                  ["The ellipsoid is the friendliest shape in this whole chapter.",
                   "It's the yardstick the new method is measured against: convex for free, but a bit too stiff."])
        self.section("Section 2", "The ellipsoid",
                     "thesis Definition 8.3 · guide p. 119")
        self.definition("Ellipsoid (Definition 8.3)",
                        "A bounded quadric surface: the level set of a homogeneous polynomial of degree two that is "
                        "bounded, so it fits inside a large enough sphere.",
                        formula=r"\vec x^{\top}\mathbf A\,\vec x=1",
                        spoken="Definition 8.3. An ellipsoid is a bounded quadric surface: the level set of a "
                               "homogeneous polynomial of degree two, which is bounded, meaning you can put it inside "
                               "a big enough sphere.",
                        note="thesis Def. 8.3 · written as a level set at 1, as in Eq. 8.12 (guide note, p. 119)")
        self.header("8.2 · Why 'bounded'? (guide p. 119)")
        self.tag("illustration")
        axs = VGroup()
        specs = [("ellipse", lambda t: (1.3 * np.cos(t), 0.8 * np.sin(t)), GREEN, r"x^2/a^2+y^2/b^2=1"),
                 ("hyperbola", None, RED, r"x^2-y^2=1"),
                 ("two lines", None, RED, r"x^2-y^2=0")]
        for k, (name, fn, col, lab) in enumerate(specs):
            ax = plane_axes((-2, 2, 1), (-2, 2, 1), 3.4, 3.4, "x", "y", numbers=False)
            ax.shift(RIGHT * (k - 1) * 4.3 + DOWN * 0.3)
            a = ax[0]
            if name == "ellipse":
                cur = ParametricFunction(lambda t: a.c2p(*fn(t)), t_range=[0, TAU], color=col, stroke_width=4)
            elif name == "hyperbola":
                cur = VGroup(*[ParametricFunction(lambda t, s=s: a.c2p(s * np.cosh(t), np.sinh(t)),
                                                  t_range=[-1.3, 1.3], color=col, stroke_width=4) for s in (1, -1)])
            else:
                cur = VGroup(a.plot(lambda x: x, x_range=[-2, 2], color=col, stroke_width=4),
                             a.plot(lambda x: -x, x_range=[-2, 2], color=col, stroke_width=4))
            t = MathTex(lab, font_size=30, color=col).next_to(ax, DOWN, buff=0.2)
            axs.add(VGroup(ax, cur, t))
        self.play(FadeIn(axs[0][0]), Create(axs[0][1]), FadeIn(axs[0][2]), run_time=1.2)
        self.say("Degree two polynomials draw the quadric surfaces. In two dimensions: an ellipse, which is bounded, "
                 "it stays in a box.")
        self.play(*[FadeIn(g) for g in axs[1:]], run_time=1.2)
        self.say("But also hyperbolas, and pairs of lines, and in three dimensions cylinders, cones and hyperboloids. "
                 "Those run off to infinity. 'Bounded' rules them out. A failure envelope must be bounded, because no "
                 "foundation has infinite capacity.")
        self.clear_stage()
        self.box_note()
        self.board("Matrix form of an ellipse (worked here)",
                   [(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1", "Here's the ellipse you met at school."),
                    (r"=\begin{bmatrix}x&y\end{bmatrix}\begin{bmatrix}1/a^2&0\\0&1/b^2\end{bmatrix}"
                     r"\begin{bmatrix}x\\y\end{bmatrix}",
                     "Write it as a row vector, times a matrix, times a column vector. That's a quadratic form, x "
                     "transpose A x."),
                    (r"\mathbf A=\begin{bmatrix}1/a^2&c\\c&1/b^2\end{bmatrix}\ \Rightarrow\ \text{tilted ellipse}",
                     "Put a number c in the off diagonal and the ellipse tilts. Remember Model B's H M cross term in "
                     "a minute: it's exactly this tilt."),
                    (r"\text{bounded}\iff \mathbf A\ \text{positive definite}",
                     "And the ellipse is bounded exactly when A is positive definite. We'll meet that phrase properly "
                     "in Section 8.")],
                   kind="derivation")
        self.recap(["Ellipsoid (Def. 8.3): bounded level set of a degree-2 homogeneous polynomial, xᵀAx = 1.",
                    "Bounded rules out cylinders, cones and hyperboloids.",
                    "Off-diagonal entries of A tilt the shape."],
                   next_up="The formulas engineers actually use: Model A, the cigar.")

    def box_note(self):
        self.header("8.2 · A careful note (guide p. 119)")
        b = self.box("caution", "Strictly, the zero set of a homogeneous quadratic on its own, xᵀAx = 0, is a cone or "
                     "a single point. The ellipsoid is its level set at 1: the 0-level set of xᵀAx − 1. That is "
                     "exactly how Eq. 8.12 writes it.", width_chars=58, size=28, title="Watch out (worked in the guide)")
        self.play(FadeIn(b), run_time=0.8)
        self.say("One careful note, worked in the guide. Strictly, a homogeneous quadratic set equal to zero gives a "
                 "cone or a single point. The ellipsoid is its level set at one. Equivalently, the zero level set of "
                 "x transpose A x minus one. Equation 8.12 writes it exactly that way.")
        self.clear_stage()


# =====================================================================================
class S03_ModelA(C8Base):
    SECTION = "8.3 Group 1: Model A, the cigar (Eq. 8.2)"

    def construct(self):
        self.hook("Push a footing on sand straight down until it fails. How much sideways load can it take now?",
                  ["Answer: none. And with no vertical load at all? Also none.",
                   "So the envelope must pinch to a point at both ends. It looks like a cigar.",
                   "Let's build the simplest cigar formula, Model A."])
        self.section("Section 3", "Existing formulas, group 1: Model A",
                     "thesis Section 8.3 · Eq. 8.2 · guide pp. 119–120")
        self.header("8.3 · Two families (guide p. 119)")
        self.tag("thesis")
        fam = table([["Group", "Examples", "Made for"],
                     ["1  quasi-ellipsoid", "Model A, Model B", "experimental 'cigar' envelopes, sand and clay"],
                     ["2  HM-based", "Vulpe et al. 2014 and successors", "numerically computed envelopes"]],
                    [3.4, 4.0, 5.2], size=22)
        self.play(FadeIn(fam), run_time=0.8)
        self.say("Despite the many formulas in the literature, most fall into two groups. A few don't, for example "
                 "Taiebat and Carter, 2000.")
        self.say("Group one: quasi ellipsoids, mostly degree two terms, made to fit cigar shaped envelopes from "
                 "experiments on sand and clay. Group two: HM based formulas, made to fit numerically computed "
                 "envelopes. All are written in normalised loads, V tilde equals V over V naught, and so on.")
        self.clear_stage()
        self.header("8.3 · Model A, Eq. 8.2 (Martin 1994; guide p. 120)")
        self.tag("thesis")
        eq = MathTex(r"f(\tilde V,\tilde H,\tilde M)=\tilde H^2+\tilde M^2-16\tilde V^2(1-\tilde V)^2", r"\quad(8.2)",
                     font_size=46, color=INK).to_edge(UP, buff=1.3)
        self.play(Write(eq), run_time=1.6)
        self.say("Model A, from Martin, 1994, first used as a preliminary model for experimental envelopes of a "
                 "spudcan in clay. It asks: which combinations of V, H and M tilde lie on a cigar?")
        root = MathTex(r"f=0\ \Rightarrow\ \sqrt{\tilde H^2+\tilde M^2}=4\tilde V(1-\tilde V),\quad 0\le\tilde V\le1",
                       font_size=40, color=GOLD).next_to(eq, DOWN, buff=0.4)
        self.say("Set f to zero and take the square root: the distance from the V axis, root of H squared plus M "
                 "squared, equals four V times one minus V.", Write(root))
        ax = plane_axes((0, 1, 0.25), (-1.1, 1.1, 0.5), 6.0, 3.6, r"\tilde V", r"\tilde H").shift(DOWN * 1.5)
        cig = cigar_outline(ax[0], cigar_radius, color=ACCENT)
        self.play(FadeIn(ax), run_time=0.6)
        self.say("Draw the V H section: a cigar from V equals zero to V equals one.", Create(cig), run_time=2)
        tr = ValueTracker(0.05)
        bar = always_redraw(lambda: Line(ax[0].c2p(tr.get_value(), -cigar_radius(tr.get_value())),
                                         ax[0].c2p(tr.get_value(), cigar_radius(tr.get_value())),
                                         color=GOLD, stroke_width=5))
        lab = always_redraw(lambda: MathTex(rf"r={cigar_radius(tr.get_value()):.2f}", font_size=30,
                                            color=GOLD).next_to(bar, RIGHT, buff=0.15))
        self.add(bar, lab)
        self.say("Each horizontal cross section is a circle in the H M plane with radius four V, one minus V. It "
                 "grows from zero at V equals zero,", tr.animate.set_value(0.5), run_time=3)
        self.say("reaches its maximum of exactly one at V equals a half,")
        self.say("and shrinks back to zero at V equals one: a symmetric cigar.", tr.animate.set_value(0.95),
                 run_time=3)
        self.remove(bar, lab)
        self.clear_stage()
        self.why("Why must the cigar pinch to a POINT at V = 0, for a foundation on sand?",
                 ["Sand has **no cohesion**: its strength comes from **friction**, which needs **normal stress**.",
                  "With **no vertical load**, there is **no friction** to resist H or M. So capacity is **zero**.",
                  "At **V = V₀**, the foundation is **already failing** vertically: nothing left for H or M.",
                  "So the envelope closes at **both ends**: a cigar (background reasoning, guide p. 120)."],
                 kind="BUT WHY?")
        self.board("Worked example: Model A at Ṽ = 0.25 (guide p. 120)",
                   [(r"r=4\times0.25\times0.75=0.75",
                     "At V tilde equals a quarter, the cross section radius is four times a quarter times three "
                     "quarters: 0.75."),
                    (r"\tilde M=0:\quad \tilde H_{\rm fail}=0.75",
                     "So with no moment, the foundation fails when H tilde reaches 0.75."),
                    (r"\tilde H=0.6:\quad \tilde M=\sqrt{0.75^2-0.6^2}=0.45",
                     "And with H tilde already at 0.6, the moment capacity left is root of 0.75 squared minus 0.6 "
                     "squared: 0.45. A three, four, five triangle in disguise!")],
                   kind="illustration")
        self.check("Model A at Ṽ = 0.5 with M̃ = 0. At what H̃ does it fail?",
                   ["0.5", "0.75", "1.0", "4.0"], correct=2,
                   explanation=["Four times a half times a half is one. The cigar is widest at the middle, where it "
                                "reaches the full horizontal capacity."])
        self.recap(["Group 1 fits cigar-shaped experimental envelopes; Group 2 fits numerical ones.",
                    "Model A (Eq. 8.2): H̃² + M̃² = 16Ṽ²(1 − Ṽ)², circles of radius 4Ṽ(1 − Ṽ).",
                    "Widest (radius 1) at Ṽ = 0.5; zero at both tips."],
                   next_up="Model B: a tilted, lopsided cigar, and the same envelope written three ways.")


# =====================================================================================
class S04_ModelB(C8Base):
    SECTION = "8.3 Model B and the numerical forms (Eqs 8.3-8.5)"

    def construct(self):
        self.hook("Two formulas draw exactly the same envelope. Does it matter which one you type into the computer?",
                  ["You'd think not. Same shape, same answer.",
                   "But a computer doesn't only look at the envelope. It looks at the function all around it.",
                   "Model B is the perfect example. Let's see why."])
        self.section("Section 4", "Model B, and one envelope, three functions",
                     "thesis Eqs 8.3–8.5 · guide pp. 120–121")
        self.header("8.3 · Model B, Eq. 8.3 (Martin 1994; Martin & Houlsby 2000)")
        self.tag("thesis")
        e1 = MathTex(r"f=\tilde H^2+\tilde M^2-2\bar e\,\tilde H\tilde M-\bar\beta^2\,\tilde V^{2\beta_1}"
                     r"(1-\tilde V)^{2\beta_2}", font_size=42, color=INK).to_edge(UP, buff=1.3)
        e2 = MathTex(r"\bar e=e_1+e_2\tilde V(\tilde V-1),\qquad \bar\beta=\frac{(\beta_1+\beta_2)^{\beta_1+\beta_2}}"
                     r"{\beta_1^{\beta_1}\beta_2^{\beta_2}}\qquad(8.3)", font_size=38, color=INK).next_to(e1, DOWN,
                                                                                               buff=0.35)
        self.play(Write(e1), run_time=1.6)
        self.say("For a better fit to experiments, Martin, 1994, and Martin and Houlsby, 2000, modified Model A into "
                 "Model B, Equation 8.3.")
        self.play(Write(e2), run_time=1.4)
        fit = table([["e₁", "e₂", "β₁", "β₂"], ["0.518", "1.18", "0.764", "0.882"]], [2.0, 2.0, 2.0, 2.0],
                    size=24).next_to(e2, DOWN, buff=0.5)
        self.say("Four fitting parameters. The best fit to the experiments: e one 0.518, e two 1.18, beta one 0.764, "
                 "beta two 0.882.", FadeIn(fit))
        self.clear_stage()
        self.header("8.3 · Two changes, two jobs (guide p. 120)")
        self.tag("thesis")
        ax = plane_axes((-1.1, 1.1, 0.5), (-1.1, 1.1, 0.5), 4.6, 4.6, r"\tilde H", r"\tilde M").shift(LEFT * 3.4)
        sec = poly_from_points(ax[0], modelB_HM(0.464), color=ACCENT)
        circ = poly_from_points(ax[0], np.c_[np.cos(np.linspace(0, TAU, 100)), np.sin(np.linspace(0, TAU, 100))],
                                color=MUTED, width=2)
        self.play(FadeIn(ax), Create(circ), run_time=0.8)
        self.say("Job one: the H M cross term, minus two e bar H M, tilts each circular cross section into an "
                 "ellipse.", Transform(circ.copy(), sec), run_time=2)
        self.add(sec)
        why1 = para("H and M combined in one sense are resisted better than the same sizes in the opposite sense, so "
                    "the ellipse leans towards the stronger combination.", width_chars=36, size=24
                    ).shift(RIGHT * 3.2 + UP * 1.2)
        self.say("Why? Because horizontal load and moment interact. Push sideways and tip one way, and the soil "
                 "resists better than if you push sideways and tip the other way. So the ellipse leans towards the "
                 "stronger combination.", FadeIn(why1))
        ax2 = plane_axes((0, 1, 0.25), (0, 1.1, 0.5), 4.6, 2.4, r"\tilde V", r"\tilde H").shift(RIGHT * 3.2 +
                                                                                                   DOWN * 1.7)
        Vs = np.linspace(0, 1, 121)
        cA = curve(ax2[0], Vs, cigar_radius(Vs), color=MUTED, width=2)
        cB = curve(ax2[0], Vs, modelB_radius(Vs), color=ACCENT, width=4)
        self.play(FadeIn(ax2), Create(cA), run_time=0.8)
        self.say("Job two: the exponents beta one and beta two are different, so the cigar is lopsided, fatter "
                 "towards one end, instead of symmetric about a half. Grey is Model A, blue is Model B.",
                 Create(cB), run_time=2)
        self.clear_stage()
        self.board("Where β̄ comes from (derivation in the guide, p. 120)",
                   [(r"g(\tilde V)=\tilde V^{\beta_1}(1-\tilde V)^{\beta_2}",
                     "Take the V dependent part of Model B's radius."),
                    (r"\frac{d\ln g}{d\tilde V}=\frac{\beta_1}{\tilde V}-\frac{\beta_2}{1-\tilde V}=0",
                     "Its maximum is where its logarithmic derivative vanishes. Logs turn products into sums, which "
                     "is much easier to differentiate."),
                    (r"\tilde V^*=\frac{\beta_1}{\beta_1+\beta_2}=\frac{0.764}{1.646}=0.464",
                     "That gives V star equals beta one over beta one plus beta two: 0.464, slightly below the "
                     "middle."),
                    (r"g_{\max}=\frac{\beta_1^{\beta_1}\beta_2^{\beta_2}}{(\beta_1+\beta_2)^{\beta_1+\beta_2}}"
                     r"=\frac{1}{\bar\beta}",
                     "Put it back in, and the maximum value is exactly one over beta bar."),
                    (r"\bar\beta=3.12\ \Rightarrow\ \text{widest section has radius }1",
                     "So beta bar, 3.12, rescales the cigar so its widest section has radius one, consistent with "
                     "normalising by H naught and M naught.")],
                   kind="derivation")
        self.header("8.3 · Numerical forms, Eqs 8.4 and 8.5 (Martin & Houlsby 2001)")
        self.tag("thesis")
        f4 = MathTex(r"f=(\tilde H^2+\tilde M^2-2\bar e\tilde H\tilde M)^{\frac{1}{2\beta_2}}-\bar\beta^{\frac1{\beta_2}}"
                     r"\tilde V^{\frac{\beta_1}{\beta_2}}(1-\tilde V)\quad(8.4)", font_size=40, color=INK
                     ).to_edge(UP, buff=1.4)
        f5 = MathTex(r"f=\sqrt{\tilde H^2+\tilde M^2}-4\tilde V(1-\tilde V)\quad(8.5)", font_size=42, color=INK
                     ).next_to(f4, DOWN, buff=0.5)
        self.play(Write(f4), run_time=1.6)
        self.say("For numerical work, Martin and Houlsby, 2001, recommended this form of Model B instead: Equation "
                 "8.4.")
        self.play(Write(f5), run_time=1.2)
        self.say("And, similarly, this form of Model A, Equation 8.5, which has convexity advantages we'll see in "
                 "Section 10.")
        b = self.box("derivation", "Eq. 8.4 is Eq. 8.3 set to zero with both sides raised to the power 1/(2β₂). So the "
                     "envelope is the same, but the values and the gradient away from it differ, and numerical "
                     "algorithms use those. At the tip Ṽ = 1 the gradient of Eq. 8.3 vanishes, because of the factor "
                     "(1 − Ṽ)^(2β₂−1) with 2β₂ > 1, so the normal is undefined; Eq. 8.4 has the plain factor (1 − Ṽ), "
                     "whose gradient there points along the Ṽ axis.", width_chars=66, size=23,
                     title="Same envelope, different function (worked in the guide)").next_to(f5, DOWN, buff=0.4)
        self.play(FadeIn(b), run_time=0.8)
        self.say("Here's the subtle bit. Equation 8.4 is just 8.3 set to zero, with both sides raised to the power "
                 "one over two beta two. Same envelope.")
        self.say("But the function's values and gradient away from the envelope are different, and that's what a "
                 "numerical algorithm actually uses.")
        self.say("For example, at the tip, V tilde equals one, the gradient of Equation 8.3 vanishes, because of the "
                 "factor one minus V to the power two beta two minus one, and two beta two is bigger than one. So "
                 "the normal is undefined there. Equation 8.4 has a plain factor one minus V, whose gradient points "
                 "neatly along the V axis.")
        self.clear_stage()
        self.header("8.3 · Squaring adds ghosts (worked in the guide, p. 121)")
        self.tag("derivation")
        ax = plane_axes((-0.5, 1.5, 0.5), (-1.6, 1.6, 0.5), 7.0, 4.6, r"\tilde V", r"\tilde H").shift(DOWN * 0.3)
        Vin = np.linspace(0, 1, 121)
        cig = cigar_outline(ax[0], cigar_radius, color=ACCENT)
        ghost = VGroup()
        for rng_ in (np.linspace(-0.32, 0, 40), np.linspace(1, 1.32, 40)):
            r = -4 * rng_ * (1 - rng_)
            for s in (1, -1):
                ghost.add(curve(ax[0], rng_, s * r, color=RED, width=4))
        self.play(FadeIn(ax), Create(cig), run_time=1.2)
        self.say("Last subtlety. Equation 8.5's zero level set is this cigar, for V between zero and one, where four "
                 "V one minus V is positive.")
        self.say("Equation 8.2 squares both sides. Squaring can't tell a plus from a minus, so Equation 8.2 also "
                 "vanishes where root H squared plus M squared equals minus four V, one minus V.")
        self.play(Create(ghost), run_time=2)
        self.say("Outside zero to one, that's positive, so Equation 8.2 has two extra flaring funnels beyond the "
                 "tips. Squaring has added spurious branches: ghosts that Equation 8.5 doesn't have.")
        self.check("Eq. 8.3 and Eq. 8.4 have the same envelope. What differs?",
                   ["the envelope's shape", "the function's values and gradient away from the envelope",
                    "the uniaxial capacities", "nothing at all"], correct=1,
                   explanation=["Raising both sides of f = 0 to a power keeps the zero set but changes the function "
                                "everywhere else, including its gradient, which is what an algorithm uses."])
        self.recap(["Model B (Eq. 8.3): a tilted (ē) and lopsided (β₁ ≠ β₂) cigar; β̄ = 3.12 sets the widest "
                    "radius to 1 at Ṽ* = 0.464.",
                    "Eqs 8.4–8.5: numerical forms with the same envelopes but different functions.",
                    "Squaring (Eq. 8.2) adds spurious funnels beyond the tips."],
                   next_up="Group 2, the HM-based formulas, and the four complaints against both groups.")


# =====================================================================================
class S05_HMBased(C8Base):
    SECTION = "8.3 Group 2: HM-based formulas (Eq. 8.6) and what is wrong with both"

    def construct(self):
        self.hook("Take a lovely 2D curve, then stretch it with V. What could possibly go wrong?",
                  ["The HM-based formulas are clever: start from the HM envelope at zero vertical load,",
                   "then let the vertical load shrink it.",
                   "But fractional powers sneak in. And fractional powers hate negative numbers."])
        self.section("Section 5", "Existing formulas, group 2: HM-based",
                     "thesis Eq. 8.6 · Section 8.3 · guide pp. 121–122")
        self.header("8.3 · Scale the loads, then fit HM (guide p. 121)")
        self.tag("thesis")
        sc = MathTex(r"\tilde H^*=\frac{\tilde H}{f_1(\tilde V,\tilde Q)},\qquad \tilde M^*=\frac{\tilde M}"
                     r"{f_2(\tilde V,\tilde Q)},\qquad f_1(0,0)=f_2(0,0)=1", font_size=40, color=INK
                     ).to_edge(UP, buff=1.4)
        self.play(Write(sc), run_time=1.4)
        self.say("Group two is used mainly to fit numerically computed envelopes: Vulpe and colleagues, 2014, Vulpe, "
                 "2015, Feng and Gourvenec, 2015, and Shen and colleagues, 2016 and 2017.")
        self.say("First you derive a formula for the H M envelope at zero V and zero torsion Q. Then you fold in V "
                 "and Q by scaling the loads: H star is H over f one, M star is M over f two.")
        e = MathTex(r"f=|\tilde H^*|^{a}+(\tilde M^*)^{a}+2b\,\tilde H^*\tilde M^*-1,\quad"
                    r"\tilde H^*=\frac{\tilde H}{1-\tilde V^{4.69}},\ \tilde M^*=\frac{\tilde M}{1-\tilde V^{2.12}}"
                    r"\quad(8.6)", font_size=36, color=INK).next_to(sc, DOWN, buff=0.6)
        self.play(Write(e), run_time=1.8)
        ab = table([["Ṽ", "a", "b"], ["≤ 0.5", "2.13", "−0.26"], ["> 0.5", "1.63", "−0.05"]], [2.2, 2.0, 2.0],
                   size=24).next_to(e, DOWN, buff=0.5)
        self.say("The simplest member, from Vulpe and colleagues, 2014, is Equation 8.6. The constants a and b depend "
                 "on V: 2.13 and minus 0.26, or, above V equals a half, 1.63 and minus 0.05.", FadeIn(ab))
        self.clear_stage()
        self.header("8.3 · In plain words (guide p. 122)")
        self.tag("thesis")
        ax = plane_axes((0, 1, 0.25), (0, 1.05, 0.5), 6.0, 3.6, r"\tilde V", r"\text{factor}").shift(DOWN * 0.6)
        Vs = np.linspace(0, 0.999, 200)
        cH = curve(ax[0], Vs, 1 - Vs ** 4.69, color=ACCENT, width=4)
        cM = curve(ax[0], Vs, 1 - Vs ** 2.12, color=ORANGE, width=4)
        lH = MathTex(r"1-\tilde V^{4.69}\ (H)", font_size=30, color=ACCENT).next_to(ax, RIGHT, buff=0.1).shift(UP)
        lM = MathTex(r"1-\tilde V^{2.12}\ (M)", font_size=30, color=ORANGE).next_to(lH, DOWN, buff=0.3)
        self.play(FadeIn(ax), run_time=0.6)
        self.say("At zero vertical load the H M envelope is a rounded superellipse, tilted by the two b H star M star "
                 "term.")
        self.say("Adding vertical load shrinks it. Dividing by these factors inflates the scaled loads, so smaller "
                 "real loads reach the envelope.", Create(cH), Create(cM), FadeIn(lH), FadeIn(lM), run_time=2)
        self.say("And because V to the 4.69 stays tiny until V is large, the horizontal capacity hardly drops until "
                 "the vertical load is high, while the moment capacity, with the smaller power 2.12, drops sooner.")
        self.clear_stage()
        self.header("8.3 · Four complaints (guide p. 122)")
        self.tag("thesis")
        comp = bullets(["**not systematic**: every shape and load space is customised by hand",
                        "**numerical trouble** in HM-based forms: fractional exponents plus scaling",
                        "**not globally convex**: rules out efficient implicit integration",
                        "**not guaranteed thermodynamically consistent** as a plastic potential"],
                       width_chars=60, size=28, bullet_color=RED)
        for i, b in enumerate(comp):
            self.say(["Both groups have fitted envelope data very successfully. But four shortcomings stand out. "
                      "One: there's no systematic, general way to build formulas for n dimensional loading. Each "
                      "shape and load space is customised by hand, which is laborious.",
                      "Two: the HM based formulas have numerical problems. Their exponents tend to be fractional, and "
                      "fractional exponents combined with the scaling cause trouble.",
                      "Three: neither group is globally convex, which rules out efficient implicit elasto plastic "
                      "integration algorithms.",
                      "Four: neither is guaranteed to be thermodynamically consistent when used as a plastic "
                      "potential. And a model that can break the laws of thermodynamics can't be trusted to describe "
                      "the real world."][i], FadeIn(b, shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("8.3 · Five wishes for the new framework (guide p. 122)")
        self.tag("thesis")
        wish = table([["Property", "Meaning"],
                      ["Systematic", "no ad hoc steps; clearly defined and easy to follow"],
                      ["General", "any dataset, any n-dimensional loading"],
                      ["Convex", "guaranteed globally convex"],
                      ["Thermodynamically consistent", "obeys the first and second laws as a plastic potential"],
                      ["Well-behaved", "continuous, real-valued on all of ℝⁿ; continuous gradient and Hessian"]],
                     [4.6, 8.0], size=22)
        self.play(FadeIn(wish), run_time=1.0)
        self.say("So the new framework is designed to have five properties. Systematic. General. Convex. "
                 "Thermodynamically consistent. And well behaved: continuous and real valued everywhere, with a "
                 "continuous gradient and Hessian, so it's ideal as a yield function and plastic potential.")
        self.say("For the next twenty minutes or so, we'll earn each of those words properly. Starting with the "
                 "biggest one: convex.")
        self.check("Why does dividing H̃ by (1 − Ṽ^4.69) make the HM envelope shrink as Ṽ grows?",
                   ["it makes real loads smaller", "it inflates the scaled load, so a smaller real load reaches it",
                    "it changes the exponent a", "it rotates the envelope"], correct=1,
                   explanation=["The denominator falls below one as Ṽ grows, so H* is bigger than H̃. The envelope "
                                "is fixed in the scaled loads, so in real loads it shrinks."])
        self.recap(["HM-based (Eq. 8.6): fit HM at zero V and Q, then scale H̃ and M̃ by functions of V and Q.",
                    "Four complaints: ad hoc, numerically fragile, not convex, not guaranteed thermodynamically "
                    "consistent.",
                    "Five wishes: systematic, general, convex, thermodynamically consistent, well-behaved."],
                   next_up="What exactly does 'convex' mean? Chords, strings and bowls.")
