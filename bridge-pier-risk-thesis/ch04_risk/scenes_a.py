"""Chapter 4, part A: why risk, the risk integral, the hazard function and the study pier.

C4S00  Opening: the Newmark-Rosenblueth quote, the hook (16 ways to scale an earthquake,
       1,920 analyses) and the map of the chapter
C4S01  Eq 4.1: absolute risk = fragility x slope of the hazard (total probability theorem)
C4S02  4.1 Hazard function (Eq 4.2): zones, k, return periods 73 / 975 / 4,975 years
C4S03  4.2.1 The study pier (Table 4.1, Eqs 4.3 to 4.5, Fig 4.1)

The risk integral in C4S01 uses an illustrative fragility (median 1.5 im_2475, beta 0.3) to
show how the two curves combine; the thesis evaluates real piers in Chapter 5.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.risk import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"


# =============================================================================
class C4S00_Opening(LectureScene):
    def construct(self):
        t1 = Text("Chapter 4", font_size=34, color=ACCENT)
        t2 = Text("Evaluation of Risk", font_size=56, weight=BOLD)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.3).shift(UP * 1.0)
        self.say("Welcome to Chapter Four! In Chapter Three we built a damage index that can say, for any earthquake, "
                 "exactly which damage states a pier went through. Brilliant. But here's the uncomfortable question. "
                 "Your pier is designed for one earthquake. What about the bigger one? The one nobody planned for?")
        self.play(FadeIn(t1, shift=DOWN * 0.3), Write(t2))
        self.sync()
        self.play(grp.animate.scale(0.6).to_edge(UP, buff=0.4))
        q = para("“In the past the orthodox viewpoint maintained that the objective of design was to prevent failure; "
                 "it idealized variables as deterministic. … when confronted with the effects of earthquakes, this "
                 "orthodox viewpoint seems so naïve as to be sterile. In dealing with earthquakes, we must contend with "
                 "appreciable probabilities that failure will occur in the near future…”", size=26, width=11.5)
        who = Text("Nathan M. Newmark and Emilio Rosenblueth", font_size=24, color=ACCENT).next_to(q, DOWN, buff=0.35)
        VGroup(q, who).move_to(DOWN * 0.4)
        self.say("Newmark and Rosenblueth, two giants of earthquake engineering, put it bluntly. The old idea was: design "
                 "it so it never fails. Every load a fixed number. That works for a bookshelf. But with earthquakes, "
                 "they said, that view is so naive it's sterile. Failure has a real chance of happening, and soon. So "
                 "instead of pretending the chance is zero, let's measure it!")
        self.play(FadeIn(q), run_time=2)
        self.play(FadeIn(who))
        self.sync()
        self.clear_all()

        hd = self.headline("The plan: put a number on the chance of collapse")
        self.play(FadeIn(hd))
        self.say("The thesis says it like this. A pier designed with the damage-allowed, no-collapse idea is fine for "
                 "the earthquake it was designed for. But a future earthquake can be stronger, and then the pier might "
                 "collapse. So the prudent thing is to estimate that probability of collapse, within the design life, "
                 "and to see how our design choices push it up or down. That probability is what we call risk.")
        risk = Text("risk = P(collapse within the design life)", font_size=36, color=ACCENT).shift(UP * 1.2)
        self.play(Write(risk))
        self.sync()
        hooks = VGroup(
            box_label("16\nways to scale\nan earthquake", BLUE_C, 30, w=3.6, h=2.2),
            box_label("1,920\nnonlinear\nanalyses", GREEN_C, 30, w=3.6, h=2.2),
            box_label("1\nwinner", ACCENT, 30, w=3.6, h=2.2),
        ).arrange(RIGHT, buff=0.35).shift(DOWN * 1.3)
        self.say("And to get it, this chapter runs a little tournament. Sixteen different ways to scale an earthquake "
                 "record. One thousand nine hundred and twenty nonlinear analyses. And at the end, one winner. Keep a "
                 "guess in your head: do you think the winner uses the vertical shaking, or ignores it? We'll find out.")
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in hooks], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        hd = self.headline("The road map of Chapter 4")
        self.play(FadeIn(hd))
        steps = [("4.0", "risk = fragility × hazard (Eq 4.1)", ACCENT),
                 ("4.1", "hazard: how often does each shaking level come?", PURPLE_C),
                 ("4.2", "pick 40 real records, scale them: 16 methods, which is best?", BLUE_C),
                 ("4.2.5", "statistics: is 20 records enough? how scattered is the drift?", GREEN_C),
                 ("4.3", "fragility: Multiple Stripes Analysis + Maximum Likelihood", RED_C),
                 ("4.3.1", "the efficient intensity measure: which period to measure at?", ORANGE_C)]
        rows = VGroup()
        for n, txt, c in steps:
            rows.add(VGroup(Text(n, font_size=26, color=c, weight=BOLD), Text(txt, font_size=26, color=INK)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.3)
        self.say("Here's the road map. First, the big formula: risk is fragility combined with hazard. Then the hazard "
                 "curve, which says how often each level of shaking comes. Then the longest part: choosing forty real "
                 "earthquake records and scaling them, with sixteen candidate methods, and some statistics to judge them. "
                 "Then the fragility curve, fitted by multiple stripes analysis and maximum likelihood. And finally a "
                 "clever search for the best intensity measure. Ready? Let's go!")
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.7)
        self.sync()
        self.clear_all()
        self.objectives(
            ["Write the risk integral, Eq 4.1, and explain why the hazard slope appears in it",
             "Build a zone's hazard curve (Eq 4.2) from its 2475-year shaking and k",
             "Select near- and far-fault records and work out target spectra for a pier",
             "Compare 16 scaling methods by the scatter of drift, and pick the best",
             "Fit a fragility curve with multiple stripes and maximum likelihood",
             "Find an efficient intensity measure, and judge whether a fitted beta is sensible"],
            "Before we start, here's what you'll be able to do by the end of this lecture. Six skills, and together "
            "they turn a pier and a map of shaking into one number: its risk of collapse.")


# =============================================================================
class C4S01_RiskIntegral(LectureScene):
    def construct(self):
        self.section_title("4.0", "Overview: the risk integral", "two curves, multiplied and added up")
        self.clear_all()
        self.set_corner("4.0  Overview")
        hd = self.headline("Two kinds of risk (remember Section 2.6?)")
        self.play(FadeIn(hd))
        cards = VGroup(
            box_label("conditional risk\nP(collapse | this earthquake)\n'if THIS shaking happens…'", BLUE_C, 26, w=5.8, h=2.0),
            box_label("absolute risk\nP(collapse in 50 years, here)\nevery possible earthquake, weighted", ACCENT, 26, w=5.8, h=2.0),
        ).arrange(RIGHT, buff=0.4)
        self.say("Quick reminder from Chapter Two. Conditional risk asks: if this particular shaking happens, what's the "
                 "chance of collapse? Absolute risk asks something bigger: over fifty years, at this location, with every "
                 "possible earthquake that could come, what's the chance of collapse? The thesis picks absolute risk, "
                 "because the goal is uniform risk: the same safety for a whole class of bridges across a region.")
        self.play(FadeIn(cards[0], shift=UP * 0.2))
        self.play(FadeIn(cards[1], shift=UP * 0.2))
        self.sync()
        self.clear_all()

        # total probability with a tiny discrete example
        hd = self.headline("Background: the total probability theorem")
        self.play(FadeIn(hd))
        self.say("To combine the two pieces, we need one beautiful idea from probability: the total probability theorem. "
                 "Let's warm up with a silly example. Will you get wet on your walk today?")
        rows = [("no rain", 0.70, 0.00), ("drizzle", 0.20, 0.30), ("storm", 0.10, 0.90)]
        tab = VGroup()
        hdr = VGroup(*[Text(s, font_size=24, color=MUTED) for s in ("weather", "P(weather)", "P(wet | weather)", "product")])
        for i, h in enumerate(hdr):
            h.move_to([-4.6 + i * 3.1, 1.6, 0])
        tab.add(hdr)
        for k, (nm, p, w) in enumerate(rows):
            y = 0.9 - 0.65 * k
            tab.add(VGroup(Text(nm, font_size=26).move_to([-4.6, y, 0]), Text(f"{p:.2f}", font_size=26).move_to([-1.5, y, 0]),
                           Text(f"{w:.2f}", font_size=26).move_to([1.6, y, 0]),
                           Text(f"{p * w:.2f}", font_size=26, color=ACCENT).move_to([4.7, y, 0])))
        tot = MathTex(r"P(\text{wet}) = \sum P(\text{wet}\mid\text{weather})\,P(\text{weather}) = 0 + 0.06 + 0.09 = 0.15",
                      font_size=36, color=ACCENT).shift(DOWN * 1.6)
        self.play(FadeIn(tab[0]))
        self.say("Seventy percent chance of no rain, and then you stay dry. Twenty percent chance of drizzle, and then "
                 "maybe a thirty percent chance you get wet. Ten percent chance of a storm, and then you're ninety "
                 "percent soaked. Multiply each pair, add them up: fifteen percent. That's it. That's the theorem.")
        for r in tab[1:]:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
        self.play(Write(tot))
        self.sync()
        swap = VGroup(Text("weather  →  earthquake intensity  im", font_size=28, color=PURPLE_C),
                      Text("get wet  →  pier reaches damage state  ds", font_size=28, color=RED_C)).arrange(DOWN, buff=0.2).shift(DOWN * 2.7)
        self.say("Now swap the words. Weather becomes earthquake intensity. Getting wet becomes reaching a damage state. "
                 "And because intensity is a continuous number, the sum becomes an integral.")
        self.play(tot.animate.shift(UP * 0.3), FadeIn(swap))
        self.sync()
        self.clear_all()

        hd = self.headline("Eq 4.1  Absolute risk (Baker et al. 2021)")
        self.play(FadeIn(hd))
        e41 = MathTex(r"P(DS\ge ds;\,L)", r"=", r"\int_0^\infty", r"P(DS\ge ds\mid im)",
                      r"\left|\frac{d\lambda(IM\ge im;\,L)}{d\,im}\right|", r"d\,im", font_size=46).shift(UP * 1.4)
        e41[3].set_color(RED_C)
        e41[4].set_color(PURPLE_C)
        self.say("Here's Equation four point one. On the left: the probability of reaching damage state d s, within some "
                 "period of time, for a bridge at location L. On the right, two ingredients.")
        self.play(Write(e41), run_time=2.5)
        self.sync()
        lab = VGroup(
            box_label("fragility\nP(DS ≥ ds | im)\nfrom nonlinear dynamic analysis", RED_C, 26, w=5.6, h=1.8),
            box_label("slope of the hazard curve\n|dλ / d im|\nfrom probabilistic hazard analysis (PEHA)", PURPLE_C, 26, w=5.6, h=1.8),
        ).arrange(RIGHT, buff=0.4).shift(DOWN * 1.2)
        self.say("In red, the fragility function: if shaking of intensity i m arrives, what's the chance of the damage "
                 "state? That comes from the structure, from nonlinear analyses. In purple, the slope of the hazard "
                 "curve: how likely is shaking right around i m, at this site? That comes from seismology, from "
                 "probabilistic earthquake hazard assessment. The structure, times the earth. Integrate. Done!")
        self.play(FadeIn(lab[0], shift=UP * 0.2))
        self.play(FadeIn(lab[1], shift=UP * 0.2))
        self.sync()
        self.why("Why the slope of the hazard, and not the hazard itself?",
                 ["the hazard curve gives the chance of shaking ABOVE im",
                  "the slope gives the chance of shaking IN a thin slice around im",
                  "each slice is one 'weather type' in the umbrella example"],
                 a_say="Because the hazard curve gives the chance of shaking above i m. To weight each intensity, we need "
                       "the chance of shaking right in a thin slice around i m. That's the difference between two nearby "
                       "points on the hazard curve, which is its slope. Each slice plays the role of one weather type "
                       "in our umbrella example.")
        self.clear_all()

        # live picture of the integral
        hd = self.headline("Watch the integral happen (illustrative numbers)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 3, 0.5], [0, 1, 0.2], 9.5, 4.6, "im / im_2475", "probability", 20)
        VGroup(ax, labs).shift(DOWN * 0.4 + LEFT * 0.6)
        xs = np.linspace(0.02, 3, 300)
        th, be = 1.5, 0.3
        F = fragility(xs, th, be)
        H = hazard_prob(xs, "VI", 50)
        dens = -np.gradient(H, xs)
        dn = dens / dens.max()
        cF = curve(ax, xs, F, RED_C)
        cH = curve(ax, xs, H, PURPLE_C)
        cD = curve(ax, xs, dn, PURPLE_C, width=3).set_stroke(opacity=0.6)
        lg = legend([("fragility (median 1.5, β 0.3)", RED_C), ("hazard: P(IM ≥ im) in 50 yr, zone VI", PURPLE_C)], 20).to_corner(UR, buff=0.5).shift(DOWN * 0.9)
        self.say("Let's watch it happen, with made-up but sensible numbers. In red, a fragility curve: a pier whose "
                 "median collapse intensity is one and a half times the two-thousand-four-hundred-seventy-five-year "
                 "shaking. In purple, the hazard curve for zone six, over fifty years. Small shaking: very likely. "
                 "Big shaking: rare.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(cH), Create(cF), FadeIn(lg), run_time=2.5)
        self.sync()
        prod = F * dens
        pn = 0.5 * prod / prod.max()  # scaled so its peak sits at 0.5: only its shape matters here
        cP = curve(ax, xs, pn, ACCENT)
        pts = [ax.c2p(x, 0) for x in xs] + [ax.c2p(x, p) for x, p in zip(xs[::-1], pn[::-1])]
        shade = Polygon(*pts, stroke_width=0, fill_color=ACCENT, fill_opacity=0.35)
        r = risk_integral(th, be, "VI", 50)
        res = Text(f"risk = area = {100 * r:.1f}% in 50 years", font_size=24, color=ACCENT)
        res.move_to(ax.c2p(0.62, 0.95), aligned_edge=LEFT)
        self.say("Now take the hazard's slope, the thin purple bump, which says where the likely shaking lives. Multiply it "
                 "by the fragility, point by point. Where shaking is common, the pier is strong, so the product is "
                 "tiny. Where the pier is weak, the shaking is rare, so again tiny. The product only lives in the "
                 "overlap, in between. That yellow area, stretched taller here so you can see its shape, is the risk.")
        self.play(Create(cD))
        self.play(Create(cP), FadeIn(shade), run_time=2)
        self.play(Write(res))
        self.sync()
        tbl = VGroup(*[Text(f"median {t:.1f}:  {100 * risk_integral(t, be):.2f}%", font_size=24, color=INK) for t in (1.0, 1.5, 2.0)]
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(res, DOWN, buff=0.35, aligned_edge=LEFT)
        self.say(f"And here's the lever designers care about. Make the pier weaker, median one, and the risk jumps to "
                 f"about {100 * risk_integral(1.0, be):.1f} percent. Make it stronger, median two, and it drops to "
                 f"about {100 * risk_integral(2.0, be):.2f} percent. Small design changes, big changes in risk. That's "
                 "why the thesis wants a reliable way to compute it.")
        self.play(FadeIn(tbl))
        self.sync()
        self.clear_all()


# =============================================================================
class C4S02_Hazard(LectureScene):
    def construct(self):
        self.section_title("4.1", "Hazard function", "how often does each level of shaking come?")
        self.clear_all()
        self.set_corner("4.1  Hazard function")
        hd = self.headline("Site-specific or Standard-based?")
        self.play(FadeIn(hd))
        cards = VGroup(
            box_label("site-specific PEHA\nbest for one important bridge\nexpensive, needs local data", GREEN_C, 26, w=5.6, h=2.0),
            box_label("Standard-based\nfrom country-wide PEHA\nused here, for demonstration", ACCENT, 26, w=5.6, h=2.0),
        ).arrange(RIGHT, buff=0.4)
        self.say("For a single bridge, the best hazard curve comes from a site-specific probabilistic hazard study. But "
                 "that needs local faults, local soils, lots of work. Without it, a Standard-based curve is a fine "
                 "stand-in. The thesis uses the draft Indian Standard's zone curves, which come from a rigorous "
                 "country-wide study by Sreejaya, Raghukanth and colleagues.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        hd = self.headline("Eq 4.2  The zone hazard function")
        self.play(FadeIn(hd))
        e42 = MathTex(r"\lambda_{Std}\big(IM\ge im;\,z_i\big)=1-\exp\!\left[-\frac{T_D}{2475}\left(\frac{im}{im_{2475}}\right)^{-1/k_i}\right]",
                      font_size=44).shift(UP * 1.6)
        kk = MathTex(r"k_i=\begin{cases}0.42 & z_i\in\{II,\,III\}\\0.26 & z_i\in\{IV,\,V,\,VI\}\end{cases}", font_size=40).shift(UP * 0.0)
        terms = VGroup(*[Text(t, font_size=22, color=MUTED) for t in (
            "z_i: earthquake zone (draft IS 1893 has six: II to VI, and VI is new)",
            "im_2475: the intensity with a 2,475-year return period",
            "T_D: number of years (the design life, say 50 or 100)")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(DOWN * 1.9)
        self.say("Here's Equation four point two, the same one we met in Chapter Two. The chance that intensity exceeds "
                 "i m, at a site in zone z i, within T D years. It's anchored at i m two four seven five, the shaking with "
                 "a two-thousand-four-hundred-seventy-five-year return period. And k is a shape factor: point four two in "
                 "zones two and three, point two six in zones four, five and six.")
        self.play(Write(e42), run_time=2)
        self.play(FadeIn(kk))
        self.play(FadeIn(terms))
        self.sync()
        self.clear_all()

        # return periods to probabilities
        hd = self.headline("Three shaking levels used in this chapter")
        self.play(FadeIn(hd))
        self.say("This chapter tests everything at three levels of shaking. What do those return periods actually mean? "
                 "Let's turn them into chances over fifty years, using the Poisson formula: one minus e to the minus "
                 "fifty over the return period.")
        pm = MathTex(r"P(\text{at least one in 50 yr}) = 1-e^{-50/T_R}", font_size=40).shift(UP * 1.8)
        self.play(Write(pm))
        rows = VGroup()
        info = [(73, "frequent: no to minor damage", BLUE_C), (975, "design level (Important bridge, zone VI)", GREEN_C),
                (4975, "very rare: moderate to extensive damage", RED_C)]
        for k, (tr, txt, c) in enumerate(info):
            p = prob_in_years(tr, 50)
            pga = PGA_H[tr]
            rows.add(VGroup(Text(f"{tr:,} yr", font_size=30, color=c, weight=BOLD),
                            Text(f"{100 * p:.0f}% in 50 yr", font_size=28, color=INK),
                            Text(f"PGA {pga:g} g", font_size=26, color=MUTED),
                            Text(txt, font_size=22, color=MUTED)).arrange(RIGHT, buff=0.5))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.5)
        rows.scale_to_fit_width(min(rows.width, 12.6))
        self.say("Seventy three years: a fifty percent chance in fifty years. Basically, expect it. Nine hundred seventy "
                 "five years: five percent. That's the design level, since this is an Important bridge in zone six. And "
                 "four thousand nine hundred seventy five years: just one percent. Rare, but brutal.")
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.8)
            self.wait(1.2)
        self.sync()
        chk = VGroup(Text("check with Eq 2.7, im grows like T_R^k with k = 0.26:", font_size=24, color=ACCENT),
                     Text("0.6 × (73/975)^0.26 = 0.31 g      0.6 × (4975/975)^0.26 = 0.92 g", font_size=24, color=ACCENT)
                     ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.6)
        self.say("And a quick sanity check. If intensity grows like the return period to the power k, then starting from "
                 "point six g at nine seventy five years, the seventy-three-year shaking should be about point three one "
                 "g, and the rare one about point nine two. The Standard's values are point three and point nine four. "
                 "Close enough to smile about!")
        self.play(FadeIn(chk))
        self.sync()
        self.clear_all()

        # the curve itself
        hd = self.headline("The hazard curve in two zones (50 years)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0.25, 2.0, 0.25], [0, 1.0, 0.2], 9.5, 4.6, "im / im_2475", "P(IM ≥ im) in 50 yr", 20)
        VGroup(ax, labs).shift(DOWN * 0.5)
        xs = np.linspace(0.25, 2.0, 200)
        c1 = curve(ax, xs, hazard_prob(xs, "III", 50), BLUE_C)
        c2 = curve(ax, xs, hazard_prob(xs, "VI", 50), RED_C)
        lg = legend([("k = 0.42 (zones II, III)", BLUE_C), ("k = 0.26 (zones IV to VI)", RED_C)], 22).to_corner(UR, buff=0.5).shift(DOWN * 1.0)
        self.say("Here are both shapes, plotted against intensity as a fraction of the two-four-seven-five-year value. "
                 "Both pass through two percent at one, by design. But look how differently they fall.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(c1), Create(c2), FadeIn(lg), run_time=2.5)
        d = Dot(ax.c2p(1.0, hazard_prob(1.0, "VI", 50)), color=WHITE)
        self.play(FadeIn(d))
        self.sync()
        self.why("Why does the high-seismicity curve drop more steeply?",
                 ["im grows like T_R^k: with small k, a much rarer quake is only a bit stronger",
                  "so in zones IV to VI, strong shaking is 'common' and very strong is not much stronger",
                  "in the integral, the steep curve concentrates the weight near the design level"],
                 a_say="Because intensity grows like the return period to the power k. With a small k, a much rarer "
                       "earthquake is only a bit stronger. In the active zones, strong shaking is fairly common, and the "
                       "really rare one isn't that much stronger. Turn it around: going a little above the design "
                       "intensity makes the chance drop fast. In the risk integral, that steepness decides where the "
                       "weight sits.")
        self.check("Which return period gives a 5 percent chance of being exceeded in 50 years?",
                   ["About 975 years: 1 - (1 - 1/975)^50 = 0.050.",
                    "73 years gives 50 percent, and 4,975 years gives 1 percent."],
                   q_say="Quick check with equation two point ten from last lecture. Which return period gives a five "
                         "percent chance of being exceeded in fifty years?",
                   a_say="About nine hundred and seventy-five years. One minus, one minus one over nine seven five, to the "
                         "power fifty, is zero point zero five. Seventy-three years gives fifty percent, and four thousand "
                         "nine hundred and seventy-five gives one percent.", think=5.0)
        self.recap(["Risk = ∫ fragility × |slope of hazard| d im  (Eq 4.1, total probability)",
                    "Absolute risk: every possible earthquake, weighted by how often it comes",
                    "Hazard (Eq 4.2): anchored at im_2475, shape k = 0.42 or 0.26",
                    "73 / 975 / 4,975 years = 50% / 5% / 1% in 50 years"],
                   "Quick recap. Risk is the integral of fragility times the slope of the hazard. Absolute risk counts "
                   "every possible earthquake, weighted by how often it comes. The hazard curve is anchored at the "
                   "two-four-seven-five-year shaking with shape factor k. And our three test levels are fifty, five and "
                   "one percent in fifty years.")


# =============================================================================
class C4S03_StudyPier(LectureScene):
    def construct(self):
        self.section_title("4.2", "Selection and scaling of ground motions", "first, meet the pier we'll shake 1,920 times")
        self.clear_all()
        self.set_corner("4.2.1  Details of study pier")
        hd = self.headline("Table 4.1  The study pier")
        self.play(FadeIn(hd))
        P = PIER_41
        sec = Rectangle(width=2.0 * 1.3, height=2.5 * 1.3, stroke_color=INK, fill_color=CONCRETE, fill_opacity=0.5).shift(LEFT * 4.2 + DOWN * 0.3)
        bars = VGroup()  # 30 dots stand in for the 116 bars around the perimeter
        w, h = sec.width - 0.3, sec.height - 0.3
        for k in range(30):
            t = k / 30 * 2 * (w + h)
            if t < w:
                p = [-w / 2 + t, -h / 2]
            elif t < w + h:
                p = [w / 2, -h / 2 + (t - w)]
            elif t < 2 * w + h:
                p = [w / 2 - (t - w - h), h / 2]
            else:
                p = [-w / 2, h / 2 - (t - 2 * w - h)]
            bars.add(Dot(sec.get_center() + np.array([p[0], p[1], 0]), radius=0.05, color=GREEN_C))
        dims = VGroup(Text("Bx = 2.0 m (along x)", font_size=20, color=MUTED).next_to(sec, DOWN, buff=0.15),
                      Text("By = 2.5 m", font_size=20, color=MUTED).rotate(PI / 2).next_to(sec, LEFT, buff=0.15))
        info = VGroup(*[Text(t, font_size=24) for t in (
            "M35 concrete, Fe500 steel",
            "height H = 10.0 m, seismic weight W = 7,245 kN",
            "116 bars of 32 mm (1.86%)",
            "ties: 12 mm @ 125 mm, 13 legs (x), 11 legs (y)",
            "Important bridge, zone VI: design level = 975 years",
            "T1x = 0.488 s,  T1y = 0.398 s,  T1z = 0.042 s")]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(RIGHT * 1.6)
        info[-1].set_color(ACCENT)
        self.say("Meet our test subject. A ten-metre single-column pier, two metres by two and a half, M thirty five "
                 "concrete and Fe five hundred bars, one hundred and sixteen bars of thirty two millimetres. It carries "
                 "seven thousand two hundred forty five kilonewtons. It's designed by the Indian codes as an Important "
                 "bridge in zone six, the most active zone, so its design earthquake is the nine-hundred-seventy-five-year "
                 "one. And these three numbers at the bottom, its natural periods, are going to matter a lot.")
        self.play(FadeIn(sec), LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.02), FadeIn(dims))
        self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in info], lag_ratio=0.25), run_time=3)
        self.sync()
        self.clear_all()

        hd = self.headline("Eqs 4.3 to 4.5  Where do those periods come from?")
        self.play(FadeIn(hd))
        e43 = MathTex(r"T_{1x}=2\pi\sqrt{\frac{W/g}{k_x}},\qquad k_x=\frac{3E_c I_{cr,x}}{H^3}\cdot\frac{1}{1+\alpha_{sx}}", font_size=42).shift(UP * 1.9)
        e432 = MathTex(r"E_c=22000\left(\frac{f_{ck}+10}{12.5}\right)^{0.3},\quad I_{cr}=0.75\,I_g,\quad \nu_c=0.15", font_size=36).shift(UP * 0.7)
        self.say("Each period is the classic spring-and-mass formula, two pi root of mass over stiffness. The mass is the "
                 "seismic weight over g. The stiffness is a cantilever's, three E I over H cubed, using the cracked "
                 "moment of inertia, three quarters of the gross one, from I R C S P one fourteen. And there's a small "
                 "shear-deformation factor, alpha s, because a stocky pier also bends in shear. The concrete modulus "
                 "comes from I R C one twelve.")
        self.play(Write(e43), run_time=2)
        self.play(FadeIn(e432))
        self.sync()
        E = ec_irc112(P["fck"])
        Ix = P["By"] * P["Bx"] ** 3 / 12
        Iy = P["Bx"] * P["By"] ** 3 / 12
        tx = flexural_period(P["W"], P["H"], E, Ix)
        ty = flexural_period(P["W"], P["H"], E, Iy)
        tz = vertical_period(P["W"], P["H"], E, P["Bx"] * P["By"])
        live = VGroup(
            Text(f"Ec = 22000 × 4.5^0.3 = {E:,.0f} MPa,   m = W/g = {P['W'] / G:,.0f} t", font_size=26),
            Text(f"bending only:  T1x = {tx:.3f} s,  T1y = {ty:.3f} s", font_size=26),
            Text("add the shear term:  thesis gives 0.488 s and 0.398 s (2 to 5% longer)", font_size=26, color=ACCENT),
            Text(f"vertical (Eq 4.5, spring EA/H):  T1z = {tz:.3f} s   (thesis 0.042 s)", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(DOWN * 1.4)
        self.say(f"Let's check them live. E c comes out at about {E / 1000:.1f} gigapascals. The mass is about seven "
                 f"hundred forty tonnes. With bending alone, I get {tx:.3f} seconds along x and {ty:.3f} along y. The "
                 "shear term makes the pier a bit softer, and the thesis's final values are four eight eight and three "
                 f"nine eight thousandths. Vertically, the axial spring E A over H gives {tz:.3f} seconds. The thesis "
                 "says point zero four two. Lovely.")
        for l in live:
            self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(0.8)
        self.sync()
        self.why("Why is the pier softer along x than along y?",
                 ["swaying along x, the section is only 2.0 m deep; along y it is 2.5 m",
                  "I grows with depth cubed: (2.5/2.0)^3 = 1.95 times stiffer along y",
                  "so x has the longer period, bigger drifts and, as we'll see, more scatter"],
                 a_say="Because when it sways along x, the section is only two metres deep, but along y it's two and a half. "
                       "Stiffness grows with depth cubed, so the pier is almost twice as stiff along y. That's why x "
                       "has the longer period. Remember this: later, x shows bigger drifts and more scatter.")
        self.clear_all()

        hd = self.headline("Fig 4.1  Capacity curves: how far can it go?")
        self.play(FadeIn(hd))
        caps = VGroup(
            box_label("along x\n686 mm\n6.86% drift", BLUE_C, 32, w=3.1, h=2.3),
            box_label("along y\n492 mm\n4.92% drift", GREEN_C, 32, w=3.1, h=2.3),
            box_label("vertical\ntension\n432 mm", PURPLE_C, 32, w=3.1, h=2.3),
            box_label("vertical\ncompression\n46 mm, 0.46%", RED_C, 32, w=3.1, h=2.3),
        ).arrange(RIGHT, buff=0.25).shift(UP * 0.4)
        self.say("Next the thesis pushes the pier statically in each direction, the uni-directional pushover from "
                 "Chapter Three, until it collapses. The curves along x and y are symmetric about the origin, because "
                 "the section and its bars are symmetric, which is normal for a pier with a central cap. The "
                 "deformability, the displacement at collapse, is six hundred eighty six millimetres along x and four "
                 "hundred ninety two along y. Vertically: four hundred thirty two in tension, but only forty six in "
                 "compression!")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in caps], lag_ratio=0.3))
        self.sync()
        note = para("Keep these four numbers: in Figs 4.9 to 4.14 they become the 'deformability lines', ln(6.86) = 1.93, "
                    "ln(4.92) = 1.59 and ln(0.46) = -0.77. A drift that touches the line means collapse.",
                    size=24, color=ACCENT, width=11.5).shift(DOWN * 2.1)
        self.say("Keep these numbers in your pocket. Later they become the deformability lines on the scatter plots. A "
                 "drift that touches the line means the pier has collapsed.")
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()
