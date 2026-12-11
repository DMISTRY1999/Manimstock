"""Chapter 6, part B: 6.2 Conclusions and 6.3 Recommendations.

C6S05  6.2 (1) Damage: 18 scenarios and 64 sequences counted live from Table 3.2, no calibration
       needed for uni-, bi- or tri-directional analysis, and the three uses of QDI and DI
C6S06  6.2 (2) Risk: why the vertical matters near a fault, why 3Cb wins, PGA for stiff piers and
       SA at 2 to 3 times T1 for flexible ones (the softening story)
C6S07  6.2 (3) Design: Table 5.4's verdicts counted live, the IRC tie rule too much and too
       little, and P as the knob that matters most (sensitivities computed from Eq 5.2)
C6S08  6.3 Recommendations: (1)(a) to (c) and (2)(a), the axial-stress ranges by zone

What is illustrative: the vertical-shaking trace in C6S06 (shape only, not a recorded motion) and
the damage-plane sketches. Counts, verdicts, sensitivities and tie values are computed.
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.design import *  # noqa: E402,F401,F403
from common.damage import DAMAGE_SCENARIOS, valid_routes, qdi, STATE_NAMES  # noqa: E402
from common.risk import is1893_horizontal, EFFICIENT_IM  # noqa: E402
from ch03_damage.plotting import plot_axes  # noqa: E402

ORANGE_C = "#ff9f43"
QCOL = {"None": MUTED, "Slight": BLUE_C, "Moderate": GREEN_C, "Extensive": ACCENT, "Collapse": RED_C}
VCOL = {"high": RED_C, "ok": GREEN_C, "low": BLUE_C}


def scenario_layers():
    """Damage scenarios of Table 3.2 (no 'ND'), grouped by how many states they hold."""
    lay = {}
    for lab, u, q in DAMAGE_SCENARIOS:
        if u == 0:
            continue
        lay.setdefault(len(lab.split("+")), []).append((lab, u, q))
    return [lay[k] for k in sorted(lay)]


# =============================================================================
class C6S05_ConcDamage(LectureScene):
    def construct(self):
        self.section_title("6.2 (1)", "Conclusions: damage", "what Chapter 3 found")
        self.clear_all()
        self.set_corner("6.2 (1)  Conclusions: damage")

        hd = self.headline("(a) Six states → how many combinations?")
        self.play(FadeIn(hd))
        self.say("On to the conclusions. Section six point two. This is what was actually found. And the first one "
                 "is a counting puzzle, so let's play along. Six damage states. How many different combinations "
                 "can a damaged pier be in? Have a guess.")
        self.wait(1.0)
        self.sync(0.8)
        naive = VGroup(Text("2⁶ = 64 on/off patterns ... ", font_size=30, color=MUTED),
                       Text("but most are physically impossible", font_size=26, color=RED_C)
                       ).arrange(DOWN, buff=0.2).next_to(hd, DOWN, buff=0.4)
        self.say("If each state were just on or off, two to the six: sixty four patterns. But most of those can't "
                 "happen. A bar can't buckle unless the cover has spalled off first. Concrete doesn't crush "
                 "untouched. Physics throws most of them out.")
        self.play(FadeIn(naive[0]))
        self.play(FadeIn(naive[1]))
        self.sync()
        layers = scenario_layers()
        cols = VGroup()
        for lay in layers:
            col = VGroup(*[box_label(f"{lab}   {u}", QCOL[q], 22, w=2.2, h=0.62, fill=0.2) for lab, u, q in lay]
                         ).arrange(DOWN, buff=0.14)
            cols.add(col)
        cols.arrange(RIGHT, buff=0.3, aligned_edge=UP)
        if cols.width > 12.4:
            cols.scale_to_fit_width(12.4)
        cols.next_to(naive, DOWN, buff=0.35).set_x(0)
        n = sum(len(l) for l in layers)
        self.say(f"What survives is the list of Table three point two. Count them with me, grouped by how many "
                 f"states are attained at once. One state, two states, three, four, five. That's {n} independent "
                 f"damage scenarios. Each one has its own number, the U D I N, and a colour for how bad it is.")
        for c in cols:
            self.play(LaggedStart(*[FadeIn(b, scale=0.85) for b in c], lag_ratio=0.1), run_time=0.9)
        big = Text(f"{n} scenarios", font_size=44, color=ACCENT, weight=BOLD).move_to(naive)
        self.play(FadeOut(naive), FadeIn(big, scale=1.3))
        self.sync()
        key = VGroup(*[VGroup(Square(0.22, fill_color=c, fill_opacity=0.8, stroke_width=0), Text(q, font_size=18, color=c)
                              ).arrange(RIGHT, buff=0.1) for q, c in QCOL.items() if q != "None"]
                     ).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(key))
        self.wait(1)
        self.sync()
        self.clear_all()

        # ---------------------------------------------- the 64 sequences, counted on a graph
        hd = self.headline("And the order they happen in: sequences")
        self.play(FadeIn(hd))
        routes, succ = valid_routes()
        ends = Counter(r[-1] for r in routes)
        lab = {u: (l, q) for l, u, q in DAMAGE_SCENARIOS if u}
        pos = {}
        nodes = VGroup()
        xs = np.linspace(-5.4, 5.4, len(layers))
        for i, lay in enumerate(layers):
            ys = np.linspace(1.8, -2.2, len(lay)) if len(lay) > 1 else [0.0]
            if len(lay) == 2:
                ys = [0.9, -0.9]
            if len(lay) == 4:
                ys = [1.8, 0.45, -0.9, -2.2]
            for (l, u, q), y in zip(lay, ys):
                b = box_label(f"{l}", QCOL[q], 18, w=1.95, h=0.5, fill=0.2).move_to([xs[i], y, 0])
                nodes.add(b)
                pos[u] = b
        edges = VGroup()
        for u, vs in succ.items():
            for v in vs:
                edges.add(Line(pos[u].get_right(), pos[v].get_left(), color=MUTED, stroke_width=1.5, stroke_opacity=0.6))
        self.say("Now, damage doesn't arrive all at once. It arrives in an order. Cracking first, then yielding, "
                 "then spalling, and so on. The rule is simple: each step adds exactly one new state. Draw every "
                 "allowed step as an arrow, and you get this map.")
        self.play(FadeIn(nodes), run_time=1.2)
        self.play(Create(edges), run_time=2)
        self.sync()
        self.say("A damage sequence is any walk along these arrows, starting from cracking or from spalling alone, "
                 "and stopping anywhere. So how many walks are there? Here's a neat trick. Write, on each box, how "
                 "many walks end there. A start box gets one. Every other box adds up the numbers of the boxes "
                 "pointing at it.")
        self.sync()
        counts = VGroup()
        for u, b in pos.items():
            c = Text(str(ends[u]), font_size=20, color=BG, weight=BOLD)
            circ = Circle(radius=0.2, fill_color=INK, fill_opacity=1, stroke_width=0)
            g = VGroup(circ, c).next_to(b, UP, buff=0.02).shift(RIGHT * 0.65)
            c.move_to(circ)
            counts.add(g)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in counts], lag_ratio=0.12), run_time=3)
        tot = sum(ends.values())
        n1 = sum(1 for r in routes if r[0] == 1)
        n6 = sum(1 for r in routes if r[0] == 6)
        res = Text(f"add them all: {tot} damage sequences  ({n1} start with cracking, {n6} with spalling)",
                   font_size=24, color=ACCENT).to_edge(DOWN, buff=0.5)
        self.say(f"Add every number up, and you get {tot}. Sixty four independent damage sequences, exactly what the "
                 f"thesis says. {n1} of them start with cracking, and {n6} start with the cover spalling off first, "
                 f"which happens when the axial squeeze is high.")
        self.play(FadeIn(res))
        self.sync()
        tn = Text("Three printed rows of Table 3.3 break the one-step rule; the three walks missing from it are "
                  "used instead (see Chapter 3).", font_size=18, color=MUTED).next_to(res, UP, buff=0.15)
        if tn.width > 12.6:
            tn.scale_to_fit_width(12.6)
        self.say("And remember the detective note from Chapter Three: three printed rows of Table three point three "
                 "broke that one step rule. The counting trick tells you exactly which three walks they should be.")
        self.play(FadeIn(tn))
        self.sync()
        self.clear_all()

        # (b) no calibration
        hd = self.headline("(b) Uni-, bi- or tri-directional: no calibration needed")
        self.play(FadeIn(hd))
        left = VGroup(Text("a typical damage index", font_size=26, color=RED_C, weight=BOLD),
                      Text("DI = δ/δu + β ∫dE / (Fy δu)", font_size=26),
                      para("β must be fitted to tests, for one direction of loading", size=22, width=5.2, color=MUTED)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        right = VGroup(Text("the envelope method", font_size=26, color=GREEN_C, weight=BOLD),
                       Text("strains → rings → DI", font_size=26),
                       para("rings come from the section's own mechanics, in every direction at once",
                            size=22, width=5.2, color=MUTED)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        VGroup(left, right).arrange(RIGHT, buff=1.0, aligned_edge=UP).shift(UP * 0.3)
        self.say("Conclusion b. The method works for one, two or three directional analysis, without any prior "
                 "experimental calibration. Why is that a big deal? A classic index like Park and Ang has a fudge "
                 "factor, beta, that has to be fitted to lab tests. Usually tests pushed in one direction.")
        self.play(FadeIn(left, shift=RIGHT * 0.2))
        self.sync()
        self.say("The envelope method doesn't need one. Its rings come straight from the section's own material "
                 "strains, worked out in every direction. Nothing to fit. So a pier shaken diagonally, or in all "
                 "three directions, is handled with no extra test data.")
        self.play(FadeIn(right, shift=LEFT * 0.2))
        self.sync()
        self.clear_all()

        # (c) three uses
        hd = self.headline("(c) One method, three jobs")
        self.play(FadeIn(hd))
        jobs = VGroup()
        for t, d, c in (("(i) design stage", "set the goal as a QDI:\n“no worse than Moderate”", BLUE_C),
                        ("(ii) analysis", "a number, the DI:\nscenario + how far into it", PURPLE_C),
                        ("(iii) after a quake", "an inspector writes down\ninteger values on site", GREEN_C)):
            jobs.add(VGroup(Text(t, font_size=26, color=c, weight=BOLD), Text(d, font_size=21, color=INK, line_spacing=0.9)
                            ).arrange(DOWN, buff=0.2))
        jobs.arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(hd, DOWN, buff=0.5)
        self.say("Conclusion c. The same method does three jobs. At the design stage, you set your goal as a "
                 "qualitative damage identifier: say, no worse than moderate. In analysis, you get a number, the "
                 "damage index, which tells you the scenario and how far into it you are. And after a real "
                 "earthquake, an inspector can walk up to a pier and assign integers to what they see.")
        self.play(LaggedStart(*[FadeIn(j, shift=UP * 0.2) for j in jobs], lag_ratio=0.35))
        self.sync()
        nl = NumberLine(x_range=[0, 45, 5], length=11.5, include_numbers=True, font_size=20, color=MUTED).shift(DOWN * 1.6)
        bands = VGroup()
        for a, b, q in ((0, 1, "None"), (1, 5, "Slight"), (5, 11, "Moderate"), (11, 25, "Extensive"), (25, 45, "Collapse")):
            r = Rectangle(width=nl.n2p(b)[0] - nl.n2p(a)[0], height=0.35, fill_color=QCOL[q], fill_opacity=0.45, stroke_width=0)
            r.move_to((nl.n2p(a) + nl.n2p(b)) / 2 + UP * 0.3)
            t = Text(q, font_size=16, color=QCOL[q]).next_to(r, UP, buff=0.06)
            bands.add(VGroup(r, t) if q != "None" else VGroup(r))
        self.play(Create(nl), FadeIn(bands))
        seen = [("C", "Y", "S"), ("S", "B"), ("C", "Y", "S", "Cr", "B")]
        self.say("Let's try being the inspector. You see cracks, yielded bars and the cover gone. Cracking is one, "
                 "yielding three, spalling six. Ten. Moderate. Next pier: spalled cover with a buckled bar, no "
                 "cracking recorded. Six plus twelve, eighteen. Extensive. And this one: everything, crushed core "
                 "and buckled bars. Thirty six. That's collapse territory.")
        mk = None
        for s in seen:
            u = sum({"C": 1, "Y": 3, "S": 6, "B": 12, "Cr": 14, "F": 21}[k] for k in s)
            arrow = Arrow(nl.n2p(u) + DOWN * 1.0, nl.n2p(u) + DOWN * 0.1, buff=0, color=INK)
            t = Text(f"{' + '.join(s)} = {u}  →  {qdi(u)}", font_size=22, color=QCOL[qdi(u)]).next_to(arrow, DOWN, buff=0.1)
            t.shift(RIGHT * min(0, 6.3 - t.get_right()[0]))
            g = VGroup(arrow, t)
            if mk is None:
                self.play(FadeIn(g))
            else:
                self.play(ReplacementTransform(mk, g))
            mk = g
            self.wait(1.5)
        self.sync()
        self.clear_all()


# =============================================================================
class C6S06_ConcRisk(LectureScene):
    def construct(self):
        self.section_title("6.2 (2)", "Conclusions: risk", "what Chapter 4 found")
        self.clear_all()
        self.set_corner("6.2 (2)  Conclusions: risk")

        hd = self.headline("(a) Near a fault, the vertical shaking matters")
        self.play(FadeIn(hd))
        ax, lab = plot_axes((0, 10, 2), (0, 2, 0.5), 6.4, 3.2, "time, s", "N(t) / W", size=20)
        VGroup(ax, lab).shift(LEFT * 2.8 + DOWN * 0.4)

        def n_of_t(t):
            env = np.exp(-((t - 3.0) / 1.0) ** 2)
            return 1.0 + 0.7 * env * np.sin(2 * np.pi * 3.2 * t) + 0.15 * np.exp(-((t - 5) / 2.5) ** 2) * np.sin(2 * np.pi * 5.1 * t)
        trace = ax.plot(n_of_t, x_range=[0, 10, 0.005], color=RED_C, stroke_width=2.5)
        one = DashedLine(ax.c2p(0, 1), ax.c2p(10, 1), color=MUTED)
        il = Text("illustrative shape", font_size=16, color=MUTED).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)
        self.say("Conclusion two a. The vertical component of near fault earthquakes changes the pier's response a "
                 "lot. Why? Near the fault, the up and down shaking comes in sharp, strong bursts. And when the "
                 "ground jumps up and down, the force squeezing the pier jumps up and down with it.")
        self.play(Create(ax), FadeIn(lab), Create(one))
        self.play(Create(trace), run_time=3)
        self.play(FadeIn(il))
        self.sync()
        side = VGroup(
            VGroup(Text("squeeze goes up", font_size=24, color=RED_C, weight=BOLD),
                   Text("concrete crushes sooner", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            VGroup(Text("squeeze goes down", font_size=24, color=BLUE_C, weight=BOLD),
                   Text("less bending strength, more tension", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            VGroup(Text("so: run Tri-NRHA", font_size=24, color=ACCENT, weight=BOLD),
                   Text("at least near faults:", font_size=22), Text("India's zones IV, V and VI", font_size=22)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.4)
        self.say("More squeeze, and the concrete crushes sooner. Less squeeze, and the pier loses bending strength. "
                 "Either way, ignore the vertical and you get the wrong answer. So the advice: do the full three "
                 "directional analysis, at least near faults. And in India, the near fault places are mostly in the "
                 "higher zones, four, five and six.")
        self.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.2) for s in side], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        # (b) 3Cb
        hd = self.headline("(b) The winner of the 16 methods: 3Cb")
        self.play(FadeIn(hd))
        parts = VGroup()
        for ch, title, why_, c in (("3", "match a range of periods", "the pier softens as it\ndamages; one period misses that", ORANGE_C),
                                   ("C", "average the components", "one odd component can't\nhijack the factor", BLUE_C),
                                   ("b", "only x and y set the factor", "a strong vertical can't\nshrink the whole record", GREEN_C)):
            big = Text(ch, font_size=96, color=c, weight=BOLD)
            t = Text(title, font_size=23, color=INK, weight=BOLD)
            w = Text(why_, font_size=21, color=MUTED, line_spacing=0.9)
            parts.add(VGroup(big, t, w).arrange(DOWN, buff=0.25))
        parts.arrange(RIGHT, buff=0.6, aligned_edge=UP).shift(UP * 0.3)
        if parts.width > 12.6:
            parts.scale_to_fit_width(12.6)
        self.say("Conclusion b. When you're doing Tri N R H A, under both far fault and near fault records, the most "
                 "efficient scaling method is three C b. Let's read the name like a word.")
        self.sync()
        says = ["Three: match the spectrum over a range of periods. Because as the pier cracks and yields, it gets "
                "softer, and its period stretches. One single period would miss that.",
                "C: average the components. So no single odd component gets to hijack the scale factor.",
                "And b: only the two horizontal components decide the factor. The vertical still gets scaled by "
                "it, but it doesn't get a vote."]
        for p, s in zip(parts, says):
            self.say(s)
            self.play(FadeIn(p, shift=UP * 0.2))
            self.sync(0.3)
        ex = para("Remember Turkey-Syria (Chapter 4): with the (a) versions of methods 2 and 3 its factor dropped to "
                  "about 0.3, with the (b) versions it was about 1 to 1.5. A big vertical dragged the whole record down.",
                  size=21, width=12.0, color=ACCENT).to_edge(DOWN, buff=0.55)
        self.say("Remember the Turkey Syria record from Chapter Four? With the a versions, its scale factor fell to "
                 "about point three. With the b versions, about one to one and a half. Its huge vertical was "
                 "dragging the whole record down. That's exactly why b wins.")
        self.play(FadeIn(ex))
        self.sync()
        self.clear_all()

        # (c) efficient IM
        hd = self.headline("(c) How to measure the shaking: depends on the period")
        self.play(FadeIn(hd))
        ax, lab = plot_axes((0, 4, 0.5), (0, 3, 0.5), 6.8, 4.0, "period T, s", "SA / PGA", size=20)
        VGroup(ax, lab).shift(LEFT * 2.8 + DOWN * 0.4)
        spec = ax.plot(lambda t: float(is1893_horizontal(max(t, 0.0), 1.0)), x_range=[0, 4, 0.005], color=BLUE_C, stroke_width=4)
        self.say("Last risk conclusion, c. The efficient intensity measure. Here's a design spectrum: how much a "
                 "pier of each period feels the shaking.")
        self.play(Create(ax), FadeIn(lab), Create(spec))
        self.sync()
        marks = VGroup()
        texts = VGroup()
        for i, (T1, d) in enumerate(sorted(EFFICIENT_IM.items())):
            c = [GREEN_C, ACCENT, RED_C][i]
            x0 = ax.c2p(T1, 0)
            m0 = Dot(ax.c2p(T1, float(is1893_horizontal(T1, 1.0))), color=c, radius=0.09)
            if d["Teff"] == 0.0:
                t = Text(f"T1 = {T1} s → PGA", font_size=22, color=c)
                marks.add(m0)
            else:
                m1 = Dot(ax.c2p(d["Teff"], float(is1893_horizontal(d["Teff"], 1.0))), color=c, radius=0.09)
                arr = CurvedArrow(m0.get_center() + UP * 0.15, m1.get_center() + UP * 0.15, angle=-TAU / 6, color=c)
                t = Text(f"T1 = {T1} s → SA at {d['Teff']} s  ({d['Teff'] / T1:.1f} × T1)", font_size=22, color=c)
                marks.add(VGroup(m0, m1, arr))
            texts.add(t)
        texts.arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.3).shift(UP * 0.9)
        self.say("Chapter Four tested three piers. The very stiff one, with a period of point two two seconds: its "
                 "best measure is simply the peak ground acceleration. A stiff pier just moves with the ground.")
        self.play(FadeIn(marks[0], scale=2), FadeIn(texts[0]))
        self.sync()
        self.say("The point eight eight second pier: best measured by the spectral acceleration at one point eight "
                 "five seconds. That's about twice its period. And the one point five seven second pier: at three "
                 "point one three seconds. Again about twice.")
        self.play(FadeIn(marks[1]), FadeIn(texts[1]))
        self.play(FadeIn(marks[2]), FadeIn(texts[2]))
        self.sync()
        rule = VGroup(Text("T1 < 0.3 s: use PGA", font_size=26, color=GREEN_C, weight=BOLD),
                      Text("T1 > 0.5 s: use SA at 2 to 3 × T1", font_size=26, color=ACCENT, weight=BOLD)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(texts, DOWN, buff=0.6).align_to(texts, LEFT)
        self.say("Hence the rule. Short period piers, under point three seconds: use P G A. Long period piers, over "
                 "point five seconds: use the spectral acceleration at two to three times the natural period.")
        self.play(FadeIn(rule))
        self.sync()
        self.why("Why look at 2 to 3 times the period, not the period itself?",
                 ["near collapse, the pier is cracked, yielded and much softer than when new",
                  "a softer pier has a longer period: it 'lives' further right on the spectrum",
                  "so the shaking that decides collapse is the shaking at that stretched period"],
                 a_say="Because near collapse, the pier is cracked, yielded and much softer than when it was new. A "
                       "softer pier has a longer period. It lives further to the right on the spectrum. So the shaking "
                       "that decides whether it collapses is the shaking at that stretched period, not at the original "
                       "one.")
        self.clear_all()


# =============================================================================
class C6S07_ConcDesign(LectureScene):
    def construct(self):
        self.section_title("6.2 (3)", "Conclusions: design", "what Chapter 5 found")
        self.clear_all()
        self.set_corner("6.2 (3)  Conclusions: design")

        hd = self.headline("(a) Today's code piers: the verdict")
        self.play(FadeIn(hd))
        cells = VGroup()
        heads = VGroup(*[Text(f"zone {z}", font_size=22, color=MUTED) for z in ZONES])
        for j, h in enumerate(heads):
            h.move_to([-3.6 + 1.95 * j, 2.0, 0])
        rowl = VGroup()
        fails_hi = 0
        for i, c in enumerate(CATEGORIES):
            rl = Text(c, font_size=24, color=[BLUE_C, ORANGE_C, RED_C][i]).move_to([-6.0, 1.1 - 1.05 * i, 0])
            rowl.add(rl)
            for j, z in enumerate(ZONES):
                v = TABLE_54[c][z]
                vd = verdict(v, c)
                if z in ("IV", "V", "VI") and vd == "high":
                    fails_hi += 1
                r = RoundedRectangle(width=1.75, height=0.85, corner_radius=0.08, fill_color=VCOL[vd], fill_opacity=0.3,
                                     stroke_color=VCOL[vd]).move_to([-3.6 + 1.95 * j, 1.1 - 1.05 * i, 0])
                t = Text(f"{v:.2f} %", font_size=22, color=INK).move_to(r)
                cells.add(VGroup(r, t))
        key = VGroup(*[VGroup(Square(0.22, fill_color=VCOL[k], fill_opacity=0.6, stroke_width=0), Text(n, font_size=18, color=VCOL[k])
                              ).arrange(RIGHT, buff=0.1) for k, n in (("high", "above Rco,MA: fails"), ("ok", "in the band"),
                                                                       ("low", "below Rco,T: over-designed"))]
                     ).arrange(RIGHT, buff=0.5).shift(DOWN * 2.1)
        self.say("Now the design conclusions, and the first one is a bit of a bombshell. Here's Table five point "
                 "four again: fifteen piers designed exactly by today's Indian bridge codes, with their collapse "
                 "risk. I've coloured each one by its own category's band.")
        self.play(FadeIn(heads), FadeIn(rowl))
        self.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in cells], lag_ratio=0.06))
        self.play(FadeIn(key))
        self.sync()
        res = Text(f"zones IV, V, VI: {fails_hi} of 9 piers above their maximum acceptable risk",
                   font_size=26, color=RED_C, weight=BOLD).to_edge(DOWN, buff=0.45)
        self.say(f"Two findings jump out. First: no uniformity. Normal piers range from point zero six to over one "
                 f"percent. Second, and it's the serious one: count the red in zones four, five and six. "
                 f"{fails_hi} out of 9. Every single pier in the moderate to high zones fails the maximum acceptable "
                 f"collapse risk.")
        self.play(*[Indicate(cells[i * 5 + j], color=RED_C) for i in range(3) for j in (2, 3, 4)])
        self.play(FadeIn(res))
        self.sync()
        self.clear_all()

        # (b) IRC
        hd = self.headline("(b) The IRC rule for ties: too much, and too little")
        self.play(FadeIn(hd))
        Lt = ValueTracker(1.0)
        ax, lab = plot_axes((0, 5, 1), (0, 1.4, 0.2), 6.6, 4.2, "", "ρT,min, %", size=20)
        VGroup(ax, lab).shift(LEFT * 2.7 + DOWN * 0.5)
        irc = irc_tmin(0.10, 1.0)

        def bars_for(L):
            g = VGroup()
            for i, z in enumerate(ZONES):
                v = tmin("Normal", z, 0.10, L)
                vv = 1.3 if v is None else v
                col = RED_C if (v is None or v > irc + 1e-9) else GREEN_C
                b = Rectangle(width=0.9, height=max(0.02, ax.c2p(0, vv)[1] - ax.c2p(0, 0)[1]), fill_color=col,
                              fill_opacity=0.65, stroke_width=0).move_to(ax.c2p(i + 0.5, 0), aligned_edge=DOWN)
                t = Text("> 1.2" if v is None else f"{v:.2f}", font_size=18, color=INK).next_to(b, UP, buff=0.06)
                g.add(VGroup(b, t))
            return g
        zl = VGroup(*[Text(f"zone {z}", font_size=18, color=MUTED).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.15)
                      for i, z in enumerate(ZONES)])
        ircl = DashedLine(ax.c2p(0, irc), ax.c2p(5, irc), color=ACCENT, stroke_width=4)
        ircT = Text(f"IRC 112 (Eq 5.8):\n{irc:.2f} %", font_size=20, color=ACCENT).next_to(ircl, RIGHT, buff=0.12)
        bars = bars_for(1.0)
        cap = Text("Normal, P = 0.10, ρL = 1.0 %", font_size=22, color=MUTED).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)
        self.say("Conclusion b. The Indian code gives one formula for the minimum ties, Equation five point eight. "
                 "Here it is, for a Normal pier with an axial stress ratio of point one and one percent longitudinal "
                 "steel. The dashed line: what the code asks for. The bars: what risk actually needs, zone by zone.")
        self.play(Create(ax), FadeIn(lab), FadeIn(zl), FadeIn(cap))
        self.play(Create(ircl), FadeIn(ircT))
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.2))
        self.sync()
        verdicts = VGroup(Text("II, III: code asks for more than needed", font_size=22, color=GREEN_C),
                          Text("IV: about right", font_size=22, color=ACCENT),
                          Text("V, VI: code asks for far too little", font_size=22, color=RED_C)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.35).shift(UP * 1.2)
        self.say("Zones two and three: the code asks for more than risk needs. Overly conservative. Zone four: close. "
                 "Marginally adequate. Zones five and six: the code asks for far too little. In zone six this pier "
                 "would need more than one point two percent, beyond what's even practical. The same formula is "
                 "wrong in both directions.")
        self.play(LaggedStart(*[FadeIn(v, shift=LEFT * 0.2) for v in verdicts], lag_ratio=0.4))
        self.sync()
        cap2 = Text("Normal, P = 0.10, ρL = 2.0 %", font_size=22, color=MUTED).move_to(cap)
        self.say("Add more longitudinal steel, two percent, and zone four drops comfortably under the line. Zone five "
                 "still needs more than the code. Zone six is still out of reach at this axial stress. Hmm, that "
                 "axial stress keeps coming up, doesn't it?")
        self.play(Transform(bars, bars_for(2.0)), Transform(cap, cap2), run_time=1.5)
        self.sync()
        self.why("How can one formula be wrong both ways?",
                 ["Eq 5.8 depends on P, the concrete, the steel and the section, but not on the zone",
                  "the shaking it has to survive grows hugely from zone II to zone VI",
                  "a rule blind to the zone can only be right in the middle"],
                 a_say="Because Equation five point eight looks at the axial stress, the materials, the section, but "
                       "not at the zone. And the shaking a pier has to survive grows enormously from zone two to zone "
                       "six. A rule that's blind to the zone can only be right somewhere in the middle.")
        self.clear_all()

        # (c) sensitivity
        hd = self.headline("(c) Which knob matters most?")
        self.play(FadeIn(hd))
        self.say("Last design conclusion, c, and this is question seven on our list. Of the three knobs, which one "
                 "moves the risk most? Let's measure it with Equation five point two, for a zone six pier with two "
                 "percent longitudinal steel and point five percent ties, and just turn P.")
        ax, lab = plot_axes((0, 4, 1), (-2, 2, 1), 6.0, 3.8, "", "risk, % (log scale)", size=20, numbers=False)
        VGroup(ax, lab).shift(LEFT * 3.2 + DOWN * 0.5)
        yt = VGroup(*[Text(s, font_size=16, color=MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v, s in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"))])
        bars = VGroup()
        for i, P in enumerate(P_LEVELS):
            v = r_emp(2.0, 0.5, "VI", P)
            lv = np.log10(v)
            b = Rectangle(width=0.8, height=ax.c2p(0, lv)[1] - ax.c2p(0, -2)[1], fill_color=ORANGE_C, fill_opacity=0.7,
                          stroke_width=0).move_to(ax.c2p(i + 0.5, -2), aligned_edge=DOWN)
            t = Text(f"{v:.2f} %" if v >= 0.1 else f"{v:.3f} %", font_size=18).next_to(b, UP, buff=0.06)
            pl = Text(f"P = {P:.2f}", font_size=18, color=MUTED).next_to(ax.c2p(i + 0.5, -2), DOWN, buff=0.15)
            bars.add(VGroup(b, t, pl))
        self.play(Create(ax), FadeIn(lab), FadeIn(yt))
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.3))
        ratio = r_emp(2.0, 0.5, "VI", 0.15) / r_emp(2.0, 0.5, "VI", 0.02)
        self.say(f"From point zero two to point one five, the risk goes from about point zero four percent to about "
                 f"seventeen percent. That's a factor of about {ratio:.0f}. Nothing else comes close. P is the "
                 f"dominant knob.")
        big = Text(f"× {ratio:.0f}", font_size=60, color=ORANGE_C, weight=BOLD).next_to(ax, RIGHT, buff=0.3).shift(UP * 0.8)
        self.play(FadeIn(big, scale=1.4))
        self.sync()
        rows = [["P", "S_L", "S_T", "S_L / S_T"]]
        for P in P_LEVELS:
            sl, st = sensitivities(1.0, 4.0, 0.2, 0.8, "VI", P)
            rows.append([f"{P:.2f}", f"{sl:.3f}", f"{st:.3f}", f"{sl / st:.1f}"])
        tbl = VGroup()
        for r, row in enumerate(rows):
            tbl.add(VGroup(*[Text(c, font_size=20, color=(ACCENT if r == 0 else INK)).move_to([1.6 + 1.25 * k, -0.2 - 0.45 * r, 0])
                             for k, c in enumerate(row)]))
        note = Text("Eqs 5.4, 5.5 averaged over ρL 1–4 %, ρT 0.2–0.8 %, zone VI", font_size=16, color=MUTED).next_to(tbl, DOWN, buff=0.15)
        note.set_x(tbl.get_x())
        self.say("And between the two steels? Here are the average sensitivities, from Equations five point four and "
                 "five point five, across the whole range. At P of point zero two, longitudinal steel matters about "
                 "ten times more than ties. From point zero five up, the two are in the same league. Exactly what "
                 "the thesis concludes.")
        self.play(big.animate.scale(0.6).next_to(ax, RIGHT, buff=0.3).shift(UP * 1.8))
        self.play(LaggedStart(*[FadeIn(r) for r in tbl], lag_ratio=0.2), FadeIn(note))
        self.sync()
        self.why("Why does P matter so much?",
                 ["a pier squeezed harder has less room before the concrete crushes",
                  "it also gets less ductile, and the P-delta effect pushes it over",
                  "low P: the bars do the work, so ρL leads; higher P: crushing joins in, so ties matter too"],
                 a_say="A pier that's already squeezed hard has less room left before the concrete crushes. It's less "
                       "ductile, and the weight leaning on the bent pier, the P delta effect, pushes it further over. At "
                       "very low P, the bars do all the work, so longitudinal steel leads. At higher P, crushing joins "
                       "in, so the confining ties matter just as much.")
        self.clear_all()


# =============================================================================
class C6S08_Recommendations(LectureScene):
    def construct(self):
        self.section_title("6.3", "Recommendations", "what to actually do on Monday morning")
        self.clear_all()
        self.set_corner("6.3  Recommendations")

        hd = self.headline("(1) General recommendations")
        self.play(FadeIn(hd))
        recs = VGroup()
        for t, d, c in (("(a)", "when scaling for Tri-NRHA, find the scale factor from the two horizontal "
                                "components only", BLUE_C),
                        ("(b)", "if you can use only one method of the 16, use 3Cb: for uni-, bi- and tri-NRHA, "
                                "far- and near-fault, at every intensity", ACCENT),
                        ("(c)", "run Tri-NRHA when evaluating bridge risk in the higher zones (IV, V, VI in India), "
                                "where near-fault effects are unavoidable", RED_C)):
            recs.add(VGroup(Text(t, font_size=30, color=c, weight=BOLD), para(d, size=24, width=10.5)
                            ).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        recs.arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(hd, DOWN, buff=0.6)
        says = ["Section six point three. Recommendations. The bit you'd actually act on. First, three general ones. "
                "a: when scaling records for three directional analysis, set the scale factor using only the two "
                "horizontal components.",
                "b: if you're only going to use one of the sixteen methods, make it three C b. It works for one, two "
                "or three directional analysis, far fault or near fault, at every intensity level tested. The safe "
                "all rounder.",
                "And c: in the higher zones, four, five and six in India, where near fault effects can't be avoided, "
                "do the full three directional analysis when you evaluate risk."]
        for r, s in zip(recs, says):
            self.say(s)
            self.play(FadeIn(r, shift=RIGHT * 0.2))
            self.sync(0.3)
        self.why("Why keep the vertical out of the scale factor?",
                 ["the three components came from one rupture; their ratios are physics",
                  "one factor for all three keeps those ratios honest",
                  "letting a big vertical vote can shrink the horizontals that do most of the damage"],
                 a_say="Because the three components came from one rupture, and their ratios are part of the physics. "
                       "One factor for all three keeps them honest. But if the vertical gets a vote, one big vertical "
                       "spike can shrink the horizontals, and those are what do most of the damage.")
        self.clear_all()

        hd = self.headline("(2) For Indian bridges: how hard to squeeze the pier")
        self.play(FadeIn(hd))
        rng = {"II": (0.10, 0.15), "III": (0.10, 0.15), "IV": (0.05, 0.10), "V": (0.02, 0.05), "VI": (0.02, 0.05)}
        ax, lab = plot_axes((0, 0.2, 0.05), (0, 5, 1), 7.4, 4.0, "axial stress ratio P", "", size=20)
        VGroup(ax, lab).shift(RIGHT * 0.6 + DOWN * 0.5)
        rows = VGroup()
        cols = {"II": GREEN_C, "III": GREEN_C, "IV": ACCENT, "V": RED_C, "VI": RED_C}
        for i, z in enumerate(reversed(ZONES)):
            a, b = rng[z]
            y = i + 0.5
            bar = Line(ax.c2p(a, y), ax.c2p(b, y), color=cols[z], stroke_width=18)
            zl = Text(f"zone {z}", font_size=22, color=cols[z]).next_to(ax.c2p(0, y), LEFT, buff=0.2)
            rr = Text(f"{a:.2f} to {b:.2f}" + ("  (in between)" if z == "IV" else ""), font_size=18, color=INK
                      ).next_to(bar, RIGHT, buff=0.15)
            rows.add(VGroup(bar, zl, rr))
        self.say("And the one recommendation just for Indian bridges, which answers question eight. How hard should "
                 "the deck squeeze the pier? In the high zones, five and six, keep the axial stress ratio low to "
                 "moderate. Say point zero two to point zero five.")
        self.play(Create(ax), FadeIn(lab))
        self.play(FadeIn(rows[0]), FadeIn(rows[1]))
        self.sync()
        self.say("In the low zones, two and three, you can afford a bit more, say point one to point one five. And zone "
                 "four sits in between. The thesis just says an intermediate range, so I've drawn it as point zero "
                 "five to point one.")
        self.play(FadeIn(rows[3]), FadeIn(rows[4]))
        self.play(FadeIn(rows[2]))
        self.sync()
        self.clear_all()

        hd = self.headline("Why? Look what P does to the tie tables (Normal, zone VI)")
        self.play(FadeIn(hd))
        tab = [["P", "ρL = 1.0", "2.0", "3.0", "4.0"]]
        for P in P_LEVELS:
            tab.append([f"{P:.2f}"] + [("—" if tmin("Normal", "VI", P, L) is None else f"{tmin('Normal', 'VI', P, L):.2f}")
                                       for L in (1.0, 2.0, 3.0, 4.0)])
        g = VGroup()
        for r, row in enumerate(tab):
            for c, s in enumerate(row):
                col = ACCENT if r == 0 or c == 0 else (RED_C if s == "—" else INK)
                g.add(Text(s, font_size=26, color=col).move_to([-4.2 + 2.0 * c, 1.6 - 0.8 * r, 0]))
        self.say("Here's why, straight from the tables in Chapter Five. Minimum ties for a Normal pier in zone six. "
                 "At P of point zero two, the minimum point two percent does the job everywhere. At point zero five, "
                 "you need a bit more with light longitudinal steel. At point one, you need lots of longitudinal "
                 "steel before any amount of ties works. And at point one five, the whole row is dashes. No "
                 "practical design reaches the band at all.")
        self.play(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.03))
        last = VGroup(*[x for x in g[-5:]])
        self.play(Indicate(last, color=RED_C))
        self.sync()
        foot = Text("— = would need more than 1.2 % ties: don't start a design there", font_size=20, color=MUTED).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(foot))
        self.say("So in strong shaking, the cheapest way to make a safe pier isn't piling in steel. It's a bigger "
                 "section, so the squeeze stays low. Choose P well, and the steel almost takes care of itself.")
        self.sync()
        self.check("When you scale a three-component record, which components should set the scale factor?",
                   ["Only the two horizontals.",
                    "Then apply that one factor to all three, so their ratios stay as the earthquake made them."],
                   q_say="Quick check. You're scaling a three-component record. Which components should set the scale factor?",
                   a_say="Only the two horizontals. Then apply that one factor to all three, so the ratios between them stay "
                         "exactly as the earthquake made them.")
        self.recap(["Scale factor: horizontals only",
                    "One method for everything: 3Cb",
                    "Tri-NRHA in zones IV to VI",
                    "P: 0.02–0.05 in V–VI, 0.10–0.15 in II–III, in between for IV"],
                   "Quick recap. Scale factor from the horizontals only. One method for everything: three C b. Three "
                   "directional analysis in zones four to six. And keep P low where the shaking is strong.")
