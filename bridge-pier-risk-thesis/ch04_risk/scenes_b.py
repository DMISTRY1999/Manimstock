"""Chapter 4, part B: choosing and scaling the earthquake records.

C4S04  4.2.2 Selection of ground motions (Fig 4.2 drawn from the real M and R of Tables 4.2, 4.3)
C4S05  4.2.3 Target spectra (Fig 4.5 from the spectrum shape, Table 4.4 recomputed live)
C4S06  4.2.4 Scaling strategies, approaches and methods (Table 4.5, Eqs 4.6 to 4.15, a worked
       example, Table 4.7 excerpts)
C4S07  Method 3: the period range TL to TU (Eqs 4.16 to 4.21) with a live least-squares fit
C4S08  4.2.5 Statistics: lognormal drift, Eqs 4.22 to 4.26, sufficiency and efficiency

What is a sketch here: the record time histories in C4S04 and the record spectrum in C4S07 are
made-up shapes that only show the idea (the thesis's Figs 4.3, 4.4 and 4.6 to 4.8 are images).
The vertical spectrum beyond 0.15 s follows common/risk.py's note.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.risk import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"
LOG_R_TICKS = [(-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")]


# =============================================================================
class C4S04_GroundMotions(LectureScene):
    def construct(self):
        self.section_title("4.2.2", "Selection of ground motions", "40 real earthquakes, chosen with care")
        self.clear_all()
        self.set_corner("4.2.2  Selection of ground motions")
        hd = self.headline("Thousands of records exist. Which 40?")
        self.play(FadeIn(hd))
        self.say("To shake our pier on the computer, we need real earthquake recordings. There are thousands of them. "
                 "So which ones? The thesis uses two filters. First, magnitude and distance. Second, the shape of the "
                 "record's spectrum should be compatible with the target spectrum, which we'll meet in a moment.")
        crit = VGroup(
            box_label("magnitude\nMw 6 to 8\nbig enough to matter", ACCENT, 28, w=3.8, h=2.0),
            box_label("far-fault\nrecorded beyond\n10 to 15 km", BLUE_C, 28, w=3.8, h=2.0),
            box_label("near-fault\nrecorded within\n10 to 15 km", RED_C, 28, w=3.8, h=2.0),
        ).arrange(RIGHT, buff=0.3)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in crit], lag_ratio=0.35))
        self.say("Magnitudes from six to eight, the range that does real damage to big structures. And two families "
                 "by distance, following Brown and Saiidi: far-fault records from more than ten to fifteen kilometres "
                 "away, and near-fault records from closer than that. Twenty of each.")
        self.sync()
        self.clear_all()

        hd = self.headline("Fig 4.2  Where the 40 records sit (Tables 4.2 and 4.3)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([5.5, 8.5, 0.5], [-1, 3, 1], 9.0, 4.8, "magnitude Mw", "R (km), log scale", 20,
                             yticks=LOG_R_TICKS)
        VGroup(ax, labs).shift(DOWN * 0.4 + LEFT * 0.8)
        band = Polygon(ax.c2p(5.5, 1.0), ax.c2p(8.5, 1.0), ax.c2p(8.5, np.log10(15)), ax.c2p(5.5, np.log10(15)),
                       stroke_width=0, fill_color=ACCENT, fill_opacity=0.18)
        bl = Text("10 to 15 km", font_size=18, color=ACCENT).next_to(ax.c2p(8.5, 1.1), RIGHT, buff=0.1)
        far = VGroup(*[Dot(ax.c2p(m, np.log10(r)), radius=0.07, color=BLUE_C) for _, _, _, _, m, r in RECORDS_FAR])
        near = VGroup(*[Triangle(color=RED_C, fill_opacity=1).scale(0.09).move_to(ax.c2p(m, np.log10(r)))
                        for _, _, _, _, m, r in RECORDS_NEAR])
        lg = legend([("far-fault (20)", BLUE_C), ("near-fault (20)", RED_C)], 22).to_corner(UR, buff=0.5).shift(DOWN * 1.0)
        self.say("Here they are, drawn from the real magnitudes and distances in Tables four point two and four point "
                 "three. Distance runs up on a log scale. The blue dots are the far-fault records, from seventeen "
                 "kilometres all the way out to two hundred and thirty nine, that's Bhuj two thousand and one, recorded "
                 "in Ahmedabad. The red triangles are the near-fault records, from seven kilometres right down to a "
                 "quarter of a kilometre. Takarazuka in the Kobe earthquake, and TCU zero six eight in Chi-Chi, were practically "
                 "sitting on the fault!")
        self.play(Create(ax), FadeIn(labs), FadeIn(band), FadeIn(bl))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in far], lag_ratio=0.08), FadeIn(lg))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in near], lag_ratio=0.08))
        self.sync()
        stars = VGroup(*[Text(t, font_size=20, color=MUTED) for t in (
            "Kobe 1995, Chi-Chi 1999,", "Bhuj 2001, Sikkim 2011,", "Nepal 2015, Turkey-Syria 2023", "and more")]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(lg, DOWN, buff=0.4).to_edge(RIGHT, buff=0.3)
        self.say("And it's a who's who of famous earthquakes. Kobe, Chi-Chi, Bhuj, Sikkim, Nepal, and the Turkey-Syria "
                 "earthquake of twenty twenty three. And three Indian earthquakes: Chamoli, Bhuj and Sikkim.")
        self.play(FadeIn(stars))
        self.sync()
        self.clear_all()

        # near-fault features
        hd = self.headline("What makes a near-fault record special?")
        self.play(FadeIn(hd))
        t = np.linspace(0, 20, 600)
        rng = np.random.default_rng(4)
        noise = sum(rng.normal(0, 1) * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f in np.linspace(0.6, 4, 14))
        env = np.exp(-((t - 7) / 4.5) ** 2)
        v_far = 0.09 * env * noise
        v_near = 0.06 * env * noise + 1.0 * np.sin(2 * np.pi * (t - 5) / 3.0) * ((t > 5) & (t < 8))
        d_fling = 0.06 * env * noise + 0.9 * (np.tanh((t - 6.5) * 1.5) + 1) / 2
        axes = VGroup()
        cs = VGroup()
        titles = ["far-fault velocity", "near-fault velocity: forward directivity pulse", "near-fault displacement: fling step"]
        data = [v_far, v_near, d_fling]
        cols = [BLUE_C, RED_C, PURPLE_C]
        for k in range(3):
            a, _ = plot_axes([0, 20, 5], [-1.2, 1.2, 0.6], 11.0, 1.35, "", "", 16, numbers=False)
            a.move_to([0, 1.55 - 1.85 * k, 0])
            axes.add(a)
            cs.add(curve(a, t, data[k], cols[k], width=3))
            axes.add(Text(titles[k], font_size=22, color=cols[k]).next_to(a, UP, buff=0.02).align_to(a, LEFT))
        tag = Text("sketch, not real records", font_size=18, color=MUTED).to_corner(DR, buff=0.5)
        self.say("Near the fault, two special things can happen. Picture these three made-up sketches. A far-fault "
                 "record is a jumble of wiggles. But near the fault, when the rupture runs towards you, the waves pile "
                 "up, like a sonic boom for earthquakes. That's forward directivity, and it shows up as one big, "
                 "long-period velocity pulse, across the fault, perpendicular to it.")
        self.play(FadeIn(axes[0:2]), Create(cs[0]), FadeIn(tag))
        self.play(FadeIn(axes[2:4]), Create(cs[1]), run_time=2)
        self.sync()
        self.say("The second feature is fling step. Along the direction of fault slip, the ground simply moves and "
                 "stays moved. A permanent step in displacement. Whether you get one, the other or both depends on the "
                 "fault mechanism: dip-slip or strike-slip.")
        self.play(FadeIn(axes[4:6]), Create(cs[2]), run_time=2)
        self.sync()
        self.why("Why check every near-fault record for these features?",
                 ["closer than 10 to 15 km doesn't guarantee a pulse or a fling",
                  "and farther than that can still show them (Somerville and others)",
                  "so the thesis checks each near-fault record explicitly"],
                 a_say="Because distance alone doesn't guarantee anything. A record from closer than ten or fifteen "
                       "kilometres might not have a pulse, and one from farther away might. So the thesis checks each "
                       "near-fault record for these features explicitly, instead of trusting the distance.")
        self.clear_all()

        hd = self.headline("Where the records come from")
        self.play(FadeIn(hd))
        src = VGroup(*[Text(s, font_size=26) for s in (
            "PESMOS (India, IIT Roorkee)", "CESMD (Center for Engineering Strong Motion Data)",
            "TADAS of AFAD (Türkiye)", "NGA-West2 (PEER Center)")]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(UP * 1.2 + LEFT * 2.5)
        self.say("The records come from four databases: PESMOS in India, CESMD, the Turkish TADAS archive, and the "
                 "PEER NGA West two database.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in src], lag_ratio=0.3))
        self.sync()
        note = para("NGA-West2 and TADAS apply a baseline correction (Boore and others, 2012) that removes the fling step. "
                    "So the records keep only the forward-directivity pulses.", size=24, color=ACCENT, width=11.5).shift(DOWN * 0.6)
        self.say("Here's a subtle detail. Two of those databases apply a baseline correction that removes the fling "
                 "step. Raw acceleration records drift when you integrate them twice, so the correction straightens the "
                 "displacement, and the permanent step goes with it. So in this study, the near-fault records keep only "
                 "the directivity pulses.")
        self.play(FadeIn(note))
        self.sync()
        rng_txt = VGroup(*[Text(s, font_size=24, color=MUTED) for s in (
            "far-fault:  R 17.3 to 239 km,  PGA horizontal 0.039 to 2.469 g,  vertical 0.021 to 1.106 g",
            "near-fault:  R 0.27 to 7.01 km,  PGA horizontal 0.297 to 1.585 g,  vertical 0.143 to 1.895 g")]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 2.2)
        self.say("And the spread is huge. Far-fault peak ground accelerations go from four hundredths of a g to almost "
                 "two and a half g. Near-fault vertical shaking reaches almost one point nine g, stronger than its "
                 "horizontal maximum! Remember that when we ask whether the vertical component matters.")
        self.play(FadeIn(rng_txt))
        self.sync()
        self.clear_all()


# =============================================================================
class C4S05_TargetSpectra(LectureScene):
    def construct(self):
        self.section_title("4.2.3", "Target spectra for scaling", "what should the scaled records look like?")
        self.clear_all()
        self.set_corner("4.2.3  Target spectra")
        hd = self.headline("Background: what is a response spectrum?")
        self.play(FadeIn(hd))
        base = Line([-5.5, -2.2, 0], [5.5, -2.2, 0], color=INK)
        sticks = VGroup()
        for k, (hgt, T) in enumerate([(1.0, "0.1 s"), (2.0, "0.5 s"), (3.2, "2 s")]):
            x = -3.5 + 3.5 * k
            st = Line([x, -2.2, 0], [x, -2.2 + hgt, 0], color=CONCRETE, stroke_width=6)
            m = Dot([x, -2.2 + hgt, 0], radius=0.18, color=ACCENT)
            lab = Text(f"T = {T}", font_size=24, color=MUTED).next_to(st, DOWN, buff=0.15)
            sticks.add(VGroup(st, m, lab))
        self.say("Before the target, a quick background. Imagine a row of little towers, each a mass on a stick, all "
                 "with five percent damping, but different stiffness, so different natural periods. Short and stiff on "
                 "the left, tall and floppy on the right. Shake the ground under all of them with the same record.")
        self.play(Create(base), LaggedStart(*[FadeIn(s) for s in sticks], lag_ratio=0.3))
        self.play(*[Rotate(s[0:2], angle=0.12 * (k + 1), about_point=s[0].get_start(), rate_func=there_and_back, run_time=1.4)
                    for k, s in enumerate(sticks)])
        self.sync()
        txt = para("Record each tower's peak acceleration and plot it against its period: that curve is the record's "
                   "5%-damped spectral acceleration spectrum, SA(T). SA at T = 0 is just the PGA.", size=26, width=11.5).shift(UP * 1.6)
        self.say("For each tower, write down the biggest acceleration it felt, and plot that against its period. That "
                 "curve is the response spectrum, S A of T. At a period of zero, a perfectly rigid tower just moves with "
                 "the ground, so S A of zero is the peak ground acceleration. A design code gives a smooth version of "
                 "this curve: the target spectrum.")
        self.play(FadeIn(txt))
        self.sync()
        self.clear_all()

        hd = self.headline("Fig 4.5  Draft IS 1893 target spectra, zone VI")
        self.play(FadeIn(hd))
        axh, lh = plot_axes([0, 3, 0.5], [0, 2.5, 0.5], 5.6, 4.2, "T (s)", "SA (g)", 18)
        axv, lv = plot_axes([0, 1.0, 0.2], [0, 2.0, 0.5], 5.0, 4.2, "T (s)", "SA (g)", 18)
        VGroup(axh, lh).move_to([-3.4, -0.5, 0])
        VGroup(axv, lv).move_to([3.6, -0.5, 0])
        th = Text("(a) horizontal", font_size=24, color=INK).next_to(axh, UP, buff=0.2)
        tv = Text("(b) vertical", font_size=24, color=INK).next_to(axv, UP, buff=0.2)
        T = np.linspace(0.0, 3.0, 400)
        Tv = np.linspace(0.0, 1.0, 300)
        cols = {73: BLUE_C, 975: GREEN_C, 4975: RED_C}
        ch = VGroup(*[curve(axh, T, is1893_horizontal(T, PGA_H[tr]), cols[tr]) for tr in (73, 975, 4975)])
        cv = VGroup(*[curve(axv, Tv, is1893_vertical(Tv, PGA_H[tr]), cols[tr]) for tr in (73, 975, 4975)])
        lg = legend([("73 yr", BLUE_C), ("975 yr", GREEN_C), ("4,975 yr", RED_C)], 20)
        lg.arrange(RIGHT, buff=0.6).move_to([0.2, 2.6, 0])
        self.say("Here are the targets, from the draft Indian Standard, for zone six. Three levels: seventy three, nine "
                 "seventy five and four thousand nine hundred seventy five years. Horizontal on the left, vertical on "
                 "the right. For tri-directional analysis we need both.")
        self.play(Create(axh), FadeIn(lh), Create(axv), FadeIn(lv), FadeIn(th), FadeIn(tv))
        self.play(LaggedStart(*[Create(c) for c in ch], lag_ratio=0.3), LaggedStart(*[Create(c) for c in cv], lag_ratio=0.3),
                  FadeIn(lg), run_time=3)
        self.sync()
        corner = VGroup(*[DashedLine(axh.c2p(tc, 0), axh.c2p(tc, 2.5), color=MUTED, stroke_width=2) for tc in (0.1, 0.4)])
        cl = Text("corners 0.01, 0.1, 0.4, 6 s", font_size=18, color=MUTED).next_to(axh.c2p(1.6, 2.3), UP, buff=0.05)
        cvl = VGroup(*[DashedLine(axv.c2p(tc, 0), axv.c2p(tc, 2.0), color=MUTED, stroke_width=2) for tc in (0.1, 0.15, 0.4)])
        cl2 = Text("corners 0.01, 0.1, 0.15, 0.4, 6 s", font_size=18, color=MUTED).next_to(axv.c2p(0.55, 1.85), UP, buff=0.05)
        self.say("The shapes are defined by corner periods. Horizontal: zero point zero one, zero point one, zero point "
                 "four and six seconds. A ramp up, a flat plateau at two and a half times the peak ground acceleration, "
                 "then a decay like one over T. The vertical spectrum is pinned closer to short periods: corners at zero "
                 "point zero one, zero point one, zero point one five, zero point four and six seconds, and its peak "
                 "ground acceleration is eighty percent of the horizontal one.")
        self.play(Create(corner), FadeIn(cl), Create(cvl), FadeIn(cl2))
        self.sync()
        sk = Text("vertical beyond 0.15 s: decay shape is my sketch", font_size=16, color=MUTED).next_to(axv, DOWN, buff=0.55)
        self.play(FadeIn(sk))
        dmg = VGroup(*[Text(s, font_size=22, color=c) for s, c in (
            ("73 yr: no to minor damage", BLUE_C), ("975 yr: minor to moderate (design level)", GREEN_C),
            ("4,975 yr: moderate to extensive", RED_C))]).arrange(RIGHT, buff=0.5)
        dmg.scale_to_fit_width(min(dmg.width, 12.8)).to_edge(DOWN, buff=0.5)
        self.say("And here's why three levels. Each one pushes the pier into a different damage regime. Seventy three "
                 "years, no to minor damage. The design level, minor to moderate. The rare one, moderate to extensive. "
                 "A scaling method that's great at one level might be poor at another, so the thesis tests all three.")
        self.play(FadeOut(sk), FadeIn(dmg))
        self.sync()
        self.clear_all()

        # Table 4.4 live
        hd = self.headline("Table 4.4  Reading the targets at the pier's periods")
        self.play(FadeIn(hd))
        axh, lh = plot_axes([0, 1.0, 0.2], [0, 2.5, 0.5], 6.0, 4.0, "T (s)", "SA (g)", 18)
        VGroup(axh, lh).move_to([-3.3, -0.4, 0])
        T = np.linspace(0, 1.0, 300)
        c = curve(axh, T, is1893_horizontal(T, 0.6), GREEN_C)
        self.say("Now the pier's own periods. On the nine-hundred-seventy-five-year horizontal spectrum, put T one x, "
                 "point four eight eight seconds, and T one y, point three nine eight seconds.")
        self.play(Create(axh), FadeIn(lh), Create(c))
        P = PIER_41
        marks = VGroup()
        for name, Tp, colr in (("T1y", P["T1y"], BLUE_C), ("T1x", P["T1x"], ORANGE_C)):
            sa = float(is1893_horizontal(Tp, 0.6))
            ln = DashedLine(axh.c2p(Tp, 0), axh.c2p(Tp, sa), color=colr)
            d = Dot(axh.c2p(Tp, sa), color=colr)
            lab = Text(f"{name} = {Tp} s\nSA = {sa:.4f} g", font_size=18, color=colr).next_to(d, UR if name == "T1x" else UL, buff=0.1)
            marks.add(VGroup(ln, d, lab))
        self.play(LaggedStart(*[Create(m) for m in marks], lag_ratio=0.5))
        self.sync()
        t44 = table_44()
        pr = TABLE_44_PRINTED
        rows = []
        for comp in ("x", "y", "z"):
            rows.append([f"{pr['SA(T1)'][comp][i]:.4f}\n({t44[('SA(T1)', comp, tr)]:.4f})" for i, tr in enumerate((73, 975, 4975))])
        tab = Table(rows, row_labels=[Text(s, font_size=30) for s in ("SA(T1) x", "SA(T1) y", "SA(T1) z")],
                    col_labels=[Text(s, font_size=30) for s in ("73 yr", "975 yr", "4,975 yr")],
                    include_outer_lines=True, line_config={"stroke_width": 1, "color": MUTED},
                    element_to_mobject_config={"font_size": 30}).scale_to_fit_width(6.2).move_to([3.7, 0.2, 0])
        foot = Text("printed  (recomputed here)", font_size=18, color=MUTED).next_to(tab, DOWN, buff=0.15)
        pga = Text("PGA row: 0.30 / 0.60 / 0.9375 g horizontal,  0.24 / 0.48 / 0.75 g vertical", font_size=20,
                   color=MUTED).to_edge(DOWN, buff=0.5)
        self.say("Do the same for all three return periods and all three directions, and we rebuild Table four point "
                 "four. The printed values, and in brackets my recomputed ones. They agree to the third decimal, and the "
                 "tiny gap along x is probably just T one x rounded to three digits.")
        self.play(FadeIn(tab), FadeIn(foot))
        self.play(FadeIn(pga))
        self.sync()
        self.why("Why is the y target bigger than the x target, when x is the weaker direction?",
                 ["T1y = 0.398 s sits on the plateau, which ends at 0.4 s",
                  "T1x = 0.488 s has just slipped onto the 0.4/T decay",
                  "so 1.5 g for y but 1.5 × 0.4/0.488 = 1.23 g for x"],
                 a_say="Because of where the two periods fall. T one y is point three nine eight seconds, just inside "
                       "the plateau, which ends at point four. T one x is point four eight eight, just past the corner, on "
                       "the decaying branch. So y gets the full one point five g, and x gets one point five times point "
                       "four over point four eight eight, about one point two three. A softer structure attracts less "
                       "acceleration. It still ends up with bigger drifts though, as we'll see.")
        self.clear_all()


# =============================================================================
class C4S06_ScalingMethods(LectureScene):
    def construct(self):
        self.section_title("4.2.4", "Scaling strategies, approaches and methods", "sixteen ways to stretch an earthquake")
        self.clear_all()
        self.set_corner("4.2.4  Scaling methods")
        hd = self.headline("Why scale at all, and why one factor for all three components?")
        self.play(FadeIn(hd))
        self.say("A raw record is just whatever happened at that station. To ask how the pier behaves at the design "
                 "level, we multiply each record by a scale factor, S F, so that its intensity matches the target. Now, "
                 "here's the key choice in this thesis. Each record has three components: x, y and z. Do we scale them "
                 "separately? No. One scale factor, for all three.")
        comps = VGroup(*[box_label(f"{c}\n× SF", col, 32, w=2.6, h=1.6) for c, col in (("x", BLUE_C), ("y", GREEN_C), ("z", PURPLE_C))]
                       ).arrange(RIGHT, buff=0.5).shift(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in comps], lag_ratio=0.3))
        self.sync()
        why1 = para("The three components of one earthquake belong together: one SF keeps their natural ratios, "
                    "so a record that shakes hard vertically still does after scaling.", size=26, color=ACCENT, width=11.5).shift(DOWN * 1.8)
        self.say("Why? Because the three components were produced together by one rupture. Their ratios are part of "
                 "the physics. Scale them separately and you'd invent an earthquake that never happened. One factor "
                 "keeps the record honest.")
        self.play(FadeIn(why1))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.5  Strategy × approach × sub-approach")
        self.play(FadeIn(hd))
        strat = VGroup(*[box_label(s, c, 26, w=3.3, h=1.0) for s, c in (
            ("1  PGA", BLUE_C), ("2  SA(T1)", GREEN_C), ("3  SA(TL→TU)", ORANGE_C))]).arrange(DOWN, buff=0.45).move_to([-4.6, -0.2, 0])
        appr = VGroup()
        for k, letters in enumerate(("ABC", "AB", "ABC")):
            row = VGroup(*[box_label({"A": "A  Minimum", "B": "B  Summation", "C": "C  Average"}[L], INK, 20, w=1.9, h=0.6, fill=0.05)
                           for L in letters]).arrange(RIGHT, buff=0.15)
            row.next_to(strat[k], RIGHT, buff=0.5).align_to(strat[k], UP).shift(DOWN * 0.2)
            appr.add(row)
        sub = VGroup(Text("(a) x, y and z used to find SF", font_size=22, color=PURPLE_C),
                     Text("(b) only x and y used, SF still applied to z", font_size=22, color=MUTED)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.45)
        self.say("Three strategies decide what intensity measure we match. One: peak ground acceleration. Two: spectral "
                 "acceleration at the fundamental period. Three: spectral acceleration over a whole range of periods, "
                 "from T L to T U.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in strat], lag_ratio=0.3))
        self.sync()
        self.say("Three approaches decide how the components are combined: Minimum, Summation, and Average. Strategy two "
                 "only gets the first two, which makes eight combinations.")
        self.play(LaggedStart(*[FadeIn(r) for r in appr], lag_ratio=0.3))
        self.sync()
        self.say("And then each of the eight splits in two. Sub-approach a uses all three components to find the scale "
                 "factor. Sub-approach b uses only the two horizontal ones, which is how most studies do it, but still "
                 "applies the factor to the vertical. Eight times two: sixteen methods, with names like one A a or three "
                 "C b. That b is our big question from the start: does the vertical belong in the scale factor?")
        self.play(FadeIn(sub))
        n16 = Text("8 × 2 = 16 methods", font_size=34, color=ACCENT).to_corner(UR, buff=0.6).shift(DOWN * 0.8)
        self.play(Write(n16))
        self.sync()
        note = Text("SA(T1) has no Average. My reading: x and y are read at different periods (T1x, T1y),\n"
                    "so their average would mix two periods. The thesis doesn't say why.", font_size=18, color=MUTED)
        note.next_to(n16, DOWN, buff=0.3).align_to(n16, RIGHT)
        self.play(FadeIn(note))
        self.wait(2)
        self.clear_all()

        # equations
        hd = self.headline("The three approaches, written for PGA (Eqs 4.6 to 4.11)")
        self.play(FadeIn(hd))
        eA = MathTex(r"\text{A (4.6):}\quad SF=\min\left\{\frac{PGA_{TS,H}}{PGA_{EQ,x}},\ \frac{PGA_{TS,H}}{PGA_{EQ,y}},\ "
                     r"\frac{PGA_{TS,V}}{PGA_{EQ,z}}\right\}", font_size=34).shift(UP * 1.8)
        eB = MathTex(r"\text{B (4.8):}\quad SF=\arg\min_{SF}\Big[(SF\,PGA_{EQ,x}-PGA_{TS,H})^2+(SF\,PGA_{EQ,y}-PGA_{TS,H})^2"
                     r"+(SF\,PGA_{EQ,z}-PGA_{TS,V})^2\Big]", font_size=30).shift(UP * 0.5)
        eC = MathTex(r"\text{C (4.10):}\quad SF=\arg\min_{SF}\Big[\big(SF\,\tfrac{PGA_{EQ,x}+PGA_{EQ,y}}{2}-PGA_{TS,H}\big)^2"
                     r"+(SF\,PGA_{EQ,z}-PGA_{TS,V})^2\Big]", font_size=30).shift(DOWN * 0.8)
        for e_ in (eA, eB, eC):
            if e_.width > 13.0:
                e_.scale_to_fit_width(13.0)
        bnote = Text("(b) versions, Eqs 4.7, 4.9, 4.11: drop the z term", font_size=22, color=MUTED).shift(DOWN * 1.9)
        self.say("Here they are, written for peak ground acceleration. Minimum: compute the target-to-record ratio for "
                 "each component separately, and take the smallest. The component that's already strongest controls, "
                 "because it has the most potential to damage the pier.")
        self.play(Write(eA))
        self.sync()
        self.say("Summation: find the one factor that makes the squared misfits, x, y and z, add up to as little as "
                 "possible. That's the method of least squares.")
        self.play(Write(eB))
        self.sync()
        self.say("Average: the same, except the two horizontal components are averaged first, then compared with the "
                 "target, as one residual. And the b versions just drop the z term.")
        self.play(Write(eC))
        self.play(FadeIn(bnote))
        self.sync()
        cav = Text("In my copy of the thesis, the ½ shows in Eq 4.11 but not in Eq 4.10; the text says 'averaging', so ½ is used in both.",
                   font_size=16, color=MUTED).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(cav))
        self.wait(2)
        self.clear_all()

        hd = self.headline("Background: least squares in one line")
        self.play(FadeIn(hd))
        ls = MathTex(r"\frac{d}{d\,SF}\sum_i (SF\,a_i-t_i)^2=0", r"\ \Rightarrow\ ", r"SF=\frac{\sum a_i t_i}{\sum a_i^2}",
                     font_size=46).shift(UP * 1.2)
        ls[2].set_color(ACCENT)
        self.say("And a quick background on least squares, because we'll use it a lot. We want the S F that minimises "
                 "the sum of squared misfits. Take the derivative, set it to zero, and out pops a tidy formula: the sum "
                 "of record times target, over the sum of record squared. No iteration needed.")
        self.play(Write(ls))
        self.sync()
        # worked example
        im = {"x": 0.40, "y": 0.30, "z": 0.25}
        tg = {"h": 0.60, "v": 0.48}
        ex = Text("example record: PGA x = 0.40 g, y = 0.30 g, z = 0.25 g;  target (975 yr): 0.60 g and 0.48 g",
                  font_size=22, color=MUTED).shift(UP * 0.0)
        res = VGroup()
        for m in ("1Aa", "1Ab", "1Ba", "1Bb", "1Ca", "1Cb"):
            res.add(VGroup(Text(m, font_size=28, color=ACCENT, weight=BOLD), Text(f"SF = {scale_factor(m, im, tg):.3f}", font_size=28)
                           ).arrange(RIGHT, buff=0.3))
        res.arrange_in_grid(rows=3, cols=2, buff=(1.2, 0.3), flow_order="dr").shift(DOWN * 1.7)
        self.say("Let's try it on a made-up record. Peak accelerations point four, point three and point two five g. "
                 "Targets point six horizontal and point four eight vertical.")
        self.play(FadeIn(ex))
        self.sync()
        self.say(f"Minimum gives one point five, set by x, the strongest one. Summation gives "
                 f"{scale_factor('1Ba', im, tg):.3f} with z, {scale_factor('1Bb', im, tg):.2f} without. Average gives "
                 f"{scale_factor('1Ca', im, tg):.3f} and {scale_factor('1Cb', im, tg):.3f}. Notice Minimum is always the "
                 "gentlest, because it refuses to overshoot any component. The others accept overshooting the strong "
                 "component to lift the weak ones.")
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in res], lag_ratio=0.25))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 4.7  Real scale factors, far-fault, 975 years (some rows)")
        self.play(FadeIn(hd))
        cols_show = ["1Aa", "1Ab", "1Ca", "2Ab", "2Bb", "3Ab", "3Cb"]
        idx = [METHOD_ORDER.index(c) for c in cols_show]
        names = {"EF01": "EF01 San Fernando", "EF02": "EF02 Tabas", "EF07": "EF07 Whittier Narrows", "EF14": "EF14 Tottori",
                 "EF16": "EF16 Iwate", "EF20": "EF20 Turkey-Syria"}
        rows = [[f"{SF_FAR_975[k][i]:.1f}" for i in idx] for k in names]
        tab = Table(rows, row_labels=[Text(names[k], font_size=34) for k in names], col_labels=[Text(c, font_size=34) for c in cols_show],
                    include_outer_lines=True, line_config={"stroke_width": 1, "color": MUTED},
                    element_to_mobject_config={"font_size": 38}).scale_to_fit_width(12.6).shift(DOWN * 0.3)
        self.say("Now some real numbers, from Table four point seven: far-fault records, scaled to the design level. A "
                 "few rows and columns from the full sixteen.")
        self.play(FadeIn(tab))
        self.sync()
        r7 = tab.get_rows()[3]
        box = SurroundingRectangle(r7, color=RED_C, buff=0.05)
        self.say("Look at Whittier Narrows: scale factors from about nine to sixteen! It's a magnitude six record from "
                 "forty one kilometres, quite gentle, so it has to be stretched a lot to look like the design earthquake. "
                 "And Iwate goes the other way: point two to point six, because that record was already ferocious.")
        self.play(Create(box))
        self.sync()
        r20 = tab.get_rows()[6]
        box2 = SurroundingRectangle(r20, color=ACCENT, buff=0.05)
        self.say("And look at Turkey Syria in the last row. With the a versions of methods two and three, it's scaled by "
                 "about point three. With the b versions, by one to one and a half. Why such a jump? Because its vertical "
                 "component is strong compared with the vertical target. When z is in the rule, z decides. Drop z from the rule, and the horizontals get a much bigger "
                 "factor, and the vertical simply comes along for the ride.")
        self.play(Create(box2))
        self.sync()
        typo = Text("Tables 4.9 to 4.11 (near-fault) label their rows EF01 to EF20; they are the EN records.",
                    font_size=18, color=MUTED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(typo))
        self.wait(2)
        self.clear_all()


# =============================================================================
class C4S07_PeriodRange(LectureScene):
    def construct(self):
        self.section_title("4.2.4", "Method 3: a range of periods", "TL → TU, and why the range moves")
        self.clear_all()
        self.set_corner("4.2.4  Method 3: SA(TL→TU)")
        hd = self.headline("One period isn't the whole story")
        self.play(FadeIn(hd))
        self.say("Matching at one period has a weakness. The moment the pier cracks and yields, it gets softer, and its "
                 "period gets longer. So the earthquake it actually feels is spread over a range of periods. Strategy "
                 "three matches the spectrum across a whole range, from T L to T U.")
        bar = NumberLine(x_range=[0, 1.2, 0.2], length=10, include_numbers=True, font_size=24, color=MUTED).shift(UP * 0.6)
        br = Line(bar.n2p(0.398), bar.n2p(1.0), color=ORANGE_C, stroke_width=14).set_opacity(0.7)
        lab1 = Text("TL1 = min(T1x, T1y) = 0.398 s", font_size=24, color=ORANGE_C).next_to(bar.n2p(0.398), UP, buff=0.4)
        lab2 = Text("TU1: the softened period", font_size=24, color=ORANGE_C).next_to(bar.n2p(1.0), UP, buff=0.4)
        self.play(Create(bar))
        self.play(Create(br), FadeIn(lab1), FadeIn(lab2))
        self.sync()
        self.clear_all()

        hd = self.headline("Eqs 4.16.1 to 4.16.7  The two horizontal and vertical ranges")
        self.play(FadeIn(hd))
        e1 = MathTex(r"T_{L1}=\min\{T_{1x},T_{1y}\}", font_size=38).shift(UP * 2.0 + LEFT * 3.2)
        e2 = MathTex(r"T_{U1}=2\pi\sqrt{\frac{W}{g\cdot1000\,k_{sec}}},\quad k_{sec}=\frac{V_d}{\Delta_d},\quad "
                     r"\Delta_d=\max\{\Delta_{d,x},\Delta_{d,y}\}", font_size=36).shift(UP * 0.9)
        e3 = MathTex(r"T_{L2}=T_{1z},\qquad T_{U2}=T_{L2}\sqrt{\frac{A_g}{A_c}},\quad A_c=B_{cx}B_{cy}\ \text{or}\ \tfrac{\pi}{4}D_c^2",
                     font_size=36).shift(DOWN * 0.4)
        self.say("Here's how the thesis builds the ranges. Horizontally, the lower bound is the smaller of the two "
                 "fundamental periods, point three nine eight seconds. The upper bound is the period of the pier when "
                 "it's softened, using its secant stiffness: the force on the capacity curve at the expected displacement "
                 "demand, divided by that displacement.")
        self.play(Write(e1))
        self.play(Write(e2), run_time=2)
        self.sync()
        self.say("Vertically, the lower bound is T one z, and the upper bound is T one z times the square root of gross "
                 "area over core area.")
        self.play(Write(e3))
        self.sync()
        self.clear_all()

        # secant stiffness sketch
        hd = self.headline("Secant stiffness from the Target Displacement Method")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 700, 100], [0, 7000, 1000], 6.5, 4.2, "Δ (mm)", "V (kN)", 18)
        VGroup(ax, labs).move_to([-3.4, -0.5, 0])
        d = np.linspace(0, 686, 300)
        V = 6400 * (1 - np.exp(-d / 55)) * (1 - 0.15 * (d / 686) ** 3)
        cc = curve(ax, d, V, BLUE_C)
        sk = Text("capacity curve along x: sketch (Fig 4.1 is an image)", font_size=16, color=MUTED).next_to(ax, DOWN, buff=0.85)
        dd = 10 * 1000 * TDM_DRIFT[1] / 100  # 975-yr TDM drift along x, as a displacement in mm
        Vd = float(np.interp(dd, d, V))
        k0 = Line(ax.c2p(0, 0), ax.c2p(60, 6400 * (1 - np.exp(-60 / 55)) * 1.6), color=MUTED, stroke_width=2)
        sec = Line(ax.c2p(0, 0), ax.c2p(dd, Vd), color=ORANGE_C, stroke_width=4)
        dot = Dot(ax.c2p(dd, Vd), color=ORANGE_C)
        dl = Text(f"Δd ≈ {dd:.0f} mm", font_size=20, color=ORANGE_C).next_to(dot, DR, buff=0.1)
        self.say("Here's the idea on a sketch of the capacity curve. The initial slope is the uncracked stiffness. But at "
                 "the design earthquake, the pier is pushed out to some displacement demand. The thesis estimates that "
                 "demand with the Target Displacement Method of Eurocode eight. Draw a line from the origin to that point: "
                 "the secant stiffness. It's softer than the initial slope, so the period it gives is longer.")
        self.play(Create(ax), FadeIn(labs), Create(cc), FadeIn(sk))
        self.play(Create(k0))
        self.play(Create(sec), FadeIn(dot), FadeIn(dl))
        self.sync()
        tdm = VGroup(*[Text(s, font_size=22) for s in (
            "Target Displacement Method (Eurocode 8, the N2 idea):",
            "1  turn the pushover curve into an equivalent",
            "   one-mass system, made bilinear",
            "2  read its displacement off the spectrum,",
            "   with a correction for short periods",
            "3  convert back to the pier's top",
            f"975 yr, from Table 4.12: drift x {TDM_DRIFT[1]:.4f}%,",
            f"y {TDM_DRIFT[4]:.4f}%, so Δd = max = {dd:.0f} mm")]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        tdm.scale_to_fit_width(min(tdm.width, 6.0)).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.3)
        tdm[0].set_color(ACCENT)
        tdm[-2:].set_color(ORANGE_C)
        self.say(f"Background on that method. It turns the pushover curve into an equivalent single mass system with a "
                 f"bilinear curve, reads its displacement from the spectrum, with a correction for short periods, and "
                 f"converts it back. For our pier at the design level, Table four point twelve gives drifts of about one "
                 f"point zero five percent along x and point nine percent along y. Take the bigger one: about {dd:.0f} "
                 "millimetres.")
        self.play(LaggedStart(*[FadeIn(t) for t in tdm], lag_ratio=0.12), run_time=3)
        self.sync()
        self.why("Why is the vertical upper bound √(Ag/Ac) times T1z?",
                 ["once the cover concrete spalls, only the core carries the axial load",
                  "axial stiffness EA/H drops by Ac/Ag, and T ∝ 1/√k",
                  "e.g. a 1.9 × 2.4 m core (example cover): √(5.0/4.56) = 1.05, so TU2 ≈ 0.044 s"],
                 a_say="Because once the cover concrete spalls, only the confined core carries the axial load. The axial "
                       "stiffness drops by core area over gross area, and since the period goes like one over the root of "
                       "stiffness, it grows by the root of gross over core. With an example core of one point nine by two "
                       "point four metres, that's about five percent longer.")
        self.clear_all()

        # live fit
        hd = self.headline("Eq 4.21  Method 3Cb, fitted live (illustrative record)")
        self.play(FadeIn(hd))
        e421 = MathTex(r"SF=\arg\min_{SF}\sum_{i=L}^{U}\Big(SF\cdot0.5\big[SA(T_i)_{EQ,x}+SA(T_i)_{EQ,y}\big]-SA(T_i)_{TS,H}\Big)^2",
                       font_size=34).to_edge(UP, buff=1.2)
        self.play(Write(e421))
        ax, labs = plot_axes([0, 2.0, 0.5], [0, 2.0, 0.5], 9.0, 3.8, "T (s)", "SA (g)", 18)
        VGroup(ax, labs).shift(DOWN * 1.1 + LEFT * 0.7)
        T = np.linspace(0.02, 2.0, 300)
        tgt = is1893_horizontal(T, 0.6)
        rng = np.random.default_rng(11)
        wig = 1 + 0.35 * np.sin(5.1 * T + 0.4) + 0.2 * np.sin(13 * T + 1.3)
        rx = 0.42 * tgt * wig * (1 + 0.15 * rng.standard_normal())
        ry = 0.42 * tgt * (1 + 0.3 * np.sin(4.0 * T + 2.0)) * 0.9
        TL, TU = 0.398, 1.0
        rng_band = Polygon(ax.c2p(TL, 0), ax.c2p(TU, 0), ax.c2p(TU, 2.0), ax.c2p(TL, 2.0), stroke_width=0,
                           fill_color=ORANGE_C, fill_opacity=0.15)
        ct = curve(ax, T, tgt, GREEN_C)
        avg = 0.5 * (rx + ry)
        cA = curve(ax, T, avg, BLUE_C)
        lg = legend([("target, 975 yr", GREEN_C), ("record: average of x and y", BLUE_C)], 20).to_corner(UR, buff=0.4).shift(DOWN * 2.3)
        self.say("Let's watch Method three C b work on an illustrative record. Green is the target. Blue is the record's "
                 "spectrum, x and y averaged. The orange band is our period range.")
        self.play(Create(ax), FadeIn(labs), Create(ct), FadeIn(rng_band), FadeIn(lg))
        self.play(Create(cA))
        self.sync()
        m = (T >= TL) & (T <= TU)
        sf = sf_least_squares([(avg[m], tgt[m])])
        tr = ValueTracker(1.0)
        live = always_redraw(lambda: curve(ax, T, tr.get_value() * avg, BLUE_C))
        num = always_redraw(lambda: Text(f"SF = {tr.get_value():.2f}", font_size=30, color=ACCENT).move_to(ax.c2p(1.55, 1.75)))
        self.remove(cA)
        self.add(live, num)
        self.say(f"Now we turn the dial. Too small, and the record sits under the target. Too big, and it sails over. "
                 f"Least squares finds the sweet spot, using only the periods inside the band: {sf:.2f}. Outside the band, "
                 "we don't care how well it matches.")
        self.play(tr.animate.set_value(3.2), run_time=2)
        self.play(tr.animate.set_value(1.5), run_time=1.5)
        self.play(tr.animate.set_value(sf), run_time=1.5)
        self.sync()
        self.clear_all()


# =============================================================================
class C4S08_Statistics(LectureScene):
    def construct(self):
        self.section_title("4.2.5", "Statistical study on scaling methods", "how do we judge a scaling method?")
        self.clear_all()
        self.set_corner("4.2.5  Statistics")
        hd = self.headline("1,920 nonlinear analyses")
        self.play(FadeIn(hd))
        parts = VGroup(*[Text(s, font_size=44, color=c) for s, c in (
            ("16 methods", BLUE_C), ("×", INK), ("40 records", GREEN_C), ("×", INK), ("3 intensities", RED_C),
            ("=", INK), ("1,920", ACCENT))]).arrange(RIGHT, buff=0.3)
        parts.scale_to_fit_width(min(parts.width, 12.6)).shift(UP * 0.6)
        self.say("Now the big experiment. Sixteen methods, times forty records, times three intensity levels. One "
                 "thousand nine hundred and twenty tri-directional nonlinear analyses, with the model from Chapter "
                 "Three.")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in parts], lag_ratio=0.25), run_time=3)
        self.sync()
        facts = VGroup(*[Text(s, font_size=26, color=MUTED) for s in (
            "EDP (what we measure): the absolute maximum drift",
            "shear checked as in Section 3.2.2: never reached its capacity",
            "every collapse: concrete crushing, then bar buckling")]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(DOWN * 1.5)
        self.say("For each analysis we record one number, the engineering demand parameter: the absolute maximum drift. "
                 "Shear was checked in every run, and the shear demand never reached the capacity. And whenever the pier "
                 "collapsed, the failure was the same story: concrete crushing, followed by bar buckling. Exactly the "
                 "kind of thing our Chapter Three damage index was built to catch.")
        self.play(LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        hd = self.headline("Background: the lognormal distribution")
        self.play(FadeIn(hd))
        rng = np.random.default_rng(7)
        drifts = np.exp(rng.normal(np.log(1.0), 0.45, 20))
        med, sig, p84 = lognormal_stats(drifts)
        ax, labs = plot_axes([0, 3.0, 0.5], [0, 1, 0.2], 6.0, 3.6, "drift (%)", "", 18, numbers=True)
        VGroup(ax, labs).move_to([-3.4, -0.6, 0])
        dots = VGroup(*[Dot(ax.c2p(v, 0.05 + 0.04 * (k % 4)), radius=0.06, color=BLUE_C) for k, v in enumerate(drifts)])
        x = np.linspace(0.05, 3.0, 300)
        pdf = np.exp(-(np.log(x / med)) ** 2 / (2 * sig ** 2)) / x
        pdf = 0.9 * pdf / pdf.max()
        cp = curve(ax, x, pdf, ACCENT)
        self.say("Twenty records give twenty drifts. How are they spread? Drift can't be negative, and a few records "
                 "always push it a lot further than the rest. That's a skewed, long-tailed pattern, and it matches the "
                 "lognormal distribution well: the logarithm of drift is normally distributed. The thesis found that "
                 "too, like Dhakal and colleagues before.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.08))
        self.play(Create(cp))
        self.sync()
        eqs = VGroup(
            MathTex(r"\hat\theta_{EDP}=\exp\Big(\tfrac1n\sum\ln\theta_j\Big)", font_size=32),
            MathTex(r"\sigma_{\ln EDP}=\sqrt{\tfrac{1}{n-1}\sum(\ln\theta_j-\ln\hat\theta)^2}", font_size=32),
            MathTex(r"\theta_{84th}=\hat\theta_{EDP}\,e^{\sigma_{\ln EDP}}", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.4, 0.6, 0])
        tags = VGroup(*[Text(s, font_size=18, color=MUTED) for s in ("Eq 4.22 median", "Eq 4.23 dispersion", "Eq 4.24 84th percentile")])
        for t, e in zip(tags, eqs):
            t.next_to(e, UP, buff=0.05).align_to(e, LEFT)
        vals = Text(f"these 20 dots:  median {med:.2f}%,  σ = {sig:.2f},  84th {p84:.2f}%", font_size=22, color=ACCENT).to_edge(DOWN, buff=0.45)
        self.say(f"Three summary numbers. The median: the exponential of the average logarithm. The dispersion, sigma: "
                 f"the standard deviation of the logarithms. And the eighty-fourth percentile: median times e to the "
                 f"sigma, one standard deviation up. For these twenty made-up dots: median {med:.2f} percent, sigma "
                 f"{sig:.2f}. Sigma is the star of this section: a small sigma means the scaling method gives "
                 "consistent results.")
        self.play(LaggedStart(*[FadeIn(VGroup(t, e)) for t, e in zip(tags, eqs)], lag_ratio=0.4), run_time=3)
        self.play(FadeIn(vals))
        mline = DashedLine(ax.c2p(med, 0), ax.c2p(med, 1.0), color=ACCENT)
        pline = DashedLine(ax.c2p(p84, 0), ax.c2p(p84, 1.0), color=RED_C)
        self.play(Create(mline), Create(pline))
        self.sync()
        self.clear_all()

        hd = self.headline("Eqs 4.25 and 4.26  Is 20 records enough?")
        self.play(FadeIn(hd))
        e425 = MathTex(r"n=\frac{4\,\sigma_{\ln EDP}^2}{(1-0.01X)^2}", font_size=44).shift(UP * 1.7 + LEFT * 3.2)
        e426 = MathTex(r"X=100-\frac{200\,\sigma_{\ln EDP}}{\sqrt n}=100-44.721\,\sigma_{\ln EDP}", font_size=40).shift(UP * 1.7 + RIGHT * 2.4)
        self.say("Now the clever bit. How many records do we need to pin down the median? Equation four point twenty "
                 "five gives the number n needed for the median to be within a confidence band of X percent. Flip it "
                 "around, and with our twenty records, the confidence level is one hundred minus forty four point seven "
                 "two one times sigma.")
        VGroup(e425, e426).arrange(RIGHT, buff=0.9)
        VGroup(e425, e426).scale_to_fit_width(min(VGroup(e425, e426).width, 13.0)).move_to(UP * 1.7)
        self.play(Write(e425))
        self.play(Write(e426))
        self.sync()
        bg = para("Why? The median of n samples wobbles by about σ/√n in log terms (the standard error). Two standard "
                  "errors either side is the usual band, so the band's width is 2σ/√n, and X is what's left of 100%.",
                  size=22, color=MUTED, width=11.5).shift(UP * 0.4)
        self.say("Where does it come from? The median of n samples wobbles by about sigma over root n, the standard "
                 "error. Take two standard errors and you've got the usual confidence band. The narrower that band, the "
                 "higher X.")
        self.play(FadeIn(bg))
        self.sync()
        nl = NumberLine(x_range=[0, 2.4, 0.2], length=11, include_numbers=True, font_size=20, color=MUTED).shift(DOWN * 1.4)
        nlab = Text("σ ln EDP", font_size=20, color=MUTED).next_to(nl, RIGHT, buff=0.2).shift(LEFT * 0.4 + DOWN * 0.4)
        bands = VGroup()
        for lo, hi, col, txt in ((0, 20 / 44.721, GREEN_C, "H  > 80%"), (20 / 44.721, 30 / 44.721, BLUE_C, "M  70-80%"),
                                 (30 / 44.721, 40 / 44.721, ORANGE_C, "L  60-70%"), (40 / 44.721, 2.236, RED_C, "inefficient  < 60%")):
            r = Rectangle(width=nl.n2p(hi)[0] - nl.n2p(lo)[0], height=0.35, stroke_width=0, fill_color=col, fill_opacity=0.5)
            r.move_to([(nl.n2p(hi)[0] + nl.n2p(lo)[0]) / 2, nl.get_center()[1] + 0.45, 0])
            t = Text(txt, font_size=18, color=col).next_to(r, UP, buff=0.4 if col == BLUE_C else 0.08)
            bands.add(VGroup(r, t))
        cut = DashedLine(nl.n2p(2.236) + DOWN * 0.3, nl.n2p(2.236) + UP * 1.3, color=RED_C)
        cutl = Text("σ > 2.236: X < 0,\n20 records not enough", font_size=18, color=RED_C).next_to(cut, LEFT, buff=0.1).shift(DOWN * 1.3)
        self.say("Let's lay it out on a sigma scale. Below about point four five: high efficiency, more than eighty "
                 "percent. Up to about point six seven: moderate. Up to about point nine: low. Beyond that, "
                 "inefficient. And if sigma ever passes two point two three six, X drops below zero, meaning twenty records "
                 "simply aren't sufficient. Efficiency only counts once sufficiency is met.")
        self.play(Create(nl), FadeIn(nlab))
        self.play(LaggedStart(*[FadeIn(b) for b in bands], lag_ratio=0.3))
        self.play(Create(cut), FadeIn(cutl))
        self.sync()
        s0 = TABLE_415["x"][0][1]
        chk = Text(f"e.g. far-fault 73 yr, method 3Cb, x:  σ = {s0}  →  X = 100 − 44.721 × {s0} = {confidence(s0):.1f}%  (M)",
                   font_size=22, color=ACCENT).to_edge(DOWN, buff=0.6)
        self.say(f"A real example from Table four point sixteen. Far-fault, seventy three years, method three C b, along "
                 f"x: sigma {s0}. That gives {confidence(s0):.1f} percent: moderate efficiency.")
        self.play(FadeIn(chk))
        self.sync()
        self.check("A scaling method gives a scatter of 0.30 in ln(drift). Using X = 100 - 44.721 sigma, how efficient is it?",
                   ["X = 100 - 44.721 x 0.30 = 86.6 percent.",
                    "Above 80 percent, so it counts as highly efficient."],
                   q_say="Let's try the efficiency formula. A method gives a scatter of zero point three in the log of "
                         "the drift. How efficient is it?",
                   a_say="One hundred minus forty-four point seven two one times zero point three. That's eighty-six point "
                         "six percent. Above eighty, so it's highly efficient.", think=5.0)
        self.recap(["Records: Mw 6 to 8; 20 far-fault (> 10 to 15 km), 20 near-fault (pulses kept, fling removed)",
                    "Targets: draft IS 1893, zone VI, 73 / 975 / 4,975 yr; Table 4.4 read at T1x, T1y, T1z",
                    "One SF per record; 3 strategies × approaches × (a) with z or (b) without = 16 methods",
                    "Judge by σ ln(drift): X = 100 − 44.721 σ; above 80% is high efficiency"],
                   "Let's recap the toolkit. Forty records, twenty far and twenty near. Targets from the draft Indian "
                   "Standard at three levels. One scale factor per record, sixteen ways to choose it. And each method is "
                   "judged by the scatter of the drift it produces. Next: the results. Which method wins?")
