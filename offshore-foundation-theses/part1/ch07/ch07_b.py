"""Part I, Chapter 7 (scenes 5-8): the displacement probe (elastic start, curved path, normality), the load probe
and why it is run in FELA, the single swipe and the hardening argument behind it, and why a swipe can drift
inside the envelope.

Source: guide pp. 108-110 (thesis Section 7.3, Fig. 7.2). The rigid-disc stiffness example is the guide's own
illustration; the toy macro-element paths are our own calculation (ch07_common.ToyFoundation), labelled on screen."""
from ch07_common import *  # noqa: F401,F403


def toy_stage(shift=LEFT * 2.6 + DOWN * 0.3, xl=5.4, yl=4.4, top=1.15):
    ax = load_axes(xr=(0, 1.1, 0.25), yr=(0, top, 0.25), xl=xl, yl=yl).shift(shift)
    env = toy_envelope(ax[0], color=INK, width=4)
    return ax, env


# =====================================================================================
class S05_DisplacementProbe(C7Base):
    SECTION = "7.3 Procedure 1: the displacement probe"

    def construct(self):
        self.hook("You aim straight at the north-east. Why on earth do you end up due north?",
                  ["The displacement probe is the workhorse of the field. Simple, robust, everybody uses it.",
                   "But its load path curves in a way that's hard to predict.",
                   "By the end of this scene you'll be able to say exactly where it ends, and the reason is one of the "
                   "most beautiful ideas in plasticity."])
        self.section("Section 5", "Procedure 1: the displacement probe", "thesis Section 7.3 · Fig. 7.2 · guide pp. 108–109")
        self.header("7.3 · The recipe (guide p. 108)")
        self.tag("thesis")
        rec = bullets(["Start from **zero load**.",
                       "Apply a **displacement increment** in a **prescribed direction** (for example δS_y = δS_z).",
                       "Keep pushing until the loads reach a **steady state**.",
                       "That final load state is **one point** on the failure envelope.",
                       "**Repeat** for many directions to map the whole envelope."], width_chars=62, size=26)
        for i, ln in enumerate(["Here's the recipe. Start from zero load.",
                                "Apply a displacement increment in a prescribed direction, say equal parts down and "
                                "sideways.",
                                "Keep pushing until the loads stop changing: a steady state.",
                                "That final load state is one point on the failure envelope.",
                                "And to map the whole envelope, repeat for many directions."]):
            self.say(ln, FadeIn(rec[i], shift=RIGHT * 0.2))
        good = self.box("thesis", "**Robust**: it converges, and if the displacement is large enough you get a "
                        "**well-defined failure load**.", width_chars=60, size=24).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(good), run_time=0.6)
        self.say("Its big strength: it converges robustly, and if the prescribed displacement is large enough, you "
                 "get a well defined failure load.")
        self.clear_stage()
        self.header("7.3 · Watch a probe (our toy model, illustration)")
        self.tag("illustration")
        ax, env = toy_stage()
        self.play(FadeIn(ax), Create(env), run_time=1.2)
        note = para("Our toy foundation: five elastic, perfectly plastic \"zones\" in parallel, each with its own "
                    "stiffness. Its envelope is the black parabola.", width_chars=34, size=20, color=MUTED
                    ).to_edge(RIGHT, buff=0.4).shift(UP * 1.6)
        self.say("Let's watch one, using the toy model we built for this course. It's a little foundation made of "
                 "five elastic perfectly plastic zones working side by side, each with its own stiffness. Its "
                 "failure envelope is this black parabola, in normalised loads.", FadeIn(note))
        p = toy_probe(np.radians(45))
        path = path_line(ax[0], p, color=ACCENT, width=5)
        dot = Dot(ax[0].c2p(*p[-1]), color=GOLD, radius=0.08)
        self.say("Now a 45 degree probe: equal parts down and sideways. Watch the load path.", Create(path),
                 run_time=4.0)
        self.say("It sets off steeply, bends as the zones start to yield, reaches the envelope, and then just sits "
                 "there, while the displacement keeps on increasing.", FadeIn(dot), Flash(dot, color=GOLD))
        draw = bullets(["**Inefficient**: one run gives **one point**.",
                        "**Unsystematic**: the path is **curved** and **hard to predict**, so you can't choose where "
                        "the point lands."], width_chars=34, size=22).next_to(note, DOWN, buff=0.4).align_to(note, LEFT)
        self.say("And that shows its two drawbacks. It's inefficient: one run, one point.", FadeIn(draw[0]))
        self.say("And it doesn't allow a systematic exploration of the envelope, because the path is curved and hard "
                 "to predict. You choose the direction of movement, not where the point lands.", FadeIn(draw[1]))
        self.clear_stage()
        self.header("7.3 · The elastic start (guide pp. 108–109)")
        self.tag("thesis")
        self.board("Which way does the path leave the origin?",
                   [(r"\delta V=k^e_V\,\delta S_z,\qquad \delta H=k^e_H\,\delta S_y",
                     "While the soil is still elastic, the vertical load increment is the vertical stiffness times the "
                     "vertical displacement increment, and the same for horizontal."),
                    (r"\frac{\delta H}{\delta V}=\frac{k^e_H\,\delta S_y}{k^e_V\,\delta S_z}",
                     "Divide one by the other and you get the direction of the elastic part of the path. That's the "
                     "equation in the thesis."),
                    (r"k^e_H,\ k^e_V:\ \text{elastic stiffnesses (kN/m)};\quad \delta S_y,\ \delta S_z\ \text{(m)}",
                     "k e H and k e V are the elastic horizontal and vertical stiffnesses of the foundation, and delta "
                     "S y and delta S z the displacement increments."),
                    (r"\text{no } V\text{–}H \text{ coupling: pushing left or right must change } V \text{ equally}",
                     "Why no coupling term? By symmetry. Pushing sideways to the left or to the right must change V "
                     "by the same amount, so there can't be a term that's linear in S y in the vertical equation."),
                    (r"\Rightarrow\ \text{the start depends on the stiffness ratio as well as the probe direction}",
                     "So the path leaves the origin in a direction set by the stiffness ratio as well as by the probe "
                     "direction.")],
                   kind="derivation")
        self.header("7.3 · Worked example: a rigid disc (guide p. 109)")
        self.tag("illustration")
        r, rn, ang = probe_start()
        self.board("A 45° probe on the surface footing",
                   [(r"k^e_V\approx\frac{2GD}{1-\nu}=3.92\,GD,\qquad k^e_H\approx\frac{4GD}{2-\nu}=2.65\,GD"
                     r"\quad(\nu=0.49)",
                     "Standard elastic solutions for a rigid disc of diameter D on a half space give k V about 2 G D "
                     "over one minus nu, and k H about 4 G D over two minus nu. With nu equal to 0.49 that's 3.92 G D "
                     "and 2.65 G D."),
                    (rf"\delta S_y=\delta S_z\ \Rightarrow\ \frac{{\delta H}}{{\delta V}}=\frac{{2.65}}{{3.92}}"
                     rf"={r:.2f}",
                     "A 45 degree probe has delta S y equal to delta S z, so the path starts along 2.65 over 3.92, "
                     "which is 0.68."),
                    (rf"\frac{{\delta\tilde H}}{{\delta\tilde V}}=0.68\times\frac{{V_0}}{{H_0}}=0.68\times"
                     rf"\frac{{5.63}}{{1.02}}\approx{rn:.1f}",
                     "But we draw envelopes in normalised loads. Using the surface footing's capacities from Table "
                     "7.1, 5.63 and 1.02, the slope becomes 0.68 times 5.63 over 1.02: about 3.7."),
                    (rf"\arctan 3.7\approx{ang:.0f}^\circ\ \text{{to the }}\tilde V\text{{ axis}}",
                     "That's about 75 degrees to the V tilde axis. So a probe aimed at 45 degrees sets off at 75, "
                     "before plasticity bends it. No wonder the end point is hard to guess!")],
                   kind="worked")
        self.header("7.3 · Where does a probe end? (guide p. 109)")
        self.tag("illustration")
        ax, env = toy_stage()
        self.play(FadeIn(ax), Create(env), run_time=1.0)
        angs = [10, 30, 45, 60, 75, 85]
        cols = [ACCENT, GREEN, GOLD, ORANGE, PURPLE, RED]
        paths, ends = VGroup(), VGroup()
        for a, c in zip(angs, cols):
            q = toy_probe(np.radians(a))
            paths.add(path_line(ax[0], q, color=c, width=3))
            ends.add(Dot(ax[0].c2p(*q[-1]), color=c, radius=0.07))
        leg = VGroup(*[T(f"{a}°", size=20, color=c) for a, c in zip(angs, cols)]).arrange(DOWN, buff=0.12
                                                                                          ).to_edge(RIGHT, buff=1.2)
        self.say("Now six probes, at equally spaced angles from 10 to 85 degrees. Our calculation, with the toy.",
                 LaggedStart(*[Create(pp) for pp in paths], lag_ratio=0.3), FadeIn(leg), run_time=5.0)
        self.say("Look at the end points. Not equally spaced at all! They bunch up. And the shallow probes, 10 and "
                 "30 degrees, both end at the tip, at V tilde equal to one.", FadeIn(ends))
        self.say("Why? To answer that we need one idea: normality.")
        self.clear_stage()
        self.why("Why does a probe end where the envelope's normal points along the probe?",
                 ["At the end the **loads stop changing**.",
                  "So the **elastic** displacements stop changing too (they're set by the loads).",
                  "So **every further increment is plastic**: δS = δSᵖ.",
                  "With **associated flow** (normality), δSᵖ = δλ ∇f with δλ ≥ 0: the plastic increment is "
                  "**normal** to the envelope.",
                  "So the **probe direction is parallel to the outward normal** at the final load point."],
                 kind="BUT WHY?")
        self.header("7.3 · Normality in pictures (guide p. 109)")
        self.tag("illustration")
        ax, env = toy_stage()
        self.play(FadeIn(ax), Create(env), run_time=1.0)
        q = toy_probe(np.radians(60))
        pth = path_line(ax[0], q, color=ORANGE, width=4)
        V, H = q[-1]
        e = Dot(ax[0].c2p(V, H), color=ORANGE, radius=0.08)
        self.play(Create(pth), FadeIn(e), run_time=2.0)
        nn = toy_normal(V)
        # the probe direction drawn in the same (S_z, S_y) sense as the normal, in normalised units
        n_arrow = Arrow(ax[0].c2p(V, H), ax[0].c2p(V + 0.3 * nn[0], H + 0.3 * nn[1]), color=GREEN, buff=0,
                        stroke_width=5)
        n_lab = T("outward normal ∇f", size=22, color=GREEN).next_to(n_arrow.get_end(), UP, buff=0.1)
        self.say("Here's the 60 degree probe and its end point. And here, in green, is the envelope's outward normal "
                 "at that point.", GrowArrow(n_arrow), FadeIn(n_lab))
        self.say("Normality says the plastic displacement increment points along this normal. At the steady state "
                 "all the movement is plastic, so the direction you're pushing must be this normal direction.")
        cap = para("(Strictly, normality holds in the space of displacements paired with the loads; with stiffnesses "
                   "on different scales, the arrow is drawn here as the gradient of the toy envelope.)",
                   width_chars=38, size=18, color=MUTED).to_edge(RIGHT, buff=0.3).shift(DOWN * 1.5)
        self.play(FadeIn(cap), run_time=0.5)
        tip = Dot(ax[0].c2p(1, 0), color=RED, radius=0.09)
        fan = VGroup(*[Arrow(ax[0].c2p(1, 0), ax[0].c2p(1 + 0.25 * np.cos(t), 0.25 * np.sin(t)), buff=0,
                             color=RED, stroke_width=3, max_tip_length_to_length_ratio=0.25)
                       for t in np.radians(np.linspace(0, 75, 6))])
        self.say("And at a corner, like the tip at V tilde equal to one, there isn't one normal but a whole fan of "
                 "them. So a whole fan of probe directions ends at the same point.", FadeIn(tip), Create(fan),
                 run_time=2.0)
        self.say("Which is why equally spaced probe directions don't give equally spaced points. That's the thesis's "
                 "caption of Figure 7.2, in pictures: the path ends where the envelope's gradient is codirectional "
                 "with the probe direction.")
        self.clear_stage()
        self.check("Two probes, at 5° and at 20° from the S_z axis, both end at the vertical tip of an envelope. Is "
                   "something wrong?",
                   options=["Yes, they must end at different points", "No: at a corner a fan of normals exists",
                            "Yes, the mesh is too coarse", "No: probes always end at V₀"], correct=1,
                   explanation=["At a corner the envelope has a fan of outward normals, so every probe direction "
                                "inside that fan ends at the corner (guide p. 109)."])
        self.recap(["Displacement probe: from zero load, push in one direction until the load is steady; one point.",
                    "Robust, but inefficient and unsystematic: the path is curved.",
                    "Elastic start: δH/δV = k_H δS_y / (k_V δS_z); a 45° probe on the disc starts at about 75° "
                    "in normalised loads.",
                    "It ends where the outward normal is parallel to the probe direction (normality); at a corner, a "
                    "fan of directions ends at one point."],
                   next_up="The second runner: the load probe.")


# =====================================================================================
class S06_LoadProbe(C7Base):
    SECTION = "7.3 Procedure 2: the load probe"

    def construct(self):
        self.hook("Ask a computer for a load the foundation can't carry. What does it say?",
                  ["A load probe sounds like the obvious way: choose the load direction, and increase it until it "
                   "fails.",
                   "Its path is a perfectly straight line. You get exactly the point you asked for.",
                   "So why isn't everyone doing it? Because of what happens when you ask for too much."])
        self.section("Section 6", "Procedure 2: the load probe", "thesis Section 7.3 · Fig. 7.2 · guide p. 109")
        self.header("7.3 · The recipe (guide p. 109)")
        self.tag("thesis")
        ax, env = toy_stage()
        self.play(FadeIn(ax), Create(env), run_time=1.0)
        rays = VGroup()
        for t in np.radians(np.linspace(0, 72, 9)):
            # where the straight load path meets the toy envelope
            if np.isclose(t, np.pi / 2):
                V, H = 0.0, 0.0
            else:
                k = np.tan(t)
                V = 1 - k / 4 if k < 4 else 0.0
                H = k * V
            rays.add(VGroup(Line(ax[0].c2p(0, 0), ax[0].c2p(V, H), color=ACCENT, stroke_width=3),
                            Dot(ax[0].c2p(V, H), color=GOLD, radius=0.06)))
        txt = bullets(["Apply loads in a **fixed ratio**.", "Increase them **until failure**.",
                       "The path is a **straight line** from the origin."], width_chars=28, size=22
                      ).to_edge(RIGHT, buff=0.5).shift(UP * 1.0)
        self.say("Here's the recipe. Apply the load components in a fixed ratio, and increase them until failure.",
                 FadeIn(txt[0]), FadeIn(txt[1]))
        self.say("So each path is a straight line from the origin, until it meets the envelope. Nine "
                 "load directions, nine points, exactly where you aimed.", LaggedStart(*[Create(r) for r in rays],
                                                                                       lag_ratio=0.2),
                 FadeIn(txt[2]), run_time=4.0)
        self.say("That's the key advantage: the chosen direction is followed exactly, so the envelope can be mapped "
                 "systematically. Compare that with the bunched up displacement probes we just saw.")
        self.clear_stage()
        self.header("7.3 · Why not run it in FEA? (guide p. 109)")
        self.tag("background")
        ax2 = load_axes(xr=(0, 1.0, 0.25), yr=(0, 1.3, 0.5), xl=6.0, yl=3.8, xlab=r"\text{displacement}",
                        ylab=r"\text{load}", numbers=False).shift(LEFT * 2.0 + DOWN * 0.3)
        self.play(FadeIn(ax2), run_time=0.6)
        crv = ax2[0].plot(lambda x: 1 - np.exp(-6 * x), x_range=[0, 1.0, 0.01], color=ACCENT, stroke_width=4)
        self.play(Create(crv), run_time=1.2)
        good = DashedLine(ax2[0].c2p(0, 0.7), ax2[0].c2p(1, 0.7), color=GREEN)
        gd = Dot(ax2[0].c2p(-np.log(0.3) / 6, 0.7), color=GREEN)
        self.say("In F E A you'd prescribe a load and ask for the displacement that balances it. Prescribe 70 percent "
                 "of the capacity: the green line meets the curve, equilibrium exists, the solver finds it.",
                 Create(good), FadeIn(gd))
        bad = DashedLine(ax2[0].c2p(0, 1.15), ax2[0].c2p(1, 1.15), color=RED)
        bx = Cross(scale_factor=0.2, stroke_color=RED).move_to(ax2[0].c2p(0.85, 1.15))
        self.say("But prescribe more than the capacity, the red line, and it never meets the curve. No equilibrium "
                 "state exists, so there's nothing for the solver to find. It fails to converge.",
                 Create(bad), FadeIn(bx))
        tg = TangentLine(crv, alpha=0.9, length=2.0, color=GOLD)
        self.say("And even just below the capacity it struggles: near the failure load the foundation's tangent "
                 "stiffness falls towards zero, the curve goes flat, and the solver needs tiny steps.", Create(tg))
        side = bullets(["**trial and error**, or", "a **careful approach** to the envelope"], width_chars=26,
                       size=22).to_edge(RIGHT, buff=0.5)
        self.say("So in F E A, finding the largest load that still converges needs trial and error, or a very careful "
                 "approach to the envelope. Slow and awkward.", FadeIn(side))
        self.clear_stage()
        self.header("7.3 · So run it in FELA (guide p. 109, thesis Fig. 7.2)")
        self.tag("thesis")
        ax, env = toy_stage()
        self.play(FadeIn(ax), run_time=0.6)
        lo = VMobject(color=ACCENT, stroke_width=3).set_points_smoothly(
            [ax[0].c2p(0.96 * v, 0.96 * float(env_H(v))) for v in np.linspace(0, 1, 100)])
        hi = VMobject(color=GOLD, stroke_width=3).set_points_smoothly(
            [ax[0].c2p(1.04 * v, 1.04 * float(env_H(v))) for v in np.linspace(0, 1, 100)])
        mid = toy_envelope(ax[0], color=INK, width=2)
        k = np.tan(np.radians(60))
        V = 1 - k / 4
        ray = Line(ax[0].c2p(0, 0), ax[0].c2p(1.04 * V, 1.04 * k * V), color=WHITE, stroke_width=3)
        lab = VGroup(T("UB", size=22, color=GOLD), T("average", size=22, color=INK), T("LB", size=22, color=ACCENT)
                     ).arrange(DOWN, buff=0.15).to_edge(RIGHT, buff=1.5)
        self.say("F E L A doesn't suffer from any of this: it computes the collapse load directly, for whatever load "
                 "direction you give it. So all the load probes in this chapter are run in F E L A.",
                 Create(ray), run_time=1.5)
        self.say("And every probe gives two numbers: a lower bound and an upper bound that rigorously bracket the "
                 "failure load, plus their average.", Create(lo), Create(hi), Create(mid), FadeIn(lab))
        self.say("Join them up and you get a band. Thesis Figure 7.2 marks the lower bound, the upper bound, their "
                 "average and the bound difference. The true envelope lies inside the band. That band is our "
                 "referee for the whole chapter.")
        self.clear_stage()
        self.check("Why does an FEA load probe fail to converge when the prescribed load exceeds the capacity?",
                   options=["The mesh is too coarse", "No equilibrium state exists beyond the capacity",
                            "The elastic stiffness is too high", "FEA can't apply loads"], correct=1,
                   explanation=["Beyond the failure load there is no displacement that balances the load, so the "
                                "equation solver has nothing to find; near it, the tangent stiffness tends to zero "
                                "(guide p. 109)."])
        self.recap(["Load probe: loads in a fixed ratio, increased until failure; a straight path.",
                    "Advantage: the chosen direction is followed exactly, so the envelope is mapped systematically.",
                    "In FEA it's awkward: no convergence beyond capacity, tangent stiffness → 0 near it.",
                    "So it's run in FELA, whose LB and UB rigorously bracket each failure load."],
                   next_up="The third runner: the single swipe, a classic with a catch.")


# =====================================================================================
class S07_SingleSwipe(C7Base):
    SECTION = "7.3 Procedure 3: the single (side)swipe"

    def construct(self):
        self.hook("Push down until it fails, then slide sideways. Do you stay on the edge?",
                  ["The swipe test is a beautiful idea from the lab.",
                   "Instead of one point per test, it promises a whole curve in one go.",
                   "But it rests on one assumption. And we're going to test that assumption."])
        self.section("Section 7", "Procedure 3: the single swipe", "thesis Section 7.3 · guide pp. 109–110")
        self.header("7.3 · Where it comes from (guide p. 109)")
        self.tag("thesis")
        hist = bullets(["**Tan (1990)**: the **sideswipe** test, to find the VH envelope of a surface footing in "
                        "**physical experiments**.",
                        "Push the foundation **vertically** to a prescribed embedment,",
                        "then **hold** the vertical displacement constant and **swipe** horizontally.",
                        "Generalised to VHM by **Martin (1994)**, **Gottardi et al. (1999)** and others; numerical "
                        "studies (**Bransby & Randolph 1998**; **Gourvenec & Randolph 2003**) used it in many load "
                        "spaces."], width_chars=64, size=24)
        for i, ln in enumerate(["The sideswipe test was introduced by Tan in 1990, to find the V H envelope of a surface "
                                "footing in physical experiments.",
                                "First, push the foundation vertically to a prescribed embedment.",
                                "Then hold the vertical displacement constant, and swipe it horizontally.",
                                "Martin in 1994 and Gottardi and colleagues in 1999 generalised it to V H M, and "
                                "numerical studies, like Bransby and Randolph, and Gourvenec and Randolph, used it in "
                                "many load spaces."]):
            self.say(ln, FadeIn(hist[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("7.3 · Two probes in a row (guide p. 109)")
        self.tag("illustration")
        gr = ground7(width=5.0, top=-0.8, depth=2.4, x0=-3.6)
        f = footing_mini(D=1.8, top_y=-0.8).shift(LEFT * 3.6)
        self.play(FadeIn(gr), FadeIn(f), run_time=0.6)
        self.say("Numerically, it's really two displacement probes in a row. Phase one: a displacement in one degree "
                 "of freedom.", f.animate.shift(DOWN * 0.35), run_time=1.5)
        self.say("Phase two: a displacement in another degree of freedom, while the first one is held fixed.",
                 f.animate.shift(RIGHT * 0.6), run_time=1.5)
        ax, env = toy_stage(shift=RIGHT * 2.6 + DOWN * 0.3, xl=5.0, yl=4.2)
        self.play(FadeIn(ax), Create(env), run_time=1.0)
        path, k = toy_swipe(1)
        p1 = path_line(ax[0], path[:k], color=ACCENT, width=5)
        p2 = path_line(ax[0], path[k - 1:], color=RED, width=5)
        self.say("In load space, phase one runs up the V axis to the tip of the envelope.", Create(p1), run_time=2.0)
        self.say("And phase two, the swipe, is supposed to slide along the envelope, so that every state along the "
                 "way is a failure load. One test, a whole curve.", Create(p2), run_time=4.0)
        self.say("Except, in our toy, look. The red swipe path sags below the envelope before it climbs back to the "
                 "top. Those states in the middle are not failure loads at all.")
        g = max_gap(1)
        gl = MathTex(rf"\text{{biggest drop below the envelope}}\approx{g:.2f}\ \text{{in }}\tilde H",
                     font_size=28, color=RED).to_edge(DOWN, buff=0.4)
        self.say(f"The biggest drop is about {g:.2f} in H tilde, our calculation. That's {100 * g:.0f} percent of the "
                 "horizontal capacity, simply missing from the curve.", FadeIn(gl))
        self.clear_stage()
        self.header("7.3 · The assumption behind it (guide pp. 109–110)")
        self.tag("thesis")
        asm = self.box("thesis", "The swipe test rests on **one assumption**: that the swipe phase produces a load path "
                       "**close to the failure envelope**. It comes from analogies with **hardening plasticity** "
                       "applied to soils (Tan 1990; Martin 1994).", width_chars=62, size=25).shift(UP * 1.2)
        self.play(FadeIn(asm), run_time=0.8)
        self.say("The test rests on one assumption: that the swipe phase produces a load path close to the failure "
                 "envelope. And that assumption comes from analogies with hardening plasticity applied to soils.")
        bg = self.box("background", "In a hardening model whose yield surface **grows with plastic vertical "
                      "displacement**, holding the **total** vertical displacement fixed keeps the **plastic** "
                      "vertical displacement almost fixed, because the elastic part is small. So the yield surface "
                      "hardly changes size, and the swipe should trace it.", width_chars=62, size=23
                      ).next_to(asm, DOWN, buff=0.4)
        self.play(FadeIn(bg), run_time=0.8)
        self.say("Here's the reasoning. Imagine a hardening model whose yield surface grows with the plastic vertical "
                 "displacement: push down further, the surface gets bigger.")
        self.say("During the swipe you hold the total vertical displacement fixed. The elastic part is tiny, so the "
                 "plastic part is almost fixed too. So the yield surface hardly changes size, and the swipe should "
                 "trace it. Neat!")
        self.clear_stage()
        bad = self.box("caution", "Unfortunately, in **numerical** studies the swipe path **can fall well inside** "
                       "the envelope (Bransby & Randolph 1998).", width_chars=60, size=26)
        self.play(FadeIn(bad), run_time=0.8)
        self.say("Unfortunately, in numerical studies the swipe path can fall well inside the envelope. Bransby and "
                 "Randolph saw it in 1998. So the neat reasoning is missing something.")
        self.clear_stage()
        self.check("In a single swipe on the VH plane, what is held constant during the swipe phase?",
                   options=["The vertical load V", "The vertical displacement S_z", "The horizontal load H",
                            "The ratio H/V"], correct=1,
                   explanation=["The swipe is displacement-controlled: S_z is held fixed while S_y increases, and the "
                                "loads are read off (guide p. 109)."])
        self.recap(["Single swipe (Tan 1990): push vertically, then hold S_z and swipe horizontally.",
                    "Numerically: two displacement probes in a row; every swipe state is read as a failure load.",
                    "Assumption: the swipe path stays close to the envelope (hardening analogy).",
                    "Reality (Bransby & Randolph 1998): the path can fall well inside the envelope."],
                   next_up="So why does it drift inside? Two conflicting explanations, and a third way to see it.")


# =====================================================================================
class S08_WhyDrift(C7Base):
    SECTION = "7.3 Why can a swipe drift inside the envelope?"

    def construct(self):
        self.hook("Two research groups looked at the same problem and gave opposite explanations. Who's right?",
                  ["This is a proper detective story.",
                   "The single swipe sags inside the envelope, and the literature can't agree why.",
                   "We'll look at both explanations, then at a way of seeing it that the guide works out, and then we'll "
                   "watch it happen in our toy."])
        self.section("Section 8", "Why can a swipe drift inside?", "thesis Section 7.3 · guide p. 110")
        self.header("7.3 · Two explanations that conflict (guide p. 110)")
        self.tag("thesis")
        tc = self.box("thesis", "**Taiebat & Carter (2010)**, Tresca soil: the path moves inside when the **elastic** "
                      "displacement in the first DoF is **bigger** than the corresponding **plastic** displacement "
                      "during the swipe.", width_chars=60, size=24).shift(UP * 1.4)
        br = self.box("thesis", "**Bransby & Randolph (1998)**, **Gourvenec & Randolph (2003)**: with no extra "
                      "displacement in the first DoF, the elastic and plastic parts are **equal and opposite**, "
                      "δSᵉ_z + δSᵖ_z = 0. **Yet the path still moves inside.**", width_chars=60, size=24
                      ).next_to(tc, DOWN, buff=0.4)
        self.play(FadeIn(tc), run_time=0.8)
        self.say("Explanation one, Taiebat and Carter, 2010, for Tresca soil. The path moves inside the envelope when "
                 "the elastic displacement in the first degree of freedom is bigger than the corresponding plastic "
                 "displacement during the swipe.")
        self.play(FadeIn(br), run_time=0.8)
        self.say("Explanation two, Bransby and Randolph, and Gourvenec and Randolph. They point out that, because no "
                 "additional displacement is allowed in the first degree of freedom during the swipe, the elastic "
                 "displacement there is equal in size and opposite in sign to the plastic displacement. They add up "
                 "to zero.")
        self.say("And yet, the path still moves inside. So the two explanations pull in different directions. The "
                 "thesis leaves it there.")
        self.clear_stage()
        self.header("7.3 · Probes forget, swipes remember (guide p. 110)")
        self.tag("interpretation")
        rows = table([["Procedure", "Which states it uses", "Depends on history?"],
                      ["Displacement probe", "only the final, steady state", "no"],
                      ["Load probe (FELA)", "no history at all", "no"],
                      ["Swipe", "every intermediate state", "yes"]], [3.6, 5.0, 3.4], size=22)
        self.play(FadeIn(rows), run_time=0.8)
        self.say("Here's the way the guide works it out. A probe only uses its final, steady state, and F E L A has no "
                 "history at all.")
        self.say("But a swipe reads every intermediate state as a failure load. So its result depends on the history "
                 "of the analysis. The path matters.")
        self.clear_stage()
        self.board("When does an increment keep you on the surface? (worked here)",
                   [(r"\vec n^{\top}\mathbf K\,\delta\vec S>0\ \Rightarrow\ \text{plastic loading: stays on the surface}",
                     "Take an idealised single surface, perfectly plastic model with elastic stiffness K. From a point "
                     "on the surface, push with an increment delta S. If n transpose K delta S is positive, the elastic "
                     "trial load points outwards, so the material loads plastically and stays on the surface."),
                    (r"\vec n^{\top}\mathbf K\,\delta\vec S<0\ \Rightarrow\ \text{elastic unloading: moves inside}",
                     "If it's negative, the trial load points inwards: the material unloads elastically and the state "
                     "moves inside."),
                    (r"\text{end of a vertical push: }\vec n\parallel V;\quad \text{swipe }\delta\vec S\parallel S_y",
                     "At the end of a vertical push, the normal points along V. And an abrupt 90 degree swipe pushes "
                     "purely along S y."),
                    (r"\vec n^{\top}\mathbf K\,\delta\vec S=k_V\cdot 0=0\quad\text{: exactly the borderline}",
                     "So n transpose K delta S is exactly zero: the borderline between loading and unloading. A knife "
                     "edge."),
                    (r"\text{turn by a small }\psi:\ \ \vec n^{\top}\mathbf K\,\delta\vec S\propto k_V\cos\psi>0",
                     "Now turn by only a small angle psi instead. You keep a component cos psi of the movement along "
                     "the old direction, so the soil keeps loading plastically, and the mechanism can evolve smoothly.")],
                   kind="derivation")
        self.header("7.3 · In a real continuum (guide p. 110)")
        self.tag("interpretation")
        cont = bullets(["Yielding is **spread over a zone** of soil, not at one point.",
                        "The **old collapse mechanism** doesn't fit the **new direction** of movement.",
                        "So **parts of the plastic zone unload elastically** while a new mechanism forms,",
                        "and the **global load drops inside** the envelope."], width_chars=60, size=26)
        for i, ln in enumerate(["In a real continuum the knife edge tips the wrong way. Yielding is spread over a whole "
                                "zone of soil.",
                                "When the direction of movement suddenly turns, the old collapse mechanism doesn't fit "
                                "it.",
                                "So parts of the plastic zone unload elastically while a new mechanism forms,",
                                "and the global load drops inside the envelope. That's the sag."]):
            self.say(ln, FadeIn(cont[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("7.3 · Our toy shows the same thing (our calculation)")
        self.tag("illustration")
        ax, env = toy_stage(shift=LEFT * 3.2 + DOWN * 0.3, xl=5.0, yl=4.2)
        self.play(FadeIn(ax), Create(env), run_time=0.8)
        M = ToyFoundation()
        M.push(0.0, 1.0, 200)
        M.push(np.pi / 2, 0.0032, 64)  # a short way into the swipe, where the sag is deepest
        P = M.P.copy()
        tot = P.sum(0)
        dots = VGroup(*[Dot(ax[0].c2p(*(P[j] / M.c[j])), color=c, radius=0.07)
                        for j, c in enumerate([ACCENT, GREEN, GOLD, ORANGE, PURPLE])])
        td = Dot(ax[0].c2p(*tot), color=RED, radius=0.09)
        tl = T("total load", size=22, color=RED).next_to(td, DOWN, buff=0.15)
        self.say("Here's why our toy sags. It's five zones in parallel. Each zone's own load, divided by its own "
                 "capacity, has to lie on or inside the same parabola.")
        self.say("Just after the swipe starts, here they are, the coloured dots. Our calculation. Because the zones "
                 "have different stiffness ratios, they sit at different places on the parabola.", FadeIn(dots))
        self.say("And the total load is a weighted average of those points. The average of points spread along a "
                 "curve that bulges outwards lies strictly inside it.", FadeIn(td), FadeIn(tl))
        side = bullets(["Zones **together** on the envelope → total **on** it.",
                        "Zones **scattered** along it → total **inside** (convexity).",
                        "An abrupt turn **scatters** them; small turns keep them **together**."],
                       width_chars=34, size=22).to_edge(RIGHT, buff=0.4)
        self.say("So the total is on the envelope only when all the zones sit at the same point, with the same "
                 "normal. An abrupt turn scatters them. Small turns keep them together.", FadeIn(side))
        self.say("Real soil isn't five zones, it's millions of little bits, but the picture is the same: spread out "
                 "yielding, plus an abrupt change of direction, equals a sag.")
        self.clear_stage()
        self.why("So which of the two published explanations is right?",
                 ["Both describe **real features**: elastic and plastic parts do cancel in the first DoF, and the size "
                  "of the elastic part matters.",
                  "Neither, alone, says **why the global load falls inside**.",
                  "The picture worked here: **abrupt turns** make parts of a **spread-out** plastic zone **unload**, "
                  "and a sum of scattered states lies **inside** a convex envelope.",
                  "And it points straight at the **cure**: **turn gradually**. That's the next runner."],
                 kind="BUT WHY?")
        self.check("At the end of a vertical push, the outward normal points along V. A swipe turns the push direction "
                   "by ψ. Which ψ makes nᵀK δS exactly zero?",
                   options=["ψ = 0°", "ψ = 11.25°", "ψ = 45°", "ψ = 90°"], correct=3,
                   explanation=["nᵀK δS ∝ k_V cos ψ, which is zero at ψ = 90°: the abrupt single swipe sits exactly on "
                                "the borderline between plastic loading and elastic unloading (guide p. 110)."])
        self.recap(["Taiebat & Carter (2010): drift when the elastic part exceeds the plastic part in the first DoF.",
                    "Bransby & Randolph: elastic and plastic parts cancel (δSᵉ_z + δSᵖ_z = 0), yet the path still drifts.",
                    "Worked here: swipes read every intermediate state, so history matters; a 90° turn gives nᵀK δS = 0.",
                    "Spread-out yielding + abrupt turn → parts unload → the load drops inside. Cure: turn gradually."],
                   next_up="The fourth runner, the sequential swipe, and Equation 7.1.")
