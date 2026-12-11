"""Part I, Chapter 1 (scenes 00-05): introduction, offshore wind, foundations, the suction caisson,
effective stress and seepage, why caissons suit offshore wind."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from lecture import *  # noqa: E402,F401,F403
from drawings import *  # noqa: E402,F401,F403

PART = "Part I · Suryasentana (2018)"
CHAP = "Chapter 1 — The big picture"


class C1Base(Lecture):
    PART = PART
    CHAPTER = CHAP


# =====================================================================================
class S00_Intro(C1Base):
    def construct(self):
        # ---------------- title card
        self.hook('How do you design hundreds of seabed foundations, each one as carefully as the best computer '
                  'model allows, without waiting a hundred years?',
                  ["Here's a question that sounds impossible.",
                   'How do you design hundreds of seabed foundations, each one checked as carefully as the best '
                   'computer model allows, without waiting a hundred years for the answer?',
                   "By the end of this thesis, you'll know exactly how. And by the end of this lecture, you'll know "
                   "why it's such a big deal."])
        self.objectives([
            "Explain why offshore wind farms need foundation designs that are both quick and accurate.",
            "Describe a suction caisson, and how suction pushes it into the seabed.",
            "Name the three limit states, FLS, SLS and ULS, and say what each one needs from a model.",
            "Explain what oxCaisson is, and why it comes as a family of three models.",
            "Read the thesis notation for loads, displacements and work.",
        ], intro="Welcome to the first lecture of the course! Here's our plan for today. By the end of "
                 "Chapter 1, you should be able to do five things.",
            title="Learning objectives for Chapter 1",
            sub="By the end of this chapter you should be able to:")
        t1 = T("Two Offshore Foundation Theses, Fully Explained", size=26, color=MUTED)
        t2 = T("Part I  ·  Suryasentana (2018)", size=34, color=ACCENT, weight=BOLD)
        t3 = T("Time-critical design methods for suction caisson foundations", size=34, weight=BOLD)
        t4 = T("Chapter 1 — The big picture: why fast caisson design matters", size=40, color=GOLD,
               weight=BOLD)
        for t in (t3, t4):
            if t.width > 13:
                t.scale_to_fit_width(13)
        g = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.4)
        self.play(FadeIn(t1), run_time=0.8)
        self.play(Write(t2), run_time=1.2)
        self.play(FadeIn(t3, shift=UP * 0.2), run_time=1.0)
        self.play(Write(t4), run_time=1.6)
        self.wait(2)
        auth = T("Stephen K. Suryasentana · DPhil thesis, University of Oxford, 2018", size=22, color=MUTED)
        auth2 = T("Advisors: Prof. Byron W. Byrne, Prof. Harvey J. Burd, Avi Shonberg  ·  funded by Ørsted",
                  size=20, color=MUTED)
        VGroup(auth, auth2).arrange(DOWN, buff=0.15).next_to(g, DOWN, buff=0.6)
        self.play(FadeIn(auth), FadeIn(auth2))
        self.say("Welcome! This is lecture one of Part One, and it's a good one. We're diving into Stephen "
                 "Suryasentana's 2018 Oxford doctoral thesis: time-critical design methods for suction caisson "
                 'foundations. It was supervised by Byron Byrne, Harvey Burd and Avi Shonberg, and funded by a '
                 'scholarship from Ørsted, back when it was still called DONG Energy.')
        self.clear_stage()
        self.header("How this lecture works")

        # ---------------- how the lecture works
        title = self.stage_title("How this lecture works")
        self.play(FadeIn(title))
        why_badge = VGroup(RoundedRectangle(width=1.5, height=0.6, corner_radius=0.12, fill_color=GOLD,
                                            fill_opacity=1, stroke_width=0),
                           T("WHY?", size=26, color=BG, weight=BOLD))
        rows = VGroup(
            VGroup(why_badge, para("**Why / How cards.** Whenever something happens, I stop and ask: but why? "
                                   "but how? You get a few seconds to think, then the reasoning, step by step.",
                                   width_chars=60, size=24)).arrange(RIGHT, buff=0.4),
        )
        tags = VGroup()
        for k in ("thesis", "background", "worked", "illustration"):
            label, col = TAGS[k]
            t = T(label, size=16, color=col, weight=BOLD)
            tags.add(VGroup(SurroundingRectangle(t, buff=0.1, corner_radius=0.08, color=col,
                                                 stroke_width=1.5), t))
        tags.arrange_in_grid(2, 2, buff=(0.3, 0.2), cell_alignment=LEFT)
        rows.add(VGroup(tags, para("**Labels** tell you who is speaking: the thesis itself, standard textbook "
                                   "background added to help you, or numbers worked here.", width_chars=40,
                                   size=24)).arrange(RIGHT, buff=0.4))
        bx = VGroup(*[self.box(k, " ", width_chars=10, size=10) for k in ("idea", "reason", "example", "caution")])
        for b in bx:
            b.scale(0.8)
        bx.arrange(RIGHT, buff=0.15)
        rows.add(VGroup(bx, para("**Four kinds of box**, as in the guide: plain words, why it works, "
                                 "worked example, watch out.", width_chars=36, size=24)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(title, DOWN, buff=0.45)
        if rows.width > 13:
            rows.scale_to_fit_width(13)
        self.say("Quick note on how this works. I'll talk you through everything, and the same words appear as "
                 "captions at the bottom. Pause whenever you like. Honestly, at the derivations, I'd pause. A lot.", FadeIn(rows[0], shift=RIGHT * 0.2))
        self.say("And here's the deal. We never just accept a result. Whenever something happens, a card pops up "
                 'asking: but why? Or: but how? You get a few seconds to think. Then the reasoning appears, one '
                 "step at a time. Try to beat it! That's where the real learning happens.")
        self.say("Watch the little labels. They tell you who's talking. Blue means it comes straight from the "
                 "thesis. Purple is textbook background I've added so you can follow along, like soil mechanics or "
                 'finite elements.', FadeIn(rows[1], shift=RIGHT * 0.2))
        self.say("Gold is a number we work out ourselves from the thesis's own data. And orange is an illustration "
                 'with made-up numbers, just to show how a formula behaves.')
        self.say('And the four coloured boxes match the four boxes in your study guide: in plain words, why it '
                 'works, worked example, and watch out.', FadeIn(rows[2], shift=RIGHT * 0.2))
        self.clear_stage()

        # ---------------- the thesis in brief
        self.header("The thesis in brief")
        self.tag("thesis")
        scene = sea_and_seabed(sea_top=2.2, seabed=-0.6, bottom=-2.6)
        jk = jacket(base_y=-0.6, top_y=2.6, half_base=1.6, half_top=0.6, caisson_D=0.9, caisson_L=0.7)
        jk.shift(LEFT * 3.5)
        self.play(FadeIn(scene), Create(jk), run_time=2)
        self.say('Right. The whole thesis, in one paragraph. A suction caisson is a steel bucket, turned upside '
                 'down. A short, wide cylinder called the skirt, closed at the top by a lid. You sink it into the '
                 "seabed by pumping water out from under the lid. And when you're done? Pump water back in, and "
                 'out it comes.')
        self.say('Put a few caissons under a steel jacket frame, and you can hold up an offshore wind turbine. '
                 'Now, a wind farm needs hundreds of these. Picking the best size for each one, and the best '
                 'layout for the farm, means checking a huge number of candidate designs.')
        # fast vs slow
        fe = Square(side_length=1.6, color=RED).move_to(RIGHT * 2.0 + UP * 0.8)
        mesh = VGroup(*[Line(fe.get_left() + RIGHT * 0.2 * i + UP * 0.8, fe.get_left() + RIGHT * 0.2 * i + DOWN * 0.8,
                             stroke_width=1, color=RED) for i in range(1, 8)],
                      *[Line(fe.get_bottom() + UP * 0.2 * i + LEFT * 0.8, fe.get_bottom() + UP * 0.2 * i + RIGHT * 0.8,
                             stroke_width=1, color=RED) for i in range(1, 8)])
        fe_l = T("3DFE: accurate, but hours per run", size=22, color=RED).next_to(fe, DOWN)
        self.play(Create(fe), Create(mesh), FadeIn(fe_l))
        self.say('The most accurate tool for one check is three-dimensional finite element analysis. 3DFE, for '
                 "short. The trouble? It's far too slow to run thousands of times. And the fast traditional "
                 "methods are only accurate for the idealised soils and loads they were built for. So you're "
                 'stuck: fast, or right. Pick one.')
        # oxCaisson preview: slices on springs
        cx = 5.4
        slices = VGroup(*[Rectangle(width=0.9, height=0.28, fill_color=STEEL, fill_opacity=0.9,
                                    stroke_color=BG, stroke_width=2).move_to([cx, 1.4 - i * 0.3, 0])
                          for i in range(6)])
        sp_l = VGroup(*[spring([cx - 0.45, 1.4 - i * 0.3, 0], [cx - 1.15, 1.4 - i * 0.3, 0], coils=4,
                               width=0.07, stroke_width=2) for i in range(6)])
        sp_r = VGroup(*[spring([cx + 0.45, 1.4 - i * 0.3, 0], [cx + 1.15, 1.4 - i * 0.3, 0], coils=4,
                               width=0.07, stroke_width=2) for i in range(6)])
        base_sp = spring([cx, 1.4 - 5 * 0.3 - 0.14, 0], [cx, 1.4 - 5 * 0.3 - 0.9, 0], coils=4, width=0.08,
                         stroke_width=2, color=GREEN)
        ox_l = T("oxCaisson: springs, seconds", size=20, color=GREEN).move_to([cx - 0.5, -1.6, 0])
        self.say('This thesis says: why not both? Enter oxCaisson, a family of fast spring models of a suction '
                 'caisson, also called Winkler models. The caisson becomes a vertical stack of thin rigid slices. '
                 'Each slice is held by soil springs, and one more set of springs sits at the base.',
                 LaggedStart(*[FadeIn(s) for s in slices], lag_ratio=0.15),
                 LaggedStart(*[Create(s) for s in [*sp_l, *sp_r, base_sp]], lag_ratio=0.05),
                 FadeIn(ox_l), run_time=3.5)
        arrow = CurvedArrow(fe.get_top() + UP * 0.1, slices.get_top() + UP * 0.1 + LEFT * 0.2, angle=-PI / 3,
                            color=GOLD)
        cal = T("calibrate", size=22, color=GOLD).next_to(arrow, UP, buff=0.05)
        self.say('The equations of the whole model come from the principle of virtual work, in Chapter 2. Then the '
                 'springs are tuned, step by step, until the fast model reproduces slow 3DFE analyses of the same '
                 'problem.', Create(arrow), FadeIn(cal))
        self.say('The result? It runs in seconds, and gives nearly the same answers as 3DFE. So hundreds of '
                 'offshore wind foundations can be designed and optimised, fast. That one sentence is the whole '
                 'motivation of the thesis.')
        self.why("If a set of springs can reproduce 3DFE, why bother running 3DFE at all?",
                 ["Springs are only a **shape** of model: their stiffness values are unknown until something "
                  "tells you what they should be.",
                  "3DFE plays the role of the **teacher**: a few hundred slow analyses are run once, and the "
                  "spring formulas are fitted so they reproduce them.",
                  "After that one-off cost, the cheap model is used **millions of times** in design and "
                  "optimisation, where 3DFE would be hopeless.",
                  "So 3DFE is not replaced, it is **distilled**. The thesis calls the result a surrogate of 3DFE."],
                 narration=[
                     "First: springs are only the shape of a model. Their stiffness values are unknown until "
                     "something tells you what they should be.",
                     "Second: 3DFE plays the role of the teacher. A few hundred slow analyses are run once, "
                     "and the spring formulas are fitted so that they reproduce those analyses.",
                     "Third: after that one-off cost, the cheap model can be used millions of times, in design "
                     "and in optimisation, where 3DFE would be hopeless.",
                     "So 3DFE is not replaced, it is distilled into springs. The thesis calls the result a "
                     "surrogate model of 3DFE. We will come back to this word later in the lecture."])
        self.clear_stage()

        # ---------------- the family and the limit states (at a glance)
        self.header("oxCaisson at a glance")
        self.tag("thesis")
        names = ["oxCaisson-LE", "+ stiffness varying with depth", "+ flexible skirt",
                 "oxCaisson-NLE", "oxCaisson-LEPP"]
        sub = ["linear elastic soil (Ch 3)", "energy method (Ch 4)", "beam elements (Ch 5)",
               "small-strain non-linear elastic (Ch 6)", "elastic, perfectly plastic, yield surfaces (Ch 7-9)"]
        cols = [ACCENT, ACCENT, ACCENT, GREEN, GOLD]
        steps = VGroup()
        for i, (n, s, c) in enumerate(zip(names, sub, cols)):
            r = RoundedRectangle(width=4.6, height=0.85, corner_radius=0.1, color=c, fill_color=c,
                                 fill_opacity=0.12)
            tx = VGroup(T(n, size=22, color=c, weight=BOLD), T(s, size=16, color=MUTED)).arrange(DOWN, buff=0.06)
            if tx.width > 4.4:
                tx.scale_to_fit_width(4.4)
            tx.move_to(r)
            st = VGroup(r, tx).move_to([-4.3 + i * 0.55, -1.9 + i * 1.0, 0])
            steps.add(st)
        self.say('Each new model adds one layer of realism. First, oxCaisson-LE, for linear elastic soil. Then '
                 'soil that gets stiffer with depth. Then a skirt that can flex.',
                 LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in steps[:3]], lag_ratio=0.4), run_time=3)
        self.say('Then oxCaisson-NLE, for small-strain non-linear elastic soil. And finally, the big one: '
                 'oxCaisson-LEPP, for linear elastic, perfectly plastic soil, whose springs have yield surfaces.',
                 LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in steps[3:]], lag_ratio=0.5), run_time=2)
        # limit-state curve on the right
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 1.1, 0.5], x_length=4.6, y_length=3.2,
                  axis_config={"color": MUTED, "include_ticks": False}).move_to([4.2, 0.2, 0])
        xl = T("displacement", size=18, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.1)
        yl = T("load", size=18, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        curve = ax.plot(lambda u: u / (1 + u), x_range=[0, 10], color=INK)
        curve2 = ax.plot(lambda u: 1.0 * u / (1 + u) if True else 0, x_range=[0, 10], color=INK)
        z1 = ax.plot(lambda u: u / (1 + u), x_range=[0, 0.35], color=ACCENT, stroke_width=7)
        z2 = ax.plot(lambda u: u / (1 + u), x_range=[0.35, 3.5], color=GREEN, stroke_width=7)
        z3 = ax.plot(lambda u: u / (1 + u), x_range=[3.5, 10], color=GOLD, stroke_width=7)
        l1 = T("FLS", size=20, color=ACCENT, weight=BOLD).next_to(ax.c2p(0.2, 0.2), LEFT, buff=0.15)
        l2 = T("SLS", size=20, color=GREEN, weight=BOLD).next_to(ax.c2p(1.5, 0.6), UP + LEFT, buff=0.1)
        l3 = T("ULS", size=20, color=GOLD, weight=BOLD).next_to(ax.c2p(7.5, 0.88), UP, buff=0.15)
        self.say("But why grow the family in this order? Here's the clue. Every foundation must pass three checks, "
                 'called limit states. And each one lives on a different part of the load versus displacement '
                 'curve.', Create(ax), FadeIn(xl), FadeIn(yl), Create(curve), run_time=2.5)
        self.say('The fatigue limit state, FLS, lives on the first straight bit: millions of small loads, where '
                 'the soil is almost elastic, and stiffness is what matters.', Create(z1), FadeIn(l1))
        self.say('The serviceability limit state, SLS, lives where the curve bends: bigger working loads, where '
                 'displacement and tilt have to stay within limits.', Create(z2), FadeIn(l2))
        self.say("And the ultimate limit state, ULS, is out where the curve goes flat at the capacity. That's "
                 'failure, in the worst storm.', Create(z3), FadeIn(l3))
        lnk = VGroup(
            Arrow(steps[0].get_right(), l1.get_left(), buff=0.1, color=ACCENT, stroke_width=3),
            Arrow(steps[3].get_right(), l2.get_left(), buff=0.1, color=GREEN, stroke_width=3),
            Arrow(steps[4].get_right(), l3.get_left(), buff=0.1, color=GOLD, stroke_width=3))
        self.say('So a linear elastic model can only handle FLS. A non-linear elastic one reaches SLS. And only an '
                 "elasto-plastic model, with yield surfaces, can handle ULS. That's why only the last member of "
                 'the family, oxCaisson-LEPP, can check all three. See how it all fits?', LaggedStart(*[GrowArrow(a) for a in lnk],
                                                                               lag_ratio=0.5), run_time=3)
        self.why("Why can a linear elastic model never check the ultimate limit state?",
                 ["A linear model says load = stiffness × displacement, **for every load**.",
                  "Double the load and the displacement simply doubles. The straight line never bends "
                  "and never flattens.",
                  "But failure is exactly the point where the curve **flattens**: displacement grows with no "
                  "extra load. A straight line contains no such point.",
                  "So a linear model has **no idea of capacity**. To know capacity you need a yield surface, "
                  "which only the elasto-plastic LEPP model has."])
        self.clear_stage()

        # ---------------- reading map: how chapters depend on each other
        self.header("Reading map for Part I")
        self.tag("thesis")
        def node(txt, col, w=2.6):
            r = RoundedRectangle(width=w, height=0.8, corner_radius=0.12, color=col, fill_color=col,
                                 fill_opacity=0.12)
            t = T(txt, size=18, color=INK)
            if t.width > w - 0.2:
                t.scale_to_fit_width(w - 0.2)
            return VGroup(r, t.move_to(r))
        n1 = node("Ch 1  why fast + accurate", MUTED).move_to([-5.2, 2.3, 0])
        n2 = node("Ch 2  Winkler framework", ACCENT).move_to([-5.2, 0.9, 0])
        n3 = node("Ch 3  oxCaisson-LE", ACCENT).move_to([-2.2, 1.8, 0])
        n4 = node("Ch 4  stiffness ~ depth", ACCENT).move_to([0.6, 1.8, 0])
        n5 = node("Ch 5  flexible skirt", ACCENT).move_to([3.4, 1.8, 0])
        n6 = node("Ch 6  oxCaisson-NLE", GREEN).move_to([5.6, 0.6, 0])
        n7 = node("Ch 7  failure envelopes", GOLD).move_to([-2.2, -0.2, 0])
        n8 = node("Ch 8  convex fits", GOLD).move_to([0.6, -0.2, 0])
        n9 = node("Ch 9  oxCaisson-LEPP", GOLD).move_to([3.4, -0.2, 0])
        n10 = node("Ch 10  optimisation case study", RED, w=3.6).move_to([4.6, -1.7, 0])
        n11 = node("Ch 11  contributions", MUTED).move_to([0.6, -1.7, 0])
        nA = node("Appendix  derivations", PURPLE).move_to([-3.2, -1.7, 0])
        def ar(a, b, col=MUTED):
            return Arrow(a.get_critical_point(b.get_center() - a.get_center()),
                         b.get_critical_point(a.get_center() - b.get_center()), buff=0.08, color=col,
                         stroke_width=3, max_tip_length_to_length_ratio=0.15)
        self.play(FadeIn(n1), FadeIn(n2), ar(n1, n2).animate.set_opacity(1), run_time=0.8)
        a12 = ar(n1, n2)
        self.add(a12)
        self.say("Here's your map for the whole thesis. Chapter 2 is the foundation of everything. Every later "
                 'model is just a choice of springs inside its framework. So if you study one chapter really hard, '
                 'make it Chapter 2.')
        el = VGroup(ar(n2, n3, ACCENT), n3, ar(n3, n4, ACCENT), n4, ar(n4, n5, ACCENT), n5, ar(n5, n6, GREEN), n6)
        self.say('From Chapter 3, the road splits in two. The elastic road goes from Chapter 3, uniform soil, to '
                 'Chapter 4, stiffness changing with depth, then Chapter 5, the flexible skirt, and on to Chapter '
                 '6, the non-linear elastic springs.',
                 LaggedStart(*[FadeIn(m) for m in el], lag_ratio=0.25), run_time=3.5)
        pl = VGroup(ar(n2, n7, GOLD), n7, ar(n7, n8, GOLD), n8, ar(n8, n9, GOLD), n9)
        self.say('The plastic road goes from Chapter 7, computing failure envelopes, to Chapter 8, fitting convex '
                 'formulas to them, and Chapter 9, the yield surfaces of oxCaisson-LEPP.',
                 LaggedStart(*[FadeIn(m) for m in pl], lag_ratio=0.25), run_time=3)
        jn = VGroup(ar(n6, n10, GREEN), ar(n9, n10, GOLD), n10, n11, nA)
        self.say('Then Chapter 10 brings both roads together in a real design optimisation: oxCaisson-NLE does the '
                 'serviceability check, and oxCaisson-LEPP the ultimate check. Chapter 11 wraps up, and the '
                 'Appendix backs up Chapters 4, 6, 9 and 10 with derivations.',
                 LaggedStart(*[FadeIn(m) for m in jn], lag_ratio=0.25), run_time=3)
        self.clear_stage()

        # ---------------- what this chapter is about
        self.header("What this chapter is about")
        title = self.stage_title("Chapter 1: the main ideas you will meet")
        b = bullets([
            "A suction caisson is a steel **upside-down bucket**, sunk by pumping water out from under its lid "
            "and removed by pumping it back in.",
            "Every design must pass **three limit states**: fatigue (FLS), serviceability (SLS) and ultimate (ULS).",
            "Each existing approach has a weakness: **macro-element** models are overfitted, no **Winkler** model "
            "existed for suction caissons, and **3DFE** is slow.",
            "**oxCaisson** is a Winkler-type model calibrated against 3DFE, a fast surrogate for 3DFE.",
            "The family grows step by step (LE, depth-varying stiffness, flexible skirt, NLE, LEPP); only "
            "**LEPP** checks all three limit states (thesis Table 1.1).",
            "Stated limitations: caisson **wished in place**, rigid lid, monotonic loading, clay-like soil only.",
        ], width_chars=82, size=23)
        b.next_to(title, DOWN, buff=0.4)
        if b.height > 5.2:
            b.scale_to_fit_height(5.2).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title))
        self.say('Chapter 1 has no numbered equations. Phew! It explains the gap between slow, accurate methods '
                 'and fast, rough ones, introduces oxCaisson, and sets up the vocabulary for everything that '
                 'follows.')
        for i, item in enumerate(b):
            txt = ["First, what a suction caisson is and how it is installed.",
                   "Second, the three limit states that every foundation must pass.",
                   "Third, the three existing families of design method, and the weakness of each.",
                   "Fourth, the answer of the thesis: oxCaisson, calibrated against 3DFE.",
                   "Fifth, how the family is organised over Chapters 3 to 9.",
                   "And sixth, the limitations the author states honestly, plus the notation used everywhere "
                   "after this."][i]
            self.say(txt, FadeIn(item, shift=RIGHT * 0.2), run_time=0.8)
        self.say("Along the way I'll give you the background you need: a bit of wind-energy physics, effective "
                 'stress and seepage, the idea of a yield surface, finite element basics, and the beam on springs. '
                 "Ready? Let's go!")
        self.clear_stage()
        self.recap(['A suction caisson is an upside-down steel bucket, sucked into the seabed.',
                    'oxCaisson is a family of fast spring models, tuned to match slow 3DFE.',
                    'FLS, SLS and ULS sit on different parts of the load curve, so the family grows LE, then NLE, '
                    'then LEPP.'],
                   next_up="Why put wind turbines at sea at all? And why do bigger turbines make the foundation's job so "
                           'much harder?')


# =====================================================================================
class S01_OffshoreWind(C1Base):
    SECTION = "1.1 Why offshore wind"

    def construct(self):
        self.hook("If you double a turbine's blade length, what happens to the power? And what happens to the "
                  'foundation?',
                  ['Quick question before we start.',
                   "If you double the length of a turbine's blades, what happens to the power it makes? And what "
                   'happens to the foundation holding it up?',
                   "One of those answers is great news. The other one is a headache. Let's find out which is which."])
        self.section("Section 1", "Why offshore wind?", "onshore vs offshore, the cost story, and why turbines grow")
        self.objectives([
            "Explain why turbines are moving offshore, and why they keep getting bigger.",
            "Show that a turbine's power grows with the square of its rotor diameter.",
            "Estimate how the overturning moment on the foundation grows with the rotor diameter.",
        ])
        self.definition("Overturning moment",
                        "The turning effect of the horizontal wind and wave loads about the seabed. It equals the "
                        "horizontal force times the height at which it acts.",
                        formula=r"M = T\,h",
                        spoken="Let's define a term we'll use all the time. The overturning moment is the turning "
                               "effect of the horizontal loads about the seabed. It's the horizontal force, times "
                               "the height at which it acts.")
        self.tag("thesis")
        # onshore vs offshore
        land = Rectangle(width=6, height=1.2, fill_color="#33691E", fill_opacity=0.8, stroke_width=0).move_to([-3.6, -1.6, 0])
        sea = Rectangle(width=6, height=1.2, fill_color=SEA, fill_opacity=0.6, stroke_width=0).move_to([3.6, -1.6, 0])
        tw1, r1 = turbine(hub=(-3.6, 1.2), tower_base=(-3.6, -1.0), rotor_r=1.0)
        tw2, r2 = turbine(hub=(3.6, 1.4), tower_base=(3.6, -1.0), rotor_r=1.25)
        on = T("Onshore", size=30, weight=BOLD).next_to(land, DOWN, buff=0.15)
        off = T("Offshore", size=30, weight=BOLD, color=ACCENT).next_to(sea, DOWN, buff=0.15)
        self.play(FadeIn(land), FadeIn(sea), FadeIn(tw1), FadeIn(tw2), FadeIn(r1), FadeIn(r2), FadeIn(on), FadeIn(off))
        self.play(Rotate(r1, -TAU / 3, about_point=r1[-1].get_center()),
                  Rotate(r2, -TAU / 3, about_point=r2[-1].get_center()), run_time=2)
        self.say('Wind power turns the energy of moving air into electricity, using wind turbines. We group '
                 'turbines into wind farms. And a farm can sit on land, onshore, or out at sea, offshore.')
        p1 = bullets(["cheaper to build", "cheaper to maintain"], size=22, bullet_color=GREEN).move_to(land).shift(RIGHT * 1.2)
        p2 = bullets(["less visual impact", "steadier, stronger wind"], size=22, bullet_color=GREEN).move_to(sea).shift(RIGHT * 1.0)
        self.say('Onshore farms are cheaper to build and to look after. So why bother going offshore? Two reasons. '
                 'Less visual impact. And the wind at sea is steadier and stronger, because there are no hills, '
                 'trees or buildings in the way to slow it down.', FadeIn(p1), FadeIn(p2))
        self.why("Why does 'stronger wind' matter so much? A little more wind cannot be worth that much... can it?",
                 ["The power carried by wind through an area A is the kinetic energy flowing through it per second.",
                  "Mass flowing per second = ρ·A·v.  Kinetic energy per unit mass = v²/2.",
                  "Multiply: power = ½·ρ·A·v³. Power grows with the **cube** of wind speed.",
                  "So 10% more wind gives 1.1³ = 1.33, that is **33% more power**. Small differences in wind "
                  "speed make big differences in energy."],
                 narration=[
                     "Start from what power is: energy per second. The wind carries kinetic energy, and we want "
                     "how much of it flows through the rotor area A each second.",
                     "The mass of air flowing through per second is density, rho, times area times speed. And "
                     "each kilogram carries kinetic energy of v squared over two.",
                     "Multiply them: the power in the wind is one half rho A v cubed. Power grows with the cube "
                     "of the wind speed. One v from the mass flow, v squared from the kinetic energy.",
                     "So ten percent more wind gives one point one cubed, which is one point three three: thirty "
                     "three percent more power. That is why steady, strong offshore wind is so valuable."])
        self.clear_stage()
        self.tag("background")
        eq = Tex_(r"P", r"=", r"\tfrac{1}{2}", r"\rho", r"A", r"v^{3}", r"C_p", size=64).shift(UP * 1.6)
        self.play(Write(eq))
        lbls = VGroup(
            para("air density ρ ≈ 1.225 kg/m³", width_chars=16, size=20, color=MUTED).move_to([-4.8, -0.3, 0]),
            para("swept area A = πD²/4", width_chars=14, size=20, color=GOLD).move_to([-1.6, -0.3, 0]),
            para("wind speed v (cubed!)", width_chars=14, size=20, color=ACCENT).move_to([1.6, -0.3, 0]),
            para("power coefficient Cp ≤ 16/27 ≈ 0.59 (Betz limit)", width_chars=18, size=20, color=PURPLE).move_to([4.8, -0.3, 0]))
        ars = VGroup(*[Arrow(l.get_top(), eq[k].get_bottom(), buff=0.1, stroke_width=2, color=MUTED)
                       for l, k in zip(lbls, (3, 4, 5, 6))])
        self.say("Here's the standard wind-power formula. This is background, not thesis. The rotor can only grab "
                 "a fraction, C p, of the power in the wind. Even a perfect rotor can't beat sixteen "
                 "twenty-sevenths, about fifty-nine percent. That's the Betz limit. Why a limit? Because the air "
                 'has to keep moving to get out of the way of the rotor!', LaggedStart(*[FadeIn(l) for l in lbls], lag_ratio=0.3),
                 LaggedStart(*[GrowArrow(a) for a in ars], lag_ratio=0.3), run_time=3)
        # rotor doubling
        self.play(FadeOut(lbls), FadeOut(ars))
        c1 = Circle(radius=0.6, color=GOLD, fill_opacity=0.25).move_to([-3, -1.0, 0])
        c2 = Circle(radius=1.2, color=GOLD, fill_opacity=0.25).move_to([2, -1.0, 0])
        d1 = DoubleArrow(c1.get_left(), c1.get_right(), buff=0, color=INK, stroke_width=2, tip_length=0.12)
        d2 = DoubleArrow(c2.get_left(), c2.get_right(), buff=0, color=INK, stroke_width=2, tip_length=0.15)
        t1 = T("D", size=24).next_to(d1, UP, buff=0.05)
        t2 = T("2D", size=24).next_to(d2, UP, buff=0.05)
        self.say('Now the swept area. A equals pi D squared over four. So the area, and the power with it, grows '
                 'with the square of the rotor diameter.', GrowFromCenter(c1), GrowFromCenter(c2),
                 FadeIn(d1), FadeIn(d2), FadeIn(t1), FadeIn(t2))
        copies = VGroup(*[c1.copy() for _ in range(4)])
        targets = [c2.get_center() + v * 0.6 for v in (UL * 0.72, UR * 0.72, DL * 0.72, DR * 0.72)]
        self.say('Double the diameter, and look: four small discs fit inside the big one. Four times the power, '
                 'from one tower, one foundation and one installation. Not a bad deal!',
                 *[c.animate.move_to(p) for c, p in zip(copies, targets)], run_time=2)
        x4 = T("× 4 power", size=36, color=GOLD, weight=BOLD).next_to(c2, RIGHT, buff=0.4)
        self.play(Write(x4))
        self.wait(1)
        self.clear_stage()

        # ---------------- the cost story
        self.header("1.1 The cost of offshore wind")
        self.tag("thesis")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 170, 50], x_length=7, y_length=4.2,
                  axis_config={"color": MUTED}, y_axis_config={"include_numbers": True, "font_size": 20}
                  ).move_to([-2.6, 0.2, 0])
        ylab = T("£ per MWh", size=20, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        bars = VGroup()
        data = [(1, 150, "2012\nstart", MUTED), (2, 100, "2020\ntarget", ACCENT), (3, 97, "2016\nactual", GREEN)]
        for x, y, lab, col in data:
            r = Rectangle(width=1.1, height=ax.c2p(0, y)[1] - ax.c2p(0, 0)[1], fill_color=col,
                          fill_opacity=0.75, stroke_width=0)
            r.move_to(ax.c2p(x, 0), aligned_edge=DOWN)
            l = T(lab, size=18, color=INK).next_to(r, DOWN, buff=0.1)
            v = T(f"£{y}", size=22, color=col, weight=BOLD).next_to(r, UP, buff=0.08)
            bars.add(VGroup(r, l, v))
        self.play(Create(ax), FadeIn(ylab))
        self.say('And offshore wind got cheap, fast. In 2012 the UK government set a target: cut the cost of '
                 'offshore wind power by a third, to one hundred pounds per megawatt hour, by 2020.',
                 FadeIn(bars[1], shift=UP * 0.3))
        self.say('And by 2016? Four years early, the average cost had already dropped to ninety-seven pounds per '
                 'megawatt hour, according to ORE Catapult in 2017. Target smashed!', FadeIn(bars[2], shift=UP * 0.3))
        ex = VGroup(
            T("Worked example", size=24, color=GOLD, weight=BOLD),
            Tex_(r"\tfrac{2}{3}\times 150 = 100", size=36),
            T("so the 2012 start was ≈ £150/MWh", size=20, color=MUTED),
            Tex_(r"\frac{97}{150} = 0.65", size=36),
            T("cost fell by ≈ 35%, more than one third,", size=20, color=MUTED),
            T("four years ahead of schedule", size=20, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([4.2, 0.4, 0])
        exr = SurroundingRectangle(ex, color=GOLD, buff=0.25, corner_radius=0.12, fill_color=GOLD, fill_opacity=0.06)
        self.tag("worked")
        self.say("Let's check what that really means. Down by a third to one hundred means it started at about one "
                 'hundred and fifty, because two thirds of one fifty is one hundred.',
                 FadeIn(bars[0], shift=UP * 0.3), Create(exr), FadeIn(ex[0]), Write(ex[1]), FadeIn(ex[2]))
        self.say('And ninety-seven over one fifty is zero point six five. So the cost fell by about thirty five '
                 'percent. A bit more than the one-third target, and four years ahead of schedule.',
                 Write(ex[3]), FadeIn(ex[4]), FadeIn(ex[5]))
        self.tag("thesis")
        self.say('How did they do it? Mostly economies of scale: bigger turbines and bigger projects. Fewer, '
                 'bigger turbines give the same power. So there are fewer foundations to install and fewer '
                 'machines to look after, for the same energy.')
        self.clear_stage()

        # ---------------- bigger rotor -> much bigger moment
        self.header("1.1 Why foundations must grow")
        self.tag("background")
        sb = sea_and_seabed(sea_top=-0.4, seabed=-1.6, bottom=-2.6)
        tw, rot = turbine(hub=(-2.5, 2.2), tower_base=(-2.5, -1.6), rotor_r=1.1)
        self.play(FadeIn(sb), FadeIn(tw), FadeIn(rot))
        thrust = Arrow([-4.6, 2.2, 0], [-2.7, 2.2, 0], buff=0, color=RED, stroke_width=8)
        tl = T("thrust T", size=24, color=RED).next_to(thrust, UP, buff=0.1)
        h = DoubleArrow([-1.0, -1.6, 0], [-1.0, 2.2, 0], buff=0, color=MUTED, stroke_width=2, tip_length=0.15)
        hl = T("lever arm h", size=22, color=MUTED).next_to(h, RIGHT, buff=0.1)
        mom = curly_arrow([-2.5, -1.6, 0], radius=0.45, color=GOLD)
        ml = Tex_(r"M = T\,h", size=40, color=GOLD).next_to(mom, RIGHT, buff=0.3).shift(DOWN * 0.1)
        self.say("But, there's a catch. A bigger rotor on a taller tower also pushes harder, and with a longer "
                 'lever arm. The wind pushes on the rotor with a force called the thrust, T.', GrowArrow(thrust), FadeIn(tl))
        self.say('Down at the seabed, that thrust, acting at height h above it, makes an overturning moment: M '
                 'equals T times h. And the foundation has to resist it.', GrowFromCenter(h), FadeIn(hl),
                 Create(mom), Write(ml))
        eqs = VGroup(
            Tex_(r"T = \tfrac12\,\rho\,A\,v^2\,C_T \;\propto\; D^2", size=34),
            Tex_(r"h \;\text{grows with}\; D", size=34),
            Tex_(r"M = T\,h \;\propto\; D^3\ \ (\text{roughly})", size=34, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.3, 1.6, 0])
        self.say('Thrust is proportional to the swept area, so to D squared. And with longer blades the hub has to '
                 'sit higher to clear the waves, so h grows with D too. Put them together, and the moment grows '
                 'roughly with D cubed. Power grows with D squared, but the moment grows faster. Uh oh.',
                 LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.6), run_time=4)
        self.tag("illustration")
        ill = VGroup(
            T("Illustration (rough, made-up but realistic numbers)", size=20, color=ORANGE, weight=BOLD),
            Tex_(r"D=220\,\mathrm{m},\ v=11\,\mathrm{m/s},\ C_T\approx0.8", size=28),
            Tex_(r"A=\pi(220)^2/4\approx 38\,000\,\mathrm{m^2}", size=28),
            Tex_(r"T\approx\tfrac12(1.225)(38\,000)(11^2)(0.8)\approx 2.3\,\mathrm{MN}", size=28),
            Tex_(r"h\approx150\,\mathrm{m}\ \Rightarrow\ M\approx 340\,\mathrm{MN\,m}", size=28, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.3, 1.5, 0])
        self.play(FadeOut(eqs))
        self.say("Let's feel the size of it. Take a modern fifteen megawatt class rotor, about two hundred and "
                 'twenty metres across, in wind at about eleven metres per second, with a thrust coefficient of '
                 "about zero point eight. The swept area is about thirty-eight thousand square metres. That's "
                 'around five football pitches!',
                 FadeIn(ill[0]), Write(ill[1]), Write(ill[2]))
        self.say('The thrust comes out at about two point three meganewtons. Acting about one hundred and fifty '
                 "metres above the seabed, that's an overturning moment of roughly three hundred and forty "
                 "meganewton metres. And we haven't even added the waves yet! That's what the foundation has to "
                 'carry.',
                 Write(ill[3]), Write(ill[4]))
        self.wait(1)
        self.clear_stage()
        self.board("The two scaling laws", [
            (r"P = \tfrac12\,\rho\,A\,v^3\,C_p",
             "Let's write it out properly. The power is a half, times rho, times A, times v cubed, times the power "
             "coefficient."),
            (r"A = \frac{\pi D^2}{4}", "The swept area is a circle of diameter D."),
            (r"P = \tfrac{\pi}{8}\,\rho\,v^3\,C_p\,D^2 \;\propto\; D^2",
             "Substitute, and everything except D squared is fixed by the wind and the blade design. So the power "
             "goes with D squared."),
            (r"T = \tfrac12\,\rho\,A\,v^2\,C_T \;\propto\; D^2",
             "The thrust on the rotor has the same area in it, so the thrust also goes with D squared."),
            (r"h \propto D \;\Rightarrow\; M = T\,h \;\propto\; D^3",
             "And a bigger rotor needs a taller tower, so the lever arm grows with D too. Multiply them, and the "
             "moment goes roughly with D cubed."),
        ], intro="Let me put both scaling laws on the board, so you can see exactly where they come from.")
        self.board("Worked example: a rotor 20% bigger", given=[r"D_2 = 1.2\,D_1"], find=r"P_2/P_1\ \ \text{and}\ \ M_2/M_1",
                   steps=[
            (r"\frac{P_2}{P_1} = \Big(\frac{D_2}{D_1}\Big)^2 = 1.2^2 = 1.44",
             "Power goes with the square. 1.2 squared is 1.44, so that's 44 percent more power. Lovely."),
            (r"\frac{M_2}{M_1} \approx \Big(\frac{D_2}{D_1}\Big)^3 = 1.2^3 \approx 1.73",
             "But the moment goes with the cube. 1.2 cubed is about 1.73, so the foundation feels about 73 percent "
             "more moment. That's the catch."),
        ], kind="illustration", intro="Now a quick worked example. Suppose the next turbine model has a rotor 20 "
                                       "percent bigger.")
        self.check("A rotor's diameter grows by 50 percent. Roughly how much bigger is the moment at the seabed?",
                   options=["1.5 times", "2.25 times", "3.4 times", "9 times"], correct=2,
                   explanation=["The moment goes roughly with D cubed. 1.5 cubed is 3.375, so about 3.4 times.",
                                "If you said 2.25, that's the growth in power, which goes with D squared. Close, "
                                "but it's the cube that the foundation feels."])
        self.matters('Bigger rotors mean more power per foundation, but the overturning moment at the seabed grows '
                     'even faster, roughly with D cubed. So every new generation of turbine pushes the foundation '
                     "harder. That's why a fast, accurate design method for the foundation is worth real money.")
        self.recap(['Offshore wind is steadier and stronger, so turbines go to sea.',
                    'Power grows with D squared, so turbines keep getting bigger.',
                    'The overturning moment at the seabed grows roughly with D cubed.'],
                   next_up='So what can actually hold up a turbine with three hundred and forty meganewton metres trying to '
                           'tip it over?')


# =====================================================================================
class S02_Foundations(C1Base):
    SECTION = "1.1 Foundation options"

    def construct(self):
        self.hook('How can three small feet hold up a turbine better than one giant steel pile?',
                  ["Here's a puzzle.",
                   'How can three small feet hold up a giant turbine better than one massive steel pile?',
                   "It sounds backwards. But there's a beautiful trick hiding in the geometry. Watch for it."])
        self.section("Section 2", "How do you hold a turbine up at sea?", "monopiles, jackets on suction caissons, and the alternatives")
        self.objectives([
            "Name the main types of offshore wind foundation, and where each one is used.",
            "Explain how a jacket turns an overturning moment into push and pull on its feet.",
            "Estimate the extra vertical load on a jacket foot from the moment and the leg spacing.",
        ])
        self.definition("Jacket",
                        "A steel lattice frame standing on three or four legs. Each leg rests on its own foundation, "
                        "such as a pile or a suction caisson.",
                        spoken="One more definition before we start. A jacket is a steel lattice frame standing on "
                               "three or four legs, and each leg sits on its own foundation, such as a pile, or a "
                               "suction caisson.")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=1.2, seabed=-0.8, bottom=-2.6)
        self.play(FadeIn(sb))
        mp = monopile(top=(-4.5, 1.8), seabed=-0.8, embed=1.5, d=0.45)
        mpl = T("monopile", size=24, color=GOLD, weight=BOLD).move_to([-4.5, 2.4, 0])
        self.say('So what holds these giants up? Mostly monopiles, according to WindEurope in 2017. A monopile is '
                 'one big steel tube, driven, which means hammered, or drilled into the seabed. It carries the '
                 'loads down into the soil.', FadeIn(mp, shift=DOWN * 0.5), FadeIn(mpl))
        bend = VGroup(*[Arrow([-5.6, -0.8 - 0.3 * i, 0], [-4.75, -0.8 - 0.3 * i, 0], buff=0, stroke_width=3,
                              color=RED, max_tip_length_to_length_ratio=0.3) for i in range(1, 5)])
        bend2 = VGroup(*[Arrow([-3.4, -0.8 - 0.3 * i, 0], [-4.25, -0.8 - 0.3 * i, 0], buff=0, stroke_width=3,
                               color=RED, max_tip_length_to_length_ratio=0.3) for i in range(1, 5)])
        self.say('A monopile fights the whole overturning moment by bending, and by pushing sideways on the soil '
                 'all along its buried length.', FadeIn(bend), FadeIn(bend2))
        dl = DoubleArrow([-2.9, 1.2, 0], [-2.9, -0.8, 0], buff=0, color=WATER, stroke_width=2, tip_length=0.12)
        dll = T("> 40 m deep", size=20, color=WATER).next_to(dl, RIGHT, buff=0.1)
        self.say('But as turbines grow, and the water gets deeper, beyond about forty metres, monopiles get '
                 'uneconomically huge.', GrowFromCenter(dl), FadeIn(dll))
        self.why("Why does deep water make a monopile disproportionately bigger?",
                 ["In deeper water the load from waves and wind acts **higher above the seabed**: a longer "
                  "lever arm, so a bigger moment at the mudline.",
                  "The pile itself is also a longer **cantilever** standing in the water: more length to bend, "
                  "so it needs more bending stiffness.",
                  "A tube resists bending through its second moment of area, I ≈ π D³ t / 8 for a thin wall. "
                  "To stay stiff, D and the wall thickness t must grow.",
                  "Steel mass, the size of the hammer, the vessel and the noise all grow with it. At some "
                  "point a **frame on several small feet** becomes cheaper."],
                 narration=[
                     "First, in deeper water the wind and wave loads act higher above the seabed. A longer lever "
                     "arm means a bigger moment where the pile enters the soil.",
                     "Second, the pile itself becomes a longer cantilever standing in the water. More free length "
                     "to bend means it needs more bending stiffness to keep the tower from swaying too much.",
                     "Third, a thin-walled tube resists bending through its second moment of area, roughly pi D "
                     "cubed t over eight. To stay stiff enough, the diameter and the wall thickness must grow.",
                     "And everything grows with them: steel mass, hammer size, vessel size, noise. At some point "
                     "a frame standing on several smaller feet becomes cheaper. That is the jacket."])
        self.clear_stage()

        # ---------------- jacket on caissons: push-pull
        self.header("1.1 Jacket on suction caissons")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=1.0, seabed=-1.2, bottom=-2.6)
        jk = jacket(base_y=-1.2, top_y=1.6, half_base=1.7, half_top=0.6, caisson_D=0.9, caisson_L=0.8)
        tw, rot = turbine(hub=(0, 3.0), tower_base=(0, 1.72), rotor_r=0.75)
        self.play(FadeIn(sb), Create(jk), FadeIn(tw), FadeIn(rot), run_time=2)
        self.say("So here's the alternative this thesis studies: a multi-legged steel frame, called a jacket, "
                 'standing on suction caissons. This is thesis Figure 1.1.')
        info = VGroup(
            T("Borkum Riffgrund 1, 2014", size=24, color=GOLD, weight=BOLD),
            T("first 'suction bucket jacket' for offshore wind", size=20),
            T("installed by Ørsted (then DONG Energy)", size=20, color=MUTED),
            T("three-legged jacket on suction caissons", size=20, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-4.3, 2.4, 0])
        self.say("And it's real! Ørsted, then called DONG Energy, installed the first suction bucket jacket for "
                 "offshore wind in 2014, at the Borkum Riffgrund 1 wind farm. That's thesis Figure 1.2. A "
                 'three-legged jacket, on suction caissons.', FadeIn(info, shift=LEFT * 0.2))
        self.say('The oil and gas industry had used suction caissons for years, mostly to anchor offshore '
                 'structures. For example Bye and others in 1995, Byrne and Houlsby in 2003, and Houlsby, Ibsen '
                 'and Byrne in 2005. But for offshore wind, this was a first.')
        self.play(FadeOut(info))
        self.tag("background")
        thrust = Arrow([-3.2, 3.0, 0], [-0.8, 3.0, 0], buff=0, color=RED, stroke_width=7)
        self.say("Now here's a puzzle. How can a few small feet beat one massive pile? Watch what the frame does "
                 'with the wind thrust.', GrowArrow(thrust))
        up = Arrow([-1.7, -2.4, 0], [-1.7, -1.4, 0], buff=0, color=GREEN, stroke_width=7)
        dn = Arrow([1.7, -1.3, 0], [1.7, -2.3, 0], buff=0, color=RED, stroke_width=7)
        ul = T("pull", size=24, color=GREEN, weight=BOLD).next_to(up, LEFT, buff=0.1)
        dnl = T("push", size=24, color=RED, weight=BOLD).next_to(dn, RIGHT, buff=0.1)
        self.play(Rotate(VGroup(jk, tw, rot), angle=-0.03, about_point=[1.7, -1.2, 0]), run_time=0.8)
        self.play(Rotate(VGroup(jk, tw, rot), angle=0.03, about_point=[1.7, -1.2, 0]), run_time=0.8)
        self.say('Did you see it? The jacket turns most of the overturning moment into a push-pull pair of '
                 'vertical loads on its feet. The downwind leg gets pushed down. The upwind leg gets pulled up. '
                 'And because a wide frame has a long lever arm between its feet, the vertical forces it needs are '
                 'modest.',
                 GrowArrow(up), GrowArrow(dn), FadeIn(ul), FadeIn(dnl))
        eq = VGroup(Tex_(r"M \approx \Delta V \cdot s", size=40, color=GOLD),
                    Tex_(r"\Rightarrow\ \Delta V \approx \frac{M}{s}", size=40, color=GOLD)).arrange(DOWN, buff=0.2)
        eq.move_to([4.7, 1.6, 0])
        s_ar = DoubleArrow([-1.7, -0.6, 0], [1.7, -0.6, 0], buff=0, color=MUTED, stroke_width=2, tip_length=0.12)
        s_l = T("s", size=24, color=MUTED).next_to(s_ar, UP, buff=0.05)
        self.say('With two legs a distance s apart, a couple balances the moment: M is about delta V times s, so '
                 'delta V is about M over s. The wider the frame, the gentler the push and pull.',
                 GrowFromCenter(s_ar), FadeIn(s_l), Write(eq))
        ill = VGroup(T("Illustration", size=20, color=ORANGE, weight=BOLD),
                     Tex_(r"M = 340\,\mathrm{MN\,m},\ s = 30\,\mathrm{m}", size=28),
                     Tex_(r"\Delta V \approx 340/30 \approx 11\,\mathrm{MN}", size=28)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ill.next_to(eq, DOWN, buff=0.4)
        self.say('With our three hundred and forty meganewton metres, and legs thirty metres apart, each foot sees '
                 "roughly eleven meganewtons of push or pull. That's big. But it's a vertical load, and a wide "
                 'caisson carries vertical load really efficiently.', FadeIn(ill))
        self.why("If the jacket turns the moment into push and pull, why does the thesis insist every caisson is "
                 "analysed for all six load components (6DoF)?",
                 ["The horizontal thrust must still reach the seabed: it is **shared as horizontal forces** on the feet.",
                  "Wind and waves come from **any direction**, and are often misaligned, so the horizontal forces and "
                  "moments have two components each.",
                  "A real frame is not infinitely stiff, so some **moment** still arrives at each foot; misaligned loads "
                  "and yaw also twist the structure, giving **torque**.",
                  "So each caisson sees V, two H's, two M's and a torque T: **six degrees of freedom**."])
        self.clear_stage()

        # ---------------- other options
        self.header("1.1 Other foundation options")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=0.9, seabed=-1.0, bottom=-2.6)
        self.play(FadeIn(sb))
        items = []
        # monopile
        m = monopile(top=(-5.5, 1.5), seabed=-1.0, embed=1.2, d=0.35)
        items.append((VGroup(m), "monopile"))
        g = gravity_base(base_y=-1.0, top_y=1.5).shift(RIGHT * -2.8)
        items.append((g, "gravity base"))
        jp = jacket(base_y=-1.0, top_y=1.5, half_base=0.8, half_top=0.35, caissons=False)
        piles = VGroup(*[Rectangle(width=0.1, height=1.2, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to([x, -1.6, 0])
                         for x in (-0.8, 0.8)])
        jpg = VGroup(jp, piles).shift(RIGHT * 0.0)
        items.append((jpg, "piled jacket"))
        jc = jacket(base_y=-1.0, top_y=1.5, half_base=0.8, half_top=0.35, caisson_D=0.55, caisson_L=0.45).shift(RIGHT * 2.8)
        items.append((jc, "jacket on caissons"))
        fl = VGroup(Rectangle(width=0.9, height=0.5, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([5.5, 0.9, 0]),
                    Line([5.2, 0.7, 0], [4.7, -1.0, 0], color=MUTED), Line([5.8, 0.7, 0], [6.3, -1.0, 0], color=MUTED),
                    Rectangle(width=0.1, height=0.9, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([5.5, 1.6, 0]))
        items.append((fl, "floating"))
        labs = VGroup()
        for mob, name in items:
            l = T(name, size=20, color=GOLD if "caisson" in name else INK, weight=BOLD).next_to(mob, UP, buff=0.15)
            l.set_y(2.6)
            labs.add(l)
        self.say('There are other options too. Gravity-based foundations are heavy bases that just sit there on '
                 'their own weight. Piled jackets are jackets pinned down by piles. And floating foundations are '
                 'moored, not fixed at all.', LaggedStart(*[FadeIn(VGroup(m_, l)) for (m_, _), l in zip(items, labs)],
                                                           lag_ratio=0.3), run_time=4)
        self.say('Which one wins depends on lots of things: water depth, soil conditions, turbine size. This '
                 'thesis is all about the caisson feet of the fourth option.',
                 Indicate(labs[3], color=GOLD, scale_factor=1.3))
        self.wait(1)
        self.clear_stage()
        self.board("Why delta V is about M over s", [
            (r"\textstyle\sum M_{\text{centre}} = 0",
             "Take moments about the centre of the jacket base. For equilibrium, they must add up to zero."),
            (r"M = \Delta V\cdot\tfrac{s}{2} + \Delta V\cdot\tfrac{s}{2}",
             "The windward feet are pulled up by delta V, and the leeward feet pushed down by delta V. Each acts "
             "half the spacing away from the centre."),
            (r"M = \Delta V\cdot s", "Add the two, and the moment equals delta V times s."),
            (r"\Delta V = \frac{M}{s}",
             "So the extra load on each row of feet is M over s. Spread the legs wider, and the foot loads drop."),
        ], intro="Let's derive the jacket result properly, for two rows of legs a distance s apart.")
        self.check("A designer doubles the spacing between the jacket's legs. What happens to delta V on each foot?",
                   options=["It doubles", "It halves", "It stays the same", "It drops to a quarter"], correct=1,
                   explanation=["Delta V is M over s. Double s, and delta V halves, for the same moment.",
                                "That's exactly why jackets are wide at the base."])
        self.matters('On a real jacket, the push-pull trick turns a giant overturning moment into vertical loads on '
                     'each caisson. So designing a suction caisson for offshore wind is mostly about how it carries '
                     'vertical load, plus some horizontal load and moment, on each leg.')
        self.recap(['Most turbines stand on monopiles, but they get huge in deep water.',
                    'A jacket turns the overturning moment into push and pull on its feet: delta V is about M over s.',
                    'Borkum Riffgrund 1, in 2014, was the first suction bucket jacket for offshore wind.'],
                   next_up='So how do you get a giant steel bucket into the seabed without a single hammer blow?')


# =====================================================================================
class S03_Caisson(C1Base):
    SECTION = "1.1 The suction caisson"

    def construct(self):
        self.hook('How do you push a giant steel bucket into the seabed without touching it?',
                  ['Try this one.',
                   'How do you push a giant steel bucket deep into the seabed, without hammering it, and without '
                   'touching it at all?',
                   "The answer is just water. And a pump. Let's see how."])
        self.section("Section 3", "What a suction caisson is, and how it goes in",
                     "skirt, lid, soil plug, and installation by suction")
        self.objectives([
            "Name the parts of a suction caisson: the skirt, the lid and the soil plug.",
            "Explain how pumping water out of the caisson pushes it into the seabed.",
            "Calculate the downward force produced by a given suction.",
        ])
        self.definition("Suction caisson",
                        "A large, thin-walled steel cylinder, closed at the top by a lid and open at the bottom. It "
                        "is short and wide: its skirt length L is about the same as, or less than, its diameter D.",
                        formula=r"L/D \lesssim 1",
                        spoken="Here's our precise definition. A suction caisson is a large, thin-walled steel "
                               "cylinder, closed at the top by a lid, and open at the bottom. It's short and wide: "
                               "its skirt length L is about the same as its diameter D, or less.")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=2.6, seabed=-0.4, bottom=-2.6)
        cs = caisson_section(D=3.2, L=1.8, t=0.08, lid=0.16, top_y=1.4 + 0.2, plug=False)
        self.play(FadeIn(sb), FadeIn(cs))
        lid_l = T("lid", size=24, color=STEEL).next_to(cs[0], UP, buff=0.12)
        sk_l = T("skirt", size=24, color=STEEL).next_to(cs[1], LEFT, buff=0.15)
        self.say("Meet the star of the show: the suction caisson. You'll also hear suction bucket, bucket "
                 "foundation, or skirted foundation. It's a circular steel bucket, upside down. The thin "
                 'cylindrical wall is the skirt, and the top plate is the lid.', FadeIn(lid_l), FadeIn(sk_l))
        Dar = DoubleArrow(cs[1].get_left() + UP * 1.3, cs[2].get_right() + UP * 1.3, buff=0, color=MUTED, stroke_width=2,
                          tip_length=0.12)
        Dl = T("diameter D", size=20, color=MUTED).next_to(Dar, UP, buff=0.05)
        Lar = DoubleArrow(cs[2].get_right() + RIGHT * 0.3 + UP * 0.9, cs[2].get_right() + RIGHT * 0.3 + DOWN * 0.9,
                          buff=0, color=MUTED, stroke_width=2, tip_length=0.12)
        Ll = T("skirt length L", size=20, color=MUTED).next_to(Lar, RIGHT, buff=0.1)
        self.say('Two numbers describe its size: the diameter D, and the skirt length L. Suction caissons are '
                 'short and wide. L over D is usually below about one. Very different from a long, skinny pile.',
                 GrowFromCenter(Dar), FadeIn(Dl), GrowFromCenter(Lar), FadeIn(Ll))
        # installation sequence
        self.play(FadeOut(VGroup(Dar, Dl, Lar, Ll)))
        grp = VGroup(cs, lid_l, sk_l)
        step = T("", size=24)
        def show_step(n, text):
            s = VGroup(Circle(radius=0.25, fill_color=ACCENT, fill_opacity=1, stroke_width=0),
                       T(str(n), size=24, color=BG, weight=BOLD))
            t = T(text, size=24, weight=BOLD)
            g = VGroup(s, t).arrange(RIGHT, buff=0.25).to_corner(UL, buff=0.7).shift(DOWN * 0.3)
            return g
        st1 = show_step(1, "Self-weight penetration")
        self.play(FadeIn(st1))
        self.say("Its big advantage over a monopile? The way it's installed. That's thesis Figure 1.3. Step one: "
                 'it sinks partway into the seabed under its own weight.',
                 grp.animate.shift(DOWN * 1.2), run_time=2.5)
        plug = Rectangle(width=3.12, height=0.75, fill_color=SOIL, fill_opacity=0.95, stroke_width=0)
        plug.move_to([0, -0.4 - 0.375, 0])
        plug_l = T("soil plug", size=22, color="#FFE0B2").move_to(plug)
        self.add(plug); self.bring_to_front(cs)
        self.play(FadeIn(plug_l))
        water_in = Rectangle(width=3.12, height=1.0, fill_color=WATER, fill_opacity=0.5, stroke_width=0)
        water_in.next_to(plug, UP, buff=0).align_to(plug, LEFT)
        water_in.stretch_to_fit_height(cs[0].get_bottom()[1] - plug.get_top()[1])
        water_in.next_to(plug, UP, buff=0)
        self.add(water_in); self.bring_to_front(cs, lid_l)
        self.say('Now the skirt tip has cut into the soil and sealed itself. The water inside the bucket, between '
                 "the lid and the soil plug, is trapped. It can't sneak out around the tip.")
        st2 = show_step(2, "Pump water out: suction")
        pump = VGroup(Rectangle(width=0.4, height=0.5, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                      T("pump", size=16, color=BG)).arrange(ORIGIN)
        pump.next_to(cs[0], UP, buff=0.0).shift(RIGHT * 0.9)
        self.play(ReplacementTransform(st1, st2), FadeIn(pump))
        out = VGroup(*[Arrow(pump.get_top(), pump.get_top() + UP * 0.6 + RIGHT * 0.3 * k, buff=0, color=WATER,
                             stroke_width=3) for k in (-1, 0, 1)])
        self.say('Step two: pumps suck out the water trapped under the lid. The pressure inside drops below the '
                 'pressure outside. And that pressure difference pushes the caisson the rest of the way down. No '
                 'hammer needed!',
                 LaggedStart(*[GrowArrow(a) for a in out], lag_ratio=0.2))
        down = VGroup(*[Arrow(UP * 0.55, DOWN * 0.1, buff=0, color=GOLD, stroke_width=5).move_to(cs[0].get_top() + UP * 0.45 + RIGHT * x)
                        for x in (-1.2, -0.6, 0, 0.6)])
        mobile = VGroup(cs, lid_l, sk_l, water_in, pump, out, down)
        self.play(LaggedStart(*[GrowArrow(a) for a in down], lag_ratio=0.15))
        self.play(mobile.animate.shift(DOWN * 0.7), plug.animate.stretch_to_fit_height(1.45).move_to([0, -0.4 - 0.725, 0]),
                  plug_l.animate.move_to([0, -1.1, 0]), water_in.animate.stretch_to_fit_height(0.1), run_time=3)
        self.wait(1)
        self.why("Why does pumping water OUT push the bucket DOWN? Nothing is pushing on it from above...",
                 ["Something **is** pushing from above: the sea. Water pressure at depth h is p = γw·h, "
                  "about 10 kPa per metre of water.",
                  "Before pumping, the same pressure acts above and below the lid: the forces **cancel**.",
                  "Pumping lowers the pressure under the lid by an amount s, called the **suction**. The water above "
                  "is still at full pressure.",
                  "Net downward force = s × lid area = s·πD²/4. In effect the **weight of the sea** presses the "
                  "caisson in, with no hammer."],
                 narration=[
                     "Something is pushing from above: the sea itself. Water pressure at depth h is the unit weight "
                     "of water times h, roughly ten kilopascals for every metre of water.",
                     "Before pumping, that same pressure acts on the top of the lid and, through the trapped water, "
                     "on its underside. The two forces cancel.",
                     "Pumping some water out lowers the pressure under the lid by an amount we call the suction, s. "
                     "The water above the lid is still at full pressure.",
                     "So the lid feels a net downward force: the suction times the lid area, s times pi D squared "
                     "over four. In effect, the caisson is pressed into the ground by the weight of the sea above "
                     "it, without any hammer."])
        self.clear_stage()

        # ---------------- pressure diagram + worked example
        self.header("1.1 How big is the suction force?")
        self.tag("background")
        lid = Rectangle(width=4, height=0.25, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([-3, 0.3, 0])
        top_ar = VGroup(*[Arrow(UP * 0.9, ORIGIN, buff=0, color=WATER, stroke_width=4).next_to(lid, UP, buff=0).shift(RIGHT * x)
                          for x in np.linspace(-1.7, 1.7, 7)])
        bot_ar = VGroup(*[Arrow(DOWN * 0.9, ORIGIN, buff=0, color=WATER, stroke_width=4).next_to(lid, DOWN, buff=0).shift(RIGHT * x)
                          for x in np.linspace(-1.7, 1.7, 7)])
        pl1 = Tex_(r"p_{\text{out}} = \gamma_w h", size=32, color=WATER).next_to(top_ar, UP, buff=0.1)
        pl2 = Tex_(r"p_{\text{in}} = \gamma_w h", size=32, color=WATER).next_to(bot_ar, DOWN, buff=0.1)
        self.play(FadeIn(lid), GrowFromEdge(top_ar, UP), GrowFromEdge(bot_ar, DOWN), Write(pl1), Write(pl2))
        self.say("Let's look at the lid on its own, as a free body. Before pumping, the outside pressure on top, "
                 'gamma w h, equals the inside pressure underneath. Net force: zero.')
        bot_short = VGroup(*[Arrow(DOWN * 0.35, ORIGIN, buff=0, color=WATER, stroke_width=4).next_to(lid, DOWN, buff=0).shift(RIGHT * x)
                             for x in np.linspace(-1.7, 1.7, 7)])
        pl2b = Tex_(r"p_{\text{in}} = \gamma_w h - s", size=32, color=RED).next_to(bot_short, DOWN, buff=0.1)
        self.say('After pumping, the inside pressure is lower by the suction, s. Watch the arrows underneath '
                 'shrink. The difference, s, acts over the whole lid area.', Transform(bot_ar, bot_short), Transform(pl2, pl2b))
        F = Tex_(r"F_{\text{down}} = s \cdot \frac{\pi D^2}{4}", size=48, color=GOLD).move_to([3.4, 1.8, 0])
        self.play(Write(F))
        self.tag("illustration")
        ex = VGroup(
            T("Worked example (illustration)", size=22, color=GOLD, weight=BOLD),
            Tex_(r"D = 8\ \mathrm{m},\quad s = 100\ \mathrm{kPa}", size=32),
            Tex_(r"A = \pi (8)^2/4 = 50.3\ \mathrm{m^2}", size=32),
            Tex_(r"F = 100 \times 50.3 \approx 5030\ \mathrm{kN}", size=32),
            Tex_(r"\approx 5030/9.81 \approx 510\ \text{tonnes}", size=32, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.4, -0.6, 0])
        self.say('Numbers time! Take a caisson eight metres across, and a suction of one hundred kilopascals. The '
                 'lid area is pi times eight squared over four: fifty point three square metres.',
                 FadeIn(ex[0]), Write(ex[1]), Write(ex[2]))
        self.say('So the extra downward force is one hundred times fifty point three: about five thousand and '
                 "thirty kilonewtons. That's the weight of around five hundred and ten tonnes. And it comes from a "
                 'pump! Not from ballast, and not from a pile hammer.', Write(ex[3]), Write(ex[4]))
        self.why("Is there a limit to how much suction you can apply?",
                 ["Yes. In **sand**, suction drives water to flow **up** through the plug. Too strong a flow makes the "
                  "sand lose all strength and **boil**: a failure called piping.",
                  "In any soil, too much suction can also pull the plug up inside the bucket (plug heave) "
                  "instead of pushing the skirt down.",
                  "And the pressure under the lid can never fall below zero absolute: water would boil (cavitate). "
                  "In shallow water this caps the available suction.",
                  "So suction is applied **with care**, and its limits are a design check of their own. Next we see "
                  "why upward flow weakens sand."],
                 narration=[
                     "Yes. In sand, the suction drives water to flow up through the soil plug. Too strong a flow makes "
                     "the sand lose all its strength and boil: a failure called piping. This is background, not "
                     "thesis.",
                     "In any soil, too much suction can also lift the plug up inside the bucket, called plug heave, "
                     "instead of pushing the skirt down.",
                     "And the absolute pressure under the lid can never fall below zero: the water would start to boil, "
                     "or cavitate. In shallow water, this puts a ceiling on the available suction.",
                     "So suction is applied with care, and its limits are design checks of their own. Next, let us see "
                     "exactly why water flowing upward weakens sand."])
        self.clear_stage()

        # ---------------- steps 3 and 4
        self.header("1.1 Installation in sand, and removal")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=2.6, seabed=0.0, bottom=-2.6)
        cs = caisson_section(D=3.2, L=2.0, t=0.08, lid=0.16, top_y=0.9, plug=False)
        plug = Rectangle(width=3.12, height=2.0 - 0.9 + 0.16, fill_color="#C8A165", fill_opacity=0.9, stroke_width=0)
        plug.move_to([0, -0.63, 0])
        sand = Rectangle(width=14.2, height=2.6, fill_color="#A1887F", fill_opacity=0.8, stroke_width=0).move_to([0, -1.3, 0])
        self.play(FadeIn(sb), FadeIn(sand), FadeIn(plug), FadeIn(cs))
        flow = VGroup()
        for x in (-2.6, -2.2, 2.2, 2.6):
            p = CubicBezier([x, -2.4, 0], [x, -2.1, 0], [x * 0.3, -2.3, 0], [x * 0.25, -0.9, 0], color=WATER, stroke_width=3)
            flow.add(p)
        flow_tips = VGroup(*[Arrow([x * 0.25, -1.4, 0], [x * 0.25, -0.9, 0], buff=0, color=WATER, stroke_width=3) for x in (-2.6, -2.2, 2.2, 2.6)])
        st3 = T("3  In sand: upward seepage", size=24, weight=BOLD).to_corner(UL, buff=0.7).shift(DOWN * 0.3)
        self.play(FadeIn(st3))
        self.say('Step three, in sand: the suction also makes water seep up through the soil inside the caisson. '
                 'Down outside the skirt, round the tip, and up through the plug.',
                 Create(flow), FadeIn(flow_tips), run_time=3)
        tipr = VGroup(*[Arrow(DOWN * 0.5, ORIGIN, buff=0, color=RED, stroke_width=5).move_to(cs[k].get_bottom() + DOWN * 0.3)
                        for k in (1, 2)])
        self.say('And this seepage lowers the resistance at the skirt tip and along the inner wall, which helps '
                 "installation. That's Houlsby and Byrne, 2005. Hold that thought, we'll see exactly why in a "
                 'moment.', FadeIn(tipr))
        self.play(tipr.animate.scale(0.4), run_time=1.5)
        st4 = T("4  Pump water back in: removal", size=24, weight=BOLD).to_corner(UL, buff=0.7).shift(DOWN * 0.3)
        self.play(ReplacementTransform(st3, st4), FadeOut(flow), FadeOut(flow_tips), FadeOut(tipr))
        upa = VGroup(*[Arrow(DOWN * 0.1, UP * 0.6, buff=0, color=GREEN, stroke_width=5).move_to(cs[0].get_top() + UP * 0.45 + RIGHT * x)
                       for x in (-1.2, -0.4, 0.4, 1.2)])
        self.say('Step four: pump water back in, and everything runs in reverse. Overpressure under the lid pushes '
                 "the caisson out. So removing it at the end of its life, decommissioning, is easy. That's a real "
                 'win for the environment, and for the budget.', LaggedStart(*[GrowArrow(a) for a in upa], lag_ratio=0.15))
        self.play(VGroup(cs, upa).animate.shift(UP * 1.2), run_time=2)
        self.wait(1)
        self.clear_stage()
        self.board("Deriving the suction force", [
            (r"F_{\text{down}} = p_{\text{out}}\,A - p_{\text{in}}\,A",
             "The lid feels the water pressure outside, pushing down, and the pressure inside, pushing up. The net "
             "push is the difference, times the lid area."),
            (r"= \gamma_w h\,A - (\gamma_w h - s)\,A",
             "Outside, it's gamma w times h. Inside, the pump has lowered it by the suction, s."),
            (r"= s\,A = s\,\frac{\pi D^2}{4}",
             "The hydrostatic parts cancel, leaving just s times the area. Notice that the water depth has dropped "
             "out completely!"),
        ], intro="Let's derive the suction force on the board, line by line.")
        self.board("Worked example: a wider caisson", given=[r"D = 12\ \mathrm{m},\quad s = 60\ \mathrm{kPa}"],
                   find=r"F_{\text{down}}", steps=[
            (r"A = \frac{\pi (12)^2}{4} = 113.1\ \mathrm{m^2}", "First the lid area: pi times 12 squared over 4, "
                                                                    "which is 113.1 square metres."),
            (r"F = 60 \times 113.1 \approx 6790\ \mathrm{kN}", "Times 60 kilopascals gives about 6,790 kilonewtons."),
            (r"\approx 6790/9.81 \approx 690\ \text{tonnes}", "That's the weight of about 690 tonnes, from a pump!"),
        ], kind="illustration", intro="Now you try one with me. A 12 metre caisson, with 60 kilopascals of suction.")
        self.check("Same suction, but the caisson's diameter doubles. What happens to the downward force?",
                   options=["It doubles", "It is 4 times bigger", "It is 8 times bigger", "It stays the same"],
                   correct=1,
                   explanation=["The force is s times the lid area, and the area goes with D squared. Two squared "
                                "is four."])
        self.matters('Installing a caisson takes a few hours with a pump instead of a noisy pile hammer, and it can be '
                     "pulled back out at the end of the farm's life. For hundreds of foundations, that saving in time, "
                     'noise and cost adds up fast.')
        self.recap(['A suction caisson is short and wide: L over D below about one.',
                    'Pumping water out creates suction s, and s times the lid area pushes it down: about five '
                    'thousand kilonewtons in our example.',
                    'Pump water back in, and it comes out again.'],
                   next_up="But in sand there's a second, sneaky effect. Why does water flowing up through sand make the "
                           'sand weaker?')


# =====================================================================================
class S04_EffectiveStress(C1Base):
    SECTION = "1.1 Effective stress and seepage"

    def construct(self):
        self.hook('Why can water flowing upward turn solid sand into something like a liquid?',
                  ["Here's something strange.",
                   'Why can water flowing upward through sand turn it from solid ground into something that behaves '
                   'like a liquid?',
                   'This is quicksand physics. And it happens right inside a suction caisson.'])
        self.section("Section 4", "Background: why upward seepage weakens sand",
                     "Terzaghi's effective stress, seepage force, and piping")
        self.objectives([
            "State Terzaghi's principle of effective stress.",
            "Derive the effective stress in sand when water flows upward through it.",
            "Find the critical hydraulic gradient, and explain what happens there.",
        ])
        self.definition("Effective stress",
                        "The part of the total stress that the soil grains carry through their contacts. It equals "
                        "the total stress minus the pore water pressure.",
                        formula=r"\sigma' = \sigma - u")
        self.definition("Hydraulic gradient",
                        "The loss of water head per unit length along the flow path. It is what drives water "
                        "through the soil.",
                        formula=r"i = \frac{\Delta h}{L}")
        self.tag("background")
        title = self.stage_title("The principle of effective stress (Terzaghi)")
        self.play(FadeIn(title))
        grains = grain_column(n_cols=6, n_rows=7, r=0.22, origin=np.array([-5.6, 1.7, 0]))
        water = Rectangle(width=grains.width + 0.2, height=grains.height + 0.2, fill_color=WATER, fill_opacity=0.35,
                          stroke_width=1, stroke_color=WATER).move_to(grains)
        self.play(FadeIn(water), LaggedStart(*[GrowFromCenter(g) for g in grains], lag_ratio=0.02), run_time=2)
        self.say('Time for some background. Soil is a skeleton of solid grains, with water in the pores between '
                 'them. When you load soil, part of the load is carried by grains pressing on each other at their '
                 'contacts, and part by the pressure of the pore water.')
        eq = Tex_(r"\sigma'", r"=", r"\sigma", r"-", r"u", size=72).move_to([2.6, 1.3, 0])
        self.play(Write(eq))
        labs = VGroup(T("effective stress", size=22, color=GOLD).next_to(eq[0], DOWN, buff=0.6).shift(LEFT * 0.6),
                      T("total stress", size=22, color=INK).next_to(eq[2], DOWN, buff=1.05),
                      T("pore water pressure", size=22, color=WATER).next_to(eq[4], DOWN, buff=0.6).shift(RIGHT * 1.0))
        self.play(eq[0].animate.set_color(GOLD), eq[4].animate.set_color(WATER), FadeIn(labs))
        self.say("Terzaghi's principle: the effective stress, sigma prime, is the total stress minus the pore "
                 'water pressure. Effective stress is the part carried through the grain contacts.')
        self.say("And here's the crucial bit. The strength and stiffness of soil depend on the effective stress, "
                 'not the total stress. Why? Friction between grains needs grains pressed together. Water pressure '
                 "pushes equally on all sides of a grain, so it doesn't press grains against each other at all.")
        fr = Tex_(r"\tau_{\max} = \sigma' \tan\delta", size=48, color=GREEN).move_to([2.6, -1.3, 0])
        frl = T("friction on a wall: proportional to effective stress", size=20, color=MUTED).next_to(fr, DOWN, buff=0.15)
        self.say('For example, the friction sand can develop on a steel wall is the effective normal stress times '
                 'tan delta, where delta is the interface friction angle. Halve sigma prime, and you halve the '
                 'friction. Simple as that.', Write(fr), FadeIn(frl))
        self.clear_stage()

        # ---------------- vertical effective stress with depth
        self.header("1.1 Effective stress with depth, and the effect of flow")
        self.tag("background")
        ax = Axes(x_range=[0, 60, 20], y_range=[0, 5, 1], x_length=5, y_length=4.2,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 18}).move_to([-3.6, -0.1, 0])
        ax.y_axis.rotate(0)  # depth plotted downward via mapping
        xl = T("σ'v (kPa)", size=20, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.1).shift(UP * 0.0)
        yl = T("depth z (m) ↓", size=20, color=MUTED).next_to(ax.y_axis, UP, buff=0.1)
        def pt(sig, z):
            return ax.c2p(sig, 5 - z)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        eqs = VGroup(
            Tex_(r"\gamma' = \gamma_{\text{sat}} - \gamma_w", size=36),
            Tex_(r"\sigma'_v = \gamma'\, z\quad\text{(no flow)}", size=36),
            Tex_(r"\gamma_{\text{sat}}\approx 20,\ \gamma_w = 9.81\ \Rightarrow\ \gamma' \approx 10.2\ \mathrm{kN/m^3}", size=28, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.3, 1.8, 0])
        line0 = Line(pt(0, 0), pt(51, 5), color=GOLD, stroke_width=5)
        self.say('Under still water, the effective stress grows with depth. Each metre of soil adds its buoyant '
                 "unit weight, gamma prime. That's the saturated unit weight minus the unit weight of water, "
                 'because the water buoys the grains up.', Write(eqs[0]), Write(eqs[1]))
        self.say('For a typical sand, gamma sat is about twenty, so gamma prime is about ten point two kilonewtons '
                 'per cubic metre. At five metres down, sigma prime v is about fifty-one kilopascals.',
                 FadeIn(eqs[2]), Create(line0))
        eq2 = Tex_(r"\sigma'_v = (\gamma' - i\,\gamma_w)\, z", size=44, color=ACCENT).move_to([3.3, 0.0, 0])
        eq2l = T("with upward flow of hydraulic gradient i", size=20, color=MUTED).next_to(eq2, DOWN, buff=0.12)
        self.say("Now let's make water flow upward through the soil, with a hydraulic gradient, i: the loss of "
                 'water head per metre of flow path. The effective stress becomes gamma prime minus i gamma w, '
                 'times z.',
                 Write(eq2), FadeIn(eq2l))
        itr = ValueTracker(0.0)
        line_i = always_redraw(lambda: Line(pt(0, 0), pt(max(0.0, (10.2 - itr.get_value() * 9.81) * 5), 5),
                                            color=ACCENT, stroke_width=5))
        ilab = always_redraw(lambda: Tex_(rf"i = {itr.get_value():.2f}", size=36, color=ACCENT).move_to([3.3, -1.6, 0]))
        self.add(line_i, ilab)
        self.say('Watch the line as the gradient goes up. At i equals zero point five, the effective stress is '
                 'roughly halved. The grains are pressing on each other less and less.',
                 itr.animate.set_value(0.5), run_time=4)
        self.say("And at i of about one point zero four? It hits zero. The grains aren't pressed together at all.", itr.animate.set_value(1.04), run_time=4)
        self.why("Why exactly does UPWARD flow reduce the effective stress?",
                 ["Flowing water loses energy (head) as it squeezes through the pores. That lost energy goes into "
                  "**dragging the grains** along with the flow.",
                  "The drag per unit volume of soil is the **seepage force** j = i·γw, acting in the flow direction.",
                  "Upward flow drags grains **up**, against their buoyant weight γ'. The net downward push per unit "
                  "volume becomes γ' − i·γw.",
                  "Less net weight pressing down means smaller contact forces: σ'v = (γ' − iγw)z. Friction "
                  "(σ' tan δ) and tip resistance fall with it."],
                 narration=[
                     "Flowing water loses energy, called head, as it squeezes through the narrow pores. That lost "
                     "energy is not destroyed. It goes into dragging the grains along with the flow.",
                     "The drag per unit volume of soil is called the seepage force, j, equal to i times gamma w, and "
                     "it acts in the direction of flow.",
                     "Upward flow drags the grains up, against their own buoyant weight gamma prime. So the net "
                     "downward push per unit volume becomes gamma prime minus i gamma w.",
                     "Less net weight pressing down means smaller contact forces between grains. So the effective "
                     "stress falls, and with it the friction on the skirt, sigma prime tan delta, and the bearing "
                     "resistance at the tip. Exactly what makes the caisson easier to push in."])
        self.clear_stage()

        # ---------------- grain contact forces animation + critical gradient
        self.header("1.1 Piping: when the sand 'boils'")
        self.tag("background")
        grains = grain_column(n_cols=6, n_rows=6, r=0.24, origin=np.array([-5.4, 1.6, 0]))
        water = Rectangle(width=grains.width + 0.2, height=grains.height + 0.2, fill_color=WATER, fill_opacity=0.3,
                          stroke_width=0).move_to(grains)
        contacts = VGroup()
        for gm in grains[6:]:
            a = Arrow(gm.get_center() + UP * 0.05, gm.get_center() + DOWN * 0.45, buff=0, color=GOLD, stroke_width=4,
                      max_tip_length_to_length_ratio=0.3)
            contacts.add(a)
        self.play(FadeIn(water), FadeIn(grains), FadeIn(contacts))
        self.say('Here, the gold arrows are the contact forces travelling down through the grain skeleton. '
                 'Effective stress, made visible!')
        flows = VGroup(*[Arrow(DOWN * 0.3, UP * 0.3, buff=0, color=WATER, stroke_width=4).move_to(water.get_center() + RIGHT * x + UP * y)
                         for x in (-1.2, -0.4, 0.4, 1.2) for y in (-0.8, 0.2, 1.1)])
        self.say('Now switch on an upward flow. The seepage force lifts the grains, and the contact forces shrink.',
                 FadeIn(flows), contacts.animate.scale(0.5), run_time=2.5)
        ic = Tex_(r"\sigma'_v = 0 \iff i = i_c = \frac{\gamma'}{\gamma_w} \approx 1", size=50, color=RED).move_to([2.6, 1.2, 0])
        self.say('When the gradient reaches the critical value, i c equals gamma prime over gamma w, about one for '
                 'most sands, the effective stress is zero.', FadeOut(contacts), Write(ic))
        self.play(*[g.animate.shift(UP * np.random.uniform(0.05, 0.35) + RIGHT * np.random.uniform(-0.1, 0.1)) for g in grains],
                  run_time=1.2, rate_func=there_and_back)
        self.play(*[g.animate.shift(UP * np.random.uniform(0.05, 0.35) + RIGHT * np.random.uniform(-0.1, 0.1)) for g in grains],
                  run_time=1.2, rate_func=there_and_back)
        bx = self.box("caution", "With zero effective stress, sand has **no strength**: it behaves like a heavy "
                      "liquid and 'boils'. Inside a caisson this is **piping**, and it can stop installation or "
                      "damage the plug. So suction in sand is raised only as far as safe.", width_chars=46, size=24)
        bx.move_to([2.6, -1.0, 0])
        self.say('And with zero effective stress, sand has no strength at all. It acts like a heavy liquid. It '
                 "boils! Inside a caisson that's called piping, and it can stop installation dead. So in sand, the "
                 'suction is only raised as far as is safe.', FadeIn(bx))
        ex = VGroup(T("Worked example (illustration)", size=22, color=GOLD, weight=BOLD),
                    Tex_(r"\gamma'=10.2,\ \gamma_w=9.81:\ i_c = 10.2/9.81 = 1.04", size=30),
                    Tex_(r"z=3\,\mathrm{m},\ i=0.5:\ \sigma'_v=(10.2-4.9)(3)\approx 16\,\mathrm{kPa}", size=30),
                    Tex_(r"\text{vs } 31\,\mathrm{kPa} \text{ with no flow: friction roughly halved}", size=28, color=MUTED))
        ex.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([2.6, -0.6, 0])
        self.play(FadeOut(bx))
        self.say("Let's make it concrete. With gamma prime of ten point two, i c is one point zero four. At three "
                 'metres down, a gradient of zero point five gives about sixteen kilopascals instead of '
                 'thirty-one. The inner skirt friction is roughly halved!', FadeIn(ex))
        self.tag("thesis")
        self.say('Back to the thesis. Its point is simply this: in sand, suction helps installation twice. Once by '
                 'pushing, and once by weakening the soil it has to push through. Clever, right? But notice: the '
                 'thesis itself only studies the caisson after installation, wished in place, and only in '
                 "clay-like soil. We'll come back to that in the limitations.")
        self.clear_stage()
        self.board("Effective stress with upward flow", [
            (r"\sigma_v = \gamma_{\text{sat}}\,z",
             "At depth z, the total vertical stress is the weight of saturated soil above: gamma sat, times z."),
            (r"u = \gamma_w z + i\,\gamma_w z",
             "With water flowing upward, the pore pressure is the hydrostatic part, plus an extra head of i times z."),
            (r"\sigma'_v = \sigma_v - u = (\gamma_{\text{sat}} - \gamma_w)\,z - i\,\gamma_w z",
             "Effective stress is total stress, minus pore pressure."),
            (r"\sigma'_v = (\gamma' - i\,\gamma_w)\,z",
             "And gamma sat minus gamma w is just the submerged unit weight, gamma prime."),
            (r"\sigma'_v = 0 \iff i_c = \frac{\gamma'}{\gamma_w}",
             "Set it to zero, and out pops the critical gradient. Beyond it, the grains carry nothing at all."),
        ], intro="Right, let's derive the key result on the board, step by step.")
        self.board("Worked example: looser sand", given=[r"\gamma' = 8.5\ \mathrm{kN/m^3},\ \ i = 0.6,\ \ z = 4\ \mathrm{m}"],
                   find=r"i_c\ \text{and}\ \sigma'_v", steps=[
            (r"i_c = \frac{8.5}{9.81} = 0.87", "The critical gradient is 8.5 over 9.81, which is 0.87."),
            (r"\sigma'_v = (8.5 - 0.6 \times 9.81)(4) \approx 10.5\ \mathrm{kPa}",
             "With i equal to 0.6, the effective stress at 4 metres is about 10.5 kilopascals."),
            (r"\text{vs } 8.5 \times 4 = 34\ \mathrm{kPa}\ \text{with no flow}",
             "Without any flow, it would be 34. So the flow has taken away about 70 percent of it."),
        ], kind="illustration")
        self.check("Water flows upward at i = 0.5 through sand with gamma prime = 10 kN per cubic metre. Has the sand "
                   "reached the critical gradient?",
                   options=["Yes", "No"], correct=1,
                   explanation=["The critical gradient is 10 over 9.81, about 1.02. So 0.5 is only about half of it.",
                                "The effective stress is roughly halved, but not zero, so the sand still has some "
                                "strength."])
        self.matters('Inside a real caisson in sand, this effect is used on purpose: the upward seepage halves the '
                     'friction on the inner skirt, so the caisson goes in more easily. But push too hard, and the sand '
                     'boils, piping starts, and installation stops. So engineers have to control the suction '
                     'carefully.')
        self.recap(["Effective stress, sigma prime, equals sigma minus u. It's what the grains carry.",
                    'Upward flow reduces it: gamma prime minus i gamma w, times z.',
                    'At the critical gradient, about one, the sand loses all strength.'],
                   next_up='So, out of all the foundation types, why does the thesis bet on suction caissons for offshore '
                           'wind?')


# =====================================================================================
class S05_WhyCaissons(C1Base):
    SECTION = "1.1 Why caissons suit offshore wind"

    def construct(self):
        self.hook('Out of every possible foundation, why bet on a steel bucket?',
                  ["Let's play devil's advocate.",
                   'Out of every foundation you could choose, why would anyone bet on a steel bucket?',
                   'The thesis gives four reasons. See if you can guess them before they appear.'])
        self.section("Section 5", "Why suction caissons suit offshore wind", "four reasons from the thesis")
        self.objectives([
            "List the four reasons the thesis gives for using suction caissons.",
            "Explain why installation speed matters so much offshore.",
        ])
        self.definition("Weather window",
                        "A stretch of time when the wind and waves are calm enough for an installation vessel to "
                        "work safely at sea.")
        self.tag("thesis")
        icons = []
        # 1 turbines larger
        t_small, r_small = turbine(hub=(0, 0.4), tower_base=(0, -0.6), rotor_r=0.35)
        t_big, r_big = turbine(hub=(0.9, 0.8), tower_base=(0.9, -0.6), rotor_r=0.7)
        i1 = VGroup(t_small, r_small, t_big, r_big)
        # 2 deeper water
        i2 = VGroup(Rectangle(width=1.6, height=1.2, fill_color=SEA, fill_opacity=0.6, stroke_width=0),
                    DoubleArrow(UP * 0.6, DOWN * 0.6, buff=0, color=WATER, stroke_width=3, tip_length=0.12))
        # 3 hours vs days
        i3 = VGroup(Rectangle(width=0.4, height=0.3, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                    Rectangle(width=1.8, height=0.3, fill_color=RED, fill_opacity=1, stroke_width=0)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        # 4 noise
        i4 = VGroup(*[Arc(radius=0.2 + 0.2 * k, start_angle=-PI / 4, angle=PI / 2, color=MUTED, stroke_width=3) for k in range(3)])
        texts = [
            "**Turbines keep getting larger**, which pushes monopiles towards uneconomic sizes.",
            "As farms move into **deeper water**, installing monopiles can cost more than installing caissons.",
            "A caisson foundation can be installed in **a few hours, in one operation**, with cheaper equipment. "
            "A monopile needs several operations over days, and weather delays make it worse (Byrne et al. 2000).",
            "Installation is **quiet**. Some countries, such as Germany, limit underwater noise; pile driving needs "
            "expensive noise-reduction equipment, while suction installation stays below the limits.",
        ]
        rows = VGroup()
        for ic, tx in zip([i1, i2, i3, i4], texts):
            ic = ic.copy()
            ic.scale_to_fit_height(0.9) if ic.height > 0.9 else None
            box = VGroup(ic).set_width(1.6) if ic.width > 1.6 else VGroup(ic)
            p = para(tx, width_chars=70, size=23)
            rows.add(VGroup(box, p).arrange(RIGHT, buff=0.5))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        if rows.height > 5.0:
            rows.scale_to_fit_height(5.0)
        rows.move_to(UP * 0.1)
        narr = [
            "Why do suction caissons suit offshore wind? The thesis gives four reasons. First: turbines keep getting "
            "larger, and as we saw, this pushes monopiles towards uneconomic sizes.",
            "Second: as wind farms move into deeper water, installing monopiles can cost more than installing caissons, "
            "because the monopile must grow with both the turbine and the water depth.",
            "Third: a caisson-based foundation can be deployed and installed within a few hours, in a single operation, "
            "with cheaper equipment. A monopile needs several operations that can take days, and weather delays can "
            "make this worse, as Byrne and others noted in 2000.",
            "Fourth: installation is quiet. Some countries, such as Germany, limit the underwater noise allowed during "
            "installation, to protect marine mammals. Pile driving needs expensive, specialised noise-reduction "
            "equipment, which may make monopiles less economical, while suction installation stays below the limits.",
        ]
        for r, n in zip(rows, narr):
            self.say(n, FadeIn(r, shift=RIGHT * 0.3), run_time=1.0)
        self.why("Why does 'a few hours in one operation' matter so much offshore?",
                 ["Offshore work needs **weather windows**: periods of calm sea when the vessel can safely work.",
                  "An installation vessel costs a great deal **per day**, whether it is working or waiting.",
                  "A job that fits inside **one short window** avoids waiting days for the next one.",
                  "Hammering a pile takes several stages; any of them can be stopped by weather. **Fewer, shorter steps "
                  "= less exposure to delay.**"])
        self.clear_stage()
        self.check("Which of these is NOT one of the thesis's four reasons for suction caissons?",
                   options=["Turbines keep growing", "Deeper water", "Quick, quiet installation",
                            "They never need a site survey"], correct=3,
                   explanation=["Every foundation needs a site survey. The four reasons are growing turbines, deeper "
                                "water, fast installation in one operation, and quiet installation."])
        self.matters('Offshore, every hour of installation needs a calm weather window and an expensive vessel. A '
                     'foundation that goes in fast, quietly and in one operation can save a project days at sea, '
                     'across hundreds of turbines.')
        self.recap(['Suction caissons install fast, with no pile hammer.',
                    "They're quiet, and easy to remove.",
                    'Speed matters most offshore, because calm weather windows are short.'],
                   next_up="But there's a big problem with designing them. Why can't we just use the best computer model for "
                           'every foundation?')
