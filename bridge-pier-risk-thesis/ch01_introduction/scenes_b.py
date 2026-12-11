"""Chapter 1 (Introduction), part B: uncertainty (aleatory vs epistemic), stationary vs
non-stationary random loading (Figure 1.2), why earthquakes are special, and the short
history that opens Section 1.1."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403


def gumbel_pdf(x, u, b):
    z = (x - u) / b
    return np.exp(-(z + np.exp(-z))) / b


# =============================================================================
class C1S04_Uncertainty(LectureScene):
    def construct(self):
        self.section_title("1.0", "Uncertainty in loading",
                           "Part 4: aleatory and epistemic uncertainty")
        self.say("Next, the thesis makes a point that sounds obvious but has deep consequences. All "
                 "eighteen loadings, and all our estimates of them, carry uncertainty. Some more than "
                 "others. So we can never be one hundred percent sure about a particular estimate of "
                 "a loading's intensity.")
        self.sync()
        self.clear_all()

        # --- Teach random variable / histogram / pdf
        hd = self.headline("First, a tool: the random variable")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 40, 5], y_range=[0, 0.12, 0.02], x_length=8.5, y_length=4,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 20},
                  y_axis_config={"decimal_number_config": {"num_decimal_places": 2}}).shift(DOWN * 0.6)
        xl = Text("wind speed at one instant (m/s)", font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = Text("probability density", font_size=20, color=MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.5)
        self.say("Before we classify uncertainty, we need a tool to describe it. Suppose I measure the "
                 "wind speed at one location, again and again, thousands of times. Each measurement is "
                 "a little different. A quantity like that, whose value we can only describe by its "
                 "chances, is called a random variable.")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        rng = np.random.default_rng(11)
        mu, sd = 20.0, 4.0
        data = rng.normal(mu, sd, 4000)
        edges = np.arange(4, 37, 1.5)
        bars = VGroup()
        counts = np.zeros(len(edges) - 1)
        for n_show in [20, 100, 400, 4000]:
            counts, _ = np.histogram(data[:n_show], bins=edges)
            dens = counts / (n_show * 1.5)
            newbars = VGroup(*[Rectangle(width=ax.x_axis.unit_size * 1.5 * 0.92,
                                         height=max(1e-3, ax.y_axis.unit_size * d),
                                         stroke_width=1, stroke_color=BLUE_C, fill_color=BLUE_C,
                                         fill_opacity=0.5).move_to(ax.c2p(e + 0.75, 0), aligned_edge=DOWN)
                               for e, d in zip(edges[:-1], dens)])
            nlab = Text(f"n = {n_show}", font_size=24, color=ACCENT).to_corner(UR).shift(DOWN * 1.0 + LEFT * 0.4)
            if len(bars) == 0:
                bars = newbars
                lab = nlab
                self.play(FadeIn(bars), FadeIn(lab), run_time=1.5)
            else:
                self.play(Transform(bars, newbars), Transform(lab, nlab), run_time=1.5)
            self.wait(0.8)
        self.sync()
        pdf = ax.plot(lambda x: np.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * np.sqrt(2 * np.pi)),
                      x_range=[2, 38, 0.1], color=ACCENT, stroke_width=4)
        self.say("Plot how often each range of values occurs, and scale the bars so their total area "
                 "is one. With more and more measurements, the jagged histogram settles onto a smooth "
                 "curve. That curve is the probability density function. The area under it between "
                 "two values is the probability that the variable falls between them.")
        self.play(Create(pdf), run_time=2.5)
        self.sync()
        mline = DashedLine(ax.c2p(mu, 0), ax.c2p(mu, 0.105), color=GREEN_C)
        ml = MathTex(r"\mu", color=GREEN_C, font_size=36).next_to(mline, UP, buff=0.05)
        sl = DoubleArrow(ax.c2p(mu, 0.06), ax.c2p(mu + sd, 0.06), buff=0, color=PURPLE_C, stroke_width=3)
        slab = MathTex(r"\sigma", color=PURPLE_C, font_size=34).next_to(sl, UP, buff=0.05)
        self.say("Two numbers summarise it. The mean, mu, is the centre, the long-run average. The "
                 "standard deviation, sigma, is the typical spread around the mean; its square is the "
                 "variance. Remember these words, mean, variance and distribution. The thesis will "
                 "use them in a moment to separate wind from earthquakes.")
        self.play(Create(mline), FadeIn(ml))
        self.play(GrowFromCenter(sl), FadeIn(slab))
        tail = ax.get_area(pdf, x_range=[28, 38], color=RED_C, opacity=0.6)
        self.sync()
        self.say("And one more idea that we will use again and again. The area in the far right tail, "
                 "beyond some value, is the probability that the value is exceeded. Structural "
                 "safety lives in these tails.")
        self.play(FadeIn(tail))
        tl = MathTex(r"P(X>x)", color=RED_C, font_size=34).next_to(ax.c2p(32, 0.02), UP, buff=0.3)
        self.play(FadeIn(tl))
        self.sync()
        self.clear_all()

        # --- two kinds of uncertainty
        hd = self.headline("Two kinds of uncertainty")
        self.play(FadeIn(hd))
        A = box_label("Aleatory", color=BLUE_C, size=34, w=5.4, h=0.9).shift(LEFT * 3.4 + UP * 1.6)
        E = box_label("Epistemic", color=PURPLE_C, size=34, w=5.4, h=0.9).shift(RIGHT * 3.4 + UP * 1.6)
        a_txt = VGroup(bullet_text("natural randomness of the loading", 24),
                       bullet_text("inherent: cannot be reduced", 24),
                       bullet_text("Latin alea, a die", 24, color=MUTED)).arrange(DOWN, aligned_edge=LEFT)
        a_txt.scale_to_fit_width(min(a_txt.width, 5.6)).next_to(A, DOWN, buff=0.35)
        e_txt = VGroup(bullet_text("our insufficient knowledge", 24),
                       bullet_text("reducible with more data or better models", 24),
                       bullet_text("Greek episteme, knowledge", 24, color=MUTED)).arrange(DOWN, aligned_edge=LEFT)
        e_txt.scale_to_fit_width(min(e_txt.width, 5.6)).next_to(E, DOWN, buff=0.35)
        self.say("The thesis names two sources of uncertainty. Aleatory uncertainty comes from the "
                 "natural randomness of the loading itself. The word comes from the Latin for a die. "
                 "It is inherent, and it cannot be reduced. However carefully you study a fair die, "
                 "you still cannot predict the next throw.")
        self.play(FadeIn(A))
        self.play(LaggedStart(*[FadeIn(t) for t in a_txt], lag_ratio=0.5), run_time=3)
        self.sync()
        self.say("Epistemic uncertainty comes from our insufficient knowledge about the loading: "
                 "our imperfect understanding and characterisation of it. The word comes from the "
                 "Greek for knowledge. This kind can be reduced, by collecting more data or by "
                 "building better models.")
        self.play(FadeIn(E))
        self.play(LaggedStart(*[FadeIn(t) for t in e_txt], lag_ratio=0.5), run_time=3)
        self.sync()

        # aleatory example: wind fluctuation
        self.play(*[m.animate.set_opacity(0.25) for m in [E, e_txt]])
        ax = Axes(x_range=[0, 60, 10], y_range=[0, 30, 10], x_length=5.4, y_length=2.0,
                  axis_config={"color": MUTED}, tips=False).next_to(a_txt, DOWN, buff=0.5)
        rng = np.random.default_rng(5)
        tt = np.linspace(0, 60, 500)
        v = 18 + np.convolve(rng.normal(0, 3.2, 520), np.ones(20) / np.sqrt(20) * 0.55, mode="same")[:500]
        line = ax.plot_line_graph(tt, v, line_color=BLUE_C, add_vertex_dots=False, stroke_width=2)
        cap = Text("wind speed, second by second", font_size=18, color=MUTED).next_to(ax, DOWN, buff=0.1)
        self.say("The thesis's example of aleatory uncertainty is the wind. Measured wind speed "
                 "fluctuates rapidly and arbitrarily from one instant to the next. No amount of study "
                 "will let you predict the gust at the next second. That randomness is part of nature.")
        self.play(Create(ax), FadeIn(cap))
        self.play(Create(line), run_time=max(3, self.left() * 0.8), rate_func=linear)
        self.sync()
        self.clear_all()

        # --- epistemic example: 88 kmph vs 150 kmph
        hd = self.headline("Epistemic uncertainty: what ten years of data cannot tell you")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 260, 20], y_range=[0, 170, 25], x_length=11, y_length=4.6,
                  axis_config={"color": MUTED, "font_size": 18}, tips=False,
                  x_axis_config={"include_numbers": True}, y_axis_config={"include_numbers": True}).shift(DOWN * 0.6)
        xl = Text("year of record", font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.4)
        yl = Text("annual maximum wind speed (km/h)", font_size=20, color=MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.45)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        rng = np.random.default_rng(7)
        u_, b_ = 50.0, 16.5
        ann = u_ - b_ * np.log(-np.log(rng.uniform(0.02, 0.98, 250)))
        first10 = np.array([61, 74, 58, 88, 66, 70, 55, 79, 63, 81], dtype=float)
        ann[:10] = first10
        ann = np.clip(ann, 30, 140)
        ann[183] = 153.0
        self.say("For epistemic uncertainty, the thesis gives a striking example. At a certain "
                 "location, ten years of measurements show a maximum wind speed of eighty-eight "
                 "kilometres per hour. Each bar here is the strongest wind of one year. The numbers "
                 "are illustrative, but the story is the thesis's.")
        bars10 = VGroup(*[Rectangle(width=ax.x_axis.unit_size * 0.8, height=ax.y_axis.unit_size * a,
                                    stroke_width=0, fill_color=BLUE_C, fill_opacity=0.85
                                    ).move_to(ax.c2p(i + 1, 0), aligned_edge=DOWN) for i, a in enumerate(ann[:10])])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars10], lag_ratio=0.3), run_time=4)
        l88 = DashedLine(ax.c2p(0, 88), ax.c2p(260, 88), color=GREEN_C)
        t88 = Text("88 km/h: the largest we have seen in 10 years", font_size=22, color=GREEN_C).next_to(ax.c2p(130, 88), UP, buff=0.08)
        self.play(Create(l88), FadeIn(t88))
        self.sync()
        self.say("If we designed for eighty-eight, we would feel safe. But historical records suggest "
                 "that wind speeds of more than one hundred and fifty kilometres per hour can occur "
                 "within two to three centuries. Let me run the clock forward.")
        rest = VGroup(*[Rectangle(width=ax.x_axis.unit_size * 0.8, height=ax.y_axis.unit_size * a,
                                  stroke_width=0, fill_color=(RED_C if a > 88 else BLUE_C), fill_opacity=0.75
                                  ).move_to(ax.c2p(i + 11, 0), aligned_edge=DOWN) for i, a in enumerate(ann[10:])])
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in rest], lag_ratio=0.05), run_time=8)
        l150 = DashedLine(ax.c2p(0, 150), ax.c2p(260, 150), color=RED_C)
        t150 = Text("> 150 km/h within two to three centuries", font_size=22, color=RED_C).next_to(ax.c2p(70, 150), UP, buff=0.08)
        self.play(Create(l150), FadeIn(t150))
        self.sync()
        self.why("Why did ten years of data mislead us so badly?",
                 ["A short record almost never contains the rare extremes.",
                  "So the estimate of the extreme is grossly low: insufficient knowledge.",
                  "This uncertainty shrinks as the record grows: it is epistemic."],
                 a_say="Because rare events are rare. A ten-year record will almost never contain the "
                       "kind of wind that comes once in two hundred years. So the largest value we "
                       "have seen is a gross underestimate of what is possible. Nothing about the wind "
                       "changed between year ten and year two hundred. What changed is how much we "
                       "know. That is why this is epistemic uncertainty, and why it can be reduced, "
                       "by longer records, by historical data, and by better physical models.",
                 width=12.5)
        self.clear_all()

        # --- epistemic: fitted distributions converging
        hd = self.headline("More knowledge shrinks epistemic uncertainty")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[20, 180, 20], y_range=[0, 0.03, 0.01], x_length=9, y_length=3.8,
                  axis_config={"color": MUTED, "font_size": 18}, tips=False,
                  x_axis_config={"include_numbers": True}).shift(DOWN * 0.6)
        xl = Text("annual maximum wind speed (km/h)", font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.4)
        self.play(Create(ax), FadeIn(xl))
        true = ax.plot(lambda x: gumbel_pdf(x, u_, b_), x_range=[20, 180, 0.5], color=ACCENT, stroke_width=4)
        tlab = Text("true (unknown) distribution", font_size=20, color=ACCENT).move_to(ax.c2p(140, 0.026))
        self.say("Here is the same idea as a picture. The amber curve is the true distribution of the "
                 "annual maximum wind. Nobody knows it exactly. Every time we estimate it from a "
                 "finite record, we get a slightly different curve. With ten years of data, the "
                 "estimates scatter widely. With fifty, less. With two hundred, they hug the truth. "
                 "The aleatory scatter, the width of the amber curve itself, never goes away. The "
                 "epistemic scatter, the disagreement between the estimates, does.")
        self.play(Create(true), FadeIn(tlab))
        prev = VGroup()
        for n, c in [(10, RED_C), (50, PURPLE_C), (200, GREEN_C)]:
            group = VGroup()
            for k in range(6):
                sample = u_ - b_ * np.log(-np.log(rng.uniform(0, 1, n)))
                # method of moments fit
                bb = np.std(sample) * np.sqrt(6) / np.pi
                uu = np.mean(sample) - 0.5772 * bb
                group.add(ax.plot(lambda x, uu=uu, bb=bb: gumbel_pdf(x, uu, bb), x_range=[20, 180, 1],
                                  color=c, stroke_width=2, stroke_opacity=0.8))
            lab = Text(f"6 estimates from {n} years", font_size=22, color=c).to_corner(UR).shift(DOWN * 1.1 + LEFT * 0.3)
            self.play(FadeOut(prev), Create(group), FadeIn(lab), run_time=2.5)
            self.wait(max(0.5, self.left() / 3 - 2.5))
            prev = VGroup(group, lab)
        self.sync()
        self.say("The lesson the thesis draws is simple. It is of prime importance to account for "
                 "uncertainties, both kinds, if we want real confidence in our estimates of loading "
                 "intensity. Hold on to that. It is exactly what risk-based design will do.")
        self.sync()
        self.clear_all()


# =============================================================================
def wind_record(t, rng, mean=15.0):
    x = np.zeros_like(t)
    for _ in range(40):
        f = rng.uniform(0.05, 2.0)
        x += rng.normal(0, 1) / np.sqrt(f) * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi))
    return mean + 2.2 * x / np.std(x)


def eq_envelope(t, t1=2.0, t2=8.0, c=0.35):
    e = np.where(t < t1, (t / t1) ** 2, np.where(t < t2, 1.0, np.exp(-c * (t - t2))))
    return e


def eq_record(t, rng):
    w = np.zeros_like(t)
    for _ in range(60):
        f = rng.uniform(0.3, 6.0)
        w += rng.normal(0, 1) * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi))
    w /= np.std(w)
    return eq_envelope(t) * w


class C1S05_Stationarity(LectureScene):
    def construct(self):
        self.section_title("1.0", "Stationary or non-stationary?",
                           "Part 5: Figure 1.2, wind versus earthquake")
        self.say("Among all eighteen loadings, earthquake and wind are the two most random dynamic "
                 "loadings. So why does the thesis call earthquakes special, and not wind? The answer "
                 "comes from the theory of random vibrations, and one word: stationarity. To "
                 "understand it, we need one more tool, the random process.")
        self.sync()
        self.clear_all()

        # --- random process: ensemble
        hd = self.headline("A random process is a family of possible histories")
        self.play(FadeIn(hd))
        rng = np.random.default_rng(21)
        t = np.linspace(0, 20, 700)
        axs = VGroup()
        recs = []
        for i in range(4):
            ax = Axes(x_range=[0, 20, 5], y_range=[5, 25, 5], x_length=9, y_length=1.15,
                      axis_config={"color": MUTED}, tips=False).move_to(UP * (1.7 - 1.35 * i) + LEFT * 0.6)
            axs.add(ax)
            recs.append(wind_record(t, rng))
        labs = VGroup(*[MathTex(rf"v^{{({i+1})}}(t)", font_size=28).next_to(axs[i], LEFT, buff=0.2)
                        for i in range(4)])
        self.say("A random variable was one number with a distribution. A random process is a whole "
                 "function of time with a distribution. Think of four anemometers in four identical "
                 "storms, or the same storm on four different days. Each gives a different history. "
                 "The collection of all possible histories is called the ensemble.")
        self.play(FadeIn(axs), FadeIn(labs))
        lines = VGroup()
        for ax, r in zip(axs, recs):
            ln = ax.plot_line_graph(t, r, line_color=BLUE_C, add_vertex_dots=False, stroke_width=2)
            lines.add(ln)
            self.play(Create(ln), run_time=1.6, rate_func=linear)
        self.sync()

        slicer = ValueTracker(4.0)
        sl = always_redraw(lambda: DashedLine(axs[0].c2p(slicer.get_value(), 25) + UP * 0.2,
                                              axs[3].c2p(slicer.get_value(), 5) + DOWN * 0.2, color=ACCENT))
        dots = always_redraw(lambda: VGroup(*[Dot(axs[i].c2p(slicer.get_value(),
                                                            float(np.interp(slicer.get_value(), t, recs[i]))),
                                                  color=ACCENT, radius=0.07) for i in range(4)]))
        tl = always_redraw(lambda: MathTex(rf"t={slicer.get_value():.0f}", font_size=28, color=ACCENT)
                           .next_to(axs[0].c2p(slicer.get_value(), 25), UP, buff=0.25))
        self.say("Now freeze time at one instant, t one, and look down the ensemble. Across all the "
                 "histories, the values at that instant have a mean and a variance. This is the "
                 "ensemble mean, written E of v of t. Now slide the instant along. For wind, the "
                 "ensemble statistics stay essentially the same: the mean wind speed and the spread "
                 "of gusts around it do not depend on which instant you pick.")
        self.play(Create(sl), FadeIn(dots), FadeIn(tl))
        self.play(slicer.animate.set_value(16), run_time=max(4, self.left() * 0.8), rate_func=smooth)
        self.sync()
        self.play(FadeOut(sl), FadeOut(dots), FadeOut(tl))
        dfn = VGroup(Text("Stationary:", font_size=26, color=GREEN_C, weight=BOLD),
                     Text("mean, variance, distribution do not change with time", font_size=24)
                     ).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=0.55)
        self.say("A process whose statistical parameters, mean, variance, distribution, do not "
                 "change with time is called stationary. Time-invariant statistics.")
        self.play(FadeIn(dfn))
        self.sync()
        self.clear_all()

        # --- Figure 1.2 (a) and (b)
        hd = self.headline("Figure 1.2  Stationary versus non-stationary")
        self.play(FadeIn(hd))
        axA = Axes(x_range=[0, 20, 5], y_range=[0, 25, 5], x_length=5.6, y_length=3.2,
                   axis_config={"color": MUTED}, tips=False).move_to(LEFT * 3.4 + DOWN * 0.3)
        axB = Axes(x_range=[0, 20, 5], y_range=[-1.4, 1.4, 0.5], x_length=5.6, y_length=3.2,
                   axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 3.4 + DOWN * 0.3)
        la = Text("(a) wind velocity v(t)", font_size=22, color=BLUE_C).next_to(axA, UP)
        lb = Text("(b) earthquake ground acceleration a(t)", font_size=22, color=RED_C).next_to(axB, UP)
        self.play(Create(axA), Create(axB), FadeIn(la), FadeIn(lb))
        vrec = wind_record(t, np.random.default_rng(4))
        lnA = axA.plot_line_graph(t, vrec, line_color=BLUE_C, add_vertex_dots=False, stroke_width=2)
        mA = DashedLine(axA.c2p(0, 15), axA.c2p(20, 15), color=ACCENT, stroke_width=4)
        mAl = MathTex(r"E[v(t)]", color=ACCENT, font_size=28).next_to(axA.c2p(20, 15), UR, buff=0.05)
        self.say("Figure one point two puts the two side by side. On the left, wind velocity. It "
                 "fluctuates randomly about a mean that is flat: the expected value E of v of t is "
                 "constant in time. Wind is a stationary random process.")
        self.play(Create(lnA), run_time=3, rate_func=linear)
        self.play(Create(mA), FadeIn(mAl))
        self.sync()

        te = np.linspace(0, 20, 900)
        arec = eq_record(te, np.random.default_rng(8))
        arec = arec / np.max(np.abs(arec)) * 1.25
        lnB = axB.plot_line_graph(te, arec, line_color=RED_C, add_vertex_dots=False, stroke_width=1.6)
        env = axB.plot(lambda x: 1.25 * float(eq_envelope(np.array([x]))[0]) * 0.75, x_range=[0, 20, 0.05],
                       color=ACCENT, stroke_width=4)
        envn = axB.plot(lambda x: -1.25 * float(eq_envelope(np.array([x]))[0]) * 0.75, x_range=[0, 20, 0.05],
                        color=ACCENT, stroke_width=4)
        self.say("On the right, the ground acceleration of an earthquake. It starts quietly, builds up "
                 "to a strong-motion phase lasting a few seconds, and then decays. The statistics of "
                 "this process, the level of shaking that you should expect, its variance, change "
                 "drastically from one instant to the next. The thesis marks this time-varying "
                 "statistic as E of a of t. An earthquake is a non-stationary random process.")
        self.play(Create(lnB), run_time=3.5, rate_func=linear)
        self.play(Create(env), Create(envn), run_time=1.5)
        mBl = Text("time-varying statistics", font_size=20, color=ACCENT).next_to(axB, DOWN, buff=0.2)
        self.play(FadeIn(mBl))
        self.sync()

        # phases
        ph = VGroup()
        for (x0, x1, name, c) in [(0, 2, "build-up", MUTED), (2, 8, "strong motion", RED_C), (8, 20, "decay", MUTED)]:
            r = Rectangle(width=axB.x_axis.unit_size * (x1 - x0), height=3.2, stroke_width=0,
                          fill_color=c, fill_opacity=0.12).move_to(axB.c2p((x0 + x1) / 2, 0))
            tx = Text(name, font_size=16, color=c).next_to(r, UP, buff=0.02).shift(DOWN * 0.3)
            ph.add(VGroup(r, tx))
        self.play(FadeIn(ph))
        self.sync()
        self.clear_all()

        # --- model: modulated noise
        hd = self.headline("A simple model of a non-stationary process")
        self.play(FadeIn(hd))
        mdl = MathTex(r"a(t)", "=", r"e(t)", r"\cdot", r"w(t)", font_size=56).shift(UP * 1.8)
        self.say("Here is a simple way to model what we just saw, and it explains the word "
                 "non-stationary nicely. Take a stationary random signal, w of t, and multiply it by "
                 "a deterministic envelope function, e of t, that rises, stays flat, and decays.")
        self.play(Write(mdl))
        ax1 = Axes(x_range=[0, 20, 5], y_range=[-3, 3, 1], x_length=3.6, y_length=1.8,
                   axis_config={"color": MUTED}, tips=False).move_to(LEFT * 4.4 + DOWN * 1)
        ax2 = Axes(x_range=[0, 20, 5], y_range=[0, 1.2, 1], x_length=3.6, y_length=1.8,
                   axis_config={"color": MUTED}, tips=False).move_to(DOWN * 1)
        ax3 = Axes(x_range=[0, 20, 5], y_range=[-3, 3, 1], x_length=3.6, y_length=1.8,
                   axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 4.4 + DOWN * 1)
        rng = np.random.default_rng(9)
        w = np.zeros_like(te)
        for _ in range(60):
            f = rng.uniform(0.3, 6.0)
            w += rng.normal(0, 1) * np.sin(2 * np.pi * f * te + rng.uniform(0, 2 * np.pi))
        w /= np.std(w)
        c1 = ax1.plot_line_graph(te, np.clip(w, -3, 3), line_color=BLUE_C, add_vertex_dots=False, stroke_width=1.3)
        c2 = ax2.plot(lambda x: float(eq_envelope(np.array([x]))[0]), x_range=[0, 20, 0.05], color=ACCENT)
        c3 = ax3.plot_line_graph(te, np.clip(eq_envelope(te) * w, -3, 3), line_color=RED_C, add_vertex_dots=False, stroke_width=1.3)
        t1 = Text("stationary w(t)", font_size=20, color=BLUE_C).next_to(ax1, DOWN)
        t2 = Text("envelope e(t)", font_size=20, color=ACCENT).next_to(ax2, DOWN)
        t3 = Text("non-stationary a(t)", font_size=20, color=RED_C).next_to(ax3, DOWN)
        x1 = MathTex(r"\times", font_size=48).move_to((ax1.get_right() + ax2.get_left()) / 2)
        x2 = MathTex(r"=", font_size=48).move_to((ax2.get_right() + ax3.get_left()) / 2)
        self.play(FadeIn(ax1), Create(c1), FadeIn(t1), run_time=2)
        self.play(FadeIn(x1), FadeIn(ax2), Create(c2), FadeIn(t2), run_time=2)
        self.play(FadeIn(x2), FadeIn(ax3), Create(c3), FadeIn(t3), run_time=2.5)
        self.sync()
        self.say("The product has a variance equal to e of t squared times the variance of w. Since e "
                 "of t changes with time, the variance changes with time. That is non-stationarity in "
                 "its plainest form. Real earthquakes are even harder: their frequency content also "
                 "drifts during the shaking, with quick high-frequency waves arriving first and slower "
                 "waves later. So both the amplitude and the frequency content are time-varying.")
        var = MathTex(r"\mathrm{Var}[a(t)] = e(t)^2\,\mathrm{Var}[w]", font_size=40, color=ACCENT).to_edge(DOWN, buff=0.5)
        self.play(Write(var))
        self.sync()
        self.clear_all()

        # --- the funnel: why earthquakes are special
        hd = self.headline("So why is earthquake loading special?")
        self.play(FadeIn(hd))
        steps = [
            ("18 loadings", MUTED),
            ("7 act as displacement effects", BLUE_C),
            ("of those, only 1 is dynamic", ACCENT),
            ("it is random", RED_C),
            ("and non-stationary", PURPLE_C),
        ]
        widths = [11, 9, 7, 5.2, 4.0]
        boxes = VGroup()
        for (txt, c), w_ in zip(steps, widths):
            boxes.add(box_label(txt, color=c, size=26, w=w_, h=0.75))
        boxes.arrange(DOWN, buff=0.18).shift(DOWN * 0.3)
        final = box_label("EARTHQUAKE", color=RED_C, size=34, w=4.0, h=0.8, fill=0.5).next_to(boxes, DOWN, buff=0.25)
        self.say("Now we can put the whole argument together, exactly as the thesis does. Of the "
                 "eighteen loadings, seven act as displacement effects. Of those seven, only one is "
                 "dynamic. That one is random. And it is non-stationary. One loading survives every "
                 "filter: the earthquake.")
        for b in boxes:
            self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.9)
            self.wait(0.6)
        self.play(FadeIn(final, scale=1.2))
        self.sync()
        self.why("And why does that demand a different design approach?",
                 ["Non-stationary randomness is very hard to characterise, even with advanced statistics.",
                  "A displacement loading makes the forces depend on the structure itself.",
                  "So the usual 'apply the code force and check strength' logic is not enough."],
                 a_say="Because each filter removes one of our usual comforts. Non-stationary randomness "
                       "is highly complex to characterise, even with sophisticated statistical tools. "
                       "And because it is a displacement loading, the forces it creates depend on the "
                       "structure itself, on its stiffness, strength and mass. The comfortable logic "
                       "of conventional design, take a known load and check the strength, no longer "
                       "fits. Earthquakes, the thesis concludes, require special attention among all "
                       "eighteen loadings, and earthquake-resistant design needs a different approach.",
                 width=12.5)
        self.clear_all()
        self.check("Why is an earthquake ground motion called non-stationary, while a few "
                   "minutes of steady wind can be treated as stationary?",
                   ["Its statistics change with time: build-up, strong phase, decay.",
                    "Steady wind keeps roughly the same mean and variance over the window."],
                   q_say="Check your understanding. Why do we call an earthquake ground motion "
                         "non-stationary, while a few minutes of steady wind can be treated as "
                         "stationary?",
                   a_say="Because the statistics of the earthquake change with time. Its intensity "
                         "builds up, stays strong for a few seconds, and then decays, and its frequency "
                         "content shifts too. Over a few minutes, steady wind keeps roughly the same "
                         "mean and variance, so its statistics do not depend on when you look.")


# =============================================================================
class C1S06_History(LectureScene):
    def construct(self):
        self.section_title("1.1", "Earthquake-resistant design",
                           "150 years from observation to engineering method")
        self.say("Section one point one turns from loading to design. It opens with a short history. "
                 "Over the past one hundred and fifty years, earthquake-resistant design has grown "
                 "from a practice based on observation into a sophisticated engineering method.")
        self.sync()
        self.clear_all()
        line = Arrow(LEFT * 6.3, RIGHT * 6.4, color=MUTED, buff=0, stroke_width=4).shift(DOWN * 0.2)
        hd = self.headline("A short history of earthquake-resistant design")
        self.play(FadeIn(hd), GrowArrow(line))
        events = [
            (-5.2, "late 1800s", "Robert Mallet, John Milne", "seismology applied to design", BLUE_C, UP),
            (-2.5, "1906", "San Francisco earthquake", "", RED_C, DOWN),
            (-1.0, "1923", "Kanto earthquake", "push for formal design Standards", RED_C, UP),
            (1.7, "after WWII", "computers, response spectrum", "analysis, shake table testing", GREEN_C, DOWN),
            (4.8, "end of 1900s", "an international discipline", "universities, institutes, Standards", ACCENT, UP),
        ]
        narr = [
            "In the late nineteenth century, pioneers like Robert Mallet and John Milne laid the "
            "groundwork, by applying the young science of seismology to structural design. The thesis "
            "cites Reitherman's history of the field for this.",
            "The twentieth century brought rapid progress, driven, sadly, by destruction. The 1906 San "
            "Francisco earthquake,",
            "and the 1923 Kanto earthquake in Japan, motivated formal earthquake-resistant design "
            "Standards and better methods of analysis.",
            "After the Second World War, computers and experiments changed everything. Response "
            "spectrum analysis, which grows straight out of the resonance curve we drew earlier, and "
            "shake table testing, where real structures are shaken in the laboratory, refined the "
            "design approaches.",
            "By the end of the twentieth century, earthquake-resistant design had become an "
            "internationally recognised discipline, supported by universities, research institutes "
            "and Standards organisations. That is the field this thesis belongs to.",
        ]
        for (x, yr, l1, l2, c, d), n in zip(events, narr):
            dot = Dot(line.get_center() * 0 + RIGHT * x + DOWN * 0.2, color=c, radius=0.11)
            y = Text(yr, font_size=32, color=c, weight=BOLD)
            a = Text(l1, font_size=23)
            b = Text(l2, font_size=20, color=MUTED)
            grp = VGroup(y, a, b).arrange(DOWN, buff=0.1)
            grp.scale_to_fit_width(min(grp.width, 3.3)).next_to(dot, d, buff=0.8)
            con = Line(dot.get_center(), grp.get_edge_center(-d), color=c, stroke_width=2)
            self.say(n)
            self.play(FadeIn(dot, scale=2), Create(con), FadeIn(grp, shift=-d * 0.2), run_time=1.2)
            self.sync()
        self.wait(0.5)
        self.clear_all()
