"""Chapter 2, part E: shaking the virtual bridge (2.5.3 to 2.5.5).

C2S14  Nonlinear static analysis, nonlinear response history analysis, and how ground
       motions are selected and scaled (2.5.3, 2.5.4)
C2S15  Intensity-based, scenario-based and time-based performance evaluation (2.5.5)

The response-history and scaling demos are real calculations: synthetic records from
common/structures.py, a bilinear SDOF from common/materials.py, and spectra computed with
the Newmark method. The numbers in C2S15 come from closed-form lognormal integrals.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.materials import *  # noqa: E402,F401,F403
from ch02_literature.scenes_d import plot_axes, curve, legend, sa_target  # noqa: E402
from scipy.stats import norm as _norm  # noqa: E402

G = 9.81


def records(n=5, dt=0.01, dur=20.0):
    """n synthetic ground motions with different frequency content and peaks (in g)."""
    t = np.arange(0, dur, dt)
    out = []
    specs = [(0.3, 6.0, 0.45), (0.2, 3.0, 0.30), (0.6, 10.0, 0.55), (0.25, 5.0, 0.25), (0.4, 8.0, 0.40)]
    for i in range(n):
        fmin, fmax, pga = specs[i % len(specs)]
        out.append(ground_motion(t, seed=11 + i, fmin=fmin, fmax=fmax) * pga)
    return t, out


# =============================================================================
class C2S14_StaticDynamicAnalysis(LectureScene):
    def construct(self):
        self.section_title("2.5.3 – 2.5.4", "Pushing and shaking the virtual bridge",
                           "nonlinear static and nonlinear response history analysis")
        self.say("Our virtual pier is built. Every fibre knows how to behave. So now the fun part: how do we load it? "
                 "There are two ways. Push it slowly sideways, or shake it with a real earthquake. Which one tells the "
                 "truth? Let's find out!")
        self.sync()

        # ---------------- NSA
        self.clear_all()
        self.set_corner("2.5.3  Nonlinear static analysis")
        hd = self.headline("2.5.3  Nonlinear static analysis: the pushover")
        self.play(FadeIn(hd))
        base = np.array([-4.6, -2.6, 0])
        gnd = Line(base + LEFT * 1.2, base + RIGHT * 1.2, color=MUTED)
        d = ValueTracker(0.0)
        col = always_redraw(lambda: bent_column(base, 3.6, 0.5, 0.25 * d.get_value()))
        deck = always_redraw(lambda: Rectangle(width=2.2, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(base + UP * 3.75 + RIGHT * 0.25 * d.get_value()))
        push = always_redraw(lambda: Arrow(base + UP * 3.75 + LEFT * 2.1 + RIGHT * 0.25 * d.get_value(), base + UP * 3.75 + LEFT * 1.12 + RIGHT * 0.25 * d.get_value(), buff=0, color=RED_C))
        ax, labs = plot_axes([0, 6, 1], [0, 1.4, 0.2], 6.2, 4.0, "top displacement / yield", "base shear / yield")
        VGroup(ax, labs).shift(RIGHT * 2.4 + DOWN * 0.5)
        trace = always_redraw(lambda: curve(ax, np.linspace(0, max(d.get_value(), 1e-3), 80), [pier_backbone(x) for x in np.linspace(0, max(d.get_value(), 1e-3), 80)], BLUE_C))
        self.say("Nonlinear static analysis, classically called pushover analysis. You push the model sideways in "
                 "small displacement steps, so slowly that there are basically no accelerations. At every step you "
                 "record the base shear. Plot it against the displacement, and you get the capacity curve.")
        self.play(Create(gnd), FadeIn(col), FadeIn(deck), Create(ax), FadeIn(labs))
        self.add(trace, push)
        self.play(d.animate.set_value(5.6), run_time=7, rate_func=linear)
        self.sync()
        self.say("It was developed in the 1990s as an extension of the equivalent static force method, using the same "
                 "lateral force pattern. But here's the key: it is not meant to give design forces or stresses. Its "
                 "job is to show the overall nonlinear behaviour. How far can the bridge deform? Which members get "
                 "damaged, and in what order? Are there sudden jumps in strength or stiffness that would concentrate "
                 "damage in one place?")
        tags = VGroup(Text("deformation capacity", font_size=20, color=ACCENT), Text("damage sequence", font_size=20, color=ACCENT),
                      Text("irregularities in strength, stiffness", font_size=20, color=ACCENT)).arrange(RIGHT, buff=0.45).to_edge(DOWN, buff=0.4).shift(RIGHT * 0.7)
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.5))
        self.sync()
        self.clear_all()
        hd = self.headline("Cyclic pushover: what the loops reveal")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([-5, 5, 1], [-1.4, 1.4, 0.5], 7.0, 4.6, "displacement / yield", "base shear / yield")
        VGroup(ax, labs).shift(LEFT * 2.4 + DOWN * 0.4)
        e = strain_history((1.5, 3, 4.5), n=150)
        s = menegotto_pinto(e, b=0.03, R0=12)
        k = np.arange(len(e))
        deg = 1 - 0.18 * k / len(k)                         # strength deterioration with cycles
        pinch = 1 - 0.45 * np.exp(-(e / 0.9) ** 2) * (k > 150)  # pinching near zero after the first cycle
        loops = curve(ax, e, s * deg * pinch, BLUE_C, 3)
        notes = VGroup(*[Text(t, font_size=21) for t in ["stiffness degradation", "strength deterioration", "pinching", "energy dissipation (loop area)"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.5)
        self.say("Push it back and forth, a cyclic pushover, and you learn even more. The loops get softer: stiffness "
                 "degradation. Their peaks drop: strength deterioration. They get pinched near the middle, as cracks "
                 "open and close. And the area inside each loop is the energy the pier dissipates.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(loops), run_time=6, rate_func=linear)
        self.play(LaggedStart(*[FadeIn(n_, shift=LEFT * 0.2) for n_ in notes], lag_ratio=0.4))
        self.sync()

        # higher modes
        self.clear_all()
        hd = self.headline("The weak spot: one mode, one fixed load pattern")
        self.play(FadeIn(hd))
        self.say("So what's the catch? Pushover relies on a single mode shape and a load pattern that never changes. "
                 "But as a structure yields, its behaviour changes, and higher modes can join in.")
        y = np.linspace(0, 1, 40)
        m1 = 1 - np.cos(np.pi * y / 2)
        m2 = np.sin(1.5 * np.pi * y) * 0.6
        def shape(xo, vals, col):
            return VMobject(stroke_color=col, stroke_width=5).set_points_smoothly([[xo + 1.2 * v, -2.6 + 5.0 * yy, 0] for v, yy in zip(vals, y)])
        ref = VGroup(*[DashedLine([x, -2.6, 0], [x, 2.4, 0], color=MUTED) for x in (-4.5, -0.5)])
        s1 = shape(-4.5, m1, BLUE_C)
        s2 = shape(-0.5, m2, RED_C)
        l1 = Text("mode 1", font_size=22, color=BLUE_C).next_to(ref[0], DOWN, buff=0.15)
        l2 = Text("mode 2", font_size=22, color=RED_C).next_to(ref[1], DOWN, buff=0.15)
        self.play(Create(ref), Create(s1), Create(s2), FadeIn(l1), FadeIn(l2))
        self.sync()
        self.say("If higher modes matter, a fixed pattern overestimates the response in some places and "
                 "underestimates it in others. That's why researchers built smarter versions: adaptive pushover, by "
                 "Bracci and co-workers, and Gupta and Kunnath. Modal pushover, by Chopra and Goel. And coupled "
                 "nonlinear static analysis, by Camara and Astiz.")
        imp = VGroup(Text("Adaptive pushover (1997, 2000)", font_size=21), Text("Modal pushover (Chopra, Goel 2002)", font_size=21),
                     Text("Coupled nonlinear static (Camara, Astiz 2012)", font_size=21)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.4).shift(UP * 0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in imp], lag_ratio=0.4))
        self.sync()
        self.why("So is pushover useless for bridges?",
                 ["no: it works well when the fundamental mode dominates",
                  "that happens with symmetric pier stiffness, or a deck stiffer than the piers",
                  "decks on elastomeric, pot or spherical bearings are usually stiffer than the bearing-pier system",
                  "so pushover suits a wide range of bridges"],
                 q_say="So, is pushover useless for bridges? Have a guess before I answer!",
                 a_say="Not at all! It works well whenever the fundamental mode dominates. And that happens when the "
                       "piers have symmetric stiffness, or when the deck is relatively stiffer than the piers. With "
                       "elastomeric bearings, or modern pot and spherical bearings, the deck usually is stiffer than "
                       "the bearing and pier system. So pushover suits a wide range of bridges. Good news!")

        # ---------------- NRHA
        self.clear_all()
        self.set_corner("2.5.4  Nonlinear response history analysis")
        hd = self.headline("2.5.4  Nonlinear response history analysis")
        self.play(FadeIn(hd))
        eom = MathTex(r"\mathbf{M}\ddot{\mathbf{u}}", r"+", r"\mathbf{C}\dot{\mathbf{u}}", r"+", r"\mathbf{f}_s(\mathbf{u},\dot{\mathbf{u}})", r"=", r"-\mathbf{M}\,\boldsymbol{\iota}\,\ddot{u}_g(t)", font_size=44).shift(UP * 1.6)
        self.say("Now the realistic one: nonlinear response history analysis. We solve the equation of motion, step by "
                 "step in time. Mass times acceleration, plus damping times velocity, plus the restoring force, equals "
                 "minus mass times the ground acceleration.")
        self.play(Write(eom), run_time=2.5)
        self.sync()
        bl = VGroup(Brace(eom[0], DOWN, color=BLUE_C), Brace(eom[2], DOWN, color=BLUE_C), Brace(eom[4], DOWN, color=ACCENT))
        bt = VGroup(Text("inertia", font_size=20, color=BLUE_C).next_to(bl[0], DOWN, buff=0.08), Text("damping", font_size=20, color=BLUE_C).next_to(bl[1], DOWN, buff=0.5),
                    Text("nonlinear: updated every step", font_size=20, color=ACCENT).next_to(bl[2], DOWN, buff=0.08))
        pts = VGroup(*[bullet_text(t, 22) for t in ["acceleration- and velocity-induced forces", "stiffness degradation, strength deterioration",
                                                     "force redistribution between members", "higher-mode effects"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.16).shift(DOWN * 1.6)
        self.say("The restoring force is the nonlinear part. The stiffness matrix is updated at every time step, to "
                 "follow both material and geometric nonlinearity. And so, in one go, it captures everything pushover "
                 "misses: forces from acceleration and velocity, degradation and deterioration, forces moving from "
                 "one member to another, and higher modes. The price: you need real earthquake records as input.")
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bl], lag_ratio=0.3), FadeIn(bt))
        self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pts], lag_ratio=0.4))
        self.sync()
        self.clear_all()
        hd = self.headline("Watch a yielding pier ride an earthquake")
        self.play(FadeIn(hd))
        tt, recs = records(1)
        ag = recs[0] * G
        u, fs = elastoplastic_sdof(ag, 0.01, T=0.8, fy=0.22 * G, alpha=0.04)
        gax, glab = plot_axes([0, 20, 5], [-0.5, 0.5, 0.25], 6.0, 1.6, "time (s)", "ground acc. (g)", 18)
        uax, ulab = plot_axes([0, 20, 5], [-0.15, 0.15, 0.05], 6.0, 2.0, "time (s)", "top displacement (m)", 18)
        VGroup(gax, glab).move_to([-3.4, 1.5, 0])
        VGroup(uax, ulab).move_to([-3.4, -1.7, 0])
        hax, hlab = plot_axes([-0.15, 0.15, 0.05], [-0.4, 0.4, 0.2], 5.0, 4.4, "displacement (m)", "force / weight", 18)
        VGroup(hax, hlab).move_to([3.7, -0.3, 0])
        self.say("Here's a single yielding pier, with a period of 0.8 seconds, riding a synthetic earthquake. On top, "
                 "the ground acceleration. Below, the top displacement. On the right, its force against displacement. "
                 "Watch the loops appear the moment it yields.")
        self.play(Create(gax), FadeIn(glab), Create(uax), FadeIn(ulab), Create(hax), FadeIn(hlab))
        idx = np.arange(0, len(tt), 4)
        self.play(Create(curve(gax, tt[idx], recs[0][idx], INK, 1.5)), run_time=2)
        n = len(idx)
        prog = ValueTracker(2)
        uc = always_redraw(lambda: curve(uax, tt[idx[:int(prog.get_value())]], u[idx[:int(prog.get_value())]], BLUE_C, 2.5))
        hc = always_redraw(lambda: curve(hax, u[idx[:int(prog.get_value())]], fs[idx[:int(prog.get_value())]] / G, ACCENT, 2.5))
        self.add(uc, hc)
        self.play(prog.animate.set_value(n), run_time=12, rate_func=linear)
        self.sync()
        res = Text(f"peak displacement {np.max(np.abs(u)) * 100:.0f} cm,  ductility about {np.max(np.abs(u)) / (0.22 * G / (2 * np.pi / 0.8) ** 2):.1f}", font_size=22, color=ACCENT).to_edge(DOWN, buff=0.35)
        self.say("And there it is. Every loop is energy dissipated by yielding. The pier ends with a permanent offset, "
                 "a residual displacement. A pushover could never show you that sequence.")
        self.play(FadeIn(res))
        self.sync()
        self.why("Why do we need many ground motions, not just one?",
                 ["every earthquake is unique: its frequency content, duration and sequence of pulses",
                  "the same intensity can give very different responses: record-to-record variability",
                  "and each record has a different intensity, so all must be scaled to a common target"],
                 a_say="Because every earthquake is unique. Same intensity, different frequency content, different "
                       "duration, different order of pulses, and so a very different response. That spread is called "
                       "record-to-record variability. So we need several records. And since each has its own "
                       "intensity, we scale them all to a common target intensity. Which brings two big questions: "
                       "which records, and how to scale them?")

        # ---------------- selection
        self.clear_all()
        self.set_corner("2.5.4.1  Selection of ground motions")
        hd = self.headline("2.5.4.1  Choosing the records")
        self.play(FadeIn(hd))
        far = box_label("Far from the fault\n1  spectral shape matches the target\n    over the relevant periods\n2  magnitude, distance,\n    fault mechanism, local soil", BLUE_C, 20).move_to([-3.4, 0.6, 0])
        near = box_label("Near the fault\n1  spectral shape, as before\n2  velocity pulses from\n    directivity and fling-step", RED_C, 20).move_to([3.4, 0.6, 0])
        self.say("Selection starts from one principle: the records must be compatible with the hazard at the site. Far "
                 "from the fault, the key is that their spectral shape matches the target spectrum over the relevant "
                 "period range, as Haselton and co-workers stressed. Then come magnitude, distance, fault mechanism "
                 "and local soil.")
        self.play(FadeIn(far, shift=UP * 0.2))
        self.sync()
        vt = np.linspace(0, 10, 400)
        vel = 0.9 * np.exp(-((vt - 4) / 0.9) ** 2) * np.cos(2 * np.pi * (vt - 4) / 2.4) + 0.12 * np.sin(7 * vt) * np.exp(-((vt - 5) / 3) ** 2)
        vax, vlab = plot_axes([0, 10, 2], [-1, 1, 0.5], 5.0, 1.7, "time (s)", "ground velocity", 18)
        VGroup(vax, vlab).move_to([3.4, -2.4, 0])
        self.say("Near a fault, there's a second must: velocity pulses. When the rupture travels towards the site, the "
                 "waves pile up into one big, long pulse. That's directivity. And the permanent ground offset gives a "
                 "fling-step. One pulse like this can hit a bridge like a battering ram.")
        self.play(FadeIn(near, shift=UP * 0.2))
        self.play(Create(vax), FadeIn(vlab), Create(curve(vax, vt, vel, RED_C, 3)), run_time=2)
        self.sync()
        self.clear_all()
        hd = self.headline("How many records? 3, 7 or 11")
        self.play(FadeIn(hd))
        tb = table([["Records", "Standards"], ["3", "AASHTO SBD 2011, AASHTO BDS 2014, JRA SHB Part V 2019"],
                    ["7", "EN 1998-1 2004, CALTRANS SDC 2019"], ["11", "CSA S6 2014"]], col_w=[1.8, 8.6], size=22).shift(UP * 0.6)
        self.say("And how many records? Common practice is three, in the AASHTO specifications and the Japanese road "
                 "bridge code. Seven, in Eurocode 8 and Caltrans. Or eleven, in the Canadian code. But the right "
                 "number is still an open research question.")
        self.play(FadeIn(tb))
        self.sync()
        dep = VGroup(*[bullet_text(t, 21) for t in ["which response you're estimating", "mean values only, or the full distribution",
                                                     "how accurate the mean and variance must be", "maximum response or collapse",
                                                     "how inelastic the bridge will be"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(tb, DOWN, buff=0.5)
        self.say("It depends on what you want: which response, means or the full distribution, how accurate, maximum or "
                 "collapse, and how inelastic the bridge gets. So, as Luco and Cornell said, check that your number is "
                 "sufficient before you use it.")
        self.play(LaggedStart(*[FadeIn(d_) for d_ in dep], lag_ratio=0.3))
        self.sync()

        # ---------------- scaling
        self.clear_all()
        self.set_corner("2.5.4.2  Scaling of ground motions")
        hd = self.headline("2.5.4.2  Scaling: one knob at a time")
        self.play(FadeIn(hd))
        knobs = VGroup(box_label("amplitude", ACCENT, 24), box_label("frequency content", BLUE_C, 24), box_label("duration", GREEN_C, 24)).arrange(RIGHT, buff=0.6).shift(UP * 0.8)
        self.say("An earthquake's intensity depends on three features: amplitude, frequency content, and duration of "
                 "strong shaking. Scale all three, and you've destroyed the real record. So you scale one feature at a "
                 "time, and estimate the variability from the other two. Most strategies scale amplitude.")
        self.play(LaggedStart(*[FadeIn(k_, shift=UP * 0.2) for k_ in knobs], lag_ratio=0.3))
        self.play(Indicate(knobs[0], scale_factor=1.15))
        self.sync()
        ims = VGroup(MathTex(r"\text{PGA}", font_size=34), MathTex(r"SA(T_1)", font_size=34), MathTex(r"SA(T_L\!\rightarrow\!T_U)", font_size=34),
                     MathTex(r"SI=\int_{T_a}^{T_b} S_V(T)\,dT", font_size=34)).arrange(RIGHT, buff=0.8).shift(DOWN * 1.3)
        self.say("The intensity measure, I M, is the yardstick you scale to. Scalar ones: peak ground acceleration, P G "
                 "A. Spectral acceleration at the fundamental period, S A of T one. The spectrum over a period range, "
                 "T L to T U. Or spectrum intensity, the area under the spectrum, which goes back to Housner in 1952 "
                 "and Arias in 1969.")
        self.play(LaggedStart(*[Write(m) for m in ims], lag_ratio=0.4))
        self.sync()
        self.clear_all()
        hd = self.headline("Five records, three ways to scale")
        self.play(FadeIn(hd))
        tt, recs = records(5)
        periods = np.linspace(0.05, 3.0, 36)
        spectra = [response_spectrum(r * G, 0.01, periods) / G for r in recs]
        target = np.array([sa_target(T) for T in periods])
        T1, TL, TU = 1.0, 0.5, 2.0
        ax, labs = plot_axes([0, 3, 0.5], [0, 2.4, 0.4], 7.2, 4.4, "period T (s)", "SA (g)")
        VGroup(ax, labs).shift(LEFT * 2.0 + DOWN * 0.5)
        cols = [BLUE_C, GREEN_C, PURPLE_C, ACCENT, CONCRETE]
        tc = curve(ax, periods, target, RED_C, 5)
        tl = Text("target", font_size=22, color=RED_C).next_to(ax.c2p(0.55, 1.0), UP, buff=0.1)
        sp = VGroup(*[curve(ax, periods, s_, c, 2.5) for s_, c in zip(spectra, cols)])
        t1l = DashedLine(ax.c2p(T1, 0), ax.c2p(T1, 2.4), color=MUTED)
        t1t = MathTex("T_1", font_size=28, color=MUTED).next_to(t1l, DOWN, buff=0.1)
        self.say("Let's try it. The red curve is the target spectrum. Here are five records, as they were recorded. "
                 "Look at the spread! Our pier has a fundamental period of one second.")
        self.play(Create(ax), FadeIn(labs), Create(tc), FadeIn(tl))
        self.play(LaggedStart(*[Create(c_) for c_ in sp], lag_ratio=0.2), Create(t1l), FadeIn(t1t), run_time=3)
        self.sync()

        def sd_at(specs, T):
            v = np.log([np.interp(T, periods, s_) for s_ in specs])
            return np.std(v)
        sf1 = [sa_target(T1) / np.interp(T1, periods, s_) for s_ in spectra]
        sp1 = VGroup(*[curve(ax, periods, s_ * f, c, 2.5) for s_, f, c in zip(spectra, sf1, cols)])
        info = Text("", font_size=20)
        self.say("Option one: scale each record so its spectral acceleration at T one hits the target exactly. Watch: "
                 "they all pass through one point! The spread there drops to zero. Studies by Shome and others showed "
                 "this gives lower dispersion in the response than P G A scaling.")
        self.play(Transform(sp, sp1), run_time=2.5)
        self.play(Flash(ax.c2p(T1, sa_target(T1)), color=ACCENT))
        self.sync()
        self.say("But look away from T one. At longer periods, the records still disagree a lot. And a yielding pier "
                 "doesn't stay at T one!")
        bandL = DashedLine(ax.c2p(TL, 0), ax.c2p(TL, 2.4), color=ACCENT)
        bandU = DashedLine(ax.c2p(TU, 0), ax.c2p(TU, 2.4), color=ACCENT)
        band = Rectangle(width=ax.c2p(TU, 0)[0] - ax.c2p(TL, 0)[0], height=ax.c2p(0, 2.4)[1] - ax.c2p(0, 0)[1], fill_color=ACCENT, fill_opacity=0.08, stroke_width=0).move_to((ax.c2p(TL, 0) + ax.c2p(TU, 2.4)) / 2)
        self.sync()
        self.why("Why scale over a period range instead?",
                 ["during an earthquake, a pier cracks and yields, so it softens",
                  "softening lengthens its period: period elongation",
                  "so the spectrum at longer periods matters too",
                  "SA(TL→TU) scaling minimises the error over the whole range"],
                 a_say="Because a pier cracks and yields as it shakes, and that softens it. Softer means a longer "
                       "period: period elongation. So the spectrum at longer periods matters too. Scaling over a range, "
                       "S A from T L to T U, minimises the error between the record and the target over that whole "
                       "range.")
        mask = (periods >= TL) & (periods <= TU)
        sfr = [np.exp(np.mean(np.log(target[mask]) - np.log(s_[mask]))) for s_ in spectra]
        spr = VGroup(*[curve(ax, periods, s_ * f, c, 2.5) for s_, f, c in zip(spectra, sfr, cols)])
        d_raw = np.std([np.mean(np.log(s_[mask] / target[mask])) for s_ in spectra])
        self.say("So, option two: pick one factor per record that fits the target best over the whole band, here from "
                 "half a second to two seconds. Nothing passes exactly through one point, but every record now hugs "
                 "the target across the band.")
        self.play(FadeIn(band), Create(bandL), Create(bandU))
        self.play(Transform(sp, spr), run_time=2.5)
        self.sync()
        pga_t = Text("PGA scaling:\nstructure-independent benchmark", font_size=24, color=MUTED).to_edge(RIGHT, buff=0.3).shift(UP * 1.6)
        pga_b = para("Higher dispersion, but the same yardstick for every bridge, so you can compare bridges at one site.", 21, width=4.6, color=MUTED).next_to(pga_t, DOWN, buff=0.2).align_to(pga_t, LEFT)
        sat = Text("SA(T1): checks one design", font_size=24, color=ACCENT).next_to(pga_b, DOWN, buff=0.4).align_to(pga_t, LEFT)
        pga_grp = VGroup(pga_t, pga_b, sat)
        if pga_grp.width > 5.2:
            pga_grp.scale_to_fit_width(5.2)
        pga_grp.to_edge(RIGHT, buff=0.3)
        self.say("When should you use which? S A of T one is structure-specific: perfect to check a design against its "
                 "own design-level intensity. P G A is structure-independent. More scatter, yes, but it's the same "
                 "yardstick for every bridge, so you can compare different bridges at the same location.")
        self.play(FadeIn(sat), FadeIn(pga_t), FadeIn(pga_b))
        self.sync()

        # ---------------- vector, bi and tri directional
        self.clear_all()
        hd = self.headline("Two and three components: one scale factor for all")
        self.play(FadeIn(hd))
        tt2, r3 = records(3)
        comp = VGroup()
        names = ["horizontal X", "horizontal Y", "vertical Z"]
        amp = [1.0, 0.8, 0.5]
        for i in range(3):
            a_, l_ = plot_axes([0, 20, 5], [-0.6, 0.6, 0.3], 5.4, 1.3, "", "", 16)
            grp = VGroup(a_, curve(a_, tt2[::4], r3[i][::4] * amp[i], [BLUE_C, GREEN_C, RED_C][i], 1.5))
            grp.add(Text(names[i], font_size=20, color=[BLUE_C, GREEN_C, RED_C][i]).next_to(a_, LEFT, buff=0.2))
            comp.add(grp)
        comp.arrange(DOWN, buff=0.35).shift(LEFT * 2.2 + UP * 0.2)
        self.say("Real earthquakes shake in three directions at once. Vector-valued intensity measures, with several "
                 "parameters, reduce the scatter further, and reveal how spectral shape drives the response. For "
                 "bi-directional analysis, the usual strategy combines the two horizontal components into one "
                 "spectrum, and scales that to the target.")
        self.play(LaggedStart(*[FadeIn(c_) for c_ in comp], lag_ratio=0.3))
        self.sync()
        sf = MathTex(r"\times\ SF", font_size=48, color=ACCENT).move_to([3.6, -0.3, 0])
        br = Brace(comp, RIGHT, color=ACCENT)
        self.say("And the vertical component? Recent earthquakes showed it can be severe, at least near faults, so "
                 "tri-directional analysis matters. But for tri-directional analysis there's only one scaling "
                 "strategy available: take the scale factor from the bi-directional method, and apply the same factor "
                 "to the vertical component too.")
        self.play(GrowFromCenter(br), Write(sf))
        self.play(*[c_[1].animate.stretch(1.3, 1) for c_ in comp], run_time=1.5)
        self.sync()
        self.why("Why one factor for every component?",
                 ["different factors would change the ratio between X, Y and Z",
                  "that ratio is part of what makes the record real",
                  "one factor keeps the natural character of the ground motion"],
                 a_say="Because the ratio between the components is part of the earthquake's character. Scale X by "
                       "two and Z by three, and you've invented a ground motion nature never made. One factor for all "
                       "keeps the record natural. But notice: just one strategy for tri-directional scaling, borrowed "
                       "from two directions. Hmm. Sounds like room for improvement, doesn't it?")
        extra = VGroup(Text("Also used: spectral matching (adjusts frequency content)", font_size=22),
                       Text("Duration-based scaling (Bradley 2011, 2015): Arias intensity over strong shaking", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(DOWN, buff=0.55).shift(RIGHT * 0.6)
        self.say("Two more tools exist. Spectral matching tweaks a record's frequency content until its spectrum "
                 "follows the target closely. And duration-based scaling, by Bradley, combines spectrum intensity "
                 "with Arias intensity, a measure of earthquake energy, within the strong-motion duration.")
        self.play(FadeIn(extra, shift=UP * 0.2))
        self.sync()
        self.recap(["Pushover: capacity, damage sequence; weak with higher modes",
                    "Works well for most bridges: stiff deck, fundamental mode dominates",
                    "Response history: realistic, but needs many real records",
                    "Select by spectral shape (plus pulses near faults); 3, 7 or 11 records",
                    "Scale by PGA, SA(T1), SA(TL→TU); one factor for all components"],
                   "Quick recap! Pushover shows capacity and damage order, and works well for most bridges. Response "
                   "history is the realistic one, with many records, chosen by spectral shape and scaled with care, "
                   "one factor for all three components. So we can shake our bridge. But what question are we "
                   "actually asking? That's next!")


# =============================================================================
class C2S15_EvaluationTypes(LectureScene):
    def construct(self):
        self.section_title("2.5.5", "Three kinds of performance evaluation", "intensity-based, scenario-based, time-based")
        self.say("Imagine you own a bridge. You could ask three very different questions. One: how does it behave if "
                 "the design-level shaking hits? Two: what happens if that famous 1971 San Fernando earthquake happens "
                 "again? Three: how often will my bridge be damaged over the next 50 years? Each question has its own "
                 "kind of evaluation. Let's see them.")
        qs = VGroup(box_label("What if the design\nshaking hits?", BLUE_C, 22, w=3.8, h=1.4), box_label("What if that\nearthquake repeats?", ACCENT, 22, w=3.8, h=1.4),
                    box_label("How often, over\n50 years?", PURPLE_C, 22, w=3.8, h=1.4)).arrange(RIGHT, buff=0.4).shift(DOWN * 2.3)
        self.play(LaggedStart(*[FadeIn(q, shift=UP * 0.2) for q in qs], lag_ratio=0.4))
        self.sync()
        theta, beta = 0.8, 0.5           # illustrative fragility: median 0.8 g, dispersion 0.5

        # ---------------- intensity based
        self.clear_all()
        self.set_corner("2.5.5.1  Intensity-based evaluation")
        hd = self.headline("2.5.5.1  Intensity-based: one level of shaking")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 2, 0.4], [0, 1, 0.2], 6.4, 4.0, "intensity IM, SA (g)", "P(damage state | IM)")
        VGroup(ax, labs).shift(LEFT * 2.4 + DOWN * 0.5)
        x = np.linspace(0.01, 2, 200)
        frag = curve(ax, x, lognorm_cdf(x, theta, beta), PURPLE_C)
        im0 = 0.4
        p0 = float(lognorm_cdf(im0, theta, beta))
        vl = DashedLine(ax.c2p(im0, 0), ax.c2p(im0, p0), color=BLUE_C)
        hl = DashedLine(ax.c2p(im0, p0), ax.c2p(0, p0), color=BLUE_C)
        pl = Text(f"{p0 * 100:.0f}%", font_size=24, color=BLUE_C).next_to(ax.c2p(0, p0), LEFT, buff=0.1)
        self.say("Intensity-based evaluation checks the bridge under one defined level of shaking, whatever its "
                 "likelihood and whatever its source. That level comes from a target response spectrum, usually the five "
                 "percent damped elastic one. Think: design-level earthquake, or maximum considered earthquake.")
        self.play(Create(ax), FadeIn(labs))
        self.sync()
        fr = MathTex(r"P(DS\,|\,IM)=\Phi\!\left(\frac{\ln(IM/\theta)}{\beta}\right)", font_size=34).to_edge(RIGHT, buff=0.7).shift(UP * 1.4)
        ex = Text(f"example: median {theta} g, beta {beta}\nat IM = {im0} g:  {p0 * 100:.1f}%", font_size=21, color=MUTED).next_to(fr, DOWN, buff=0.4)
        self.say(f"Using a fragility curve, the probability of reaching a damage state at each intensity, you read off "
                 f"one number. In this made-up example, with a median of {theta} g and a dispersion of {beta}, at the "
                 f"design intensity of {im0} g there's about a {p0 * 100:.0f} percent chance of that damage state.")
        self.play(Create(frag), Write(fr))
        self.play(Create(vl), Create(hl), FadeIn(pl), FadeIn(ex))
        self.sync()
        self.say("That's great for checking code compliance, and for early design checks. But notice what's missing. "
                 "It never asks how likely that shaking is. The answer is conditional on the intensity. So it can't tell "
                 "you the damage or loss to expect over the bridge's design life. Not a tool for long-term risk.")
        cond = Text("result is conditional on the intensity", font_size=24, color=RED_C).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(cond))
        self.sync()

        # ---------------- scenario based
        self.clear_all()
        self.set_corner("2.5.5.2  Scenario-based evaluation")
        hd = self.headline("2.5.5.2  Scenario-based: one earthquake event")
        self.play(FadeIn(hd))
        mu, sig = 0.5, 0.6
        ax, labs = plot_axes([0, 2, 0.4], [0, 1.6, 0.4], 6.4, 4.0, "intensity IM, SA (g)", "density / probability")
        VGroup(ax, labs).shift(LEFT * 2.4 + DOWN * 0.5)
        pdf = curve(ax, x, lognorm_pdf(x, mu, sig), ACCENT)
        frag2 = curve(ax, x, lognorm_cdf(x, theta, beta), PURPLE_C)
        ps = float(_norm.cdf(np.log(mu / theta) / np.sqrt(beta ** 2 + sig ** 2)))
        self.say("Scenario-based evaluation looks at one specific earthquake event: a magnitude and a source-to-site "
                 "distance. First, a quick hazard step works out how hard that event would likely shake the site, "
                 "like step three of the hazard assessments we saw earlier.")
        self.play(Create(ax), FadeIn(labs))
        self.sync()
        self.say("If you want the consequences of the plausible worst case, you run step three of D E H A for that "
                 "worst-case scenario, and get one target spectrum. If you want all the possible shaking levels from that "
                 "event, from the uncertainty in the attenuation relations, you run step three of P E H A, and get many "
                 "target spectra. That spread, shown here in amber, is the big difference from intensity-based "
                 "evaluation.")
        self.play(Create(pdf), run_time=2)
        self.play(Create(frag2))
        key = legend([("shaking from the event", ACCENT), ("fragility", PURPLE_C)], 20)
        key.next_to(ax, RIGHT, buff=0.3).align_to(ax, DOWN).shift(UP * 0.3)
        self.play(FadeIn(key))
        fs_ = MathTex(r"P(DS\,|\,M,R)=\int P(DS\,|\,im)\,f(im\,|\,M,R)\,d(im)", font_size=29).to_edge(RIGHT, buff=0.6).shift(UP * 1.5)
        fs2 = MathTex(r"=\Phi\!\left(\frac{\ln(\mu/\theta)}{\sqrt{\beta^2+\sigma^2}}\right)", font_size=32).next_to(fs_, DOWN, buff=0.3)
        ex2 = Text(f"median shaking {mu} g, sigma {sig}:  {ps * 100:.0f}%", font_size=21, color=MUTED).next_to(fs2, DOWN, buff=0.35)
        self.say(f"Multiply the fragility by the spread of shaking and add it all up, and you get the chance of damage "
                 f"for that event. With lognormal curves, it even has a neat closed form. Here, for a median shaking of "
                 f"{mu} g with a spread of {sig}, about {ps * 100:.0f} percent.")
        self.play(Write(fs_))
        self.play(Write(fs2), FadeIn(ex2))
        self.sync()
        self.say("It answers the owner's what-if questions beautifully, especially for a bridge near a major active "
                 "fault. What happens to my bridge in San Fernando if the 1971 earthquake happens again? But it ignores "
                 "every other earthquake in the region, and how likely each one is. Its result is conditional on that "
                 "one event.")
        cond = Text("result is conditional on the event", font_size=24, color=RED_C).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(cond))
        self.sync()

        # ---------------- time based
        self.clear_all()
        self.set_corner("2.5.5.3  Time-based evaluation")
        hd = self.headline("2.5.5.3  Time-based: every earthquake, over time")
        self.play(FadeIn(hd))
        k_, im_ref, lam_ref = 2.5, 0.4, 1 / 475
        k0 = lam_ref * im_ref ** k_
        hax, hlab = plot_axes([0, 2, 0.4], [-5, -1, 1], 5.2, 3.4, "IM, SA (g)", "log10 annual rate of exceeding IM", 17)
        VGroup(hax, hlab).move_to([-3.6, -0.3, 0])
        xi = np.linspace(0.05, 2, 200)
        lam = k0 * xi ** (-k_)
        hc = curve(hax, xi, np.log10(lam), BLUE_C)
        self.say("Time-based evaluation is the big one. It considers all the earthquakes that might happen at the site "
                 "over a defined period, one year, fifty, a hundred. It joins two ingredients: the hazard curve from a "
                 "rigorous P E H A, on the left, telling how often each intensity is exceeded...")
        self.play(Create(hax), FadeIn(hlab), Create(hc))
        self.sync()
        fax, flab = plot_axes([0, 2, 0.4], [0, 1, 0.25], 5.2, 3.4, "IM, SA (g)", "P(DS | IM)", 17)
        VGroup(fax, flab).move_to([3.4, -0.3, 0])
        fc_ = curve(fax, x, lognorm_cdf(x, theta, beta), PURPLE_C)
        self.say("...and the fragility of the bridge from response history analyses, on the right. Combine them, and "
                 "you get how often a damage, loss or disruption threshold is exceeded per year.")
        self.play(Create(fax), FadeIn(flab), Create(fc_))
        self.sync()
        lam_ds = k0 * theta ** (-k_) * np.exp(0.5 * (k_ * beta) ** 2)
        p50 = 1 - np.exp(-lam_ds * 50)
        self.clear_all()
        hd = self.headline("Hazard x fragility = risk")
        self.play(FadeIn(hd))
        rk = MathTex(r"\lambda_{DS}=\int_0^{\infty} P(DS\,|\,im)\,\left|\frac{d\lambda_{IM}(im)}{d(im)}\right|\,d(im)", font_size=44).shift(UP * 1.6)
        self.say("Here's the integral, the heart of performance-based earthquake engineering. The annual rate of "
                 "reaching a damage state equals the fragility at each intensity, times how often that intensity "
                 "occurs, which is the slope of the hazard curve, summed over all intensities.")
        self.play(Write(rk), run_time=2.5)
        self.sync()
        cf = MathTex(r"\lambda_{IM}=k_0\,im^{-k}\ \Rightarrow\ \lambda_{DS}=\lambda_{IM}(\theta)\,e^{\frac12 k^2\beta^2}", font_size=38).next_to(rk, DOWN, buff=0.5)
        nums = VGroup(Text(f"hazard: 1 in 475 years at {im_ref} g, slope k = {k_}", font_size=22, color=MUTED),
                      Text(f"fragility: median {theta} g, beta {beta}", font_size=22, color=MUTED),
                      Text(f"annual rate {lam_ds:.1e}, about 1 in {1 / lam_ds:.0f} years", font_size=24, color=ACCENT),
                      Text(f"probability in 50 years: {p50 * 100:.1f}%", font_size=28, color=ACCENT, weight=BOLD)).arrange(DOWN, buff=0.18).next_to(cf, DOWN, buff=0.45)
        self.say(f"With a power-law hazard curve and a lognormal fragility, there's even a lovely closed form. Plug in "
                 f"our example: a hazard of one in 475 years at {im_ref} g with slope {k_}, and the same fragility. The "
                 f"damage state is reached about once in {1 / lam_ds:.0f} years. Over a 50-year life, that's a "
                 f"{p50 * 100:.1f} percent chance. Now that's a number an owner can plan with!")
        self.play(Write(cf))
        self.play(LaggedStart(*[FadeIn(n_) for n_ in nums], lag_ratio=0.5))
        self.sync()
        self.why("Why bother with all this extra work?",
                 ["it covers the full spectrum: all sources, magnitudes, distances, wave paths and sites",
                  "each weighted by how likely it is",
                  "its answer is a real risk: a rate or probability over time",
                  "owners can weigh acceptable loss against the cost of reducing it"],
                 a_say="Because it's the only one of the three that covers everything: all the sources, magnitudes, "
                       "distances, wave paths and site conditions, each weighted by how likely it is. Its answer is real "
                       "risk, a rate or a probability over time. That's what owners need for long-term decisions about "
                       "investment, insurance or retrofit, balancing acceptable losses against the cost of reducing "
                       "them. Yes, it's data-hungry and compute-hungry. But it turns complex behaviour into numbers you "
                       "can act on.")
        self.clear_all()
        tbl = table([["Evaluation", "Shaking defined by", "Answer is", "Good for"],
                     ["Intensity-based", "one target spectrum", "conditional on intensity", "code compliance, early design"],
                     ["Scenario-based", "one M, R event", "conditional on event", "what-if, near major faults"],
                     ["Time-based", "all events, PEHA", "rate or probability in time", "risk, investment, policy"]],
                    col_w=[2.6, 3.0, 3.4, 3.6], size=20).shift(UP * 0.4)
        self.say("Here they are side by side. And here's why this matters for the thesis. Its whole goal is uniform "
                 "risk: piers whose chance of damage over their life is the same, wherever they're built. That's a "
                 "time-based question. So time-based evaluation is the engine under everything that's coming.")
        self.play(FadeIn(tbl))
        self.play(Indicate(tbl.cells[3][0], color=ACCENT, scale_factor=1.2))
        self.sync()
        self.check("Which type of evaluation gives the absolute risk that uniform risk-based design needs?",
                   ["(c) Time-based: it weights every possible event by how likely it is over time."],
                   q_say="Pause and pick. Which type of evaluation gives the absolute risk that uniform "
                         "risk-based design needs?",
                   a_say="Option c, time-based. It's the only one that considers every possible event, weighted "
                         "by how often it happens, so it gives real risk over time.",
                   options=["intensity-based", "scenario-based", "time-based"])
        self.recap(["Intensity-based: one shaking level; conditional, good for code checks",
                    "Scenario-based: one M, R event; adds the spread of shaking",
                    "Time-based: every event, weighted by likelihood",
                    "Risk = hazard slope x fragility, summed over intensity",
                    "Uniform risk is a time-based question"],
                   "Quick recap! Intensity-based asks about one shaking level. Scenario-based asks about one event. "
                   "Time-based asks about all events over time, and gives real risk, which is exactly what uniform "
                   "risk needs. But one thing is still missing. Damage itself. How do we even measure it? That's next!")
