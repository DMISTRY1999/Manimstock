"""Part I, Chapter 10 (scenes 10-14): the SLS rotation limit, the ULS "distance to failure" (Fig. 10.3), the
design problem (Eq. 10.2), fmincon's standard form (Eq. 10.3), and how a gradient-based solver works.

Source: guide pp. 182-184 (thesis Section 10.3). The ray argument, the bound observation and the solver
background are worked or added in the guide; the envelope in the d_ULS drawing is made up (illustration)."""
from ch10_common import *  # noqa: F401,F403


# =====================================================================================
class S10_SLS(C10Base):
    SECTION = "10.3 Constraint 1: serviceability rotation"

    def construct(self):
        self.hook("Half a degree. That's the most a wind turbine foundation may tilt. Why such a tiny number?",
                  ["Half a degree sounds like nothing. You couldn't see it by eye.",
                   "But put a ninety metre tower on top, and the top moves almost a metre sideways.",
                   "And a turbine is designed to spin with its rotor level. Let's set up the first constraint."])
        self.section("Section 10", "Constraint 1: serviceability rotation", "thesis Section 10.3 · guide pp. 182–183")
        self.header("10.3 · The SLS constraint (guide p. 182)")
        self.tag("thesis")
        eq = Tex_(r"\theta_M\le 0.5^\circ", size=64, color=GOLD).shift(UP * 1.6)
        b = bullets(["**θ_M**: the foundation's **rotation at ground level** under the **SLS** loads",
                     "limit **0.5°** from **DNV (2013)**",
                     "θ_M computed with **oxCaisson-NLE** (and with oxCaisson-LEPP for comparison)"],
                    width_chars=56, size=28).next_to(eq, DOWN, buff=0.6)
        self.say("The first constraint is serviceability. Under the serviceability loads, the foundation's rotation "
                 "at ground level, theta M, must not exceed half a degree. That limit comes from the D N V offshore "
                 "standard, 2013.", Write(eq), FadeIn(b[:2]))
        self.say("The rotation is computed with oxCaisson N L E, the non linear elastic model of Chapter 6, which "
                 "captures the clay softening we just saw. The thesis also computes it with oxCaisson L E P P to "
                 "compare.", FadeIn(b[2]))
        self.clear_stage()
        self.header("10.3 · Half a degree, in metres (illustration)")
        self.tag("illustration")
        base = Line(LEFT * 1 + DOWN * 2.6, RIGHT * 1 + DOWN * 2.6, color=SOIL, stroke_width=5)
        tower = Line(DOWN * 2.6, UP * 2.6, color=INK, stroke_width=6)
        tilt = Line(DOWN * 2.6, DOWN * 2.6 + 5.2 * np.array([np.sin(np.radians(6)), np.cos(np.radians(6)), 0]),
                    color=RED, stroke_width=6)
        arc = Arc(radius=1.2, start_angle=PI / 2 - np.radians(6), angle=np.radians(6), arc_center=DOWN * 2.6,
                  color=GOLD)
        txt = VGroup(Tex_(r"\delta\approx h\,\theta", size=40, color=GOLD),
                     Tex_(r"h=90\ \mathrm{m},\ \theta=0.5^\circ=0.0087\ \mathrm{rad}", size=34),
                     Tex_(r"\delta\approx 0.79\ \mathrm{m}", size=40, color=RED),
                     T("(tilt exaggerated in the drawing)", size=20, color=MUTED)).arrange(DOWN, buff=0.35,
                                                                                         aligned_edge=LEFT)
        txt.to_edge(RIGHT, buff=0.8)
        self.play(FadeIn(base), FadeIn(tower))
        self.say("Here's why it matters, with made up but realistic numbers. If the hub is ninety metres up, a "
                 "small rotation theta moves the top by about h times theta.", TransformFromCopy(tower, tilt),
                 FadeIn(arc), FadeIn(txt[0]))
        self.say("Half a degree is 0.0087 radians, so the hub moves about seventy nine centimetres. Tilt also "
                 "accumulates over the life of the turbine, so designers keep it small.", FadeIn(txt[1:]))
        self.clear_stage()
        self.why("Why check rotation with oxCaisson-NLE rather than oxCaisson-LEPP?",
                 ["Under **working** loads the soil is mostly **below yield**.",
                  "But clay **softens long before** it yields (half its stiffness at **0.031 %** strain).",
                  "LEPP is **linear** until yield, so it would make the caisson **too stiff**.",
                  "NLE captures the **non-linear** stiffness, so its rotation is more **realistic** (Chapter 6)."],
                 kind="BUT WHY?")
        self.recap(["SLS: **θ_M ≤ 0.5°** at ground level (DNV 2013)",
                    "θ_M from **oxCaisson-NLE** (and LEPP for comparison)",
                    "Small angles matter: about **0.8 m** at a 90 m hub"],
                   next_up="Next: how close are the storm loads to failure? A clever ratio.")


# =====================================================================================
class S11_DistanceToFailure(C10Base):
    SECTION = "10.3 Constraint 2: distance to failure d_ULS (Fig. 10.3)"

    def construct(self):
        self.hook("How do you measure how close a foundation is to failure with a single number, when the loads "
                  "come in meganewtons and meganewton metres?",
                  ["Here's the puzzle. H and M have different units.",
                   "So distance in the H M plane depends on how you scale the axes. That's no good for a design "
                   "check.",
                   "The thesis has a neat trick: measure along the load's own ray."])
        self.section("Section 11", "Constraint 2: the distance to failure", "thesis Fig. 10.3 · guide p. 183")
        self.header("10.3 · The ULS constraint (guide p. 183)")
        self.tag("thesis")
        b = bullets(["the Table 10.1 **ULS loads** must not exceed the foundation's **capacity**",
                     "capacity = the **global failure envelope** in H–M (Chapters 7–9), from **oxCaisson-LEPP**",
                     "envelope traced by **4-swipe sequential swipe tests** (Chapter 7)",
                     "**structural** capacity **not checked**: the caisson is assumed **linear elastic**"],
                    width_chars=56, size=28)
        self.say("The second constraint is ultimate. The ultimate loads from Table 10.1 must lie inside the "
                 "foundation's failure envelope, the boundary of all load combinations it can carry, from Chapters "
                 "7 to 9.", FadeIn(b[:2]))
        self.say("The envelope comes from oxCaisson L E P P with four swipe sequential swipe tests. Structural "
                 "capacity isn't checked, because the steel caisson itself is assumed linear elastic.",
                 FadeIn(b[2:]))
        self.clear_stage()
        self.header("10.3 · Fig. 10.3: the codirectional projection (envelope made up)")
        self.tag("illustration")
        ax = Axes(x_range=[-1.3, 1.3, 0.5], y_range=[-1.3, 1.3, 0.5], x_length=5.4, y_length=5.4,
                  axis_config=dict(color=MUTED, include_tip=False, include_numbers=False)).shift(LEFT * 3 + DOWN * 0.2)
        hl = MathTex("H", font_size=30).next_to(ax.x_axis, RIGHT, buff=0.1)
        ml = MathTex("M", font_size=30).next_to(ax.y_axis, UP, buff=0.1)
        th = np.linspace(0, 2 * np.pi, 200)
        rx, ry = 1.0, 1.1
        ex, ey = rx * np.cos(th), ry * np.sin(th) + 0.25 * rx * np.cos(th)
        env = curve(ax, ex, ey, color=ACCENT)
        X = np.array([0.55, 0.62])
        d_dir = X / np.linalg.norm(X)
        # where the ray meets the made-up envelope
        from scipy.optimize import brentq

        def inside(t):
            h, m = t * d_dir
            c = h / rx
            s = (m - 0.25 * h) / ry
            return c * c + s * s - 1
        tA = brentq(inside, 0.01, 3)
        A = tA * d_dir
        O = Dot(ax.c2p(0, 0), color=INK)
        Xd = Dot(ax.c2p(*X), color=RED, radius=0.1)
        Ad = Dot(ax.c2p(*A), color=GOLD, radius=0.1)
        ray = DashedLine(ax.c2p(0, 0), ax.c2p(*(A * 1.15)), color=MUTED)
        lO = MathTex("O", font_size=30).next_to(O, DL, buff=0.05)
        lX = MathTex("X", font_size=30, color=RED).next_to(Xd, LEFT, buff=0.1)
        lA = MathTex("A", font_size=30, color=GOLD).next_to(Ad, UR, buff=0.05)
        defn = VGroup(Tex_(r"d_{ULS}=\frac{|OX|}{|OA|}", size=46, color=GOLD),
                      T("O: origin of the H–M plane", size=22),
                      T("X: the ULS load point", size=22, color=RED),
                      T("A: where ray OX meets the envelope", size=22, color=GOLD),
                      T("d_ULS = 1: on the envelope; > 1: failure", size=22)).arrange(DOWN, aligned_edge=LEFT,
                                                                                     buff=0.3)
        defn.to_edge(RIGHT, buff=0.7)
        self.play(FadeIn(ax), FadeIn(hl), FadeIn(ml))
        self.say("Here's thesis Figure 10.3, redrawn with a made up envelope. The blue curve is the failure "
                 "envelope in the H M plane.", Create(env))
        self.say("O is the origin, and X, in red, is the ultimate load point.", FadeIn(O), FadeIn(lO), FadeIn(Xd),
                 FadeIn(lX))
        self.say("Draw the ray from O through X and carry on until it hits the envelope at A. The thesis calls A "
                 "the codirectional projection of X.", Create(ray), FadeIn(Ad), FadeIn(lA))
        self.say("The distance to failure is the length O X divided by the length O A. Equal to one, the loads sit "
                 "on the envelope. Bigger than one, they're outside it: failure.", FadeIn(defn))
        self.clear_stage()
        self.board("Why a ratio along a ray (worked in the guide, p. 183)",
                   [(r"A=\lambda^\ast X", "Since A lies on the same ray as X, A is just X scaled by some factor "
                                          "lambda star."),
                    (r"d_{ULS}=\frac{|OX|}{|OA|}=\frac{|X|}{\lambda^\ast|X|}=\frac{1}{\lambda^\ast}",
                     "So the distance to failure is one over lambda star."),
                    (r"d_{ULS}=0.8\ \Rightarrow\ \lambda^\ast=1.25",
                     "Lambda star is the factor by which all loads could grow, in proportion, before failure. A "
                     "distance of 0.8 means the loads could rise by twenty five percent."),
                    (r"H\to aH,\ M\to bM:\ \ \frac{|OX|}{|OA|}\ \text{unchanged (collinear points)}",
                     "And here's the trick. Rescale the H axis by a and the M axis by b. O, X and A stay on one "
                     "straight line, and the ratio of lengths along a straight line is unchanged by such a "
                     "stretch. So the units don't matter.")],
                   kind="worked", size=36)
        self.header("10.3 · Finding A in practice (guide p. 183)")
        self.tag("thesis")
        ax2 = Axes(x_range=[0, 1.3, 0.5], y_range=[0, 1.4, 0.5], x_length=5.4, y_length=5.0,
                   axis_config=dict(color=MUTED, include_tip=False, include_numbers=False)).shift(LEFT * 3 + DOWN * 0.3)
        th2 = np.linspace(0.15, 1.35, 9)
        pts = [(rx * np.cos(t), ry * np.sin(t) + 0.25 * rx * np.cos(t)) for t in th2]
        dots = VGroup(*[Dot(ax2.c2p(*p), color=ACCENT, radius=0.07) for p in pts])
        near = sorted(pts, key=lambda p: abs(np.arctan2(p[1], p[0]) - np.arctan2(X[1], X[0])))[:3]
        hs = np.array([p[0] for p in near])
        ms = np.array([p[1] for p in near])
        coef = np.polyfit(hs, ms, 2)
        hh = np.linspace(min(hs) - 0.1, max(hs) + 0.1, 50)
        fitc = curve(ax2, hh, np.polyval(coef, hh), color=GOLD)
        ray2 = DashedLine(ax2.c2p(0, 0), ax2.c2p(*(A * 1.15)), color=MUTED)
        txt = bullets(["the swipe test gives **discrete** failure points",
                       "fit a **second-degree polynomial** to the points **near the load direction**",
                       "intersect it with the ray to find **A**"], width_chars=34, size=26).to_edge(RIGHT, buff=0.6)
        self.play(FadeIn(ax2))
        self.say("One practical detail. A swipe test doesn't give a smooth curve; it gives discrete failure points, "
                 "shown in blue.", FadeIn(dots), FadeIn(txt[0]))
        self.say("So the thesis fits a second degree polynomial through the points near the load direction, and "
                 "intersects that little curve with the ray to find A.", Create(fitc), Create(ray2),
                 FadeIn(txt[1:]))
        self.check("The ULS loads give d_ULS = 1.25. By what factor must the loads shrink before the design passes?",
                   ["0.8", "1.25", "0.75", "1.56"], correct=0,
                   explanation=["d_ULS = 1/λ*, so λ* = 0.8: the loads would have to fall to 80 % of their value.",
                                "Equivalently, the foundation needs 25 % more capacity along that ray."])
        self.recap(["ULS: **d_ULS = |OX| / |OA| ≤ 1**, A on the ray OX at the envelope",
                    "**d_ULS = 1/λ**, where **λ** is the factor the loads could grow by before failure",
                    "**Independent of axis scaling**; A found by a local **quadratic fit**"],
                   next_up="Next: putting cost and both constraints into one problem.")


# =====================================================================================
class S12_Eq102(C10Base):
    SECTION = "10.3 The design problem (Eq. 10.2)"

    def construct(self):
        self.hook("We have a cost, and two rules. Can we write the whole design brief on one line?",
                  ["Almost one line. Three, to be honest.",
                   "This is the moment the engineering problem becomes a maths problem.",
                   "And once it's a maths problem, a computer can solve it."])
        self.section("Section 12", "The design problem in one equation", "thesis Eq. 10.2 · guide p. 183")
        self.header("10.3 · Eq. 10.2 (guide p. 183)")
        self.tag("thesis")
        eq = Tex_(r"\min_{D,\ L/D}\ \ \pi D^3\left(0.004975\,\frac{L}{D}+0.0125\right)", size=48,
                  color=GOLD).shift(UP * 1.4)
        c1 = Tex_(r"\text{subject to}\quad d_{ULS}\le 1\quad(\text{ULS})", size=42).next_to(eq, DOWN, buff=0.5)
        c2 = Tex_(r"\theta_M\le 0.5^\circ\quad(\text{SLS})", size=42).next_to(c1, DOWN, buff=0.3).align_to(
            c1[0], RIGHT)
        self.say("Here it is, thesis Equation 10.2. Choose D and L over D to minimise the steel volume of Equation "
                 "10.1.", Write(eq))
        self.say("Subject to: the distance to failure is at most one, that's ultimate.", Write(c1))
        self.say("And the rotation under serviceability loads is at most half a degree.", Write(c2))
        note = src("θ_M from oxCaisson-NLE and -LEPP; d_ULS from oxCaisson-LEPP with 4-swipe tests", size=22)
        note.next_to(c2, DOWN, buff=0.6)
        self.play(FadeIn(note))
        self.wait(1)
        self.clear_stage()
        self.why("Look at the three parts. Which one is cheap to evaluate, and which are expensive?",
                 ["The **objective** is a one-line formula: **instant**.",
                  "Each **constraint** needs a full oxCaisson analysis: **seconds** to tens of seconds.",
                  "So nearly all the solver's time goes into **evaluating constraints**.",
                  "With 3DFE in their place, each evaluation would take **hours**."],
                 kind="BUT HOW?")
        self.recap(["**Eq. 10.2**: minimise steel volume over **D** and **L/D**",
                    "subject to **d_ULS ≤ 1** and **θ_M ≤ 0.5°**",
                    "The objective is free; the **constraints** cost an analysis each"],
                   next_up="Next: handing it to MATLAB's fmincon.")


# =====================================================================================
class S13_Eq103(C10Base):
    SECTION = "10.3 fmincon's standard form (Eq. 10.3)"

    def construct(self):
        self.hook("Solvers are fussy. They want every problem in exactly the same shape. What shape does fmincon "
                  "want?",
                  ["Think of it like filling in a form.",
                   "fmincon has boxes for an objective, inequality constraints, and bounds.",
                   "Our job is to rearrange Equation 10.2 so each piece fits its box."])
        self.section("Section 13", "fmincon's standard form", "thesis Eq. 10.3 · guide pp. 183–184")
        self.header("10.3 · Eq. 10.3 (guide p. 183)")
        self.tag("thesis")
        eq = VGroup(Tex_(r"\min_{\vec x}\ f(\vec x)", size=48, color=GOLD),
                    Tex_(r"\text{subject to}\quad \vec c(\vec x)\le \vec 0,", size=42),
                    Tex_(r"\vec{lb}\le\vec x\le\vec{ub}", size=42)).arrange(DOWN, buff=0.35).shift(UP * 1.2)
        self.say("Equation 10.2 is solved with fmincon, from MATLAB's Optimization Toolbox. It minimises problems "
                 "in this form: an objective f of x, a vector of inequality constraints c of x, each less than or "
                 "equal to zero, and lower and upper bounds on x.", Write(eq))
        where = bullets(["**f**: objective function", "**c**: inequality constraint function (a vector)",
                         "**x**: decision variables", "**lb, ub**: lower and upper bounds"], width_chars=48,
                        size=26).next_to(eq, DOWN, buff=0.5)
        self.play(FadeIn(where))
        self.wait(1)
        self.clear_stage()
        self.board("Mapping Eq. 10.2 onto Eq. 10.3 (guide p. 183)",
                   [(r"\vec x=[D,\ L/D]", "The decision variables are D and L over D."),
                    (r"f(\vec x)=\pi D^3\left(0.004975\,L/D+0.0125\right)", "The objective is Equation 10.1."),
                    (r"\vec c(\vec x)=\begin{bmatrix}d_{ULS}-1\\ \theta_M-0.5\end{bmatrix}\le\vec 0",
                     "Each constraint is rearranged to read something less than or equal to zero: d U L S minus "
                     "one, and theta M minus 0.5, with theta in degrees."),
                    (r"\vec{lb}=[6,\ 0],\qquad \vec{ub}=[18,\ 2]",
                     "Bounds: D between six and eighteen metres, L over D between zero and two."),
                    (r"\vec x_0=[12,\ 1]\ \ (\text{the average of the bounds})",
                     "And the starting guess is twelve metres and one: the average of the bounds.")],
                   kind="thesis", size=36)
        self.header("10.3 · Watch out: the bounds matter (guide p. 184)")
        self.tag("worked")
        w = self.box("caution", "The upper bound **L/D = 2** is the **largest aspect ratio** used to calibrate the "
                     "springs in **Chapters 3, 4 and 6**, so the springs are **never extrapolated**. This is the "
                     "guide's observation; the thesis gives **no reason** for the bounds. And the optimum ends up "
                     "**on this bound**.", width_chars=52, size=28)
        self.say("A warning from the guide. The upper bound L over D equals two is exactly the largest aspect ratio "
                 "used to calibrate the springs in Chapters 3, 4 and 6. So the springs are never asked to "
                 "extrapolate. That's the guide's observation; the thesis doesn't explain the bounds.", FadeIn(w))
        self.say("Why should you care? Because the optimum lands right on that bound. If the springs were valid "
                 "for longer skirts, the optimiser might have gone further still.")
        self.recap(["fmincon form: **min f(x)**, **c(x) ≤ 0**, **lb ≤ x ≤ ub** (Eq. 10.3)",
                    "x = [D, L/D]; c = [d_ULS − 1, θ_M − 0.5]; bounds **[6, 0]** to **[18, 2]**; start **[12, 1]**",
                    "**L/D ≤ 2** keeps the springs inside their calibration, and the optimum sits on it"],
                   next_up="Next: what does fmincon actually do inside?")


# =====================================================================================
class S14_HowSolversWork(C10Base):
    SECTION = "10.3 Background: how a gradient-based solver works"

    def construct(self):
        self.hook("fmincon never sees a picture of the design space. It's walking blindfolded. How does it find "
                  "the bottom?",
                  ["It feels the slope under its feet.",
                   "Then it takes a step downhill, checks the fences, and feels again.",
                   "That's a gradient based method. Let's open the black box a little."])
        self.section("Section 14", "Inside a gradient-based solver", "background (added) · guide p. 183")
        self.header("10.3 · One iteration, in words (background)")
        self.tag("background")
        steps = bullets(["**evaluate** f and c at the current design x",
                         "estimate **gradients** (slopes), here by **finite differences**: nudge D, nudge L/D, "
                         "re-run",
                         "build a simple **local model** of f and the constraints",
                         "solve that small model for a **step** that lowers f while keeping c ≤ 0",
                         "take the step, and **repeat** until the step and the improvement are tiny"],
                        width_chars=56, size=28)
        for i in range(5):
            self.say(["First, evaluate the objective and the constraints at the current design. For us that means "
                      "running oxCaisson.",
                      "Second, estimate the gradients. oxCaisson doesn't give slopes directly, so a solver can nudge "
                      "D a little, re run, nudge L over D, re run, and divide. Each nudge is another analysis.",
                      "Third, build a simple local model of the objective and the constraints, a bit like fitting "
                      "a tangent plane.",
                      "Fourth, solve that small, easy model for a step that lowers the cost while keeping the "
                      "constraints satisfied.",
                      "Fifth, take the step and repeat, until the steps and the improvements become tiny. That's "
                      "convergence."][i], FadeIn(steps[i]))
        note = src("This is general background on methods such as sequential quadratic programming; the thesis "
                   "does not say which fmincon algorithm it used.", size=20).next_to(steps, DOWN, buff=0.4)
        self.play(FadeIn(note))
        self.wait(1)
        self.clear_stage()
        self.why("If gradients cost extra analyses, why not just try every design on a fine grid?",
                 ["A grid of **n** values per variable needs **n²** analyses for two variables, **n³** for three.",
                  "A gradient method needs roughly **(number of variables + 1)** analyses per step.",
                  "So it scales far better as you add variables: wall thickness, lid thickness, depth of a layer...",
                  "The catch: it can stop at a **local** minimum, depending on where it starts."],
                 kind="BUT WHY?")
        self.header("10.3 · Local versus global (background, guide p. 183)")
        self.tag("illustration")
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 5, 1], x_length=8, y_length=3.6,
                  axis_config=dict(color=MUTED, include_tip=False, include_numbers=False)).shift(DOWN * 0.4)
        xs = np.linspace(0, 10, 300)
        ys = 2.5 + 1.2 * np.sin(xs * 1.1) + 0.08 * (xs - 6) ** 2 - 0.6 * np.exp(-(xs - 7.4) ** 2)
        c = curve(ax, xs, ys, color=ACCENT)
        i_loc = np.argmin(ys[:120])
        i_glob = np.argmin(ys)
        dl = Dot(ax.c2p(xs[i_loc], ys[i_loc]), color=ORANGE, radius=0.1)
        dg = Dot(ax.c2p(xs[i_glob], ys[i_glob]), color=GREEN, radius=0.1)
        ll = T("local minimum", size=22, color=ORANGE).next_to(dl, DOWN)
        lg = T("global minimum", size=22, color=GREEN).next_to(dg, DOWN)
        ball = Dot(ax.c2p(0.3, ys[9]), color=GOLD, radius=0.12)
        self.play(FadeIn(ax), Create(c))
        self.say("Here's a made up one dimensional cost curve. Start a downhill walker at the left, and it rolls "
                 "into the first valley and stops.", ball.animate.move_to(dl.get_center()), run_time=2)
        self.say("That's a local minimum. The global minimum, the true cheapest design, is further right, behind a "
                 "hill the walker never climbs.", FadeIn(dl), FadeIn(ll), FadeIn(dg), FadeIn(lg))
        self.say("That's why the guide adds a note: fmincon is a gradient based local solver, so in general it may "
                 "stop at a local minimum. A good habit is to check the answer another way. And that's exactly "
                 "what the thesis does next, with contour plots.")
        self.recap(["Gradient methods: **evaluate, estimate slopes, model, step, repeat**",
                    "Far fewer analyses than a fine grid, and **scales** to more variables",
                    "But only a **local** guarantee: **check** the answer another way"],
                   next_up="Next: the results, first drawn as maps of the whole design space.")
