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
        self.say("Welcome. This is the first lecture of Part One: Stephen Suryasentana's 2018 Oxford "
                 "doctoral thesis on time-critical design methods for suction caisson foundations. "
                 "The work was supervised by Byron Byrne, Harvey Burd and Avi Shonberg, and supported by "
                 "a scholarship from Ørsted, which was called DONG Energy at the time.")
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
        self.say("Before we start, here is how this lecture works. The captions at the bottom are the "
                 "narration. You can pause at any moment, and I recommend you do, especially at the "
                 "derivations.", FadeIn(rows[0], shift=RIGHT * 0.2))
        self.say("Whenever something happens, we will not just accept it. I will put up a card that "
                 "asks: but why? or: but how? You get a few seconds to think, then the reasoning appears "
                 "one step at a time. Try to answer before it does. That is where the real learning is.")
        self.say("Labels tell you who is speaking. Blue means the statement is from the thesis. Purple "
                 "means standard textbook background that I add so you can follow, for example soil "
                 "mechanics or finite elements.", FadeIn(rows[1], shift=RIGHT * 0.2))
        self.say("Gold means a number worked out here from the thesis's own data, and orange means an "
                 "illustration with made-up numbers, used only to show how a formula behaves.")
        self.say("And the four coloured boxes match the four boxes of the study guide: in plain words, "
                 "why it works, worked example, and watch out.", FadeIn(rows[2], shift=RIGHT * 0.2))
        self.clear_stage()

        # ---------------- the thesis in brief
        self.header("The thesis in brief")
        self.tag("thesis")
        scene = sea_and_seabed(sea_top=2.2, seabed=-0.6, bottom=-2.6)
        jk = jacket(base_y=-0.6, top_y=2.6, half_base=1.6, half_top=0.6, caisson_D=0.9, caisson_L=0.7)
        jk.shift(LEFT * 3.5)
        self.play(FadeIn(scene), Create(jk), run_time=2)
        self.say("Here is the whole thesis in one paragraph. A suction caisson is a steel upside-down "
                 "bucket: a short, wide cylinder called the skirt, closed at the top by a lid. It is sunk "
                 "into the seabed by pumping water out from under the lid, and it can be removed by "
                 "pumping water back in.")
        self.say("Several caissons under a steel jacket frame can support an offshore wind turbine. A wind "
                 "farm needs hundreds of such foundations, and choosing the best size for each one, and "
                 "the best layout for the farm, means checking a very large number of candidate designs.")
        # fast vs slow
        fe = Square(side_length=1.6, color=RED).move_to(RIGHT * 2.0 + UP * 0.8)
        mesh = VGroup(*[Line(fe.get_left() + RIGHT * 0.2 * i + UP * 0.8, fe.get_left() + RIGHT * 0.2 * i + DOWN * 0.8,
                             stroke_width=1, color=RED) for i in range(1, 8)],
                      *[Line(fe.get_bottom() + UP * 0.2 * i + LEFT * 0.8, fe.get_bottom() + UP * 0.2 * i + RIGHT * 0.8,
                             stroke_width=1, color=RED) for i in range(1, 8)])
        fe_l = T("3DFE: accurate, but hours per run", size=22, color=RED).next_to(fe, DOWN)
        self.play(Create(fe), Create(mesh), FadeIn(fe_l))
        self.say("The most accurate tool for a single check is three-dimensional finite element analysis, "
                 "3DFE for short. But it is far too slow to run thousands of times. The fast traditional "
                 "methods, meanwhile, are accurate only for the idealised soils and loads they were built for.")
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
        self.say("The thesis closes this gap with oxCaisson, a family of fast spring models, also called "
                 "Winkler models, of a suction caisson. The caisson becomes a vertical line of thin rigid "
                 "slices. Each slice is held by soil springs, and one more set of springs acts at the base.",
                 LaggedStart(*[FadeIn(s) for s in slices], lag_ratio=0.15),
                 LaggedStart(*[Create(s) for s in [*sp_l, *sp_r, base_sp]], lag_ratio=0.05),
                 FadeIn(ox_l), run_time=3.5)
        arrow = CurvedArrow(fe.get_top() + UP * 0.1, slices.get_top() + UP * 0.1 + LEFT * 0.2, angle=-PI / 3,
                            color=GOLD)
        cal = T("calibrate", size=22, color=GOLD).next_to(arrow, UP, buff=0.05)
        self.say("The equations of the whole model are derived by the principle of virtual work, in "
                 "Chapter 2. The springs are then tuned, step by step, so that the fast model reproduces "
                 "slow 3DFE analyses of the same problem.", Create(arrow), FadeIn(cal))
        self.say("The result runs in seconds and gives nearly the same answers as 3DFE. So hundreds of "
                 "offshore wind foundations can be designed and optimised quickly. That one sentence is "
                 "the entire motivation of the thesis.")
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
        self.say("Each later model adds one layer of realism. First, oxCaisson-LE, for linear elastic soil. "
                 "Then soil whose stiffness changes with depth, then a flexible skirt.",
                 LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in steps[:3]], lag_ratio=0.4), run_time=3)
        self.say("Then oxCaisson-NLE, for small-strain non-linear elastic soil. And finally oxCaisson-LEPP, "
                 "for linear elastic, perfectly plastic soil, whose springs have yield surfaces.",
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
        self.say("On the right is why the family grows in this order. Every foundation must pass three "
                 "checks, the limit states. They sit on different parts of the load versus displacement "
                 "curve.", Create(ax), FadeIn(xl), FadeIn(yl), Create(curve), run_time=2.5)
        self.say("The fatigue limit state, FLS, lives on the first straight part: millions of small loads, "
                 "where the soil is almost elastic and stiffness is what matters.", Create(z1), FadeIn(l1))
        self.say("The serviceability limit state, SLS, lives where the curve bends: larger working loads, "
                 "where displacement and tilt must stay within limits.", Create(z2), FadeIn(l2))
        self.say("And the ultimate limit state, ULS, is where the curve flattens at the capacity: failure "
                 "under the extreme storm.", Create(z3), FadeIn(l3))
        lnk = VGroup(
            Arrow(steps[0].get_right(), l1.get_left(), buff=0.1, color=ACCENT, stroke_width=3),
            Arrow(steps[3].get_right(), l2.get_left(), buff=0.1, color=GREEN, stroke_width=3),
            Arrow(steps[4].get_right(), l3.get_left(), buff=0.1, color=GOLD, stroke_width=3))
        self.say("A linear elastic model can only address FLS. A non-linear elastic model reaches SLS. Only "
                 "an elasto-plastic model with yield surfaces can address ULS. So only the last member of "
                 "the family, oxCaisson-LEPP, can check all three.", LaggedStart(*[GrowArrow(a) for a in lnk],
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
        self.say("Here is the reading map. Chapter 2 is the foundation for everything: every later model "
                 "is just a choice of springs inside its framework. So Chapter 2 is the one to study most "
                 "carefully.")
        el = VGroup(ar(n2, n3, ACCENT), n3, ar(n3, n4, ACCENT), n4, ar(n4, n5, ACCENT), n5, ar(n5, n6, GREEN), n6)
        self.say("From Chapter 3 two lines of development branch out. The elastic line runs from Chapter 3, "
                 "homogeneous soil, to Chapter 4, stiffness varying with depth, and Chapter 5, the flexible "
                 "skirt, and then to Chapter 6, the non-linear elastic springs.",
                 LaggedStart(*[FadeIn(m) for m in el], lag_ratio=0.25), run_time=3.5)
        pl = VGroup(ar(n2, n7, GOLD), n7, ar(n7, n8, GOLD), n8, ar(n8, n9, GOLD), n9)
        self.say("The plastic line runs from Chapter 7, computing failure envelopes, to Chapter 8, fitting "
                 "convex formulas to them, and Chapter 9, the yield surfaces of oxCaisson-LEPP.",
                 LaggedStart(*[FadeIn(m) for m in pl], lag_ratio=0.25), run_time=3)
        jn = VGroup(ar(n6, n10, GREEN), ar(n9, n10, GOLD), n10, n11, nA)
        self.say("Chapter 10 brings the two lines together in a design optimisation: oxCaisson-NLE does the "
                 "serviceability check and oxCaisson-LEPP the ultimate check. Chapter 11 sums up, and the "
                 "Appendix supports Chapters 4, 6, 9 and 10 with derivations.",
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
        self.say("Chapter 1 has no numbered equations. It explains the gap between slow accurate methods and "
                 "fast rough ones, introduces oxCaisson, and sets up the vocabulary for the rest of the thesis.")
        for i, item in enumerate(b):
            txt = ["First, what a suction caisson is and how it is installed.",
                   "Second, the three limit states that every foundation must pass.",
                   "Third, the three existing families of design method, and the weakness of each.",
                   "Fourth, the answer of the thesis: oxCaisson, calibrated against 3DFE.",
                   "Fifth, how the family is organised over Chapters 3 to 9.",
                   "And sixth, the limitations the author states honestly, plus the notation used everywhere "
                   "after this."][i]
            self.say(txt, FadeIn(item, shift=RIGHT * 0.2), run_time=0.8)
        self.say("Along the way I will add the background you need: a little wind-energy physics, effective "
                 "stress and seepage, the idea of a yield surface, the basics of finite elements, and the "
                 "beam on springs. Let us begin.")
        self.clear_stage()


# =====================================================================================
class S01_OffshoreWind(C1Base):
    SECTION = "1.1 Why offshore wind"

    def construct(self):
        self.section("Section 1", "Why offshore wind?", "onshore vs offshore, the cost story, and why turbines grow")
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
        self.say("Wind power uses wind turbines to turn the energy of moving air into electricity. Turbines are "
                 "normally grouped into wind farms, and a farm can be built on land, onshore, or at sea, offshore.")
        p1 = bullets(["cheaper to build", "cheaper to maintain"], size=22, bullet_color=GREEN).move_to(land).shift(RIGHT * 1.2)
        p2 = bullets(["less visual impact", "steadier, stronger wind"], size=22, bullet_color=GREEN).move_to(sea).shift(RIGHT * 1.0)
        self.say("Onshore farms are cheaper to build and to maintain. Offshore farms have less visual impact, "
                 "and the wind at sea is steadier and stronger, because there are no hills, trees or buildings "
                 "to slow it down.", FadeIn(p1), FadeIn(p2))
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
        self.say("This is the standard wind-power formula, background rather than thesis. The rotor can only "
                 "capture a fraction C p of the power in the wind. Even an ideal rotor cannot exceed sixteen "
                 "twenty-sevenths, about fifty-nine percent, the Betz limit, because the air must keep moving "
                 "to leave the rotor.", LaggedStart(*[FadeIn(l) for l in lbls], lag_ratio=0.3),
                 LaggedStart(*[GrowArrow(a) for a in ars], lag_ratio=0.3), run_time=3)
        # rotor doubling
        self.play(FadeOut(lbls), FadeOut(ars))
        c1 = Circle(radius=0.6, color=GOLD, fill_opacity=0.25).move_to([-3, -1.0, 0])
        c2 = Circle(radius=1.2, color=GOLD, fill_opacity=0.25).move_to([2, -1.0, 0])
        d1 = DoubleArrow(c1.get_left(), c1.get_right(), buff=0, color=INK, stroke_width=2, tip_length=0.12)
        d2 = DoubleArrow(c2.get_left(), c2.get_right(), buff=0, color=INK, stroke_width=2, tip_length=0.15)
        t1 = T("D", size=24).next_to(d1, UP, buff=0.05)
        t2 = T("2D", size=24).next_to(d2, UP, buff=0.05)
        self.say("Now the swept area. A equals pi D squared over four, so the area, and therefore the power, "
                 "grows with the square of the rotor diameter.", GrowFromCenter(c1), GrowFromCenter(c2),
                 FadeIn(d1), FadeIn(d2), FadeIn(t1), FadeIn(t2))
        copies = VGroup(*[c1.copy() for _ in range(4)])
        targets = [c2.get_center() + v * 0.6 for v in (UL * 0.72, UR * 0.72, DL * 0.72, DR * 0.72)]
        self.say("Double the diameter, and four of the small discs fit inside the big one. Four times the power "
                 "from one tower, one foundation and one installation.",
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
        self.say("Offshore wind became cheap quickly. In 2012 the UK government set a target to cut the cost of "
                 "offshore wind power by a third, to one hundred pounds per megawatt hour by 2020.",
                 FadeIn(bars[1], shift=UP * 0.3))
        self.say("By 2016, four years early, the average cost had already fallen to ninety-seven pounds per "
                 "megawatt hour, according to ORE Catapult in 2017.", FadeIn(bars[2], shift=UP * 0.3))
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
        self.say("Let us check what that means. Down by a third to one hundred means the starting point was "
                 "about one hundred and fifty, because two thirds of one fifty is one hundred.",
                 FadeIn(bars[0], shift=UP * 0.3), Create(exr), FadeIn(ex[0]), Write(ex[1]), FadeIn(ex[2]))
        self.say("And ninety-seven over one fifty is zero point six five. So the cost had fallen by about thirty "
                 "five percent, a little more than the one-third target, four years ahead of schedule.",
                 Write(ex[3]), FadeIn(ex[4]), FadeIn(ex[5]))
        self.tag("thesis")
        self.say("The fall in cost came mainly from economies of scale: bigger turbines and larger projects. "
                 "Fewer, bigger turbines produce the same power, so there are fewer foundations to install and "
                 "fewer machines to maintain for the same energy output.")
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
        self.say("There is a catch. A bigger rotor on a taller tower also pushes harder, with a longer lever arm. "
                 "The wind pushes on the rotor with a force called the thrust, T.", GrowArrow(thrust), FadeIn(tl))
        self.say("At the seabed, that thrust acting at height h above it gives an overturning moment, M equals T "
                 "times h. The foundation has to resist this moment.", GrowFromCenter(h), FadeIn(hl),
                 Create(mom), Write(ml))
        eqs = VGroup(
            Tex_(r"T = \tfrac12\,\rho\,A\,v^2\,C_T \;\propto\; D^2", size=34),
            Tex_(r"h \;\text{grows with}\; D", size=34),
            Tex_(r"M = T\,h \;\propto\; D^3\ \ (\text{roughly})", size=34, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.3, 1.6, 0])
        self.say("Thrust is also proportional to the swept area, so to D squared. The hub must sit higher to "
                 "clear the waves with longer blades, so h grows with D too. Put together, the moment grows "
                 "roughly with D cubed. Power grows with D squared, but the moment grows faster.",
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
        self.say("To feel the size, take a modern fifteen megawatt class rotor, about two hundred and twenty "
                 "metres across, at about eleven metres per second, with a thrust coefficient of about zero "
                 "point eight. The swept area is about thirty-eight thousand square metres.",
                 FadeIn(ill[0]), Write(ill[1]), Write(ill[2]))
        self.say("The thrust is then about two point three meganewtons. Acting about one hundred and fifty "
                 "metres above the seabed, that is an overturning moment of around three hundred and forty "
                 "meganewton metres, before we even add the waves. That is what the foundation must carry.",
                 Write(ill[3]), Write(ill[4]))
        self.wait(1)
        self.clear_stage()


# =====================================================================================
class S02_Foundations(C1Base):
    SECTION = "1.1 Foundation options"

    def construct(self):
        self.section("Section 2", "How do you hold a turbine up at sea?", "monopiles, jackets on suction caissons, and the alternatives")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=1.2, seabed=-0.8, bottom=-2.6)
        self.play(FadeIn(sb))
        mp = monopile(top=(-4.5, 1.8), seabed=-0.8, embed=1.5, d=0.45)
        mpl = T("monopile", size=24, color=GOLD, weight=BOLD).move_to([-4.5, 2.4, 0])
        self.say("Most offshore wind turbines stand on monopiles, according to WindEurope in 2017. A monopile is a "
                 "single large-diameter steel tube, driven, that is hammered, or drilled into the seabed. It "
                 "carries the loads into the soil.", FadeIn(mp, shift=DOWN * 0.5), FadeIn(mpl))
        bend = VGroup(*[Arrow([-5.6, -0.8 - 0.3 * i, 0], [-4.75, -0.8 - 0.3 * i, 0], buff=0, stroke_width=3,
                              color=RED, max_tip_length_to_length_ratio=0.3) for i in range(1, 5)])
        bend2 = VGroup(*[Arrow([-3.4, -0.8 - 0.3 * i, 0], [-4.25, -0.8 - 0.3 * i, 0], buff=0, stroke_width=3,
                               color=RED, max_tip_length_to_length_ratio=0.3) for i in range(1, 5)])
        self.say("A monopile resists the whole overturning moment by bending, and by pushing sideways on the soil "
                 "along its embedded length.", FadeIn(bend), FadeIn(bend2))
        dl = DoubleArrow([-2.9, 1.2, 0], [-2.9, -0.8, 0], buff=0, color=WATER, stroke_width=2, tip_length=0.12)
        dll = T("> 40 m deep", size=20, color=WATER).next_to(dl, RIGHT, buff=0.1)
        self.say("As turbines grow, and as water gets deeper, more than about forty metres, monopiles become "
                 "uneconomically large.", GrowFromCenter(dl), FadeIn(dll))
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
        self.say("The alternative studied in this thesis is a multi-legged steel frame, a jacket, standing on "
                 "suction caissons. This is thesis Figure 1.1.")
        info = VGroup(
            T("Borkum Riffgrund 1, 2014", size=24, color=GOLD, weight=BOLD),
            T("first 'suction bucket jacket' for offshore wind", size=20),
            T("installed by Ørsted (then DONG Energy)", size=20, color=MUTED),
            T("three-legged jacket on suction caissons", size=20, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-4.3, 2.4, 0])
        self.say("Ørsted, then called DONG Energy, installed the first suction bucket jacket for offshore wind in "
                 "2014, at the Borkum Riffgrund 1 wind farm, thesis Figure 1.2. It was a three-legged jacket on "
                 "suction caissons.", FadeIn(info, shift=LEFT * 0.2))
        self.say("The oil and gas industry had used suction caissons for many years, mainly to anchor offshore "
                 "structures, for example Bye and others in 1995, Byrne and Houlsby in 2003, and Houlsby, Ibsen "
                 "and Byrne in 2005. But this was a first for offshore wind.")
        self.play(FadeOut(info))
        self.tag("background")
        thrust = Arrow([-3.2, 3.0, 0], [-0.8, 3.0, 0], buff=0, color=RED, stroke_width=7)
        self.say("Now, why can several small feet beat one big pile? Watch what the frame does with the wind "
                 "thrust.", GrowArrow(thrust))
        up = Arrow([-1.7, -2.4, 0], [-1.7, -1.4, 0], buff=0, color=GREEN, stroke_width=7)
        dn = Arrow([1.7, -1.3, 0], [1.7, -2.3, 0], buff=0, color=RED, stroke_width=7)
        ul = T("pull", size=24, color=GREEN, weight=BOLD).next_to(up, LEFT, buff=0.1)
        dnl = T("push", size=24, color=RED, weight=BOLD).next_to(dn, RIGHT, buff=0.1)
        self.play(Rotate(VGroup(jk, tw, rot), angle=-0.03, about_point=[1.7, -1.2, 0]), run_time=0.8)
        self.play(Rotate(VGroup(jk, tw, rot), angle=0.03, about_point=[1.7, -1.2, 0]), run_time=0.8)
        self.say("The jacket turns most of the overturning moment into a push-pull pair of vertical loads on its "
                 "feet. The downwind leg is pushed down, the upwind leg is pulled up. A wide frame has a long "
                 "lever arm between its feet, so the vertical forces needed are modest.",
                 GrowArrow(up), GrowArrow(dn), FadeIn(ul), FadeIn(dnl))
        eq = VGroup(Tex_(r"M \approx \Delta V \cdot s", size=40, color=GOLD),
                    Tex_(r"\Rightarrow\ \Delta V \approx \frac{M}{s}", size=40, color=GOLD)).arrange(DOWN, buff=0.2)
        eq.move_to([4.7, 1.6, 0])
        s_ar = DoubleArrow([-1.7, -0.6, 0], [1.7, -0.6, 0], buff=0, color=MUTED, stroke_width=2, tip_length=0.12)
        s_l = T("s", size=24, color=MUTED).next_to(s_ar, UP, buff=0.05)
        self.say("With two legs a distance s apart, the moment is balanced by a couple: M is about delta V times s, "
                 "so delta V is about M over s. The wider the frame, the smaller the push and pull.",
                 GrowFromCenter(s_ar), FadeIn(s_l), Write(eq))
        ill = VGroup(T("Illustration", size=20, color=ORANGE, weight=BOLD),
                     Tex_(r"M = 340\,\mathrm{MN\,m},\ s = 30\,\mathrm{m}", size=28),
                     Tex_(r"\Delta V \approx 340/30 \approx 11\,\mathrm{MN}", size=28)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ill.next_to(eq, DOWN, buff=0.4)
        self.say("With our illustrative three hundred and forty meganewton metres and legs thirty metres apart, "
                 "each foot sees roughly eleven meganewtons of push or pull: large, but a vertical load, which "
                 "a wide caisson carries efficiently.", FadeIn(ill))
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
        self.say("Other foundation options exist. Gravity-based foundations are heavy bases that rely on their own "
                 "weight. Piled jackets are jackets pinned to the seabed by piles. And floating foundations are "
                 "moored rather than fixed.", LaggedStart(*[FadeIn(VGroup(m_, l)) for (m_, _), l in zip(items, labs)],
                                                           lag_ratio=0.3), run_time=4)
        self.say("Which one is chosen depends on many factors, such as water depth, soil conditions and turbine "
                 "size. This thesis is about the caisson feet of the fourth option.",
                 Indicate(labs[3], color=GOLD, scale_factor=1.3))
        self.wait(1)
        self.clear_stage()


# =====================================================================================
class S03_Caisson(C1Base):
    SECTION = "1.1 The suction caisson"

    def construct(self):
        self.section("Section 3", "What a suction caisson is, and how it goes in",
                     "skirt, lid, soil plug, and installation by suction")
        self.tag("thesis")
        sb = sea_and_seabed(sea_top=2.6, seabed=-0.4, bottom=-2.6)
        cs = caisson_section(D=3.2, L=1.8, t=0.08, lid=0.16, top_y=1.4 + 0.2, plug=False)
        self.play(FadeIn(sb), FadeIn(cs))
        lid_l = T("lid", size=24, color=STEEL).next_to(cs[0], UP, buff=0.12)
        sk_l = T("skirt", size=24, color=STEEL).next_to(cs[1], LEFT, buff=0.15)
        self.say("A suction caisson is also called a suction bucket, a bucket foundation or a skirted foundation. "
                 "It is a circular steel upside-down bucket. The thin cylindrical wall is the skirt, and the top "
                 "plate is the lid.", FadeIn(lid_l), FadeIn(sk_l))
        Dar = DoubleArrow(cs[1].get_left() + UP * 1.3, cs[2].get_right() + UP * 1.3, buff=0, color=MUTED, stroke_width=2,
                          tip_length=0.12)
        Dl = T("diameter D", size=20, color=MUTED).next_to(Dar, UP, buff=0.05)
        Lar = DoubleArrow(cs[2].get_right() + RIGHT * 0.3 + UP * 0.9, cs[2].get_right() + RIGHT * 0.3 + DOWN * 0.9,
                          buff=0, color=MUTED, stroke_width=2, tip_length=0.12)
        Ll = T("skirt length L", size=20, color=MUTED).next_to(Lar, RIGHT, buff=0.1)
        self.say("Two numbers describe its size: the diameter D and the skirt length L. Suction caissons are short "
                 "and wide: L over D is typically below about one, very different from a slender pile.",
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
        self.say("Its key advantage over a monopile is the way it is installed, thesis Figure 1.3. Step one: it "
                 "first sinks partway into the seabed under its own weight.",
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
        self.say("Now the skirt tip has cut into the soil and sealed itself. The water inside the bucket, between "
                 "the lid and the soil plug, is trapped. It cannot escape around the tip.")
        st2 = show_step(2, "Pump water out: suction")
        pump = VGroup(Rectangle(width=0.4, height=0.5, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                      T("pump", size=16, color=BG)).arrange(ORIGIN)
        pump.next_to(cs[0], UP, buff=0.0).shift(RIGHT * 0.9)
        self.play(ReplacementTransform(st1, st2), FadeIn(pump))
        out = VGroup(*[Arrow(pump.get_top(), pump.get_top() + UP * 0.6 + RIGHT * 0.3 * k, buff=0, color=WATER,
                             stroke_width=3) for k in (-1, 0, 1)])
        self.say("Step two: pumps remove the water trapped under the lid. The pressure inside drops below the "
                 "pressure outside, and this pressure difference pushes the caisson the rest of the way down.",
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
        self.say("Here is the lid as a free body. Before pumping, the outside pressure on top, gamma w h, equals "
                 "the inside pressure underneath. Net force: zero.")
        bot_short = VGroup(*[Arrow(DOWN * 0.35, ORIGIN, buff=0, color=WATER, stroke_width=4).next_to(lid, DOWN, buff=0).shift(RIGHT * x)
                             for x in np.linspace(-1.7, 1.7, 7)])
        pl2b = Tex_(r"p_{\text{in}} = \gamma_w h - s", size=32, color=RED).next_to(bot_short, DOWN, buff=0.1)
        self.say("After pumping, the inside pressure is lower by the suction s. The arrows underneath shrink. The "
                 "difference, s, acts on the whole lid area.", Transform(bot_ar, bot_short), Transform(pl2, pl2b))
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
        self.say("Let us put in numbers. Take a caisson eight metres in diameter and a suction of one hundred "
                 "kilopascals. The lid area is pi times eight squared over four: fifty point three square metres.",
                 FadeIn(ex[0]), Write(ex[1]), Write(ex[2]))
        self.say("The extra downward force is one hundred times fifty point three, about five thousand and thirty "
                 "kilonewtons. That is about the weight of five hundred and ten tonnes, and it comes from a pump, "
                 "not from ballast or a pile hammer.", Write(ex[3]), Write(ex[4]))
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
        self.say("Step three, in sand: the suction also drives water to seep up through the soil inside the "
                 "caisson: down outside the skirt, round the tip, and up through the plug.",
                 Create(flow), FadeIn(flow_tips), run_time=3)
        tipr = VGroup(*[Arrow(DOWN * 0.5, ORIGIN, buff=0, color=RED, stroke_width=5).move_to(cs[k].get_bottom() + DOWN * 0.3)
                        for k in (1, 2)])
        self.say("This seepage lowers the resistance at the skirt tip and along the inner skirt wall, which helps "
                 "installation: Houlsby and Byrne, 2005.", FadeIn(tipr))
        self.play(tipr.animate.scale(0.4), run_time=1.5)
        st4 = T("4  Pump water back in: removal", size=24, weight=BOLD).to_corner(UL, buff=0.7).shift(DOWN * 0.3)
        self.play(ReplacementTransform(st3, st4), FadeOut(flow), FadeOut(flow_tips), FadeOut(tipr))
        upa = VGroup(*[Arrow(DOWN * 0.1, UP * 0.6, buff=0, color=GREEN, stroke_width=5).move_to(cs[0].get_top() + UP * 0.45 + RIGHT * x)
                       for x in (-1.2, -0.4, 0.4, 1.2)])
        self.say("Step four: pumping water back in reverses the process. Overpressure under the lid pushes the "
                 "caisson out. So removing, or decommissioning, the caisson at the end of its life is easy, which "
                 "is a real environmental and cost advantage.", LaggedStart(*[GrowArrow(a) for a in upa], lag_ratio=0.15))
        self.play(VGroup(cs, upa).animate.shift(UP * 1.2), run_time=2)
        self.wait(1)
        self.clear_stage()


# =====================================================================================
class S04_EffectiveStress(C1Base):
    SECTION = "1.1 Effective stress and seepage"

    def construct(self):
        self.section("Section 4", "Background: why upward seepage weakens sand",
                     "Terzaghi's effective stress, seepage force, and piping")
        self.tag("background")
        title = self.stage_title("The principle of effective stress (Terzaghi)")
        self.play(FadeIn(title))
        grains = grain_column(n_cols=6, n_rows=7, r=0.22, origin=np.array([-5.6, 1.7, 0]))
        water = Rectangle(width=grains.width + 0.2, height=grains.height + 0.2, fill_color=WATER, fill_opacity=0.35,
                          stroke_width=1, stroke_color=WATER).move_to(grains)
        self.play(FadeIn(water), LaggedStart(*[GrowFromCenter(g) for g in grains], lag_ratio=0.02), run_time=2)
        self.say("Soil is a skeleton of solid grains with water in the pores between them. When a load acts on the "
                 "soil, part of it is carried by the grains pressing on each other at their contacts, and part by "
                 "the pressure of the pore water.")
        eq = Tex_(r"\sigma'", r"=", r"\sigma", r"-", r"u", size=72).move_to([2.6, 1.3, 0])
        self.play(Write(eq))
        labs = VGroup(T("effective stress", size=22, color=GOLD).next_to(eq[0], DOWN, buff=0.6).shift(LEFT * 0.6),
                      T("total stress", size=22, color=INK).next_to(eq[2], DOWN, buff=1.05),
                      T("pore water pressure", size=22, color=WATER).next_to(eq[4], DOWN, buff=0.6).shift(RIGHT * 1.0))
        self.play(eq[0].animate.set_color(GOLD), eq[4].animate.set_color(WATER), FadeIn(labs))
        self.say("Terzaghi's principle: the effective stress, sigma prime, is the total stress minus the pore water "
                 "pressure. The effective stress is the part carried through the grain contacts.")
        self.say("And here is the crucial fact: the strength and stiffness of soil depend on the effective stress, "
                 "not on the total stress. Friction between grains needs grains pressed together. Water pressure "
                 "presses equally on all sides of a grain, so it does not press grains against each other.")
        fr = Tex_(r"\tau_{\max} = \sigma' \tan\delta", size=48, color=GREEN).move_to([2.6, -1.3, 0])
        frl = T("friction on a wall: proportional to effective stress", size=20, color=MUTED).next_to(fr, DOWN, buff=0.15)
        self.say("For example, the friction that sand can develop on a steel wall is the effective normal stress "
                 "times tan delta, where delta is the interface friction angle. Halve sigma prime and you halve "
                 "the friction.", Write(fr), FadeIn(frl))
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
        self.say("Under still water, the effective stress grows with depth. Each metre of soil adds its buoyant unit "
                 "weight, gamma prime, which is the saturated unit weight minus the unit weight of water, because "
                 "the water buoys the grains up.", Write(eqs[0]), Write(eqs[1]))
        self.say("For a typical sand, gamma sat is about twenty, so gamma prime is about ten point two kilonewtons "
                 "per cubic metre. At five metres depth, sigma prime v is about fifty-one kilopascals.",
                 FadeIn(eqs[2]), Create(line0))
        eq2 = Tex_(r"\sigma'_v = (\gamma' - i\,\gamma_w)\, z", size=44, color=ACCENT).move_to([3.3, 0.0, 0])
        eq2l = T("with upward flow of hydraulic gradient i", size=20, color=MUTED).next_to(eq2, DOWN, buff=0.12)
        self.say("Now let water flow upward through the soil, with a hydraulic gradient i: the loss of water head per "
                 "metre of flow path. The effective stress becomes gamma prime minus i gamma w, times z.",
                 Write(eq2), FadeIn(eq2l))
        itr = ValueTracker(0.0)
        line_i = always_redraw(lambda: Line(pt(0, 0), pt(max(0.0, (10.2 - itr.get_value() * 9.81) * 5), 5),
                                            color=ACCENT, stroke_width=5))
        ilab = always_redraw(lambda: Tex_(rf"i = {itr.get_value():.2f}", size=36, color=ACCENT).move_to([3.3, -1.6, 0]))
        self.add(line_i, ilab)
        self.say("Watch the line as the gradient increases. At i equals zero point five, the effective stress is "
                 "roughly halved. The grains press on each other less and less.",
                 itr.animate.set_value(0.5), run_time=4)
        self.say("And at i of about one point zero four, it reaches zero. The grains are no longer pressed together "
                 "at all.", itr.animate.set_value(1.04), run_time=4)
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
        self.say("Here the gold arrows are the contact forces passing down through the grain skeleton: the effective "
                 "stress made visible.")
        flows = VGroup(*[Arrow(DOWN * 0.3, UP * 0.3, buff=0, color=WATER, stroke_width=4).move_to(water.get_center() + RIGHT * x + UP * y)
                         for x in (-1.2, -0.4, 0.4, 1.2) for y in (-0.8, 0.2, 1.1)])
        self.say("Now turn on an upward flow. The seepage force lifts the grains, and the contact forces shrink.",
                 FadeIn(flows), contacts.animate.scale(0.5), run_time=2.5)
        ic = Tex_(r"\sigma'_v = 0 \iff i = i_c = \frac{\gamma'}{\gamma_w} \approx 1", size=50, color=RED).move_to([2.6, 1.2, 0])
        self.say("When the gradient reaches the critical value, i c equals gamma prime over gamma w, about one for "
                 "most sands, the effective stress is zero.", FadeOut(contacts), Write(ic))
        self.play(*[g.animate.shift(UP * np.random.uniform(0.05, 0.35) + RIGHT * np.random.uniform(-0.1, 0.1)) for g in grains],
                  run_time=1.2, rate_func=there_and_back)
        self.play(*[g.animate.shift(UP * np.random.uniform(0.05, 0.35) + RIGHT * np.random.uniform(-0.1, 0.1)) for g in grains],
                  run_time=1.2, rate_func=there_and_back)
        bx = self.box("caution", "With zero effective stress, sand has **no strength**: it behaves like a heavy "
                      "liquid and 'boils'. Inside a caisson this is **piping**, and it can stop installation or "
                      "damage the plug. So suction in sand is raised only as far as safe.", width_chars=46, size=24)
        bx.move_to([2.6, -1.0, 0])
        self.say("With zero effective stress the sand has no strength at all. It behaves like a heavy liquid, it boils. "
                 "Inside a caisson this is piping, and it can stop installation. So the suction in sand is raised only "
                 "as far as is safe.", FadeIn(bx))
        ex = VGroup(T("Worked example (illustration)", size=22, color=GOLD, weight=BOLD),
                    Tex_(r"\gamma'=10.2,\ \gamma_w=9.81:\ i_c = 10.2/9.81 = 1.04", size=30),
                    Tex_(r"z=3\,\mathrm{m},\ i=0.5:\ \sigma'_v=(10.2-4.9)(3)\approx 16\,\mathrm{kPa}", size=30),
                    Tex_(r"\text{vs } 31\,\mathrm{kPa} \text{ with no flow: friction roughly halved}", size=28, color=MUTED))
        ex.arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([2.6, -0.6, 0])
        self.play(FadeOut(bx))
        self.say("Numbers make it concrete. With gamma prime of ten point two, i c is one point zero four. At three "
                 "metres depth, a gradient of zero point five gives about sixteen kilopascals instead of thirty-one: "
                 "the inner skirt friction is roughly halved.", FadeIn(ex))
        self.tag("thesis")
        self.say("Back to the thesis. Its point is simply this: in sand, suction helps installation twice, once by "
                 "pushing, and once by weakening the soil it must push through. Notice, though, that the thesis "
                 "itself only studies the caisson after installation, wished in place, and only in clay-like soil. "
                 "We will come back to that in the limitations.")
        self.clear_stage()


# =====================================================================================
class S05_WhyCaissons(C1Base):
    SECTION = "1.1 Why caissons suit offshore wind"

    def construct(self):
        self.section("Section 5", "Why suction caissons suit offshore wind", "four reasons from the thesis")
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
