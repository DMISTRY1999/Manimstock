"""Chapter 2, part C: earthquake hazard assessment (2.4).

C2S07  DEHA, with the response spectrum built from scratch (2.4.1, Eq. 2.1, Figs 2.13-2.18)
C2S08  PEHA: recurrence, attenuation with a logic tree, the hazard integral, uniform hazard (2.4.2, Eqs 2.2-2.5)
C2S09  DEHA versus PEHA, and the MCE (2.4.3)
C2S10  Indian earthquake hazard: zone map history, latest PEHA, Standard-based hazard function (2.4.4, Eqs 2.6-2.8)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403


def sa_shape(T, a, Tc):
    """Illustrative median spectrum: rises to a plateau 2.5a, then decays as Tc/T."""
    T = max(T, 1e-3)
    if T < 0.1:
        return a * (1 + 15 * T)
    if T <= Tc:
        return 2.5 * a
    return 2.5 * a * Tc / T


SOURCES = [  # (name, M, R km, a, Tc, colour) for the DEHA example of the thesis
    ("Source 1", 8.2, 10.0, 0.30, 1.00, RED_C),
    ("Source 2", 6.5, 7.5, 0.42, 0.35, BLUE_C),
    ("Source 3", 6.7, 8.0, 0.40, 0.45, GREEN_C),
]


# =============================================================================
class C2S07_DEHA(LectureScene):
    def construct(self):
        self.section_title("2.4", "Earthquake hazard assessment",
                           "what shaking should a bridge be designed for?")
        self.say("Quick question for you! You're designing a bridge pier. How hard will the ground shake under it? "
                 "Nobody knows the next earthquake. So how on earth do engineers pick a number? That's section two point "
                 "four, earthquake hazard assessment, and it's one of my favourite parts! It gives the demand for design, "
                 "and later it's one of the two ingredients of risk.")
        self.sync()
        two = VGroup(box_label("DEHA: deterministic\none 'worst-case' scenario, no uncertainty", RED_C, 24),
                     box_label("PEHA: probabilistic\nall scenarios, with their uncertainties", BLUE_C, 24)).arrange(RIGHT, buff=0.6).shift(DOWN * 2.6)
        self.say("There are two systematic approaches. Deterministic earthquake hazard assessment, D E H A, the "
                 "traditional one, which designs for a single worst-case scenario and ignores the uncertainty. And "
                 "probabilistic earthquake hazard assessment, P E H A, the modern one, which considers a whole range of "
                 "possible scenarios and accounts for most of the uncertainties. Let's start with the simpler one.")
        self.play(FadeIn(two, shift=UP * 0.2))
        self.sync()
        self.clear_all()
        self.set_corner("2.4.1  Deterministic hazard (DEHA)")

        hd = self.headline("2.4.1  DEHA in four steps")
        self.play(FadeIn(hd))
        steps = VGroup(*[box_label(t, c, 24, w=2.9, h=1.1) for t, c in
                         [("1  Source", RED_C), ("2  Seismicity", ACCENT), ("3  Path", BLUE_C), ("4  Site", GREEN_C)]]).arrange(RIGHT, buff=0.35)
        arrs = VGroup(*[Arrow(steps[i].get_right(), steps[i + 1].get_left(), buff=0.05, color=MUTED) for i in range(3)])
        self.say("A typical D E H A has four steps: source, seismicity, path, and site. Think of it as following an "
                 "earthquake's journey: where it starts, how big it is, how it travels, and what it does when it "
                 "arrives under our bridge.")
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.3), Create(arrs), run_time=2.5)
        self.sync()
        self.clear_all()

        # --- step 1: fault geometry
        hd = self.headline("Step 1, source: describe each fault (Figures 2.13, 2.14)")
        self.play(FadeIn(hd))
        diag_shift = LEFT * 1.6
        fw = Polygon([-5, -2.5, 0], [-1, -2.5, 0], [0.2, 0.8, 0], [-3.8, 0.8, 0], fill_color=CONCRETE, fill_opacity=0.35, stroke_color=INK)
        hw = Polygon([-1, -2.5, 0], [2.5, -2.5, 0], [3.7, 0.8, 0], [0.2, 0.8, 0], fill_color=ACCENT, fill_opacity=0.2, stroke_color=INK)
        plane = Line([-1, -2.5, 0], [0.2, 0.8, 0], color=RED_C, stroke_width=6)
        fwl = Text("foot wall", font_size=20).move_to([-2.6, -1.0, 0])
        hwl = Text("hanging wall", font_size=20).move_to([1.3, -1.0, 0])
        dip = Arc(radius=0.7, start_angle=0, angle=np.arctan2(3.3, 1.2), arc_center=[-1, -2.5, 0], color=ACCENT)
        dipl = Text("dip angle", font_size=18, color=ACCENT).next_to(dip, LEFT, buff=0.1).shift(UP * 0.2)
        for m in (fw, hw, plane, fwl, hwl, dip, dipl):
            m.shift(diag_shift)
        self.say("Step one: identify every fault that could produce significant shaking at the site. Each fault is "
                 "described by its location, length, focal depth, and three angles: the strike angle, which is the "
                 "direction of the fault line on the ground measured from north; the dip angle, how steeply the "
                 "fault plane goes down; and the slip, or rake, angle, the direction in which one side slides "
                 "against the other. The block above an inclined fault is the hanging wall, and the block below is "
                 "the foot wall.")
        self.play(FadeIn(fw), FadeIn(hw), Create(plane), FadeIn(fwl), FadeIn(hwl))
        self.play(Create(dip), FadeIn(dipl))
        self.sync()
        mechs = VGroup()
        names = [("normal", "hanging wall slides down", DOWN), ("reverse (thrust)", "hanging wall pushed up", UP),
                 ("strike-slip", "blocks slide sideways", None), ("oblique-slip", "a mix of both", None)]
        for n, d, _ in names:
            mechs.add(VGroup(Text(n, font_size=22, color=ACCENT, weight=BOLD), Text(d, font_size=18, color=MUTED)).arrange(DOWN, buff=0.05))
        mechs.arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.6)
        self.say("Faults also differ in mechanism. In a normal fault, the hanging wall slides down, as the crust is "
                 "pulled apart. In a reverse, or thrust, fault, it is pushed up, as the crust is squeezed, which is "
                 "what happens along the Himalaya. In a strike-slip fault, the blocks slide sideways past each "
                 "other. And oblique-slip is a mix. Watch the normal case.")
        self.play(FadeIn(mechs))
        self.play(hw.animate.shift(DOWN * 0.35 + LEFT * 0.13), hwl.animate.shift(DOWN * 0.35 + LEFT * 0.13), run_time=1.2)
        self.play(hw.animate.shift(UP * 0.7 + RIGHT * 0.26), hwl.animate.shift(UP * 0.7 + RIGHT * 0.26), run_time=1.2)
        self.sync()
        self.clear_all()

        # --- source idealisation and seismicity
        hd = self.headline("Steps 1 and 2: idealise the sources, catalogue the past (Figs 2.15, 2.16)")
        self.play(FadeIn(hd))
        site = VGroup(Triangle(color=INK, fill_opacity=1).scale(0.15), Text("site", font_size=20)).arrange(DOWN, buff=0.05).move_to([0, -0.6, 0])
        f1 = Line([-5, 1.5, 0], [-1.5, 2.6, 0], color=RED_C, stroke_width=6)
        f2 = Line([2, 1.6, 0], [4.8, -0.4, 0], color=BLUE_C, stroke_width=6)
        f3 = Line([-4.0, -2.8, 0], [-0.6, -2.4, 0], color=GREEN_C, stroke_width=6)
        fl = VGroup(Text("Source 1", font_size=20, color=RED_C).next_to(f1, UP, buff=0.1),
                    Text("Source 2", font_size=20, color=BLUE_C).next_to(f2, RIGHT, buff=0.1),
                    Text("Source 3", font_size=20, color=GREEN_C).next_to(f3, DOWN, buff=0.1))
        self.say("The geometry of each fault is idealised as a point, a line, an area, or a volume. Here, three linear "
                 "sources near our site.")
        self.play(FadeIn(site), Create(f1), Create(f2), Create(f3), FadeIn(fl))
        self.sync()
        rng = np.random.default_rng(7)
        eps = VGroup()
        for f, n in ((f1, 40), (f2, 25), (f3, 22)):
            for _ in range(n):
                p = f.point_from_proportion(rng.uniform()) + np.array([rng.normal(0, 0.25), rng.normal(0, 0.25), 0])
                eps.add(Circle(radius=0.03 + 0.07 * rng.exponential(0.6), color=ACCENT, stroke_width=1.5).move_to(p))
        mo = VGroup(MathTex(r"M_{obs,max,1}=8.2", font_size=28, color=RED_C), MathTex(r"M_{obs,max,2}=6.5", font_size=28, color=BLUE_C),
                    MathTex(r"M_{obs,max,3}=6.7", font_size=28, color=GREEN_C)).arrange(DOWN, aligned_edge=LEFT).move_to([4.9, -1.6, 0])
        self.say("Step two, seismicity. Prepare a catalogue of past earthquakes in the region: their magnitude, epicentre "
                 "and focal depth. Each circle is a past epicentre, sized by magnitude. Remove duplicate records, make "
                 "the magnitudes consistent, and you have the final catalogue. Then, D E H A assigns each source the "
                 "largest magnitude ever observed on it, M obs max. That is the worst case. In the thesis example: "
                 "eight point two, six point five and six point seven.")
        self.play(LaggedStart(*[FadeIn(e) for e in eps], lag_ratio=0.02), run_time=2.5)
        self.play(Write(mo))
        self.sync()
        rr = VGroup(DashedLine(site[0].get_center(), f1.get_projection(site[0].get_center()), color=RED_C),
                    DashedLine(site[0].get_center(), f2.get_projection(site[0].get_center()), color=BLUE_C),
                    DashedLine(site[0].get_center(), f3.get_projection(site[0].get_center()), color=GREEN_C))
        rl = VGroup(MathTex(r"R_1=10\,\text{km}", font_size=26, color=RED_C), MathTex(r"R_2=7.5\,\text{km}", font_size=26, color=BLUE_C),
                    MathTex(r"R_3=8\,\text{km}", font_size=26, color=GREEN_C)).arrange(DOWN, aligned_edge=LEFT).next_to(mo, LEFT, buff=0.5, aligned_edge=UP)
        self.say("Step three, the path. For each source, find the shortest source-to-site distance R, and the physical "
                 "properties of the rock the waves travel through, written as the set P. Here: ten kilometres, seven "
                 "and a half, and eight. Figure two point seventeen.")
        self.play(Create(rr), FadeOut(eps), Write(rl))
        self.sync()
        self.clear_all()

        # --- background: response spectrum built from oscillators
        hd = self.headline("Background: what is a response spectrum?")
        self.play(FadeIn(hd))
        self.say("Okay, pause the earthquake for a second! Step three needs one big idea we haven't built yet: the "
                 "response spectrum. It's everywhere in this thesis, so let's build it from scratch. Trust me, it's a "
                 "lovely idea, and it takes about two minutes.")
        self.sync()
        dt = 0.01
        tt = np.arange(0, 12, dt)
        ag = ground_motion(tt, seed=5, t1=1.5, t2=6.0) * 0.35
        gax = Axes(x_range=[0, 12, 2], y_range=[-0.4, 0.4, 0.2], x_length=5.5, y_length=1.6, axis_config={"color": MUTED}, tips=False).to_corner(UL, buff=0.6).shift(DOWN * 0.9)
        gcur = gax.plot_line_graph(tt[::3], ag[::3], add_vertex_dots=False, line_color=INK, stroke_width=1.5)
        gl = Text("ground acceleration a_g(t)", font_size=18, color=MUTED).next_to(gax, UP, buff=0.05)
        self.play(Create(gax), Create(gcur), FadeIn(gl))
        periods = [0.2, 0.5, 1.0, 2.0]
        base_y = -2.9
        oscs = VGroup()
        for i, T in enumerate(periods):
            x = -5 + i * 1.5
            h = 0.6 + 0.55 * np.sqrt(T)
            rod = Line([x, base_y, 0], [x, base_y + h, 0], color=CONCRETE, stroke_width=4)
            mass = Dot([x, base_y + h, 0], radius=0.12, color=ACCENT)
            lab = Text(f"T={T} s", font_size=16, color=MUTED).next_to(rod, DOWN, buff=0.08)
            oscs.add(VGroup(rod, mass, lab))
        floor = Line([-5.8, base_y, 0], [0.0, base_y, 0], color=MUTED)
        self.say("Take a row of simple oscillators: each one a mass on a stick, a single degree of freedom system, with "
                 "five percent damping. Short sticks are stiff, with short natural periods; tall ones are flexible, "
                 "with long periods. Now shake them all with the same ground motion.")
        self.play(Create(floor), FadeIn(oscs))
        sa_vals = [sdof_peak_acc(ag, dt, T) for T in periods]
        # simple animated sway using SDOF displacement responses
        resp = []
        for T in periods:
            wn = 2 * np.pi / T
            u = np.zeros_like(tt)
            v = 0.0
            a_prev = 0.0
            for k in range(1, len(tt)):
                a_ = -ag[k - 1] * 9.81 - 2 * 0.05 * wn * v - wn ** 2 * u[k - 1]
                v += a_ * dt
                u[k] = u[k - 1] + v * dt
            resp.append(u / (np.abs(u).max() + 1e-9))
        tk = ValueTracker(0)

        def sway_upd(i):
            def f(m):
                k = min(len(tt) - 1, int(tk.get_value() / dt))
                x = -5 + i * 1.5
                h = 0.6 + 0.55 * np.sqrt(periods[i])
                top = np.array([x + 0.35 * resp[i][k], base_y + h, 0])
                m[0].put_start_and_end_on(np.array([x, base_y, 0]), top)
                m[1].move_to(top)
            return f
        for i, o in enumerate(oscs):
            o.add_updater(sway_upd(i))
        dotg = always_redraw(lambda: Dot(gax.c2p(min(12, tk.get_value()), ag[min(len(tt) - 1, int(tk.get_value() / dt))]), color=RED_C, radius=0.05))
        self.add(dotg)
        self.play(tk.animate.set_value(10), run_time=10, rate_func=linear)
        for o in oscs:
            o.clear_updaters()
        self.remove(dotg)
        self.sync()
        sax = Axes(x_range=[0, 3, 0.5], y_range=[0, 1.2, 0.4], x_length=5.0, y_length=3.6, axis_config={"color": MUTED}, tips=False).to_edge(RIGHT, buff=1.1).shift(DOWN * 0.7)
        sxl = MathTex(r"T\ (\text{s})", font_size=26).next_to(sax.x_axis, RIGHT, buff=0.1)
        syl = MathTex(r"S_A(T)\ (g)", font_size=26).next_to(sax.y_axis, UP, buff=0.1)
        self.say("For each oscillator, record just one number: its peak absolute acceleration during the whole shaking. "
                 "Plot that number against the oscillator's natural period. That point is the spectral acceleration, S "
                 "A of T.")
        self.play(Create(sax), FadeIn(sxl), FadeIn(syl))
        pts = VGroup()
        for T, s in zip(periods, sa_vals):
            d = Dot(sax.c2p(T, min(1.2, s)), color=ACCENT)
            pts.add(d)
            self.play(FadeIn(d, scale=1.5), run_time=0.5)
        self.sync()
        Ts = np.linspace(0.05, 3, 70)
        sas = response_spectrum(ag, dt, Ts)
        curve = sax.plot_line_graph(Ts, np.minimum(1.2, sas), add_vertex_dots=False, line_color=ACCENT)
        self.say("Do it for every period, not just four, and join the points. That curve is the response spectrum of "
                 "this ground motion. It answers one beautiful question: if a structure with period T, and five percent "
                 "damping, stood here during this earthquake, how hard would it be shaken? A bridge pier is, to a good "
                 "first approximation, exactly such an oscillator, so we can read its demand straight off the curve.")
        self.play(Create(curve), run_time=2)
        self.sync()
        self.clear_all()

        # --- attenuation relation, Eq 2.1
        hd = self.headline("Step 3: the attenuation relation (Eq. 2.1)")
        self.play(FadeIn(hd))
        e21 = MathTex(r"SA_{bedrock,j}(T_i) = f\big(M_{obs,max,j},\ R_j,\ \{P_j\},\ T_i\big)", font_size=44).shift(UP * 1.7)
        legend = VGroup(Text("M: bigger earthquake → stronger shaking, richer in long periods", font_size=22),
                        Text("R: farther away → weaker, as energy spreads and is absorbed", font_size=22),
                        Text("{P}: the rock the waves travel through", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(DOWN * 0.1)
        aka = Text("also called a Ground Motion Prediction Equation (GMPE) or Ground Motion Model", font_size=20, color=MUTED).to_edge(DOWN, buff=0.6)
        self.say("Now step three makes sense. An attenuation relation, also called a ground motion prediction equation, "
                 "or ground motion model, predicts the spectral acceleration at the bedrock, at each period T i, from "
                 "three things: the magnitude, the source-to-site distance, and the properties of the path. Equation two "
                 "point one. These relations are fitted to many recorded ground motions, and you must pick one developed "
                 "for regions with similar geology to yours.")
        self.play(Write(e21))
        self.play(FadeIn(legend), FadeIn(aka))
        self.sync()
        self.clear_all()

        # --- Fig 2.18 spectra
        hd = self.headline("Figure 2.18: three sources, three spectra")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 3, 0.5], y_range=[0, 1.2, 0.2], x_length=7.5, y_length=4.2, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.5 + LEFT * 1.6)
        xl = MathTex(r"T\ (\text{s})", font_size=26).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex(r"SA_{bedrock}\ (g)", font_size=26).next_to(ax.y_axis, UP, buff=0.1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        curves = VGroup()
        labs = VGroup()
        for n, M, R, a, Tc, c in SOURCES:
            cv = ax.plot(lambda T, a=a, Tc=Tc: sa_shape(T, a, Tc), x_range=[0.01, 3, 0.01], color=c)
            curves.add(cv)
            labs.add(MathTex(rf"\text{{{n}: }} M={M},\ R={R:g}\,\text{{km}}", font_size=26, color=c))
        labs.arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT, buff=0.3).shift(UP * 1.2)
        self.say("Feed each scenario into the attenuation relation and you get three spectra at the bedrock. Look at how "
                 "they cross! The closer, smaller events, sources two and three, give higher spectral accelerations at "
                 "short periods. The distant but much larger event, source one, dominates at long periods.")
        for cv, lb in zip(curves, labs):
            self.play(Create(cv), FadeIn(lb), run_time=1.2)
        self.sync()
        self.why("Why does the big, distant earthquake win at long periods?",
                 ["A large rupture is long and slow: it radiates long-period waves strongly.",
                  "High-frequency waves are absorbed quickly with distance.",
                  "Long-period waves travel far with little loss.",
                  "So near and small: short periods. Far and big: long periods."],
                 a_say="Here's the physics. A large earthquake ruptures a long fault over many seconds, so it radiates a lot "
                       "of long-period energy. Short-period, high-frequency waves are absorbed quickly as they travel "
                       "through rock, while long-period waves travel far with little loss. So a nearby small event "
                       "shakes stiff, short-period structures hardest, and a distant great event shakes flexible, "
                       "long-period structures hardest. Tall bridges and tall buildings far from a big fault know this "
                       "very well.",
                 width=12.5)
        env = ax.plot(lambda T: max(sa_shape(T, a, Tc) for _, _, _, a, Tc, _ in SOURCES), x_range=[0.01, 3, 0.01], color=ACCENT, stroke_width=8, stroke_opacity=0.55)
        st4 = Text("Step 4, site: soil above the bedrock can amplify or de-amplify each spectrum", font_size=22, color=GREEN_C).to_edge(DOWN, buff=0.3)
        self.say("Step four, the site. The soil deposit above the bedrock can amplify or de-amplify the shaking, so each "
                 "spectrum is modified for the local soil. Finally, D E H A picks the scenario that produces the largest "
                 "ground motion at the site. But notice the problem already: no single scenario is largest at all "
                 "periods. One option is the envelope of all three, this thick line. We'll come back to this in section "
                 "two point four point three, and it's going to cause trouble!")
        self.play(FadeIn(st4))
        self.play(Create(env), run_time=1.5)
        self.sync()
        self.recap(["DEHA: source, seismicity, path, site", "one worst-case magnitude per fault: M_obs,max",
                    "response spectrum: peak response of oscillators vs period",
                    "attenuation relation: SA from M, R and the path"],
                   "Quick recap! D E H A has four steps: source, seismicity, path and site. Each fault gets its biggest "
                   "observed magnitude. A response spectrum shows how hard an oscillator of each period gets shaken. And "
                   "an attenuation relation turns magnitude and distance into spectral acceleration. Got it? Brilliant. "
                   "Now let's make it probabilistic!")


# =============================================================================
class C2S08_PEHA(LectureScene):
    def construct(self):
        self.section_title("2.4.2", "Probabilistic hazard assessment (PEHA)",
                           "the same four steps, now with every uncertainty")
        self.say("Here's a puzzle. Small earthquakes happen all the time. Huge ones are rare. So which one should scare "
                 "a bridge designer more? The answer is: both, in exactly the right proportions. Let's see how. "
                 "Section two point four point two: probabilistic earthquake hazard assessment, P E H A, from the classic "
                 "work of Cornell in nineteen sixty-eight. It follows the same four steps, source, seismicity, path and "
                 "site, but now it embraces the uncertainty in the size and location of earthquakes, how often they "
                 "recur, and how much the shaking varies for a given magnitude and distance. Let's see each step change.")
        self.sync()
        self.clear_all()

        # --- seismicity: G-R
        hd = self.headline("Step 2 changes: possible maximum magnitude and a recurrence model")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[4, 9, 1], y_range=[-3, 2, 1], x_length=6.5, y_length=4.2, axis_config={"color": MUTED}, tips=False).shift(LEFT * 1.9 + DOWN * 0.6)
        xl = MathTex(r"M", font_size=30).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex(r"\log_{10} N(\ge M)\ \text{per year}", font_size=26).next_to(ax.y_axis, UP, buff=0.1)
        a_, b_ = 5.5, 1.0
        gr = ax.plot(lambda m: a_ - b_ * m, x_range=[4, 8.6, 0.01], color=BLUE_C)
        trunc = ax.plot(lambda m: np.log10(max(1e-6, 10 ** (a_ - b_ * m) - 10 ** (a_ - b_ * 8.6))), x_range=[4, 8.59, 0.01], color=ACCENT)
        mmax = DashedLine(ax.c2p(8.6, -3), ax.c2p(8.6, 2), color=RED_C)
        mml = MathTex(r"M_{pos,max}", font_size=28, color=RED_C).next_to(mmax, UP, buff=0.05)
        grl = MathTex(r"\log_{10} N = a - bM", font_size=36, color=BLUE_C)
        grt = VGroup(Text("Gutenberg-Richter law (background)", font_size=20, color=MUTED),
                     Text("b ≈ 1: each extra unit of magnitude", font_size=20),
                     Text("is about 10 times rarer", font_size=20)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        VGroup(grl, grt).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35).shift(UP * 1.0)
        self.say("In step two, instead of the largest observed magnitude, P E H A assigns each source a possible maximum "
                 "magnitude, M pos max, based on the physical potential of the fault, its size and slip, which need "
                 "not have been seen in the past. And it adds a recurrence model, f M of m, saying how often each "
                 "magnitude occurs. As background, the classic one is the Gutenberg Richter law: the logarithm of the "
                 "yearly number of earthquakes of magnitude M or more falls in a straight line, log N equals a minus b "
                 "M. With b near one, every extra unit of magnitude is about ten times rarer. Truncated at M pos max, "
                 "it bends down to zero there.")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(gr), Write(grl), FadeIn(grt))
        self.play(Create(mmax), FadeIn(mml), Create(trunc))
        self.sync()
        self.clear_all()

        # --- distance distribution
        hd = self.headline("Step 3 changes: a distribution of distance, f_R(r) (Fig 2.20)")
        self.play(FadeIn(hd))
        site = Dot([-3.5, -0.8, 0], color=INK)
        fault = Line([-6, 1.8, 0], [-1, 1.8, 0], color=RED_C, stroke_width=6)
        rays = VGroup(*[DashedLine(site.get_center(), fault.point_from_proportion(p), color=MUTED, stroke_width=1.5) for p in np.linspace(0, 1, 9)])
        sl = Text("site", font_size=20).next_to(site, DOWN, buff=0.1)
        ax = Axes(x_range=[2, 6, 1], y_range=[0, 1.2, 0.5], x_length=4.5, y_length=2.8, axis_config={"color": MUTED}, tips=False).shift(RIGHT * 3.2 + DOWN * 0.3)
        rs = np.array([np.linalg.norm(fault.point_from_proportion(p) - site.get_center()) for p in np.linspace(0, 1, 400)])
        hist, edges = np.histogram(rs, bins=14, density=True)
        bars = VGroup(*[Rectangle(width=ax.x_length / 4 * (edges[1] - edges[0]) * 0.95, height=h / 1.2 * ax.y_length,
                                  fill_color=BLUE_C, fill_opacity=0.6, stroke_width=0).move_to(ax.c2p((edges[i] + edges[i + 1]) / 2, 0), aligned_edge=DOWN)
                        for i, h in enumerate(np.minimum(hist, 1.2))])
        fl = VGroup(MathTex(r"f_R(r)", font_size=30, color=BLUE_C).next_to(ax, UP, buff=0.1),
                    MathTex(r"r", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1))
        self.say("In step three, an earthquake could rupture anywhere along the fault, not just at its closest point. So "
                 "the distance R becomes a random variable with a probability distribution, f R of r. Each ray is one "
                 "possible rupture location; collect their distances and you get this histogram.")
        self.play(Create(fault), FadeIn(site), FadeIn(sl), Create(rays))
        self.play(Create(ax), FadeIn(fl), LaggedStart(*[GrowFromEdge(b_, DOWN) for b_ in bars], lag_ratio=0.05))
        self.sync()
        self.clear_all()

        # --- logic tree, Eqs 2.2, 2.3
        hd = self.headline("A logic tree of attenuation relations (Eqs 2.2, 2.3)")
        self.play(FadeIn(hd))
        root = Dot([-6.3, 0, 0], color=INK)
        brs = VGroup()
        ws = [0.5, 0.3, 0.2]
        names = ["GMPE A", "GMPE B", "GMPE C"]
        for i, (w, n) in enumerate(zip(ws, names)):
            end = np.array([-4.4, 1.6 - 1.6 * i, 0])
            ln = Line(root.get_center(), end, color=MUTED)
            nl = Text(n, font_size=22, color=BLUE_C).next_to(end, RIGHT, buff=0.1)
            wl = MathTex(rf"(w={w})", font_size=24, color=ACCENT).next_to(nl, RIGHT, buff=0.15)
            brs.add(VGroup(ln, wl, nl))
        e22 = MathTex(r"\mu_{SA_{bedrock}}(T_i)=\sum_{k=1}^{N_c} w_k\, f(M_k, R_k, \{P_k\}, T_i)", font_size=34)
        e23 = MathTex(r"\sigma_{SA_{bedrock}}(T_i)=\sqrt{\sum_{k=1}^{N_c} w_k\big[f(M_k,R_k,\{P_k\},T_i)-\mu_{SA_{bedrock}}(T_i)\big]^2}", font_size=30)
        note = Text("weights add up to 1.0", font_size=20, color=MUTED)
        eqs = VGroup(e22, e23, note).arrange(DOWN, buff=0.45)
        eqs.scale_to_fit_width(min(eqs.width, 8.4)).move_to([2.3, 0, 0])
        self.say("Which attenuation relation should we trust? Experts disagree, and that disagreement is itself an "
                 "uncertainty, called epistemic uncertainty, meaning uncertainty from limited knowledge. P E H A handles "
                 "it with a logic tree. Several relations are used, each with a weight that reflects our confidence in "
                 "it, and the weights add up to one.")
        self.play(FadeIn(root), LaggedStart(*[Create(b) for b in brs], lag_ratio=0.3))
        self.sync()
        self.say("Equation two point two gives the weighted mean spectral acceleration at period T i, over all N c "
                 "earthquakes in the catalogue, and equation two point three the weighted standard deviation. Now we "
                 "don't have one number for the shaking, we have a whole distribution.")
        self.play(Write(e22))
        self.play(Write(e23), FadeIn(note))
        self.sync()
        self.clear_all()

        # --- Eq 2.4
        hd = self.headline("Eq. 2.4: chance of exceeding im, given a scenario")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 0.5, 0.25], x_length=7, y_length=3.2, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.3)
        mu_l, s_l = 1.8, 0.6
        pdf = ax.plot(lambda x: norm.pdf(x, mu_l, s_l) * 0.6, x_range=[0, 4.5, 0.02], color=BLUE_C)
        x0 = 2.5
        area = ax.get_area(ax.plot(lambda x: norm.pdf(x, mu_l, s_l) * 0.6, x_range=[x0, 4.5, 0.02]), x_range=[x0, 4.5], color=RED_C, opacity=0.6)
        vl = DashedLine(ax.c2p(x0, 0), ax.c2p(x0, 0.45), color=RED_C)
        xl = MathTex(r"\ln SA", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1)
        iml = MathTex(r"\ln im", font_size=28, color=RED_C).next_to(vl, UP, buff=0.05)
        e24 = MathTex(r"P\big(SA_{bedrock}(T_i)>im \,|\, m, r\big) = 1-\Phi\!\left(\frac{\ln im - \mu_{\ln SA}}{\sigma_{\ln SA}}\right)", font_size=36).to_edge(DOWN, buff=0.6)
        self.say("Equation two point four. For a given earthquake scenario, magnitude m at distance r, the logarithm of the "
                 "spectral acceleration is treated as normally distributed, with the mean and standard deviation we just "
                 "found. So the chance of exceeding a particular value im is the red tail: one minus capital Phi of, ln im "
                 "minus the mean, over the standard deviation. Even a modest earthquake has some chance of shaking us "
                 "hard!")
        self.play(Create(ax), FadeIn(xl), Create(pdf))
        self.play(Create(vl), FadeIn(iml), FadeIn(area))
        self.play(Write(e24))
        self.sync()
        self.clear_all()

        # --- Eq 2.5 hazard integral
        hd = self.headline("Eq. 2.5: the hazard function (hazard curve)")
        self.play(FadeIn(hd))
        e25 = MathTex(r"P\big(SA_{bedrock}(T_i)>im;\,L\big)=", r"\int_{M_{min}}^{M_{max}}\!\int_{0}^{r_{max}}", r"P\big(SA>im\,|\,r,m\big)", r"\,f_R(r)\,f_M(m)", r"\,dr\,dm", font_size=36).shift(UP * 1.8)
        e25[2].set_color(RED_C)
        e25[3].set_color(BLUE_C)
        expl = VGroup(Text("for every possible magnitude m and distance r:", font_size=22),
                      Text("  chance of exceeding im in that scenario (Eq. 2.4)", font_size=22, color=RED_C),
                      Text("  × how likely that scenario is", font_size=22, color=BLUE_C),
                      Text("then add them all up", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 0.4)
        self.say("Now the grand combination, equation two point five, the hazard function. In plain words: for every "
                 "possible magnitude and every possible distance, take the chance of exceeding im in that scenario, "
                 "multiply by how likely that scenario is, and add it all up. That is the total theorem of probability "
                 "at work. The result is the probability of exceeding im in a given year, at the site location L.")
        self.play(Write(e25))
        self.play(FadeIn(expl))
        self.sync()
        self.why("Why add up over all scenarios instead of picking the worst one?",
                 ["Small earthquakes are frequent; big ones are rare.",
                  "A frequent, moderate event can matter as much as a rare, huge one.",
                  "Only by weighing each scenario by its likelihood",
                  "do we get the true yearly chance of strong shaking."],
                 a_say="Because the danger at a site comes from many places at once. Small earthquakes are frequent and big "
                       "ones are rare. A frequent moderate earthquake nearby, with a small chance of strong shaking, can "
                       "contribute as much as a rare great earthquake far away. Picking only the worst one ignores all "
                       "of that. Weighing every scenario by how likely it is gives the honest yearly chance of strong "
                       "shaking.",
                 width=12)
        self.clear_all()
        hd = self.headline("The hazard curve (Fig 2.21)")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 1.6, 0.4], y_range=[0, 4, 1], x_length=7, y_length=4.2, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.5)
        ytk = VGroup(*[MathTex(rf"10^{{{v}}}", font_size=24, color=MUTED).next_to(ax.c2p(0, v + 5), LEFT, buff=0.1) for v in range(-5, 0)])
        xl = MathTex(r"im\ (g)", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1)
        yl = MathTex(r"P(SA>im)\ \text{per year}", font_size=26).next_to(ax.y_axis, UP, buff=0.1)
        hc = ax.plot(lambda x: 5 + np.log10((1 / 2475) * (x / 0.6) ** (-1 / 0.35)), x_range=[0.2, 1.6, 0.01], color=PURPLE_C)
        self.say("Plot that probability against im and you get the hazard curve, on a log scale. It falls steeply: strong "
                 "shaking is much rarer than mild shaking. Each point answers: how likely is it, in a year, that the "
                 "spectral acceleration at this period exceeds this value?")
        self.play(Create(ax), FadeIn(ytk), FadeIn(xl), FadeIn(yl), Create(hc))
        self.sync()
        self.clear_all()

        # --- UHS (Fig 2.22)
        hd = self.headline("Uniform hazard: one probability, every period (Fig 2.22)")
        self.play(FadeIn(hd))
        Tn = [0.2, 0.5, 1.0, 2.0]
        cols = [RED_C, ACCENT, GREEN_C, BLUE_C]
        sa475 = [0.75, 0.85, 0.5, 0.25]
        axes = VGroup()
        curves = VGroup()
        for i, (T, c, s0) in enumerate(zip(Tn, cols, sa475)):
            a = Axes(x_range=[0, 2.4, 0.8], y_range=[0, 3, 1], x_length=2.6, y_length=2.2, axis_config={"color": MUTED, "stroke_width": 1.5}, tips=False)
            a.move_to([-5.2 + 2.95 * i, 1.0, 0])
            cv = a.plot(lambda x, s0=s0: 4 + np.log10((1 / 475) * (x / s0) ** (-1 / 0.35)), x_range=[max(0.05, s0 * 0.4), 2.4, 0.01], color=c)
            tl = MathTex(rf"T_{i + 1}={T}\,\text{{s}}", font_size=22, color=c).next_to(a, UP, buff=0.05)
            axes.add(VGroup(a, tl))
            curves.add(cv)
        self.say("Here's the key idea of the whole section. Repeat the hazard curve for many natural periods. Four are "
                 "shown here.")
        self.play(LaggedStart(*[FadeIn(a) for a in axes], lag_ratio=0.2), LaggedStart(*[Create(c) for c in curves], lag_ratio=0.2))
        self.sync()
        p1y = 4 + np.log10(1 / 475)
        lines = VGroup(*[DashedLine(axes[i][0].c2p(0, p1y), axes[i][0].c2p(2.4, p1y), color=INK, stroke_width=1.5) for i in range(4)])
        p1l = MathTex(r"p_1", font_size=24).next_to(lines[0], LEFT, buff=0.05)
        drops = VGroup()
        for i, s0 in enumerate(sa475):
            drops.add(DashedLine(axes[i][0].c2p(s0, p1y), axes[i][0].c2p(s0, 0), color=cols[i], stroke_width=2))
        sax = Axes(x_range=[0, 2.4, 0.5], y_range=[0, 1.0, 0.25], x_length=5.5, y_length=2.4, axis_config={"color": MUTED}, tips=False).move_to([0, -2.4, 0])
        sxl = MathTex(r"T", font_size=24).next_to(sax.x_axis, RIGHT, buff=0.1)
        syl = MathTex(r"SA", font_size=24).next_to(sax.y_axis, UP, buff=0.05)
        self.say("Now draw a horizontal line at one fixed probability, p one, on every hazard curve, and read off the "
                 "spectral acceleration where each curve crosses it. Then plot those values against their periods.")
        self.play(Create(lines), FadeIn(p1l))
        self.play(Create(drops))
        self.play(Create(sax), FadeIn(sxl), FadeIn(syl))
        ds = VGroup(*[Dot(sax.c2p(T, s0), color=cols[i]) for i, (T, s0) in enumerate(zip(Tn, sa475))])
        self.play(LaggedStart(*[TransformFromCopy(Dot(axes[i][0].c2p(sa475[i], p1y), color=cols[i]), ds[i]) for i in range(4)], lag_ratio=0.3))
        uhs = sax.plot_line_graph([0.05] + Tn, [0.6] + sa475, add_vertex_dots=False, line_color=ACCENT)
        uhl = Text("uniform hazard spectrum", font_size=22, color=ACCENT).next_to(sax, RIGHT, buff=0.2)
        self.say("Join them, and you get a response spectrum in which every single ordinate has the same probability of "
                 "being exceeded. That is a uniform hazard spectrum, and same probability of exceedance is exactly what "
                 "uniform hazard means. Choose a smaller probability p two, and you get a higher spectrum for rarer "
                 "shaking. This is how modern design spectra are made, and what all six Standards are based on. Step "
                 "four, the site, then modifies it for the local soil, just as in D E H A.")
        self.play(Create(uhs), FadeIn(uhl))
        self.sync()
        self.clear_all()
        self.check("A uniform hazard spectrum is 'uniform' in what sense?",
                   ["Every ordinate has the same probability of exceedance (the same return period).",
                    "It does not promise the same risk for every structure designed with it."],
                   q_say="Here's one to think about. A uniform hazard spectrum. Uniform in what sense, exactly?",
                   a_say="Every point on it has the same probability of being exceeded, the same return period. "
                         "Notice what it does not say. It makes no promise that every structure designed with it "
                         "ends up with the same risk. Keep that gap in mind.")
        self.recap(["M_pos,max and a recurrence model f_M(m)", "distance as a distribution f_R(r)",
                    "logic tree: weighted attenuation relations", "Eq. 2.5 adds every scenario: the hazard curve",
                    "same probability at every period: uniform hazard spectrum"],
                   "Recap time! P E H A keeps the four steps but makes everything a distribution: magnitude, distance, and "
                   "the shaking itself, with a logic tree for expert disagreement. Equation two point five adds it all up "
                   "into a hazard curve, and slicing many hazard curves at one probability gives the uniform hazard "
                   "spectrum. Hold on to that word, uniform. It's going to come back with a twist!")


# =============================================================================
class C2S09_DEHAvsPEHA(LectureScene):
    def construct(self):
        self.section_title("2.4.3", "DEHA versus PEHA", "is there really a 'worst case'?")
        self.say("Section two point four point three. Here's a tempting shortcut! Why not skip all that probability, "
                 "find the worst possible earthquake, and design for it? Sounds safe, right? Well, the thesis finds two "
                 "big problems with it, and by the end of this section you'll see why the worst case doesn't even "
                 "exist.")
        self.sync()
        self.clear_all()
        hd = self.headline("Problem 1: which scenario is the worst?")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 3, 0.5], y_range=[0, 1.2, 0.2], x_length=7.5, y_length=4.2, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.5)
        for n, M, R, a, Tc, c in SOURCES:
            self.add(ax.plot(lambda T, a=a, Tc=Tc: sa_shape(T, a, Tc), x_range=[0.01, 3, 0.01], color=c))
        self.add(ax, MathTex(r"T\ (\text{s})", font_size=26).next_to(ax.x_axis, RIGHT, buff=0.1),
                 MathTex(r"SA\ (g)", font_size=26).next_to(ax.y_axis, UP, buff=0.1))
        q1 = Text("short periods: source 2 is worst", font_size=22, color=BLUE_C).next_to(ax.c2p(0.5, 1.06), RIGHT, buff=0.3)
        q2 = Text("long periods: source 1 is worst", font_size=22, color=RED_C).move_to(ax.c2p(2.2, 0.68))
        self.say("Back to our three faults: magnitudes eight point two, six point five and six point seven, at ten, seven "
                 "and a half, and eight kilometres. The natural choice, the largest magnitude on the nearest fault, "
                 "already doesn't work: the worst event at short periods is not the worst at long periods. There is no "
                 "single worst-case event for all periods. Taking the envelope is one option, but then the design "
                 "spectrum doesn't belong to any real earthquake.")
        self.play(FadeIn(q1), FadeIn(q2))
        self.sync()
        self.clear_all()

        hd = self.headline("Problem 2: what intensity is 'worst'?")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 0.45, 0.1], x_length=8, y_length=3.6, axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.6)
        nz = lambda z: norm.pdf(z - 3)  # noqa: E731
        pdf = ax.plot(nz, x_range=[0, 6, 0.02], color=BLUE_C)
        self.play(Create(ax), Create(pdf))
        xl = MathTex(r"\ln SA", font_size=28).next_to(ax.x_axis, RIGHT, buff=0.1)
        self.add(xl)
        med = DashedLine(ax.c2p(3, 0), ax.c2p(3, 0.42), color=ACCENT)
        a50 = ax.get_area(ax.plot(nz, x_range=[3, 6, 0.02]), x_range=[3, 6], color=ACCENT, opacity=0.4)
        t50 = Text("median: exceeded 50% of the time", font_size=22, color=ACCENT).move_to(ax.c2p(3, 0.5))
        self.say("Even with a scenario chosen, the spectra from attenuation relations are medians of recorded motions. "
                 "Recorded shaking scatters a lot around that median. By definition, about fifty percent of real "
                 "motions exceed the median! So a median spectrum is hardly a worst case.")
        self.play(Create(med), FadeIn(a50), FadeIn(t50))
        self.sync()
        s1 = DashedLine(ax.c2p(4, 0), ax.c2p(4, 0.42), color=RED_C)
        a16 = ax.get_area(ax.plot(nz, x_range=[4, 6, 0.02]), x_range=[4, 6], color=RED_C, opacity=0.7)
        t16 = Text("mean + 1σ:\nstill exceeded\n16% of the time", font_size=22, color=RED_C, line_spacing=0.8).next_to(ax.c2p(4.1, 0.3), RIGHT, buff=0.15)
        self.say("So D E H A often uses the mean plus one standard deviation. Better, but even that is exceeded in about "
                 "sixteen percent of cases. And mean plus two sigma? Still exceeded two and a bit percent of the time. "
                 "Wherever we stop, larger events and stronger shaking remain plausible. A true worst case simply "
                 "doesn't exist.")
        self.play(FadeOut(a50), Create(s1), FadeIn(a16), FadeIn(t16))
        self.sync()
        self.clear_all()

        hd = self.headline("MCE: from 'credible' to 'considered'")
        self.play(FadeIn(hd))
        a = Text("Maximum Credible Earthquake", font_size=36, color=MUTED)
        b = Text("Maximum Considered Earthquake", font_size=36, color=ACCENT)
        a.shift(UP * 0.6)
        b.move_to(a)
        mce = Text("MCE", font_size=60, weight=BOLD).shift(DOWN * 1.0)
        self.say("So, in practice, designers pick a reasonably large event, typically a nearby high-magnitude earthquake. "
                 "It used to be called the maximum credible earthquake, M C E. Today, keeping the same acronym, it's "
                 "called the maximum considered earthquake: a quiet admission that even larger events are still "
                 "credible. I love that the name itself changed to be more honest!")
        self.play(FadeIn(mce), FadeIn(a))
        self.play(Transform(a, b))
        self.sync()
        self.clear_all()

        hd = self.headline("Why PEHA usually gives higher hazard")
        self.play(FadeIn(hd))
        rs = VGroup(bullet_text("it includes the scatter of shaking (the standard deviation)", 26),
                    bullet_text("it includes epistemic uncertainty (the logic tree)", 26),
                    bullet_text("M_pos,max is generally larger than M_obs,max", 26),
                    bullet_text("recent studies: treat M_pos,max as a range, not a fixed value", 24, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self.say("A common surprise when switching from D E H A to P E H A is that the hazard goes up. Three reasons: P E "
                 "H A includes the variability of the shaking, the standard deviation, which D E H A ignores; it includes "
                 "epistemic uncertainty through the logic tree; and the possible maximum magnitude is usually larger than "
                 "the largest observed one, because future earthquakes can be bigger than past ones. Recent studies even "
                 "suggest treating M pos max as a range.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rs], lag_ratio=0.5), run_time=4)
        self.sync()
        concl = para("PEHA is complex, statistical, and sensitive to assumptions, but the world is shifting to it, because "
                     "it captures the full range of uncertainty and avoids subjective, pseudo-worst-case scenarios.",
                     size=24, width=12, color=ACCENT).to_edge(DOWN, buff=0.5)
        self.say("Yes, P E H A is complex, relies heavily on statistical models, and is sensitive to assumptions. But there "
                 "is a global shift towards it, because it captures the full range of uncertainty, supports informed "
                 "decisions, and frees us from subjective, pseudo worst-case scenarios. Keep this in mind for India, "
                 "which is exactly where we're going next.")
        self.play(FadeIn(concl))
        self.sync()
        self.clear_all()


# =============================================================================
class C2S10_IndianHazard(LectureScene):
    def construct(self):
        self.section_title("2.4.4", "Indian earthquake hazard", "from isoseismal maps to a full PEHA")
        self.say("Section two point four point four: the earthquake hazard of India. Here's a surprising fact to start "
                 "with: India's zone map has been redrawn again and again, and almost every time, an earthquake forced "
                 "it. Let's see how that happened. It's a real story of learning from earthquakes. Hazard studies produce nationwide hazard maps, so that "
                 "structural design is harmonised across the country. Classically these are earthquake zone maps, "
                 "showing the relative severity of shaking. The earliest maps came from historical earthquakes: "
                 "locating epicentres and drawing isoseismal contours, which are lines of equal perceived shaking "
                 "intensity.")
        self.sync()
        self.clear_all()
        self.set_corner("2.4.4.1  Brief history")
        hd = self.headline("2.4.4.1  A brief history of India's zone map")
        self.play(FadeIn(hd))
        tl = Line(LEFT * 6.3, RIGHT * 6.3, color=MUTED).shift(UP * 0.3)
        evs = [(1962, "IS 1893:1962\n7 zones (0 to VI)\nMMI scale", BLUE_C),
               (1966, "revision\nboundaries tweaked", BLUE_C),
               (1967, "Koyna M6.5\nin zone I!", RED_C),
               (1970, "5 zones (I to V)\nMSK scale\nzone 0 abolished", GREEN_C),
               (1993, "Latur M6.2\nzone I, felt IX\n7,928 deaths", RED_C),
               (2002, "4 zones (II to V)\n59% of land\nMSK VII or more", GREEN_C),
               (2025, "PEHA drafts\n5 zones (II to VI)", ACCENT)]
        xs = np.linspace(-5.6, 5.6, len(evs))
        items = VGroup()
        for j, ((y, t, c), x) in enumerate(zip(evs, xs)):
            d = Dot([x, 0.3, 0], color=c)
            side = DOWN if j % 2 == 0 else UP          # alternate sides so labels never collide
            yl = Text(str(y) if y != 2025 else "2023-25", font_size=22, color=c, weight=BOLD).next_to(d, -side, buff=0.15)
            tx = Text(t, font_size=18, line_spacing=0.8).next_to(d, side, buff=0.25)
            items.add(VGroup(d, yl, tx))
        self.play(Create(tl))
        narr = ["In nineteen sixty-two, the Indian Standards Institution, now the Bureau of Indian Standards, published "
                "the first earthquake design Standard, I S eighteen ninety-three. Its zone map, based on past epicentres "
                "and isoseismals, had seven zones, nought to six, for Modified Mercalli intensities from below five up to "
                "ten. Zone nought was called non-seismic, with no expected damage.",
                "The nineteen sixty-six revision kept the same approach, with slightly modified boundaries.",
                "Then, in nineteen sixty-seven, a magnitude six point five earthquake struck Koyna, in Maharashtra, a "
                "region classified as zone one, low intensity!",
                "So the nineteen seventy edition re-evaluated everything. Seven zones became five, by merging zones nought "
                "and one, and five and six. The scale changed to M S K, the Medvedev Sponheuer Karnik scale. Abolishing "
                "zone nought ended the idea that any region has no earthquake risk. Koyna moved to zone three, and parts "
                "of the Himalayan front and the Kachchh region became zone five.",
                "In nineteen ninety-three, the magnitude six point two Latur earthquake struck a region in zone one, where "
                "the expected intensity was five or lower. It experienced shaking up to intensity nine, and seven "
                "thousand, nine hundred and twenty-eight people died.",
                "That led to the two thousand and two edition: four zones, two to five, by merging zones one and two, on "
                "a preliminary D E H A basis. About fifty-nine percent of India's land was now classified as liable to M "
                "S K intensity seven or higher.",
                "And most recently, the new P E H A based drafts, with five zones, two to six."]
        for it, n in zip(items, narr):
            self.say(n)
            self.play(FadeIn(it, shift=UP * 0.1))
            self.sync()
        self.why("What's the pattern in this history?",
                 ["Each map was revised after an earthquake proved it wrong.",
                  "Koyna and Latur struck regions thought to be safe.",
                  "Maps based on past observation miss what hasn't happened yet.",
                  "That is exactly the weakness PEHA tries to fix."],
                 a_say="Every revision came after an earthquake proved the map wrong. Koyna and Latur both struck regions "
                       "believed to be quiet. A map built only from past observations cannot see what hasn't happened "
                       "yet, and that is precisely the weakness that P E H A, with its possible maximum magnitudes and its "
                       "full accounting of uncertainty, is designed to fix.",
                 width=12)
        self.clear_all()

        # Table 2.8
        hd = self.headline("Table 2.8: zones and intensities in each edition of IS 1893")
        self.play(FadeIn(hd))
        rows = [["Intensity", "1962 (MMI)", "1966 (MMI)", "1970 (MSK)", "2002 (MSK)"],
                ["< V", "0", "0", "I (≤ V)", "II (≤ VI)"],
                ["V", "I", "I", "I", "II"],
                ["VI", "II", "II", "II", "II"],
                ["VII", "III", "III", "III", "III"],
                ["VIII", "IV", "IV", "IV", "IV"],
                ["IX", "V", "V", "V (≥ IX)", "V (≥ IX)"],
                ["X", "VI", "VI", "V", "V"]]
        tb = table(rows, col_w=[2.2, 2.4, 2.4, 2.6, 2.6], size=21).shift(DOWN * 0.3)
        self.say("Table two point eight summarises how the zones and intensity levels changed with each edition. Read it "
                 "column by column, and you can watch the zones merge, from seven, to five, to four.")
        self.play(FadeIn(tb))
        self.sync()
        self.clear_all()

        # latest PEHA
        self.set_corner("2.4.4.2  Latest PEHA-based hazard")
        hd = self.headline("2.4.4.2  The latest PEHA-based hazard")
        self.play(FadeIn(hd))
        facts = VGroup(bullet_text("full PEHA on a 0.1° × 0.1° grid across India (DEHA as a minimum floor)", 24),
                       bullet_text("catalogue of 69,519 earthquakes, homogenised and declustered", 24),
                       bullet_text("33 seismogenic source regions", 24),
                       bullet_text("different attenuation relations for Himalayan, peninsular, subduction regions", 24),
                       bullet_text("logic tree for uncertainty; site effects included", 24),
                       bullet_text("PGA for a 2,475-year return period, then boundaries smoothed into 5 zones", 24)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        self.say("The latest hazard map comes from a full P E H A, done on a grid of point one degree by point one degree "
                 "across the whole country, with D E H A used to ensure a minimum hazard where the probabilistic values are "
                 "low. Over sixty-nine thousand five hundred earthquakes were homogenised and declustered into thirty-three "
                 "source regions. Different attenuation relations were used for the Himalaya, peninsular India and the "
                 "subduction zones, with a logic tree for uncertainty, and site effects included. The result: peak ground "
                 "acceleration, P G A, for a return period of two thousand four hundred and seventy-five years, smoothed "
                 "into five zones.")
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in facts], lag_ratio=0.35), run_time=4)
        self.sync()
        self.clear_all()

        hd = self.headline("Zone PGA values (g): old versus new drafts")
        self.play(FadeIn(hd))
        zones = ["II", "III", "IV", "V", "VI"]
        old = [0.10, 0.16, 0.24, 0.36, None]
        d23 = [0.15, 0.30, 0.45, 0.60, 0.75]
        d25 = [0.15, 0.25, 0.35, 0.50, 0.75]
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 0.8, 0.2], x_length=9, y_length=4, axis_config={"color": MUTED}, tips=False,
                  y_axis_config={"include_numbers": True, "font_size": 20, "decimal_number_config": {"num_decimal_places": 1}}).shift(DOWN * 0.6)
        self.play(Create(ax))
        bars = VGroup()
        for series, (vals, c, off) in enumerate([(old, MUTED, -0.27), (d23, BLUE_C, 0.0), (d25, ACCENT, 0.27)]):
            for i, v in enumerate(vals):
                if v is None:
                    continue
                b = Rectangle(width=0.25, height=v / 0.8 * 4, fill_color=c, fill_opacity=0.8, stroke_width=0)
                b.move_to(ax.c2p(i + 0.5 + off, 0), aligned_edge=DOWN)
                bars.add(b)
        zl = VGroup(*[Text(f"zone {z}", font_size=20).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.15) for i, z in enumerate(zones)])
        leg = VGroup(Text("2002 / 2016 editions", font_size=20, color=MUTED), Text("2023 draft", font_size=20, color=BLUE_C),
                     Text("2025 draft", font_size=20, color=ACCENT)).arrange(DOWN, aligned_edge=LEFT).to_corner(UR, buff=0.5).shift(DOWN * 0.9)
        self.say("Here are the numbers. The widely circulated twenty twenty-three draft gave P G A values of nought point "
                 "one five, point three, point four five, point six and point seven five g, for zones two to six. The "
                 "latest twenty twenty-five draft revised them to nought point one five, point two five, point three "
                 "five, point five and point seven five g. Compare with the current values, from the two thousand and "
                 "two and two thousand sixteen editions: point one, point one six, point two four and point three six g. "
                 "The current values are substantially low in the moderate to high zones, largely for the reasons we "
                 "just saw in section two point four point three.")
        self.play(FadeIn(zl), FadeIn(leg), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05), run_time=3)
        self.sync()
        self.clear_all()

        # Eqs 2.6, 2.6.1
        hd = self.headline("The site-specific hazard function (Eq. 2.6)")
        self.play(FadeIn(hd))
        e26 = MathTex(r"P\big(PGA>im \text{ in } T_D \text{ years};\,L\big)=1-\exp\!\big(-\lambda_{im}(L)\,T_D\big)", font_size=38).shift(UP * 1.6)
        e261 = MathTex(r"\lambda_{im}=\sum_{i=1}^{N_G} n_i(M_{min})\int\!\!\int P\big(PGA>im\,|\,r,m\big)\,f_{R_i|M}(r|m)\,f_{M_i}(m)\,dr\,dm", font_size=32).next_to(e26, DOWN, buff=0.5)
        leg = VGroup(Text("λ_im: mean annual rate of exceedance = 1 / T_R", font_size=22),
                     Text("n_i(M_min): smoothed earthquake activity rate of grid cell i", font_size=22),
                     Text("background: earthquakes as a Poisson process in time", font_size=20, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(e261, DOWN, buff=0.5)
        self.say("For each grid cell, the hazard function, equation two point six, gives the probability that P G A exceeds "
                 "im in T D years: one minus the exponential of minus lambda times T D. Lambda im is the mean annual rate "
                 "of exceedance, the reciprocal of the return period, and equation two point six point one builds it, "
                 "just like equation two point five, summing the contribution of every grid cell weighted by its "
                 "smoothed earthquake activity rate n i.")
        self.play(Write(e26))
        self.play(Write(e261), FadeIn(leg))
        self.sync()
        self.why("Where does 1 - exp(-λ T_D) come from?",
                 ["Treat earthquakes as random, independent events in time: a Poisson process.",
                  "The chance of NO exceedance in T_D years is exp(-λ T_D).",
                  "So the chance of at least one is 1 - exp(-λ T_D).",
                  "Check: λ = 1/2475, T_D = 50 gives 1 - exp(-0.0202) = 2.0% in 50 years."],
                 a_say="It comes from treating exceedances as random, independent events in time, which is called a Poisson "
                       "process. For a Poisson process with rate lambda, the chance of no event in T D years is e to the "
                       "minus lambda T D, so the chance of at least one is one minus that. Let's check a famous number: a "
                       "return period of twenty four seventy-five years, over fifty years, gives one minus e to the minus "
                       "nought point nought two, which is two percent. So the twenty four seventy-five year earthquake is "
                       "the one with a two percent chance of being exceeded in fifty years. You'll hear that phrase "
                       "everywhere!",
                 width=12.5)
        self.clear_all()

        # Eq 2.7 and 2.8
        hd = self.headline("Eqs 2.7 and 2.8: the Standard-based hazard function")
        self.play(FadeIn(hd))
        e27 = MathTex(r"im = im_{2475}\left(\frac{T_R}{2475}\right)^{k_i}", font_size=40).to_edge(LEFT, buff=0.6).shift(UP * 1.7)
        e28 = MathTex(r"P\big(IM_{Std}>im;\,z_i\big)=1-\exp\!\left[-\frac{T_D}{2475}\left(\frac{im}{im_{2475}}\right)^{-1/k_i}\right]", font_size=36).next_to(e27, DOWN, buff=0.5, aligned_edge=LEFT)
        kk = MathTex(r"k_i=\begin{cases}0.42, & z_i\in\{II,\,III\}\\ 0.26, & z_i\in\{IV,\,V,\,VI\}\end{cases}", font_size=34).next_to(e28, DOWN, buff=0.45, aligned_edge=LEFT)
        self.say("Finally, for each zone, a simple scaling rule was fitted to the site results, equation two point seven: "
                 "the intensity for any return period T R equals the twenty four seventy-five year intensity times T R "
                 "over twenty four seventy-five, to the power k i, a zone-specific factor. Turn it around, put it into "
                 "equation two point six, and you get equation two point eight: a simple, zone-specific hazard function. "
                 "k i is nought point four two for zones two and three, and nought point two six for zones four, five and "
                 "six. The thesis calls this the Standard-based hazard function, and it will power all the risk "
                 "calculations later in the thesis. So let's get a real feel for it.")
        self.play(Write(e27))
        self.play(Write(e28))
        self.play(Write(kk))
        self.sync()
        self.clear_all()
        hd = self.headline("What k does: the slope of the hazard curve")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0.25, 1.75, 0.25], y_range=[0, 0.4, 0.1], x_length=6.6, y_length=4.3, axis_config={"color": MUTED}, tips=False,
                  x_axis_config={"include_numbers": True, "font_size": 20, "decimal_number_config": {"num_decimal_places": 2}},
                  y_axis_config={"include_numbers": True, "font_size": 20, "decimal_number_config": {"num_decimal_places": 1}}).shift(DOWN * 0.5 + LEFT * 2.5)
        xl = MathTex(r"im/im_{2475}", font_size=28).next_to(ax.x_axis, DOWN, buff=0.5)
        yl = Text("probability of exceedance in 50 years", font_size=20).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT)

        def P50(r, k):
            return 1 - np.exp(-(50 / 2475) * r ** (-1 / k))
        c1 = ax.plot(lambda r: P50(r, 0.42), x_range=[0.26, 1.75, 0.005], color=BLUE_C)
        c2 = ax.plot(lambda r: P50(r, 0.26), x_range=[0.435, 1.75, 0.005], color=RED_C)
        l1 = MathTex(r"k=0.42\ (\text{zones II, III})", font_size=28, color=BLUE_C)
        l2 = MathTex(r"k=0.26\ (\text{zones IV, V, VI})", font_size=28, color=RED_C)
        t1 = MathTex(r"0.42:\ T_R = 475\ \text{yr}\ (10\%\ \text{in 50 yr})", font_size=28, color=BLUE_C)
        t2 = MathTex(r"0.26:\ T_R = 172\ \text{yr}\ (25\%\ \text{in 50 yr})", font_size=28, color=RED_C)
        hl = Text("at half the 2475-yr intensity:", font_size=22)
        side = VGroup(l1, l2, hl, t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        hl.shift(DOWN * 0.3); t1.shift(DOWN * 0.3); t2.shift(DOWN * 0.3)
        side.scale_to_fit_width(min(side.width, 5.0)).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(c1), FadeIn(l1), Create(c2), FadeIn(l2))
        dot = Dot(ax.c2p(1, P50(1, 0.42)), color=ACCENT)
        dl = Text("both: 2% in 50 years", font_size=20, color=ACCENT).next_to(dot, UR, buff=0.1)
        self.say("Here are the two curves, for a fifty-year design life, plotted against im divided by the twenty four "
                 "seventy-five year value. At a ratio of one, both curves pass through two percent in fifty years, of "
                 "course: that's how im twenty four seventy-five is defined.")
        self.play(FadeIn(dot), FadeIn(dl))
        self.sync()
        h1 = Dot(ax.c2p(0.5, P50(0.5, 0.42)), color=BLUE_C)
        h2 = Dot(ax.c2p(0.5, P50(0.5, 0.26)), color=RED_C)
        self.say("But look at half the twenty four seventy-five year intensity. In zones two and three, half of it has a "
                 "return period of four hundred and seventy-five years: ten percent in fifty years. In the high zones, half "
                 "of it comes back every hundred and seventy-two years: twenty-five percent in fifty years! The high-zone "
                 "curve is flatter in im. Its rare earthquakes are not much stronger than its common ones, so moderate "
                 "shaking is far more frequent relative to the design level.")
        self.play(FadeIn(h1), FadeIn(h2), FadeIn(hl), Write(t1), Write(t2))
        self.sync()
        self.why("Why does this matter for the rest of the thesis?",
                 ["Two zones designed for the same 2475-yr intensity ratio",
                  "see very different amounts of moderate shaking.",
                  "Risk adds up the whole curve, not one point on it,",
                  "so the same 'uniform hazard' design gives different risk: Chapter 1's problem!"],
                 a_say="Because two zones designed for the same point on the hazard curve experience very different amounts "
                       "of moderate shaking over their lives. Risk adds up the whole hazard curve, not just one point on "
                       "it. So the same uniform hazard design leads to different risk in different zones. That's exactly "
                       "the problem we met in Chapter One, and the reason this thesis designs for uniform risk instead. "
                       "Isn't it neat how it all connects?",
                 width=12.5)
        self.clear_all()
        self.recap(["India's zone map was redrawn after Koyna 1967 and Latur 1993",
                    "new drafts: full PEHA, 5 zones, PGA for 2475 years",
                    "Eq. 2.8: a simple hazard function for each zone",
                    "k = 0.42 (II, III) or 0.26 (IV to VI) sets the slope"],
                   "Last recap for hazard! India's map grew up one earthquake at a time, and the new drafts finally use a "
                   "full P E H A. Equation two point eight packs each zone's hazard into one neat formula, and k sets how "
                   "steep it is. Next up: how do we actually check whether a pier survives all this shaking? See you "
                   "there!")
