"""Part I, Chapter 7 (scenes 0-4): what the chapter is for, sublevel and level sets (Definitions 7.1-7.2), failure
envelopes and uniaxial capacities (Definitions 7.3-7.4), why the procedures need comparing (Section 7.1), and the
two families of computer analysis, FEA and FELA (Section 7.3).

Source: guide pp. 105-108 (thesis Sections 7.1-7.3). The landscape picture of level sets, the hardening versus
perfectly plastic animation, the bearing capacity history and the FEA/FELA explainer are background added here."""
from ch07_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C7Base):
    SECTION = "Chapter 7: finding failure envelopes numerically"

    def construct(self):
        self.hook("You want the edge of a cliff, in the dark. Do you walk at it, or feel your way along it?",
                  ["Welcome to Chapter 7!",
                   "Up to now our soil could squash and bend, but it could never break. That changes today.",
                   "Once soil can fail, every foundation has an edge: a boundary between the loads it can carry and "
                   "the loads that make it fail.",
                   "And finding that edge with a computer turns out to be surprisingly tricky. Walk straight at it "
                   "and you only find one spot at a time. Try to feel your way along it, and you can slip off "
                   "without noticing.",
                   "So this chapter is a race between four ways of finding the edge. Let's meet the runners."])
        self.section("Chapter 7", "Finding failure envelopes numerically",
                     "thesis Sections 7.1–7.6 · Definitions 7.1–7.4 · Eq. 7.1 · Tables 7.1–7.2 · guide pp. 105–117")
        self.header("7 · Where we are (guide p. 105)")
        self.tag("thesis")
        road = table([["Chapters", "Soil model", "What can happen"],
                      ["3 – 6", "elastic (linear, then non-linear)", "it squashes and bends, never breaks"],
                      ["7 – 9", "linear elastic, perfectly plastic", "it can fail"],
                      ["7", "(tool 1) compute a failure envelope", "this chapter"],
                      ["8", "(tool 2) fit a formula to it", "next chapter"],
                      ["9", "plastic part of the oxCaisson springs", "uses both tools"]],
                     [2.0, 5.2, 5.0], size=21)
        self.play(FadeIn(road), run_time=1.0)
        self.say("Here's the road map. Chapters 3 to 6 treated the soil as elastic, first linear and then non-linear. "
                 "However hard you pushed, the soil only deformed. It never failed.")
        self.say("Chapters 7 to 9 switch to linear elastic, perfectly plastic soil, which can fail.")
        self.say("And before the thesis can build the plastic part of the oxCaisson springs in Chapter 9, it needs "
                 "two tools. Tool one, this chapter: a reliable way to compute a failure envelope with a computer. "
                 "Tool two, Chapter 8: a way to turn the computed points into a well behaved formula.")
        self.clear_stage()
        self.definition("Failure envelope (in plain words)",
                        "The boundary, in a space whose axes are the load components, between the load combinations "
                        "a foundation can carry and those that make it fail.",
                        formula=r"\text{inside: safe}\qquad\text{on it: failure}\qquad\text{outside: unreachable}",
                        spoken="So what is a failure envelope? It's a boundary, drawn in a space whose axes are the "
                               "load components, like vertical load and horizontal load. Inside it are the load "
                               "combinations the foundation can carry. On it, the foundation fails.",
                        note="guide p. 105 · formal version: Definition 7.3")
        self.header("7 · The four runners (guide p. 105)")
        self.tag("thesis")
        four = table([["Procedure", "Who controls what", "Run with"],
                      ["Displacement probe", "you choose how it moves; it tells you the load", "FEA (Abaqus)"],
                      ["Load probe", "you choose the load direction; it finds how big", "FELA (OxLim)"],
                      ["Single swipe", "push one way, then swipe sideways", "FEA (Abaqus)"],
                      ["Sequential swipe", "turn the push direction in small steps", "FEA (Abaqus)"]],
                     [3.4, 6.2, 2.6], size=21)
        self.play(FadeIn(four), run_time=1.0)
        self.say("And here are the four runners. The displacement probe: you decide how the foundation moves, and "
                 "the computer tells you the load.")
        self.say("The load probe: you decide the direction of the load, and the computer finds how big it can get.")
        self.say("The single swipe: push the foundation one way until it fails, then swipe it sideways.")
        self.say("And the sequential swipe: the same idea, but you turn the direction of the push gently, in small "
                 "steps.")
        self.say("They're judged on three things: accuracy, computing time, and resolution, which means how many "
                 "reliable points on the envelope one run gives you.")
        self.clear_stage()
        self.why("Before I tell you the winner: which would you bet on, and why?",
                 ["**The winner (guide p. 105):** the **sequential swipe**.",
                  "It is **as accurate** as probing point by point,",
                  "**nearly three times faster** than displacement probes,",
                  "and it gives **far more points** on the envelope. So Chapter 9 uses it.",
                  "The surprise of the chapter: the **single swipe**, a classic method, **under-predicts**, often badly. "
                  "We'll find out why."],
                 kind="GUESS FIRST")
        self.objectives(["Define **sublevel** and **level sets** and use them to describe a yield surface "
                         "(**Defs 7.1–7.2**).",
                         "Explain why, for non-hardening soil, the **failure envelope is the yield surface** "
                         "(**Def. 7.3**), and what **uniaxial capacities** are (**Def. 7.4**).",
                         "Tell **FEA** from **FELA**, and explain how FELA's **bounds** bracket the answer.",
                         "Predict where a **displacement probe** ends, using **normality**.",
                         "Explain why a **single swipe** can drift inside the envelope.",
                         "Use **Eq. 7.1** to plan a **sequential swipe**.",
                         "Read **Tables 7.1–7.2** and justify the verdict."],
                        intro="Here's what you'll be able to do by the end of this chapter.")
        self.header("7 · The plan of the chapter")
        self.tag(None)
        rows = table([["Step", "Question it answers", "Thesis", "Scenes"],
                      ["Language", "what exactly is an envelope?", "Defs 7.1–7.4", "1 – 2"],
                      ["Why compare", "and with which computer tools?", "§7.1, §7.3", "3 – 4"],
                      ["The four procedures", "how does each find the edge?", "§7.3, Eq. 7.1", "5 – 9"],
                      ["Strip footing test", "how many swipes are enough?", "Figs 7.3–7.4", "10"],
                      ["3D study", "set-up, plan, results, time", "§7.4–7.5, Tables 7.1–7.2", "11 – 15"],
                      ["Verdict", "which procedure wins?", "§7.6", "16 – 17"]],
                     [3.2, 4.8, 3.6, 1.3], size=20)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's our route. First, a precise language for envelopes. Then why the comparison matters and "
                 "which computer tools are used. Then the four procedures one by one, including the star of the "
                 "chapter, Equation 7.1.")
        self.say("Then a test on a strip footing with an exact answer, the 3D study itself, its results and its "
                 "computing times, and finally the verdict.")
        self.say("And, like the last two chapters, we've coded a little toy model for this course, so you can watch a "
                 "swipe slip off the envelope with your own eyes. I'll always tell you when a picture is our toy and "
                 "when it's the thesis.")
        self.matters("Offshore foundations carry vertical load, horizontal load and moment all at once: weight, waves "
                     "and wind. A failure envelope tells a designer, in one picture, every combination the foundation "
                     "can take. If the computer draws that picture too small, the foundation is over-designed and "
                     "expensive. If it draws it too big, it's unsafe.")
        self.recap(["Chapters 7–9: soil that can fail. Chapter 7 computes envelopes; Chapter 8 fits formulas.",
                    "A failure envelope separates the loads a foundation can carry from those that fail it.",
                    "Four procedures: displacement probe, load probe, single swipe, sequential swipe.",
                    "The winner: the sequential swipe. The surprise: the single swipe under-predicts."],
                   next_up="First, a precise language: sublevel sets and level sets.")


# =====================================================================================
class S01_LevelSets(C7Base):
    SECTION = "7.2 Sublevel and level sets (Definitions 7.1-7.2)"

    def construct(self):
        self.hook("What do a contour map, a flooded valley and a yield surface have in common?",
                  ["Mathematicians have a lovely, precise way of talking about regions and their edges.",
                   "Once you see it as a landscape and a flood, you'll never forget it.",
                   "And it's exactly the language the next three chapters use."])
        self.section("Section 1", "Sublevel sets and level sets",
                     "thesis Definitions 7.1–7.2 (after Boyd & Vandenberghe 2004) · guide p. 106")
        self.header("7.2 · A function of several variables (guide p. 106)")
        self.tag("thesis")
        f1 = MathTex(r"f:\ \mathbb{R}^n\to\mathbb{R},\qquad (x_1,\dots,x_n)\ \mapsto\ f(x_1,\dots,x_n)",
                     font_size=42, color=INK).shift(UP * 1.2)
        f2 = bullets(["**x₁ … xₙ**: stresses, or for a whole foundation, **load components** (V, H, M …)",
                      "**f**: a **yield function**, one number for each state"], width_chars=60, size=26
                     ).next_to(f1, DOWN, buff=0.6)
        self.play(Write(f1), run_time=1.5)
        self.say("Throughout, f is a real valued function of n real variables: you feed it n numbers, it gives you "
                 "one number back.")
        self.say("In plasticity the variables are stresses, or, for a whole foundation, load components like V, H and "
                 "M. And f is a yield function.", FadeIn(f2[0]))
        self.say("It takes a state and tells you one number about it: negative, zero or positive. That sign is the "
                 "whole story, as we'll see.", FadeIn(f2[1]))
        self.clear_stage()
        self.board("Definitions 7.1 and 7.2",
                   [(r"C_m=\{(x_1,\dots,x_n)\ \mid\ f(x_1,\dots,x_n)\le m\}\qquad\text{(sublevel set)}",
                     "Definition 7.1. The m sublevel set of f is the set of all points where f is less than or equal "
                     "to a given constant m."),
                    (r"C^*_m=\{(x_1,\dots,x_n)\ \mid\ f(x_1,\dots,x_n)=m\}\qquad\text{(level set)}",
                     "Definition 7.2. The m level set is the set of all points where f equals m exactly. The thesis "
                     "writes it with a star, C m star, to keep the two apart."),
                    (r"m:\ \text{a fixed number, the height at which } f \text{ is cut}",
                     "And m is just a fixed number: the height at which we cut the function."),
                    (r"\text{yield surface}=C^*_0,\qquad\text{elastic states}=C_0",
                     "In elasto-plasticity, the yield surface is the zero level set, and the elastic states, together "
                     "with the surface itself, form the zero sublevel set.")],
                   kind="thesis")
        self.header("7.2 · Picture it as a landscape (guide p. 106)")
        self.tag("illustration")
        ax = Axes(x_range=(-1.6, 1.6, 0.5), y_range=(-1.6, 1.6, 0.5), x_length=5.2, y_length=5.2,
                  axis_config=dict(color=MUTED, stroke_width=2, include_tip=False, font_size=18),
                  x_axis_config=dict(include_numbers=False), y_axis_config=dict(include_numbers=False)
                  ).shift(LEFT * 3.0 + DOWN * 0.3)
        xl = MathTex("x_1", font_size=28, color=INK).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex("x_2", font_size=28, color=INK).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=1.0)
        fm = MathTex(r"f=x_1^2+x_2^2-1", font_size=36, color=GOLD).to_edge(RIGHT, buff=1.0).shift(UP * 2.0)
        self.say("Here's the guide's example: f equals x one squared plus x two squared, minus one.", Write(fm))
        cols = [ACCENT, GREEN, GOLD, ORANGE]
        rings = VGroup()
        for mval, c in zip([-0.5, 0.0, 0.5, 1.0], cols):
            r = np.sqrt(1 + mval)
            rings.add(Circle(radius=ax.x_axis.unit_size * r, color=c, stroke_width=3).move_to(ax.c2p(0, 0)))
        labs = VGroup(*[T(f"f = {m:g}", size=20, color=c) for m, c in zip([-0.5, 0, 0.5, 1], cols)]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(fm, DOWN, buff=0.5)
        self.say("Think of f as a landscape over the plane, a bowl, lowest in the middle. Its contour lines are "
                 "circles.", Create(rings), FadeIn(labs), run_time=2.0)
        self.say("Each circle is a level set: the contour at height m. The green one, at height zero, is the unit "
                 "circle. That's the zero level set.", Indicate(rings[1], color=GREEN))
        disc = Circle(radius=ax.x_axis.unit_size, fill_color=ACCENT, fill_opacity=0.35, stroke_width=0
                      ).move_to(ax.c2p(0, 0))
        self.say("Now flood the bowl. Pour water in until it stands at height zero. The flooded area, the whole unit "
                 "disc, is the zero sublevel set: everything at or below that contour.",
                 FadeIn(disc, scale=0.2), run_time=2.0)
        d11 = Dot(ax.c2p(1, 1), color=RED, radius=0.08)
        d11l = MathTex(r"(1,1):\ f=1>0", font_size=28, color=RED).next_to(d11, UR, buff=0.1)
        self.say("And the point one comma one? f there is one plus one minus one, which is one. Positive. It's on "
                 "dry land, above the water line.", FadeIn(d11), FadeIn(d11l))
        reg = bullets(["**f < 0**: elastic states (under water)",
                       "**f = 0**: the yield surface (the shoreline)",
                       "**f > 0**: states a perfectly plastic material **can never reach**"],
                      width_chars=34, size=22).next_to(labs, DOWN, buff=0.5).align_to(labs, LEFT)
        self.say("So a yield function splits space into three regions. Below zero: elastic states. Exactly zero: the "
                 "yield surface, the shoreline.", FadeIn(reg[0]), FadeIn(reg[1]))
        self.say("Above zero: states that a perfectly plastic material can never reach. The water can't stand above "
                 "the shoreline.", FadeIn(reg[2]))
        self.clear_stage()
        self.why("But why can a perfectly plastic material never reach f > 0?",
                 ["Inside, f < 0, the material is **elastic**: load and deformation change together.",
                  "When the state reaches **f = 0**, the material **yields**: it can deform without limit at that load.",
                  "Pushing further only adds **plastic** deformation; the stress **stays on** the surface.",
                  "A perfectly plastic material **never hardens**, so the surface **never grows** to let the state out.",
                  "So **f > 0** is simply **out of reach**, like a water level above the shore of a bowl that overflows."],
                 kind="BUT WHY?")
        self.check("For f = x₁² + x₂² − 1, which point lies on the 0-level set?",
                   options=["(0, 0)", "(0.6, 0.8)", "(1, 1)", "(0.5, 0.5)"], correct=1,
                   explanation=["0.6² + 0.8² − 1 = 0.36 + 0.64 − 1 = 0, so it's on the unit circle.",
                                "(0, 0) and (0.5, 0.5) give f < 0: inside, elastic. (1, 1) gives f = 1: unreachable."])
        self.recap(["Sublevel set C_m: all points where f ≤ m. Level set C*_m: all points where f = m.",
                    "Landscape picture: a level set is a contour; a sublevel set is the flooded area below it.",
                    "Yield surface = 0-level set; elastic states (with the surface) = 0-sublevel set.",
                    "f > 0 can never be reached by a perfectly plastic material."],
                   next_up="Now from stresses to whole foundations: the failure envelope.")


# =====================================================================================
class S02_Envelope(C7Base):
    SECTION = "7.2 Failure envelopes and uniaxial capacities (Definitions 7.3-7.4)"

    def construct(self):
        self.hook("When is the first yield also the last word?",
                  ["In a lot of materials, yielding is just the beginning. They get stronger as they deform.",
                   "Then first yield and final failure are two different things.",
                   "But the soil in this chapter is special. For it, they're the same. Let's see why."])
        self.section("Section 2", "Failure envelopes and uniaxial capacities",
                     "thesis Definitions 7.3–7.4 · guide pp. 106–107")
        self.definition("Failure envelope (Definition 7.3)",
                        "A hypersurface that defines the combinations of n-dimensional loads (n ≥ 1) that cause the "
                        "ultimate limit state, i.e. plastic failure of a foundation. For a non-hardening material it "
                        "is the yield surface in the space of the global load vector P, written as the 0-level set "
                        "of the yield function.",
                        formula=r"\{\vec P\ \mid\ f(\vec P)=0\}",
                        spoken="Definition 7.3. A failure envelope is a hypersurface that defines the combinations of "
                               "n dimensional loads that cause the ultimate limit state, that is, plastic failure of a "
                               "foundation. For a non-hardening material, it's the yield surface in the space of the "
                               "global load vector P, written as the zero level set of the yield function.",
                        note="thesis Definition 7.3 · guide p. 106")
        self.header("7.2 · What is a hypersurface? (guide p. 106)")
        self.tag("background")
        hs = table([["Load components", "The envelope is a ...", "Example"],
                    ["2 (V, H)", "curve", "the VH envelope"],
                    ["3 (V, H, M)", "ordinary surface", "a rugby-ball-like VHM surface"],
                    ["6 (all of them)", "5-dimensional “skin”", "in 6-dimensional load space"]],
                   [3.4, 4.0, 4.6], size=22)
        self.play(FadeIn(hs), run_time=1.0)
        self.say("Hypersurface sounds scary, but it's just the n dimensional version of a surface: one dimension "
                 "fewer than the space it lives in.")
        self.say("With two load components, say V and H, the envelope is a curve. With three, V, H and M, it's an "
                 "ordinary surface, a bit like a rugby ball. With all six load components, it's a five dimensional "
                 "skin in six dimensional load space. Nobody can draw that, but the maths doesn't mind.")
        self.clear_stage()
        self.header("7.2 · Hardening versus perfectly plastic (guide p. 106)")
        self.tag("background")
        axL = load_axes(xr=(0, 1.5, 0.5), yr=(0, 1.5, 0.5), xl=4.0, yl=4.0, xlab="V", ylab="H", numbers=False
                        ).shift(LEFT * 3.3 + DOWN * 0.4)
        axR = load_axes(xr=(0, 1.5, 0.5), yr=(0, 1.5, 0.5), xl=4.0, yl=4.0, xlab="V", ylab="H", numbers=False
                        ).shift(RIGHT * 3.3 + DOWN * 0.4)
        tL = T("hardening", size=26, color=ORANGE, weight=BOLD).next_to(axL, UP, buff=0.3)
        tR = T("perfectly plastic (this chapter)", size=26, color=GREEN, weight=BOLD).next_to(axR, UP, buff=0.3)
        self.play(FadeIn(axL), FadeIn(axR), FadeIn(tL), FadeIn(tR), run_time=1.0)
        s = ValueTracker(0.55)
        envL = always_redraw(lambda: toy_envelope_scaled(axL[0], s.get_value(), ORANGE))
        envR = toy_envelope_scaled(axR[0], 1.0, GREEN)
        self.play(Create(envL), Create(envR), run_time=1.2)
        self.say("On the left, a hardening material. Its yield surface, in orange, grows as plastic deformation "
                 "builds up.", s.animate.set_value(1.0), run_time=3.0)
        self.say("So the first time you touch it, that's first yield. Keep pushing, it keeps growing, and final "
                 "failure comes later, on a bigger surface.", s.animate.set_value(1.25), run_time=3.0)
        self.say("On the right, a perfectly plastic, non hardening material. Its yield surface never moves and never "
                 "grows.", Indicate(envR, color=GREEN))
        self.say("So the moment you reach it, you've reached the ultimate limit state. First yield and failure are "
                 "the same event, and the yield surface is the failure envelope.")
        self.clear_stage()
        self.box_play("interpretation",
                      "Because the soil model in Chapters 7–9 is non-hardening, the procedures that find **failure "
                      "envelopes** also find the **yield surfaces** of the model. That's exactly how Chapter 9 uses "
                      "them: the yield surfaces of the oxCaisson springs are computed with these procedures.",
                      "So here's the practical upshot. Because the soil is non-hardening, any procedure that finds a "
                      "failure envelope also finds the yield surface of the model. And that's exactly how Chapter 9 "
                      "will use them.")
        self.definition("Uniaxial capacity (Definition 7.4)",
                        "The capacity of a foundation when only one load component is applied (only one of Q, V, H, "
                        "M). The uniaxial capacities under torsional, vertical, lateral and moment loading are "
                        "written Q₀, V₀, H₀ and M₀.",
                        formula=r"Q_0,\quad V_0,\quad H_0,\quad M_0",
                        spoken="Definition 7.4. The uniaxial capacity is the capacity of a foundation when only one "
                               "load component is applied. Under torsion, vertical, lateral and moment loading, they're "
                               "written Q nought, V nought, H nought and M nought.",
                        note="stated in thesis Section 7.5 · guide p. 106")
        self.header("7.2 · Normalise, and every envelope crosses at 1 (guide pp. 106–107)")
        self.tag("illustration")
        ax = load_axes(xr=(0, 6, 1), yr=(0, 3, 1), xl=7.0, yl=3.5, xlab="V", ylab="H").shift(DOWN * 0.5 + LEFT * 1.0)
        self.play(FadeIn(ax), run_time=0.8)
        V0, H0 = 5.0, 2.4
        sx, sy = ValueTracker(V0), ValueTracker(H0)
        env = always_redraw(lambda: VMobject(color=ACCENT, stroke_width=4).set_points_smoothly(
            [ax[0].c2p(sx.get_value() * v, sy.get_value() * float(env_H(v))) for v in np.linspace(0, 1, 120)]))
        dV = always_redraw(lambda: Dot(ax[0].c2p(sx.get_value(), 0), color=GOLD))
        dH = always_redraw(lambda: Dot(ax[0].c2p(sx.get_value() / 2, sy.get_value()), color=GOLD))
        self.play(Create(env), FadeIn(dV), FadeIn(dH), run_time=1.2)
        lab = VGroup(MathTex(r"V_0", font_size=30, color=GOLD), MathTex(r"H_0", font_size=30, color=GOLD))
        lab[0].add_updater(lambda m: m.next_to(dV, DOWN, buff=0.35))
        lab[1].add_updater(lambda m: m.next_to(dH, UP, buff=0.15))
        self.add(lab)
        self.say("Geometrically, the uniaxial capacities are where the envelope cuts the load axes. Here's a made up "
                 "envelope that cuts the V axis at V nought, and reaches its biggest H, H nought, somewhere in the "
                 "middle.")
        nm = MathTex(r"\tilde V=\frac{V}{V_0},\quad \tilde H=\frac{H}{H_0},\quad \tilde M=\frac{M}{M_0}",
                     font_size=36, color=INK).to_edge(RIGHT, buff=0.5).shift(UP * 2.0)
        self.say("Now divide each load by its own uniaxial capacity. V tilde is V over V nought, H tilde is H over H "
                 "nought, and so on.", Write(nm))
        self.say("Watch what happens to the envelope.", sx.animate.set_value(1.0), sy.animate.set_value(1.0),
                 run_time=3.0)
        self.say("Every envelope now crosses its axes at one, or at plus and minus one when the capacities are "
                 "symmetric. So envelopes of very different foundations become directly comparable.")
        lab.clear_updaters()
        self.say("Hold on to this idea. It's also Step 1 of the recipe in Chapter 8.")
        self.clear_stage()
        self.check("A hardening material first touches its yield surface at load P₁ and fails at P₂. For the "
                   "perfectly plastic soil of Chapter 7, how do P₁ and P₂ compare?",
                   options=["P₂ > P₁ always", "P₂ = P₁", "P₂ < P₁", "It depends on the mesh"], correct=1,
                   explanation=["The yield surface of a non-hardening material never moves or grows, so first yield "
                                "is the ultimate limit state: the failure envelope is the yield surface (guide "
                                "p. 106)."])
        self.recap(["Failure envelope (Def. 7.3): the hypersurface of load combinations that cause plastic failure; "
                    "written {P | f(P) = 0}.",
                    "With n load components it is (n − 1)-dimensional: a curve for VH, a surface for VHM.",
                    "Non-hardening material: first yield = failure, so the envelope is the yield surface.",
                    "Uniaxial capacities Q₀, V₀, H₀, M₀ (Def. 7.4) are where the envelope cuts the axes; normalising "
                    "makes every envelope cross at 1."],
                   next_up="Why compare procedures at all? A little history.")

    def box_play(self, kind, body, spoken):
        b = self.box(kind, body, width_chars=60, size=26).move_to(DOWN * 0.2)
        self.play(FadeIn(b), run_time=0.8)
        self.say(spoken)
        self.clear_stage()


def toy_envelope_scaled(ax, s, color):
    v = np.linspace(0, 1, 120)
    return VMobject(color=color, stroke_width=4).set_points_smoothly(
        [ax.c2p(s * x, s * float(env_H(x))) for x in v])


# =====================================================================================
class S03_WhyCompare(C7Base):
    SECTION = "7.1 Why compare the procedures?"

    def construct(self):
        self.hook("Everyone uses the same tool. Has anyone checked it works?",
                  ["Engineers have used failure envelopes for decades.",
                   "Yet, as the thesis points out, almost nobody had asked how good the computer procedures that "
                   "draw them actually are.",
                   "That's the gap this chapter fills."])
        self.section("Section 3", "Why compare the procedures?", "thesis Section 7.1 · guide p. 107")
        self.header("7.1 · The old way: bearing capacity formulas (guide p. 107)")
        self.tag("background")
        old = MathTex(r"V_{\text{allowed}}=V_{\text{vertical capacity}}\times\underbrace{i}_{\text{inclination}}"
                      r"\times\underbrace{e}_{\text{eccentricity}}\times\cdots", font_size=38, color=INK
                      ).shift(UP * 1.4)
        names = T("Terzaghi (1943) · Meyerhof (1951) · Vesić (1973)", size=24, color=MUTED).next_to(old, DOWN,
                                                                                                buff=0.6)
        self.play(Write(old), FadeIn(names), run_time=1.5)
        self.say("The classical approach is the bearing capacity formula of Terzaghi, Meyerhof and Vesić. You start "
                 "from the capacity under pure vertical load,")
        self.say("and then reduce it with empirical factors: one for the inclination of the load, one for its "
                 "eccentricity, and so on.")
        self.say("It works, but it treats horizontal load and moment as nuisances that shave a bit off the vertical "
                 "capacity. Offshore, horizontal load and moment are the main event, so you want something that "
                 "treats all the loads on an equal footing.")
        self.clear_stage()
        self.header("7.1 · The failure envelope approach (guide p. 107)")
        self.tag("thesis")
        hist = bullets(["**Roscoe & Schofield (1957)**: introduced the approach, using envelopes of **normalised "
                        "forces** for the interaction between a steel frame and its foundations.",
                        "Its advantages over bearing capacity formulas: widely discussed (Tan 1990; Nova & Montrasio "
                        "1991; Gottardi & Butterfield 1993; Bransby & Randolph 1998; Martin & Houlsby 2000; Houlsby "
                        "& Byrne 2001; Gourvenec 2007).",
                        "Used widely since: **surface footings, skirted and caisson foundations, spudcans, mudmats**."],
                       width_chars=66, size=24)
        for i, ln in enumerate(["The failure envelope approach goes back to Roscoe and Schofield in 1957, who used "
                                "envelopes of normalised forces to study how a steel frame interacts with its "
                                "foundations.",
                                "Over the past two decades there's been strong interest in it, and its advantages "
                                "over the classical formulas have been widely discussed. The thesis lists the "
                                "classic papers here.",
                                "It's now used for surface footings, skirted and caisson foundations, spudcans, which "
                                "are the conical feet of jack-up rigs, and mudmats, the flat plates that hold subsea "
                                "equipment."]):
            self.say(ln, FadeIn(hist[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("So if everyone uses envelopes, what was missing?",
                 ["**Surprisingly little attention** had been paid to **how well the numerical procedures perform**.",
                  "The **displacement probe** is the most widely used, but it was **unclear whether it is better** than "
                  "the others.",
                  "And there's a trend towards **bespoke design methods** (Byrne et al. 2015): envelopes made for one "
                  "particular project.",
                  "More bespoke envelopes means more computing, so **the performance of these procedures matters**."],
                 kind="BUT WHY?")
        self.header("7.1 · The study (guide p. 107)")
        self.tag("thesis")
        st = bullets(["**Undrained** failure envelopes of **shallow foundations**",
                      "in **linear elastic, perfectly plastic** soil with the **von Mises** criterion,",
                      "under **total stress** conditions.",
                      "FELA results computed by **Dr Helen Dunne**; feedback from **Prof. Chris Martin**."],
                     width_chars=60, size=26)
        for i, ln in enumerate(["The study computes undrained failure envelopes of shallow foundations,",
                                "in linear elastic, perfectly plastic soil that obeys the von Mises criterion,",
                                "under total stress conditions.",
                                "The finite element limit analysis results were computed by Dr Helen Dunne, and "
                                "Professor Chris Martin gave feedback on the chapter."]):
            self.say(ln, FadeIn(st[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("7.1 · Three terms to pin down (guide p. 107)")
        self.tag("background")
        t1 = self.box("background",
                      "**Undrained**: the clay is loaded too quickly for pore water to flow, so its volume doesn't "
                      "change and its strength is the **undrained shear strength sᵤ**. A **total stress** analysis "
                      "uses this strength without tracking pore pressures.", width_chars=64, size=24)
        self.play(FadeIn(t1), run_time=0.8)
        self.say("Undrained means the clay is loaded so quickly that the water in its pores has no time to flow. So "
                 "its volume can't change, and its strength is a single number, the undrained shear strength, s u.")
        self.say("A total stress analysis just uses that strength, without tracking the water pressures inside the "
                 "soil.")
        self.play(FadeOut(t1), run_time=0.5)
        vm = MathTex(r"\text{von Mises: yield when }\sqrt{J_2}=k,\qquad k=s_u", font_size=38, color=INK
                     ).shift(UP * 1.6)
        j2 = MathTex(r"J_2=\tfrac16\big[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2\big]",
                     font_size=34, color=MUTED).next_to(vm, DOWN, buff=0.4)
        tr = MathTex(r"\text{Tresca: yield when }\tfrac12(\sigma_{\max}-\sigma_{\min})=k", font_size=38,
                     color=INK).next_to(j2, DOWN, buff=0.6)
        self.say("The von Mises criterion says the material yields when a measure of shear stress that averages over "
                 "all directions, root J two, reaches k, the strength in pure shear. Here k is set equal to s u.",
                 Write(vm))
        self.say("J two is the second invariant of the deviatoric stress: it adds up the squared differences between "
                 "the principal stresses. So every direction gets a say.", FadeIn(j2))
        self.say("The related Tresca criterion only looks at the largest shear stress, half the difference between "
                 "the biggest and smallest principal stress.", Write(tr))
        self.say("And in plane strain, when both use the same k, the two criteria give the same answer. That's handy "
                 "later, because the exact strip footing solution we'll use is for Tresca soil.")
        self.clear_stage()
        self.check("Why does a total stress analysis of undrained clay need only one strength number?",
                   options=["Because clay has no friction",
                            "Because, with no volume change, the strength is fixed at sᵤ whatever the confining stress",
                            "Because the soil is weightless", "Because von Mises ignores shear"], correct=1,
                   explanation=["Undrained: water can't flow, volume can't change, so the shear strength is the "
                                "undrained shear strength sᵤ, and the analysis uses it directly (guide p. 107)."])
        self.recap(["Classical bearing capacity formulas reduce V capacity with empirical factors.",
                    "The failure envelope approach (Roscoe & Schofield 1957) treats all loads together.",
                    "Gap: little attention to how well the numerical procedures perform; bespoke design needs more "
                    "envelopes.",
                    "Study: undrained, linear elastic perfectly plastic von Mises soil (k = sᵤ), total stress."],
                   next_up="The two kinds of computer analysis: FEA and FELA.")


# =====================================================================================
class S04_FEAvsFELA(C7Base):
    SECTION = "7.3 Notation, and two families of procedure: FEA and FELA"

    def construct(self):
        self.hook("One program watches the whole film. The other jumps straight to the ending. Which do you trust?",
                  ["Two very different kinds of computer analysis are used in this chapter.",
                   "One follows the loading step by step. The other skips the history and finds the collapse load "
                   "directly, with a guaranteed bracket around it.",
                   "You need both in your head to understand the race."])
        self.section("Section 4", "Notation, FEA and FELA", "thesis Section 7.3 · Fig. 7.1 · guide pp. 107–108")
        self.header("7.3 · Planar loading: loads and displacements (thesis Fig. 7.1, guide p. 107)")
        self.tag("illustration")
        g = ground7(width=6.0, top=-0.6, depth=2.4, x0=-3.0)
        f = footing_mini(D=2.0, top_y=-0.6).shift(LEFT * 3.0)
        self.play(FadeIn(g), FadeIn(f), run_time=0.8)
        top = f.get_top()
        aV = Arrow(top + UP * 1.6, top, color=ACCENT, buff=0.05, stroke_width=6)
        aH = Arrow(top + LEFT * 1.6 + UP * 0.1, top + UP * 0.1, color=GOLD, buff=0.05, stroke_width=6)
        aM = curly_arrow(top + UP * 0.6 + RIGHT * 0.9, radius=0.35, color=GREEN)
        lV = MathTex(r"V,\ S_z", font_size=30, color=ACCENT).next_to(aV, UP, buff=0.1)
        lH = MathTex(r"H,\ S_y", font_size=30, color=GOLD).next_to(aH, LEFT, buff=0.1)
        lM = MathTex(r"M,\ \Theta_x", font_size=30, color=GREEN).next_to(aM, RIGHT, buff=0.1)
        self.say("This chapter looks at planar loading only. V, H and M are the vertical, horizontal and moment "
                 "loads,", GrowArrow(aV), GrowArrow(aH), Create(aM), FadeIn(lV), FadeIn(lH), FadeIn(lM))
        self.say("and S z, S y and theta x are the matching vertical, horizontal and rotational displacements. "
                 "Strictly, H is H y and M is M x, but the subscripts are dropped, because no other components appear "
                 "in this chapter.")
        cs = caisson_mini(D=1.6, L=1.6, top_y=-0.6).shift(RIGHT * 3.2)
        g2 = ground7(width=5.0, top=-0.6, depth=2.4, x0=3.2)
        self.say("Thesis Figure 7.1 gives the sign conventions for two foundations: a surface footing, and a suction "
                 "caisson.", FadeIn(g2), FadeIn(cs))
        self.clear_stage()
        self.header("7.3 · Two families of procedure (guide p. 108)")
        self.tag("thesis")
        fam = table([["Family", "Procedures", "You prescribe", "You read off", "Software"],
                     ["Displacement-controlled", "disp. probe, single swipe, sequential swipe", "the movement",
                      "the loads", "3D FEA, Abaqus 6.13"],
                     ["Load-controlled", "load probe", "the load direction", "how big the load gets",
                      "3D FELA, OxLim"]],
                    [3.2, 4.0, 2.4, 2.6, 2.4], size=19)
        self.play(FadeIn(fam), run_time=1.0)
        self.say("The four procedures fall into two families. Displacement controlled: the displacement probe, the "
                 "single swipe and the sequential swipe. You prescribe how the foundation moves, and record the "
                 "loads. They're run with three dimensional finite element analysis, F E A, in Abaqus version 6.13.")
        self.say("And load controlled: the load probe. You prescribe the direction of the load, and find how large "
                 "it can become. It's run with three dimensional finite element limit analysis, F E L A, in a program "
                 "called OxLim, by Makrodimopoulos and Martin, used before for bearing capacity in plane strain and, "
                 "more recently, in 3D.")
        self.clear_stage()
        self.header("7.3 · FEA: watch the whole film (guide p. 108)")
        self.tag("background")
        ax = load_axes(xr=(0, 1.0, 0.25), yr=(0, 1.2, 0.5), xl=6.0, yl=3.6, xlab=r"\text{displacement}",
                       ylab=r"\text{load}", numbers=False).shift(DOWN * 0.4 + LEFT * 2.2)
        self.play(FadeIn(ax), run_time=0.6)
        curve = ax[0].plot(lambda x: 1 - np.exp(-6 * x), x_range=[0, 1.0, 0.01], color=ACCENT, stroke_width=4)
        steps = VGroup(*[Dot(ax[0].c2p(x, 1 - np.exp(-6 * x)), color=GOLD, radius=0.05)
                         for x in np.linspace(0.05, 1.0, 16)])
        self.say("F E A follows the loading step by step. At each step it solves for equilibrium, using the soil's "
                 "elasto-plastic stress strain law.", LaggedStart(*[FadeIn(d) for d in steps], lag_ratio=0.15),
                 run_time=3.0)
        self.say("So you get the whole load displacement history.", Create(curve), run_time=2.0)
        cap = DashedLine(ax[0].c2p(0, 1), ax[0].c2p(1.0, 1), color=RED)
        capl = T("failure load: where the load stops rising", size=22, color=RED).next_to(cap, UP, buff=0.1)
        self.say("And the failure load is where the load stops rising, while the displacement keeps going.",
                 Create(cap), FadeIn(capl))
        fe = bullets(["needs **elastic** properties (E, ν)", "gives the **history**", "one answer, no bracket"],
                     width_chars=24, size=22).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        self.say("It needs elastic properties, it gives you the history, and it gives you one answer.", FadeIn(fe))
        self.clear_stage()
        self.header("7.3 · FELA: jump to the ending, with a bracket (guide p. 108)")
        self.tag("background")
        nl = NumberLine(x_range=[0.85, 1.15, 0.05], length=10, color=MUTED, include_numbers=False).shift(DOWN * 0.2)
        self.play(Create(nl), run_time=0.6)
        lb = Triangle(color=ACCENT, fill_opacity=1).scale(0.15).rotate(PI).next_to(nl.n2p(0.95), UP, buff=0.05)
        ub = Triangle(color=GOLD, fill_opacity=1).scale(0.15).rotate(PI).next_to(nl.n2p(1.06), UP, buff=0.05)
        tru = Dot(nl.n2p(1.0), color=GREEN, radius=0.1)
        lbl = T("lower bound", size=22, color=ACCENT).next_to(lb, UP, buff=0.15)
        ubl = T("upper bound", size=22, color=GOLD).next_to(ub, UP, buff=0.15)
        trl = T("true collapse load (unknown)", size=22, color=GREEN).next_to(tru, DOWN, buff=0.3)
        self.say("F E L A skips the history. It combines finite elements with the bound theorems of plasticity,",
                 FadeIn(tru), FadeIn(trl))
        self.say("and finds the collapse load directly, by optimisation: a lower bound, which can't be bigger than "
                 "the truth,", FadeIn(lb), FadeIn(lbl))
        self.say("and an upper bound, which can't be smaller.", FadeIn(ub), FadeIn(ubl))
        av = Dot(nl.n2p(1.005), color=WHITE, radius=0.07)
        avl = MathTex(r"\tfrac12(LB+UB)", font_size=28, color=INK).next_to(av, DOWN, buff=0.75)
        self.say("The truth is somewhere in the bracket. And the best single estimate is the average of the two.",
                 FadeIn(av), FadeIn(avl))
        fl = bullets(["**no** elastic properties, **no** load steps", "bracket guaranteed",
                      "so FELA is the **referee**"], width_chars=34, size=22).to_edge(DOWN, buff=0.5)
        self.say("It needs no elastic properties and no load steps. And because its bracket is guaranteed, FELA acts "
                 "as the referee for the other procedures.", FadeIn(fl))
        self.clear_stage()
        self.why("If FELA is a guaranteed referee, why not use FELA for everything?",
                 ["FELA gives **collapse loads only**: no history, no **elastic** response.",
                  "Chapter 9 needs the yield surfaces of springs in a model with **elastic and plastic** parts, and "
                  "the swipe procedures run in exactly that kind of model.",
                  "FELA also needs the **load direction** fixed in advance: it can't follow a foundation that is "
                  "pushed along a path.",
                  "So FELA is the **benchmark** here, and the real question is which **FEA** procedure to trust."],
                 kind="BUT WHY?")
        self.check("A FELA run gives LB = 5.45 and UB = 5.77. What is the best estimate, and what can you say for sure?",
                   options=["5.61; the true value lies between 5.45 and 5.77",
                            "5.77; FELA over-predicts", "5.45; the lower bound is exact",
                            "5.61; the true value is exactly 5.61"], correct=0,
                   explanation=["The best estimate is (LB + UB)/2 = 5.61, and the bound theorems guarantee the true "
                                "collapse load lies in the bracket. These are the surface footing's V₀ values in "
                                "Table 7.1."])
        self.recap(["Planar loading: V, H, M with displacements S_z, S_y, Θ_x (thesis Fig. 7.1).",
                    "Displacement-controlled (probe, single swipe, sequential swipe): 3D FEA in Abaqus.",
                    "Load-controlled (load probe): 3D FELA in OxLim.",
                    "FEA follows the history; FELA brackets the collapse load between LB and UB, so it's the referee."],
                   next_up="The first runner: the displacement probe.")
