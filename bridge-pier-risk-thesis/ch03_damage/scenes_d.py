"""Chapter 3, part D: verification, comparison with Park-Ang, design use, highlights (3.5 to 3.7).

C3S11  Verification with four shake-table piers (Table 3.4, Figs 3.17 and 3.18, Table 3.5,
       Fig 3.19): damage sequences DSN 19 and DSN 21 and their times
C3S12  Comparison with the Park-Ang index (Eq 3.19, Table 3.6, Fig 3.20): three shortcomings
       of a continuous 0-to-1 scale
C3S13  Performance-based design (Fig 3.21, Tables 3.7 and 3.8, Figs 3.22 to 3.25), the
       highlights of the method (3.7), the diagonal tip, and the bridge to Chapter 4

Numbers on screen are the thesis's own (Tables 3.4 to 3.8 and the text of 3.5.2 and 3.6.2).
Where a curve's data points are not in the thesis text (Figs 3.17, 3.19, 3.20, 3.22 to 3.25),
the scene draws only what the text states (step times, final values) and labels the rest as
a sketch.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.damage import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"
STATE_COL = {"C": BLUE_C, "Y": GREEN_C, "S": ACCENT, "B": PURPLE_C, "Cr": RED_C, "F": ORANGE_C}
QCOL = {"None": MUTED, "Slight": BLUE_C, "Moderate": GREEN_C, "Extensive": ACCENT, "Collapse": RED_C}

# Table 3.5: analytical times (s) and UDIN after each new state
TABLE_3_5 = {
    "NUS": [(2.18, 1, "C"), (2.92, 4, "Y"), (3.02, 10, "S"), (3.06, 22, "B"), (3.10, 36, "Cr")],
    "NUR": [(2.20, 1, "C"), (2.97, 4, "Y"), (3.04, 10, "S"), (3.07, 22, "B"), (3.78, 36, "Cr")],
    "NUC": [(2.17, 1, "C"), (2.92, 4, "Y"), (3.11, 10, "S"), (6.17, 22, "B"), (6.22, 36, "Cr")],
    "SUC": [(1.59, 1, "C"), (5.52, 4, "Y"), (9.59, 10, "S"), (11.85, 24, "Cr"), (12.44, 36, "B"), (12.48, 36, "F")],
}
EXPERIMENT = {
    "NUS": "spalling and buckling at about 4 to 6 s; cracking, yielding, crushing seen (times not reported)",
    "NUR": "spalling and buckling at about 4 to 6 s; cracking, yielding, crushing seen (times not reported)",
    "NUC": "spalling and buckling at about 6 to 7 s; crushing not reported",
    "SUC": "severe cracking 7.5 s, spalling 10.26 s, buckling 14.41 s, severe spalling 15.12 s, fracture 16.38 s",
}


def step_points(rows, t_end):
    pts = [(0.0, 0.0)]
    for t, u, _ in rows:
        pts.append((t, pts[-1][1]))
        pts.append((t, float(u)))
    pts.append((t_end, pts[-1][1]))
    return pts


# =============================================================================
class C3S11_TestVerification(LectureScene):
    def construct(self):
        self.section_title("3.5", "Does it work?", "four piers on a shaking table")
        self.clear_all()
        self.set_corner("3.5.1  Test piers")
        hd = self.headline("Table 3.4  Four test piers from Japan")
        self.play(FadeIn(hd))
        self.say("A clever idea is worth nothing until it's tested. So the thesis takes four real piers that were shaken "
                 "to destruction on shaking tables in Japan, by Nishida and Unjoh, and by Sakai and Unjoh. Let's meet "
                 "them.")
        hdrs = ["NUS", "NUR", "NUC", "SUC"]
        data = [
            ["square", "rectangular", "circular", "circular"],
            ["600 × 600", "800 × 450", "D 600", "D 600"],
            ["3.00 m", "3.00 m", "3.00 m", "3.00 m"],
            ["34.1", "30.4", "33.7", "41.7"],
            ["44 Y10 (0.96%)", "44 Y10 (0.96%)", "36 Y10 (1.00%)", "36 Y10 (1.00%)"],
            ["342 kN, 0.028", "342 kN, 0.031", "269 kN, 0.028", "269 kN, 0.023"],
            ["2 directions", "2 directions", "2 directions", "3 directions"],
            ["Kobe 1995 × 1.0", "Kobe 1995 × 0.9", "Kobe 1995 × 0.8", "Nihonkai-Chubu 1983 × 4.0"],
        ]
        rlab = ["shape", "size (mm)", "height H", "fck (MPa)", "bars", "weight, P/fckAg", "shaking", "record × scale"]
        tbl = Table(data, row_labels=[Text(r, font_size=20, color=MUTED) for r in rlab],
                    col_labels=[Text(h, font_size=22, color=ACCENT) for h in hdrs],
                    include_outer_lines=False, element_to_mobject=lambda s: Text(s, font_size=19, color=INK),
                    line_config={"stroke_color": MUTED, "stroke_width": 1}, h_buff=0.4, v_buff=0.17)
        tbl.scale_to_fit_width(12.4).shift(DOWN * 0.35)
        if tbl.height > 5.6:
            tbl.scale_to_fit_height(5.6)
        self.play(FadeIn(tbl))
        self.say("Three of them, N U S, N U R and N U C, a square, a rectangle and a circle, were shaken in two "
                 "directions with the Kobe 1995 record. The fourth, S U C, was shaken in all three directions, with the "
                 "1983 Nihonkai Chubu record, scaled up four times. The time axis of every record was also squeezed by "
                 "half, because the test piers are small models of real piers.")
        self.sync()
        self.why("Why squeeze the time axis by half?",
                 ["a small model pier vibrates faster than the real one",
                  "to shake it the way an earthquake would shake a full-size pier, the record must be sped up",
                  "so every time in these tests is shorter than in a real quake"],
                 q_say="Wait, why would you squeeze an earthquake record in time?",
                 a_say="Because a scaled-down model pier is stiffer for its mass, so it vibrates faster than a real pier. "
                       "To shake the model the way the real quake would shake a full-size pier, you speed the record up. "
                       "That's why the test times we'll see are only a few seconds.")
        self.clear_all()

        self.set_corner("3.5.2  Results")
        hd = self.headline("Fig 3.17  First: does the model sway like the real piers?")
        self.play(FadeIn(hd))
        cards = VGroup(
            box_label("NUR, NUC\nmodel follows the test well", GREEN_C, 24, w=4.1, h=2.4),
            box_label("NUS\ndrifts apart after the biggest swing:\nperiod lengthens (anchor bolts?\nbar slip at the base?)", ACCENT, 24, w=4.1, h=2.4),
            box_label("SUC\nthe size of the swings drifts apart:\nthe shaking table may not\nreproduce the record exactly", ACCENT, 24, w=4.1, h=2.4),
        ).arrange(RIGHT, buff=0.2).shift(UP * 0.3)
        self.say("Before counting damage, check the motion itself. For N U R and N U C, the computed sway follows the "
                 "measured sway well. For N U S, they match until the biggest swing, and then the real pier starts "
                 "swinging more slowly. Its period got longer, maybe because anchor bolts loosened or bars slipped at "
                 "the base, which the test report doesn't mention. For S U C, it's the size of the swings that drifts "
                 "apart, probably because a shaking table can't reproduce every frequency of a record perfectly.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.3))
        self.sync()
        note = para("Before the biggest swing, all four match well, and that's where most of the damage happens.",
                    size=24, color=ACCENT, width=11).to_edge(DOWN, buff=0.8)
        self.say("But here's the key point: before the biggest swing, all four match well. And that's exactly when most "
                 "of the damage happens.")
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()

        # Fig 3.18 idea
        hd = self.headline("Fig 3.18  Fixed fences for 2D shaking, moving fences for 3D")
        self.play(FadeIn(hd))
        left = VGroup(*[Circle(r, color=c, stroke_width=3) for r, c in ((0.3, BLUE_C), (0.7, GREEN_C), (1.0, ACCENT), (1.3, PURPLE_C), (1.6, RED_C), (1.9, ORANGE_C))]).move_to([-3.3, -0.6, 0])
        lt = Text("NUS, NUR, NUC: axial load constant\none set of fences", font_size=20, color=INK).next_to(left, UP, buff=0.3)
        rv = ValueTracker(0.0)
        right = always_redraw(lambda: VGroup(*[Circle(r * (1 + (0.25 if k in (0, 1, 5) else -0.2) * np.sin(rv.get_value())), color=c, stroke_width=3)
                                               for k, (r, c) in enumerate(((0.3, BLUE_C), (0.7, GREEN_C), (1.0, ACCENT), (1.3, PURPLE_C), (1.6, RED_C), (1.9, ORANGE_C)))]).move_to([3.3, -0.6, 0]))
        rt = Text("SUC: vertical shaking changes the axial load\nthe fences breathe in and out", font_size=20, color=INK).move_to([3.3, 2.1, 0])
        self.say("Now draw the pier's path among its fences. For the three piers shaken in two directions, the axial "
                 "load never changes, so the fences stand still. Their order is the classic one: cracking, yielding, "
                 "spalling, buckling, crushing, fracture. But S U C was also shaken vertically. Its axial load swings up "
                 "and down, so its fences breathe in and out all the time. The thesis shows two snapshots, at minus "
                 "0.026, when buckling is first reached, and at minus 0.002, when fracture is first reached.")
        self.play(LaggedStart(*[Create(c) for c in left], lag_ratio=0.1), FadeIn(lt))
        self.add(right)
        self.play(FadeIn(rt), rv.animate.set_value(4 * PI), run_time=5, rate_func=linear)
        self.sync()
        self.clear_all()

        # Table 3.5
        hd = self.headline("Table 3.5  Predicted damage, step by step")
        self.play(FadeIn(hd))
        rows = VGroup()
        for name, seq in TABLE_3_5.items():
            items = VGroup(*[VGroup(Text(STATE_NAMES[s], font_size=24, color=STATE_COL[s]),
                                    Text(f"{t:.2f} s", font_size=22, color=INK),
                                    Text(str(u), font_size=22, color=MUTED)).arrange(DOWN, buff=0.08) for t, u, s in seq])
            items.arrange(RIGHT, buff=0.45)
            rows.add(VGroup(Text(name, font_size=28, color=ACCENT, weight=BOLD), items).arrange(RIGHT, buff=0.6))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(DOWN * 0.3)
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        self.say("Here's what the method predicts, with the time each damage state first appears, and the U D I N after "
                 "it. N U S: cracking at 2.18 seconds, yielding at 2.92, spalling, buckling, and crushing, all within "
                 "about a second. N U R: nearly the same. N U C: buckling and crushing wait until the second big swing, "
                 "around 6 seconds.")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows[:3]], lag_ratio=0.3))
        self.sync()
        self.say("And S U C, the one shaken in three directions. Look closely. Cracking, yielding, spalling, and then "
                 "crushing before buckling! A different order. That's the moving fences at work.")
        self.play(FadeIn(rows[3], shift=RIGHT * 0.2))
        self.play(Indicate(rows[3][1][3]), Indicate(rows[3][1][4]))
        self.sync()
        self.clear_all()

        hd = self.headline("And what did the experimenters actually see?")
        self.play(FadeIn(hd))
        ex = VGroup(*[VGroup(Text(k, font_size=22, color=ACCENT, weight=BOLD), para(v, size=20, width=10.4)).arrange(RIGHT, buff=0.4, aligned_edge=UP)
                      for k, v in EXPERIMENT.items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(UP * 0.4)
        self.say("Now the moment of truth. In the experiments: for N U S and N U R, spalling and buckling were seen at "
                 "around 4 to 6 seconds. For N U C, around 6 to 7. Cracking, yielding and crushing were seen too, though "
                 "their times weren't reported. Same damage scenario as predicted, same order, and the times are close.")
        self.play(LaggedStart(*[FadeIn(e) for e in ex], lag_ratio=0.3))
        self.sync()
        self.say("For S U C: severe cracking at 7.5 seconds, spalling at 10.26, buckling at 14.41, severe spalling at "
                 "15.12, and fracture at 16.38. The core wasn't reported, so the thesis assumes that severe spalling "
                 "means crushing. The method predicted spalling at about 10 seconds, the same as observed, and fracture "
                 "at about 12. Same scenario. The one difference: the method says crushing came just before buckling, "
                 "the test, if severe spalling is crushing, says just after.")
        self.sync()
        dsn = VGroup(Text("NUS, NUR, NUC: DSN 19  (C, Y, S, B, Cr)", font_size=26, color=GREEN_C),
                     Text("SUC: DSN 21  (C, Y, S, Cr, B)", font_size=26, color=ACCENT)).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        self.say("Remember D S N 19, the textbook order? That's N U S, N U R and N U C. And S U C follows D S N 21: "
                 "crushing, then buckling. The vertical shaking changed the order, and the method caught it.")
        self.play(FadeIn(dsn))
        self.sync()
        self.clear_all()

        # Fig 3.19
        hd = self.headline("Fig 3.19  The damage index against time")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 16, 2], [0, 40, 5], 10.0, 4.8, "time (s)", "DI", 18)
        VGroup(ax, labs).move_to([-0.8, -0.6, 0])
        self.play(Create(ax), FadeIn(labs))
        cols = {"NUS": BLUE_C, "NUR": GREEN_C, "NUC": PURPLE_C, "SUC": ACCENT}
        cs = VGroup()
        for k, seq in TABLE_3_5.items():
            p = step_points(seq, 16.0)
            cs.add(curve(ax, np.array([a for a, b in p]), np.array([b for a, b in p]), cols[k], 4))
        lg = legend([(k, cols[k]) for k in cols], 20).move_to([5.6, -1.4, 0])
        coll = DashedLine(ax.c2p(0, 25), ax.c2p(16, 25), color=RED_C, stroke_width=2)
        cl = Text("collapse: 25", font_size=18, color=RED_C).next_to(coll, UP, buff=0.05).align_to(coll, RIGHT)
        sk = Text("steps at the Table 3.5 times; the slow creep between steps is not in the text", font_size=17, color=MUTED).next_to(hd, DOWN, buff=0.12)
        self.say("Plot the index against time, and you see the jumps. N U S and N U R leap from yielding all the way to "
                 "collapse during the very first big swing, at around 3 seconds. N U C reaches yielding and spalling in "
                 "the first swing, then buckling and collapse in the second, at around 6 seconds. And S U C climbs in "
                 "separate steps, at separate swings, until crushing and buckling arrive together near 12 seconds.")
        self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.3), FadeIn(lg), Create(coll), FadeIn(cl), FadeIn(sk), run_time=4)
        self.sync()
        fin = VGroup(Text("all four end at DI = 36", font_size=28, color=RED_C),
                     Text("scenario 16 in Table 3.2:", font_size=22, color=INK),
                     Text("C + Y + S + B + Cr, collapse", font_size=22, color=INK)).arrange(DOWN, buff=0.12)
        # the empty corner under the curves after 12.6 s, plus the legend's space once the
        # legend fades out (the four curves are known by then)
        left, right = ax.c2p(12.6, 0)[0], config.frame_width / 2 - 0.2
        if fin.width > right - left:
            fin.scale_to_fit_width(right - left)
        fin.move_to([(left + right) / 2, ax.c2p(0, 11)[1], 0])
        self.say("All four end at 36: cracking, yielding, spalling, buckling and crushing. Collapse. And here's why that "
                 "matters for real life. After an earthquake, an inspector can't know the sequence, but they can see "
                 "which damage states are there, add up the U D I N, and get the same Q D I. The field check and the "
                 "analysis speak the same language.")
        self.play(FadeOut(lg), FadeIn(fin))
        self.sync()
        self.clear_all()


# =============================================================================
class C3S12_ParkAngComparison(LectureScene):
    def construct(self):
        self.section_title("3.5.3", "Against the champion", "the Park-Ang damage index")
        self.clear_all()
        self.set_corner("3.5.3  Park-Ang comparison")
        hd = self.headline("Eq 3.19  Park-Ang, extended to two directions")
        self.play(FadeIn(hd))
        self.say("Every new method has to face the champion. For damage indices, the champion is Park and Ang, 1985. "
                 "It's used everywhere. Recent studies extend it to two directions by combining the x and y indices with "
                 "the square root of the sum of the squares.")
        e319 = MathTex(r"DI_{PA,i} = \begin{cases}\max\left[DI_{PA,i-1},\ \sqrt{DI_{PA,x,i}^2 + DI_{PA,y,i}^2}\right] & < 1 \\ 1.0 & \ge 1\end{cases}",
                       font_size=38).move_to([0, 1.6, 0])
        e3191 = MathTex(r"DI_{PA,x,i} = \frac{\delta_{x,i}}{\delta_{x,u}} + \frac{\beta_x}{V_{x,Y}\,\delta_{x,u}}\int dE_{x,i}",
                        font_size=38).next_to(e319, DOWN, buff=0.5)
        self.play(Write(e319))
        self.play(Write(e3191))
        self.sync()
        parts = VGroup(
            box_label("how far it swayed\ncompared with its ultimate sway", BLUE_C, 24, w=5.4, h=1.6),
            box_label("how much energy it soaked up\nin plastic cycles, scaled by β", RED_C, 24, w=5.4, h=1.6),
        ).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.6)
        self.say("Each direction's index has two parts. How far the pier swayed, compared with the most it can sway. "
                 "Plus how much energy it soaked up in plastic cycles, scaled by an empirical factor beta, which "
                 "depends on the slenderness, the axial load, and the reinforcement. Zero is undamaged. One is "
                 "collapse. A smooth, continuous scale.")
        self.play(LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        hd = self.headline("Fig 3.20  Two ways to describe the same damage")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 16, 2], [0, 1.1, 0.2], 8.4, 4.6, "time (s)", "damage index", 18)
        VGroup(ax, labs).move_to([-1.8, -0.6, 0])
        seq = TABLE_3_5["NUS"]
        p = step_points(seq, 16.0)
        prop = curve(ax, np.array([a for a, b in p]), np.array([b / 36 for a, b in p]), ACCENT, 4)
        tt = np.linspace(0, 16, 200)
        pa = 0.92 / (1 + np.exp(-(tt - 3.3) * 2.2)) + 0.06 * np.clip(tt - 4, 0, None) / 12
        pa = np.maximum.accumulate(np.minimum(pa, 1.0))
        pac = DashedVMobject(curve(ax, tt, pa, BLUE_C, 4), num_dashes=60)
        lg = legend([("proposed DI / 36", ACCENT), ("Park-Ang (sketch)", BLUE_C)], 20).move_to([4.6, 0.8, 0])
        self.say("For comparison only, the thesis divides the new index by 36, the collapse value these piers reached, "
                 "so both run from zero to one. The new index climbs in jumps, one jump per new damage state, and a "
                 "slow creep in between. Park Ang climbs smoothly. Here's N U S. The blue curve is a sketch of the "
                 "shape, because the thesis gives its values only as a figure.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(prop), Create(pac), FadeIn(lg), run_time=3)
        self.sync()
        dot = Dot(ax.c2p(4.0, 0.77), color=WHITE)
        dl = Text("NUS at about 4 s: DI_PA = 0.77", font_size=20, color=INK).next_to(dot, RIGHT, buff=0.2)
        dl.add_background_rectangle(color=BG, opacity=0.9)
        self.say("Now, at about 4 seconds, the experimenters saw the first spalling in N U S. Park Ang says 0.77 at that "
                 "moment. So what does 0.77 mean?")
        self.play(FadeIn(dot, scale=2), FadeIn(dl))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 3.6  What does a Park-Ang number mean? (Su et al. 2017)")
        self.play(FadeIn(hd))
        nl = NumberLine(x_range=[0, 1, 0.1], length=11, color=MUTED, include_numbers=True, font_size=20,
                        decimal_number_config={"num_decimal_places": 1}).shift(DOWN * 2.0)
        bands = [(0.05, 0.25, "cracking and yielding", BLUE_C), (0.20, 0.60, "spalling", GREEN_C),
                 (0.40, 0.85, "significant spalling", ACCENT), (0.60, 1.00, "buckling and fracture", RED_C)]
        bg = VGroup()
        for k, (a, b, nm, c) in enumerate(bands):
            r = Rectangle(width=nl.n2p(b)[0] - nl.n2p(a)[0], height=0.42, color=c, fill_color=c, fill_opacity=0.35)
            r.move_to([(nl.n2p(a)[0] + nl.n2p(b)[0]) / 2, -1.2 + k * 0.7, 0])
            t = Text(f"{nm}  {a:.2f} to {b:.2f}", font_size=20, color=c).next_to(r, RIGHT if k == 0 else LEFT, buff=0.15)  # keeps labels clear of the 0.77 line
            bg.add(VGroup(r, t))
        self.say("Su and colleagues calibrated Park Ang against experiments, and found which ranges of the index go with "
                 "which damage. Cracking and yielding, 0.05 to 0.25. Spalling, 0.2 to 0.6. Significant spalling, 0.4 to "
                 "0.85. Buckling and fracture, 0.6 to 1.")
        self.play(Create(nl), LaggedStart(*[FadeIn(b) for b in bg], lag_ratio=0.3))
        self.sync()
        line = DashedLine(nl.n2p(0.77) + DOWN * 0.1, nl.n2p(0.77) + UP * 3.1, color=WHITE)
        lt = Text("0.77", font_size=24, color=WHITE).next_to(line, UP, buff=0.05)
        self.say("Now drop 0.77 onto it. It hits significant spalling. And buckling and fracture. All at once! The "
                 "number can't tell you which damage happened. That's shortcoming number one: the ranges overlap.")
        self.play(Create(line), FadeIn(lt))
        self.play(Indicate(bg[2]), Indicate(bg[3]))
        self.sync()
        self.clear_all()

        hd = self.headline("Three shortcomings of a smooth 0-to-1 scale")
        self.play(FadeIn(hd))
        sh = VGroup(
            box_label("1  overlapping ranges\none number, several\npossible damage states", RED_C, 24, w=4.1, h=2.4),
            box_label("2  one sequence assumed\nthe ranges fit one order;\n64 orders exist (Table 3.3)", ACCENT, 24, w=4.1, h=2.4),
            box_label("3  no 3D version\nno procedure or calibration\nfor tri-directional shaking", PURPLE_C, 24, w=4.1, h=2.4),
        ).arrange(RIGHT, buff=0.2).shift(UP * 0.4)
        self.say("Shortcoming two: the calibrated ranges assume one damage order. But we counted 64 possible orders. For "
                 "any other order, the ranges would need recalibrating, with new experiments. Shortcoming three: there's "
                 "no detailed procedure for Park Ang under three-directional shaking, and no experiments to calibrate it. "
                 "So it ends up specific to one structure and one kind of loading, not universal.")
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sh], lag_ratio=0.35))
        self.sync()
        self.why("So why does a jumpy, non-consecutive scale beat a smooth one?",
                 ["the integer part names the damage states, so there are no overlaps",
                  "it doesn't care which order they came in",
                  "it needs no experimental calibration: the fences come from the strains"],
                 q_say="So the smooth scale loses. But why does a jumpy one win?",
                 a_say="Because the integer part literally names the damage states. No overlaps, ever. It doesn't care which "
                       "of the 64 orders the damage came in. And it needs no experiments to calibrate, because the fences "
                       "come straight from the strains. Smoothness looked like a feature, but it was hiding the "
                       "information.")
        self.clear_all()


# =============================================================================
class C3S13_DesignApplication(LectureScene):
    def construct(self):
        self.section_title("3.6", "Putting it to work", "performance-based design with the new index")
        self.clear_all()
        self.set_corner("3.6  Design application")
        hd = self.headline("Fig 3.21  A design loop built around the index")
        self.play(FadeIn(hd))
        steps = [
            ("1  Identify the bridge's importance class", BLUE_C),
            ("2  Pick the earthquake intensity (Table 3.7)", BLUE_C),
            ("3  Read the target: QDIpref and DIpref", BLUE_C),
            ("4  Analyse and design to the codes", MUTED),
            ("5  Select and scale ground motions, all 3 directions", MUTED),
            ("6  Uni-NSA → damage envelope", GREEN_C),
            ("7  Tri-NRHA", GREEN_C),
            ("8  Estimate the damage index DI", GREEN_C),
            ("9  Is DI within DIpref?", ACCENT),
        ]
        col = VGroup(*[box_label(s, c, 23, w=7.8, h=0.56) for s, c in steps]).arrange(DOWN, buff=0.07).move_to([-1.9, -0.5, 0])
        arr_no = CurvedArrow(col[-1].get_right() + RIGHT * 0.05, col[3].get_right() + RIGHT * 0.05, angle=PI / 2.2, color=RED_C)
        nol = Text("no: revise design\nand detailing", font_size=22, color=RED_C).next_to(arr_no, RIGHT, buff=0.15)
        yes = Text("yes: next intensity, until all are satisfied", font_size=20, color=GREEN_C).next_to(col[-1], DOWN, buff=0.1)
        self.say("So how does a designer actually use all this? Figure three point twenty one. Pick the bridge's "
                 "importance class and an earthquake intensity, and read off the target damage. Design the pier to the "
                 "codes as usual. Then the new part, steps six to eight: build the damage envelope, run the "
                 "three-directional analysis, get the damage index. Step nine: is it within the target? If not, "
                 "revise the design and go round again. If yes, move to the next earthquake intensity.")
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in col], lag_ratio=0.15), run_time=3)
        self.play(Create(arr_no), FadeIn(nol), FadeIn(yes))
        self.sync()
        self.clear_all()

        hd = self.headline("Table 3.7  Targets: preferred QDI and DI (demonstration)")
        self.play(FadeIn(hd))
        rows = [("Normal", ("Slight", "[1, 5)"), ("Moderate", "[6, 11)"), ("Extensive", "[18, 25)")),
                ("Important", ("None", "[0, 1)"), ("Slight", "[1, 5)"), ("Moderate", "[6, 11)")),
                ("Critical", ("None", "[0, 1)"), ("None", "[0, 1)"), ("Slight", "[1, 5)"))]
        grid = VGroup()
        for i, (cls, *cells) in enumerate(rows):
            y = 0.9 - i * 1.15
            grid.add(Text(cls, font_size=24, color=INK).move_to([-4.6, y, 0]))
            for j, (q, rng) in enumerate(cells):
                x = -1.6 + j * 3.1
                bx = RoundedRectangle(width=2.8, height=0.95, corner_radius=0.1, color=QCOL[q], fill_color=QCOL[q], fill_opacity=0.18).move_to([x, y, 0])
                grid.add(VGroup(bx, VGroup(Text(q, font_size=22, color=QCOL[q]), Text(rng, font_size=18, color=INK)).arrange(DOWN, buff=0.06).move_to(bx)))
        heads = VGroup(*[Text(t, font_size=22, color=ACCENT).move_to([-1.6 + j * 3.1, 1.95, 0]) for j, t in enumerate(["minor quake", "moderate quake", "major quake"])])
        self.say("Table three point seven gives example targets. A normal bridge may suffer slight damage in a minor "
                 "earthquake, moderate in a moderate one, and extensive in a major one. An important bridge, one step "
                 "better. A critical bridge, like one on a hospital route, should be untouched in minor and moderate "
                 "earthquakes, and only slightly damaged in a major one. And these are just demonstration values. Any "
                 "authority can write its own.")
        self.play(FadeIn(heads), LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.08), run_time=3)
        self.sync()
        self.clear_all()

        hd = self.headline("Table 3.8  Five study piers")
        self.play(FadeIn(hd))
        hdrs = ["CP897", "CP847", "P921", "SP1", "SP6"]
        data = [
            ["metro, India", "metro, India", "metro, India", "designed (zone VI)", "designed (zone VI)"],
            ["rect. 2.4 × 2.2 m", "circle D 2.1 m", "circle D 2.1 m", "square 1.3 m", "square 2.6 m"],
            ["9.28 m", "10.01 m", "12.48 m", "10.00 m", "10.00 m"],
            ["60", "60", "60", "35", "35"],
            ["1.31%", "1.39%", "1.53%", "3.89%", "0.78%"],
            ["0.265 m", "0.500 m", "0", "0", "0"],
            ["Important", "Important", "Important", "Normal", "Normal"],
            ["Moderate in major", "Moderate in major", "Moderate in major", "Moderate in moderate", "Moderate in moderate"],
        ]
        rlab = ["source", "section", "height", "fck (MPa)", "bars", "deck offset e", "class", "target QDI"]
        tbl = Table(data, row_labels=[Text(r, font_size=20, color=MUTED) for r in rlab],
                    col_labels=[Text(h, font_size=22, color=ACCENT) for h in hdrs],
                    include_outer_lines=False, element_to_mobject=lambda s: Text(s, font_size=19, color=INK),
                    line_config={"stroke_color": MUTED, "stroke_width": 1}, h_buff=0.35, v_buff=0.17)
        tbl.scale_to_fit_width(12.6).shift(DOWN * 0.35)
        if tbl.height > 5.6:
            tbl.scale_to_fit_height(5.6)
        self.say("Five piers. Three come from a real metro rail project in India: CP897, rectangular, and CP847 and P921, "
                 "circular. Two of them carry the deck off-centre. And two are designed for this study, for the highest "
                 "zone of India's draft hazard map. SP1 is our old friend, the 1.3 metre square pier, slim, with lots of "
                 "steel, 3.89 percent. SP6 is stocky, 2.6 metres, with little steel, 0.78 percent. A high axial load "
                 "design against a low one.")
        self.play(FadeIn(tbl))
        self.sync()
        mot = para("Each pier: 20 far-fault and 20 near-fault ground motions, selected and scaled by the methods of "
                   "Chapter 4. The typical value used is the 84th percentile DI of each suite.", size=22, width=11.5).to_edge(DOWN, buff=0.25)
        mot.add_background_rectangle(color=BG, opacity=0.92)
        self.say("Each pier faces twenty far-fault and twenty near-fault earthquake records, chosen and scaled with the "
                 "methods of chapter four. And from the twenty results, the thesis takes the 84th percentile damage "
                 "index as a reasonable estimate: a value exceeded by only about one record in six.")
        self.play(FadeIn(mot))
        self.sync()
        self.clear_all()

        # results chart
        hd = self.headline("Figs 3.22 to 3.25  The 84th percentile damage index")
        self.play(FadeIn(hd))
        res = [("CP897", 4.28, 4.24), ("CP847", 1.95, 4.69), ("P921", 4.14, 4.23), ("SP1", 10.97, 22.56), ("SP6", 1.93, 22.65)]
        ax, labs = plot_axes([0, 5, 1], [0, 26, 5], 9.4, 4.6, "", "DI (84th percentile)", 18, numbers=False)
        VGroup(ax, labs).move_to([-0.6, -0.5, 0])
        yt = VGroup(*[Text(str(v), font_size=16, color=MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 5, 10, 15, 20, 25)])
        bandsq = [(1, 5, "Slight", BLUE_C), (6, 11, "Moderate", GREEN_C), (18, 25, "Extensive", ACCENT)]
        bb = VGroup(*[VGroup(Rectangle(width=ax.c2p(5, 0)[0] - ax.c2p(0, 0)[0], height=ax.c2p(0, b)[1] - ax.c2p(0, a)[1], stroke_width=0,
                                       fill_color=c, fill_opacity=0.08).move_to([(ax.c2p(0, 0)[0] + ax.c2p(5, 0)[0]) / 2, (ax.c2p(0, a)[1] + ax.c2p(0, b)[1]) / 2, 0]),
                             Text(n, font_size=18, color=c).next_to(ax.c2p(5, (a + b) / 2), RIGHT, buff=0.15)) for a, b, n, c in bandsq])
        bars = VGroup()
        names = VGroup()
        for i, (nm, ff, nf) in enumerate(res):
            x0 = i + 0.5
            for dx, v, c in ((-0.17, ff, BLUE_C), (0.17, nf, RED_C)):
                bot, top = ax.c2p(x0 + dx, 0), ax.c2p(x0 + dx, v)
                b = Rectangle(width=0.3, height=max(top[1] - bot[1], 0.01), color=c, fill_color=c, fill_opacity=0.8).move_to([(bot[0]), (bot[1] + top[1]) / 2, 0])
                t = Text(f"{v:.2f}", font_size=14, color=INK).next_to(b, UP, buff=0.05)
                bars.add(VGroup(b, t))
            names.add(Text(nm, font_size=18, color=INK).next_to(ax.c2p(x0, 0), DOWN, buff=0.15))
        lg = legend([("far-fault", BLUE_C), ("near-fault", RED_C)], 20)
        lg.move_to(ax.c2p(0.9, 22.5))
        self.say("Here are the results. Blue for far-fault motions, red for near-fault. First, near-fault motions are "
                 "harsher for every pier, which is what past earthquakes have shown too.")
        self.play(Create(ax), FadeIn(labs), FadeIn(yt), FadeIn(bb), FadeIn(names))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), FadeIn(lg), run_time=3)
        self.sync()
        self.say("The three metro piers sit around 4: cracking and yielding, slight to moderate. Their target was "
                 "moderate in a major earthquake, so they pass. And look at CP847. Far-fault, 1.95, but near-fault, "
                 "4.69. Why do the off-centre decks matter? Because an eccentric deck puts a bending moment at the base "
                 "even when the pier is standing still, under its own weight. The earthquake starts from a head start.")
        self.play(Indicate(VGroup(bars[0], bars[1], bars[2], bars[3], bars[4], bars[5])))
        self.sync()
        self.say("Now SP1 and SP6. Far-fault: SP1 gets 10.97, moderate, and stocky SP6 only 1.93, slight. Near-fault: "
                 "both jump to about 22.6. Buckling, extensive damage. And here's the twist. Under near-fault motions, "
                 "stocky SP6 collapsed in three of the twenty records, while slim SP1 collapsed in only one.")
        self.play(Indicate(VGroup(bars[6], bars[7], bars[8], bars[9])))
        cnt = VGroup(Text("collapses, near-fault:  SP1 1 of 20,  SP6 3 of 20", font_size=22, color=RED_C)).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(cnt))
        self.sync()
        self.why("Why does the stocky pier, the one that barely cracked, collapse more often?",
                 ["SP1 has 3.89% steel: lots of overstrength and a gentle softening after the peak",
                  "SP6 has only 0.78% steel: stiff and strong at first, but little reserve once it is damaged",
                  "a big section protects in small quakes; enough steel protects from collapse in big ones"],
                 q_say="Wait, why? The stocky pier barely cracked under far-fault motions. Why does it collapse more?",
                 a_say="Because size and steel do different jobs. The big section makes SP6 stiff and strong, so small "
                       "earthquakes barely touch it. But with only 0.78 percent steel, once it's badly damaged, there's "
                       "little reserve left, and it softens fast. SP1's 3.89 percent steel gives it overstrength and a "
                       "gentle decline. The lesson: a stocky section protects you in minor quakes, but you still need "
                       "enough steel to stop collapse in the big ones.")
        self.clear_all()

        hd = self.headline("The method catches the order changing, too")
        self.play(FadeIn(hd))
        sq = VGroup(
            Text("metro piers:  DSN 2 (C, Y)  or  DSN 4 (C, Y, S)", font_size=24, color=INK),
            Text("SP1, SP6 collapse through:  DSN 19 (C, Y, S, B, Cr)", font_size=24, color=RED_C),
            Text("SP1 without collapse:  DSN 4 (C, Y, S)  or  DSN 6 (C, S, Y)", font_size=24, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        self.say("And the sequences. The metro piers stop at cracking and yielding, or add spalling. The two study piers, "
                 "when they collapse, go through D S N 19, the classic order. But look at SP1 without collapse. "
                 "Sometimes cracking, yielding, spalling. Sometimes cracking, spalling, then yielding! The vertical "
                 "shaking squeezes the pier harder, spalling jumps ahead of yielding, and the method sees it.")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in sq], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        # highlights
        self.set_corner("3.7  Highlights")
        hd = self.headline("3.7  What makes this method special")
        self.play(FadeIn(hd))
        hl = VGroup(
            box_label("no assumed damage order,\nno experimental calibration,\nfaster than 3D finite elements", BLUE_C, 24, w=4.1, h=2.4),
            box_label("works for 1, 2 and 3\ndirections of shaking", GREEN_C, 24, w=4.1, h=2.4),
            box_label("QDI names can be rewritten\nfor any performance\nobjectives", ACCENT, 24, w=4.1, h=2.4),
        ).arrange(RIGHT, buff=0.2).shift(UP * 0.8)
        self.say("Let's collect the highlights. One: the method assumes no damage order and needs no experimental "
                 "calibration, yet it's far cheaper than a full 3D finite element model. Two: it works for one, two or "
                 "three directions of shaking. Three: the Q D I names are flexible. Any design code can redefine them.")
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in hl], lag_ratio=0.3))
        self.sync()
        tip = VGroup(
            Text("Bonus: the envelope is a design tool by itself", font_size=26, color=ACCENT),
            para("Fences pinched along the diagonal show a weak direction. Fix: put more bars in the corners to delay "
                 "fracture, and round off the sharp corners to delay spalling.", size=22, width=11.5),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        self.say("And a bonus. Remember the fences pinching in along the diagonals? Just looking at the envelope tells "
                 "you the section's weak direction. The thesis suggests a fix: put extra bars in the corners to delay "
                 "fracture along the diagonal, and round off the sharp corners to delay spalling. The envelope isn't "
                 "just a measuring tool. It's a design tool.")
        self.play(FadeIn(tip))
        self.sync()
        self.clear_all()

        # bridge to chapter 4
        hd = self.headline("Next: from damage to risk")
        self.play(FadeIn(hd))
        q = VGroup(Text("“In dealing with earthquakes, we must contend with appreciable", font_size=24, color=INK),
                   Text("probabilities that failure will occur in the near future…”", font_size=24, color=INK),
                   Text("— Newmark and Rosenblueth", font_size=22, color=ACCENT)).arrange(DOWN, buff=0.15).shift(UP * 1.4)
        fr = para("A fragility curve needs a yes-or-no answer for each analysis: was this damage state reached? The "
                  "final UDIN of each run tells you exactly which states were reached.", size=22, width=11).shift(DOWN * 0.6)
        self.say("One last thing, and it's the bridge to chapter four. Modern design is moving to probability. To draw a "
                 "fragility curve, you need a plain yes or no from every analysis: was this damage state reached or not? "
                 "And the final U D I N gives exactly that, for every state at once. Chapter four opens with a quote "
                 "from Newmark and Rosenblueth: in dealing with earthquakes, we must contend with appreciable "
                 "probabilities that failure will occur in the near future. So next time, we stop asking only how "
                 "damaged, and start asking: how likely?")
        self.play(FadeIn(fr))
        self.play(FadeIn(q))
        self.sync()
        self.check("Under near-fault shaking, which pier collapses more often?",
                   ["(b) SP6. Its big section keeps it stiff and strong in small quakes,",
                    "but with only 0.78% steel it has little reserve once it is badly damaged."],
                   q_say="Pick one. Under near-fault shaking, which pier collapses more often?",
                   a_say="Option b, the stocky S P six. Its big section makes it stiff and strong, so small earthquakes "
                         "barely touch it. But with only zero point seven eight percent steel, there's little reserve once "
                         "it's badly damaged.",
                   options=["SP1: slender, with 3.89% longitudinal steel", "SP6: stocky, with 0.78% longitudinal steel"])
        self.recap(["Verified on four shake-table piers: same scenario, same order, close times",
                    "3D shaking changed the order (SUC: DSN 21), and the method caught it",
                    "Park-Ang: overlapping ranges, one order assumed, no 3D calibration",
                    "Design loop: target QDI and DI, check, revise",
                    "Near-fault motions hurt more; enough steel prevents collapse",
                    "Final UDIN = yes/no for every damage state: ready for fragility"],
                   "Chapter three in one breath, well, a few breaths. The method was checked on four real shake-table "
                   "piers: same damage, same order, close timings. When the shaking went three-dimensional, the order "
                   "changed, and the method caught it. Park Ang can't tell overlapping damage apart, assumes one order, "
                   "and has no 3D calibration. The new index slots straight into a design loop. Near-fault motions hurt "
                   "more, and enough steel keeps a damaged pier standing. And the final U D I N is a ready-made yes or "
                   "no for every damage state. See you in chapter four, where we turn damage into risk!")
