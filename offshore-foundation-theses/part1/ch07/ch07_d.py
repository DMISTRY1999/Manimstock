"""Part I, Chapter 7 (scenes 13-17): uniaxial capacities (Table 7.1), combined VH, VM, HM and VHM results
(Figs 7.7-7.12), computing time (Table 7.2), the verdict (Section 7.6), and the chapter summary with questions.

Source: guide pp. 113-117 (thesis Sections 7.5-7.6). Ratios, bound gaps and skirt gains are worked here from the
thesis's numbers (ch07_common); the tilted HM envelope and the swipe sketches are illustrations, labelled on screen."""
from ch07_common import *  # noqa: F401,F403


def range_bar(ax, x, lo, hi, color=ACCENT, w=0.36):
    return Rectangle(width=w, height=ax.y_axis.unit_size * (hi - lo), fill_color=color, fill_opacity=0.35,
                     stroke_color=color, stroke_width=2).move_to(ax.c2p(x, (lo + hi) / 2))


# =====================================================================================
class S13_Uniaxial(C7Base):
    SECTION = "7.5 Results: pure V, H and M (Table 7.1)"

    def construct(self):
        self.hook("One number in this table sits outside the referee's bracket. Is the computer wrong?",
                  ["Time for results! First the simplest case: one load at a time.",
                   "In one dimension, probing and swiping are the same thing, so there's one F E A row per foundation.",
                   "And there's a tiny mystery in the table. See if you can spot it."])
        self.section("Section 13", "Results: pure V, H and M", "thesis Section 7.5 · Table 7.1 · guide pp. 113–114")
        self.header("7.5 · Thesis Table 7.1 (guide p. 114)")
        self.tag("thesis")
        rows = [["Foundation, method", "V₀/(A sᵤ)", "H₀/(A sᵤ)", "M₀/(A D sᵤ)"]]
        for f, m, v, h, mm in TABLE_71:
            rows.append([f"{f}, {m}", f"{v:.2f}", f"{h:.2f}", f"{mm:.3g}" if mm < 1 else f"{mm:.2f}"])
        tb = table(rows, [5.2, 2.0, 2.0, 2.4], size=20)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Here's Table 7.1. A is pi D squared over four, the base area, so every capacity is per unit base "
                 "area and per unit strength. For each foundation there's the F E A value, then the F E L A lower "
                 "bound, upper bound and their average.")
        self.say("The surface footing carries about 5.6 in V, one in H and 0.7 in M. The caisson carries about 13 in "
                 "V, 5.9 in H and 3.6 in M.")
        self.clear_stage()
        self.header("7.5 · FEA against the FELA bracket (worked here)")
        self.tag("worked")
        names = ["V₀", "H₀", "M₀"]
        for found, shift in (("Surface", LEFT * 3.4), ("Caisson", RIGHT * 3.4)):
            lb, ub, av = t71(found, "load probe LB"), t71(found, "load probe UB"), t71(found, "load probe average")
            fe = t71(found, "displacement probe")
            g = VGroup()
            for j in range(3):
                ax = Axes(x_range=(0, 1, 1), y_range=(0.8, 1.2, 0.1), x_length=1.2, y_length=3.6,
                          axis_config=dict(color=MUTED, stroke_width=1.5, include_tip=False),
                          x_axis_config=dict(include_ticks=False), y_axis_config=dict(include_numbers=j == 0,
                                                                                      font_size=16))
                ax.shift(shift + RIGHT * (j - 1) * 1.7 + DOWN * 0.4)
                bar = range_bar(ax, 0.5, lb[j] / av[j], ub[j] / av[j])
                d = Dot(ax.c2p(0.5, fe[j] / av[j]), color=GOLD, radius=0.08)
                nm = T(names[j], size=22, color=INK).next_to(ax, DOWN, buff=0.15)
                g.add(VGroup(ax, bar, d, nm))
            ttl = T(found + (" footing" if found == "Surface" else ""), size=26, color=INK, weight=BOLD
                    ).next_to(g, UP, buff=0.3)
            self.play(FadeIn(g), FadeIn(ttl), run_time=1.0)
        key = VGroup(T("blue box: FELA bracket, LB to UB", size=20, color=ACCENT),
                     T("gold dot: FEA", size=20, color=GOLD), T("all divided by the FELA average", size=20,
                                                                 color=MUTED)
                     ).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(key), run_time=0.5)
        fs, fc = fea_vs_fela("Surface"), fea_vs_fela("Caisson")
        self.say("Let's picture it. Each blue box is the F E L A bracket, from lower to upper bound, everything divided "
                 "by the F E L A average. Each gold dot is the F E A value.")
        self.say("Almost every gold dot sits inside its box, within 0.2 to 3.3 percent of the F E L A average. "
                 "Except one. The surface footing's H nought: 1.02, against a bracket that has shrunk to a single "
                 "line at exactly 1.00. A two percent overshoot.")
        self.clear_stage()
        self.why("Why do the surface footing's H₀ bounds meet at exactly 1.00?",
                 ["Pure H on a **surface** footing: it simply **slides** along the soil surface.",
                  "Sliding mobilises the full strength **sᵤ** over the **whole base area A**.",
                  "So **H₀ = A sᵤ exactly**: H₀/(A sᵤ) = **1**, and both bounds find it.",
                  "FEA's **1.02** is then a **2% overshoot**, a small discretisation error, not a crack in the method."],
                 kind="BUT WHY?")
        self.header("7.5 · Comparing with exact solutions (guide p. 114)")
        self.tag("thesis")
        ex = table([["Surface footing, V₀/(A sᵤ)", "Value", "Note"],
                    ["FEA (this thesis)", "5.63", "von Mises"],
                    ["Shield (1955), smooth", "5.69", "exact, Tresca soil"],
                    ["Eason & Shield (1960), rough", "6.05", "exact, Tresca soil"]], [5.4, 1.6, 3.8], size=22)
        self.play(FadeIn(ex), run_time=0.8)
        self.say("And the surface footing's V nought of 5.63 compares well with the exact solutions, albeit for "
                 "Tresca soil: 5.69 for a smooth footing, from Shield in 1955, and 6.05 for a rough one, from Eason "
                 "and Shield in 1960.")
        self.say("For a circle, unlike the strip, von Mises and Tresca don't give identical answers, so close is "
                 "exactly what we'd expect.")
        self.clear_stage()
        bs, bc = bound_gaps("Surface"), bound_gaps("Caisson")
        self.board("Bound gaps: (UB − LB) / average (worked here)",
                   [(rf"\text{{surface: }}V:\ \frac{{5.77-5.45}}{{5.61}}={100 * bs[0]:.1f}\%,\quad "
                     rf"M:\ \frac{{0.715-0.667}}{{0.691}}={100 * bs[2]:.1f}\%",
                     "How tight is the referee? For the surface footing, the gap between the bounds, divided by their "
                     "average, is 5.7 percent for V and 6.9 percent for M."),
                    (rf"\text{{caisson: }}V:\ {100 * bc[0]:.1f}\%,\quad H:\ {100 * bc[1]:.1f}\%,\quad "
                     rf"M:\ {100 * bc[2]:.1f}\%",
                     "For the caisson, 8.9, 12.9 and 16.4 percent."),
                    (r"\text{wider for the caisson: its mesh was refined only once}",
                     "Wider, because the caisson's F E L A mesh was refined only once. More refinement, tighter "
                     "bracket.")],
                   kind="worked")
        gn = skirt_gain()
        self.board("What the skirt buys (worked here, FELA averages)",
                   [(rf"\frac{{V_0^{{caisson}}}}{{V_0^{{surface}}}}=\frac{{13.10}}{{5.61}}={gn[0]:.1f},\quad"
                     rf"\frac{{H_0^{{c}}}}{{H_0^{{s}}}}=\frac{{5.90}}{{1.00}}={gn[1]:.1f},\quad"
                     rf"\frac{{M_0^{{c}}}}{{M_0^{{s}}}}=\frac{{3.66}}{{0.691}}={gn[2]:.1f}",
                     "And the table shows what the skirt buys. Per unit base area, the caisson carries about 2.3 times "
                     "the surface footing's vertical capacity, 5.9 times its horizontal capacity and 5.3 times its "
                     "moment capacity."),
                    (r"\text{skirts push the failure mechanism about one diameter deep}",
                     "Why so much? The skirts push the failure mechanism one diameter deep, into much more soil. And H "
                     "and M gain the most, because a surface footing resists those only by sliding or tipping on its "
                     "base.")],
                   kind="worked")
        self.check("In Table 7.1, which FEA value lies outside the FELA bounds?",
                   options=["Caisson M₀", "Surface V₀", "Surface H₀ = 1.02", "Caisson V₀"], correct=2,
                   explanation=["Surface H₀/(A sᵤ) = 1.02 against LB = UB = 1.00: sliding mobilises sᵤ over the whole "
                                "base, so the exact value is A sᵤ (guide p. 117, question 5)."])
        self.recap(["Table 7.1: FEA within the FELA bounds, except surface H₀ (1.02 vs exactly 1.00).",
                    "Elsewhere FEA is within 0.2–3.3% of the FELA averages; surface V₀ = 5.63 vs exact 5.69 / 6.05 "
                    "(Tresca).",
                    "Bound gaps: surface 5.7% (V), 6.9% (M); caisson 8.9%, 12.9%, 16.4%.",
                    "Skirt gain per unit area: about 2.3 (V), 5.9 (H), 5.3 (M)."],
                   next_up="Combined loading: where the single swipe gets found out.")


# =====================================================================================
class S14_Combined(C7Base):
    SECTION = "7.5 Results: combined VH, VM, HM and VHM loading (Figs 7.7-7.12)"

    def construct(self):
        self.hook("You push into the top-right quadrant. The load lands in the top-left. Is that a bug?",
                  ["Now loads in combination, where the procedures really differ.",
                   "We'll meet a strange quadrant puzzle, then the head to head results.",
                   "Spoiler: one runner keeps falling short."])
        self.section("Section 14", "Results: combined loading", "thesis Section 7.5 · Figs 7.7–7.12 · guide pp. 114–115")
        self.header("7.5 · The quadrant puzzle (thesis Fig. 7.7, guide p. 114)")
        self.tag("illustration")
        ax = load_axes(xr=(-1.3, 1.3, 0.5), yr=(-1.3, 1.3, 0.5), xl=5.2, yl=5.2, xlab=r"\tilde H", ylab=r"\tilde M",
                       numbers=False).shift(LEFT * 3.0 + DOWN * 0.2)
        self.play(FadeIn(ax), run_time=0.6)
        c = 0.8
        t = np.linspace(0, 2 * PI, 400, endpoint=False)
        # ellipse h^2 + m^2 + 2 c h m = 1, parametrised in its principal axes
        a1, a2 = 1 / np.sqrt(1 + c), 1 / np.sqrt(1 - c)
        u, w = a1 * np.cos(t), a2 * np.sin(t)
        h, m = (u - w) / np.sqrt(2), (u + w) / np.sqrt(2)
        scale = 1.0 / max(np.abs(h).max(), np.abs(m).max())
        h, m = h * scale, m * scale
        nM = m + c * h  # M-component of the gradient (up to a factor)
        ell = VMobject(color=INK, stroke_width=3).set_points_smoothly([ax[0].c2p(a, b) for a, b in zip(h, m)] +
                                                                    [ax[0].c2p(h[0], m[0])])
        self.say("Here's a tilted H M envelope, an illustration. It's tilted because H and M interact: a sideways push "
                 "at the base also makes the foundation want to rotate.", Create(ell), run_time=1.5)
        n = len(t)
        start = next(i for i in range(n) if nM[i] >= 0 > nM[i - 1])  # where the gold arc begins
        idx = []
        for k in range(n):
            i = (start + k) % n
            if nM[i] < 0:
                break
            idx.append(i)
        arc = VMobject(color=GOLD, stroke_width=7).set_points_smoothly([ax[0].c2p(h[i], m[i]) for i in idx])
        self.say("Probes with D theta x greater than or equal to zero push into the top half of displacement space. "
                 "By normality, each one ends where the envelope's normal points that way. Those end points are the "
                 "gold arc.", Create(arc), run_time=2.5)
        q = VGroup(T("II", size=26, color=MUTED).move_to(ax[0].c2p(-0.9, 0.9)),
                   T("I", size=26, color=MUTED).move_to(ax[0].c2p(0.9, 0.9)),
                   T("IV", size=26, color=MUTED).move_to(ax[0].c2p(0.9, -0.9)),
                   T("III", size=26, color=MUTED).move_to(ax[0].c2p(-0.9, -0.9)))
        self.play(FadeIn(q), run_time=0.5)
        side = bullets(["Probes from **one half** of displacement space (DΘ_x ≥ 0)",
                        "end in **three quadrants** of load space (I, II and IV here).",
                        "By normality, the probe direction is the **normal**, and on a **tilted** envelope the normal "
                        "can point into a different quadrant from the point itself.",
                        "Symmetry then gives the **full** envelope."], width_chars=32, size=21
                       ).to_edge(RIGHT, buff=0.4)
        self.say("And look where the arc runs: through quadrant one, but also into two and four. That's what the "
                 "thesis saw for the caisson: probes from one half of displacement space produced failure loads in "
                 "three quadrants of H M space.", FadeIn(side[0]), FadeIn(side[1]))
        self.say("Not a bug at all. The probe direction is the normal, and on a tilted envelope the normal can point "
                 "into a different quadrant from the point itself. Symmetry then gives the full envelope.",
                 FadeIn(side[2]), FadeIn(side[3]))
        self.clear_stage()
        self.header("7.5 · VH, VM and HM envelopes (thesis Figs 7.8–7.10, guide p. 114)")
        self.tag("illustration")
        ax = load_axes(xr=(0, 1.1, 0.25), yr=(0, 1.15, 0.25), xl=5.4, yl=4.4).shift(LEFT * 3.0 + DOWN * 0.3)
        self.play(FadeIn(ax), run_time=0.5)
        v = np.linspace(0, 1, 120)
        band = VGroup(*[VMobject(color=col, stroke_width=2).set_points_smoothly(
            [ax[0].c2p(s * x, s * float(env_H(x))) for x in v]) for s, col in ((0.95, ACCENT), (1.05, GOLD))])
        self.say("Here's the shape of what Figures 7.8 to 7.10 show, sketched on our toy envelope. The F E L A bounds "
                 "make a band.", Create(band), run_time=1.5)
        dots = VGroup()
        for a in (5, 20, 35, 50, 65, 80):
            p = toy_probe(np.radians(a))[-1]
            dots.add(Dot(ax[0].c2p(*p), color=WHITE, radius=0.07))
        seq, k = toy_swipe(8)
        sp = path_line(ax[0], seq[k - 1:], color=GREEN, width=4)
        sng, k1 = toy_swipe(1)
        ss = path_line(ax[0], sng[k1 - 1:], color=RED, width=4)
        leg = VGroup(T("FELA LB / UB band", size=21, color=ACCENT), T("displacement probes", size=21, color=INK),
                     T("sequential swipe", size=21, color=GREEN), T("single swipe", size=21, color=RED)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.8).shift(UP * 1.2)
        self.play(FadeIn(leg), run_time=0.5)
        self.say("The displacement probe points all lie within the band,", FadeIn(dots))
        self.say("and so does the sequential swipe path, with no significant difference from the F E L A average.",
                 Create(sp), run_time=2.0)
        self.say("The single swipe consistently under-predicts, especially for the caisson, and it's particularly poor "
                 "for the surface footing's H M envelope.", Create(ss), run_time=2.0)
        res = para("Thesis: probes and sequential swipes lie **within the FELA bounds**; the single swipe "
                   "**under-predicts**. (Paths here are our toy, not the thesis's curves.)", width_chars=34, size=20,
                   color=MUTED).next_to(leg, DOWN, buff=0.4).align_to(leg, LEFT)
        self.play(FadeIn(res), run_time=0.5)
        self.say("And comparing the F E L A averages with the sequential swipes gives strong evidence that the swipe "
                 "path tracks on or close to the envelope, so its intermediate points can be taken as fairly accurate "
                 "failure loads.")
        self.clear_stage()
        self.header("7.5 · Resolution: the little black markers (guide p. 114)")
        self.tag("thesis")
        ax = load_axes(xr=(0, 1.1, 0.25), yr=(0, 1.15, 0.25), xl=5.4, yl=4.4).shift(LEFT * 3.0 + DOWN * 0.3)
        env = toy_envelope(ax[0], color=INK, width=2)
        self.play(FadeIn(ax), Create(env), run_time=0.6)
        marks = VGroup(*[Dot(ax[0].c2p(*p), color=GOLD, radius=0.045) for p in seq[k::12]])
        self.say("Along each sequential swipe path the thesis's figures show small black markers. They're the "
                 "intermediate equilibrium states that Abaqus produced with its automatic step sizing. Here they are "
                 "in gold, on our toy.", LaggedStart(*[FadeIn(d) for d in marks], lag_ratio=0.03), run_time=2.0)
        rs = bullets(["Each marker is a **failure load**.", "Their **density** is the envelope's **resolution**.",
                      "It can be **controlled** by changing the **incrementation scheme**."], width_chars=32, size=22
                     ).to_edge(RIGHT, buff=0.5)
        self.say("Each marker is a failure load, so their density is the envelope's resolution. And you can control "
                 "it, by changing the incrementation scheme: smaller steps, more points.", FadeIn(rs))
        self.clear_stage()
        self.header("7.5 · Full VHM loading (thesis Figs 7.11–7.12, guide p. 115)")
        self.tag("thesis")
        vhm = bullets(["**Fig. 7.11**: HM contours at **Ṽ = 0.25, 0.5, 0.75**, both foundations: probes and sequential "
                       "swipes again **within the FELA bounds**.",
                       "**Fig. 7.12**: single and sequential swipe contours at **Ṽ = 0, 0.25, 0.5, 0.625, 0.75, 0.875**, "
                       "**shrinking** as Ṽ grows.",
                       "The **single swipe performs poorly** against the sequential swipe,",
                       "which also gives **higher resolution**."], width_chars=64, size=24)
        for i, ln in enumerate(["Now full V H M loading. Figure 7.11 shows H M contours at V tilde equal to 0.25, 0.5 "
                                "and 0.75, for both foundations. Again, the probes and sequential swipes lie within "
                                "the F E L A bounds.",
                                "Figure 7.12 shows single and sequential swipe contours at all six levels, from zero "
                                "to 0.875. They shrink as V tilde grows: carry more vertical load, and there's less "
                                "room for H and M.",
                                "And once again, the single swipe performs poorly against the sequential swipe,",
                                "which also gives a much higher resolution."]):
            self.say(ln, FadeIn(vhm[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Why can displacement probes from one half of HM displacement space give failure loads in three "
                   "quadrants of load space?",
                   options=["Numerical error", "On a tilted envelope, the normal at a point can point into a "
                            "different quadrant from the point", "Because V was not held fixed",
                            "Because of the mesh symmetry"], correct=1,
                   explanation=["By normality the probe direction is the outward normal at the end point, and H–M "
                                "interaction tilts the envelope (guide p. 114)."])
        self.recap(["Tilted HM envelope: probes with DΘ_x ≥ 0 ended in three quadrants (normality); symmetry gives "
                    "the rest.",
                    "VH, VM, HM (Figs 7.8–7.10): probes and sequential swipes within the FELA bounds; single swipe "
                    "under-predicts.",
                    "Sequential swipe markers are reliable failure loads; their density (resolution) is controllable.",
                    "VHM (Figs 7.11–7.12): the same story at every Ṽ level; contours shrink as Ṽ grows."],
                   next_up="And the stopwatch: Table 7.2.")


# =====================================================================================
class S15_ComputingTime(C7Base):
    SECTION = "7.5 Computing time (Table 7.2)"

    def construct(self):
        self.hook("152.8 hours. That's six and a half days of computer time for one set of envelopes!",
                  ["Accuracy is half the story. The other half is the stopwatch.",
                   "Bespoke design means many envelopes, so hours matter.",
                   "Let's see who's quick."])
        self.section("Section 15", "Computing time", "thesis Section 7.5 · Table 7.2 · guide p. 115")
        self.header("7.5 · Thesis Table 7.2 (guide p. 115)")
        self.tag("thesis")
        rows = [["Foundation, method", "Probes", "Total (h)", "Per probe (h)"]] + [
            [f"{f}, {m}", str(n), f"{t:.1f}", f"{pp:.3g}"] for f, m, n, t, pp in TABLE_72]
        tb = table(rows, [5.2, 1.6, 2.0, 2.4], size=20)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("Table 7.2 lists the computing time to find all the envelopes of the results section, on an Intel "
                 "Xeon at 3.6 gigahertz, with eight cores and 16 gigabytes of memory.")
        self.say("Displacement probes and sequential swipes used 120 probe directions per foundation, the single swipe "
                 "only 22 increments, and F E L A ran 120 load probes for 120 failure loads.")
        self.clear_stage()
        self.header("7.5 · Total hours, side by side (thesis Table 7.2)")
        self.tag("thesis")
        ax = load_axes(xr=(0, 9, 1), yr=(0, 160, 40), xl=10.0, yl=3.8, xlab=r"\text{runs}", ylab=r"\text{hours}", numbers=False
                       ).shift(DOWN * 0.3)
        ax[0].y_axis.add_numbers(font_size=18)
        self.play(FadeIn(ax), run_time=0.5)
        cols = {"displacement probe": INK, "single swipe": RED, "sequential swipe": GREEN, "load probe (FELA)": ACCENT}
        bars, labs = VGroup(), VGroup()
        for i, (f, m, n, t, pp) in enumerate(TABLE_72):
            x = i + 0.6 + (0.6 if f == "Caisson" else 0)
            b = Rectangle(width=0.7, height=ax[0].y_axis.unit_size * t, fill_color=cols[m], fill_opacity=0.85,
                          stroke_width=0).move_to(ax[0].c2p(x, t / 2))
            bars.add(b)
            labs.add(T(f"{t:.1f}", size=18, color=cols[m]).next_to(b, UP, buff=0.08))
        g1 = T("surface footing", size=22, color=INK).next_to(ax[0].c2p(2.1, 0), DOWN, buff=0.3)
        g2 = T("caisson", size=22, color=INK).next_to(ax[0].c2p(6.7, 0), DOWN, buff=0.3)
        leg = VGroup(*[T(k, size=18, color=c) for k, c in cols.items()]).arrange(RIGHT, buff=0.5).to_edge(UP, buff=1.0)
        self.say("Here are the total hours. Surface footing on the left, caisson on the right.",
                 LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), FadeIn(labs), FadeIn(g1),
                 FadeIn(g2), FadeIn(leg), run_time=3.0)
        self.say("The tall white bars are the displacement probes: 68.6 hours for the footing, and 152.8 for the "
                 "caisson. That's over six days of computing.")
        self.say("The green bars, the sequential swipes, are much shorter: 25.5 and 59.5 hours. And the blue F E L A "
                 "bars are 31.2 and 22.3.")
        self.clear_stage()
        self.board("The headline ratio (worked here)",
                   [(r"\text{surface: }\frac{68.6}{25.5}=2.7\qquad\text{caisson: }\frac{152.8}{59.5}=2.6",
                     "Divide the displacement probe hours by the sequential swipe hours: 68.6 over 25.5 is 2.7, and "
                     "152.8 over 59.5 is 2.6."),
                    (r"\Rightarrow\ \text{sequential swipe: nearly three times faster, for the same 120 points}",
                     "That's the nearly three times faster of the verdict, for the same 120 directions."),
                    (r"\text{per probe: } 0.212\ \text{vs}\ 0.571\ \text{h (surface)},\quad 0.496\ \text{vs}\ 1.27\ "
                     r"\text{h (caisson)}",
                     "Per probe, 0.212 hours against 0.571 for the surface footing, and 0.496 against 1.27 for the "
                     "caisson.")],
                   kind="worked")
        self.why("Why is a sequential swipe so much cheaper per point?",
                 ["A displacement probe **restarts from zero load** every time: it climbs the whole **elastic** and "
                  "**yielding** part of the path again, 120 times.",
                  "A sequential swipe **never restarts**: after the first push, each new direction **begins from a state "
                  "already on the envelope**.",
                  "So almost all its effort goes into **moving along** the envelope, where the points are.",
                  "(Reasoning added in the guide, p. 115.)"],
                 kind="BUT WHY?")
        self.header("7.5 · Two more things in the table (guide pp. 115–116)")
        self.tag("thesis")
        two = bullets(["**FELA is fastest overall.** The surface case (31.2 h) took **longer** than the caisson (22.3 h) "
                       "only because of the **extra adaptive mesh round** for the surface footing, which gave "
                       "**tighter bounds**.",
                       "The **single swipe** is **relatively inefficient per probe** (0.971 and 1.05 h): only 22 "
                       "increments, and each abrupt turn is hard work for the solver."], width_chars=64, size=24)
        for i, ln in enumerate(["F E L A is the fastest overall. And don't be fooled by the surface footing taking "
                                "longer than the caisson: that only reflects the extra adaptive mesh round for the "
                                "surface footing, which bought it tighter bounds.",
                                "And the single swipe is relatively inefficient per probe: just 22 increments for over "
                                "twenty hours. Abrupt turns are hard work for the solver, as the strip footing costs "
                                "hinted."]):
            self.say(ln, FadeIn(two[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Displacement probes took 68.6 h and sequential swipes 25.5 h for the same 120 surface-footing "
                   "directions. Roughly how many times faster is the sequential swipe?",
                   options=["1.5×", "2.7×", "5×", "10×"], correct=1,
                   explanation=["68.6 / 25.5 = 2.7 (and 152.8 / 59.5 = 2.6 for the caisson)."])
        self.recap(["Table 7.2 (Xeon 3.6 GHz, 8 cores, 16 GB): 120 probes, 22 single-swipe increments, 120 FELA probes.",
                    "Displacement probe 68.6 / 152.8 h; sequential swipe 25.5 / 59.5 h: 2.7× and 2.6× faster.",
                    "Swipes never restart from zero load; probes climb from zero every time.",
                    "FELA fastest overall (surface slower only for its extra mesh round); single swipe slow per probe."],
                   next_up="The verdict.")


# =====================================================================================
class S16_Verdict(C7Base):
    SECTION = "7.6 The verdict"

    def construct(self):
        self.hook("Accuracy, speed, detail. Can one runner win all three?",
                  ["Usually you trade one against another: fast but rough, or accurate but slow.",
                   "This race has a rare result.",
                   "Let's hand out the medals."])
        self.section("Section 16", "The verdict", "thesis Section 7.6 · guide pp. 115–116")
        self.header("7.6 · Three criteria (guide pp. 115–116)")
        self.tag("thesis")
        tb = table([["", "Accuracy", "Efficiency", "Resolution"],
                    ["Displacement probe", "good", "slow (1 point per run)", "1 point per run"],
                    ["Load probe (FELA)", "good, bracketed", "fastest overall", "1 point per run"],
                    ["Single swipe", "under-predicts, often badly", "inefficient per probe",
                     "its swipe states aren't reliable"],
                    ["Sequential swipe", "good", "fastest FEA (≈2.7×)", "every marker is a failure load"]],
                   [3.6, 3.4, 3.4, 3.6], size=19)
        self.play(FadeIn(tb), run_time=1.0)
        self.say("The two foundations were chosen to have very different envelopes, and the procedures were judged on "
                 "accuracy, efficiency and resolution.")
        self.say("Accuracy: the single swipe generally under-predicts, often badly. The other three are similarly "
                 "accurate.")
        self.say("Efficiency: F E L A is the fastest overall. Among the F E A procedures, the sequential swipe is "
                 "fastest, nearly three times faster than displacement probes for both foundations, a striking result, "
                 "since it's just as accurate.")
        self.say("Resolution: the intermediate states of a single swipe were not counted as probes, and rightly, since "
                 "they can lie far from the envelope. Those of a sequential swipe are close enough to count as "
                 "reliable failure loads. So in resolution, the sequential swipe beats all the other procedures.")
        self.clear_stage()
        win = self.box("thesis", "The **sequential swipe** is the **best FEA-based procedure** in **accuracy, "
                       "efficiency and resolution**, so **Chapter 9** uses it to find the **soil-reaction yield "
                       "surfaces** of oxCaisson.", width_chars=56, size=28)
        self.play(FadeIn(win, scale=0.9), run_time=1.0)
        self.say("So the gold medal goes to the sequential swipe: the best F E A based procedure in accuracy, "
                 "efficiency and resolution. And Chapter 9 uses it to find the yield surfaces of the soil reaction "
                 "springs.")
        self.clear_stage()
        self.why("But FELA was even faster. Why not crown FELA?",
                 ["FELA gives **collapse loads only**, one per probe, with **no elastic** behaviour and no history.",
                  "Chapter 9 needs yield surfaces of springs in an **elastic–plastic** model, computed with **FEA**.",
                  "So FELA is the **referee** that proves the sequential swipe right; the **sequential swipe** is the "
                  "tool to **use**."],
                 kind="BUT WHY?")
        self.matters("For a real offshore design team, this is money and time. A bespoke VHM envelope for a caisson by "
                     "displacement probes took more than six days of computing here; by sequential swipes, about two and "
                     "a half, with more points and no loss of accuracy. And using a single swipe would have drawn the "
                     "envelope too small, over-designing every foundation in the wind farm.")
        self.recap(["Accuracy: single swipe under-predicts; the other three are similarly accurate.",
                    "Efficiency: FELA fastest overall; sequential swipe fastest FEA procedure (≈2.6–2.7× probes).",
                    "Resolution: sequential swipe states are reliable failure loads; single swipe states are not.",
                    "Winner: the sequential swipe, used in Chapter 9."],
                   next_up="The chapter summary, and some questions to test yourself.")


# =====================================================================================
class S17_Summary(C7Base):
    SECTION = "Chapter 7 summary and questions"

    def construct(self):
        self.hook("Ten points, six questions, and then you've earned a cup of tea.",
                  ["Let's pull the whole chapter together.",
                   "Then I'll ask you the questions from the guide. Pause and answer each one before I do!"])
        self.section("Summary", "Chapter 7 in ten points", "guide p. 116")
        pts = ["Chapters 7–8 build the tools for the plastic springs: **compute an envelope** (7), **fit a formula** (8).",
               "Yield surface = **0-level set**; elastic states = **0-sublevel set**; non-hardening: **envelope = yield "
               "surface**; **Q₀, V₀, H₀, M₀** are where it cuts the axes.",
               "**Displacement probe**: one point per run, robust, curved path; ends where the **normal ∥ probe "
               "direction**.",
               "**Load probe**: follows its direction exactly; awkward in FEA, so run in **FELA** (LB and UB bracket).",
               "**Single swipe**: two probes in a row; its path can fall **well inside**; explanations conflict.",
               "**Sequential swipe (Eq. 7.1)**: ψ = ψ_t/m per step; m ≥ 8 matched **Green (1954)** from either end; "
               "+19/24/28% time; use in **2D** with load control elsewhere.",
               "Set-up: rigid footing and caisson (L = D, t_s = 0.005D); von Mises k = sᵤ, ν = 0.49, E = 1000√3 sᵤ; "
               "3D FEA vs adaptive 3D FELA; 9 directions per quadrant, **0.1D** increments.",
               "**Table 7.1**: FEA within FELA bounds except surface **H₀ = 1.02** (vs exactly 1.00); V₀ = 5.63 vs "
               "5.69 / 6.05.",
               "Combined loading: probes and sequential swipes **within the bounds**; single swipe **under-predicts**.",
               "**Table 7.2**: FELA fastest overall; sequential swipe **2.6–2.7×** faster than probes, with reliable "
               "intermediate points: **used in Chapter 9**."]
        self.header("Chapter 7 · Summary, part 1 (guide p. 116)")
        self.tag("thesis")
        b1 = bullets(pts[:5], width_chars=74, size=21, buff=0.26)
        for i in range(5):
            self.say(["One. Chapters 7 and 8 build the tools for the plastic part of the springs: computing an "
                      "envelope in Chapter 7, and fitting a formula to it in Chapter 8.",
                      "Two. A yield surface is the zero level set of the yield function, and the elastic states lie in "
                      "its zero sublevel set. For non-hardening material, the failure envelope is the yield surface, "
                      "and the uniaxial capacities are where it cuts the axes.",
                      "Three. The displacement probe: one point per run, robust, with a curved, unpredictable path; with "
                      "associated flow it ends where the envelope's normal is parallel to the probe direction.",
                      "Four. The load probe follows its direction exactly. It's awkward in F E A, so it's run in F E L "
                      "A, whose lower and upper bounds bracket the true failure load.",
                      "Five. The single swipe: two probes in a row, assumed to track the envelope, but numerically its "
                      "path can fall well inside, and the published explanations conflict."][i],
                     FadeIn(b1[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("Chapter 7 · Summary, part 2 (guide p. 116)")
        b2 = bullets(pts[5:], width_chars=74, size=21, buff=0.26)
        for i in range(5):
            self.say(["Six. The sequential swipe, Equation 7.1, turns the direction by a constant psi equals psi t over "
                      "m per step. On a strip footing it matched Green's envelope for m of eight or more, from either "
                      "end, for 19, 24 and 28 percent extra time. Use it in two dimensions, with load control on the "
                      "rest.",
                      "Seven. The set-up: a rigid footing and a caisson with L equals D, von Mises soil with k equals s "
                      "u, 3D F E A against adaptive 3D F E L A, nine directions per quadrant and 0.1 D increments.",
                      "Eight. Table 7.1: F E A lies within the F E L A bounds, except the surface footing's H nought, "
                      "1.02 against exactly 1.00. And V nought of 5.63 is close to the exact Tresca values, 5.69 and "
                      "6.05.",
                      "Nine. Combined loading: displacement probes and sequential swipes lie inside the bounds, and the "
                      "single swipe under-predicts.",
                      "Ten. Table 7.2: F E L A is fastest overall, the sequential swipe is about 2.6 to 2.7 times "
                      "faster than displacement probes, its intermediate states are reliable, and it's the procedure "
                      "used in Chapter 9."][i], FadeIn(b2[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.check("Why does a displacement probe with associated flow end where the envelope's normal is parallel "
                   "to the probe direction?",
                   explanation=["At the steady state the loads stop changing, so the elastic displacements stop "
                                "changing and every further increment is plastic.",
                                "Normality makes plastic increments parallel to the outward normal ∇f, so the probe "
                                "direction must be parallel to the normal at the final load point (guide p. 116, Q1)."])
        self.check("Why were the load probes run in FELA rather than in FEA?",
                   explanation=["Under load control, FEA cannot converge once the prescribed load exceeds the capacity, "
                                "so finding the failure load needs trial and error or a very careful approach.",
                                "FELA computes the collapse load directly, follows the load direction exactly, and gives "
                                "lower and upper bounds that bracket the true value (guide p. 117, Q2)."])
        self.check("With m = 3 and ψ_t = π/2, what is δS_y/δS_z for swipe 2?",
                   options=["tan 30° = 0.577", "tan 60° = 1.732", "tan 45° = 1", "∞"], correct=1,
                   explanation=["θ₂ = 2 × (90°/3) = 60°, so δS_y/δS_z = tan 60° = 1.732 (Eq. 7.1, worked here)."])
        self.check("Which of these explains why the sequential swipe is cheaper per point than the displacement probe?",
                   options=["It uses a coarser mesh", "It never restarts from zero load",
                            "It uses FELA", "It needs fewer directions"], correct=1,
                   explanation=["After the first push, each new direction begins from a state already on the envelope "
                                "(guide p. 115)."])
        self.matters("Chapter 9 will compute the yield surfaces of every oxCaisson spring with the sequential swipe, "
                     "and Chapter 8 will turn those clouds of points into neat, convex formulas. Without a trustworthy "
                     "way to trace the envelope, none of the plastic model that follows would be believable.")
        self.recap(["Envelope language: level and sublevel sets; for non-hardening soil, envelope = yield surface.",
                    "Four procedures: probe (normality), load probe (FELA bounds), single swipe (sags), sequential swipe.",
                    "Eq. 7.1: (δS_y/δS_z)ᵢ = tan(i ψ_t / m); m ≥ 8 is plenty, and cheap.",
                    "Verdict: the sequential swipe wins on accuracy, efficiency and resolution."],
                   next_up="Chapter 8: turning the computed points into a well-behaved formula.")
