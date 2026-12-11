"""Part I, Chapter 10 (scenes 0-4): why size a caisson by optimisation, the manual design loop, a primer on
constrained optimisation, why speed is everything, and the two unknowns D and L/D.

Source: guide pp. 180-181 (thesis Sections 10.1-10.2). The optimisation primer, the toy problem and the
time estimates are added background or worked here; they are marked on screen."""
from ch10_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C10Base):
    SECTION = "Chapter 10: sizing a caisson by optimisation"

    def construct(self):
        self.hook("You've built a model that's 440 times faster than finite elements. So what? What can you "
                  "actually do with all that speed?",
                  ["Welcome to Chapter 10! After nine chapters of building tools, today we finally use them.",
                   "Chapter 1 made a bold promise: design methods fast enough to search every possible foundation, "
                   "not just a short list.",
                   "Today we test that promise. Can a computer find the cheapest suction caisson that passes the "
                   "design checks, in minutes? Spoiler: yes. But the ground has a twist waiting for us."])
        self.section("Chapter 10", "Case study: sizing a caisson by optimisation",
                     "thesis Sections 10.1–10.4 · Eqs 10.1–10.3 · Table 10.1 · Figs 10.1–10.8 · guide pp. 180–186")
        self.header("10 · Where the tools come from (guide p. 180)")
        self.tag("thesis")
        road = table([["Tool", "From", "Used here for"],
                      ["oxCaisson-NLE", "Ch 6", "serviceability: rotation under SLS loads"],
                      ["oxCaisson-LEPP", "Ch 9", "ultimate: failure envelope, rotation"],
                      ["sequential swipe test", "Ch 7", "tracing the H–M envelope (4 swipes)"],
                      ["fmincon optimiser", "MATLAB", "searching the design space (Eq. 10.3)"]],
                     [4.0, 1.8, 6.4], size=22)
        self.play(FadeIn(road), run_time=1.0)
        self.say("Here's the toolkit for today. oxCaisson N L E from Chapter 6 checks serviceability. oxCaisson "
                 "L E P P from Chapter 9 checks the ultimate limit state, with envelopes traced by the sequential "
                 "swipe test of Chapter 7. And a standard optimiser from MATLAB does the searching.")
        self.clear_stage()
        self.header("10 · The headline result (guide p. 180)")
        self.tag("thesis")
        a = self.box("thesis", "**Ignoring installation:** D = **6.4 m**, L/D = **2**, **18.5 m³** of steel. "
                     "Found in **11 trials, about 13 minutes**.", width_chars=30, size=26)
        b = self.box("caution", "**But:** it needs **962 kPa** of suction to install, and only about **350 kPa** "
                     "is available. It can't be sucked in!", width_chars=30, size=26)
        c = self.box("thesis", "**With an installability limit:** D = **11.2 m**, L/D = **0.74**, **71.4 m³**: "
                     "about **four times** the steel.", width_chars=30, size=26)
        VGroup(a, b, c).arrange(RIGHT, buff=0.35, aligned_edge=UP).scale_to_fit_width(13).shift(DOWN * 0.2)
        self.say("Let me give you the ending first, because the journey is the interesting part. Ignoring "
                 "installation, the optimiser finds a caisson six point four metres wide with skirts twice as long "
                 "as its diameter, using eighteen and a half cubic metres of steel. It takes eleven trials and "
                 "about thirteen minutes.", FadeIn(a))
        self.say("But there's a catch. That caisson would need nine hundred and sixty two kilopascals of suction "
                 "to push it into the seabed, and the sea only gives you about three hundred and fifty.",
                 FadeIn(b))
        self.say("Add installability as a constraint and the answer flips completely: a wide, shallow caisson, "
                 "eleven point two metres across with L over D of 0.74, using about four times the steel. By the "
                 "end of this chapter you'll know exactly why each of those numbers comes out the way it does.",
                 FadeIn(c))
        self.clear_stage()
        self.objectives(["Explain why foundation sizing is a **constrained optimisation** problem.",
                         "Read the **London Array** design loads (**Table 10.1**) and the **Cowden clay** inputs.",
                         "Derive the **steel volume** formula (**Eq. 10.1**) and explain why it is cubic in **D**.",
                         "Define the **distance to failure d_ULS** and the **SLS rotation limit θ_M ≤ 0.5°**.",
                         "Write the design problem (**Eq. 10.2**) in **fmincon**'s standard form (**Eq. 10.3**).",
                         "Explain why the optimum sits in the **top-left corner** and which constraints are "
                         "**active**.",
                         "Estimate the **installation suction** and explain how it **flips** the optimum."],
                        intro="By the end of this chapter, here's what you'll be able to do.")
        self.header("10 · The plan of the chapter")
        self.tag(None)
        rows = table([["Part", "Question", "Thesis", "Scenes"],
                      ["Why optimise", "loop, primer, speed, unknowns", "§10.1", "1 – 4"],
                      ["Inputs and cost", "loads, soil, steel volume", "Table 10.1, Figs 10.1–10.2, Eq. 10.1",
                       "5 – 9"],
                      ["The problem", "SLS, d_ULS, standard form", "Eqs 10.2–10.3, Fig. 10.3", "10 – 14"],
                      ["Results", "contours, corner, solver, 3DFE", "Figs 10.4–10.7", "15 – 18"],
                      ["Installability", "suction, re-optimise, summary", "Fig. 10.8, §10.4", "19 – 22"]],
                     [3.0, 4.6, 4.2, 1.4], size=21)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's the route in five legs. We'll set up the problem properly, solve it two ways, check it "
                 "against finite elements, and then let the seabed have its say.")
        self.recap(["Ch 6 + Ch 7 + Ch 9 models inside an **optimiser**",
                    "Without installation: **6.4 m, L/D = 2, 18.5 m³** in **13 min**",
                    "With a **350 kPa** suction limit: **11.2 m, L/D = 0.74, 71.4 m³**"],
                   next_up="First: how is a foundation sized by hand, and why is that slow?")


# =====================================================================================
class S01_DesignLoop(C10Base):
    SECTION = "10.1 The design loop"

    def construct(self):
        self.hook("How does an engineer choose the size of a foundation? Is there a formula that just spits out "
                  "the answer?",
                  ["Sadly, no. There's no formula that takes loads and soil and returns the perfect caisson.",
                   "Instead, designers guess, check, and guess again.",
                   "Let's watch that loop, and spot the step a computer could take over."])
        self.section("Section 1", "The design loop, and why optimise", "thesis Section 10.1 · guide p. 180")
        self.header("10.1 · Two limit states only (guide p. 180)")
        self.tag("thesis")
        sls = self.box("thesis", "**SLS (serviceability):** displacement and **rotation** of the foundation stay "
                       "under set limits.", width_chars=30, size=26)
        uls = self.box("thesis", "**ULS (ultimate):** design geotechnical and structural **capacities** exceed the "
                       "extreme design loads.", width_chars=30, size=26)
        fls = self.box("caution", "**FLS (fatigue)** is **left out** here, for simplicity.", width_chars=30,
                       size=26)
        VGroup(sls, uls, fls).arrange(RIGHT, buff=0.35, aligned_edge=UP).scale_to_fit_width(13)
        self.say("For simplicity, the case study checks only two limit states. Serviceability: the foundation "
                 "mustn't move or tilt too much under everyday loads.", FadeIn(sls))
        self.say("And ultimate: under the extreme storm loads, the foundation must have enough capacity.",
                 FadeIn(uls))
        self.say("The fatigue limit state, the slow damage from millions of wave cycles, is left out. Keep that in "
                 "mind; we'll come back to it in the limitations.", FadeIn(fls))
        self.clear_stage()
        self.header("10.1 · The manual loop (guide p. 180)")
        self.tag("thesis")
        names = ["1. Guess the size", "2. Compute the behaviour", "3. Check the limit states",
                 "4. Too safe? smaller.\nFails? bigger.", "5. Repeat until cheapest"]
        R = 2.3
        nodes = VGroup()
        for i, n in enumerate(names):
            ang = PI / 2 - i * 2 * PI / 5
            t = T(n, size=22, color=INK)
            r = RoundedRectangle(width=max(3.0, t.width + 0.4), height=t.height + 0.5, corner_radius=0.15,
                                 color=ACCENT, fill_color=ACCENT, fill_opacity=0.1)
            nodes.add(VGroup(r, t).move_to([R * 1.45 * np.cos(ang), R * np.sin(ang) - 0.3, 0]))
        arrows = VGroup(*[CurvedArrow(nodes[i].get_center(), nodes[(i + 1) % 5].get_center(), angle=-PI / 4,
                                      color=MUTED, stroke_width=2).scale(0.55) for i in range(5)])
        for i in range(5):
            self.say(["Step one: guess a foundation size, from experience or a rule of thumb.",
                      "Step two: compute how that foundation behaves under the design loads. That's an analysis: "
                      "by hand, with springs, or with finite elements.",
                      "Step three: check whether the behaviour satisfies the limit states.",
                      "Step four: if it passes with lots of spare margin, it's overly conservative, so try smaller. "
                      "If it fails, try bigger.",
                      "Step five: repeat until you've found the cheapest design that passes."][i],
                     FadeIn(nodes[i]), Create(arrows[i]))
        self.clear_stage()
        self.why("If the loop is that simple, why is it slow?",
                 ["Every pass round the loop needs **one full foundation analysis** (step 2).",
                  "With **3DFE** one analysis takes **hours**, so you can afford only a **handful** of passes.",
                  "So designers stop at a design that is **good enough**, not the **best** one.",
                  "The steps themselves are **mechanical**: evaluate, compare, choose a direction, test convergence."],
                 kind="BUT WHY?")
        self.header("10.1 · The loop is an algorithm (guide p. 181)")
        self.tag("thesis")
        tbl = table([["Manual step", "Optimisation language"],
                     ["2–3 compute and check", "evaluate the **constraints**"],
                     ["4 smaller or bigger?", "choose a **search direction**"],
                     ["5 repeat until cheapest", "test **convergence**"],
                     ["cost of the design", "the **objective function**"]],
                    [5.2, 6.0], size=24)
        self.play(FadeIn(tbl), run_time=0.8)
        self.say("Look at the steps again with a mathematician's eyes. Steps two and three evaluate the "
                 "constraints. Step four picks a search direction. Step five tests convergence. And what we're "
                 "minimising, the cost, is an objective function.")
        self.say("In other words, the manual loop is exactly what an optimisation algorithm automates. The thesis "
                 "puts it simply: the design problem is a constrained optimisation problem.")
        self.matters("On a wind farm you might have **dozens to hundreds of foundations**, with soil that changes "
                     "from one turbine to the next. A method that sizes each one **automatically** and finds the "
                     "**cheapest** design can save a great deal of steel, and steel is money.")
        self.recap(["Only **SLS** and **ULS** checked here; **FLS** left out",
                    "Manual design = **guess, analyse, check, adjust, repeat**",
                    "That loop **is** a constrained optimisation; each pass costs **one analysis**"],
                   next_up="Next: a quick primer on constrained optimisation itself.")


# =====================================================================================
class S02_OptPrimer(C10Base):
    SECTION = "10.1 Background: constrained optimisation"

    def construct(self):
        self.hook("Find the lowest point of a valley, but you're not allowed past a fence. Where do you end up?",
                  ["Here's a question you've probably answered on a hike without thinking.",
                   "If the lowest point is on the far side of a fence, you can't reach it.",
                   "So you walk downhill until you hit the fence, then slide along it. That's constrained "
                   "optimisation in one sentence."])
        self.section("Section 2", "A primer on constrained optimisation", "background (added) · guide p. 181")
        self.definition("Constrained optimisation problem",
                        "Choose the decision variables to minimise an objective function, subject to constraints "
                        "that every acceptable choice must satisfy. The choices that satisfy all constraints form "
                        "the feasible region.",
                        formula=r"\min_{\vec x}\ f(\vec x)\quad\text{s.t.}\quad c_k(\vec x)\le 0",
                        spoken="Let's define it precisely. A constrained optimisation problem has decision "
                               "variables that you choose, an objective function to minimise, such as cost, and "
                               "constraints that every acceptable choice must satisfy. The choices that satisfy "
                               "all the constraints form the feasible region.",
                        note="Background (added in the guide, p. 181).")
        self.header("10.1 · A toy problem (illustration)")
        self.tag("illustration")
        ax = plane_axes_simple()
        ax.to_edge(LEFT, buff=0.8).shift(DOWN * 0.2)
        A = ax[0]
        circles = VGroup(*[Circle(radius=A.x_axis.unit_size * r, color=GOLD, stroke_width=2,
                                  stroke_opacity=0.7).move_to(A.c2p(0, 0)) for r in [0.4, 0.7071, 1.0, 1.3]])
        line = Line(A.c2p(-0.3, 1.3), A.c2p(1.3, -0.3), color=RED, stroke_width=4)
        region = Polygon(A.c2p(-0.3, 1.3), A.c2p(1.6, 1.6), A.c2p(1.3, -0.3), stroke_width=0,
                         fill_color=GREEN, fill_opacity=0.18)
        star = Star(n=5, outer_radius=0.14, color=GOLD, fill_opacity=1).move_to(A.c2p(0.5, 0.5))
        eqs = VGroup(Tex_(r"\min\ f=x^2+y^2", size=36, color=GOLD),
                     Tex_(r"\text{s.t. } x+y\ge 1", size=36, color=RED),
                     Tex_(r"\Rightarrow\ x=y=\tfrac12,\ f=\tfrac12", size=36, color=INK)).arrange(DOWN, buff=0.4,
                                                                                               aligned_edge=LEFT)
        eqs.to_edge(RIGHT, buff=0.9)
        self.play(FadeIn(ax))
        self.say("Here's a toy problem with made up numbers. Minimise x squared plus y squared. The gold circles "
                 "are contours of the objective: every point on one circle has the same cost, and the cost grows "
                 "outwards.", Create(circles), FadeIn(eqs[0]))
        self.say("Without a constraint, the answer is obviously the origin. But now add a fence: x plus y must be "
                 "at least one. The green side is feasible.", Create(line), FadeIn(region), FadeIn(eqs[1]))
        self.say("Walk downhill from anywhere in the green, and you hit the red line. The best point is where the "
                 "smallest circle just touches the line: x equals y equals a half.", FadeIn(star), FadeIn(eqs[2]))
        self.clear_stage()
        self.why("At the optimum, why does the circle just touch the line, rather than cross it?",
                 ["If a contour **crossed** the line, part of it would lie inside the feasible region.",
                  "Then you could move along the line to a **smaller** contour and pay **less**.",
                  "So at the optimum the contour is **tangent** to the constraint.",
                  "Equivalently, the **gradient of f** points straight **against** the constraint's normal."],
                 kind="BUT HOW?")
        self.header("10.1 · Active and slack constraints (background)")
        self.tag("background")
        act = self.box("background", "**Active** constraint: it holds with **equality** at the optimum. It "
                       "**decides** where the optimum is. Here x + y = 1.", width_chars=30, size=26)
        slk = self.box("background", "**Slack** (inactive) constraint: satisfied with **room to spare**. Removing it "
                       "would **not** change the answer.", width_chars=30, size=26)
        VGroup(act, slk).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        self.say("Two words we'll use all chapter. A constraint is active if it holds with equality at the "
                 "optimum. It's the fence you're leaning on.", FadeIn(act))
        self.say("A constraint is slack if it's satisfied with room to spare. You could delete it and the answer "
                 "wouldn't move. In the caisson problem, you'll see ultimate is active and serviceability is "
                 "slack.", FadeIn(slk))
        self.clear_stage()
        self.board("The tangency condition (KKT, background)",
                   [(r"\nabla f + \mu\,\nabla c = \vec 0,\qquad \mu\ge 0",
                     "Here's the tangency condition in symbols. At a constrained optimum, the gradient of the "
                     "objective plus mu times the gradient of the active constraint is zero, with mu not negative. "
                     "These are the Karush Kuhn Tucker conditions."),
                    (r"c=1-x-y\le 0:\ \ (2x,2y)+\mu(-1,-1)=\vec 0",
                     "For our toy: write the constraint as one minus x minus y less than or equal to zero. Its "
                     "gradient is minus one, minus one."),
                    (r"x=y=\mu/2,\quad x+y=1\ \Rightarrow\ \mu=1",
                     "So x equals y equals mu over two, and the active constraint gives mu equals one."),
                    (r"\mu=\frac{\partial f^\ast}{\partial(\text{limit})}:\ \text{price of the fence}",
                     "And mu has a lovely meaning. It's how much the best cost would improve if you relaxed the "
                     "fence a little: the price of the constraint. A slack constraint has a price of zero.")],
                   kind="background")
        self.recap(["Decision variables, **objective**, **constraints**, **feasible region**",
                    "At the optimum the objective's contour is **tangent** to an **active** constraint",
                    "**Slack** constraints don't affect the answer; KKT multiplier μ = price of a constraint"],
                   next_up="Next: why this whole approach lives or dies by speed.")


def plane_axes_simple():
    ax = Axes(x_range=[-0.3, 1.6, 0.5], y_range=[-0.3, 1.6, 0.5], x_length=5.0, y_length=5.0,
              axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=20, include_numbers=True,
                               decimal_number_config=dict(num_decimal_places=1, color=MUTED)))
    a = MathTex("x", font_size=30, color=INK).next_to(ax.x_axis, RIGHT, buff=0.15)
    b = MathTex("y", font_size=30, color=INK).next_to(ax.y_axis, UP, buff=0.15)
    return VGroup(ax, a, b)


# =====================================================================================
class S03_SpeedMatters(C10Base):
    SECTION = "10.1 Why speed is everything"

    def construct(self):
        self.hook("An optimiser might need fifty analyses to find the best design. If each takes two hours, how "
                  "long do you wait?",
                  ["Let's do the arithmetic, because it's the whole point of the thesis.",
                   "Fifty analyses times two hours is a hundred hours. That's four days of computing for one "
                   "foundation.",
                   "Now multiply by every turbine on a wind farm. You see the problem."])
        self.section("Section 3", "Why speed is everything", "thesis Section 10.1 · guide p. 181")
        self.header("10.1 · The approach stands or falls on speed (guide p. 181)")
        self.tag("thesis")
        b = self.box("thesis", "Every trial design needs **one foundation analysis**, so the approach **stands or "
                     "falls on how fast that analysis is**.", width_chars=50, size=28).shift(UP * 1.5)
        self.say("The guide puts it bluntly. Every trial needs one foundation analysis, so the approach stands or "
                 "falls on how fast that analysis is.", FadeIn(b))
        tbl = table([["Model", "One analysis", "42 designs (grid)", "Source"],
                     ["3DFE (footing swipe)", "about 1.7 h", "about 3 days", "Ch 9: 1.7 h"],
                     ["oxCaisson-LEPP", "about 20 s", "14 min", "Ch 10: 14 min for 42"],
                     ["oxCaisson-NLE (rotation)", "about 9 s", "6 min", "Ch 10: 6 min for 42"]],
                    [4.2, 2.6, 3.0, 3.2], size=22).next_to(b, DOWN, buff=0.5)
        self.say("Here are the numbers. Chapter 9 timed a single finite element swipe test at about 1.7 hours. In "
                 "this chapter, oxCaisson L E P P evaluated forty two designs in fourteen minutes, about twenty "
                 "seconds each, and oxCaisson N L E computed the rotations for all forty two in six minutes.",
                 FadeIn(tbl))
        note = src("3DFE for 42 designs = 42 × 1.7 h ≈ 71 h ≈ 3 days (worked here; the thesis does not run it).",
                   size=20).next_to(tbl, DOWN, buff=0.35)
        self.say("For comparison, forty two finite element runs at 1.7 hours each would be about seventy one hours, "
                 "roughly three days. That's my arithmetic, not the thesis's; the thesis never ran it, which is "
                 "rather the point.", FadeIn(note))
        self.clear_stage()
        self.header("10.1 · A precedent: monopiles (guide p. 181)")
        self.tag("thesis")
        mono = monopile(top=(0, 1.2), seabed=-0.6, embed=2.2, d=0.35).shift(LEFT * 4.5)
        sea = Line(LEFT * 6.5 + DOWN * 0.6, LEFT * 2.5 + DOWN * 0.6, color=SOIL, stroke_width=4)
        txt = bullets(["**Doherty & Lehane (2017)** automated **monopile** design this way",
                       "minimised cost subject to **ULS and SLS**",
                       "found the **minimum-weight** monopile: embedded **length** and **diameter**",
                       "lateral soil reactions (**Suryasentana & Lehane 2014**) take **CPT data** directly"],
                      width_chars=46, size=26).to_edge(RIGHT, buff=0.7)
        self.play(FadeIn(sea), FadeIn(mono))
        self.say("This idea isn't new for monopiles. Doherty and Lehane, in 2017, minimised the cost of a monopile "
                 "subject to the ultimate and serviceability limit states, and found the lightest embedded length "
                 "and diameter.", FadeIn(txt[:3]))
        self.say("Their lateral soil reactions, from Suryasentana and Lehane 2014, the same surname as our thesis author, take "
                 "digital cone penetration test data as direct input.", FadeIn(txt[3]))
        self.clear_stage()
        self.header("10.1 · Background: the cone penetration test (guide p. 181)")
        self.tag("background")
        ground = Rectangle(width=6, height=4, fill_color=SOIL_DARK, fill_opacity=0.6, stroke_width=0).shift(
            LEFT * 3 + DOWN * 1.2)
        rod = Line(LEFT * 3 + UP * 1.6, LEFT * 3 + DOWN * 0.4, color=STEEL, stroke_width=8)
        cone = Triangle(color=STEEL, fill_color=STEEL, fill_opacity=1).scale(0.18).rotate(PI).next_to(rod, DOWN,
                                                                                                    buff=0)
        rodg = VGroup(rod, cone)
        ax = Axes(x_range=[0, 10, 5], y_range=[-8, 0, 2], x_length=3.4, y_length=3.8,
                  axis_config=dict(color=MUTED, include_tip=False, include_numbers=False)).shift(RIGHT * 3 + DOWN * 0.4)
        xl = T("tip resistance", size=20, color=MUTED).next_to(ax, UP, buff=0.15)
        yl = T("depth", size=20, color=MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        zz = np.linspace(0, -8, 80)
        qc = 2 + 0.6 * (-zz) + 0.8 * np.sin(-zz * 1.7)
        prof = curve(ax, qc, zz, color=GOLD)
        self.play(FadeIn(ground), FadeIn(rodg), FadeIn(ax), FadeIn(xl), FadeIn(yl))
        self.say("Quick background. In a cone penetration test, a cone on a rod is pushed steadily into the ground, "
                 "and the resistance at its tip and along a sleeve is recorded with depth.",
                 rodg.animate.shift(DOWN * 2.6), Create(prof), run_time=3)
        self.say("The profile on the right is made up, just to show the idea: a continuous record of how strong "
                 "the ground is, every few centimetres.")
        self.say("Feeding that record straight into the design removes much of the subjective interpretation of "
                 "soil parameters, which Doherty and colleagues in 2018 identified as a large source of "
                 "uncertainty in foundation design.")
        self.recap(["One analysis per trial: **speed decides** whether optimisation is practical",
                    "oxCaisson: **seconds** per design; 3DFE: **hours**",
                    "Precedent: **Doherty & Lehane (2017)** optimised monopiles using **CPT** data"],
                   next_up="Next: what exactly are we choosing for a caisson?")


# =====================================================================================
class S04_Unknowns(C10Base):
    SECTION = "10.1 The unknowns: D and L"

    def construct(self):
        self.hook("A monopile and a caisson can both hold up a turbine. What does a caisson have to worry about "
                  "that a monopile doesn't?",
                  ["Think about how each one gets into the ground.",
                   "A monopile is hammered in. A caisson is sucked in.",
                   "And sucking only works up to a point. Hold that thought; it decides the ending."])
        self.section("Section 4", "The unknowns: diameter and skirt length", "thesis Section 10.1 · guide p. 181")
        self.header("10.1 · Two decision variables (guide p. 181)")
        self.tag("thesis")
        cs = caisson_section(D=3.0, L=2.2, t=0.08, lid=0.16).shift(LEFT * 3.2 + UP * 0.3)
        bot = cs.get_bottom()
        dD = DoubleArrow(cs.get_corner(UL) + UP * 0.4, cs.get_corner(UR) + UP * 0.4, color=ACCENT, buff=0)
        lD = MathTex("D", font_size=36, color=ACCENT).next_to(dD, UP, buff=0.1)
        dL = DoubleArrow(cs.get_corner(UR) + RIGHT * 0.4, [cs.get_corner(UR)[0] + 0.4, bot[1], 0], color=GOLD, buff=0)
        lL = MathTex("L", font_size=36, color=GOLD).next_to(dL, RIGHT, buff=0.1)
        txt = bullets(["unknowns: skirt length **L** and diameter **D**",
                       "of a **single (\"mono\") suction caisson** under one turbine",
                       "the optimiser works with **D** and the aspect ratio **L/D**",
                       "steel thicknesses are **fixed fractions** of D"],
                      width_chars=40, size=26).to_edge(RIGHT, buff=0.7)
        self.play(FadeIn(cs))
        self.say("Here are our two unknowns: the diameter D and the skirt length L of a single suction caisson "
                 "under one wind turbine. The thesis calls it a mono caisson, by analogy with a monopile.",
                 GrowFromCenter(dD), FadeIn(lD), GrowFromCenter(dL), FadeIn(lL), FadeIn(txt[:2]))
        self.say("The optimiser actually works with D and the aspect ratio L over D. That's natural: Chapters 3 to "
                 "9 calibrated all the springs in terms of L over D. And the steel thicknesses are fixed fractions "
                 "of D, so these two numbers describe the whole caisson.", FadeIn(txt[2:]))
        self.clear_stage()
        self.why("Why can't we just copy the monopile approach and stop there?",
                 ["A caisson's design is **heavily influenced by installability**.",
                  "It goes in by **suction**: pump water out of the lid and the pressure difference pushes it down.",
                  "Too much skirt friction and the available suction **can't** push it in.",
                  "So the thesis finds the optimum **twice**: first **without** installation, then **with** it."],
                 kind="BUT WHY?")
        self.recap(["Decision variables: **D** and **L/D**",
                    "Thicknesses scale with D, so (D, L/D) fixes the caisson",
                    "Installability matters for caissons: optimise **without**, then **with** it"],
                   next_up="Next: the loads and the soil for our hypothetical site.")
