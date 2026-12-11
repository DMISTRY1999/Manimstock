"""Part I, Chapter 1 (scenes 06-10): the problem (fast vs accurate), oxCaisson and surrogate models,
6DoF loading, limit states, the hyperbolic load-displacement example, limit analysis, and a
continuum-mechanics / soil-model primer."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 1 — The big picture"


class C1Base(Lecture):
    PART = PART
    CHAPTER = CHAP


# =====================================================================================
class S06_TheProblem(C1Base):
    SECTION = "1.2 The problem"

    def construct(self):
        self.hook('You have the most accurate tool in the world. So why could your final design still be the wrong '
                  'one?',
                  ["Here's a trap that catches a lot of engineers.",
                   'You check your final design with the most accurate tool in the world. So how could it still be '
                   'the wrong design?',
                   'The answer is the whole reason this thesis exists.'])
        self.section("Section 6", "The problem the thesis tackles", "fast or accurate: why wind farms need both")
        self.objectives([
            "Explain the trade-off between fast design methods and accurate ones.",
            "Estimate how long a design search takes with each kind of method.",
            "Explain what the lost opportunity cost of a rough shortlist is.",
        ])
        self.definition("Design space",
                        "All the candidate designs you might choose from. For a caisson, that is every combination "
                        "of diameter and skirt length, at every turbine location.")
        self.tag("thesis")
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=6.2, y_length=4.6,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-2.6, 0.1, 0])
        xl = T("speed  →", size=22, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
        yl = T("accuracy  →", size=22, color=MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        fe = VGroup(Dot(ax.c2p(1.2, 9.0), radius=0.12, color=RED), T("3DFE", size=22, color=RED)).arrange(RIGHT, buff=0.15)
        fe.move_to(ax.c2p(1.9, 9.0))
        fast = VGroup(Dot(ax.c2p(8.8, 3.0), radius=0.12, color=MUTED), T("traditional fast methods", size=20, color=MUTED))
        fast[1].next_to(fast[0], LEFT, buff=0.15)
        self.say("So here's the problem. Existing design methods for suction caissons come in two flavours. "
                 'Accurate but slow. Or fast, but only accurate for a narrow set of ground profiles and load '
                 'cases.', FadeIn(fe), FadeIn(fast))
        blob = Ellipse(width=1.6, height=1.0, color=GOLD, fill_opacity=0.15).move_to(ax.c2p(7.4, 6.2))
        bl = T("only near its calibration", size=18, color=GOLD).next_to(blob, DOWN, buff=0.05)
        self.say('A fast method can be accurate, but only in a small bubble close to the cases it was built for. '
                 'Step outside that bubble, and the accuracy drops off.', FadeIn(blob), FadeIn(bl))
        goal = Star(n=5, outer_radius=0.28, color=GREEN, fill_opacity=1).move_to(ax.c2p(9.3, 9.4))
        gl = T("goal: fast AND accurate", size=22, color=GREEN, weight=BOLD).next_to(goal, LEFT, buff=0.2)
        self.say('What a wind farm really wants is that top-right corner: fast and accurate, for most real ground '
                 'conditions. And before this thesis? Nothing lived there. Empty corner.', GrowFromCenter(goal), FadeIn(gl))
        # oil and gas vs wind
        og = VGroup(T("Oil & gas", size=26, color=ACCENT, weight=BOLD),
                    T("a few one-off structures", size=20, color=MUTED),
                    VGroup(*[Square(0.25, color=ACCENT, fill_opacity=0.6) for _ in range(3)]).arrange(RIGHT, buff=0.15),
                    T("slow but accurate is fine", size=20, color=GREEN)).arrange(DOWN, buff=0.15).move_to([4.4, 1.6, 0])
        wf = VGroup(T("Wind farm", size=26, color=GOLD, weight=BOLD),
                    T("hundreds of foundations", size=20, color=MUTED),
                    VGroup(*[Dot(radius=0.05, color=GOLD) for _ in range(120)]).arrange_in_grid(6, 20, buff=0.08),
                    T("efficiency becomes a core requirement", size=20, color=RED)).arrange(DOWN, buff=0.15).move_to([4.4, -1.2, 0])
        self.say('For oil and gas, nobody minded. Caissons there are used for a handful of one-off structures. A '
                 'slow but accurate method? Totally fine.', FadeIn(og, shift=LEFT * 0.2))
        self.say('But a wind farm is a large-scale design problem, with hundreds of foundations. Suddenly '
                 "computational efficiency isn't a luxury. It's a core requirement.", FadeIn(wf, shift=LEFT * 0.2))
        self.clear_stage()

        # ---------------- candidate space and shortlisting (Fig 1.4 idea)
        self.header("1.2 Candidate space, shortlist, lost opportunity")
        self.tag("thesis")
        grid = VGroup()
        nD, nL = 14, 10
        def cost(i, j):
            x, y = i / (nD - 1), j / (nL - 1)
            return 0.55 * (x - 0.68) ** 2 + 0.9 * (y - 0.32) ** 2 + 0.25 * (x - 0.68) * (y - 0.32) + 0.06 * np.sin(9 * x) * np.cos(7 * y)
        cmin, cmax = 0, 0.6
        for i in range(nD):
            for j in range(nL):
                c = (cost(i, j) - cmin) / (cmax - cmin)
                col = interpolate_color(ManimColor(GREEN), ManimColor(RED), min(max(c, 0), 1))
                sq = Square(0.36, fill_color=col, fill_opacity=0.85, stroke_width=0.5, stroke_color=BG)
                sq.move_to([-5.8 + i * 0.38, -1.8 + j * 0.38, 0])
                grid.add(sq)
        gx = T("caisson diameter D →", size=20, color=MUTED).next_to(grid, DOWN, buff=0.15)
        gy = T("skirt length L →", size=20, color=MUTED).rotate(PI / 2).next_to(grid, LEFT, buff=0.15)
        self.say('Optimising a farm means choosing foundation sizes, layout and so on, and that takes lots of '
                 'iterations. The set of all feasible designs is called the candidate space. Here, each square is '
                 'one design, a combination of diameter and skirt length, coloured by its true cost. Green is '
                 'cheap. Red is pricey.',
                 LaggedStart(*[FadeIn(s) for s in grid], lag_ratio=0.004), FadeIn(gx), FadeIn(gy), run_time=3)
        self.say('For a real project the candidate space can be enormous: every foundation location, every size, '
                 'every layout. If each design check is slow, searching for the best one takes impossibly long.')
        idx_true = min(((i, j) for i in range(nD) for j in range(nL)), key=lambda ij: cost(*ij))
        true_sq = grid[idx_true[0] * nL + idx_true[1]]
        sl_cells = [(i, j) for i in range(2, 6) for j in range(5, 9)]
        sl = VGroup(*[grid[i * nL + j] for i, j in sl_cells])
        slr = SurroundingRectangle(sl, color=ACCENT, buff=0.04, stroke_width=4)
        sll = T("shortlist (from judgement or a rough method)", size=20, color=ACCENT).next_to(grid, UP, buff=0.15)
        self.say('So what do engineers do? They cut the candidate space down first. Using judgement, like only '
                 "considering a few sizes, or fast but rough methods. What's left is a smaller set of potentially "
                 'optimal designs: the shortlisted space.', Create(slr), FadeIn(sll), *[s.animate.set_opacity(0.25) for s in grid if s not in sl])
        self.say('Only the shortlist then gets checked with accurate but slow methods, like 3DFE.',
                 *[Indicate(s, color=ACCENT, scale_factor=1.1) for s in sl], run_time=1.5)
        star = Star(n=5, outer_radius=0.22, color=GOLD, fill_opacity=1).move_to(true_sq)
        self.say('But what if the rough step got it wrong, and the true optimum was outside the shortlist all '
                 'along? Then 3DFE never even sees it. The final design is sub-optimal, and the money a better '
                 'design would have saved? Gone.', true_sq.animate.set_opacity(1), GrowFromCenter(star))
        # 1D version on the right
        ax = Axes(x_range=[0, 1, 1], y_range=[0, 1.2, 1], x_length=5.4, y_length=3.6,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([3.6, 0.2, 0])
        xl = T("design variable (e.g. D)", size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("cost", size=18, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        true_c = ax.plot(lambda x: 0.25 + 2.2 * (x - 0.7) ** 2, x_range=[0, 1], color=GREEN, stroke_width=4)
        rough_c = ax.plot(lambda x: 0.35 + 1.6 * (x - 0.33) ** 2, x_range=[0, 1], color=RED, stroke_width=3)
        rough_c.set_stroke(opacity=0.9)
        tl = T("true cost (accurate)", size=18, color=GREEN).next_to(ax.c2p(1.0, 0.45), UP, buff=0.05).shift(LEFT * 1.3)
        rl = T("rough estimate", size=18, color=RED).next_to(ax.c2p(0.05, 0.6), UP, buff=0.05).shift(RIGHT * 0.5)
        self.say("Here's the same idea in one dimension, in the spirit of thesis Figure 1.4. Green is the true "
                 "cost of each design. Red is a rough method's estimate. And look: the rough curve has its minimum "
                 'in the wrong place.',
                 Create(ax), FadeIn(xl), FadeIn(yl), Create(true_c), Create(rough_c), FadeIn(tl), FadeIn(rl), run_time=3)
        band = Rectangle(width=ax.c2p(0.45, 0)[0] - ax.c2p(0.21, 0)[0], height=3.6, fill_color=ACCENT,
                         fill_opacity=0.15, stroke_width=0).move_to([(ax.c2p(0.45, 0)[0] + ax.c2p(0.21, 0)[0]) / 2, ax.c2p(0, 0.6)[1], 0])
        best_sl = Dot(ax.c2p(0.45, 0.25 + 2.2 * (0.45 - 0.7) ** 2), color=ACCENT, radius=0.09)
        best_tr = Dot(ax.c2p(0.7, 0.25), color=GOLD, radius=0.09)
        gap = DoubleArrow(ax.c2p(0.85, 0.25 + 2.2 * (0.45 - 0.7) ** 2), ax.c2p(0.85, 0.25), buff=0, color=GOLD,
                          stroke_width=3, tip_length=0.12)
        gl = para("lost opportunity cost", width_chars=12, size=18, color=GOLD).next_to(gap, RIGHT, buff=0.1)
        self.say('The shortlist sits around the rough minimum. Checking it with 3DFE finds the best design inside '
                 'it, in blue. But the true optimum, in gold, is somewhere else entirely.', FadeIn(band), FadeIn(best_sl), FadeIn(best_tr))
        self.say("The cost difference between the two is the lost opportunity cost. And that's exactly what drives "
                 'this research: we need design methods that are fast and accurate.', GrowFromCenter(gap), FadeIn(gl))
        self.why("The final check was done with 3DFE, the most accurate method. So why can the final design still be "
                 "sub-optimal?",
                 ["3DFE only **checks** the designs you hand it. It does not **search**.",
                  "The search was done by the rough method, when the shortlist was chosen.",
                  "An accurate check of the wrong candidates gives an accurate answer to the wrong question.",
                  "So the accuracy that matters is the accuracy **during the search**. That needs a method fast enough to "
                  "use for the whole search, and accurate as well."])
        self.clear_stage()

        # ---------------- worked example: 100 000 analyses
        self.header("1.2 How long would a full search take?")
        self.tag("illustration")
        lines = VGroup(
            Tex_(r"100\ \text{locations} \times 1000\ (D, L)\ \text{combinations} = 100\,000\ \text{analyses}", size=38),
            Tex_(r"\text{3DFE: } 100\,000 \times 10\ \mathrm{h} = 10^6\ \mathrm{h}", size=38, color=RED),
            Tex_(r"10^6\ \mathrm{h} \div 8766\ \mathrm{h/yr} \approx 114\ \text{years}", size=38, color=RED),
            Tex_(r"\text{fast method: } 100\,000 \times 1\ \mathrm{s} = 100\,000\ \mathrm{s}", size=38, color=GREEN),
            Tex_(r"100\,000\ \mathrm{s} \div 3600\ \mathrm{s/h} \approx 28\ \text{hours}", size=38, color=GREEN),
        ).arrange(DOWN, buff=0.35).shift(UP * 0.6)
        self.say("Let's feel the numbers, with an illustration. Say a farm has one hundred foundation locations, "
                 'and the engineer wants to compare one thousand combinations of diameter and skirt length at '
                 "each. That's one hundred thousand analyses.", Write(lines[0]))
        self.say("At ten hours per 3DFE analysis, that's a million hours. Divide by eight thousand seven hundred "
                 'and sixty-six hours in a year, and you get about one hundred and fourteen years of computer '
                 'time. Better pack a lunch!', Write(lines[1]), Write(lines[2]))
        self.say("At one second per analysis, it's one hundred thousand seconds: about twenty-eight hours. Roughly "
                 'overnight. A fast method lets you search the whole candidate space, not just a rough shortlist.',
                 Write(lines[3]), Write(lines[4]))
        self.clear_stage()

        # ---------------- what accuracy means
        self.header("1.2 A note on the word 'accuracy'")
        self.tag("thesis")
        bx = self.box("caution", "In this thesis, **accuracy** means how correctly a method solves **its own assumed, "
                      "usually simplified, model** of the problem, **not** how well the answer matches reality. "
                      "When oxCaisson is called accurate, it means it reproduces the 3DFE solution of the **same "
                      "idealised** soil–caisson problem.", width_chars=70, size=26)
        bx.shift(UP * 1.2)
        self.say('Now, a quick word on words, and it really matters. In this thesis, accuracy means how correctly '
                 'a method solves its own assumed, usually simplified, model of the problem. It does not mean how '
                 'well the answer matches reality.', FadeIn(bx))
        self.tag("background")
        chain = VGroup(
            VGroup(RoundedRectangle(width=2.5, height=0.9, corner_radius=0.12, color=MUTED), T("real seabed", size=22)),
            VGroup(RoundedRectangle(width=3.2, height=0.9, corner_radius=0.12, color=ACCENT), T("idealised 3DFE model", size=22)),
            VGroup(RoundedRectangle(width=2.4, height=0.9, corner_radius=0.12, color=GREEN), T("oxCaisson", size=22)),
        )
        for c in chain:
            c[1].move_to(c[0])
        chain.arrange(RIGHT, buff=2.3).shift(DOWN * 1.3)
        a1 = Arrow(chain[0].get_right(), chain[1].get_left(), buff=0.1, color=MUTED)
        a2 = Arrow(chain[1].get_right(), chain[2].get_left(), buff=0.1, color=GREEN)
        l1 = para("validation: is the model right?", width_chars=13, size=16, color=MUTED).next_to(a1, DOWN, buff=0.15)
        l2 = para("verification: is it solved right?", width_chars=13, size=16, color=GREEN).next_to(a2, DOWN, buff=0.15)
        self.say('Engineers have two words for this. Verification asks: are we solving the model right? Validation '
                 'asks: is it the right model of reality? oxCaisson is judged on the step from idealised 3DFE to '
                 "springs. That's the verification step.", FadeIn(chain), GrowArrow(a1), GrowArrow(a2), FadeIn(l1), FadeIn(l2))
        self.say('Whether the idealised soil model represents a real seabed is a separate question, and the thesis '
                 "doesn't claim to answer it. So whenever you read that oxCaisson matches 3DFE within a few "
                 "percent, remember what's being compared.")
        self.clear_stage()
        self.board("Worked example: a smaller wind farm", given=[r"50\ \text{locations},\ \ 400\ (D, L)\ \text{pairs each}"],
                   find=r"\text{search time with 3DFE and with a 1-second method}", steps=[
            (r"50 \times 400 = 20\,000\ \text{analyses}", "That's 20,000 analyses in total."),
            (r"\text{3DFE: } 20\,000 \times 10\ \mathrm{h} = 200\,000\ \mathrm{h} \approx 23\ \text{years}",
             "At 10 hours each, 3DFE needs 200,000 hours. That's about 23 years of computing."),
            (r"\text{fast: } 20\,000 \times 1\ \mathrm{s} \approx 5.6\ \mathrm{h}",
             "A one-second method does the same search in about five and a half hours. Before dinner!"),
        ], kind="illustration", intro="Let's redo the estimate for a smaller farm, so you can see it isn't a "
                                       "fluke of big numbers.")
        self.check("A method is 3,600 times faster than 3DFE. A search that would take 3DFE one year takes about...",
                   options=["10 minutes", "2.4 hours", "1 day", "1 week"], correct=1,
                   explanation=["One year is about 8,766 hours. Divide by 3,600, and you get about 2.4 hours."])
        self.matters('On a real farm with hundreds of foundations, picking a slightly oversized caisson at every '
                     'location wastes steel, vessel time and money a hundred times over. A method fast enough to '
                     'search every option is what lets engineers find the truly cheapest safe design.')
        self.recap(['Methods were either accurate but slow, or fast but narrow.',
                    'Searching a huge candidate space with slow 3DFE can take a hundred years.',
                    "A rough shortlist can miss the true optimum: that's the lost opportunity cost."],
                   next_up="So what does a model look like that's as fast as a spring, but as accurate as 3DFE?")


# =====================================================================================
class S07_OxCaisson(C1Base):
    SECTION = "1.3 The proposed solution"

    def construct(self):
        self.hook('Can a bunch of springs really do the job of a three-dimensional supercomputer model?',
                  ['Bold claim coming up.',
                   'Can a stack of simple springs really do the job of a huge three-dimensional finite element '
                   'model?',
                   "Spoiler: yes. Up to four hundred and forty times faster in the hardest case. Let's see how."])
        self.section("Section 7", "The proposed solution: oxCaisson",
                     "a surrogate of 3DFE, for most ground conditions, under full 6DoF loading")
        self.objectives([
            "Explain what a surrogate model is, and how oxCaisson differs from a blind curve fit.",
            "Write the six-part load vector and its partner displacement vector.",
            "Calculate a speed-up factor from two run times.",
        ])
        self.definition("Surrogate model",
                        "A fast model that stands in for a slow, accurate one. It is calibrated so that it "
                        "reproduces the slow model's answers, at a tiny fraction of the cost.")
        self.definition("Six degrees of freedom",
                        "A rigid body can move in six independent ways: three translations and three rotations. So "
                        "a caisson's load has six parts, each with a partner displacement.",
                        formula=r"\vec P = [\,H_x,\ H_y,\ V,\ M_x,\ M_y,\ Q\,]^{\top}")
        self.tag("thesis")
        t = self.stage_title("oxCaisson: time-critical design methods")
        b = bullets(["a **family** of computationally efficient design methods for suction caissons",
                     "meant for **time-critical** applications such as large-scale foundation optimisation",
                     "unlike existing fast methods, they work for **most ground conditions** of practical importance",
                     "they handle the complete **six-degrees-of-freedom (6DoF)** loading",
                     "each method is **calibrated against 3DFE**, so oxCaisson is a **surrogate** model of 3DFE"],
                    width_chars=80, size=26).next_to(t, DOWN, buff=0.5)
        self.play(FadeIn(t))
        narr = ["oxCaisson is a family of computationally efficient design methods for suction caissons.",
                "They are meant for time-critical applications, such as large-scale foundation design optimisation. That "
                "is why the thesis calls them time-critical design methods.",
                "Unlike existing fast methods, they work for most ground conditions of practical importance.",
                "They also handle the complete six-degrees-of-freedom loading.",
                "And each method is calibrated against the results of 3DFE analyses. This makes oxCaisson a surrogate "
                "model of 3DFE."]
        for it, n in zip(b, narr):
            self.say(n, FadeIn(it, shift=RIGHT * 0.2), run_time=0.8)
        self.clear_stage()

        # ---------------- surrogate models
        self.header("1.3 What is a surrogate model?")
        self.tag("background")
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 6, 1], x_length=6.6, y_length=4.2,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-3.0, 0.0, 0])
        xl = T("input (caisson size, soil, load)", size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("output (stiffness, capacity…)", size=18, color=MUTED).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT)
        f = lambda x: 1.0 + 0.45 * x + 0.8 * np.sin(0.7 * x)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        xs = [0.5, 2.0, 3.5, 5.0, 6.5, 8.0, 9.5]
        dots = VGroup(*[Dot(ax.c2p(x, f(x)), color=RED, radius=0.09) for x in xs])
        hg = T("each red point = one slow 3DFE run (hours)", size=20, color=RED).move_to([4.0, 2.6, 0])
        self.say('So what exactly is oxCaisson? Think of it as a surrogate model: a cheap model trained to imitate '
                 'the input and output of an expensive one. Here the expensive one is 3DFE. Each red point is one '
                 'slow 3DFE run. Hours each!',
                 LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.4), FadeIn(hg), run_time=4)
        cur = ax.plot(f, x_range=[0, 10], color=GREEN, stroke_width=4)
        cl = T("surrogate: evaluated in milliseconds", size=20, color=GREEN).move_to([4.0, 2.1, 0])
        self.say('The cheap model, in green, is built to pass through those runs. And once it exists, you can '
                 'evaluate it anywhere, in milliseconds.', Create(cur), FadeIn(cl))
        many = VGroup(*[Dot(ax.c2p(x, f(x)), color=GREEN, radius=0.04) for x in np.linspace(0.2, 9.8, 60)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in many], lag_ratio=0.02), run_time=2)
        self.tag("interpretation")
        bx = self.box("reason", "oxCaisson is **not** a blind curve fit. Its structure is mechanics: slices, springs and "
                      "virtual work. Only the spring stiffnesses are calibrated. That structure is what lets it "
                      "extend to new soil profiles and flexible skirts, where a pure fit would fail.",
                      width_chars=40, size=22)
        bx.move_to([4.2, -0.9, 0])
        self.say("But here's an important twist. oxCaisson is not a blind curve fit like this green line. Its "
                 'skeleton is real mechanics: slices, springs and virtual work. Only the spring stiffnesses get '
                 'calibrated.',
                 FadeIn(bx))
        self.say('And that built-in mechanics is what lets it be reused for new soil profiles and flexible skirts, '
                 "where a pure curve fit would be clueless. Hold on to this. It's exactly the weakness of "
                 "macro-element models that we'll meet later.")
        self.clear_stage()

        # ---------------- ground conditions
        self.header("1.3 Ground conditions oxCaisson covers")
        self.tag("thesis")
        cols = VGroup()
        specs = [("homogeneous", "uniform stiffness", lambda z: 1.0, [SOIL]),
                 ("non-homogeneous", "stiffness changes with depth", lambda z: 0.25 + 0.75 * z, [SOIL]),
                 ("multi-layered", "distinct layers", lambda z: 0.4 if z < 0.35 else (1.0 if z < 0.7 else 0.6), ["#8D6E63", "#6D4C41", "#A1887F"])]
        for k, (name, sub, G, palette) in enumerate(specs):
            x0 = -4.6 + k * 4.6
            col = VGroup()
            if len(palette) == 1:
                r = Rectangle(width=1.4, height=3.6, fill_color=palette[0], fill_opacity=0.85, stroke_width=0)
                r.move_to([x0 - 0.9, -0.3, 0])
                col.add(r)
            else:
                hs = [0.35, 0.35, 0.30]
                y = 1.5
                for h, c in zip(hs, palette):
                    r = Rectangle(width=1.4, height=3.6 * h, fill_color=c, fill_opacity=0.9, stroke_width=0)
                    r.move_to([x0 - 0.9, y - 3.6 * h / 2, 0])
                    y -= 3.6 * h
                    col.add(r)
            ax = Axes(x_range=[0, 1.1, 1], y_range=[0, 1, 1], x_length=1.6, y_length=3.6,
                      axis_config={"color": MUTED, "include_ticks": False}).move_to([x0 + 1.0, -0.3, 0])
            prof = ax.plot_line_graph([G(z) for z in np.linspace(0, 0.999, 120)], [1 - z for z in np.linspace(0, 0.999, 120)],
                                      add_vertex_dots=False, line_color=GOLD, stroke_width=4)
            gl = T("G", size=20, color=GOLD).next_to(ax.x_axis, UP, buff=0.05).align_to(ax, RIGHT)
            zl = T("depth ↓", size=16, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.05).shift(DOWN * 1.3)
            nm = VGroup(T(name, size=26, weight=BOLD, color=ACCENT), T(sub, size=18, color=MUTED)).arrange(DOWN, buff=0.08)
            nm.move_to([x0, 2.45, 0])
            cols.add(VGroup(col, ax, prof, gl, zl, nm))
        narr = ["oxCaisson works for homogeneous soil, uniform stiffness everywhere. That is the toy problem of Chapter 3.",
                "For non-homogeneous soil, whose stiffness, G, changes with depth: typical of seabed clays that get stiffer "
                "as they are buried deeper. That is Chapter 4.",
                "And for multi-layered soil, with distinct layers of different stiffness, also handled by the method of "
                "Chapter 4. Remember this one: it is the case where an existing macro-element model failed."]
        for c, n in zip(cols, narr):
            self.say(n, FadeIn(c, shift=UP * 0.2), run_time=1.2)
        self.clear_stage()

        # ---------------- 6DoF loading
        self.header("1.3 Six-degrees-of-freedom (6DoF) loading")
        self.tag("thesis")
        # pseudo-3D caisson
        cyl_top = Ellipse(width=3.0, height=0.8, color=STEEL, fill_color=STEEL, fill_opacity=0.5).move_to([-3.2, 0.6, 0])
        cyl_bot = Ellipse(width=3.0, height=0.8, color=STEEL).move_to([-3.2, -1.4, 0])
        sides = VGroup(Line(cyl_top.get_left(), cyl_bot.get_left(), color=STEEL), Line(cyl_top.get_right(), cyl_bot.get_right(), color=STEEL))
        back = DashedVMobject(cyl_bot.copy().set_stroke(opacity=0.5))
        cais = VGroup(back, sides, cyl_top)
        self.play(Create(cais), run_time=1.5)
        o = np.array([-3.2, 0.6, 0])
        ex_, ey_, ez_ = RIGHT * 1.0, (RIGHT * 0.55 + UP * 0.45), DOWN * 1.0
        axes3 = VGroup(Arrow(o, o + ex_ * 2.2, buff=0, color=MUTED, stroke_width=2),
                       Arrow(o, o + ey_ * 2.2, buff=0, color=MUTED, stroke_width=2),
                       Arrow(o, o + ez_ * 0.0 + UP * 0.01, buff=0, color=MUTED, stroke_width=2))
        lx = T("x", size=20, color=MUTED).next_to(axes3[0].get_end(), RIGHT, buff=0.05)
        ly = T("y", size=20, color=MUTED).next_to(axes3[1].get_end(), UP, buff=0.05)
        Hx = Arrow(o + LEFT * 1.4 + UP * 0.05, o + LEFT * 0.1, buff=0, color=RED, stroke_width=6)
        Hy = Arrow(o - ey_ * 1.8, o - ey_ * 0.2, buff=0, color=RED, stroke_width=6)
        V = Arrow(o + UP * 1.8, o + UP * 0.2, buff=0, color=GOLD, stroke_width=6)
        Mx = curly_arrow(o + ex_ * 1.6, radius=0.3, color=ACCENT)
        My = curly_arrow(o + ey_ * 1.5, radius=0.3, color=ACCENT)
        Q = Arc(radius=0.55, start_angle=0, angle=1.6 * PI, color=GREEN, stroke_width=5, arc_center=o + UP * 0.9).stretch(0.35, 1).add_tip(tip_length=0.15)
        labs = VGroup(Tex_(r"H_x", size=32, color=RED).next_to(Hx, UP, buff=0.05),
                      Tex_(r"H_y", size=32, color=RED).next_to(Hy.get_start(), DOWN, buff=0.05),
                      Tex_(r"V", size=32, color=GOLD).next_to(V.get_start(), LEFT, buff=0.1),
                      Tex_(r"M_x", size=32, color=ACCENT).next_to(Mx, RIGHT, buff=0.05),
                      Tex_(r"M_y", size=32, color=ACCENT).next_to(My, UP, buff=0.05),
                      Tex_(r"Q", size=32, color=GREEN).next_to(Q, RIGHT, buff=0.05))
        self.play(GrowArrow(axes3[0]), GrowArrow(axes3[1]), FadeIn(lx), FadeIn(ly))
        self.say('Six degrees of freedom means six independent ways to move in three-dimensional space: three '
                 'translations, and three rotations. And each one has its own load.')
        self.say('Two horizontal forces: H x and H y.', GrowArrow(Hx), GrowArrow(Hy), FadeIn(labs[0]), FadeIn(labs[1]))
        self.say('A vertical force, V, which the thesis takes as positive downwards.', GrowArrow(V), FadeIn(labs[2]))
        self.say('Two overturning moments, M x and M y, which try to rock the caisson about the horizontal axes.',
                 Create(Mx), Create(My), FadeIn(labs[3]), FadeIn(labs[4]))
        self.say('And a torque, Q, which tries to twist it about the vertical axis.', Create(Q), FadeIn(labs[5]))
        vec = VGroup(Tex_(r"\vec P = [\,H_x,\ H_y,\ V,\ M_x,\ M_y,\ Q\,]^{\top}", size=40),
                     Tex_(r"\vec S = [\,S_x,\ S_y,\ S_z,\ \Theta_x,\ \Theta_y,\ \Theta_z\,]^{\top}", size=40),
                     T("each load does work through its own displacement", size=20, color=MUTED)).arrange(DOWN, buff=0.3)
        vec.move_to([3.4, 0.4, 0])
        self.say('The thesis collects them in a load vector, P, and the matching displacements in a vector, S: two '
                 'horizontal displacements, a vertical one, two rotations and a twist. Each load pairs up with its '
                 'own displacement. Remember that pairing. Chapter 2 is built on it.', Write(vec[0]), Write(vec[1]), FadeIn(vec[2]))
        self.clear_stage()

        # ---------------- speed-up
        self.header("1.3 How much faster?")
        self.tag("thesis")
        data = [("Ch 3: global stiffness, 144 runs", 36 * 3600, 1, "36 h", "< 1 s"),
                ("Ch 6: non-linear elastic", 5 * 3600, 2, "5 h", "2 s"),
                ("Ch 9: elasto-plastic", 1.7 * 3600, 14, "1.7 h", "14 s")]
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 3, 1], x_length=6.2, y_length=4.0,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.2, -0.1, 0])
        ticks = VGroup(*[T(f"10^{k}" if k else "1", size=16, color=MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.1) for k in range(6)])
        ticks = VGroup(*[Tex_(rf"10^{k}", size=24, color=MUTED).next_to(ax.c2p(k, 0), DOWN, buff=0.1) for k in range(6)])
        xl = T("seconds (log scale)", size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.55)
        self.play(Create(ax), FadeIn(ticks), FadeIn(xl))
        bars = VGroup()
        for i, (name, fe_s, ox_s, fe_t, ox_t) in enumerate(data):
            y = 2.5 - i
            w1 = ax.c2p(np.log10(fe_s), 0)[0] - ax.c2p(0, 0)[0]
            w2 = max(ax.c2p(np.log10(max(ox_s, 1.05)), 0)[0] - ax.c2p(0, 0)[0], 0.04)
            r1 = Rectangle(width=w1, height=0.32, fill_color=RED, fill_opacity=0.8, stroke_width=0).move_to(ax.c2p(0, y + 0.18), aligned_edge=LEFT)
            r2 = Rectangle(width=w2, height=0.32, fill_color=GREEN, fill_opacity=0.9, stroke_width=0).move_to(ax.c2p(0, y - 0.18), aligned_edge=LEFT)
            t1 = T(f"3DFE {fe_t}", size=18, color=RED).next_to(r1, RIGHT, buff=0.1)
            t2 = T(f"oxCaisson {ox_t}", size=18, color=GREEN).next_to(r2, RIGHT, buff=0.1)
            nm = para(name, width_chars=16, size=18, color=INK).next_to(ax.c2p(0, y), LEFT, buff=0.2)
            bars.add(VGroup(r1, r2, t1, t2, nm))
        narr = ["How much faster? These are forward pointers to later chapters. In Chapter 3, 3DFE took thirty-six hours to "
                "run the one hundred and forty-four analyses needed for the global stiffness results. oxCaisson-LE took "
                "less than a second in total.",
                "Chapter 6 reports five hours of 3DFE against two seconds for oxCaisson-NLE.",
                "And Chapter 9 reports one point seven hours of 3DFE against fourteen seconds for oxCaisson-LEPP."]
        for bb, n in zip(bars, narr):
            self.say(n, FadeIn(bb, shift=RIGHT * 0.3), run_time=1.2)
        self.tag("worked")
        sp = VGroup(Tex_(r"\frac{36\times3600}{1} > 130\,000\times", size=30),
                    Tex_(r"\frac{5\times3600}{2} = 9000\times", size=30),
                    Tex_(r"\frac{1.7\times3600}{14} = \frac{6120}{14} \approx 440\times", size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        sp.to_corner(UR, buff=0.5).shift(DOWN * 0.7)
        spr = BackgroundRectangle(sp, color=BG, fill_opacity=0.9, buff=0.15)
        self.say("Let's work out the speed-ups. More than one hundred and thirty thousand times faster for the "
                 'linear elastic case! Nine thousand times for the non-linear elastic case. And one point seven '
                 "hours is six thousand one hundred and twenty seconds. Divide by fourteen, and that's about four "
                 "hundred and forty times for the elasto-plastic case, which matches the thesis's figure. Not bad "
                 'at all.', FadeIn(spr), Write(sp))
        self.why("Why is a chain of springs so much faster than 3DFE?",
                 ["Count the unknowns. A 3DFE mesh of a caisson in soil can have **hundreds of thousands** of "
                  "nodal displacements, all solved together.",
                  "oxCaisson has a few dozen slices with **six** unknowns each: hundreds of unknowns, not hundreds of "
                  "thousands.",
                  "The work to solve a system grows **faster than linearly** with its size, so 1000 times fewer unknowns "
                  "can mean far more than 1000 times less work.",
                  "Non-linear problems repeat that solve many times (iterations, load steps). Every saving is multiplied. "
                  "We will see the finite element machinery properly in Section 13."])
        self.clear_stage()
        self.check("3DFE takes 2 hours for a load case, and oxCaisson takes 3 seconds. What's the speed-up?",
                   options=["40 times", "600 times", "2,400 times", "7,200 times"], correct=2,
                   explanation=["Two hours is 7,200 seconds. Divide by 3, and you get 2,400 times faster."])
        self.matters('For a designer, this means a load case that took hours in 3DFE can be checked in under a second, '
                     'for any of the six load components. So all six degrees of freedom of a real wind load can be '
                     'checked for every candidate caisson.')
        self.recap(['oxCaisson is a surrogate of 3DFE, but built from real mechanics, not a blind fit.',
                    'Loads come as a six-part vector: H x, H y, V, M x, M y and Q, each paired with its own '
                    'displacement.',
                    'Speed-ups range from about four hundred and forty times to over a hundred thousand times.'],
                   next_up='But fast at what, exactly? What checks does every foundation have to pass?')


# =====================================================================================
class S08_LimitStates(C1Base):
    SECTION = "1.2 Limit states"

    def construct(self):
        self.hook('A foundation can fail without ever collapsing. How?',
                  ["Here's a riddle.",
                   'A foundation can fail without ever collapsing. How is that possible?',
                   'The answer is in three little letters each: FLS, SLS and ULS.'])
        self.section("Section 8", "Limit states: the three checks every foundation must pass",
                     "FLS, SLS and ULS on one load-displacement curve")
        self.objectives([
            "Define the fatigue, serviceability and ultimate limit states.",
            "Place each limit state on a load-displacement curve.",
            "Say which part of the soil response each one needs.",
        ])
        self.definition("Limit state",
                        "A condition beyond which the structure no longer meets a design requirement. It need not be "
                        "a collapse: too much tilt, or too much fatigue damage, also counts.",
                        spoken="Here's the formal definition. A limit state is a condition beyond which the "
                               "structure no longer meets a design requirement. And notice, it doesn't have to be a "
                               "collapse. Too much tilt, or too much fatigue damage, counts too.")
        self.tag("thesis")
        d = VGroup(T("Definition 1.1 (limit state)", size=26, color=ACCENT, weight=BOLD),
                   para("A limit state is a condition **beyond which** a structure, or part of it, **exceeds a specified "
                        "design requirement**.", width_chars=60, size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        dr = SurroundingRectangle(d, color=ACCENT, buff=0.35, corner_radius=0.15, fill_color=ACCENT, fill_opacity=0.06)
        VGroup(dr, d).move_to(UP * 0.6)
        self.say('Definition 1.1. A limit state is a condition beyond which a structure, or part of it, exceeds a '
                 'specified design requirement. Think of it as a line you must never cross.', Create(dr), FadeIn(d))
        self.say('After installation, every foundation design has to satisfy three key limit states: fatigue, '
                 'serviceability and ultimate.')
        self.clear_stage()
        tb = table([["Limit state", "What it checks", "How the foundation behaves", "Typical design question (added)"],
                    ["**FLS**, fatigue", "Damage that builds up from repeated loads",
                     "Loads are small, so behaviour is close to linear elastic",
                     "Is the stiffness right, and does repeated loading stay harmless?"],
                    ["**SLS**, serviceability", "Displacement stays within what normal use allows",
                     "Loads pass the linear range; the curve starts to bend", "Will the turbine tilt or settle more than allowed?"],
                    ["**ULS**, ultimate", "The foundation carries the load without failing",
                     "Load reaches ultimate capacity; displacements become excessive", "Can the foundation survive the extreme storm?"]],
                   [2.6, 3.4, 3.6, 3.6], size=20)
        tb.move_to(UP * 0.4)
        if tb.height > 5.4:
            tb.scale_to_fit_height(5.4)
        self.say("Here's the thesis's Section 1.2 as a table. I've added a column with the typical design question "
                 'for each.',
                 FadeIn(tb), run_time=1.5)
        self.say('The fatigue limit state checks damage that builds up from repeated loads. The loads are small, '
                 'so the behaviour is close to linear elastic. The question: is the foundation stiffness right, '
                 'and does all that repeated loading stay harmless?')
        self.say('The serviceability limit state checks that displacement or deformation stays within what normal '
                 'use allows. Loads go past the linear range, and the curve starts to bend. Will the turbine tilt '
                 'or settle more than allowed?')
        self.say('The ultimate limit state checks that the foundation carries the load without failing. The load '
                 'reaches its ultimate capacity, and displacements get excessive. The big question: can it survive '
                 'the extreme storm?')
        self.clear_stage()

        # ---------------- curve (Fig 1.5)
        self.header("1.2 Thesis Figure 1.5: all three on one curve")
        self.tag("thesis")
        ax = Axes(x_range=[0, 12, 2], y_range=[0, 1.1, 0.5], x_length=8, y_length=4.6,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-1.6, 0.1, 0])
        xl = T("displacement", size=22, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("load", size=22, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        g = lambda u: u / (1 + u)
        tracker = ValueTracker(0.01)
        path = always_redraw(lambda: ax.plot(g, x_range=[0, tracker.get_value()], color=INK, stroke_width=4))
        dot = always_redraw(lambda: Dot(ax.c2p(tracker.get_value(), g(tracker.get_value())), color=GOLD, radius=0.08))
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.add(path, dot)
        lin = DashedLine(ax.c2p(0, 0), ax.c2p(1.1, 1.1), color=ACCENT)
        self.say('Thesis Figure 1.5 puts all three limit states on one idealised load-displacement curve. Watch '
                 "the load rise. At first the curve is straight. That's the FLS region.", tracker.animate.set_value(0.3), Create(lin), run_time=3)
        zone1 = ax.get_area(ax.plot(g, x_range=[0, 0.3]), x_range=[0, 0.3], color=ACCENT, opacity=0.25)
        self.add(zone1)
        f1 = T("FLS: straight, linear elastic", size=22, color=ACCENT).move_to(ax.c2p(4.2, 0.12))
        self.play(FadeIn(f1))
        self.say('Under FLS, the loads are at the low end of what the foundation will see in its life. So the '
                 'behaviour is approximately linear elastic.')
        self.say("Then the curve bends over. That's the SLS region. The loads go beyond the linear elastic range, "
                 'and the response turns non-linear. See the curve peeling away from the dashed straight line?',
                 tracker.animate.set_value(3.0), run_time=4)
        zone2 = ax.get_area(ax.plot(g, x_range=[0.3, 3.0]), x_range=[0.3, 3.0], color=GREEN, opacity=0.25)
        f2 = T("SLS: curving, non-linear", size=22, color=GREEN).move_to(ax.c2p(4.6, 0.45))
        self.add(zone2)
        self.play(FadeIn(f2))
        cap = DashedLine(ax.c2p(0, 1.0), ax.c2p(12, 1.0), color=GOLD)
        capl = T("ultimate capacity", size=20, color=GOLD).next_to(cap, UP, buff=0.05).align_to(cap, RIGHT)
        self.say('And finally the curve flattens at the capacity. The ULS region. The foundation reaches its '
                 'ultimate load capacity, and the displacements get excessive.', tracker.animate.set_value(12), Create(cap), FadeIn(capl), run_time=4)
        zone3 = ax.get_area(ax.plot(g, x_range=[3.0, 12]), x_range=[3.0, 12], color=GOLD, opacity=0.2)
        f3 = T("ULS: flat, at capacity", size=22, color=GOLD).move_to(ax.c2p(8.5, 0.6))
        self.add(zone3)
        self.play(FadeIn(f3))
        side = bullets(["**FLS** needs the small-strain **stiffness**",
                        "**SLS** needs the **curved** part",
                        "**ULS** needs to know when the soil **fails**"], width_chars=26, size=22).move_to([4.9, 0.6, 0])
        self.tag("background")
        self.say('So each limit state needs a different kind of model. The fatigue check mostly needs the '
                 'small-strain, linear elastic stiffness. The serviceability check needs the curved part. And the '
                 'ultimate check needs a model that knows when the soil fails under combined loads.', FadeIn(side))
        self.say("A linear spring can't answer the last two questions. And a pure capacity calculation can't "
                 'answer the first two. That, right there, is the whole logic behind the oxCaisson family.')
        self.clear_stage()

        # ---------------- FLS background: natural frequency
        self.header("1.2 Background: why stiffness matters for fatigue")
        self.tag("background")
        wall = dashpot_free_ground(1.4).rotate(PI).move_to([-5.0, 1.8, 0])
        mass_y = ValueTracker(0)
        sp = always_redraw(lambda: spring([-5.0, 1.75, 0], [-5.0, 0.2 + mass_y.get_value(), 0], coils=7, width=0.2))
        mass = always_redraw(lambda: Square(0.8, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([-5.0, -0.2 + mass_y.get_value(), 0]))
        ml = always_redraw(lambda: T("m", size=26, color=BG, weight=BOLD).move_to(mass))
        kl = T("k", size=26, color=GOLD).move_to([-4.4, 1.0, 0])
        self.add(wall, sp, mass, ml, kl)
        fn = Tex_(r"f_n = \frac{1}{2\pi}\sqrt{\frac{k}{m}}", size=56).move_to([0.2, 1.6, 0])
        self.say("Here's a fun one. A turbine on its tower and foundation behaves, roughly, like a mass on a "
                 'spring. Pull it and let go, and it wobbles at its natural frequency: f n equals one over two pi, '
                 'times the square root of k over m.',
                 Write(fn))
        self.play(mass_y.animate.set_value(-0.5), run_time=0.5)
        for _ in range(3):
            self.play(mass_y.animate.set_value(0.5), run_time=0.5, rate_func=smooth)
            self.play(mass_y.animate.set_value(-0.5), run_time=0.5, rate_func=smooth)
        self.play(mass_y.animate.set_value(0), run_time=0.4)
        self.say("Here k is the stiffness of the whole system, and the foundation's stiffness is part of it. "
                 'Softer foundation, lower natural frequency. Stiffer foundation, higher frequency.')
        fax = NumberLine(x_range=[0, 0.7, 0.1], length=8.5, color=MUTED, include_numbers=True, font_size=20,
                         decimal_number_config={"num_decimal_places": 1}).move_to([1.6, -1.2, 0])
        fl = T("frequency (Hz)", size=18, color=MUTED).next_to(fax, DOWN, buff=0.4)
        b1 = Rectangle(width=fax.n2p(0.17)[0] - fax.n2p(0.08)[0], height=0.5, fill_color=RED, fill_opacity=0.45, stroke_width=0)
        b1.move_to([(fax.n2p(0.17)[0] + fax.n2p(0.08)[0]) / 2, -0.85, 0])
        b3 = Rectangle(width=fax.n2p(0.50)[0] - fax.n2p(0.25)[0], height=0.5, fill_color=RED, fill_opacity=0.45, stroke_width=0)
        b3.move_to([(fax.n2p(0.50)[0] + fax.n2p(0.25)[0]) / 2, -0.85, 0])
        l1 = T("1P", size=22, color=RED, weight=BOLD).move_to(b1)
        l3 = T("3P", size=22, color=RED, weight=BOLD).move_to(b3)
        ok = Rectangle(width=fax.n2p(0.25)[0] - fax.n2p(0.17)[0], height=0.5, fill_color=GREEN, fill_opacity=0.35, stroke_width=0)
        ok.move_to([(fax.n2p(0.25)[0] + fax.n2p(0.17)[0]) / 2, -0.85, 0])
        okl = T("soft-stiff target", size=18, color=GREEN).next_to(ok, UP, buff=0.12)
        self.say("Why care? Because a turbine gets shaken at particular frequencies. 1P is the rotor's rotation "
                 'frequency. 3P is the blade-passing frequency: three blades passing the tower every turn. For a '
                 'big turbine turning at roughly five to ten revolutions per minute, these are bands like the ones '
                 'shown here, as an illustration.', Create(fax), FadeIn(fl), FadeIn(b1), FadeIn(b3), FadeIn(l1), FadeIn(l3))
        fnd = Triangle(color=GOLD, fill_opacity=1).scale(0.15).rotate(PI).move_to([fax.n2p(0.21)[0], -0.45, 0])
        self.say("Designers usually aim the natural frequency into the narrow gap between 1P and 3P. That's called "
                 'soft-stiff design. Get the foundation stiffness wrong, and f n can drift right into a red band. '
                 'Resonance. Not fun.', FadeIn(ok), FadeIn(okl), FadeIn(fnd))
        self.play(fnd.animate.move_to([fax.n2p(0.28)[0], -0.45, 0]), run_time=1.5)
        self.play(fnd.animate.move_to([fax.n2p(0.21)[0], -0.45, 0]), run_time=1.0)
        self.why("Why would a frequency in the red band be so damaging, if each load is small?",
                 ["Near resonance, every small push arrives **in step** with the motion, so the response is **amplified** "
                  "many times.",
                  "Bigger stress cycles in the tower and welds, repeated **millions** of times, add up to fatigue damage.",
                  "Fatigue damage is counted with Miner's rule: D = Σ nᵢ / Nᵢ, cycles applied over cycles to failure at "
                  "each stress level; failure when D reaches 1.",
                  "So the FLS check is really a **stiffness** check. That is why even the simplest member, oxCaisson-LE, "
                  "is useful: it gets the small-strain stiffness right."])
        self.clear_stage()

        # ---------------- SLS and ULS background
        self.header("1.2 Background: what SLS and ULS look like")
        self.tag("background")
        sb = sea_and_seabed(show_sea=False, seabed=-0.6, bottom=-2.6)
        c = caisson_section(D=2.2, L=1.3, t=0.06, lid=0.12, top_y=-0.48, plug=False).shift(LEFT * 3.5)
        tw = Rectangle(width=0.18, height=3.2, fill_color=INK, fill_opacity=1, stroke_width=0).next_to(c[0], UP, buff=0).shift(DOWN * 0.0)
        grp = VGroup(c, tw)
        self.play(FadeIn(sb), FadeIn(grp))
        ref = DashedLine(tw.get_bottom(), tw.get_bottom() + UP * 3.4, color=MUTED)
        self.add(ref)
        self.play(Rotate(grp, angle=-0.08, about_point=c[0].get_bottom() + DOWN * 0.6), run_time=2)
        ang = Arc(radius=1.6, start_angle=PI / 2, angle=-0.08, arc_center=tw.get_bottom(), color=GOLD, stroke_width=4)
        al = T("tilt θ", size=22, color=GOLD).next_to(ang, UR, buff=0.1)
        self.say('Serviceability is about how far the foundation moves under working loads. For a turbine, the key '
                 'number is usually the permanent tilt. It has to stay within a tiny limit, a fraction of a '
                 'degree, set by the turbine maker. Settlement matters too.', Create(ang), FadeIn(al))
        uls = VGroup(T("ULS: capacity is not one number", size=26, color=GOLD, weight=BOLD),
                     para("Under combined V, H and M, the load the soil can carry depends on the **mix**. More moment "
                          "means less vertical capacity, and so on. The set of all failure combinations forms a "
                          "**failure envelope** (a yield surface): Chapters 7 to 9.", width_chars=44, size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        uls.move_to([3.2, 1.2, 0])
        self.say("The ultimate limit state is about failure in the extreme storm. And here's a sneaky point: under "
                 "combined loads, capacity isn't one number. How much vertical load the caisson can take depends "
                 'on how much moment and horizontal load are acting at the same time.', FadeIn(uls))
        self.say('All the combinations at which it fails form a failure envelope, also called a yield surface. '
                 'Building those surfaces is the job of Chapters 7, 8 and 9.')
        self.clear_stage()
        self.check("Under normal working wind, a turbine tilts more than the designer allows, but nothing breaks. "
                   "Which limit state has it failed?",
                   options=["FLS", "SLS", "ULS"], correct=1,
                   explanation=["Tilt under working loads is a serviceability check, so it's SLS.",
                                "Nothing collapsed, but the turbine can't do its job properly. That's exactly a "
                                "failure without collapse."])
        self.matters('A real offshore turbine must pass all three checks: millions of small wave and wind cycles, a '
                     'strict tilt limit of a fraction of a degree, and the hundred-year storm. Miss any one of them, '
                     'and the design fails, even if the others pass easily.')
        self.recap(['FLS: fatigue under millions of small loads, needs the elastic stiffness.',
                    'SLS: tilt and settlement under working loads, needs the curved part.',
                    'ULS: survival in the extreme storm, needs a failure envelope under combined loads.'],
                   next_up="Can one simple formula show all three regions at once? Let's build one, and find a surprising "
                           'factor of eighty-one.')


# =====================================================================================
class S09_Hyperbola(C1Base):
    SECTION = "1.2 A worked example of the three regions"

    def construct(self):
        self.hook('If you add nine times more load, how much further does the foundation move?',
                  ['Guess the number.',
                   'If you put nine times more load on a foundation, how much further does it move?',
                   'Nine times? Hold that guess. The real answer is a lot bigger.'])
        self.section("Section 9", "Worked example: one curve, three regions",
                     "the hyperbolic load-displacement law, secant stiffness, and why ULS means 'excessive displacement'")
        self.objectives([
            "Rearrange the hyperbolic load law to give the displacement for a given load.",
            "Derive the secant and the tangent stiffness.",
            "Use the law to show why the displacement runs away near the ultimate load.",
        ])
        self.definition("Secant stiffness",
                        "The load divided by the displacement: the slope of a straight line from the origin to the "
                        "current point on the curve.", formula=r"K_s = \frac{F}{u}")
        self.definition("Tangent stiffness",
                        "The slope of the curve itself at the current point: how much extra load each extra bit of "
                        "displacement buys.", formula=r"K_t = \frac{dF}{du}")
        self.tag("illustration")
        eq = Tex_(r"F", r"=", r"\frac{K\,u}{1 + K u / F_u}", size=60).move_to([0, 2.0, 0])
        self.play(Write(eq))
        w = bullets(["F = load,  u = displacement", "K = initial stiffness (slope at the start)", "Fu = capacity (the asymptote)"],
                    width_chars=40, size=24).next_to(eq, DOWN, buff=0.4)
        self.say('The guide adds a worked example, with made-up numbers, to show all three regions in one formula. '
                 'Let load F and displacement u follow this hyperbola, with initial stiffness K and capacity F u.', FadeIn(w))
        self.why("Why does this formula have exactly the shape we want: straight at first, flat at the end?",
                 ["When u is **small**, Ku/Fu ≪ 1, the denominator ≈ 1, so F ≈ K·u: a **straight line** of slope K.",
                  "When u is **large**, Ku/Fu ≫ 1, the 1 is negligible, so F ≈ Ku / (Ku/Fu) = **Fu**: flat at the capacity.",
                  "In between, the denominator grows smoothly, so the curve **bends** smoothly from one to the other.",
                  "One formula, two parameters, three regions. It is a very common soil model (Kondner's hyperbola)."])
        self.clear_stage()

        # ---------------- derivation of secant stiffness
        self.header("1.2 Secant stiffness: derivation (worked here)")
        self.tag("derivation")
        steps = VGroup(
            Tex_(r"F\,\Big(1 + \frac{K u}{F_u}\Big) = K u", size=40),
            Tex_(r"F + \frac{F}{F_u}\,K u = K u", size=40),
            Tex_(r"F = K u - f\,K u,\qquad f \equiv \frac{F}{F_u}", size=40),
            Tex_(r"F = K u\,(1 - f)", size=40),
            Tex_(r"\boxed{\ \frac{F}{u} = K\,(1-f)\ }", size=48, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([-3.6, 0.2, 0])
        notes = ["Multiply both sides by the denominator.",
                 "Expand the bracket.",
                 "Recognise F over F u as the fraction of capacity, f, and move the term across.",
                 "Factor out K u.",
                 "Divide by u. The secant stiffness, load over displacement, is K times one minus f."]
        narr = ["Let us derive the secant stiffness, load divided by displacement. First, multiply both sides by the "
                "denominator.",
                "Expand the bracket: F plus F over F u, times K u, equals K u.",
                "Now F over F u is just the fraction of capacity being used. Call it f. Move that term to the right: F "
                "equals K u minus f K u.",
                "Factor out K u: F equals K u times one minus f.",
                "Divide by u. The secant stiffness, F over u, equals K times one minus f. A beautifully simple result."]
        for s_, n in zip(steps, narr):
            self.say(n, Write(s_), run_time=1.5)
        tb = table([["fraction of capacity f", "secant stiffness F/u", "region"],
                    ["0.1", "0.9 K", "nearly linear: **FLS**"],
                    ["0.5", "0.5 K", "clearly non-linear: **SLS**"],
                    ["0.9", "0.1 K", "close to failure: **ULS**"]], [1.9, 1.9, 2.4], size=20)
        tb.move_to([3.8, 0.4, 0])
        self.say("Let's read off some values. At ten percent of capacity, the secant stiffness is still zero point "
                 "nine K. Nearly linear. That's FLS territory. At fifty percent it's half of K: clearly "
                 'non-linear, SLS. And at ninety percent? Just a tenth of K!', FadeIn(tb))
        self.clear_stage()

        # ---------------- secant lines animation + 81 times
        self.header("1.2 Nine times the load, eighty-one times the displacement")
        self.tag("illustration")
        K, Fu = 1.0, 1.0
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 1.05, 0.1], x_length=7.4, y_length=4.6,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([-2.4, 0.0, 0])
        xl = Tex_(r"u\ \ [F_u/K]", size=28, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = Tex_(r"F/F_u", size=28, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        cur = ax.plot(lambda u: u / (1 + u), x_range=[0, 10], color=INK, stroke_width=4)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(cur))
        ftr = ValueTracker(0.1)
        def upos(f):
            return f / (1 - f)
        sec = always_redraw(lambda: Line(ax.c2p(0, 0), ax.c2p(min(upos(ftr.get_value()) * 1.6, 10), min(upos(ftr.get_value()) * 1.6, 10) * (1 - ftr.get_value())),
                                         color=GOLD, stroke_width=3))
        pdot = always_redraw(lambda: Dot(ax.c2p(upos(ftr.get_value()), ftr.get_value()), color=GOLD, radius=0.08))
        lab = always_redraw(lambda: Tex_(rf"f={ftr.get_value():.2f},\ \ F/u = {1 - ftr.get_value():.2f}K,\ \ u = {upos(ftr.get_value()):.2f}\,F_u/K",
                                         size=30, color=GOLD).move_to([-2.0, 2.9, 0]))
        self.add(sec, pdot, lab)
        self.say('The gold line is the secant, from the origin to the current point. Its slope is the secant '
                 'stiffness. Watch it swing down as the load creeps towards capacity.', ftr.animate.set_value(0.5), run_time=4)
        self.play(ftr.animate.set_value(0.9), run_time=4)
        eqs = VGroup(Tex_(r"u = \frac{F}{K(1-f)} = \frac{F_u}{K}\,\frac{f}{1-f}", size=36),
                     Tex_(r"f=0.1:\ u = 0.11\,F_u/K", size=32),
                     Tex_(r"f=0.9:\ u = 9\,F_u/K", size=32),
                     Tex_(r"\frac{9}{0.111} = 81", size=40, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([4.3, 0.2, 0])
        self.say('Now the displacements. From F over u equals K times one minus f, we get u equals F u over K, '
                 'times f over one minus f.', Write(eqs[0]))
        self.say("At ten percent of capacity, u is zero point one one F u over K. At ninety percent, it's nine F u "
                 'over K. So nine times the load gives about eighty-one times the displacement. Eighty-one!', Write(eqs[1]), Write(eqs[2]), Write(eqs[3]))
        self.why("Why 81, and not 9?",
                 ["u = (Fu/K)·f/(1−f) has two parts: the **load fraction f**, and the **softening factor 1/(1−f)**.",
                  "Going from f = 0.1 to f = 0.9 multiplies f by **9**.",
                  "It also multiplies 1/(1−f) from 1/0.9 ≈ 1.11 to 1/0.1 = 10, another factor of **9**.",
                  "9 × 9 = **81**. The soil carries more load and gets softer at the same time. This is the 'excessive "
                  "displacement' that marks ULS."])
        self.clear_stage()

        # ---------------- tangent stiffness extra
        self.header("1.2 Extra: tangent stiffness (worked here)")
        self.tag("derivation")
        st = VGroup(Tex_(r"\frac{dF}{du} = \frac{K\,(1 + Ku/F_u) - Ku\,(K/F_u)}{(1+Ku/F_u)^2} = \frac{K}{(1+Ku/F_u)^2}", size=36),
                    Tex_(r"1 + \frac{Ku}{F_u} = \frac{1}{1-f}\quad(\text{from } F = Ku(1-f))", size=34),
                    Tex_(r"\boxed{\ \frac{dF}{du} = K\,(1-f)^2\ }", size=46, color=GOLD)).arrange(DOWN, buff=0.3)
        st.scale(0.85).to_edge(UP, buff=0.85)
        self.say("One more step you'll need later, so let's do it now. The tangent stiffness is the slope of the "
                 'curve right at the current point, d F by d u. The quotient rule gives K over one plus K u over F '
                 'u, all squared.', Write(st[0]))
        self.say('And from our previous result, one plus K u over F u is one over one minus f. So the tangent '
                 'stiffness is K times one minus f, squared. Neat!', Write(st[1]), Write(st[2]))
        tb = table([["f", "secant F/u", "tangent dF/du"], ["0.1", "0.90 K", "0.81 K"], ["0.5", "0.50 K", "0.25 K"], ["0.9", "0.10 K", "0.01 K"]],
                   [1.4, 2.4, 2.4], size=20).next_to(st, DOWN, buff=0.3)
        self.say('The tangent always falls faster than the secant. At ninety percent of capacity, the next little '
                 'bit of load meets only one percent of the initial stiffness. Chapter 6 uses exactly these two '
                 'ideas, secant and tangent stiffness, for oxCaisson-NLE.', FadeIn(tb))
        self.clear_stage()

        # ---------------- limit analysis excluded
        self.header("1.2 Why limit analysis is left out")
        self.tag("thesis")
        lt = self.stage_title("Methods that check only ULS are left out")
        self.play(FadeIn(lt))
        self.say('Many design methods exist for each limit state, with different complexity, accuracy and '
                 'efficiency. The thesis only reviews methods that can handle all three limit states. So it leaves '
                 'out methods like limit analysis, which can only handle ULS. For example Aubeny and others in '
                 '2003, and Aubeny and Murff in 2005.')
        self.tag("background")
        ax = NumberLine(x_range=[0, 10, 1], length=10, color=MUTED, include_ticks=False).shift(DOWN * 0.3)
        true = Dot(ax.n2p(5.5), color=GOLD, radius=0.12)
        tl = T("true collapse load", size=22, color=GOLD).next_to(true, UP, buff=0.3)
        lo = Arrow(ax.n2p(1.5) + DOWN * 0.6, ax.n2p(4.5) + DOWN * 0.6, buff=0, color=GREEN)
        hi = Arrow(ax.n2p(9.5) + DOWN * 0.6, ax.n2p(6.5) + DOWN * 0.6, buff=0, color=RED)
        lol = para("lower bound: any stress field in equilibrium that nowhere exceeds yield → safe load ≤ collapse",
                   width_chars=30, size=20, color=GREEN).next_to(lo, DOWN, buff=0.2)
        hil = para("upper bound: any collapse mechanism, energy balance → load ≥ collapse", width_chars=28, size=20,
                   color=RED).next_to(hi, DOWN, buff=0.2)
        self.play(Create(ax), FadeIn(true), FadeIn(tl))
        self.say('Quick background: limit analysis uses the two bound theorems of plasticity. The lower bound '
                 "theorem: any stress field that's in equilibrium and nowhere exceeds yield gives a load that's "
                 'safe, at or below collapse.', GrowArrow(lo), FadeIn(lol))
        self.say('The upper bound theorem: any assumed collapse mechanism, with the work done by the loads set '
                 'equal to the energy dissipated, gives a load at or above collapse. Squeeze the two together, and '
                 'you trap the true collapse load in between.', GrowArrow(hi), FadeIn(hil))
        self.say("But spot what's missing. Displacements! Limit analysis jumps straight to collapse and never "
                 'works out how far the foundation moves before that. So it has nothing to say about FLS or SLS, '
                 'and the thesis sets it aside.')
        self.clear_stage()
        self.board("Worked example: a caisson at 80% of capacity",
                   given=[r"K = 500\ \mathrm{MN/m},\ \ F_u = 50\ \mathrm{MN},\ \ F = 40\ \mathrm{MN}"],
                   find=r"u,\ K_s,\ K_t", steps=[
            (r"f = \frac{F}{F_u} = 0.8,\qquad \frac{F_u}{K} = 0.1\ \mathrm{m}",
             "The load ratio f is 0.8, and F u over K is 0.1 metres."),
            (r"u = \frac{F_u}{K}\,\frac{f}{1-f} = 0.1 \times \frac{0.8}{0.2} = 0.4\ \mathrm{m}",
             "So u is 0.1, times 0.8 over 0.2. That's 0.4 metres."),
            (r"K_s = K(1-f) = 500 \times 0.2 = 100\ \mathrm{MN/m}",
             "The secant stiffness has dropped to a fifth of K: 100 meganewtons per metre."),
            (r"K_t = K(1-f)^2 = 500 \times 0.04 = 20\ \mathrm{MN/m}",
             "And the tangent stiffness is only 20. Each extra meganewton now costs five centimetres of movement."),
        ], kind="illustration", intro="Let's use all three formulas on one example.")
        self.check("At half the ultimate load, f = 0.5, what is the tangent stiffness as a fraction of K?",
                   options=["0.5", "0.25", "0.75", "1"], correct=1,
                   explanation=["The tangent stiffness is K times one minus f, squared. Half squared is a quarter."])
        self.matters('This is why tilt limits can control a real design: near capacity, a little more load means a lot '
                     "more movement. A caisson that's perfectly strong enough can still tilt too much, so the "
                     'serviceability check really matters.')
        self.recap(['The hyperbola F equals K u over one plus K u over F u shows all three regions.',
                    'Secant stiffness is K times one minus f. Tangent stiffness is K times one minus f, squared.',
                    "Nine times the load gave eighty-one times the displacement. Limit analysis can't see that, so "
                    'the thesis sets it aside.'],
                   next_up='To understand the soil inside oxCaisson, we need a few tools: stress, strain, and three soil '
                           "models. Let's build them.")


# =====================================================================================
class S10_ContinuumPrimer(C1Base):
    SECTION = "Background primer: stress, strain, soil models"

    def construct(self):
        self.hook("What's the difference between soil that springs back and soil that remembers?",
                  ['Think about this.',
                   'Squash some soil, then let go. Does it spring back, or does it remember?',
                   "The answer decides which oxCaisson model you need. Let's build the toolkit."])
        self.section("Section 10", "Background primer: stress, strain and three soil models",
                     "what 'linear elastic', 'non-linear elastic' and 'elastic, perfectly plastic' really mean")
        self.objectives([
            "Define stress, strain, and the elastic constants E, G and nu.",
            "Tell apart linear elastic, non-linear elastic and elastic perfectly plastic soil.",
            "Show why von Mises clay yields when the shear stress reaches s u.",
        ])
        self.definition("Poisson's ratio",
                        "Minus the sideways strain divided by the strain along the load. For undrained clay it is "
                        "close to one half, because the volume cannot change.",
                        formula=r"\nu = -\,\frac{\varepsilon_{\text{lateral}}}{\varepsilon_{\text{axial}}}")
        self.definition("Undrained shear strength",
                        "The largest shear stress a clay can carry when it is loaded too fast for water to drain "
                        "out. It is written s u.", formula=r"s_u")
        self.tag("background")
        # stress cube
        sq = Square(2.2, color=INK, fill_color=SOIL, fill_opacity=0.4).move_to([-4.0, 0.3, 0])
        sn = Arrow(sq.get_right(), sq.get_right() + RIGHT * 1.1, buff=0, color=GOLD, stroke_width=6)
        ss = Arrow(sq.get_corner(UR) + DOWN * 0.3, sq.get_corner(UR) + DOWN * 0.3 + UP * 0.0 + DOWN * 1.4, buff=0, color=RED, stroke_width=6)
        ss = Arrow(sq.get_right() + RIGHT * 0.15 + DOWN * 0.7, sq.get_right() + RIGHT * 0.15 + UP * 0.7, buff=0, color=RED, stroke_width=6)
        sl = Tex_(r"\sigma", size=40, color=GOLD).next_to(sn, RIGHT, buff=0.1)
        tl = Tex_(r"\tau", size=40, color=RED).next_to(ss, RIGHT, buff=0.1).shift(UP * 0.5)
        self.play(FadeIn(sq))
        self.say('Chapter 1 names three soil models: linear elastic, small-strain non-linear elastic, and linear '
                 'elastic perfectly plastic, with a von Mises criterion. To really get them, we need a few ideas '
                 "from continuum mechanics. Background time! I'll keep it to exactly what the thesis needs.")
        self.say('Stress is force per unit area, acting on a surface inside the material. The part perpendicular '
                 'to the surface is the normal stress, sigma. The part along the surface is the shear stress, tau.',
                 GrowArrow(sn), GrowArrow(ss), FadeIn(sl), FadeIn(tl))
        defs = VGroup(Tex_(r"\varepsilon = \frac{\Delta L}{L}\quad(\text{normal strain})", size=34),
                      Tex_(r"\gamma \approx \text{change of a right angle}\quad(\text{shear strain})", size=34),
                      Tex_(r"\sigma = E\,\varepsilon,\qquad \tau = G\,\gamma", size=40, color=GOLD),
                      Tex_(r"G = \frac{E}{2(1+\nu)}", size=40, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([2.6, 0.6, 0])
        self.say('Strain is the deformation that results. Normal strain, epsilon, is change in length over length. '
                 'Shear strain, gamma, is the change of a right angle: how much a square gets squashed into a '
                 'rhombus.', Write(defs[0]), Write(defs[1]))
        sh = sq.copy().set_fill(opacity=0.0).set_stroke(color=ACCENT)
        self.play(sh.animate.apply_matrix([[1, 0.35], [0, 1]]), run_time=1.5)
        self.say("In a linear elastic material, stress is proportional to strain. That's Hooke's law. The "
                 "constants are Young's modulus, E, and the shear modulus, G. They're linked by Poisson's ratio, "
                 'nu: G equals E over two, one plus nu. The thesis mostly works with G.', Write(defs[2]), Write(defs[3]))
        self.why("For undrained clay the thesis-style analyses use Poisson's ratio ν ≈ 0.5. Why that value?",
                 ["Clay has tiny pores, so water flows out **very slowly**. Under quick loading (a storm), the water has "
                  "**no time to drain**: 'undrained'.",
                  "Water and grains are almost incompressible, so with no drainage the soil's **volume cannot change**.",
                  "For an elastic solid, zero volume change under any load means ν = 0.5. (Squeeze it one way, it bulges "
                  "out the others by exactly enough.)",
                  "So then E = 2G(1+ν) = **3G**, and soil behaviour is described by shear: stiffness G, strength sᵤ."])
        self.clear_stage()

        # ---------------- three models side by side
        self.header("Primer: three soil models")
        self.tag("background")
        def mk(x0, title, col):
            ax = Axes(x_range=[0, 10, 2], y_range=[0, 1.2, 0.5], x_length=3.8, y_length=3.0,
                      axis_config={"color": MUTED, "include_ticks": False}).move_to([x0, 0.3, 0])
            t = T(title, size=22, color=col, weight=BOLD).next_to(ax, UP, buff=0.25)
            xl = Tex_(r"\gamma", size=28, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.05)
            yl = Tex_(r"\tau", size=28, color=MUTED).next_to(ax.y_axis, UP, buff=0.05)
            return ax, VGroup(ax, t, xl, yl)
        a1, g1 = mk(-4.6, "linear elastic", ACCENT)
        a2, g2 = mk(0.0, "non-linear elastic", GREEN)
        a3, g3 = mk(4.6, "elastic, perfectly plastic", GOLD)
        c1 = a1.plot(lambda x: 0.11 * x, x_range=[0, 10], color=ACCENT, stroke_width=4)
        c2 = a2.plot(lambda x: x / (1 + x) * 1.05, x_range=[0, 10], color=GREEN, stroke_width=4)
        c3 = a3.plot_line_graph([0, 1.0, 10], [0, 1.0, 1.0], add_vertex_dots=False, line_color=GOLD, stroke_width=4)
        self.play(FadeIn(g1), FadeIn(g2), FadeIn(g3))
        self.say('Here are the three soil models, as shear stress against shear strain. First, linear elastic: a '
                 "straight line, forever and ever. Stiffness G never changes. That's the soil of oxCaisson-LE.", Create(c1))
        self.say('Second, non-linear elastic: the curve bends over, because soil stiffness drops as strain grows. '
                 "That's the soil of oxCaisson-NLE.", Create(c2))
        self.say('Third, linear elastic, perfectly plastic: straight until the stress hits the strength, then dead '
                 "flat. On the flat part the soil yields, flowing at constant stress. That's the soil of "
                 'oxCaisson-LEPP.', Create(c3))
        # unloading comparison
        self.say("Now the most important difference, and it's really easy to miss. Load each one, then unload it. "
                 'Watch where each one comes back to.')
        d1 = Dot(a1.c2p(0, 0), color=ACCENT)
        d2 = Dot(a2.c2p(0, 0), color=GREEN)
        d3 = Dot(a3.c2p(0, 0), color=GOLD)
        self.add(d1, d2, d3)
        self.play(MoveAlongPath(d1, Line(a1.c2p(0, 0), a1.c2p(6, 0.66))), MoveAlongPath(d2, a2.plot(lambda x: x / (1 + x) * 1.05, x_range=[0, 6])),
                  MoveAlongPath(d3, VMobject().set_points_as_corners([a3.c2p(0, 0), a3.c2p(1, 1), a3.c2p(6, 1)])), run_time=3)
        unl3 = DashedLine(a3.c2p(6, 1), a3.c2p(5, 0), color=RED)
        self.play(MoveAlongPath(d1, Line(a1.c2p(6, 0.66), a1.c2p(0, 0))), MoveAlongPath(d2, a2.plot(lambda x: x / (1 + x) * 1.05, x_range=[0, 6]).reverse_points()),
                  MoveAlongPath(d3, Line(a3.c2p(6, 1), a3.c2p(5, 0))), Create(unl3), run_time=3)
        perm = DoubleArrow(a3.c2p(0, -0.12), a3.c2p(5, -0.12), buff=0, color=RED, stroke_width=3, tip_length=0.12)
        pl = T("permanent strain", size=18, color=RED).next_to(perm, DOWN, buff=0.05)
        self.say('Both elastic models go right back to zero. Elastic means the energy is stored and given back, so '
                 'nothing is permanent. But the plastic model comes back along a line parallel to its elastic '
                 'slope, and stops short. A permanent strain is left behind!', GrowFromCenter(perm), FadeIn(pl))
        self.why("So why can oxCaisson-NLE never predict a permanent tilt, while oxCaisson-LEPP can?",
                 ["NLE is **elastic**, however curved. Every loading path is retraced exactly on unloading.",
                  "Remove the load and the displacement returns to **zero**. No memory, no permanent tilt, no yielding.",
                  "LEPP has a **yield surface**. Once a soil reaction reaches it, plastic displacement accumulates and "
                  "**stays** after unloading.",
                  "This is exactly the thesis's reason why NLE reaches SLS (the curved response) but not ULS (failure and "
                  "permanent displacement)."])
        self.clear_stage()

        # ---------------- stiffness degradation curve
        self.header("Primer: stiffness falls with strain")
        self.tag("background")
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 1.1, 0.25], x_length=7.6, y_length=4.2,
                  axis_config={"color": MUTED}, y_axis_config={"include_numbers": True, "font_size": 20}).move_to([-1.8, 0.0, 0])
        xt = VGroup(*[Tex_(rf"10^{{{k}}}", size=24, color=MUTED).next_to(ax.c2p(k + 6, 0), DOWN, buff=0.15) for k in range(-6, 0)])
        xl = T("shear strain γ (log scale)", size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.6)
        yl = Tex_(r"G/G_0", size=30, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        gr = 10 ** -3.6
        curve = ax.plot(lambda x: 1 / (1 + (10 ** (x - 6) / gr) ** 0.9), x_range=[0, 5], color=GREEN, stroke_width=4)
        self.play(Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yl))
        self.say('But why does soil stiffness fall with strain? Experiments on soil, background again, show this '
                 'classic S-shaped curve. At tiny strains, around ten to the minus five or less, the stiffness is '
                 'at its maximum, G nought. As strain grows, the stiffness falls steadily.', Create(curve), run_time=3)
        zones = VGroup(
            T("very small strain: G ≈ G0", size=18, color=ACCENT).move_to(ax.c2p(1.4, 1.08)),
            T("small strain: falling", size=18, color=GREEN).move_to(ax.c2p(3.6, 0.72)),
            T("large strain: soft", size=18, color=GOLD).move_to(ax.c2p(4.3, 0.28)))
        self.play(FadeIn(zones))
        eq = Tex_(r"\frac{G}{G_0} = \frac{1}{1 + (\gamma/\gamma_r)^{a}}", size=40).move_to([4.6, 1.6, 0])
        eql = para("one common fitting form (illustration): γr is a reference strain, a ≈ 1", width_chars=24, size=18,
                   color=MUTED).next_to(eq, DOWN, buff=0.2)
        self.say('A common fitting form, shown as an illustration, is G over G nought equals one over one plus '
                 'gamma over a reference strain, to some power. The physical reason? Grain contacts slip a little '
                 'more with every increase in strain, so the skeleton gets softer and softer.', Write(eq), FadeIn(eql))
        self.say('So the phrase small-strain non-linear elastic, the soil of oxCaisson-NLE, means exactly this: '
                 'soil that follows a curve like this, but stays elastic. Chapter 6 calibrates springs to it.')
        self.clear_stage()

        # ---------------- von Mises
        self.header("Primer: the von Mises yield criterion")
        self.tag("background")
        eqs = VGroup(
            Tex_(r"\text{yield when}\quad \sqrt{3J_2} = \sigma_y", size=44),
            Tex_(r"J_2 = \tfrac{1}{6}\big[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\big]", size=36),
            Tex_(r"\text{pure shear } \tau:\ \ \sqrt{3J_2} = \sqrt{3}\,\tau", size=36),
            Tex_(r"\sigma_y = \sqrt{3}\,s_u \ \Rightarrow\ \text{yield at } \tau = s_u", size=40, color=GOLD),
        ).arrange(DOWN, buff=0.35).shift(UP * 0.5)
        self.say('Last piece of the primer: the von Mises yield criterion, used for oxCaisson-LEPP in Chapter 9. A '
                 'material yields when a measure of its distortional stress, the square root of three J two, '
                 'reaches the yield stress.', Write(eqs[0]))
        self.say('J two only depends on the differences between the principal stresses. Squeeze equally from all '
                 'sides, and nothing happens. Only distortion, a change of shape, causes yield.', Write(eqs[1]))
        self.why("Why is a criterion that ignores all-round pressure a good model for undrained clay?",
                 ["In **undrained** loading, extra all-round pressure is carried by the **pore water**, not by the grains.",
                  "So adding pressure does not change the effective stress, and so does not change the **strength**.",
                  "Undrained clay therefore has one strength in shear, the **undrained shear strength sᵤ**, whatever the "
                  "all-round pressure.",
                  "A criterion that depends **only on distortion** (Tresca or von Mises) captures exactly that."])
        self.clear_stage()
        eqs2 = VGroup(
            Tex_(r"\text{pure shear } \tau:\ \ \sigma_1=\tau,\ \sigma_2=0,\ \sigma_3=-\tau", size=36),
            Tex_(r"J_2 = \tfrac16\big[\tau^2+\tau^2+4\tau^2\big] = \tau^2", size=36),
            Tex_(r"\sqrt{3J_2} = \sqrt{3}\,\tau", size=36),
            Tex_(r"\sigma_y = \sqrt{3}\,s_u \ \Rightarrow\ \text{yield in pure shear at } \tau = s_u", size=40, color=GOLD),
        ).arrange(DOWN, buff=0.35).shift(UP * 0.4)
        self.tag("derivation")
        self.say('So how does von Mises connect to clay strength? Take pure shear: principal stresses tau, zero '
                 'and minus tau. Then J two is one sixth of tau squared plus tau squared plus four tau squared. '
                 'Which is just tau squared.',
                 Write(eqs2[0]), Write(eqs2[1]))
        self.say('So root three J two is root three tau. Choose the yield stress as root three s u, and the soil '
                 "yields in pure shear exactly when tau reaches s u, the undrained shear strength. That's "
                 "precisely how the thesis's soil gets set up in Chapter 9.", Write(eqs2[2]), Write(eqs2[3]))
        self.clear_stage()
        self.board("Worked example: shear modulus of a clay", given=[r"E = 30\ \mathrm{MPa},\quad \nu = 0.49"],
                   find=r"G", steps=[
            (r"G = \frac{E}{2(1+\nu)}", "Start from the link between the three elastic constants."),
            (r"G = \frac{30}{2 \times 1.49} \approx 10.1\ \mathrm{MPa}",
             "Put the numbers in: 30 over 2.98, about 10.1 megapascals. For undrained clay, G is about E over 3."),
        ], kind="illustration")
        self.check("Which soil model leaves a permanent strain after you load it past yield and then unload it?",
                   options=["Linear elastic", "Non-linear elastic", "Elastic, perfectly plastic"], correct=2,
                   explanation=["Both elastic models spring back along the same path. Only the plastic model "
                                "remembers: it keeps a permanent strain."])
        self.matters("Real seabed clay does both: it's stiff at tiny strains, softens as strains grow, and yields in a "
                     'storm. Each oxCaisson model captures one more piece of that, so engineers can pick the simplest '
                     "model that's good enough for each check.")
        self.recap(["Hooke's law: G equals E over two, one plus nu.",
                    'LE is a straight line, NLE bends but springs back, LEPP yields and leaves permanent strain.',
                    'Von Mises with yield stress root three s u makes clay yield when tau reaches s u.'],
                   next_up="Now we're ready for the existing design methods. First up: a model that treats the whole "
                           'foundation as one black box.')
