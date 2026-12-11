"""Part I, Chapter 4 (scenes 14-17): caissons in non-uniform soil. The literature and the "naive assumption"
(thesis Figs 4.6-4.8), which propositions hold for base and skirt reactions (Figs 4.9-4.16), and the modulus
weighting method with its Weibull and uniform weights (Eqs 4.33-4.36).

Source: guide pp. 79-81 (thesis Sections 4.2.1-4.2.4)."""
from ch04_common import *  # noqa: F401,F403


# =====================================================================================
class S14_CaissonsLiterature(C4Base):
    SECTION = "4.2 Caissons in non-uniform soil: what was known"

    def construct(self):
        self.hook("We've cracked the surface footing. But a caisson has a skirt. Does the same rule hold?",
                  ["The surface footing is solved: use the stress-based, series average.",
                   "But a caisson isn't just a footing. It has a skirt, pushing on soil along its whole length.",
                   "So, does the same rule hold? Spoiler: only half of it."])
        self.section("Section 14", "Caissons in non-uniform soil: what was known",
                     "thesis Section 4.2 · Fig. 4.6 · guide page 79")
        self.header("4.2 From footings to caissons")
        self.tag("thesis")
        st = para("Through the work-equivalence lens, Mayne & Poulos find an **equivalent, weighted-average, "
                  "homogeneous modulus G_eq**. The thesis now extends this idea to caissons, with the framework as its "
                  "key tool.", width_chars=60, size=26).move_to([0, 1.6, 0])
        self.play(FadeIn(st), run_time=0.8)
        self.say("Seen through the work-equivalence framework, Mayne and Poulos find an equivalent, weighted-average, "
                 "homogeneous modulus. The thesis now extends that idea to caissons.")
        nb = para("Winkler models for caissons are **new** (Gerolymos & Gazetas 2006c; Varun et al. 2009), so little "
                  "was known about how non-homogeneity affects their soil reactions.", width_chars=60,
                  size=24).next_to(st, DOWN, buff=0.5)
        self.say("Winkler models for caissons are quite new, from Gerolymos and Gazetas, 2006, and Varun and "
                 "colleagues, 2009. So little was known about how non-homogeneity affects their soil reactions.",
                 FadeIn(nb))
        self.clear_stage()
        self.header("4.2 Related work, mostly on piles (guide p. 79)")
        self.tag("thesis")
        rows = table([["Work", "What it did", "Limitation"],
                      ["Guo & Randolph (1996, 1997)", "closed-form reactions, axial and torsional piles, profile like "
                       "Eq. 4.27", "explicit in α: can't do arbitrary layers"],
                      ["Karatzia & Mylonakis (2017)", "dynamic stiffness and damping of lateral piles, many depth "
                       "variations", "piles, dynamic"],
                      ["Poulos (1979), option 1", "average G of influenced and influencing layers into Mindlin's "
                       "equations", "axial piles"],
                      ["Poulos (1979), option 2", "two layers: shaft average G, and base average G down to 5D below",
                       "equal weights to 5D"]],
                     [3.4, 5.6, 3.6], size=19)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Related work is mostly on piles. Guo and Randolph derived closed-form soil reactions for axially and "
                 "torsionally loaded piles in a profile like Equation 4.27. But their solutions are explicit "
                 "functions of alpha, so they can't handle arbitrary layered soil.")
        self.say("Karatzia and Mylonakis gave procedures for the dynamic stiffness of laterally loaded piles.")
        self.say("And Poulos, 1979, for axial piles, suggested two options. One: feed the average G of the "
                 "influenced and influencing layers into Mindlin's stress equations. Two: convert the soil into two "
                 "layers, one along the shaft with the average shaft G, and one below the base with the average G "
                 "down to five diameters below it. Both work for any layered soil. Remember option two.")
        self.clear_stage()
        self.header("4.2 The gaps (guide p. 79)")
        self.tag("thesis")
        gaps = bullets(["Effects shown for axial and torsional loading had **never** been shown for **lateral and "
                        "moment** loading.",
                        "Nobody had studied the **base reactions**, a large part of a caisson's response.",
                        "Codes (API 2002; DNV 2013) say little: p-y and t-z springs **implicitly assume each spring "
                        "depends only on the soil at its own depth**: the **naive assumption**.",
                        "That assumption had **never been robustly checked**."], width_chars=64, size=25)
        for i, ln in enumerate(["Gaps remained. Effects shown for axial and torsional loading had never been shown "
                                "for lateral and moment loading.",
                                "Nobody had studied the base reactions, which carry a large part of a caisson's "
                                "response.",
                                "And design codes say little. Their Winkler methods, like p-y, lateral reaction p "
                                "against displacement y, and t-z, shaft friction t against axial displacement z, "
                                "implicitly assume that each spring depends only on the soil at its own depth. Call "
                                "it the naive assumption.",
                                "And that assumption had never been robustly checked. Until now."]):
            self.say(ln, FadeIn(gaps[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.2 The caisson 3DFE model (guide p. 79)")
        self.tag("thesis")
        cs = caisson_section(D=2.4, L=2.0, top_y=1.6).move_to([-3.6, 0.4, 0])
        col = soil_column(x=-3.6, top=1.6, depth=4.0, width=5.0, alpha=0.6)
        self.play(FadeIn(col), FadeIn(cs), run_time=0.8)
        pts = bullets(["The Chapter 3 model, but with **G from Eq. 4.27**.",
                       "**L/D** = 0, 0.25, 0.5, 1, 2.", "**ν** = 0, 0.1, 0.2, 0.3, 0.4, 0.49.",
                       "**α** = 0, 0.2, 0.4, 0.6, 0.8, 1.",
                       "Displacements of thesis **Table 3.1** prescribed at RP.",
                       "Global stiffnesses agree **very well** with Doherty et al. (2005) (Fig. 4.6)."],
                      width_chars=34, size=23).move_to([2.8, 0.2, 0])
        self.say("The caisson model is Chapter 3's, but with G following Equation 4.27. It covers L over D from zero "
                 "to two, nu from zero to 0.49, and alpha from zero to one, with the displacements of Table 3.1 "
                 "prescribed at the reference point.", FadeIn(pts[:5], lag_ratio=0.2), run_time=3)
        self.say("And its global stiffnesses agree very well with Doherty and colleagues: thesis Figure 4.6. So we "
                 "have a trustworthy laboratory.", FadeIn(pts[5]))
        self.check("What is the “naive assumption” in Winkler models?",
                   options=["Springs are independent of ν", "Each spring depends only on the soil at its own depth",
                            "The caisson is rigid", "The soil is weightless"], correct=1,
                   explanation=["That each spring depends only on the local soil at its own depth, so the same "
                                "spring formulas serve uniform and non-uniform soil alike."])
        self.recap(["Caisson Winkler models are new; most related work is on piles.",
                    "Guo & Randolph: closed form, but tied to the α profile.",
                    "Poulos (1979): shaft average + base average to 5D.",
                    "Codes rely on the unchecked naive assumption.",
                    "3DFE: Chapter 3 model with G(z), validated (Fig. 4.6)."],
                   next_up="Put the naive assumption to the test.")


# =====================================================================================
class S15_NaiveAssumption(C4Base):
    SECTION = "4.2 Figs 4.7-4.8: does the naive assumption hold?"

    def construct(self):
        self.hook("Give every spring the soil at its own depth. Sounds obvious. Off by two-thirds.",
                  ["Time to test the obvious idea from the start of the chapter.",
                   "Give each spring the G of the soil right next to it.",
                   "For one spring, it misses by two-thirds. Let's see which one, and why."])
        self.section("Section 15", "Does the naive assumption hold?", "thesis Figs 4.7–4.8 · guide pages 79 to 80")
        self.header("4.2 The test (thesis Fig. 4.7, L/D = 1, ν = 0.2)")
        self.tag("thesis")
        e = Tex_(r"\frac{k(z)}{G_z},\qquad G_z=G_R\left(\frac{2z}{D}\right)^{\alpha}", size=48).move_to([0, 1.8, 0])
        self.play(Write(e), run_time=1.2)
        self.say("The test is simple. Divide each 3D finite element local stiffness coefficient by the local shear "
                 "modulus, G z, the soil's G at that depth.")
        logic = para("If each spring depended **only on its local soil**, these normalised profiles would be **the "
                     "same for every α**.", width_chars=56, size=26).next_to(e, DOWN, buff=0.6)
        self.say("If each spring really depended only on its own local soil, then these normalised profiles would "
                 "coincide for every alpha. Do they?", FadeIn(logic))
        self.clear_stage()
        self.header("4.2 What Fig. 4.7 shows (guide p. 79)")
        self.tag("thesis")
        res = bullets(["They coincide **only for the torsional springs**, k_q^skirt and k_q^base.",
                       "From α = 0 to α = 1, the naive assumption **under-predicts k_v^skirt by two-thirds**.",
                       "The other springs are less affected, especially the **coupling** springs.",
                       "So the naive assumption's **biggest error is in the vertical stiffness**."],
                      width_chars=62, size=26)
        for i, ln in enumerate(["They coincide only for the torsional springs, both on the skirt and the base.",
                                "Comparing alpha zero with alpha one, the naive assumption under-predicts the "
                                "vertical skirt spring by two-thirds.",
                                "The other springs are less affected, especially the coupling springs.",
                                "So the naive assumption makes its biggest error in the vertical stiffness."]):
            self.say(ln, FadeIn(res[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("4.2 Naive predictions with three Winkler models (thesis Fig. 4.8)")
        self.tag("thesis")
        mods = VGroup(*[self.box("thesis", t, width_chars=20, size=22, title=n) for n, t in
                        [("oxCaisson-LE", "Chapter 3"), ("Gerolymos & Gazetas", "2006c"),
                         ("Varun et al.", "2009")]]).arrange(RIGHT, buff=0.4).move_to([0, 2.0, 0])
        self.play(FadeIn(mods, lag_ratio=0.2), run_time=1.0)
        self.say("Next the thesis made naive predictions with three Winkler models in their existing forms, all fed "
                 "the local G directly: oxCaisson-LE, Gerolymos and Gazetas, and Varun and colleagues. L over D from "
                 "zero to two, nu 0.2, alpha from zero to one.")
        res2 = bullets(["**K_Q** from oxCaisson-LE: **fairly good**. **K_V: the most wrong.**",
                        "**K_H, K_M, K_C under-predicted** by all three models, especially at **α = 1**.",
                        "⇒ The naive assumption is acceptable **only for K_Q**; use these models **with caution** in "
                        "non-uniform soil."], width_chars=60, size=25).next_to(mods, DOWN, buff=0.6)
        for i, ln in enumerate(["The torsional stiffness from oxCaisson-LE is fairly good. The vertical one is the "
                                "most wrong.",
                                "The horizontal, moment and coupling stiffnesses are under-predicted by all three "
                                "models, especially at alpha one.",
                                "So the naive assumption is acceptable only for torsion, and these models should be "
                                "used with caution in non-uniform soil."]):
            self.say(ln, FadeIn(res2[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("Why is torsion local, but vertical loading not?",
                 ["**Twisting** shears the soil around the circumference; the shear **dies away quickly**, level with "
                  "each slice.",
                  "**Pushing down** drags a **wide zone** of soil and sends load **past the skirt tip** into deeper, "
                  "stiffer soil.",
                  "The local G misses that deeper soil, so the naive vertical springs are **too soft** (guide p. "
                  "80)."])
        self.header("4.2 Twisting versus pushing, drawn")
        self.tag("interpretation")
        L = soil_column(x=-3.6, top=1.8, depth=4.2, width=4.0, alpha=0.6)
        R = soil_column(x=3.0, top=1.8, depth=4.2, width=4.0, alpha=0.6)
        cl = caisson_section(D=1.6, L=1.6, top_y=1.8).move_to([-3.6, 1.0, 0])
        cr = caisson_section(D=1.6, L=1.6, top_y=1.8).move_to([3.0, 1.0, 0])
        self.play(FadeIn(L), FadeIn(R), FadeIn(cl), FadeIn(cr), run_time=0.8)
        rings = VGroup(*[Ellipse(width=1.9 + 0.25 * i, height=0.35, color=GOLD, stroke_width=3 - 0.5 * i).move_to(
            [-3.6, 1.2 - 0.0 * i, 0]) for i in range(3)])
        tw = curly_arrow([-3.6, 2.5, 0], radius=0.4)
        bulb = VGroup(*[Ellipse(width=1.8 + 0.9 * i, height=1.2 + 1.0 * i, color=RED, stroke_width=3).move_to(
            [3.0, 0.2 - 0.45 * i, 0]) for i in range(3)])
        dn = Arrow([3.0, 2.8, 0], [3.0, 2.0, 0], buff=0, color=RED, stroke_width=6)
        lt = T("torsion: thin ring of shear, level with each slice", size=20, color=GOLD).move_to([-3.6, -2.8, 0])
        rt = T("vertical: wide bulb, reaching deep, stiff soil", size=20, color=RED).move_to([3.0, -2.8, 0])
        self.say("On the left, twisting. The shear lives in a thin ring next to the skirt, at the same depth as each "
                 "slice. Local soil, local spring.", Create(tw), FadeIn(rings, lag_ratio=0.3), FadeIn(lt))
        self.say("On the right, pushing down. A wide bulb of soil is dragged along, reaching below the tip into the "
                 "deeper, stiffer soil. The local G simply can't see that.", GrowArrow(dn),
                 FadeIn(bulb, lag_ratio=0.3), FadeIn(rt))
        self.check("For which spring does the naive assumption work well?",
                   options=["Vertical skirt spring", "Torsional springs", "Horizontal springs", "Coupling springs"],
                   correct=1,
                   explanation=["The torsional springs. Torsional shear dies away quickly and stays level with each "
                                "slice, so the local soil really does govern."])
        self.recap(["Test: k(z)/G_z should coincide for all α if springs were local.",
                    "Only torsion coincides; k_v^skirt is under-predicted by two-thirds.",
                    "Naive predictions: K_Q fair, K_V most wrong; K_H, K_M, K_C too low at α = 1.",
                    "Vertical loading reaches past the tip into stiffer soil."],
                   next_up="Base or skirt: which propositions hold?")


# =====================================================================================
class S16_BaseVsSkirt(C4Base):
    SECTION = "4.2 Figs 4.9-4.16: series for the base, parallel for the skirt"

    def construct(self):
        self.hook("Plot twist number two: the base obeys Mayne and Poulos, but the skirt obeys Gao!",
                  ["For the surface footing, the series picture won outright.",
                   "But a caisson has two kinds of soil reaction: base and skirt.",
                   "And it turns out they obey opposite rules. Let's see how the thesis proved it."])
        self.section("Section 16", "Base or skirt: which propositions hold?",
                     "thesis Figs 4.9–4.16 · guide page 80")
        self.why("How can you test the base and the skirt separately, when both act at once?",
                 ["In the 3DFE model, **remove the tie constraints** in turn.",
                  "Untie the **outer skirt** from the soil touching it ⇒ **base reactions only**.",
                  "Untie the **base and plug** from the soil below ⇒ **skirt reactions only**. Untied soil gives no "
                  "direct resistance (guide p. 80)."],
                 kind="BUT HOW?")
        self.header("4.2 The untie tests")
        self.tag("thesis")
        for x, lab, which in [(-3.6, "base reactions only", "skirt"), (3.0, "skirt reactions only", "base")]:
            col = soil_column(x=x, top=1.6, depth=3.8, width=4.2, alpha=0.6)
            cs = caisson_section(D=1.8, L=1.6, top_y=1.6).move_to([x, 0.8, 0])
            self.add(col, cs)
            if which == "skirt":
                gap = VGroup(DashedLine([x - 1.0, 1.6, 0], [x - 1.0, 0.0, 0], color=RED, stroke_width=4),
                             DashedLine([x + 1.0, 1.6, 0], [x + 1.0, 0.0, 0], color=RED, stroke_width=4))
            else:
                gap = DashedLine([x - 1.0, 0.0, 0], [x + 1.0, 0.0, 0], color=RED, stroke_width=5)
            t = T(lab, size=24, color=INK).move_to([x, -2.6, 0])
            ut = T("untied", size=20, color=RED).next_to(gap, DOWN if which == "base" else RIGHT, buff=0.1)
            self.play(Create(gap), FadeIn(t), FadeIn(ut), run_time=0.8)
        self.say("Left: the outer skirt is untied, so only the base resists. Right: the base and plug are untied, so "
                 "only the skirt resists. Then vertical, lateral, rotational and torsional displacements were applied "
                 "one at a time.")
        self.clear_stage()
        self.header("4.2 What the energies show (guide p. 80)")
        self.tag("thesis")
        rows = table([["Test (thesis figures)", "Integrated energy", "Weight function", "Winner"],
                      ["Base only (4.9, 4.10, 4.13)", "∫u_σ dz nearly constant; ∫u_ε dz varies widely",
                       "w_σ more invariant", "1a, 1b: series"],
                      ["Skirt only (4.11, 4.12, 4.14)", "∫u_σ dz varies more than ∫u_ε dz (both minor)",
                       "w_ε more invariant", "2a, 2b: parallel"],
                      ["Both together (4.15, L/D = 1)", "superposition approximately applies", "—",
                       "findings still hold"]],
                     [3.6, 4.4, 2.4, 2.2], size=19)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Base reactions only: the stress-based integral stays largely the same across L over D, nu and "
                 "alpha, while the strain-based one varies widely, though less at higher L over D. And w sigma is "
                 "more invariant. Propositions 1a and 1b win for the base.")
        self.say("Skirt reactions only: the stress-based integral generally varies more than the strain-based one, "
                 "although both variations are minor. And w epsilon is more invariant. Propositions 2a and 2b win for "
                 "the skirt.")
        self.say("With both reactions acting together, the comparison suggests that superposition approximately "
                 "applies, so the separate findings still hold.")
        nb = para("To compare w_σ below the base for different L/D, the L/D = 0 curves are **shifted down** to start at "
                  "depth L/D = 1 (guide p. 80).", width_chars=66, size=21, color=MUTED).to_edge(DOWN, buff=0.6)
        self.say("A small plotting detail: to compare the base weights for different L over D, the surface-footing "
                 "curves are shifted down to start at the base level.", FadeIn(nb))
        self.clear_stage()
        conc = self.box("thesis", "The **stress-based** propositions (**springs in series**) govern the **base** "
                        "reactions; the **strain-based** propositions (**springs in parallel**) govern the **skirt** "
                        "reactions.", width_chars=50, size=30, title="Conclusion (guide p. 80)")
        self.play(FadeIn(conc), run_time=0.8)
        self.say("The conclusion. The stress-based propositions, springs in series, govern the base reactions. The "
                 "strain-based propositions, springs in parallel, govern the skirt reactions.")
        self.clear_stage()
        self.why("But WHY would base and skirt behave so differently?",
                 ["The **base** presses on the soil below like a footing: its load passes down through **every "
                  "horizontal plane, one after another**. Planes in **series**; stresses pinned by equilibrium.",
                  "The **rigid skirt** moves **every slice along its length by the same amount, at the same time**.",
                  "Shared displacement, resistances add: that's the **definition of springs in parallel**. The strain "
                  "pattern is imposed by the skirt's motion (guide p. 80)."])
        self.header("4.2 Base in series, skirt in parallel")
        self.tag("interpretation")
        cs = caisson_section(D=2.2, L=2.0, top_y=2.0).move_to([0, 1.0, 0])
        col = soil_column(x=0, top=2.0, depth=4.6, width=9.0, alpha=0.6)
        self.play(FadeIn(col), FadeIn(cs), run_time=0.8)
        ser = series_springs([0, -0.05, 0], n=3, length=2.4, colors=[GOLD, GOLD, GOLD])
        pl = VGroup(*[spring([-1.15, 1.8 - 0.6 * i, 0], [-2.4, 1.8 - 0.6 * i, 0], coils=4, color=ACCENT)
                      for i in range(4)],
                    *[spring([1.15, 1.8 - 0.6 * i, 0], [2.4, 1.8 - 0.6 * i, 0], coils=4, color=ACCENT)
                      for i in range(4)])
        sl = T("base: planes in series", size=22, color=GOLD).move_to([2.6, -1.5, 0])
        pl_ = T("skirt: slices in parallel", size=22, color=ACCENT).move_to([-4.2, 2.5, 0])
        self.say("Below the base, the load travels down through plane after plane: springs in series.", FadeIn(ser),
                 FadeIn(sl))
        self.say("Along the skirt, every slice is pushed by the same rigid skirt, by the same amount: springs side by "
                 "side, in parallel.", FadeIn(pl, lag_ratio=0.1), FadeIn(pl_))
        self.play(cs.animate.shift(DOWN * 0.2), pl.animate.shift(DOWN * 0.2), run_time=0.8)
        self.clear_stage()
        self.header("4.2 Revisiting Poulos's two-layer idea (thesis Fig. 4.16)")
        self.tag("thesis")
        pt = bullets(["Poulos's method implicitly says w_ε matters down to **5D below the base**; Fig. 4.16 (L/D = 1, "
                      "vertical, both reactions) agrees: negligible beyond that.",
                      "But giving **every layer in that 5D zone the same weight** over-counts the **deeper** layers "
                      "⇒ **overestimates G_eq**.",
                      "**Better weights are needed.**"], width_chars=64, size=25)
        for i, ln in enumerate(["Now look again at Poulos's two-layer idea. It implicitly says the soil matters down "
                                "to five diameters below the base, and thesis Figure 4.16 agrees: beyond that, the "
                                "influence is negligible.",
                                "But giving every layer in that five-diameter zone the same weight over-counts the "
                                "deeper, stiffer layers, and so overestimates G eq.",
                                "Better weights are needed. And that's the new method."]):
            self.say(ln, FadeIn(pt[i], shift=RIGHT * 0.2))
        self.check("Which average should the SKIRT springs use?",
                   options=["Harmonic (series)", "Arithmetic (parallel)", "Geometric", "None: local G"], correct=1,
                   explanation=["The arithmetic, parallel average. The rigid skirt imposes one displacement on all "
                                "its slices, so their resistances add."])
        self.recap(["Untie tests separate base and skirt reactions.",
                    "Base: 1a and 1b hold ⇒ series (harmonic) average.",
                    "Skirt: 2a and 2b hold ⇒ parallel (arithmetic) average.",
                    "Superposition approximately applies.",
                    "Poulos's equal weights to 5D over-count deep soil."],
                   next_up="The modulus weighting method.")


# =====================================================================================
class S17_ModulusWeighting(C4Base):
    SECTION = "4.2 Eqs 4.33-4.36: the modulus weighting method"

    def construct(self):
        self.hook("Two equivalent moduli, two weight curves borrowed from statistics. That's the whole new method.",
                  ["Here comes the new method. And it's elegant.",
                   "One equivalent modulus for the skirt, one for the base.",
                   "And the weights? We'll borrow two shapes straight from probability theory."])
        self.section("Section 17", "The modulus weighting method", "thesis Eqs 4.33–4.36 · guide pages 80 to 81")
        self.objectives(["Write G_eq^base and G_eq^skirt (Eqs 4.33–4.34).",
                         "Explain why a Weibull and a uniform density approximate the weights (Eqs 4.35–4.36).",
                         "Read the meaning of κ, λ and b."])
        self.board("Eqs 4.33–4.34: two equivalent moduli",
                   [(r"G^{\text{base}}_{eq}=1\Big/\Big(\int_{L/D}^{\infty}\frac1G\,w_\sigma\,d\tilde z\Big)",
                     "Like Poulos's two-layer solution, the method finds two equivalent homogeneous moduli. For the "
                     "base, Equation 4.33: a series, harmonic average of the soil below the base level, z tilde equal "
                     "to L over D, with the stress weight."),
                    (r"G^{\text{skirt}}_{eq}=\int_{0}^{\infty}G\,w_\varepsilon\,d\tilde z",
                     "For the skirt, Equation 4.34: a parallel, arithmetic average starting from the ground surface, "
                     "with the strain weight."),
                    (r"\text{integrate numerically to }30D\text{ below the base}",
                     "The weight functions aren't known in advance. But because they shrink rapidly away from the "
                     "base, integrating numerically to thirty diameters below the base is enough.")],
                   kind="thesis")
        self.why("Why borrow probability densities for the weights?",
                 ["The 3DFE weights look **exponential below the base** (w_σ) and **roughly uniform along the skirt** "
                  "(w_ε) (thesis Figs 4.13–4.14).",
                  "Both are **non-negative and add up to 1**, exactly like probability density functions.",
                  "So approximate them with two **standard densities**: a **Weibull** and a **uniform** (guide p. 81)."])
        self.board("Eqs 4.35–4.36: the fitted weights",
                   [(r"\hat w_\sigma=\frac{\kappa}{\lambda}\Big(\frac{\tilde z-L/D}{\lambda}\Big)^{\kappa-1}"
                     r"\exp\!\Big(-\Big(\frac{\tilde z-L/D}{\lambda}\Big)^{\kappa}\Big)\ \ (\tilde z\ge L/D),\quad 0\ "
                     r"\text{above}", "Equation 4.35: a Weibull density that starts at the base level and decays "
                     "downwards, zero above the base."),
                    (r"\hat w_\varepsilon=\frac1b\ \ (0\le\tilde z\le b),\quad 0\ \text{otherwise}",
                     "Equation 4.36: a uniform density, one over b, from the surface down to b."),
                    (r"\kappa>0:\ \text{Weibull shape (not Timoshenko's }\kappa\text{ of Ch. 2)};\quad \lambda>0:\ "
                     r"\text{scale, in }D;\quad b>0:\ \text{end, in }D", "Kappa is the Weibull shape parameter: not "
                     "the Timoshenko shear coefficient of Chapter 2! Lambda is the scale, a length in diameters. And "
                     "b is the end of the uniform weight, also in diameters.")],
                   kind="thesis")
        self.header("4.2 What the Weibull weight looks like (L/D = 1)")
        self.tag("illustration")
        ax = weight_axes(x_range=(0, 5, 1), y_range=(0, 1.2, 0.4), x_length=7.0, y_length=3.6,
                         ylab=r"\hat w_\sigma").move_to([-1.2, -0.2, 0])
        A = ax[0]
        self.play(Create(ax), run_time=0.8)
        k1 = A.plot(lambda z: float(w_weibull(z, 1.0, 1.0, 1.0)), x_range=[1.0, 5, 0.01], color=ACCENT,
                    stroke_width=5)
        k2 = A.plot(lambda z: float(w_weibull(z, 2.0, 1.0, 1.0)), x_range=[1.0, 5, 0.01], color=GOLD,
                    stroke_width=5)
        bl = DashedLine(A.c2p(1, 0), A.c2p(1, 1.2), color=MUTED)
        blt = T("base level L/D", size=20, color=MUTED).next_to(A.c2p(1, 1.2), UP, buff=0.1)
        self.play(Create(bl), FadeIn(blt), run_time=0.5)
        l1 = T("κ = 1: plain exponential decay", size=22, color=ACCENT).move_to([4.4, 1.2, 0])
        l2 = T("κ = 2: starts at zero, humps, decays", size=22, color=GOLD).move_to([4.4, 0.5, 0])
        self.say("With kappa equal to one, the Weibull is a plain exponential decay starting at the base: one over "
                 "lambda, times e to the minus depth over lambda. Its average depth below the base is exactly "
                 "lambda.", Create(k1), FadeIn(l1))
        self.say("With kappa bigger than one, it starts at zero, rises to a hump, then decays.", Create(k2),
                 FadeIn(l2))
        self.clear_stage()
        self.header("4.2 And the uniform weight (b may pass the tip)")
        self.tag("illustration")
        ax = weight_axes(x_range=(0, 3, 1), y_range=(0, 0.6, 0.2), x_length=6.4, y_length=3.4,
                         ylab=r"\hat w_\varepsilon").move_to([-1.4, -0.2, 0])
        A = ax[0]
        b = 2.33
        self.play(Create(ax), run_time=0.8)
        box_ = Polygon(A.c2p(0, 0), A.c2p(0, 1 / b), A.c2p(b, 1 / b), A.c2p(b, 0), stroke_color=ACCENT,
                       stroke_width=4, fill_color=ACCENT, fill_opacity=0.25)
        tip = DashedLine(A.c2p(1, 0), A.c2p(1, 0.6), color=RED)
        tt = T("skirt tip, L/D = 1", size=20, color=RED).next_to(A.c2p(1, 0.6), UP, buff=0.1)
        bt = Tex_(r"b=2.33,\ \ \text{height }1/b", size=28, color=ACCENT).next_to(A.c2p(b, 1 / b), UR, buff=0.1)
        self.play(Create(tip), FadeIn(tt), run_time=0.6)
        self.say("The uniform weight gives every depth from the surface down to b the same importance.",
                 DrawBorderThenFill(box_), FadeIn(bt))
        self.say("And notice that b can extend past the skirt tip. Here, for the vertical skirt spring, it reaches "
                 "2.33 diameters, well below the tip at one. Because the soil below the tip also affects the skirt "
                 "springs. Exactly what the naive assumption missed.")
        self.check("A Weibull weight with κ = 1 and λ = 0.5. What is the average depth of the weighted soil below "
                   "the base?",
                   options=["0.25 D", "0.5 D", "1 D", "1.5 D"], correct=1,
                   explanation=["Half a diameter. For kappa one it's an exponential, and an exponential's mean equals "
                                "its scale, lambda."])
        self.recap(["Eq 4.33: G_eq^base = series average below the base, weight w_σ.",
                    "Eq 4.34: G_eq^skirt = parallel average from the surface, weight w_ε.",
                    "Eq 4.35: Weibull ŵ_σ from the base down; κ = 1 is exponential with mean λ.",
                    "Eq 4.36: uniform ŵ_ε = 1/b from 0 to b; b can pass the tip.",
                    "Integrate to 30D below the base."],
                   next_up="Calibrating κ, λ and b.")
