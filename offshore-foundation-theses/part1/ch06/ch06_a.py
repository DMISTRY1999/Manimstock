"""Part I, Chapter 6 (scenes 0-5): why soil stiffness falls with strain, the small-strain range (Definition 6.1),
secant and tangent moduli, Hardin & Drnevich's Eq. 6.1, Darendeli's Eq. 6.2 and what kappa does, and a worked
degradation example.

Source: guide pp. 91-93 (thesis Section 6.1, Definition 6.1, Eqs 6.1-6.2). The micro-mechanical picture of why
soil softens, and the secant/tangent animation, are background added in this course."""
from ch06_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C6Base):
    SECTION = "Chapter 6: non-linear elastic soil"

    def construct(self):
        self.hook("Push a caisson twice as hard. Does it move twice as far?",
                  ["Welcome to Chapter 6!",
                   "Every model so far has given the same answer: yes. Double the load, double the movement. "
                   "That's what linear elastic means.",
                   "Real soil disagrees. Push harder and it gets softer, and it starts getting softer at "
                   "astonishingly small strains.",
                   "So this chapter asks: how should each spring soften? And the answer is so neat that I want you to "
                   "guess it before I tell you."])
        self.section("Chapter 6", "Small-strain, non-linear elastic soil: oxCaisson-NLE",
                     "thesis Sections 6.1–6.4 · Definitions 6.1–6.2 · Eqs 6.1–6.14 · Tables 6.1–6.3 · guide pp. 91–104")
        self.header("6 · Where we are (guide p. 91)")
        self.tag("thesis")
        recap = bullets(["**Chapters 3–4:** oxCaisson-LE, springs for a rigid caisson in **linear elastic** soil, "
                         "uniform and then varying with depth.",
                         "**Chapter 5:** the same springs, with a skirt that bends.",
                         "In all of them the soil has **one stiffness, whatever its strain**.",
                         "Real soil gets **softer as it strains**, and most of the softening happens at strains "
                         "**far below failure**."], width_chars=64, size=26)
        for i, ln in enumerate(["Quick recap. Chapters 3 and 4 built oxCaisson-LE: springs for a rigid caisson in "
                                "linear elastic soil, first uniform and then varying with depth.",
                                "Chapter 5 let the skirt bend, and kept the same springs.",
                                "But in every one of them, the soil has one stiffness, however much it is strained.",
                                "Real soil gets softer as it strains. And most of that softening happens at strains "
                                "far below those that cause failure."]):
            self.say(ln, FadeIn(recap[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("6 · So what's wrong with a linear model? (guide p. 91)")
        self.tag("thesis")
        prob = bullets(["A linear elastic model is reliable only at **low load levels**,",
                        "or when a single **“representative” shear modulus G** can be assumed.",
                        "Question of the chapter: **how should each spring of oxCaisson-LE soften with "
                        "displacement**, so the model stays realistic at higher loads?"], width_chars=64, size=26)
        for i, ln in enumerate(["So a linear model is reliable only at low loads,",
                                "or when you can get away with one representative shear modulus.",
                                "Hence the question of the chapter: how should each spring of oxCaisson-LE soften as "
                                "it displaces, so that the model stays realistic at higher loads?"]):
            self.say(ln, FadeIn(prob[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Have a guess. A spring is a whole slab of soil around the caisson. How might its softening be "
                 "related to the softening of one little soil sample in the lab?",
                 ["**The answer (guide p. 91):** surprisingly simple.",
                  "Each spring's secant stiffness, divided by its linear value, falls with displacement **exactly as "
                  "G/G₀ falls with strain** in a lab test,",
                  "once the displacement is turned into an **“equivalent strain”** by a scaling factor **β**.",
                  "So: keep the Chapter 3 formulas, replace G by the lab curve's G, and use **β × normalised "
                  "displacement** as the strain."],
                 kind="GUESS FIRST")
        self.header("6 · What that buys (guide p. 91)")
        self.tag("thesis")
        pay = bullets(["The new model, **oxCaisson-NLE**, reproduces 3D finite element analyses in **seconds instead "
                       "of hours**.",
                       "Its limits (**monotonic, single-direction loading, no failure**) lead to the plasticity "
                       "models of **Chapters 7 onwards**."], width_chars=64, size=26)
        for i, ln in enumerate(["The new model is called oxCaisson-NLE, N L E for non-linear elastic. It reproduces 3D "
                                "finite element analyses in seconds instead of hours.",
                                "And its limits, which we'll be honest about at the end, monotonic single-direction "
                                "loading and no failure, are exactly what the next chapters fix with plasticity."]):
            self.say(ln, FadeIn(pay[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.objectives(["Define the **small-strain range** and explain why it decides a foundation's working "
                         "response.",
                         "Tell **secant** from **tangent** modulus, and derive the hyperbola behind **Eq. 6.1**.",
                         "Read **Eq. 6.2** and explain what **γ_ref** and **κ** do.",
                         "Explain why **p-y curves** are rescaled stress–strain curves (**Eqs 6.3–6.5**).",
                         "Compute the invariants **q** and **ε_q** and convert lab strains (**Eqs 6.6–6.8**).",
                         "Build the **non-linear springs** from the linear ones with **β** (**Def. 6.2, Eqs 6.9–6.12**).",
                         "Evaluate **β** from **Eqs 6.13–6.14**, and judge the model's strengths and limits."],
                        intro="Here's what you'll be able to do by the end of this chapter.")
        self.header("6 · The plan of the chapter")
        self.tag(None)
        rows = table([["Step", "Question it answers", "Thesis", "Scenes"],
                      ["Soil softens", "where, how much, and how do we write it?", "Def. 6.1, Eqs 6.1–6.2", "1 – 5"],
                      ["Springs from soil", "do spring curves copy soil curves?", "Eqs 6.3–6.5", "6 – 7"],
                      ["The 3D soil law", "one number for shape-changing strain", "Eqs 6.6–6.8", "8 – 10"],
                      ["What 3DFE shows", "how do the springs soften?", "§6.3, Figs 6.2–6.6", "11 – 13"],
                      ["oxCaisson-NLE", "the non-linear springs and β", "Def. 6.2, Eqs 6.9–6.14", "14 – 17"],
                      ["Verdict", "how good, how fast, and where does it stop?", "§6.3.5, §6.4", "18 – 21"]],
                     [2.9, 5.2, 3.0, 1.3], size=20)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's our route. First, how soil softens with strain, and the two classic formulas that describe "
                 "it. Then the pile engineers' discovery that spring curves are just rescaled soil curves.")
        self.say("Then a 3D version of the soil law, using invariants. Then what the thesis's 3D analyses show, how "
                 "the non-linear springs are built, the formulas for beta, and finally the verdict: accuracy, speed "
                 "and limits.")
        self.say("And as in the last chapter, we've coded a little version of oxCaisson-NLE for this course, so we "
                 "can watch the springs soften for ourselves.")
        self.matters("Offshore wind turbines are designed for their everyday loads as much as for storms: the natural "
                     "frequency of the whole turbine depends on the foundation's stiffness at working loads. Get the "
                     "softening wrong and the frequency is wrong, which is a fatigue problem for the next 25 years.")
        self.recap(["Linear springs have one stiffness; real soil softens with strain, long before failure.",
                    "Chapter 6's answer: each spring softens like G/G₀ in a lab test, with displacement turned into an "
                    "equivalent strain by β.",
                    "The new model is oxCaisson-NLE: seconds instead of hours.",
                    "Its limits (monotonic, uniaxial, no failure) motivate Chapters 7 onwards."],
                   next_up="First: what exactly is small strain?")


# =====================================================================================
class S01_SmallStrain(C6Base):
    SECTION = "6.1 Small strain: where soil stiffness changes most"

    def construct(self):
        self.hook("One millionth. One thousandth. Why does the action happen between those two tiny numbers?",
                  ["When engineers say small strain, it sounds like a detail.",
                   "It isn't. It's the window where soil goes from very stiff to fairly soft.",
                   "So it's where a foundation's response under everyday loads is decided."])
        self.section("Section 1", "Small strain", "thesis Definition 6.1 (after Atkinson 2000) · guide p. 92")
        self.definition("Small strain (Definition 6.1)",
                        "The small-strain range for soil is ε_e ≤ ε ≤ 10⁻³, where ε_e ≈ 10⁻⁶ is the elastic strain "
                        "limit (Atkinson 2000). It is the range in which the stiffness of soil usually decreases the "
                        "most.",
                        formula=r"\varepsilon_e\le\varepsilon\le10^{-3},\qquad \varepsilon_e\approx10^{-6}",
                        spoken="Definition 6.1. The small-strain range for soil runs from the elastic strain limit, "
                               "epsilon e, about one millionth, up to ten to the minus three, one thousandth. It's "
                               "the range in which soil stiffness usually falls the most.",
                        note="thesis Definition 6.1 · guide p. 92")
        self.header("6.1 · Three ranges of strain (guide p. 92)")
        self.tag("thesis")
        bar, X = strain_ranges_bar(width=11.5, y=0.9)
        self.play(FadeIn(bar[0]), FadeIn(bar[1]), run_time=1.0)
        self.say("Here's strain on a logarithmic axis, from ten to the minus seven to ten to the minus one. Each tick "
                 "is ten times the one before.")
        self.play(FadeIn(bar[2][0]), run_time=0.6)
        self.say("Below the elastic strain limit, about one millionth, soil is truly linear elastic, and its shear "
                 "modulus has its largest value, G nought.")
        self.play(FadeIn(bar[2][1]), run_time=0.6)
        self.say("Between one millionth and one thousandth, that's 0.1 percent, is the small-strain range. Here the "
                 "stiffness falls steeply, often to a fraction of G nought.")
        self.play(FadeIn(bar[2][2]), run_time=0.6)
        self.say("Beyond about one thousandth, the soil is heading towards failure, and its stiffness is low.")
        work = VGroup(Line([X(-4), -0.5, 0], [X(-3), -0.5, 0], color=ACCENT, stroke_width=10),
                      T("typical working strains around\nwell-designed foundations: 10⁻⁴ to 10⁻³", size=22,
                        color=ACCENT).move_to([X(-3.5), -1.25, 0]))
        self.tag("background")
        self.play(FadeIn(work), run_time=0.8)
        self.say("And now the punchline, which is background from the guide, not from the thesis. Strains around "
                 "well-designed foundations under working loads are typically ten to the minus four to ten to the "
                 "minus three. Right inside the small-strain range.")
        self.clear_stage()
        self.why("So why can't we just pick one good value of G and stay linear?",
                 ["Over the strains actually present in the ground, G can vary by a **factor of two to five** "
                  "(guide p. 92, background).",
                  "Pick **G₀** and you **overestimate** the stiffness.",
                  "Pick a **large-strain modulus** and you **underestimate** it.",
                  "And the right choice **changes with the load**: no single value works across load levels."],
                 kind="BUT WHY?")
        self.header("6.1 · Background (added): why does soil soften at all?")
        self.tag("background")
        grains = grain_column(n_cols=6, n_rows=4, r=0.22, origin=LEFT * 3.2 + DOWN * 0.2)
        self.play(FadeIn(grains), run_time=0.8)
        pts = bullets(["Soil is **grains touching grains**. Stiffness comes from the **contacts**.",
                       "Tiny strains: contacts **deform elastically**, nothing slips. Stiff.",
                       "Larger strains: some contacts **slip and rearrange**. Each slipped contact stops "
                       "contributing stiffness.",
                       "More strain, more slipping contacts: the **secant stiffness keeps falling**."],
                      width_chars=44, size=24).move_to(RIGHT * 2.6 + DOWN * 0.1)
        for i, ln in enumerate(["Here's the physical picture, as background. Soil is grains touching grains, and its "
                                "stiffness comes from the contacts between them.",
                                "At tiny strains, the contacts just deform elastically. Nothing slips. The soil is "
                                "stiff.",
                                "As strain grows, some contacts start to slip and rearrange, and a slipped contact "
                                "stops contributing stiffness.",
                                "More strain means more slipping contacts, so the stiffness keeps falling. Gradually, "
                                "not all at once, because different contacts carry different loads."]):
            self.say(ln, FadeIn(pts[i], shift=RIGHT * 0.2))
        self.play(*[g.animate.shift(RIGHT * 0.05 * ((k % 3) - 1)) for k, g in enumerate(grains)], run_time=1.0)
        self.clear_stage()
        self.box_p = self.box("interpretation", "**In plain words (guide p. 92).** “Small strain” does not mean "
                              "“unimportant strain”. It is the window in which soil changes from very stiff to fairly "
                              "soft, and so it is where a foundation's response under working loads is decided.",
                              width_chars=62, size=26)
        self.play(FadeIn(self.box_p), run_time=0.8)
        self.say("So, in plain words: small strain does not mean unimportant strain. It's the window where soil "
                 "changes from very stiff to fairly soft. That's where a foundation's everyday behaviour is decided.")
        self.clear_stage()
        self.check("A foundation strains the soil around it by about 5 × 10⁻⁴. Which range is that in?",
                   options=["linear elastic", "small strain", "towards failure", "it depends on the soil"], correct=1,
                   explanation=["10⁻⁶ ≤ 5 × 10⁻⁴ ≤ 10⁻³: inside the small-strain range of Definition 6.1.",
                                "So the soil's stiffness there is already well below G₀."])
        self.recap(["Small strain (Def. 6.1): ε_e ≈ 10⁻⁶ ≤ ε ≤ 10⁻³, where soil stiffness falls most.",
                    "Below 10⁻⁶: linear, G = G₀. Above 10⁻³: towards failure, low stiffness.",
                    "Working strains are typically 10⁻⁴ to 10⁻³, inside the small-strain range.",
                    "One linear G can be wrong by a factor of 2 to 5 (background)."],
                   next_up="To describe the softening we need two kinds of modulus. Which one does the thesis use?")


# =====================================================================================
class S02_SecantTangent(C6Base):
    SECTION = "6.1 Secant and tangent moduli"

    def construct(self):
        self.hook("One curve. Two different slopes. Which one is 'the' stiffness?",
                  ["Once a stress–strain curve bends, the word stiffness becomes ambiguous.",
                   "Engineers use two different slopes, and mixing them up is a classic exam mistake.",
                   "Let's make sure that never happens to you."])
        self.section("Section 2", "Secant and tangent moduli", "guide p. 92 · animation added in this course")
        self.header("6.1 · Two slopes on one curve (guide p. 92)")
        self.tag("background")
        A = lin_axes((0, 5, 1), (0, 0.9, 0.2), x_length=7.0, y_length=4.2, xlab=r"\gamma/\gamma_{\text{ref}}",
                     ylab=r"\tau/(G_0\gamma_{\text{ref}})").shift(LEFT * 2.0 + DOWN * 0.3)
        ax = A[0]
        curve = ax.plot(lambda x: float(tau_over_G0ref(x, 1.0)), x_range=[0, 5, 0.02], color=INK, stroke_width=4)
        self.play(Create(A), Create(curve), run_time=1.5)
        self.say("Here's a typical soil stress–strain curve in shear: shear stress tau against shear strain gamma, "
                 "both made dimensionless. It starts steep and bends over.")
        xt = ValueTracker(0.6)
        sec = always_redraw(lambda: Line(ax.c2p(0, 0), ax.c2p(xt.get_value(), float(tau_over_G0ref(xt.get_value()))),
                                         color=GOLD, stroke_width=4))
        def tan_line():
            x = xt.get_value()
            y = float(tau_over_G0ref(x))
            m = float(tangent_ratio(x))
            dx = 1.2
            return Line(ax.c2p(max(x - dx, 0), y - m * min(dx, x)), ax.c2p(x + dx, y + m * dx), color=GREEN,
                        stroke_width=4)
        tan = always_redraw(tan_line)
        dot = always_redraw(lambda: Dot(ax.c2p(xt.get_value(), float(tau_over_G0ref(xt.get_value()))), color=RED))
        lab = always_redraw(lambda: VGroup(
            T(f"secant  G/G₀ = {float(deg(xt.get_value())):.2f}", size=24, color=GOLD),
            T(f"tangent  (dτ/dγ)/G₀ = {float(tangent_ratio(xt.get_value())):.2f}", size=24, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.2, 1.2, 0]))
        self.play(Create(sec), FadeIn(dot), FadeIn(lab), run_time=1.0)
        self.say("The secant modulus is the slope of the straight line from the origin to the current point. In "
                 "shear, G equals tau over gamma. It's the single stiffness that, applied to the whole strain, gives "
                 "the current stress.")
        self.play(Create(tan), run_time=0.8)
        self.say("The tangent modulus is the slope of the curve itself, d tau by d gamma: how much extra stress you "
                 "get for a little extra strain, right here.")
        self.play(xt.animate.set_value(0.02), run_time=2.0)
        self.say("Slide back to tiny strain. Both slopes become the same: G nought, the small-strain modulus.")
        self.play(xt.animate.set_value(3.5), run_time=3.0)
        self.say("Slide out. Both fall, but the tangent falls faster. After the very start, the tangent is always the "
                 "smaller of the two.")
        self.why("Why is the tangent always below the secant on a curve that bends over?",
                 ["The secant is the **average slope** from zero to here.",
                  "On a curve that keeps getting flatter, the **slope right here** is the flattest so far.",
                  "So the local slope (tangent) is **below the average slope** (secant)."],
                 kind="BUT WHY?")
        self.play(xt.animate.set_value(1.0), run_time=1.5)
        self.clear_stage()
        self.box_s = self.box("thesis", "**Which one does the thesis use?** The **secant** shear modulus G. Non-linear "
                              "soil is most commonly described by how the secant G varies with strain (Hardin & "
                              "Drnevich 1972; Fahey & Carter 1993; Vardanega & Bolton 2013; Oztoprak & Bolton 2013). "
                              "The springs will be secant stiffnesses too: reaction divided by displacement.",
                              width_chars=62, size=25)
        self.play(FadeIn(self.box_s), run_time=0.8)
        self.say("Which one does the thesis use? The secant modulus. That's the standard way the laboratory "
                 "literature describes soil non-linearity. And later, every spring will be a secant stiffness too: "
                 "reaction divided by displacement.")
        self.clear_stage()
        self.check("On a softening curve at some strain, the secant G/G₀ is 0.5. The tangent modulus there is...",
                   options=["above 0.5", "exactly 0.5", "below 0.5", "zero"], correct=2,
                   explanation=["On a curve that bends over, the tangent is the smaller slope.",
                                "For the hyperbola of the next section it is exactly 0.25 G₀ there."])
        self.recap(["Secant modulus: slope from the origin to the current point, G = τ/γ.",
                    "Tangent modulus: slope of the curve itself, dτ/dγ.",
                    "Both equal G₀ at tiny strain; afterwards the tangent is smaller.",
                    "The thesis's degradation curves, and its springs, use secant stiffness."],
                   next_up="The first formula for how the secant G falls: Hardin and Drnevich, 1972.")


# =====================================================================================
class S03_HardinDrnevich(C6Base):
    SECTION = "6.1 Eq. 6.1: Hardin & Drnevich"

    def construct(self):
        self.hook("One parameter, half a century old, still in every geotechnical textbook. What's its secret?",
                  ["In 1972 Hardin and Drnevich wrote down a formula for how soil stiffness falls with strain.",
                   "It has exactly one soil parameter.",
                   "And hiding inside it is a beautiful little curve: a hyperbola."])
        self.section("Section 3", "Hardin & Drnevich: Eq. 6.1", "thesis Eq. 6.1 · guide p. 92 · hyperbola worked in "
                     "the guide")
        self.board("Eq. 6.1 (Hardin & Drnevich 1972)",
                   [(r"\frac{G}{G_0}=\frac{1}{1+\gamma/\gamma_{\text{ref}}}",
                     "Equation 6.1 answers: by how much has the shear modulus fallen at a given shear strain? G over G "
                     "nought equals one over one plus gamma over gamma ref."),
                    (r"G:\ \text{secant shear modulus at }\gamma\ \text{(kPa)},\qquad G_0=G_{\max}\ \text{(kPa)}",
                     "G is the secant shear modulus at strain gamma. G nought, also called G max, is the initial, "
                     "small-strain shear modulus."),
                    (r"\gamma:\ \text{engineering shear strain},\qquad \gamma_{\text{ref}}:\ \text{reference shear "
                     r"strain}",
                     "Gamma is the engineering shear strain, for example the change of a right angle in a simple shear "
                     "test. Gamma ref is the reference shear strain, which governs the shape of the curve.")],
                   kind="thesis")
        self.board("Worked in the guide (p. 92): the hyperbola behind Eq. 6.1",
                   [(r"\tau=G\gamma=\frac{G_0\,\gamma}{1+\gamma/\gamma_{\text{ref}}}",
                     "Multiply both sides by gamma, and you get the stress–strain curve: tau equals G nought gamma "
                     "over one plus gamma over gamma ref."),
                    (r"\gamma\to0:\ \tau\approx G_0\gamma,\qquad \gamma\to\infty:\ \tau\to G_0\gamma_{\text{ref}}",
                     "At small strain, tau is G nought gamma: slope G nought. At large strain, tau tends to G nought "
                     "times gamma ref. A horizontal asymptote."),
                    (r"\gamma_{\text{ref}}=\frac{\tau_{\max}}{G_{\max}}",
                     "And that's exactly how Hardin and Drnevich originally defined the reference strain: the maximum "
                     "shear stress divided by G max."),
                    (r"\frac{d\tau}{d\gamma}=\frac{G_0}{(1+\gamma/\gamma_{\text{ref}})^2}\ \Rightarrow\ "
                     r"\Big.\frac{d\tau}{d\gamma}\Big|_{\gamma_{\text{ref}}}=\frac{G_0}{4}",
                     "Differentiate: the tangent modulus is G nought over one plus gamma over gamma ref, squared. At "
                     "gamma ref that's G nought over four,"),
                    (r"\Big.\frac{G}{G_0}\Big|_{\gamma_{\text{ref}}}=\frac12\ \Rightarrow\ \text{tangent}=\tfrac12\,"
                     r"\text{secant}",
                     "while the secant is G nought over two. So at the reference strain, the tangent is exactly half "
                     "the secant.")],
                   kind="derivation")
        self.header("6.1 · The hyperbola, drawn (worked here)")
        self.tag("derivation")
        A = lin_axes((0, 10, 2), (0, 1.1, 0.25), x_length=8.0, y_length=4.0, xlab=r"\gamma/\gamma_{\text{ref}}",
                     ylab=r"\tau/(G_0\gamma_{\text{ref}})").shift(DOWN * 0.3)
        ax = A[0]
        c = ax.plot(lambda x: float(tau_over_G0ref(x, 1.0)), x_range=[0, 10, 0.02], color=ACCENT, stroke_width=5)
        asym = DashedLine(ax.c2p(0, 1), ax.c2p(10, 1), color=GOLD)
        init = DashedLine(ax.c2p(0, 0), ax.c2p(1.05, 1.05), color=GREEN)
        labs = VGroup(T("asymptote τ = G₀γ_ref", size=22, color=GOLD).next_to(ax.c2p(7, 1), UP, buff=0.1),
                      T("initial slope G₀", size=22, color=GREEN).next_to(ax.c2p(1.0, 1.0), LEFT, buff=0.15),
                      Dot(ax.c2p(1, 0.5), color=RED),
                      T("γ = γ_ref: τ is half the asymptote", size=22, color=RED).next_to(ax.c2p(1, 0.5), RIGHT,
                                                                                          buff=0.2))
        self.play(Create(A), run_time=1.0)
        self.play(Create(c), run_time=1.5)
        self.play(Create(init), Create(asym), FadeIn(labs[:2]), run_time=1.2)
        self.say("Here it is. It starts with slope G nought, the green line, and bends over towards the gold "
                 "asymptote, G nought times gamma ref. It never quite gets there.")
        self.play(FadeIn(labs[2:]), run_time=0.8)
        self.say("And at gamma equals gamma ref, the stress is exactly half the asymptote, which is the same as "
                 "saying the secant modulus has halved.")
        self.clear_stage()
        self.why("So what does γ_ref actually mean, physically?",
                 ["It is **the strain at which the stiffness has halved**: G/G₀ = 1/(1 + 1) = 0.5.",
                  "In the original definition, it is also **τ_max/G_max**: how far you'd strain if the soil stayed "
                  "at G₀ all the way to its maximum stress.",
                  "Small γ_ref ⇒ the soil softens **early**. Large γ_ref ⇒ it stays stiff **longer**."],
                 kind="BUT WHAT IS IT?")
        self.check("With Eq. 6.1 and γ_ref = 0.001, what is G/G₀ at γ = 0.003?",
                   options=["0.75", "0.33", "0.25", "0.10"], correct=2,
                   explanation=["G/G₀ = 1/(1 + 0.003/0.001) = 1/(1 + 3) = 0.25.",
                                "Three times the reference strain: a quarter of the stiffness left."])
        self.recap(["Eq. 6.1: G/G₀ = 1/(1 + γ/γ_ref), one soil parameter.",
                    "It is a hyperbola: τ = G₀γ/(1 + γ/γ_ref), slope G₀ at the start, asymptote G₀γ_ref.",
                    "At γ_ref: secant G₀/2, tangent G₀/4.",
                    "γ_ref is the strain at half stiffness (originally τ_max/G_max)."],
                   next_up="One parameter isn't always enough. Darendeli adds a second.")


# =====================================================================================
class S04_Darendeli(C6Base):
    SECTION = "6.1 Eq. 6.2: Darendeli's curvature parameter κ"

    def construct(self):
        self.hook("Every curve passes through the same point. So what makes clay different from sand?",
                  ["Hardin and Drnevich's curve has a fixed shape. Only gamma ref can slide it left or right.",
                   "Real lab data aren't that obliging.",
                   "In 2001 Darendeli added one more knob, kappa. Let's play with it."])
        self.section("Section 4", "Darendeli: Eq. 6.2 and κ", "thesis Eq. 6.2 · guide pp. 92–93 · κ derivation "
                     "worked in the guide")
        self.board("Eq. 6.2 (Darendeli 2001)",
                   [(r"\frac{G}{G_0}=\frac{1}{1+\left(\gamma/\gamma_{\text{ref}}\right)^{\kappa}}",
                     "Equation 6.2: G over G nought equals one over one plus gamma over gamma ref, to the power "
                     "kappa."),
                    (r"\kappa:\ \text{non-linearity (curvature) parameter},\qquad \kappa=1\ \Rightarrow\ "
                     r"\text{Eq. 6.1}",
                     "Kappa is the non-linearity, or curvature, parameter. Dimensionless. Set kappa to one and you're "
                     "back to Hardin and Drnevich."),
                    (r"\gamma=\gamma_{\text{ref}}:\ \ \frac{G}{G_0}=\frac{1}{1+1^{\kappa}}=0.5\quad\text{for every }"
                     r"\kappa",
                     "And notice: at gamma equals gamma ref, one to any power is one, so G over G nought is a half, "
                     "whatever kappa is.")],
                   kind="thesis")
        self.header("6.1 · Turn the κ knob (computed here)")
        self.tag("illustration")
        A = log_axes((-3, 3), (0, 1.0, 0.25), x_length=8.5, y_length=3.8, xlab=r"\gamma/\gamma_{\text{ref}}",
                     ylab=r"G/G_0").shift(DOWN * 0.2 + LEFT * 0.6)
        ax = A[0]
        kt = ValueTracker(1.0)
        cur = always_redraw(lambda: ax.plot(lambda e: float(deg(10 ** e, kt.get_value())), x_range=[-3, 3, 0.02],
                                            color=GOLD, stroke_width=5))
        ref1 = ax.plot(lambda e: float(deg(10 ** e, 1.0)), x_range=[-3, 3, 0.02], color=MUTED, stroke_width=2)
        half = VGroup(Dot(ax.c2p(0, 0.5), color=RED),
                      T("every curve: 0.5 at γ_ref", size=20, color=RED).next_to(ax.c2p(0, 0.5), UR, buff=0.1))
        klab = always_redraw(lambda: T(f"κ = {kt.get_value():.2f}", size=30, color=GOLD).move_to([5.3, 1.3, 0]))
        self.play(Create(A), run_time=1.0)
        self.play(Create(ref1), Create(cur), FadeIn(klab), FadeIn(half), run_time=1.5)
        self.say("Strain on a log axis, as lab people always plot it. The grey curve is kappa equals one: Hardin and "
                 "Drnevich.")
        self.play(kt.animate.set_value(0.4), run_time=3.0)
        self.say("Turn kappa down to 0.4. The S-curve gets gentle: the stiffness starts falling at smaller strains, "
                 "but falls more slowly afterwards.")
        self.play(kt.animate.set_value(1.6), run_time=3.0)
        self.say("Turn it up. Now the drop is concentrated around gamma ref: stiff, stiff, then a steep fall. And "
                 "every single curve passes through the red dot, one half at gamma ref.")
        self.play(kt.animate.set_value(0.7), run_time=1.5)
        self.clear_stage()
        self.header("6.1 · G/G₀ from Eq. 6.2 for the three κ used later (guide p. 93, computed here)")
        self.tag("illustration")
        xs = [0.01, 0.1, 1, 10, 100]
        rows = [["γ/γ_ref", "κ = 0.4", "κ = 0.7", "κ = 1"]] + [
            [f"{x:g}"] + [f"{float(deg(x, k)):.3f}" for k in (0.4, 0.7, 1.0)] for x in xs]
        tb = table(rows, [2.2, 2.0, 2.0, 2.0], size=24).move_to(UP * 0.4)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's the guide's table, recomputed with our code. At one hundredth of the reference strain, the "
                 "kappa of 0.4 soil has already lost fourteen percent of its stiffness. The kappa of one soil has "
                 "lost one percent.")
        self.say("But at a hundred times the reference strain, it's the other way round: kappa 0.4 keeps nearly "
                 "fourteen percent, kappa one keeps just one percent.")
        self.clear_stage()
        self.board("Worked in the guide (p. 93): what κ does to the slope",
                   [(r"x=\gamma/\gamma_{\text{ref}},\qquad \frac{G}{G_0}=\frac{1}{1+x^{\kappa}}",
                     "Let x be gamma over gamma ref."),
                    (r"\frac{d(G/G_0)}{d(\ln x)}=-\frac{\kappa\,x^{\kappa}}{(1+x^{\kappa})^2}",
                     "The slope on a log strain axis is minus kappa x to the kappa, over one plus x to the kappa, "
                     "squared."),
                    (r"x=1:\quad \frac{d(G/G_0)}{d(\ln x)}=-\frac{\kappa}{4}",
                     "At the reference strain that's minus kappa over four. So kappa literally sets the steepness "
                     "there."),
                    (r"\tau=\frac{G_0\gamma}{1+x^{\kappa}}\ \sim\ x^{1-\kappa}\quad(x\to\infty)",
                     "And the stress: for large x it grows like x to the one minus kappa. If kappa is below one, it "
                     "never levels off! Remember this: it matters for the model's limits at the end of the "
                     "chapter.")],
                   kind="derivation")
        self.why("So in one sentence each: what do γ_ref and κ do?",
                 ["**γ_ref says where** the drop happens (the strain at half stiffness).",
                  "**κ says how wide** it is: small κ, a gentle drop spread over many decades; large κ, a sharp "
                  "drop near γ_ref.",
                  "On a log-strain plot, changing γ_ref **slides** the curve; changing κ **reshapes** it."],
                 kind="IN ONE LINE?")
        self.header("6.1 · What the laboratory databases say (guide p. 93)")
        self.tag("thesis")
        db = bullets(["**Darendeli (2001):** κ = 0.8–0.9 for sand, 0.9–1.0 for clay and silt; γ_ref depends on "
                      "plasticity index (PI), overconsolidation ratio (OCR) and mean confining stress.",
                      "**Vardanega & Bolton (2013):** clays and silts: κ = 0.5–0.88 for clay (excluding London Clay "
                      "outliers), 0.73–0.94 for silt; γ_ref depends **only on PI**.",
                      "**Vardanega & Bolton (2014):** OCR has an **insignificant** influence on γ_ref, unlike "
                      "Darendeli.",
                      "**Oztoprak & Bolton (2013):** a similar equation for a large database of **sand** tests."],
                     width_chars=72, size=23)
        for i, ln in enumerate(["What do the lab databases say? Darendeli found best-fit kappa of 0.8 to 0.9 for "
                                "sand, and 0.9 to 1 for clay and silt. His gamma ref depends on the plasticity index, "
                                "the overconsolidation ratio, and the mean confining stress.",
                                "Vardanega and Bolton, with a big database of clays and silts, found kappa of 0.5 to "
                                "0.88 for clay, leaving out some London Clay outliers, and 0.73 to 0.94 for silt. "
                                "Their gamma ref depends only on the plasticity index.",
                                "And in 2014 they found the overconsolidation ratio has an insignificant influence on "
                                "gamma ref, in contrast with Darendeli.",
                                "Oztoprak and Bolton used a similar equation for a large database of sand tests."]):
            self.say(ln, FadeIn(db[i], shift=RIGHT * 0.2))
        defs = para("PI: the range of water content over which a clay is plastic. OCR: the largest past vertical "
                    "effective stress divided by the current one.", width_chars=78, size=21, color=MUTED
                    ).to_edge(DOWN, buff=1.3)
        self.play(FadeIn(defs), run_time=0.6)
        self.say("Two definitions, just in case: PI is the range of water content over which a clay behaves "
                 "plastically, and OCR is the largest vertical effective stress the soil has ever felt, divided by "
                 "the current one.")
        self.clear_stage()
        self.check("Two soils share γ_ref. Soil A has κ = 0.5, soil B has κ = 1. At γ = 0.1 γ_ref, which is stiffer "
                   "(higher G/G₀)?",
                   options=["A", "B", "they are equal", "it depends on G₀"], correct=1,
                   explanation=["A: 1/(1 + 0.1^0.5) = 1/1.316 = 0.76. B: 1/(1 + 0.1) = 0.91.",
                                "Below γ_ref, a smaller κ softens earlier."])
        self.recap(["Eq. 6.2: G/G₀ = 1/(1 + (γ/γ_ref)^κ); κ = 1 gives Eq. 6.1.",
                    "All curves pass through G/G₀ = 0.5 at γ_ref; slope −κ/4 there (per unit ln γ).",
                    "γ_ref: where the drop happens. κ: how wide it is.",
                    "Lab data: κ ≈ 0.5–1 for clay, 0.8–0.9 for sand; for κ below 1 the stress never levels off."],
                   next_up="Let's put numbers in: a clay whose stiffness halves within one decade of strain.")


# =====================================================================================
class S05_WorkedDegradation(C6Base):
    SECTION = "6.1 Worked example: degradation of a clay"

    def construct(self):
        self.hook("60 MPa at rest. What's left at one tenth of a percent strain?",
                  ["Formulas are nice. Numbers are better.",
                   "Let's take a real-looking clay and see how much stiffness it loses across the small-strain "
                   "range."])
        self.section("Section 5", "Worked example: a clay softening", "illustration, not from the thesis · guide "
                     "p. 93")
        self.board("Worked example (guide p. 93, illustration)",
                   [(r"G_0=60\ \text{MPa},\quad \gamma_{\text{ref}}=0.0005,\quad \kappa=0.7",
                     "A clay with G nought of sixty megapascals, gamma ref of 0.0005, and kappa of 0.7."),
                    (r"\gamma=10^{-4}:\ \ x=0.2,\ \ x^{0.7}=" + f"{0.2 ** 0.7:.3f}" +
                     r",\ \ \frac{G}{G_0}=\frac{1}{1.324}=" + f"{float(deg(0.2, 0.7)):.3f}",
                     "At a strain of ten to the minus four, x is 0.2. 0.2 to the 0.7 is 0.324, so G over G nought is "
                     "one over 1.324, about 0.755."),
                    (r"G\approx0.755\times60\approx" + f"{60 * float(deg(0.2, 0.7)):.0f}" + r"\ \text{MPa}",
                     "So G is about forty-five megapascals."),
                    (r"\gamma=10^{-3}:\ \ x=2,\ \ x^{0.7}=" + f"{2 ** 0.7:.3f}" + r",\ \ \frac{G}{G_0}=" +
                     f"{float(deg(2, 0.7)):.3f}" + r",\ \ G\approx" + f"{60 * float(deg(2, 0.7)):.0f}" +
                     r"\ \text{MPa}",
                     "At ten to the minus three, x is two, two to the 0.7 is 1.625, G over G nought is 0.381, and G is "
                     "about twenty-three megapascals.")],
                   kind="worked")
        self.header("6.1 · Within one decade of strain, the modulus halves")
        self.tag("illustration")
        A = log_axes((-6, -2), (0, 65, 20), x_length=8.0, y_length=3.8, xlab=r"\gamma", ylab=r"G\ \text{(MPa)}"
                     ).shift(DOWN * 0.3)
        ax = A[0]
        c = ax.plot(lambda e: 60 * float(deg(10 ** e / 0.0005, 0.7)), x_range=[-6, -2, 0.02], color=ACCENT,
                    stroke_width=5)
        pts = VGroup(Dot(ax.c2p(-4, 60 * float(deg(0.2, 0.7))), color=GOLD),
                     T("45 MPa", size=24, color=GOLD).next_to(ax.c2p(-4, 60 * float(deg(0.2, 0.7))), UR, buff=0.1),
                     Dot(ax.c2p(-3, 60 * float(deg(2, 0.7))), color=RED),
                     T("23 MPa", size=24, color=RED).next_to(ax.c2p(-3, 60 * float(deg(2, 0.7))), UR, buff=0.1))
        band = Rectangle(width=ax.c2p(-3, 0)[0] - ax.c2p(-4, 0)[0], height=3.8, fill_color=GOLD, fill_opacity=0.12,
                         stroke_width=0).move_to([(ax.c2p(-3, 0)[0] + ax.c2p(-4, 0)[0]) / 2, ax.c2p(0, 32.5)[1], 0])
        self.play(Create(A), Create(c), run_time=1.5)
        self.play(FadeIn(band), FadeIn(pts), run_time=1.0)
        self.say("Here's the whole curve for this clay. The shaded band is one decade of strain, ten to the minus "
                 "four to ten to the minus three. Both ends are well inside the small-strain range. And across that "
                 "one decade, the modulus halves, from forty-five to twenty-three megapascals.")
        self.clear_stage()
        self.why("And why does that matter for a caisson?",
                 ["Under working loads, the soil around a caisson sees strains **of this order** (Section 1).",
                  "Different points around the caisson are at **different strains**, so they have **different G**.",
                  "Non-linearity is therefore **built into soil–structure interaction**. For piles it is built into "
                  "the design springs (next section)."],
                 kind="SO WHAT?")
        self.check("Same clay (G₀ = 60 MPa, γ_ref = 0.0005, κ = 0.7). What is G at γ = γ_ref?",
                   options=["60 MPa", "45 MPa", "30 MPa", "23 MPa"], correct=2,
                   explanation=["At γ = γ_ref, G/G₀ = 0.5 for any κ, so G = 30 MPa."])
        self.recap(["G₀ = 60 MPa, γ_ref = 0.0005, κ = 0.7: G ≈ 45 MPa at 10⁻⁴ and ≈ 23 MPa at 10⁻³.",
                    "Within one decade of strain, inside the small-strain range, G halves.",
                    "So the soil around a foundation has many different moduli at once."],
                   next_up="Pile engineers met this decades ago. Their trick: the spring curve is a rescaled soil "
                           "curve.")
