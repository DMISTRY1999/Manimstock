"""Part I, Chapter 10 (scenes 15-18): the graphical route (Figs 10.4-10.6), why the optimum sits in the top-left
corner, the fmincon result, and the 3DFE check of the optimum (Fig. 10.7, Section 10.4).

Source: guide pp. 184-185 (thesis Sections 10.3-10.4). The contours drawn here come from a MADE-UP smooth
surface with the thesis's trends (ch10_common.toy_dULS); the thesis's own contours come from oxCaisson runs.
The SciPy run on that surface is our demonstration of a gradient-based solver, not the thesis's fmincon run."""
from ch10_common import *  # noqa: F401,F403


# =====================================================================================
class S15_Graphical(C10Base):
    SECTION = "10.3 The graphical route (Figs 10.4-10.6)"

    def construct(self):
        self.hook("Before trusting a black-box solver, wouldn't you like to see the whole landscape?",
                  ["The thesis thinks so too.",
                   "Before running fmincon, it maps the entire design space as contour plots.",
                   "Forty two designs, twenty minutes, and a picture worth a thousand iterations."])
        self.section("Section 15", "The graphical route: contour maps", "thesis Figs 10.4–10.6 · guide p. 184")
        self.header("10.3 · The data points (guide p. 184)")
        self.tag("thesis")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.6)
        ax = axg[0]
        dots = VGroup(*[Dot(ax.c2p(d, ld), color=ACCENT, radius=0.06) for d in GRID_D for ld in GRID_LD])
        info = bullets(["**D** = 6, 8, ..., 18 m (7 values)", "**L/D** = 0, 0.25, 0.5, 1, 1.5, 2 (6 values)",
                        "**42 designs** (worked here)", "d_ULS: **14 min** with LEPP (about **20 s** each)",
                        "θ_M: **6 min** with NLE (**7** with LEPP)"], width_chars=30, size=24).to_edge(RIGHT, buff=0.5)
        self.play(FadeIn(axg))
        self.say("Here's the grid. Diameters of six, eight, up to eighteen metres, seven values. Aspect ratios of "
                 "zero, a quarter, a half, one, one and a half and two, six values. Seven times six is forty two "
                 "designs.", LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.02), FadeIn(info[:3]),
                 run_time=2.5)
        self.say("Computing the distance to failure at all forty two took fourteen minutes with oxCaisson L E P P, "
                 "about twenty seconds each. The rotations took six minutes with N L E, seven with L E P P. "
                 "Contours were then interpolated between the points.", FadeIn(info[3:]))
        self.clear_stage()
        self.header("10.3 · Fig. 10.4-style map of d_ULS (made-up surface, same trends)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        levels = [5, 3, 2, 1.5, 1, 0.7, 0.5, 0.3]
        cs = VGroup(*[contour_line(ax, toy_dULS, lv, color=(RED if lv == 1 else MUTED),
                                   width=(5 if lv == 1 else 2)) for lv in levels])
        labs = VGroup(*[T(f"{lv:g}", size=18, color=(RED if lv == 1 else MUTED)).next_to(c.get_end(), UP, buff=0.05)
                        for lv, c in zip(levels, cs) if len(c.points)])
        feas = feasible_region(ax, toy_dULS, 1.0, color=GREEN, opacity=0.2)
        cap = bullets(["thesis: contours from **10** (small, shallow) to **0.15** (large, deep)",
                       "filled: **d_ULS ≤ 1**, ULS-feasible", "drawing: a **made-up** surface with that trend"],
                      width_chars=26, size=22).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(axg))
        self.say("Here's the idea of thesis Figure 10.4. I've drawn it from a made up smooth surface that has the "
                 "same trend, because we don't have the thesis's data. In the thesis the distance to failure runs "
                 "from about ten for small, shallow caissons down to 0.15 for large, deep ones.",
                 LaggedStart(*[Create(c) for c in cs], lag_ratio=0.15), FadeIn(labs), FadeIn(cap[0]), run_time=3)
        self.say("The red contour is d U L S equals one. To its right, shaded green, the caisson survives the "
                 "storm loads: that's the ULS feasible region.", FadeIn(feas), FadeIn(cap[1:]))
        self.clear_stage()
        self.header("10.3 · Fig. 10.5: the rotation maps (guide p. 184)")
        self.tag("thesis")
        b = bullets(["(a) θ_M from **oxCaisson-LEPP**, (b) from **oxCaisson-NLE**; filled where **θ_M ≤ 0.5°**",
                     "LEPP values **never exceeded 0.5°**, so its SLS boundary is a **coarse extrapolation**",
                     "**convergence problems** prevented computing θ_M where **d_ULS > 1**",
                     "unfilled regions include designs where the **SLS loads exceed the capacity**",
                     "some NLE contours **stop short** of L/D = 0 where **L/D ≤ 0.25**"],
                    width_chars=60, size=26)
        self.say("Figure 10.5 does the same for rotation, twice: once from L E P P and once from N L E. Filled "
                 "regions satisfy the half degree limit.", FadeIn(b[0]))
        self.say("Some honest caveats from the thesis. The L E P P rotations never actually exceeded half a degree "
                 "at the grid points, so its serviceability boundary is a coarse extrapolation.", FadeIn(b[1]))
        self.say("And where the distance to failure exceeds one, the rotation calculations ran into convergence "
                 "problems, which makes sense: if the serviceability loads are beyond the capacity, there is no "
                 "equilibrium rotation to find. Some N L E contours stop short of L over D equals zero for this "
                 "reason.", FadeIn(b[2:]))
        self.clear_stage()
        self.header("10.3 · Fig. 10.6: cost with both constraints (illustration)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        vcs = VGroup(*[vol_contour(ax, v, color=GOLD, width=2) for v in [10, 20, 40, 70, 100, 150, 220]])
        uls = contour_line(ax, toy_dULS, 1.0, color=RED, width=5)
        sls = contour_line(ax, toy_theta, 0.5, color=PURPLE, width=4)
        feas = feasible_region(ax, toy_dULS, 1.0, color=GREEN, opacity=0.18)
        star = Star(n=5, outer_radius=0.16, color=WHITE, fill_opacity=1).move_to(ax.c2p(6.7, 2.0))
        lab = VGroup(T("gold: steel volume (Eq. 10.1, exact)", size=20, color=GOLD),
                     T("red: d_ULS = 1 (made-up surface)", size=20, color=RED),
                     T("purple: θ_M = 0.5° (made-up surface)", size=20, color=PURPLE),
                     T("thesis graphical optimum: 6.7 m, L/D = 2, 21.2 m³", size=20, color=INK)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(axg))
        self.say("Figure 10.6 overlays everything. Gold: contours of steel volume, ten to two hundred and twenty "
                 "cubic metres. These are exact.", Create(vcs), FadeIn(lab[0]), run_time=2)
        self.say("Red: the ultimate boundary. Purple: the serviceability boundary, from my made up surface. Notice "
                 "it lies to the left of the red one, inside the region that already fails ultimate. So "
                 "serviceability never bites: ultimate governs, exactly as the thesis found.", Create(uls),
                 Create(sls), FadeIn(feas), FadeIn(lab[1:3]))
        self.say("The cheapest feasible point is the top left corner of the green region. The thesis reads it off "
                 "its own plot as 6.7 metres, L over D of two, and 21.2 cubic metres.", FadeIn(star), FadeIn(lab[3]))
        self.recap(["Grid of **7 × 6 = 42** designs; **14 + 6 min** of oxCaisson runs",
                    "d_ULS falls from **≈10** (small, shallow) to **≈0.15** (large, deep)",
                    "**ULS governs**; graphical optimum **6.7 m, L/D = 2, 21.2 m³**"],
                   next_up="Next: why the top-left corner, of all places?")


# =====================================================================================
class S16_TopLeftCorner(C10Base):
    SECTION = "10.3 Why the top-left corner"

    def construct(self):
        self.hook("Of all the designs that survive the storm, why is the cheapest one squeezed into a corner?",
                  ["This is the most important piece of reasoning in the chapter.",
                   "It's a tug of war between two terms in Equation 10.1.",
                   "And the corner is where the rope runs out."])
        self.section("Section 16", "Why the top-left corner", "guide p. 184")
        self.header("10.3 · Sliding along the boundary (illustration)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        uls = contour_line(ax, toy_dULS, 1.0, color=RED, width=5)
        feas = feasible_region(ax, toy_dULS, 1.0, color=GREEN, opacity=0.15)
        self.play(FadeIn(axg), Create(uls), FadeIn(feas))
        from scipy.optimize import brentq
        lds = np.linspace(0.3, 2.0, 30)
        ds = [brentq(lambda d: toy_dULS(d, ld) - 1, 6, 18) for ld in lds]
        vols = [float(steel_volume(d, ld)) for d, ld in zip(ds, lds)]
        tracker = ValueTracker(0)
        dot = always_redraw(lambda: Dot(ax.c2p(np.interp(tracker.get_value(), range(30), ds),
                                               np.interp(tracker.get_value(), range(30), lds)), color=GOLD,
                                        radius=0.11))
        vtxt = always_redraw(lambda: T(f"steel ≈ {np.interp(tracker.get_value(), range(30), vols):.0f} m³",
                                       size=28, color=GOLD).to_edge(RIGHT, buff=0.5).shift(UP * 1.5))
        self.add(dot, vtxt)
        self.say("Put a bead on the red boundary, where the distance to failure is exactly one, and slide it. Going "
                 "up the boundary, L over D grows and the required diameter shrinks: a deeper skirt lets a smaller "
                 "caisson carry the same storm.", tracker.animate.set_value(29), run_time=6)
        self.say("Watch the steel fall as the bead climbs. This is the made up surface, so the numbers are only "
                 "indicative, but the direction is the thesis's.")
        self.clear_stage()
        self.board("The tug of war (worked in the guide, p. 184)",
                   [(r"\mathrm{Vol}=\pi D^3\left(0.004975\,\tfrac{L}{D}+0.0125\right)",
                     "Here's the tug of war. Steel falls with D cubed but rises only linearly with L over D."),
                    (r"\text{on } d_{ULS}=1:\ \ L/D\uparrow\ \Rightarrow\ D\downarrow",
                     "On the ultimate boundary, a deeper skirt allows a smaller diameter."),
                    (r"D^3\ \text{falls faster than}\ (0.004975\,L/D+0.0125)\ \text{rises}",
                     "And the cube of D falls faster than the small linear bracket rises. So sliding to smaller D "
                     "keeps saving steel."),
                    (r"\text{until } L/D=2\ (\text{upper bound}):\ \text{the corner}",
                     "It keeps saving until L over D hits its upper bound of two. That's the corner."),
                    (r"\text{active: } d_{ULS}=1,\ L/D=2;\qquad \text{slack: } \theta_M<0.5^\circ",
                     "At the corner, two constraints are active: the distance to failure equals one, and L over D "
                     "equals two. Serviceability is slack.")],
                   kind="worked", size=36)
        self.why("If the bound on L/D were removed, where would the optimum go?",
                 ["It would keep sliding up the ULS boundary to **longer skirts** and **smaller D**...",
                  "...until the **bracket's linear growth** finally balanced the **D³ saving**, or another "
                  "constraint bit.",
                  "But beyond **L/D = 2** the springs are **extrapolated**, so the model can't be trusted there.",
                  "And as we'll see, **installability** stops it long before that."],
                 kind="WHAT IF?")
        self.recap(["Along **d_ULS = 1**, deeper skirts allow **smaller D**",
                    "Steel **∝ D³** beats the **linear** cost of L/D, so slide to the **corner**",
                    "Active: **ULS** and **L/D = 2**; slack: **SLS**"],
                   next_up="Next: does fmincon agree with the picture?")


# =====================================================================================
class S17_Solver(C10Base):
    SECTION = "10.3 The solver result"

    def construct(self):
        self.hook("Eleven trials. Thirteen minutes. Eighty percent less steel than the starting guess. Is that "
                  "really all it took?",
                  ["It really is.",
                   "Let's follow fmincon from its starting guess to the answer.",
                   "And then let's ask why its answer differs slightly from the picture's."])
        self.section("Section 17", "fmincon finds the optimum", "guide p. 184")
        self.header("10.3 · The thesis's run (guide p. 184)")
        self.tag("thesis")
        tbl = table([["", "D (m)", "L/D", "steel (m³)"],
                     ["start", "12", "1", "94.9 (worked here)"],
                     ["fmincon optimum", "6.4", "2", "18.5"],
                     ["graphical optimum", "6.7", "2", "21.2"]], [4.0, 2.0, 1.6, 3.4], size=26).shift(UP * 1.0)
        self.play(FadeIn(tbl))
        self.say("fmincon started at twelve metres and L over D of one, and arrived at 6.4 metres and two, in eleven "
                 "trials and thirteen minutes. The path is drawn on thesis Figure 10.6.")
        self.say("The steel drops from about 94.9 cubic metres at the start, the guide's number, to 18.5: an eighty "
                 "percent saving.")
        self.clear_stage()
        self.header("10.3 · A demonstration run (our calculation, made-up surface)")
        self.tag("illustration")
        axg = design_axes().shift(DOWN * 0.2 + LEFT * 1.3)
        ax = axg[0]
        uls = contour_line(ax, toy_dULS, 1.0, color=RED, width=4)
        feas = feasible_region(ax, toy_dULS, 1.0, color=GREEN, opacity=0.15)
        vcs = VGroup(*[vol_contour(ax, v, color=GOLD, width=1.5) for v in [20, 40, 70, 100, 150]])
        res, path = toy_optimise(False)
        pts = [ax.c2p(*p) for p in path]
        dots = VGroup(*[Dot(p, color=ACCENT, radius=0.07) for p in pts])
        segs = VGroup(*[Line(pts[i], pts[i + 1], color=ACCENT, stroke_width=3) for i in range(len(pts) - 1)])
        info = VGroup(T("SciPy SLSQP on the made-up surface", size=20, color=ORANGE),
                      T(f"{len(path) - 1} steps to D = {res.x[0]:.1f} m, L/D = {res.x[1]:.1f}", size=22),
                      T(f"steel {res.fun:.1f} m³", size=22, color=GOLD),
                      T("(the thesis used fmincon on oxCaisson:", size=18, color=MUTED),
                      T(" 11 trials, 13 min)", size=18, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        info.to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(axg), FadeIn(vcs), Create(uls), FadeIn(feas))
        self.say("To see what a solver's path looks like, I ran SciPy's S L S Q P, a gradient based solver much "
                 "like fmincon, on my made up surface, from the same start. The made up surface was built to pass "
                 "through the thesis's optimum, so don't read the agreement as a check; read it as a picture of "
                 "how the search moves.", FadeIn(dots[0]), FadeIn(info[0]))
        self.say("Each blue dot is one step. It heads left and up, towards cheaper designs, then hugs the red "
                 "boundary into the corner.", LaggedStart(*[AnimationGroup(Create(s), FadeIn(d)) for s, d in
                                                            zip(segs, dots[1:])], lag_ratio=0.5),
                 FadeIn(info[1:]), run_time=4)
        self.clear_stage()
        self.why("The picture said 6.7 m; the solver said 6.4 m. Does a 5 % difference matter?",
                 ["The graphical answer is **interpolated** between grid points 2 m apart, so it's **coarser**.",
                  "More data points would sharpen it, at more computing time.",
                  "But steel goes with **D³**: **1.047³ ≈ 1.15**.",
                  "So 5 % more diameter means about **15 % more steel**: **21.2** against **18.5 m³**."],
                 kind="BUT WHY?")
        self.recap(["fmincon: **(12, 1) → (6.4, 2)** in **11 trials, 13 min**",
                    "Steel **94.9 → 18.5 m³**: about **80 %** saved",
                    "Graphical **6.7 m** is coarser; **5 % in D ≈ 15 % in steel**"],
                   next_up="Next: is the optimum actually safe? A finite element check.")


# =====================================================================================
class S18_Check3DFE(C10Base):
    SECTION = "10.4 Discussion and the 3DFE check (Fig. 10.7)"

    def construct(self):
        self.hook("An optimiser always pushes a design right up to the edge. So how sure are we the edge is in the "
                  "right place?",
                  ["This is the scary part of optimisation.",
                   "The answer is, by construction, as close to failure as the rules allow.",
                   "So if the model is wrong, the optimum is wrong. Time for an independent check."])
        self.section("Section 18", "Discussion and the finite element check", "thesis Section 10.4 · guide pp. 184–185")
        self.header("10.4 · Two routes compared (guide p. 184)")
        self.tag("thesis")
        tbl = table([["", "Graphical (contours)", "Solver (fmincon)"],
                     ["time", "about 20 min", "13 min"],
                     ["shows the whole space", "yes, aids understanding", "no"],
                     ["automated", "no", "yes"],
                     ["accuracy", "lower (interpolated)", "higher"],
                     ["more than 2 variables", "unusable", "fine"]], [4.4, 4.4, 4.0], size=24)
        self.play(FadeIn(tbl))
        self.say("Both routes were quick only because oxCaisson is fast: about twenty minutes graphically, thirteen "
                 "with the solver. With finite elements, either would be impractical.")
        self.say("The graphical route shows the whole feasible space, which really helps understanding. But it isn't "
                 "automated, it's less accurate, and you can't draw a contour map with more than two decision "
                 "variables.")
        self.clear_stage()
        self.header("10.4 · The 3DFE check of the optimum (guide pp. 184–185)")
        self.tag("thesis")
        setup = self.box("thesis", "3DFE of the optimum: **D = 6.4 m, L/D = 2**, **von Mises** soil with the **Fig. "
                         "10.1** profiles.", width_chars=56, size=26).shift(UP * 2.0)
        a = self.box("thesis", "**(a) SLS:** oxCaisson-LEPP rotation under the SLS loads **agrees reasonably** "
                     "with 3DFE and **stays below 0.5°**.", width_chars=28, size=24)
        b = self.box("thesis", "**(b) ULS:** the H–M envelope **agrees very well** where **H and M have the same "
                     "sign**, less well elsewhere. The **ULS loads lie inside** it.", width_chars=28, size=24)
        VGroup(a, b).arrange(RIGHT, buff=0.5, aligned_edge=UP).next_to(setup, DOWN, buff=0.4)
        self.say("Now the independent check. The thesis ran three dimensional finite elements on the optimum, 6.4 "
                 "metres and L over D of two, with von Mises soil following the Figure 10.1 profiles.", FadeIn(setup))
        self.say("Figure 10.7a: under the serviceability loads, the L E P P rotation agrees reasonably with finite "
                 "elements and stays below half a degree.", FadeIn(a))
        self.say("Figure 10.7b: the H M envelopes agree very well where H and M have the same sign, less well in "
                 "the other quadrants. And the ultimate loads lie inside the finite element envelope.", FadeIn(b))
        self.clear_stage()
        self.why("The envelopes only agree well in one pair of quadrants. Why is that good enough here?",
                 ["Remember the load ray: **M/H ≈ +41 m**, so H and M have the **same sign**.",
                  "The design loads therefore lie in **exactly the quadrant** where the match is best.",
                  "d_ULS is measured **along that ray**, so it only needs the envelope **in that direction**.",
                  "Elsewhere the mismatch exists, but it doesn't touch **this** design check."],
                 kind="BUT WHY?")
        self.recap(["Both routes are fast **only because oxCaisson is fast**",
                    "Graphical: insight, but manual, coarse, **two variables max**",
                    "3DFE confirms: **θ_M < 0.5°**, ULS loads **inside** the envelope, best match in the **load "
                    "quadrant**"],
                   next_up="Next: the seabed's revenge. Can we actually install it?")
