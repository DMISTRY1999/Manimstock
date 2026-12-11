"""Chapter 1 (Introduction), part D: can no-collapse design be collapse-proof (1.1.3), risk-based
design and risk-targeted vs uniform risk (1.2, 1.2.1), intent of the study (1.3), organisation
of the thesis (1.4), and a closing recap with questions."""
import sys
from pathlib import Path

from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common.lecture import *  # noqa: E402,F401,F403


# =============================================================================
class C1S10_CollapseProof(LectureScene):
    def construct(self):
        self.section_title("1.1.3", "Does no-collapse design ensure collapse-proof structures?",
                           "demand, capacity, and the probability that one beats the other")
        self.say("Section one point one point three asks an uncomfortable question. Does no-collapse "
                 "design ensure collapse-proof structures? The thesis's answer is no, and the reasoning "
                 "is worth following carefully, because it leads straight to the idea of risk.")
        self.sync()
        self.clear_all()

        hd = self.headline("No-collapse design: demand must not exceed capacity")
        self.play(FadeIn(hd))
        rule = MathTex(r"\Delta_d", r"\;\le\;", r"\Delta_c", font_size=60).shift(UP * 1.6)
        rule[0].set_color(RED_C)
        rule[2].set_color(BLUE_C)
        self.say("No-collapse design rests on one simple rule: the displacement demand from the "
                 "earthquake, delta d, must not exceed the displacement capacity of the structure, "
                 "delta c.")
        self.play(Write(rule))
        self.sync()
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 0.45, 0.1], x_length=10, y_length=3.2,
                  axis_config={"color": MUTED}, tips=False).shift(DOWN * 1.4)
        xl = Text("displacement", font_size=22, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
        self.say("But neither number is known exactly. Given the high uncertainty in the earthquake "
                 "hazard and in structural behaviour, our estimate of the demand is really a "
                 "distribution, not a number. The capacity is uncertain too: material strengths vary, "
                 "construction varies, our models are imperfect.")
        self.play(Create(ax), FadeIn(xl))
        dem = ax.plot(lambda x: norm.pdf(x, 3.6, 1.1), x_range=[0, 10, 0.02], color=RED_C, stroke_width=4)
        cap = ax.plot(lambda x: norm.pdf(x, 6.6, 1.0), x_range=[0, 10, 0.02], color=BLUE_C, stroke_width=4)
        dl = Text("demand", font_size=24, color=RED_C).next_to(ax.c2p(3.6, 0.37), UP, buff=0.05)
        cl = Text("capacity", font_size=24, color=BLUE_C).next_to(ax.c2p(6.6, 0.4), UP, buff=0.05)
        self.play(Create(dem), FadeIn(dl))
        self.play(Create(cap), FadeIn(cl))
        self.sync()
        ov = ax.get_area(dem, x_range=[4.9, 10], color=PURPLE_C, opacity=0.5)
        ov2 = ax.get_area(cap, x_range=[0, 5.4], color=PURPLE_C, opacity=0.5)
        ol = MathTex(r"P(\Delta_d>\Delta_c)>0", font_size=40, color=PURPLE_C).next_to(rule, DOWN, buff=0.3)
        self.say("Where the two curves overlap, there is a chance that this particular earthquake "
                 "demands more than this particular structure can give. That chance is the probability "
                 "of collapse, the probability that delta d exceeds delta c. However far apart we push "
                 "the curves, their tails still overlap a little.")
        self.play(FadeIn(ov), FadeIn(ov2), Write(ol))
        self.sync()
        self.why("Why not design for the maximum possible earthquake, and be done?",
                 ["We do not know the maximum credible earthquake.",
                  "Historical records in a region are short (remember the wind).",
                  "Fault mechanisms are not fully understood.",
                  "So collapse-proof design is theoretically unattainable."],
                 a_say="Because nobody knows what the maximum possible earthquake is. The thesis gives two "
                       "reasons. The historical data on the largest earthquakes in a region are limited, "
                       "exactly the epistemic problem we saw with ten years of wind records. And our "
                       "understanding of fault mechanisms is still insufficient. So the maximum credible "
                       "earthquake remains unknown, and designing a truly collapse-proof structure is "
                       "theoretically unattainable. Even a design that accounts for every known "
                       "uncertainty cannot guarantee safety with certainty.",
                 width=12.5)
        self.clear_all()

        # --- design life and probability of exceedance
        hd = self.headline("What we can do: a small probability within the design life")
        self.play(FadeIn(hd))
        self.say("What we can do is practical. A structure has a finite design life, say fifty or "
                 "one hundred years. Within that life, we can ensure no collapse for a level of "
                 "earthquake intensity that has a sufficiently low probability of being exceeded. Let "
                 "me give you the standard tool for that, which is background you will need later.")
        self.sync()
        eqs = VGroup(
            MathTex(r"\lambda=\frac{1}{T_R}", r"\quad\text{(mean annual rate of exceedance)}", font_size=38),
            MathTex(r"P(\text{at least one exceedance in } t \text{ years})", r"=1-e^{-t/T_R}", font_size=38),
        ).arrange(DOWN, buff=0.45).shift(UP * 1.3)
        self.say("Suppose earthquakes stronger than some intensity occur, on average, once every T R "
                 "years. T R is called the return period, and one over T R is the mean annual rate "
                 "of exceedance, lambda. If such events occur randomly and independently in time, "
                 "which is the Poisson model, then the probability of at least one exceedance in t "
                 "years is one minus e to the power minus t over T R.")
        self.play(Write(eqs[0]))
        self.play(Write(eqs[1]))
        self.sync()
        ax = Axes(x_range=[0, 200, 25], y_range=[0, 0.4, 0.1], x_length=7.5, y_length=2.8,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 18}, tips=False).shift(DOWN * 1.4 + LEFT * 2)
        xl = Text("design life t (years)", font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.35)
        c475 = ax.plot(lambda t: 1 - np.exp(-t / 475), x_range=[0, 200, 1], color=ACCENT)
        c2475 = ax.plot(lambda t: 1 - np.exp(-t / 2475), x_range=[0, 200, 1], color=GREEN_C)
        self.play(Create(ax), FadeIn(xl))
        self.play(Create(c475), Create(c2475))
        p1 = Dot(ax.c2p(50, 1 - np.exp(-50 / 475)), color=ACCENT)
        p2 = Dot(ax.c2p(50, 1 - np.exp(-50 / 2475)), color=GREEN_C)
        nums = VGroup(MathTex(r"T_R=475:\;\;P_{50}\approx 10\%", font_size=34, color=ACCENT),
                      MathTex(r"T_R=2475:\;\;P_{50}\approx 2\%", font_size=34, color=GREEN_C)).arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.5)
        self.say("Two famous numbers come from this formula. An earthquake with a return period of four "
                 "hundred and seventy-five years has about a ten percent chance of being exceeded in "
                 "fifty years. One with a return period of two thousand four hundred and seventy-five "
                 "years has about a two percent chance in fifty years. You will meet these numbers in "
                 "design codes all over the world.")
        self.play(FadeIn(p1), FadeIn(p2), Write(nums))
        self.sync()
        self.say("But look at the curves. They never touch zero. However rare the design earthquake, "
                 "the possibility of an earthquake exceeding the design intensity always exists.")
        self.play(Indicate(nums, color=RED_C))
        self.sync()
        self.clear_all()

        # --- the critical question
        q = Text("If the chance of collapse is never zero,", font_size=38, color=INK)
        q2 = Text("what IS the probability of collapse?", font_size=44, color=ACCENT, weight=BOLD)
        grp = VGroup(q, q2).arrange(DOWN, buff=0.3)
        self.say("And this leads to the critical question of the whole thesis. If the chance of collapse "
                 "is never zero, what is the probability of collapse?")
        self.play(Write(q), run_time=1.5)
        self.play(Write(q2), run_time=1.5)
        self.sync()
        self.play(grp.animate.scale(0.6).to_edge(UP, buff=0.6))
        self.say("That question turns our attention to the risk of collapse, which can be quantified as "
                 "a probabilistic estimate. Let me give you a preview of how, because Chapter Four is "
                 "built on it.")
        self.sync()
        # hazard and fragility preview
        axH = Axes(x_range=[0, 1.2, 0.2], y_range=[-5, -1, 1], x_length=4.2, y_length=2.8,
                   axis_config={"color": MUTED}, tips=False).move_to(LEFT * 4.4 + DOWN * 0.8)
        axF = Axes(x_range=[0, 1.2, 0.2], y_range=[0, 1, 0.5], x_length=4.2, y_length=2.8,
                   axis_config={"color": MUTED}, tips=False).move_to(DOWN * 0.8)
        axR = Axes(x_range=[0, 1.2, 0.2], y_range=[0, 1, 0.5], x_length=3.4, y_length=2.8,
                   axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 4.6 + DOWN * 0.8)
        haz = axH.plot(lambda x: np.log10(0.02 * np.exp(-6 * x) + 1e-5), x_range=[0.02, 1.2, 0.01], color=RED_C)
        fra = axF.plot(lambda x: norm.cdf(np.log(x / 0.55) / 0.4), x_range=[0.01, 1.2, 0.01], color=BLUE_C)
        def integrand(x):
            dl = 0.02 * 6 * np.exp(-6 * x)
            return norm.cdf(np.log(x / 0.55) / 0.4) * dl
        mx = max(integrand(x) for x in np.linspace(0.01, 1.2, 300))
        intg = axR.plot(lambda x: integrand(x) / mx, x_range=[0.01, 1.2, 0.01], color=PURPLE_C)
        area = axR.get_area(intg, x_range=[0.01, 1.2], color=PURPLE_C, opacity=0.4)
        tH = Text("hazard: how often each\nintensity is exceeded", font_size=18, color=RED_C).next_to(axH, UP, buff=0.1)
        tF = Text("fragility: chance of collapse\nif that intensity occurs", font_size=18, color=BLUE_C).next_to(axF, UP, buff=0.1)
        tR = Text("product, summed:\nthe risk", font_size=18, color=PURPLE_C).next_to(axR, UP, buff=0.1)
        lH = Text("intensity (e.g. PGA)", font_size=16, color=MUTED).next_to(axH, DOWN, buff=0.1)
        lF = Text("intensity", font_size=16, color=MUTED).next_to(axF, DOWN, buff=0.1)
        lR = Text("intensity", font_size=16, color=MUTED).next_to(axR, DOWN, buff=0.1)
        self.say("Two ingredients. First, the seismic hazard curve of the site: how often, per year, "
                 "each level of shaking intensity is exceeded. Stronger shaking, rarer. Plotted on a "
                 "log scale, it falls steeply.")
        self.play(Create(axH), Create(haz), FadeIn(tH), FadeIn(lH))
        self.sync()
        self.say("Second, the fragility curve of the structure: if shaking of a given intensity "
                 "happens, what is the probability of collapse? Weak shaking, almost zero. Very strong "
                 "shaking, almost certain.")
        self.play(Create(axF), Create(fra), FadeIn(tF), FadeIn(lF))
        self.sync()
        self.say("Multiply the fragility by how frequently each intensity occurs, and add up over all "
                 "intensities. The result is the mean annual rate of collapse: the risk.")
        self.play(Create(axR), Create(intg), FadeIn(area), FadeIn(tR), FadeIn(lR))
        risk = MathTex(r"\lambda_{C}=\int P(C\mid IM=x)\,\left|\frac{d\lambda_{IM}(x)}{dx}\right|\,dx",
                       font_size=40, color=ACCENT).to_edge(DOWN, buff=0.55)
        self.play(Write(risk))
        self.sync()
        self.say("Lambda C equals the integral of the probability of collapse given an intensity x, "
                 "times the absolute slope of the hazard curve at x. Do not worry if this feels fast. "
                 "We will build every piece of it slowly in Chapters Two and Four. For now, take away "
                 "the key point of Section one point one point three: theoretical risk estimates are "
                 "never zero, but they can be kept within acceptable limits. Those limits are "
                 "subjective, and depend on several factors, which the thesis discusses in Section two "
                 "point three of Chapter Two.")
        self.sync()
        self.clear_all()
        self.check("Can a pier designed to the no-collapse philosophy have exactly zero "
                   "probability of collapse?",
                   ["No. Hazard and capacity are both uncertain, so their distributions overlap.",
                    "Design can only keep the collapse risk within an acceptable limit."],
                   q_say="One question before we move on. Can a pier designed to the no-collapse "
                         "philosophy have exactly zero probability of collapse?",
                   a_say="No. The ground motion it will meet is uncertain, and so is its own capacity. "
                         "The two distributions always overlap a little, so the probability of collapse "
                         "is never zero. What design can do is keep it within an acceptable limit.")


# =============================================================================
class C1S11_RiskBased(LectureScene):
    def construct(self):
        self.section_title("1.2", "Risk-based design",
                           "and why the thesis wants risk to be uniform")
        self.say("Section one point two, risk-based design. Besides the risk of collapse, the risks of "
                 "other damage states may also matter: slight damage, moderate damage, extensive "
                 "damage. And risk can be expressed in words that matter to people who are not "
                 "engineers.")
        self.sync()
        self.clear_all()

        hd = self.headline("Risk in technical and non-technical terms")
        self.play(FadeIn(hd))
        tech = VGroup(Text("Technical", font_size=28, color=BLUE_C, weight=BOLD),
                      *[bullet_text(t, 24) for t in ["risk of collapse", "risk of each damage state",
                                                       "(slight, moderate, extensive...)"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        non = VGroup(Text("Non-technical", font_size=28, color=ACCENT, weight=BOLD),
                     *[bullet_text(t, 24) for t in ["loss of life (fatalities)", "economic loss",
                                                      "downtime (how long the bridge is closed)"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(tech, non).arrange(RIGHT, buff=1.5, aligned_edge=UP).shift(UP * 0.4)
        who = Text("owners  |  stakeholders  |  policymakers", font_size=26, color=PURPLE_C).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(tech))
        self.play(FadeIn(non))
        self.say("Fatalities, economic loss, downtime. These are the terms that owners, stakeholders "
                 "and policymakers care about. They are the people directly accountable for the "
                 "consequences of a structural failure, or responsible for policy before an earthquake "
                 "and for decisions after it. The idea of risk-based earthquake-resistant design "
                 "originated from exactly this need. The thesis gives the formal comparison of design "
                 "approaches later, in Section two point one.")
        self.play(FadeIn(who))
        self.sync()
        self.clear_all()

        # --- risk-targeted
        hd = self.headline("1.2.1  Risk-targeted design")
        self.play(FadeIn(hd))
        self.say("Section one point two point one compares two flavours of risk-based design. The first "
                 "is risk-targeted design. Each owner or policymaker sets a specific target risk, and "
                 "the structure is designed to achieve it.")

        def bridge(color, label, pos):
            deck = Rectangle(width=3.6, height=0.22, fill_color=color, fill_opacity=0.9, stroke_width=0)
            p = Rectangle(width=0.22, height=1.2, fill_color=CONCRETE, fill_opacity=0.9, stroke_width=0).next_to(deck, DOWN, buff=0)
            g = Line(LEFT * 2, RIGHT * 2, color=MUTED).next_to(p, DOWN, buff=0)
            t = Text(label, font_size=22, color=color).next_to(g, DOWN, buff=0.15)
            return VGroup(deck, p, g, t).move_to(pos)
        b1 = bridge(GREEN_C, "two-span bridge on a local road", LEFT * 3.4 + UP * 0.5)
        b2 = bridge(RED_C, "similar bridge on a national highway", RIGHT * 3.4 + UP * 0.5)
        self.play(FadeIn(b1), FadeIn(b2))
        self.sync()
        self.say("The thesis's example. Two owners, two similar two-span single-column bridges, in the "
                 "same location. One bridge is on a local road; the other is on a national highway. The "
                 "first owner may be willing to accept a higher risk than the second. Why? Because of "
                 "the relative importance of the roads. A national highway is a lifeline after an "
                 "earthquake. This points to a practical need: design that depends on the category of "
                 "the bridge.")
        r1 = Text("accepts higher risk", font_size=24, color=GREEN_C).next_to(b1, DOWN, buff=0.4)
        r2 = Text("accepts lower risk", font_size=24, color=RED_C).next_to(b2, DOWN, buff=0.4)
        self.play(FadeIn(r1), FadeIn(r2))
        self.sync()
        self.say("This flexibility is the efficiency of risk-based design: it meets individual needs "
                 "while keeping the fundamental principle of safety. But it has a side effect.")
        self.sync()
        self.clear_all()

        # --- risk scatter along a log axis
        hd = self.headline("Same category, scattered risks")
        self.play(FadeIn(hd))
        nl = NumberLine(x_range=[-5, -2, 1], length=11, color=MUTED, include_numbers=False).shift(DOWN * 0.4)
        ticks = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=30).next_to(nl.n2p(k), DOWN) for k in range(-5, -1)])
        cap = Text("annual risk of collapse (log scale)", font_size=22, color=MUTED).next_to(nl, DOWN, buff=0.8)
        self.play(Create(nl), FadeIn(ticks), FadeIn(cap))
        rng = np.random.default_rng(2)
        vals = rng.uniform(-4.8, -2.2, 14)
        dots = VGroup(*[Dot(nl.n2p(v) + UP * (0.35 + 0.25 * (i % 4)), color=RED_C, radius=0.1) for i, v in enumerate(vals)])
        self.say("Imagine many national-highway bridges, each designed by risk-targeted design to its "
                 "own owner's wishes. Place each on this axis, by its annual risk of collapse. Within "
                 "the same category, the risks are scattered over two or three orders of magnitude. "
                 "The thesis says it plainly: variability in risk among bridges of the same category "
                 "compromises the category-wise uniformity in risk.")
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.15), run_time=3)
        self.sync()

        ub = nl.n2p(-3.0)
        lb = nl.n2p(-3.7)
        band = Rectangle(width=ub[0] - lb[0], height=1.6, fill_color=GREEN_C, fill_opacity=0.18,
                         stroke_color=GREEN_C).move_to((ub + lb) / 2 + UP * 0.7)
        ul = Text("acceptable\nupper bound", font_size=20, color=RED_C).next_to(band, UR, buff=0.05).shift(DOWN * 0.3)
        ll = Text("target\nlower bound", font_size=20, color=BLUE_C).next_to(band, UL, buff=0.05).shift(DOWN * 0.3)
        self.say("Uniform risk-based design asks for something stronger. For a given category, the risk "
                 "must stay below an acceptable upper bound, and also above a target lower bound. "
                 "Every bridge of that category then lands inside the same narrow band.")
        self.play(FadeIn(band), FadeIn(ul), FadeIn(ll))
        newpos = [nl.n2p(rng.uniform(-3.65, -3.05)) + UP * (0.35 + 0.25 * (i % 4)) for i in range(len(dots))]
        self.play(*[d.animate.move_to(p).set_color(GREEN_C) for d, p in zip(dots, newpos)], run_time=3)
        self.sync()

        self.why("An upper bound is obvious. Why insist on a lower bound too?",
                 ["Without it, some bridges are far safer than others of the same category.",
                  "That breaks the predictability that uniformity is for,",
                  "and spends money that the network needed elsewhere."],
                 a_say="The upper bound is about safety, and nobody argues with it. The lower bound is "
                       "about uniformity. If some bridges of a category are far safer than the target, "
                       "the risk across the category is no longer uniform, and the whole point of "
                       "uniformity, being able to predict what an earthquake will do to the network, is "
                       "lost. There is a resource argument too: over-designed bridges spend money that "
                       "could have improved other parts of the network.",
                 width=12.5)
        self.clear_all()

        # --- why uniformity: recovery & budget
        hd = self.headline("Why category-wise uniform risk is valuable")
        self.play(FadeIn(hd))
        self.say("The thesis explains why category-wise uniformity in risk is essential, especially for "
                 "post-earthquake recovery and budget allocation. Picture a region's road network, with "
                 "highway bridges in red and local-road bridges in green.")
        rng = np.random.default_rng(12)
        pts_h = [np.array([x, 0.9 * np.sin(x / 1.7) + 0.6, 0]) for x in np.linspace(-5.5, 5.5, 9)]
        pts_l = [np.array([rng.uniform(-5.5, 5.5), rng.uniform(-2.6, -0.4), 0]) for _ in range(14)]
        road_h = VMobject(color=RED_C, stroke_width=6).set_points_smoothly(pts_h)
        hb = VGroup(*[Square(0.28, color=RED_C, fill_opacity=0.9).move_to(p) for p in pts_h])
        lb_ = VGroup(*[Square(0.22, color=GREEN_C, fill_opacity=0.9).move_to(p) for p in pts_l])
        self.play(Create(road_h), FadeIn(hb), FadeIn(lb_))
        self.sync()
        self.say("With uniform risk in each category, the consequences of an earthquake can be "
                 "anticipated in advance. Planners know roughly what fraction of highway bridges, and "
                 "what fraction of local bridges, will need attention. That enables better "
                 "preparedness, and efficient distribution of resources in the aftermath. Stakeholders "
                 "can prioritise based on anticipated outcomes, rather than reacting impulsively to a "
                 "random pattern of failures.")
        eqk = Circle(radius=0.2, color=ACCENT).move_to(LEFT * 1 + DOWN * 0.8)
        self.play(eqk.animate.scale(30).set_stroke(opacity=0), run_time=2)
        for sq in list(hb)[::4] + list(lb_)[::3]:
            self.play(sq.animate.set_fill(ACCENT), run_time=0.3)
        self.sync()
        core = box_label("keep risk BELOW an acceptable upper bound AND ABOVE a target lower bound",
                         color=ACCENT, size=24, fill=0.25).to_edge(DOWN, buff=0.35)
        self.say("So the core intent of category-wise uniform risk-based design is not only to keep the "
                 "risk below an acceptable upper bound, but also above a target lower bound, so that "
                 "risk estimates stay uniform for a given category.")
        self.play(FadeIn(core))
        self.sync()
        self.clear_all()


# =============================================================================
class C1S12_IntentOrganisation(LectureScene):
    def construct(self):
        self.section_title("1.3", "Intent of the study")
        self.say("Section one point three states the intent of the study. Given the importance of "
                 "uniform risk for bridges of the same category in a region, the primary intent is to "
                 "develop a category-wise uniform risk-based earthquake-resistant design procedure for "
                 "single-column reinforced concrete bridge piers.")
        self.sync()
        self.clear_all()

        hd = self.headline("What the thesis sets out to build")
        self.play(FadeIn(hd))
        big = Ellipse(width=10, height=4.6, color=PURPLE_C, fill_opacity=0.08).shift(DOWN * 0.5)
        bl = Text("uniform risk-based design (set by design Standards)", font_size=24, color=PURPLE_C).next_to(big.get_top(), DOWN, buff=0.55)
        small = Ellipse(width=4.4, height=2.0, color=ACCENT, fill_opacity=0.12).shift(DOWN * 0.8)
        sl = Text("risk-targeted design\n(owner's choice)", font_size=22, color=ACCENT).move_to(small)
        self.say("The procedure aims to keep risk uniform across a country or region for a given bridge "
                 "category, giving consistent structural performance according to category. And note "
                 "how the two flavours relate. Risk-targeted design can be seen as a subset of uniform "
                 "risk-based design. Owners still have flexibility in their risk levels, but only within "
                 "the acceptable and target limits defined by the design Standards.")
        self.play(Create(big), FadeIn(bl))
        self.play(Create(small), FadeIn(sl))
        self.sync()
        self.clear_all()

        # --- Tri-NRHA explained
        hd = self.headline("The engine: Tri-NRHA")
        self.play(FadeIn(hd))
        parts = VGroup(
            box_label("Tri-directional", color=GREEN_C, size=28, w=3.6, h=0.8),
            box_label("Nonlinear", color=BLUE_C, size=28, w=3.6, h=0.8),
            box_label("Response History", color=RED_C, size=28, w=3.6, h=0.8),
            box_label("Analysis", color=MUTED, size=28, w=3.6, h=0.8),
        ).arrange(RIGHT, buff=0.2).shift(UP * 1.7)
        if parts.width > 13:
            parts.scale_to_fit_width(13)
        self.say("To estimate structural performance and the resulting risk, the procedure uses "
                 "tri-directional nonlinear response history analysis, abbreviated Tri N R H A. Let me "
                 "unpack each word.")
        self.play(LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=0.3), run_time=2)
        self.sync()

        # tri-directional
        o = LEFT * 4.5 + DOWN * 1.5
        xa = Arrow(o, o + RIGHT * 1.6, buff=0, color=GREEN_C)
        ya = Arrow(o, o + UR * 1.0, buff=0, color=GREEN_C)
        za = Arrow(o, o + UP * 1.6, buff=0, color=GREEN_C)
        xt = Text("horizontal 1", font_size=18, color=GREEN_C).next_to(xa, DOWN, buff=0.05)
        yt = Text("horizontal 2", font_size=18, color=GREEN_C).next_to(ya.get_end(), UR, buff=0.05)
        zt = Text("vertical", font_size=18, color=GREEN_C).next_to(za, LEFT, buff=0.05)
        self.say("Tri-directional: ground motion has three components, two horizontal and one "
                 "vertical, and all three are applied to the model at the same time, as in a real "
                 "earthquake. That matters for a bridge, because, as we saw, it has different vibration "
                 "units and load paths in the three directions.")
        self.play(Indicate(parts[0]), GrowArrow(xa), GrowArrow(ya), GrowArrow(za), FadeIn(xt), FadeIn(yt), FadeIn(zt))
        self.sync()
        # nonlinear
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 1.4, 0.5], x_length=3.4, y_length=2.2,
                  axis_config={"color": MUTED}, tips=False).move_to(DOWN * 1.4)
        from scenes_c import pier_backbone  # noqa: E402
        bb = ax.plot(pier_backbone, x_range=[0, 6, 0.02], color=BLUE_C)
        nt = Text("stiffness changes as damage grows", font_size=18, color=BLUE_C).next_to(ax, DOWN, buff=0.1)
        self.say("Nonlinear: the model follows the real backbone behaviour, cracking, yielding, "
                 "softening, rather than a straight elastic line. The stiffness of the pier changes as "
                 "damage grows, so the equation of motion has a k that is no longer a constant.")
        self.play(Indicate(parts[1]), Create(ax), Create(bb), FadeIn(nt))
        self.sync()
        # response history
        axr = Axes(x_range=[0, 10, 2], y_range=[-1.2, 1.2, 1], x_length=3.6, y_length=2.2,
                   axis_config={"color": MUTED}, tips=False).move_to(RIGHT * 4.5 + DOWN * 1.4)
        tt = np.linspace(0, 10, 400)
        rng = np.random.default_rng(3)
        sig = np.zeros_like(tt)
        for _ in range(20):
            f = rng.uniform(0.3, 2)
            sig += rng.normal(0, 1) * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6))
        sig = sig / np.max(np.abs(sig)) * np.minimum(1, tt / 2) * np.exp(-0.08 * np.maximum(0, tt - 5))
        rh = axr.plot_line_graph(tt, sig, line_color=RED_C, add_vertex_dots=False, stroke_width=2)
        rt = Text("solved step by step in time", font_size=18, color=RED_C).next_to(axr, DOWN, buff=0.1)
        self.say("Response history: instead of a shortcut like a response spectrum, the equation of "
                 "motion is solved step by step in time, a hundredth of a second at a time, through an "
                 "entire recorded ground motion. You get the full history of the response: every "
                 "displacement, every force, every cycle of damage.")
        self.play(Indicate(parts[2]), Create(axr))
        self.play(Create(rh), FadeIn(rt), run_time=3, rate_func=linear)
        self.sync()
        self.say("It is the most realistic, and the most expensive, kind of analysis available. The "
                 "thesis uses it for many piers and many ground motions, and that is what allows it to "
                 "compute risk with confidence.")
        self.sync()
        self.clear_all()

        hd = self.headline("The ultimate aim")
        self.play(FadeIn(hd))
        aims = VGroup(box_label("bridge category-wise uniform risk-based design guidelines", color=PURPLE_C, size=26, w=11),
                      box_label("precomputed design charts", color=ACCENT, size=26, w=11),
                      box_label("software tools for practising engineers", color=GREEN_C, size=26, w=11)
                      ).arrange(DOWN, buff=0.35)
        self.say("And the ultimate aim: to contribute to bridge category-wise uniform risk-based design "
                 "guidelines, and to help create precomputed design charts and software tools that "
                 "practising engineers can use directly. In other words, to take all of this research "
                 "and make it usable in a design office.")
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.2) for a in aims], lag_ratio=0.5), run_time=3)
        self.sync()
        self.clear_all()

        # --- 1.4 organisation
        self.section_title("1.4", "Organisation of the thesis")
        self.clear_all()
        hd = self.headline("Six relatively independent chapters, two annexes")
        self.play(FadeIn(hd))
        chs = [
            ("1", "Introduction", "the idea, the intent, the need", MUTED),
            ("2", "Review of literature", "gaps in knowledge, objectives and scope", BLUE_C),
            ("3", "Identifying and quantifying damage", "a method for RC piers, verified; use in performance-based design", RED_C),
            ("4", "Evaluation of risk", "risk with Tri-NRHA; fragility insights; efficient scaling and intensity measure", PURPLE_C),
            ("5", "Category-wise uniform risk-based design", "design procedure; efficient iteration strategies; recommendations for Indian bridges", ACCENT),
            ("6", "Summary and conclusions", "key conclusions and recommendations", GREEN_C),
        ]
        rows = VGroup()
        for n, t, d, c in chs:
            num = Text(n, font_size=30, color=c, weight=BOLD)
            tt_ = Text(t, font_size=25, color=c)
            dd_ = Text(d, font_size=19, color=MUTED)
            txt = VGroup(tt_, dd_).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
            rows.add(VGroup(num, txt).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.3 + LEFT * 0.5)
        if rows.height > 6.0:
            rows.scale_to_fit_height(6.0)
        narr = [
            "Section one point four lays out the thesis. Chapter One, which you have just seen, "
            "introduces the broad idea and intent of the study, and the need for the research.",
            "Chapter Two is a concise review of the literature. It identifies the gaps in current "
            "knowledge, and those gaps define the objectives and scope of the study.",
            "Chapter Three proposes a method for identifying and quantifying structural damage in R C "
            "bridge piers, verifies it, and shows how to use it within a performance-based design "
            "framework.",
            "Chapter Four elaborates the risk evaluation method in the context of Tri N R H A, with key "
            "insights about fragility analysis, and systematic ways to find the most efficient method "
            "of scaling ground motions and the most efficient intensity measure.",
            "Chapter Five outlines the design procedure consistent with uniform risk-based criteria, "
            "develops efficient iteration strategies that minimise the number of design revisions, and "
            "ends with design recommendations for Indian bridges that can be applied directly in practice.",
            "Chapter Six summarises the study, with key conclusions and recommendations.",
        ]
        for r, n in zip(rows, narr):
            self.say(n)
            self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=1)
            self.sync()
        ann = VGroup(Text("Annex A: step-wise design of single-column piers by current Indian bridge Standards", font_size=20, color=INK),
                     Text("Annex B: design details of the piers used in the parametric study", font_size=20, color=INK)
                     ).arrange(DOWN, aligned_edge=LEFT).to_edge(DOWN, buff=0.45)
        self.say("And two annexes. Annex A describes, step by step, how single-column bridge piers are "
                 "designed under the current Indian bridge design Standards. Annex B lists the design "
                 "details of the bridge piers considered in the parametric study.")
        self.play(rows.animate.shift(UP * 0.35), FadeIn(ann))
        self.sync()
        self.clear_all()

        # --- recap
        hd = self.headline("Chapter 1 in eight sentences")
        self.play(FadeIn(hd))
        recap = [
            "Of 18 loadings, earthquake is the only non-stationary random dynamic displacement loading.",
            "Dynamic means inertia matters: mü + cú + ku = −müg.",
            "Uncertainty is aleatory (irreducible) or epistemic (reducible).",
            "Elastic design is impractical; we permit damage without collapse.",
            "Displacement loading lets a pier work past its peak; force loading cannot.",
            "In single-column bridges, the pier is the only element allowed to be damaged.",
            "Collapse can never be ruled out, so we quantify its probability: risk.",
            "Goal: risk uniform within each bridge category, between two bounds.",
        ]
        rl = VGroup(*[bullet_text(t, 23) for t in recap]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.2)
        if rl.width > 12.6:
            rl.scale_to_fit_width(12.6)
        self.say("Let us recap Chapter One in eight sentences.")
        self.sync()
        rsay = [
            "Of the eighteen loadings, the earthquake is the only non-stationary, random, dynamic, "
            "displacement loading.",
            "Dynamic means inertia matters, and for an earthquake the equation of motion has an effective "
            "force equal to minus the mass times the ground acceleration.",
            "Uncertainty is aleatory, which cannot be reduced, or epistemic, which can.",
            "Designing to stay elastic is impractical, so we permit damage, without collapse.",
            "A displacement loading lets a pier work past its peak strength; a force loading does not.",
            "In single-column bridges, the pier is the only element allowed to be damaged.",
            "Collapse can never be ruled out completely, so we quantify its probability: the risk.",
            "And the goal of this thesis: a risk that is uniform within each bridge category, between an "
            "acceptable upper bound and a target lower bound.",
        ]
        for r, s_ in zip(rl, rsay):
            self.say(s_)
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
            self.sync()
        self.clear_all()

        # --- check your understanding
        hd = self.headline("End-of-lecture questions")
        self.play(FadeIn(hd))
        qa = [
            ("Why is foundation settlement a displacement effect, while wind is a force load?",
             "Settlement imposes a movement and the force depends on restraint and stiffness; wind applies a pressure, a force, directly."),
            ("A load rises over a time equal to five natural periods. Static or dynamic?",
             "Essentially static: the ramp amplification factor is about one when the rise time is several natural periods."),
            ("Ten years of data give a 'maximum' that is far too low. Aleatory or epistemic?",
             "Epistemic: it comes from limited knowledge and shrinks with longer records."),
            ("Why can a pier survive a displacement demand beyond its peak strength?",
             "Because the earthquake imposes displacement; the pier only has to reach it without collapse, carrying whatever force its backbone gives."),
            ("Why does a single-column bridge concentrate damage in the pier?",
             "Deck damage gains nothing through bearings, bearing failure risks unseating, foundations are hard to repair."),
            ("Why does uniform risk need a lower bound as well as an upper bound?",
             "To keep risk uniform, and so predictable, within a category, and avoid spending resources unevenly."),
        ]
        for i, (q, a) in enumerate(qa):
            qt = para(f"Q{i+1}. {q}", size=28, color=ACCENT, width=12)
            at = para(a, size=24, color=INK, width=12)
            grp = VGroup(qt, at).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(DOWN * 0.2)
            self.say(f"Question {i+1}. {q} Pause the video and think about it.")
            self.play(FadeIn(qt))
            self.sync()
            self.wait(2.5)
            self.say(a)
            self.play(FadeIn(at, shift=UP * 0.2))
            self.sync()
            self.wait(0.5)
            self.play(FadeOut(qt), FadeOut(at))
        self.clear_all()

        end = VGroup(Text("End of Chapter 1", font_size=44, weight=BOLD),
                     Text("Next: Chapter 2, Review of literature", font_size=30, color=ACCENT)).arrange(DOWN, buff=0.4)
        self.say("That is the end of Chapter One. In the next video, Chapter Two, we review the literature: "
                 "design approaches from force-based to risk-based, damage indices, fragility, hazard, "
                 "and the gaps that this thesis sets out to fill. See you in the next lecture.")
        self.play(FadeIn(end))
        self.sync()
        self.wait(1.5)
        self.play(FadeOut(end))
