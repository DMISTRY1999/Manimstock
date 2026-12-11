"""Part I, Chapter 9 (scenes 0-5): what the chapter is for, undrained clay as Tresca or von Mises soil, and the
four published footing envelopes (Eqs 9.1-9.4) with what they still lacked.

Source: guide pp. 143-148 (thesis Sections 9.1.1). The Tresca/von Mises picture, the load-reversal symmetry
argument and every worked number are the guide's own additions (marked "background" or "worked here"); the
section drawings of Eqs 9.1, 9.2 and 9.4 are our calculation from the printed formulas."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C9Base):
    SECTION = "Chapter 9: clay yield surfaces and oxCaisson-LEPP"

    def construct(self):
        self.hook("A caisson in soft clay gets shoved, rocked, twisted and pressed, all at once. Which spring "
                  "gives up first: the skirt, or the base?",
                  ["Welcome to Chapter 9, the big one!",
                   "We've built three tools so far. Chapter 2 gave us springs along the skirt and under the base. "
                   "Chapter 7 gave us a way to compute failure envelopes. Chapter 8 gave us a recipe for formulas "
                   "that are guaranteed convex.",
                   "Today we bolt all three together, for clay. And the answer to that question will surprise "
                   "anyone who has ever designed a pile."])
        self.section("Chapter 9", "Clay: yield surfaces and oxCaisson-LEPP",
                     "thesis Sections 9.1–9.2 · Definitions 9.1–9.5 · Theorem 9.6 · Eqs 9.1–9.30 · "
                     "Tables 9.1–9.5 · guide pp. 143–179")
        self.header("9 · Three tools, one model (guide p. 143)")
        self.tag("thesis")
        road = table([["From", "Tool", "Used here for"],
                      ["Ch 2 (§2.5)", "elasto-plastic Winkler springs", "skirt slices and the base"],
                      ["Ch 7", "sequential swipe test (3DFE)", "tracing envelopes and yield surfaces"],
                      ["Ch 8", "SOS-convex recipe", "formulas f_skirt and f_base"],
                      ["Ch 9", "all three, uniform undrained clay", "oxCaisson-LEPP"]],
                     [2.4, 5.0, 4.8], size=22)
        self.play(FadeIn(road), run_time=1.0)
        self.say("Here's the map. Chapter 2, Section 2.5, built an elasto plastic Winkler model: every slice of the "
                 "skirt, and the base, is a spring that stays elastic until its soil reaction reaches a yield "
                 "surface. Then the reaction slides along that surface while permanent displacement builds up.")
        self.say("Chapter 7 chose the sequential swipe test as the best way to trace failure envelopes with three "
                 "dimensional finite elements. Chapter 8 gave a five step recipe for envelope formulas that are "
                 "guaranteed convex and thermodynamically consistent.")
        self.say("Chapter 9 puts all three together for uniform undrained clay, with soil that cannot separate from "
                 "the foundation. One question: what are the yield surfaces of the skirt and base springs, and does "
                 "the resulting model, oxCaisson L E P P, reproduce finite element failure under full six degree of "
                 "freedom loading?")
        self.clear_stage()
        self.header("9 · Two halves (guide p. 143)")
        self.tag("thesis")
        halves = VGroup(
            self.box("thesis", "**Half 1: the surface footing.** A training ground for the method. Its envelope is "
                     "also the **base-spring yield surface** of a caisson with **L/D = 0**. New SOS-convex fits "
                     "(**Eqs 9.5–9.6, 9.12–9.13**) beat every published formula.", width_chars=34, size=24),
            self.box("thesis", "**Half 2: caissons, L/D = 0.25 to 2.** 3DFE gives the **local** yield surfaces of "
                     "skirt and base reactions; spring capacities (**Eqs 9.19–9.26**) and spring surfaces "
                     "(**Eqs 9.27–9.30**) complete **oxCaisson-LEPP**.", width_chars=34, size=24)
        ).arrange(RIGHT, buff=0.6, aligned_edge=UP).shift(DOWN * 0.2)
        self.say("The chapter has two halves. The first studies a rigid circular surface footing. It's the simpler "
                 "problem and a training ground, and its failure envelope doubles as the base spring yield surface "
                 "of a caisson with no skirt at all.", FadeIn(halves[0]))
        self.say("The second half studies caissons with skirt length over diameter from a quarter to two. Finite "
                 "elements give the local yield surfaces of the skirt and base reactions, and fitted capacities and "
                 "surfaces complete oxCaisson L E P P: the only member of the oxCaisson family that can check all "
                 "three limit states, fatigue, serviceability and ultimate.", FadeIn(halves[1]))
        self.clear_stage()
        self.why("Why bother with springs at all, when a single global failure envelope already tells you if the "
                 "caisson survives?",
                 ["A global envelope is fitted to **one soil profile and one geometry**.",
                  "Springs are **local**: each takes the strength **at its own depth**.",
                  "So one calibration covers **any undrained clay profile**, layered or not.",
                  "And springs give **displacements** too, so the same model checks **SLS and FLS**, not just ULS."],
                 kind="BUT WHY?")
        self.objectives(["Explain **Tresca soil** and **von Mises soil**, and why capacities are the same in both "
                         "directions.",
                         "Read the four published footing formulas (**Eqs 9.1–9.4**) and say what each gets wrong.",
                         "Define the direction angle **α_HM′** (**Def. 9.2**) and show it becomes "
                         "**H̃_y M̃_x − H̃_x M̃_y** (**Eqs 9.7–9.11**).",
                         "Use the new footing envelopes **f₄** and **f₆** (**Eqs 9.5–9.6, 9.12–9.13**).",
                         "Derive and interpret the **spring capacities** (**Eqs 9.19–9.26**).",
                         "Explain **associated flow** at the spring level and the **base-first** load sharing.",
                         "Build any-**L/D** spring surfaces by **blending** (**Eqs 9.27–9.29**) and prove them convex "
                         "(**Theorem 9.6**).",
                         "Evaluate **Eq. 9.30** in components, and judge **oxCaisson-LEPP** against 3DFE."],
                        intro="By the end of this chapter, here's what you'll be able to do.")
        self.header("9 · The plan of the chapter")
        self.tag(None)
        rows = table([["Part", "Question", "Thesis", "Scenes"],
                      ["Soil and old formulas", "what is clay here, what exists?", "Eqs 9.1–9.4", "1 – 5"],
                      ["Footing 3DFE", "how were envelopes traced?", "Defs 9.1–9.2, Table 9.1", "6 – 10"],
                      ["New footing formulas", "f₄, f₆, components", "Eqs 9.5–9.13, Table 9.2", "11 – 14"],
                      ["Caisson 3DFE", "old formulas, validation", "Eqs 9.14–9.18, Table 9.3", "15 – 17"],
                      ["Springs", "capacities, flow, load share", "Defs 9.3–9.5, Eqs 9.19–9.26", "18 – 21"],
                      ["Spring surfaces", "formula, blend, proof", "Eqs 9.27–9.30, Thm 9.6", "22 – 25"],
                      ["oxCaisson-LEPP", "does it work?", "Figs 9.24–9.25", "26 – 28"]],
                     [3.4, 4.4, 3.8, 1.4], size=21)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("And here's the route, in seven legs. It's a long chapter, so grab a cup of tea. Every leg ends "
                 "with something you can use.")
        self.recap(["Ch 2 springs + Ch 7 swipe tests + Ch 8 recipe = **oxCaisson-LEPP** for clay",
                    "Half 1: footing (also the **L/D = 0 base spring**)",
                    "Half 2: caissons **L/D = 0.25 – 2**, local skirt and base surfaces"],
                   next_up="First: what exactly do we mean by clay?")


# =====================================================================================
class S01_TrescaVonMises(C9Base):
    SECTION = "9.1 Undrained clay as Tresca soil and von Mises soil"

    def construct(self):
        self.hook("Clay can be squeezed for days and barely change. Hit it with a storm, though, and it acts like "
                  "a block of incompressible jelly. Why?",
                  ["Before any formula, we need to agree what clay means in this chapter.",
                   "Two words will do most of the work: undrained, and cohesive.",
                   "And then a small fight between two famous yield criteria, Tresca and von Mises."])
        self.section("Section 1", "Undrained clay: Tresca soil and von Mises soil",
                     "thesis Section 9.1 · guide pp. 143–144")
        self.header("9.1 · Undrained and cohesive (background, guide p. 144)")
        self.tag("background")
        b = bullets(["clay has **very low permeability**",
                     "loaded **quickly** (a storm): pore water has **no time to flow out**",
                     "so the soil **cannot change volume**: it is **incompressible**",
                     "total stress analysis: strength is **one number**, the undrained shear strength **sᵤ**",
                     "sᵤ does **not** depend on the mean stress: a **cohesive** material (sand is **frictional**)"],
                    width_chars=60, size=27)
        for i, x in enumerate(b):
            self.say(["Some standard soil mechanics first, which the guide adds as background. Clay has a very low "
                      "permeability: water moves through it painfully slowly.",
                      "So when it's loaded quickly, for example by a storm, the water in the pores simply has no time "
                      "to flow out.",
                      "Water is practically incompressible, so the soil can't change volume. It behaves as an "
                      "incompressible material.",
                      "In a total stress analysis its shear strength is then a single number, the undrained shear "
                      "strength, s u.",
                      "And s u doesn't depend on how hard the soil is squeezed. A material like that is called "
                      "cohesive, in contrast to sand, whose strength grows with the stress pressing the grains "
                      "together."][i], FadeIn(x, shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("9.1 · Two ways to measure 'how much shear' (guide p. 144)")
        self.tag("background")
        tr = MathTex(r"\text{Tresca: }\ \frac{\sigma_1-\sigma_3}{2}=s_u", font_size=40, color=ACCENT)
        vm = MathTex(r"\text{von Mises: }\ \sqrt{J_2}=k,\qquad k=s_u", font_size=40, color=GOLD)
        VGroup(tr, vm).arrange(DOWN, buff=0.45, aligned_edge=LEFT).to_edge(LEFT, buff=0.8).shift(UP * 0.8)
        self.say("Earlier studies modelled undrained clay as an incompressible elasto plastic cohesive material with "
                 "one of two yield criteria. The thesis calls them Tresca soil and von Mises soil.")
        self.say("Tresca says: the soil yields when the largest shear stress, half of sigma one minus sigma three, "
                 "reaches s u. Sigma one and sigma three are the largest and smallest principal stresses.", Write(tr))
        self.say("Von Mises says: the soil yields when root J two reaches k. J two is the second invariant of the "
                 "deviatoric stress, a root mean square measure of all the shear in the stress state. As in Chapter "
                 "7, k is set equal to s u.", Write(vm))
        ax = Axes(x_range=[-1.3, 1.3, 1], y_range=[-1.3, 1.3, 1], x_length=4.2, y_length=4.2,
                  axis_config=dict(stroke_opacity=0)).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.6)
        hexa = Polygon(*[ax.c2p(x, y) for x, y in tresca_hexagon(1.0)], color=ACCENT, stroke_width=4)
        circ = Circle(radius=ax.c2p(vm_matched_shear_radius(), 0)[0] - ax.c2p(0, 0)[0], color=GOLD,
                      stroke_width=4).move_to(ax.c2p(0, 0))
        lab = T("π-plane (looking down the hydrostatic axis)", size=20, color=MUTED).next_to(ax, DOWN, buff=0.1)
        self.say("Look down the hydrostatic axis, the line where all three principal stresses are equal. In that "
                 "plane, Tresca is a hexagon.", Create(hexa), FadeIn(lab))
        self.say("Von Mises, matched to Tresca in pure shear, is the circle inscribed in it, touching the middle of "
                 "each side.", Create(circ))
        corner = Dot(ax.c2p(*tresca_hexagon(1.0)[0]), color=RED, radius=0.08)
        self.say("So von Mises soil is never stronger than Tresca soil. They agree in pure shear, which is the state "
                 "of incompressible soil deforming in plane strain. They differ most at the corners, which is "
                 "triaxial compression.", FadeIn(corner), Flash(corner, color=RED))
        self.clear_stage()
        self.board("How much weaker in triaxial compression? (background, guide p. 144)",
                   [(r"\text{triaxial: }\ \sigma_2=\sigma_3,\quad q=\sigma_1-\sigma_3",
                     "Take triaxial compression: sigma two equals sigma three, and call the deviator q, sigma one "
                     "minus sigma three."),
                    (r"\text{Tresca: }\ q=2s_u",
                     "Tresca yields when half of q reaches s u, so at q equals two s u."),
                    (r"J_2=\tfrac{1}{3}q^2\ \Rightarrow\ \text{von Mises: }\ q=\sqrt3\,k=\sqrt3\,s_u",
                     "For this stress state J two is a third of q squared, so von Mises yields at q equals root three "
                     "times k, root three s u."),
                    (r"\frac{2s_u}{\sqrt3\,s_u}=\frac{2}{\sqrt3}\approx %.2f" % TRIAXIAL_RATIO,
                     "The ratio is two over root three, about 1.15. Von Mises soil is fifteen per cent weaker there. "
                     "That's why the thesis's von Mises capacities differ slightly from published Tresca ones.")],
                   kind="background")
        self.header("9.1 · Two more idealisations (guide p. 144)")
        self.tag("thesis")
        ide = bullets(["**elastic–perfectly plastic**: no hardening, so the yield surface never changes size, and the "
                       "failure envelope **is** the yield surface in load space (**Def. 7.3**)",
                       "soil and foundation **tied**: the interface carries **tension**, so a footing can be "
                       "pulled, twisted or pushed sideways with **no vertical load** pressing it down"],
                      width_chars=60, size=27)
        for i, x in enumerate(ide):
            self.say(["Two more idealisations run through the chapter. First, the soil is elastic perfectly "
                      "plastic, with no hardening. So the yield surface never changes size, and the failure envelope "
                      "of a foundation is simply its yield surface in global load space, Definition 7.3.",
                      "Second, soil and foundation are tied together. The interface can carry tension, so a footing "
                      "can be pulled up, twisted or pushed sideways even with no vertical load pressing it down."][i],
                     FadeIn(x))
        self.why("Here's a neat one. Why is the tension capacity of the footing exactly equal to its compression "
                 "capacity?",
                 ["Soil **weightless**, starting **stress-free**, interface **tied**.",
                  "Both criteria give the **same strength** for a stress state and its **negative**.",
                  "Small strain: if (stresses, displacements) solve the problem for loads **P**, the **negated** ones "
                  "solve it for **−P**.",
                  "So capacities are **symmetric**: V₀ in tension = V₀ in compression, and so on.",
                  "Hence one capacity per load (**Ṽ = V/V₀, H̃, M̃, Q̃**), every envelope crosses each axis at **±1**, "
                  "and the new formulas have only **even powers of Ṽ and Q̃**."],
                 kind="BUT WHY?",
                 narration=["The guide works the reasoning. The soil is weightless and starts stress free, and the "
                            "interface is tied.",
                            "Both yield criteria give the same strength for a stress state and for its negative, "
                            "because they only care about the size of the shear.",
                            "So in a small strain analysis, if a set of stresses and displacements solves the problem "
                            "for some loads, the negated stresses and displacements solve it for the negated loads.",
                            "Capacities are therefore symmetric: tension capacity equals compression capacity, and so "
                            "on.",
                            "That's why every load can be normalised by one uniaxial capacity, written with a tilde, "
                            "why every envelope crosses each axis at plus or minus one, and why the new formulas "
                            "later contain only even powers of V and Q."])
        self.recap(["undrained clay: **incompressible**, strength **sᵤ**, **cohesive**",
                    "Tresca = hexagon, von Mises = inscribed circle; **2/√3 ≈ 1.15** apart in triaxial compression",
                    "elastic–perfectly plastic + tied interface ⇒ **symmetric capacities**, envelopes cross axes at "
                    "**±1**"],
                   next_up="What formulas did people already have for a footing on clay?")


# =====================================================================================
class S02_TaiebatCarter(C9Base):
    SECTION = "9.1.1 Eq. 9.1: Taiebat and Carter (2000)"

    def construct(self):
        self.hook("Same horizontal push, same footing. Why can it take 36 per cent more moment one way round than "
                  "the other?",
                  ["The circular footing on clay is a well researched problem.",
                   "Taiebat and Carter, Gourvenec and Randolph, Randolph and Puzrin, Vulpe and colleagues, Shen and "
                   "colleagues.",
                   "But almost all of it studied planar loading. Let's meet the formulas one by one, starting with "
                   "the first."])
        self.section("Section 2", "Existing footing formulas I: Eq. 9.1",
                     "thesis Section 9.1.1 · Eq. 9.1 · guide pp. 144–145")
        self.header("9.1.1 · Planar VHM, and what a formula means (guide p. 145)")
        self.tag("thesis")
        pts = bullets(["most published work: **planar VHM** (one V, one H, one M, all in **one vertical plane**)",
                       "not general **6DoF** loading",
                       "a failure envelope formula **f** of the normalised loads: **f = 0** envelope, **f < 0** "
                       "safe, **f > 0** impossible"], width_chars=60, size=27)
        for i, x in enumerate(pts):
            self.say(["Most published work on this problem studied planar V H M loading: one vertical load, one "
                      "horizontal load and one moment, all in one vertical plane.",
                      "Rather than general six degree of freedom loading, where the horizontal load and moment can "
                      "point anywhere and there's a twist too.",
                      "A reminder of the language. A failure envelope formula is a function f of the normalised "
                      "loads. The envelope is where f equals zero, safe load states have f less than zero, and "
                      "impossible ones have f greater than zero."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.1.1 · Eq. 9.1, Taiebat & Carter (2000), Tresca soil")
        self.tag("thesis")
        e = MathTex(r"f(\tilde V,\tilde H,\tilde M)=\tilde V^2+\Big(\tilde M\big(1-0.3\,\tilde H\,"
                    r"\mathrm{sgn}(\tilde M)\big)\Big)^2+\big|\tilde H^3\big|-1\qquad(9.1)",
                    font_size=40, color=INK).to_edge(UP, buff=1.4)
        self.play(Write(e), run_time=2)
        self.say("The first formula, Equation 9.1, by Taiebat and Carter in 2000, answers: which planar V H M "
                 "combinations make a circular footing on Tresca soil fail? V, H and M with tildes are the loads "
                 "divided by their uniaxial capacities. And s g n is the sign function: plus one for a positive "
                 "argument, minus one for a negative one.")
        idea = self.box("idea", "Each load **uses up** part of the capacity: V through **Ṽ²**, H through **|H̃|³**, M "
                        "through the squared term. Failure when the parts add to **1**. The factor "
                        "**1 − 0.3 H̃ sgn(M̃)** makes moment **cheaper** when H and M have the **same sign**, "
                        "**dearer** when opposite: the **lopsided** HM envelope.", width_chars=60, size=25
                        ).next_to(e, DOWN, buff=0.5)
        self.say("In plain words: each load uses up part of the capacity. The vertical load through V squared, the "
                 "horizontal load through H cubed, the moment through the squared term. The footing fails when the "
                 "parts add up to one. And the factor one minus 0.3 H sign M makes the moment cheaper when H and M "
                 "share a sign, and dearer when they don't. That reproduces the lopsided shape of real H M "
                 "envelopes.", FadeIn(idea))
        self.clear_stage()
        self.board("Checks on Eq. 9.1 (guide p. 145)",
                   [(r"\tilde H=\tilde M=0:\ \ \tilde V^2-1=0\ \Rightarrow\ \tilde V=\pm1",
                     "Set two of the three loads to zero. With only V, f is V squared minus one, zero at plus or "
                     "minus one."),
                    (r"\tilde V=\tilde M=0:\ \ |\tilde H|^3=1\ \Rightarrow\ \tilde H=\pm1",
                     "With only H, H cubed equals one. Same for M. So Eq. 9.1 passes exactly through all six uniaxial "
                     "capacities."),
                    (r"(\tilde H,\tilde M)\to(-\tilde H,-\tilde M):\ \ -\tilde H\,\mathrm{sgn}(-\tilde M)="
                     r"\tilde H\,\mathrm{sgn}(\tilde M)",
                     "Flip both H and M. Since sign of minus M is minus sign of M, the bracket is unchanged, so f is "
                     "unchanged. That's the load reversal symmetry from the last scene."),
                    (r"\text{no }\tilde Q\text{ term}\ \Rightarrow\ \text{not for 6DoF}",
                     "But there's no torque term at all, so Equation 9.1 can't be used for six degree of freedom "
                     "loading.")],
                   kind="worked")
        self.board("Worked example: H̃ = 0.5, Ṽ = 0 (illustration, guide p. 145)",
                   [(r"|\tilde H|^3=0.125\ \Rightarrow\ \tilde M^2(1\mp0.15)^2=0.875",
                     "Take V zero and H a half. Then H cubed is 0.125, leaving 0.875 for the moment term."),
                    (r"\text{same sign: }\ \tilde M=\frac{0.935}{0.85}=%.2f" % eq91_M_at(0.5, True),
                     "If M has the same sign as H, the factor is 0.85, so M is 0.935 over 0.85, about 1.10."),
                    (r"\text{opposite: }\ \tilde M=\frac{0.935}{1.15}=%.2f" % eq91_M_at(0.5, False),
                     "If the signs are opposite, the factor is 1.15, so M is 0.81."),
                    (r"\frac{1.10}{0.81}\approx 1.36",
                     "Same horizontal load, but 1.10 M nought of moment capacity in one quadrant and only 0.81 in "
                     "the other. That's the 36 per cent from the opening question.")],
                   kind="worked")
        self.header("9.1.1 · Eq. 9.1 at Ṽ = 0 (our calculation)")
        self.tag("worked")
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 5.4, 5.4, r"\tilde H", r"\tilde M").shift(DOWN * 0.2)
        pts = section_HM(lambda h, m: eq91(0.0, h, m))
        crv = poly_from_points(ax[0], pts, color=ACCENT)
        self.play(FadeIn(ax))
        self.say("Here's Equation 9.1 drawn at V equals zero, computed from the printed formula. Watch the shape.",
                 Create(crv), run_time=3)
        d1 = Dot(ax[0].c2p(0.5, eq91_M_at(0.5, True)), color=GOLD)
        d2 = Dot(ax[0].c2p(0.5, -eq91_M_at(0.5, False)), color=GOLD)
        self.say("It reaches further in the quadrants where H and M share a sign, the top right and bottom left. "
                 "Our two worked points sit on the curve.", FadeIn(d1), FadeIn(d2))
        self.recap(["Eq. 9.1: **Ṽ² + (M̃(1 − 0.3H̃ sgn M̃))² + |H̃|³ − 1**",
                    "passes through **±1** on every axis, symmetric under **(H, M) → (−H, −M)**",
                    "lopsided HM envelope (**1.10 vs 0.81** at H̃ = 0.5), but **no torque**: planar only"],
                   next_up="Next, a formula where vertical load shrinks the HM envelope.")


# =====================================================================================
class S03_Vulpe(C9Base):
    SECTION = "9.1.1 Eq. 9.2: Vulpe et al. (2014)"

    def construct(self):
        self.hook("A quarter of the vertical capacity barely touches the sideways capacity. Three quarters wipes out "
                  "half the moment capacity. Why so sudden?",
                  ["The second formula treats vertical load differently.",
                   "Instead of adding it in, it uses V to shrink the H M envelope.",
                   "Neat idea. With a few traps hidden inside."])
        self.section("Section 3", "Existing footing formulas II: Eq. 9.2",
                     "thesis Section 9.1.1 · Eq. 9.2 · guide p. 146")
        self.header("9.1.1 · Eq. 9.2, Vulpe et al. (2014), Tresca soil")
        self.tag("thesis")
        e = MathTex(r"f=\Big(\Big|\frac{\tilde H}{\xi_H}\Big|\Big)^{a}+\Big(\frac{\tilde M}{\xi_M}\Big)^{a}"
                    r"+2b\,\frac{\tilde H\tilde M}{\xi_H\xi_M}-1\qquad(9.2)", font_size=40, color=INK
                    ).to_edge(UP, buff=1.3)
        e2 = MathTex(r"a=\begin{cases}2.13 & \tilde V\le0.5\\ 1.63 & \text{else}\end{cases},\quad "
                     r"b=\begin{cases}-0.26 & \tilde V\le0.5\\ -0.05 & \text{else}\end{cases},\quad"
                     r"\xi_H=1-\tilde V^{4.69},\ \ \xi_M=1-\tilde V^{2.12}", font_size=32, color=INK
                     ).next_to(e, DOWN, buff=0.35)
        self.play(Write(e), run_time=1.8)
        self.say("Equation 9.2 answers the same planar question for Tresca soil, but with vertical load as a "
                 "scaling variable.")
        self.say("Xi H and xi M are the horizontal and moment capacities left at the current vertical load, as "
                 "fractions of H nought and M nought. a is a shape exponent: two would give an ellipse, larger "
                 "values a squarer shape. And b controls the cross term, which tilts and skews the envelope.",
                 Write(e2))
        idea = self.box("idea", "An **HM-based** formula (same as **Eq. 8.6**): fit the HM envelope at Ṽ = 0 first, "
                        "then bring V in by **shrinking** the envelope by ξ_H and ξ_M. Because **b < 0**, the cross "
                        "term **lowers f** when **H̃M̃ > 0**, so the envelope reaches further in those quadrants.",
                        width_chars=60, size=25).next_to(e2, DOWN, buff=0.5)
        self.say("This is an H M based formula of the kind we met in Chapter 8; it's the same as Equation 8.6. Fit "
                 "the H M envelope at zero vertical load first, then shrink it. And because b is negative, the cross "
                 "term lowers f when H times M is positive, so the envelope reaches further in those two quadrants.",
                 FadeIn(idea))
        self.clear_stage()
        x1, x3 = xi_92(0.25), xi_92(0.75)
        self.board("Worked example: how fast does the HM envelope shrink? (guide p. 146)",
                   [(r"\tilde V=0.25:\ \ \xi_H=1-0.25^{4.69}=%.3f,\ \ \xi_M=1-0.25^{2.12}=%.3f" % x1,
                     "At a quarter of the vertical capacity: xi H is 0.998 and xi M is 0.947. Hardly any change."),
                    (r"\tilde V=0.75:\ \ \xi_H=%.3f,\ \ \xi_M=%.3f" % x3,
                     "At three quarters: xi H is 0.741 and xi M is 0.457."),
                    (r"\Rightarrow\ \text{slow at first, then fast}",
                     "So a quarter of the vertical capacity hardly touches the horizontal capacity, but three "
                     "quarters removes about a quarter of the horizontal and more than half of the moment capacity. "
                     "The envelope shrinks slowly at first and then quickly. The finite element results later show "
                     "exactly that trend.")],
                   kind="worked")
        self.header("9.1.1 · Plotting ξ_H and ξ_M (our calculation)")
        self.tag("worked")
        ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1.05, 0.25], x_length=7, y_length=4.4,
                  axis_config=dict(color=MUTED, include_numbers=True, font_size=20,
                                   decimal_number_config=dict(num_decimal_places=2, color=MUTED))).shift(DOWN * 0.3)
        xl = MathTex(r"\tilde V", font_size=32, color=INK).next_to(ax.x_axis, RIGHT)
        V = np.linspace(0, 1, 101)
        ch = curve(ax, V, 1 - V ** 4.69, color=ACCENT)
        cm = curve(ax, V, 1 - V ** 2.12, color=GOLD)
        lh = MathTex(r"\xi_H=1-\tilde V^{4.69}", font_size=30, color=ACCENT).move_to(ax.c2p(0.3, 0.75))
        lm = MathTex(r"\xi_M=1-\tilde V^{2.12}", font_size=30, color=GOLD).move_to(ax.c2p(0.45, 0.45))
        self.play(FadeIn(ax), FadeIn(xl))
        self.say("Here are the two shrink factors against V. Horizontal in blue stays near one until V is large, "
                 "because V to the 4.69 stays tiny for a long time.", Create(ch), FadeIn(lh))
        self.say("Moment, in gold, falls sooner: vertical load eats into moment capacity faster than into sliding "
                 "capacity. Remember that, it comes back with the new formula.", Create(cm), FadeIn(lm))
        self.clear_stage()
        self.header("9.1.1 · Watch out (guide p. 146)")
        self.tag("worked")
        w = self.box("caution", "**(M̃/ξ_M)^a** raises a possibly **negative** number to a **fractional** power: not "
                     "real when **M̃ < 0**; likewise **Ṽ^4.69** when **Ṽ < 0**. At **Ṽ = 1**, ξ_H = ξ_M = 0: "
                     "**division by zero**. And **a, b jump at Ṽ = 0.5**, so the surface itself **jumps** there. "
                     "Chapter 8 (**Eq. 8.11**) met these defects.", width_chars=34, size=25).to_edge(LEFT, buff=0.6)
        self.say("And now the traps. M over xi M to the power a raises a possibly negative number to a fractional "
                 "power, which isn't a real number when M is negative. Same for V to the 4.69 when V is negative. At "
                 "V equals one both xi's are zero, so the formula divides by zero. And a and b jump at V equals a "
                 "half, so the surface itself jumps there. We met all of this as Equation 8.11 in Chapter 8.",
                 FadeIn(w))
        ax2 = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 4.0, 4.0, r"\tilde H", r"\tilde M",
                         numbers=False).to_edge(RIGHT, buff=0.9).shift(DOWN * 0.3)
        pts = section_HM(lambda h, m: eq92(0.0, h, m) if m >= 0 else np.nan)
        segs = segments_from_points(ax2[0], pts, color=ACCENT)
        self.play(FadeIn(ax2))
        self.say("Drawn at V equals zero, Equation 9.2 gives you the upper half of the H M plane, and nothing below "
                 "the axis. Half an envelope can't be a yield surface.", Create(segs), run_time=2.5)
        self.recap(["Eq. 9.2: HM-based, **ξ_H = 1 − Ṽ^4.69**, **ξ_M = 1 − Ṽ^2.12**",
                    "HM envelope shrinks **slowly, then fast** with V; moment goes first",
                    "**undefined for M̃ < 0, Ṽ < 0**, singular at **Ṽ = 1**, jumps at **Ṽ = 0.5**"],
                   next_up="Next: Martin's attempt to go to all six loads.")


# =====================================================================================
class S04_Martin(C9Base):
    SECTION = "9.1.1 Eq. 9.3: Martin (1994), Model B in 6DoF"

    def construct(self):
        self.hook("Here's a formula that handles all six loads. So why can't it fit a footing on clay at all?",
                  ["Martin extended his Model B from Chapter 8 to six degrees of freedom.",
                   "It contains a very clever term that we'll meet again and again today.",
                   "And one fatal assumption for our clay."])
        self.section("Section 4", "Existing footing formulas III: Eq. 9.3",
                     "thesis Section 9.1.1 · Eq. 9.3 · guide pp. 146–147")
        self.header("9.1.1 · Eq. 9.3, Martin (1994)")
        self.tag("thesis")
        e = MathTex(r"f=(\tilde H_x^2+\tilde H_y^2)+(\tilde M_x^2+\tilde M_y^2)-b\,\tilde V^{2\beta_1}"
                    r"\big(1-\tilde V^{2\beta_2}\big)+\tilde Q^2-2a\big(\tilde H_y\tilde M_x-\tilde H_x\tilde M_y"
                    r"\big)\quad(9.3)", font_size=34, color=INK).to_edge(UP, buff=1.4)
        self.play(Write(e), run_time=2)
        self.say("Equation 9.3. Martin, 1994, extended his Model B, built for spudcan foundations in clay under "
                 "planar loading, to all six components. H x and H y are horizontal loads along x and y, M x and M y "
                 "the moments about x and y, Q the torque, all normalised. a, b, beta one and beta two are fitting "
                 "parameters.")
        idea = self.box("idea", "Squared size of H, plus squared size of M, plus squared torque, minus an **HM cross "
                        "term**, must not exceed an **allowance** set by V. The allowance **bṼ^{2β₁}(1 − Ṽ^{2β₂})** is "
                        "**zero at Ṽ = 0 and Ṽ = 1**, largest between: the **cigar** of footings on sand.",
                        width_chars=60, size=25).next_to(e, DOWN, buff=0.5)
        self.say("In words: the squared size of the horizontal load, plus the squared size of the moment, plus the "
                 "squared torque, minus an H M cross term, must not exceed an allowance set by the vertical load. "
                 "That allowance is zero at V equals zero and at V equals one and largest in between: the cigar "
                 "shape typical of footings on sand.", FadeIn(idea))
        star = self.box("interpretation", "The cross term **H̃_y M̃_x − H̃_x M̃_y** is the **6DoF version of the "
                        "planar product H̃M̃**. Eqs 9.7–9.11 will show it measures exactly the **relative direction** "
                        "of H and M. Remember it!", width_chars=60, size=25).next_to(idea, DOWN, buff=0.35)
        self.say("And the star of the show: the cross term, H y M x minus H x M y. It's the six degree of freedom "
                 "version of the planar product H times M. Later, Equations 9.7 to 9.11 show it's exactly the "
                 "combination that measures the relative direction of H and M. Keep it in your pocket.",
                 FadeIn(star))
        self.clear_stage()
        self.header("9.1.1 · Who used it, and the catch (guide p. 147)")
        self.tag("thesis")
        used = para("Bienen et al. (2006) and Salciarini & Tamagnini (2009) later used Eq. 9.3 as the **yield "
                    "surface of macro-element models** for circular surface footings **on sand**.",
                    width_chars=60, size=27).to_edge(UP, buff=1.4)
        self.say("Bienen and colleagues in 2006 and Salciarini and Tamagnini in 2009 later used Equation 9.3 as the "
                 "yield surface of macro element models for circular footings on sand.", FadeIn(used))
        catch = self.box("caution", "The thesis prints **(1 − Ṽ^{2β₂})**; Model B (Eq. 8.3) has **(1 − Ṽ)^{2β₂}**. "
                         "More importantly: at **Ṽ = 0** the allowance is **zero**, so only **H̃ = M̃ = Q̃ = 0** is "
                         "admissible. Fine for **sand** (no strength without confinement), wrong for **tied clay**, "
                         "which has H, M and Q capacity at **V = 0**. So Eq. 9.3 **cannot fit** these data.",
                         width_chars=58, size=26).next_to(used, DOWN, buff=0.5)
        self.say("Two notes from the guide. A small one: the vertical term is printed as one minus V to the two beta "
                 "two, whereas Model B had one minus V, all to the two beta two. The big one: Equation 9.3 gives no "
                 "horizontal, moment or torsional capacity at zero vertical load. With V zero the allowance is zero, "
                 "so only zero loads are admissible.", FadeIn(catch))
        self.say("That suits sand, which has no strength without confinement. But not the tied clay of this "
                 "chapter, which happily carries H, M and Q with no vertical load at all. So Equation 9.3 can't fit "
                 "the data here. It's still compared later.")
        self.clear_stage()
        self.header("9.1.1 · Sand cigar versus clay potato (illustration)")
        self.tag("illustration")
        ax = plane_axes((0, 1.0, 0.5), (-1.1, 1.1, 0.5), 5.0, 4.4, r"\tilde V", r"\tilde H").shift(LEFT * 3 + DOWN * 0.3)
        V = np.linspace(0, 1, 161)
        r = 4 * V * (1 - V)
        sandU = curve(ax[0], V, r, color=ORANGE)
        sandD = curve(ax[0], V, -r, color=ORANGE)
        ax2 = plane_axes((-1.1, 1.1, 0.5), (-1.1, 1.1, 0.5), 4.4, 4.4, r"\tilde V", r"\tilde H").shift(RIGHT * 3 +
                                                                                                    DOWN * 0.3)
        pts = section_HM(lambda v, h: v ** 4 + h ** 4 + 0.4 * v * v * h * h - 1)
        clay = poly_from_points(ax2[0], pts, color=ACCENT)
        l1 = T("sand-type: zero H at V = 0", size=22, color=ORANGE).next_to(ax, UP, buff=0.2)
        l2 = T("tied clay: H capacity at V = 0, and in tension", size=22, color=ACCENT).next_to(ax2, UP, buff=0.2)
        self.play(FadeIn(ax), FadeIn(ax2))
        self.say("On the left, a sand type cigar in the V H plane: it pinches to nothing at V equals zero.",
                 Create(sandU), Create(sandD), FadeIn(l1))
        self.say("On the right, the shape tied clay needs: full horizontal capacity at zero vertical load, and the "
                 "same again in tension. This one is the V H section of the new formula we'll fit later. A cigar "
                 "simply can't bend into that.", Create(clay), FadeIn(l2))
        self.recap(["Eq. 9.3: 6DoF, with the cross term **H̃_y M̃_x − H̃_x M̃_y**",
                    "but **zero H, M, Q capacity at Ṽ = 0**: a sand cigar",
                    "cannot fit **tied clay**"],
                   next_up="Next: the most complete published formula, and the gaps that remained.")


# =====================================================================================
class S05_Shen(C9Base):
    SECTION = "9.1.1 Eq. 9.4: Shen et al. (2017), and what was missing"

    def construct(self):
        self.hook("They saw the envelope change with the direction of H and M. They couldn't write it down. So what "
                  "did they do instead?",
                  ["Shen and colleagues, 2017, tackled the full six degree of freedom problem for Tresca soil.",
                   "They noticed something important, and then made a cautious choice.",
                   "Let's see both, and then list what was still missing."])
        self.section("Section 5", "Existing footing formulas IV: Eq. 9.4, and the gaps",
                     "thesis Section 9.1.1 · Eq. 9.4 · guide pp. 147–148")
        self.header("9.1.1 · Eq. 9.4, Shen et al. (2017)")
        self.tag("thesis")
        e1 = MathTex(r"\Big(\frac{\tilde H}{\xi_H}\Big)^2+\Big(\frac{\tilde M}{\xi_M}\Big)^a\Big(1-b\,"
                     r"\frac{\tilde H}{\xi_H}\Big)-1=0\qquad(9.4)", font_size=38, color=INK).to_edge(UP, buff=1.25)
        e2 = MathTex(r"a=2.1+0.2(1+\mathrm{sgn}\tilde H)-\big(1.1-0.1(1+\mathrm{sgn}\tilde H)\big)\tilde V"
                     r"+\big(2.4-1.8(1+\mathrm{sgn}\tilde H)\big)\tilde V^2", font_size=28, color=INK)
        e3 = MathTex(r"b=0.5+0.1(1+\mathrm{sgn}\tilde H)-0.1\tilde V-0.6\tilde V^2", font_size=28, color=INK)
        e4 = MathTex(r"\xi_H=\xi_{H0}\Big(1-\big(\tilde Q/\xi_Q\big)^{1.75}\Big)^{0.571},\quad"
                     r"\xi_M=\big(1-\tilde V^{3.57}\big)\Big(1-\big(\tilde Q/\xi_Q\big)^{1.5+0.1\tilde V+1.4\tilde V^2}"
                     r"\Big)^{\frac{1}{5.3+\tilde V-6\tilde V^2}}", font_size=26, color=INK)
        e5 = MathTex(r"\xi_Q=\begin{cases}1 & \tilde V\le0.5\\ \big(1-(2\tilde V-1)^4\big)^{0.4} & \text{else}"
                     r"\end{cases},\quad \xi_{H0}=\begin{cases}1 & \tilde V\le0.5\\ \big(1-(2\tilde V-1)^2\big)^{0.667}"
                     r" & \text{else}\end{cases}", font_size=26, color=INK)
        VGroup(e2, e3, e4, e5).arrange(DOWN, buff=0.28).next_to(e1, DOWN, buff=0.4)
        self.play(Write(e1), run_time=1.6)
        self.say("Shen and colleagues found that the H M envelope changes when H and M act in different, non planar "
                 "directions. But they couldn't capture that change in a formula. So they proposed a conservative, "
                 "lower bound envelope, meant to hold for all H and M directions. That's Equation 9.4.")
        self.say("a and b set the shape and the asymmetry of the H M envelope.", Write(e2), Write(e3))
        self.say("Xi H and xi M are again the capacities left at the current V and Q. And xi Q and xi H nought are "
                 "the torque and horizontal capacities left at high vertical load, above a half.", Write(e4),
                 Write(e5), run_time=3)
        self.clear_stage()
        aP, bP = eq94_ab(0, 0.5)
        aN, bN = eq94_ab(0, -0.5)
        self.board("Decoding the switch 1 + sgn(H̃) (worked in the guide, p. 148)",
                   [(r"1+\mathrm{sgn}(\tilde H)=\begin{cases}2 & \tilde H>0\\ 0 & \tilde H<0\end{cases}",
                     "The term one plus sign of H is a switch: two when H is positive, zero when H is negative."),
                    (r"\tilde H>0:\ \ a=2.5-0.9\tilde V-1.2\tilde V^2,\quad b=0.7-0.1\tilde V-0.6\tilde V^2",
                     "So for positive H, a is 2.5 minus 0.9 V minus 1.2 V squared, and b is 0.7 minus 0.1 V minus 0.6 "
                     "V squared."),
                    (r"\tilde H<0:\ \ a=2.1-1.1\tilde V+2.4\tilde V^2,\quad b=0.5-0.1\tilde V-0.6\tilde V^2",
                     "And for negative H, a is 2.1 minus 1.1 V plus 2.4 V squared, and b is 0.5 minus 0.1 V minus 0.6 "
                     "V squared. Two separate parameter sets glued together."),
                    (r"(1-b\tilde H/\xi_H)\ \Rightarrow\ M\ \text{cheaper for }\tilde H>0",
                     "The factor one minus b H over xi H makes the moment cheaper when H is positive and dearer when "
                     "it's negative. That's how the formula builds in asymmetry. Torque enters only by shrinking the "
                     "xi's.")],
                   kind="worked")
        self.board("Worked example: Ṽ = Q̃ = 0, H̃ = ±0.5 (illustration, guide p. 148)",
                   [(r"\tilde H=+0.5:\ a=%.1f,\ b=%.1f:\ \ 0.25+\tilde M^{2.5}(0.65)=1\ \Rightarrow\ \tilde M=%.2f"
                     % (aP, bP, eq94_M_at(0.5)),
                     "At V and Q zero, every xi is one. With H plus a half, a is 2.5 and b is 0.7, so 0.25 plus M to "
                     "the 2.5 times 0.65 equals one, giving M about 1.06."),
                    (r"\tilde H=-0.5:\ a=%.1f,\ b=%.1f:\ \ 0.25+\tilde M^{2.1}(1.25)=1\ \Rightarrow\ \tilde M=%.2f"
                     % (aN, bN, eq94_M_at(-0.5)),
                     "With H minus a half, a is 2.1 and b is 0.5, so M to the 2.1 times 1.25 is 0.75, and M is 0.78. "
                     "Asymmetric, as intended."),
                    (r"\tilde M=-0.5:\ \ (-0.5)^{2.5}\notin\mathbb R",
                     "But now try a negative moment. Minus a half to the power 2.5 isn't a real number. The formula "
                     "simply stops working.")],
                   kind="worked")
        self.header("9.1.1 · What was still missing (guide p. 148)")
        self.tag("thesis")
        gaps = bullets(["**1.** no 6DoF formula with **non-zero H, M, Q capacity at Ṽ = 0** that also captures how "
                        "the envelope changes with the **directions of H and M**",
                        "**2.** Eq. 9.4 is **unwieldy to differentiate**; gradient **undefined at Ṽ = 1** (ξ_Q, ξ_H0 → "
                        "0, so Q̃/ξ_Q blows up); **undefined for negative Q, V, M**",
                        "**3.** most formulas **not globally convex** (no efficient implicit integration) and **not "
                        "guaranteed thermodynamically consistent**"], width_chars=60, size=26)
        for i, x in enumerate(gaps):
            self.say(["So, despite all that research, three issues remained open. First: no six degree of freedom "
                      "formula predicted non zero horizontal, moment and torsional capacities at zero vertical load "
                      "while also capturing how the envelope changes with the directions of H and M. Both are needed "
                      "for the data of this chapter.",
                      "Second: Equation 9.4 is unsuited to be a yield surface. It's unwieldy to differentiate, its "
                      "gradient is undefined at V equals one, where xi Q and xi H nought fall to zero so Q over xi Q "
                      "blows up, and it's undefined for negative Q, V and M. It can't take general six degree of "
                      "freedom inputs, which may be positive or negative.",
                      "Third: most existing formulas aren't globally convex, which rules out efficient implicit "
                      "integration, and they aren't guaranteed thermodynamically consistent as plastic potentials."
                      ][i], FadeIn(x))
        self.why("Why does convexity matter for a computer, again?",
                 ["oxCaisson's default integrator, **closest point projection** (Ch 2), projects a trial reaction "
                  "that landed **outside** back **onto** the surface.",
                  "On a **convex** surface the closest point is **unique**: the iteration is well posed.",
                  "On a **non-convex** one it may have **several answers** or **fail to converge**.",
                  "And convex + origin inside + associated flow ⇒ plastic work **never negative** (**Eq. 8.16**)."],
                 kind="BUT WHY?")
        self.header("9.1.1 · The plan (guide p. 148)")
        self.tag("thesis")
        plan = self.box("thesis", "Run **3DFE** of a rigid circular footing on undrained clay under **6DoF** loading "
                        "(linear elastic–perfectly plastic **von Mises** soil) and fit a new envelope with the "
                        "**Chapter 8 framework**: it captures the **H–M direction** effect, is **globally convex** and "
                        "**thermodynamically consistent**.", width_chars=58, size=27)
        self.say("To close these gaps, the thesis ran finite element analyses of a rigid circular footing on "
                 "undrained clay under six degree of freedom loading, with von Mises soil, and fitted a new envelope "
                 "with the Chapter 8 framework. It captures how the H M envelope changes with direction, it's "
                 "globally convex, and it's thermodynamically consistent.", FadeIn(plan))
        self.recap(["Eq. 9.4: full 6DoF, two glued parameter sets, **lower bound** for all H–M directions",
                    "**1.06 vs 0.78** at H̃ = ±0.5; **(−0.5)^{2.5}** is not real",
                    "gaps: capacity at **Ṽ = 0** + **direction effect**, a **differentiable** form, **convexity**"],
                   next_up="Next: how the thesis's own finite element model was built.")
