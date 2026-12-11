"""Chapter 3, part C: the pier model, the damage envelope, and the new damage index
(3.2 to 3.4).

C3S07  Analytical model: fixed-base cantilever, Fig 3.10 (frame element, distributed fibre
       plastic hinge, rigid cap), Eq 3.16 plastic hinge length, P-delta, Tri-NRHA masses
       (Fig 3.11), damping, shear check Eq 3.17 (Eurocode 8-3), eccentric cap (Fig 3.12)
C3S08  Damage envelope: generation steps (3.3.1), the computed envelopes of the 1.3 m pier
       (Figs 3.13 and 3.14), interpretation (3.3.2), the damage order changing with axial load
C3S09  Identification: numbers 1, 3, 6, 12, 14, 21; UDIN; Table 3.2 with live uniqueness and
       collapse-threshold checks; QDI ranges; routes (Fig 3.15) and the 64 DSNs (Table 3.3)
C3S10  Quantification: Eq 3.18, Fig 3.16, an animated displacement path with a live damage
       index, and how designer, analyst and inspector use Table 3.2

The envelope comes from ch03_damage/data/envelope.json (made by tools/ch3_envelope.py with
the fibre section in common/damage.py). It is this lecture's own reconstruction of the method
for the thesis's 1.3 m x 1.3 m, 10 m pier, so its numbers are teaching values, not the
thesis's. The data keys use compression positive; the screen uses the thesis's sign
(compression negative).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.damage import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"
STATE_COL = {"C": BLUE_C, "Y": GREEN_C, "S": ACCENT, "B": PURPLE_C, "Cr": RED_C, "F": ORANGE_C}
DATA = Path(__file__).resolve().parent / "data" / "envelope.json"


def load_envelope():
    """{p (compression positive, float): {state: [(angle, disp or None), ...]}}"""
    d = json.loads(DATA.read_text())
    return {float(k): {s: [(a, r) for a, r in v] for s, v in e.items()} for k, e in d["envelope"].items()}


# Axial loads shown on screen. The data also holds slices past the pier's axial capacity (the
# bars already yield under pure tension at about 0.5 fck Ag, and nothing survives 1.0 fck Ag in
# compression); Section 3.3.1 keeps the envelope between Ptp and Pcp, so those are left out.
SHOW_MIN, SHOW_MAX = -0.45, 0.90


def shown(env):
    return sorted(p for p in env if SHOW_MIN < p < SHOW_MAX)


def thesis_ratio(p):
    """P/(fck Ag) as the thesis writes it (compression negative)."""
    return -p + 0.0


def full_ring(pts90):
    """Mirror a 0..90 degree list of (angle, r) round the full circle (the section is
    bi-symmetric). Returns (angle_rad, r) for 0..360, or None if any r is missing."""
    if any(r is None for _, r in pts90):
        return None
    ring = []
    for q in range(4):
        seq = pts90 if q % 2 == 0 else list(reversed(pts90))
        for a, r in seq:
            ang = q * 90 + (a if q % 2 == 0 else 90 - a)
            ring.append((np.deg2rad(ang), r))
    return ring


def env_radius(pts90, ang):
    a = abs(np.rad2deg(ang)) % 180
    a = 180 - a if a > 90 else a
    xs = [x for x, r in pts90 if r is not None]
    rs = [r for x, r in pts90 if r is not None]
    if not xs:
        return None
    return float(np.interp(a, xs, rs))


# =============================================================================
class C3S07_AnalyticalModel(LectureScene):
    def construct(self):
        self.section_title("3.2", "Analytical model", "how the pier is built inside the computer")
        self.clear_all()
        hd = self.headline("A simply supported deck makes the pier a cantilever")
        self.play(FadeIn(hd))
        ground = Line([-6, -2.6, 0], [6, -2.6, 0], color=MUTED)
        hatch = VGroup(*[Line([x, -2.6, 0], [x - 0.25, -2.9, 0], color=MUTED, stroke_width=2) for x in np.arange(-5.8, 6, 0.4)])
        pier = Rectangle(width=0.7, height=3.6, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.5).move_to([0, -0.8, 0])
        cap = Rectangle(width=2.6, height=0.45, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.7).next_to(pier, UP, buff=0)
        brg = VGroup(*[Square(0.18, color=ACCENT, fill_opacity=0.8).next_to(cap, UP, buff=0).shift(RIGHT * dx) for dx in (-0.8, 0.8)])
        deckL = Rectangle(width=5.2, height=0.35, color=INK, fill_color=INK, fill_opacity=0.2).next_to(brg[0], UP, buff=0).align_to(brg[0], RIGHT).shift(RIGHT * 0.15)
        deckR = Rectangle(width=5.2, height=0.35, color=INK, fill_color=INK, fill_opacity=0.2).next_to(brg[1], UP, buff=0).align_to(brg[1], LEFT).shift(LEFT * 0.15)
        self.say("Remember the bridge from chapter two: simply supported decks, sitting on bearings, on single-column "
                 "piers. The deck can't pass a bending moment into the pier top. So the pier is a vertical cantilever: "
                 "fixed at the base, free at the top, bending in single curvature, like a flagpole in the wind. And the "
                 "soil is assumed hard and competent, so the base is fully fixed.")
        self.play(Create(ground), Create(hatch), FadeIn(pier), FadeIn(cap), FadeIn(brg), FadeIn(deckL), FadeIn(deckR))
        self.sync()
        bent = VMobject(stroke_color=ACCENT, stroke_width=5).set_points_smoothly(
            [[0.9 * (y + 2.6) ** 2 / 3.6 ** 2, y, 0] for y in np.linspace(-2.6, 1.0, 30)])
        arr = Arrow([1.6, 1.0, 0], [2.6, 1.0, 0], color=RED_C, buff=0)
        self.play(Create(bent), GrowArrow(arr))
        self.sync()
        self.clear_all()

        # Fig 3.10
        self.set_corner("3.2.1  Uni-NSA model")
        hd = self.headline("Fig 3.10  The model for the static push (Uni-NSA)")
        self.play(FadeIn(hd))
        base = np.array([-4.0, -3.0, 0])
        hinge = Rectangle(width=0.5, height=1.0, color=RED_C, fill_color=RED_C, fill_opacity=0.35).move_to(base + UP * 0.5)
        elastic = Line(base + UP * 1.0, base + UP * 4.2, color=BLUE_C, stroke_width=8)
        rigid = Line(base + UP * 4.2, base + UP * 4.8, color=INK, stroke_width=12)
        fix = VGroup(*[Line(base + RIGHT * x, base + RIGHT * (x - 0.2) + DOWN * 0.25, color=MUTED) for x in np.arange(-0.6, 0.7, 0.2)])
        lbls = VGroup(
            Text("rigid link (pier cap)", font_size=20, color=INK).next_to(rigid, RIGHT, buff=0.3),
            Text("elastic frame element", font_size=20, color=BLUE_C).next_to(elastic, RIGHT, buff=0.3),
            Text("distributed plastic hinge, length Lp", font_size=20, color=RED_C).next_to(hinge, RIGHT, buff=0.3),
        )
        self.say("Inside the computer, the pier becomes a single line, a one dimensional frame element. At the top, the "
                 "pier cap is a rigid link. Most of the height stays elastic. And at the base, where the moment is "
                 "biggest, sits a plastic hinge of length L p. That's where all the damage will happen.")
        self.play(Create(fix), FadeIn(hinge), Create(elastic), Create(rigid))
        self.play(LaggedStart(*[FadeIn(l) for l in lbls], lag_ratio=0.3))
        self.sync()
        # fibre section
        sec = Square(2.6, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.15).move_to([3.6, -0.6, 0])
        grid = VGroup()
        n = 10
        for i in range(n):
            for j in range(n):
                cell = Square(2.6 / n, stroke_width=0.6, stroke_color=MUTED)
                cell.move_to(sec.get_corner(DL) + np.array([(i + 0.5) * 2.6 / n, (j + 0.5) * 2.6 / n, 0]))
                core = 0 < i < n - 1 and 0 < j < n - 1
                cell.set_fill(RED_C if core else CONCRETE, opacity=0.35 if core else 0.25)
                grid.add(cell)
        bars = VGroup(*[Dot(sec.get_corner(DL) + np.array([0.26 + i * 2.08 / 6, 0.26 + j * 2.08 / 6, 0]), radius=0.06, color=GREEN_C)
                        for i in range(7) for j in range(7) if i in (0, 6) or j in (0, 6)])
        sl = VGroup(Text("cover fibres", font_size=18, color=CONCRETE), Text("core fibres", font_size=18, color=RED_C),
                    Text("bar fibres", font_size=18, color=GREEN_C)).arrange(RIGHT, buff=0.4).next_to(sec, DOWN, buff=0.3)
        link = DashedLine(hinge.get_right(), sec.get_left(), color=MUTED)
        self.say("Zoom into the hinge. Its cross sections are chopped into fibres: cover concrete fibres, core concrete "
                 "fibres, and bar fibres. Each fibre follows its own material law, the ones we just built. Plane "
                 "sections stay plane, so from the curvature, every fibre knows its strain. And strain is exactly what "
                 "our six alarms listen to.")
        self.play(Create(link), FadeIn(sec), LaggedStart(*[FadeIn(c) for c in grid], lag_ratio=0.005), FadeIn(bars), FadeIn(sl))
        self.sync()
        self.why("Why a distributed fibre hinge? Why not a simple lumped hinge?",
                 ["a lumped hinge is a moment-rotation spring: it knows no strains",
                  "no strains means no way to tell spalling from buckling",
                  "the fibre hinge is the heart of the damage envelope"],
                 q_say="Why go to all this trouble? Engineers often use a simple lumped hinge: one rotational spring.",
                 a_say="Because a lumped hinge only knows moment and rotation. It has no idea what any fibre's strain is. "
                       "No strains, no way to tell spalling from buckling. The thesis is blunt about it: the fibre hinge "
                       "is the pivotal part of the damage envelope, and it can't be swapped for a lumped hinge.")
        self.clear_all()

        # Eq 3.16
        hd = self.headline("Eq 3.16  How long is the plastic hinge?")
        self.play(FadeIn(hd))
        e316 = MathTex(r"L_p = \left(0.042 + 0.072\,\frac{P}{P_c}\right)H + 0.298\,d + 6.407\,\phi_L", font_size=42).move_to([0, 2.0, 0])
        e3161 = MathTex(r"P_c = 0.67\,f_{ck}\,A_g", r"\qquad d = \max(B_x, B_y)\ \text{or}\ D", font_size=32).next_to(e316, DOWN, buff=0.35)
        self.say("The hinge length comes from Ning and Li, 2016, equation three point sixteen. Look at the three parts. "
                 "A slice of the height, which grows with the axial load ratio. A slice of the section depth. And a "
                 "bit for the bar diameter.")
        self.play(Write(e316))
        self.play(FadeIn(e3161))
        self.sync()
        parts = VGroup(
            box_label("taller pier → longer\nyielded zone", BLUE_C, 24, w=4.1, h=2.0),
            box_label("more axial load → damage\nspreads further up", RED_C, 24, w=4.1, h=2.0),
            box_label("fatter bars → more strain\npenetrates into the footing", GREEN_C, 24, w=4.1, h=2.0),
        ).arrange(RIGHT, buff=0.2).shift(DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in parts], lag_ratio=0.3))
        lp1 = plastic_hinge_length(10_000, 1300, 25, 0.1 / 0.67)
        lp2 = plastic_hinge_length(10_000, 1300, 25, 0.3 / 0.67)
        ex = MathTex(rf"\text{{our 10 m, 1.3 m pier: }} L_p \approx {lp1:.0f}\ \text{{mm at }} P = 0.1 f_{{ck}}A_g,\ \ {lp2:.0f}\ \text{{mm at }} 0.3 f_{{ck}}A_g", font_size=30, color=ACCENT).to_edge(DOWN, buff=0.8)
        self.say(f"Why does axial load lengthen the hinge? Squeeze a pier harder, and the moment needed to yield it grows, "
                 f"so a longer stretch of the pier reaches yielding. And fatter bars let more strain leak down into the "
                 f"footing, which looks like extra hinge. For our ten metre pier, that's about {lp1:.0f} millimetres at a "
                 f"light axial load, and {lp2:.0f} at a heavier one.")
        self.play(Write(ex))
        self.sync()
        self.clear_all()

        # P-delta
        hd = self.headline("Geometric nonlinearity: the P-delta effect")
        self.play(FadeIn(hd))
        b0 = np.array([-2.0, -3.0, 0])
        straight = Line(b0, b0 + UP * 3.6, color=CONCRETE, stroke_width=10)
        dv = ValueTracker(0.0)
        col = always_redraw(lambda: VMobject(stroke_color=CONCRETE, stroke_width=10).set_points_smoothly(
            [b0 + np.array([dv.get_value() * (t ** 2), 3.6 * t, 0]) for t in np.linspace(0, 1, 30)]))
        P = always_redraw(lambda: Arrow(b0 + np.array([dv.get_value(), 4.8, 0]), b0 + np.array([dv.get_value(), 3.7, 0]), color=RED_C, buff=0))
        Pl = always_redraw(lambda: MathTex("P", font_size=34, color=RED_C).next_to(P, UP, buff=0.05))
        dl = always_redraw(lambda: DashedLine(b0 + UP * 3.6, b0 + UP * 3.6 + RIGHT * max(dv.get_value(), 0.01), color=ACCENT))
        txt = MathTex(r"\text{extra base moment} = P\,\Delta", font_size=38, color=ACCENT).move_to([3.0, 0.8, 0])
        self.say("One more ingredient: P delta. Here's a pier carrying a heavy deck, weight P. Push the top sideways by "
                 "delta. Now the weight is no longer over the base. It's off to the side, so it adds a moment at the "
                 "base: P times delta. The more it sways, the more extra moment, the more it sways. The thesis includes "
                 "this in both analyses.")
        self.add(col, P, Pl, dl)
        self.play(dv.animate.set_value(1.4), run_time=3)
        self.play(Write(txt))
        self.sync()
        self.remove(straight)
        self.clear_all()

        # Tri-NRHA
        self.set_corner("3.2.2  Tri-NRHA model")
        hd = self.headline("Fig 3.11  The model for shaking (Tri-NRHA)")
        self.play(FadeIn(hd))
        base = np.array([-3.6, -2.6, 0])
        pl = Line(base, base + UP * 4.2, color=BLUE_C, stroke_width=8)
        top = base + UP * 4.2
        mx = VGroup(Circle(0.25, color=RED_C, fill_opacity=0.7).move_to(top + RIGHT * 0.9), MathTex("m_x", font_size=26).move_to(top + RIGHT * 0.9 + UP * 0.45))
        my = VGroup(Circle(0.25, color=GREEN_C, fill_opacity=0.7).move_to(top + LEFT * 0.9), MathTex("m_y", font_size=26).move_to(top + LEFT * 0.9 + UP * 0.45))
        mz = VGroup(Circle(0.25, color=ACCENT, fill_opacity=0.7).move_to(top + UP * 0.8), MathTex("m_z", font_size=26).move_to(top + UP * 0.8 + RIGHT * 0.45))
        sp = VGroup(Line(top, mx[0].get_center(), color=MUTED), Line(top, my[0].get_center(), color=MUTED), Line(top, mz[0].get_center(), color=MUTED))
        gm = VGroup(*[Arrow(base + DOWN * 0.2 + d * 0.0, base + DOWN * 0.2 + d * 0.9, color=c, buff=0, stroke_width=4)
                      for d, c in ((RIGHT, RED_C), (LEFT + DOWN * 0.3, GREEN_C), (UP * 0 + DOWN, ACCENT))])
        gl = MathTex(r"a_{gx},\ a_{gy},\ a_{gz}", font_size=28).next_to(base, DOWN, buff=0.7)
        self.say("For shaking, the same frame model is used, plus mass at the top. Three separate masses, one for each "
                 "direction: x, y, and vertical. And the ground shakes in all three directions at once. That's the "
                 "tri-directional part.")
        self.play(Create(pl), Create(sp), FadeIn(mx), FadeIn(my), FadeIn(mz))
        self.play(LaggedStart(*[GrowArrow(g) for g in gm], lag_ratio=0.2), FadeIn(gl))
        self.sync()
        mtab = VGroup(
            Text("horizontal masses: 100% of the superstructure + 24.3% of the pier", font_size=22),
            Text("vertical mass: 100% of the superstructure + 40.5% of the pier", font_size=22),
            Text("+ superimposed dead load + a share of the imposed load", font_size=22, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        mtab.scale_to_fit_width(min(mtab.width, 7.0)).move_to([3.0, 1.2, 0])
        self.say("How much mass? All of the superstructure. But only part of the pier's own weight: 24.3 percent for the "
                 "sideways masses, and 40.5 percent for the vertical one. Why only part? Because the bottom of the pier "
                 "is near the fixed base and hardly moves. Only the share that effectively rides along with the top "
                 "counts. And the pier stretches vertically more evenly along its height than it sways sideways, so the "
                 "vertical share is bigger.")
        self.play(LaggedStart(*[FadeIn(m) for m in mtab], lag_ratio=0.3))
        self.sync()
        dmp = para("Damping: 1% of critical, proportional to the initial stiffness, at the lowest lateral period "
                   "(Priestley and Grant 2005)", size=22, width=6.4).move_to([3.0, -0.7, 0])
        self.play(FadeIn(dmp))
        self.why("Why so little damping? Just 1 percent?",
                 ["the fibres already dissipate energy in their hysteresis loops",
                  "usual damping models add even more energy loss on top, double counting it",
                  "stiffness-proportional damping tied to the initial stiffness overdoes it after yielding, so keep it small"],
                 q_say="Only one percent damping? Textbooks often use five. Why so stingy?",
                 a_say="Because the fibres already dissipate energy, every time a hysteresis loop opens up. Adding the "
                       "usual five percent on top would count that energy loss twice. And damping tied to the initial, "
                       "uncracked stiffness gets too strong once the pier softens. Priestley and Grant warned about "
                       "exactly that. So: keep it small.")
        self.clear_all()

        # shear check
        hd = self.headline("Eq 3.17  Shear check at every instant (Eurocode 8, Part 3)")
        self.play(FadeIn(hd))
        dcr = MathTex(r"DCR_{Shear,i} = \frac{V_{x,i}}{V_{cx,i}} \le 1.0", font_size=44).move_to([0, 1.9, 0])
        self.say("Remember the promise: flexure only, so shear must never fail. At every time step, the shear demand along "
                 "x, straight from the analysis, is divided by the shear capacity along x. Same for y. Neither ratio may "
                 "cross one.")
        self.play(Write(dcr))
        self.sync()
        comps = VGroup(
            box_label("axial load part\nthe compression strut helps", BLUE_C, 24, w=4.1, h=2.0),
            box_label("concrete part\nshrinks as ductility demand\nμΔ = Δx,i / Δx,Y grows", RED_C, 24, w=4.1, h=2.0),
            box_label("tie part\nties carry shear\nacross the cracks", GREEN_C, 24, w=4.1, h=2.0),
        ).arrange(RIGHT, buff=0.2).shift(DOWN * 0.5)
        self.say("The capacity has three parts. An axial-load part: compression helps resist shear. A concrete part, "
                 "which shrinks as the pier's displacement ductility grows: the more it has swayed past yield, the more "
                 "cracked and weaker its concrete. That's the displacement now, divided by the yield displacement from "
                 "the static push. And a tie part, the ties stitching across the shear cracks. So shear capacity is "
                 "not one number. It changes during the earthquake!")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in comps], lag_ratio=0.35))
        self.sync()
        self.clear_all()

        # Fig 3.12 eccentric cap
        hd = self.headline("Fig 3.12  An eccentric pier cap")
        self.play(FadeIn(hd))
        b = np.array([-3.0, -2.6, 0])
        pl2 = Line(b, b + UP * 4.0, color=BLUE_C, stroke_width=8)
        arm = Line(b + UP * 4.0, b + UP * 4.0 + RIGHT * 1.8, color=INK, stroke_width=12)
        m2 = Circle(0.32, color=RED_C, fill_opacity=0.7).move_to(b + UP * 4.0 + RIGHT * 1.8)
        el = BraceBetweenPoints(b + UP * 4.3, b + UP * 4.3 + RIGHT * 1.8, direction=UP, color=MUTED)
        ell = MathTex("e", font_size=32, color=MUTED).next_to(el, UP, buff=0.05)
        tw = CurvedArrow(b + UP * 2.4 + LEFT * 0.6, b + UP * 2.4 + RIGHT * 0.6, angle=-2.4, color=ACCENT)
        self.say("Some piers carry the deck off-centre, on an eccentric cap. Then the mass sits at a distance e from the "
                 "pier's axis, so shaking twists the pier and couples the directions. The damage envelope doesn't "
                 "change, because it belongs to the pier itself. Only the shaking model changes: the masses move out to "
                 "where the deck really is, through a rigid arm.")
        self.play(Create(pl2), Create(arm), FadeIn(m2), FadeIn(el), FadeIn(ell))
        self.play(Create(tw))
        sw = Text("all analyses: SeismoStruct", font_size=24, color=MUTED).move_to([2.8, -1.8, 0])
        self.play(FadeIn(sw))
        self.say("All of these analyses, by the way, are run in SeismoStruct, a program for nonlinear static and dynamic "
                 "analysis of frames.")
        self.sync()
        self.clear_all()


# =============================================================================
class C3S08_DamageEnvelope(LectureScene):
    def construct(self):
        env = load_envelope()
        ps = shown(env)
        self.section_title("3.3", "The damage envelope", "fences around the top of the pier")
        self.clear_all()
        self.set_corner("3.3.1  Generating the envelope")
        hd = self.headline("3.3.1  Four steps to draw the fences")
        self.play(FadeIn(hd))
        st = VGroup(
            para("1  Push the top straight down, then straight up. The highest compression before crushing or buckling is "
                 "Pcu, the highest tension before fracture is Ptu. Take 90% of each: Pcp and Ptp.", size=22, width=11.5),
            para("2  Hold the axial load at Pcp. Push the top sideways along x in 1 mm steps, as far as it will go. Repeat "
                 "every 5° from 0° to 90°, then use symmetry to fill 360°.", size=22, width=11.5),
            para("3  Repeat for at least ten axial loads between Pcp and Ptp.", size=22, width=11.5),
            para("4  Record the top displacement (Δx, Δy) when any fibre first reaches each damage strain. "
                 "Join the points: that surface is the damage envelope.", size=22, width=11.5),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(DOWN * 0.2)
        self.say("Here's the recipe, four steps. Step one: push the top straight down until the pier fails in "
                 "compression, and pull it straight up until the bars fracture. That gives the ultimate compressive and "
                 "tensile strengths. Take ninety percent of each as the working range.")
        self.play(FadeIn(st[0]))
        self.sync()
        self.say("Step two: hold an axial load, and push the top sideways in one millimetre steps, as far as it will go. "
                 "Then turn the direction by five degrees and push again. For a square, zero to ninety degrees is "
                 "enough: that's nineteen directions, and symmetry gives the rest. A circular pier needs only one "
                 "direction, because it looks the same every way.")
        self.play(FadeIn(st[1]))
        self.sync()
        self.say("Step three: do all that for at least ten axial loads. Step four: every time any fibre in any section "
                 "first hits a damage strain, write down where the top is. Join those points, and you get a surface. "
                 "That's the damage envelope.")
        self.play(FadeIn(st[2]))
        self.play(FadeIn(st[3]))
        self.sync()
        n_push = 19 * 10
        self.say(f"Quick count: nineteen directions times ten axial loads is {n_push} pushover analyses, at the very "
                 f"least, for one pier. That's why we do the capacity side once, and reuse it.")
        cnt = Text(f"≥ 19 × 10 = {n_push} pushovers per pier", font_size=30, color=ACCENT).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(cnt, scale=1.2))
        self.sync()
        self.clear_all()

        # the representative pier, and an honesty note
        hd = self.headline("The representative pier: 1.3 m × 1.3 m, 10 m tall")
        self.play(FadeIn(hd))
        sq = Square(2.6, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.2).move_to([-3.6, -0.4, 0])
        bars = VGroup(*[Dot(sq.get_corner(DL) + np.array([0.12 + i * 2.36 / 31, 0.12 + j * 2.36 / 31, 0]), radius=0.03, color=GREEN_C)
                        for i in range(32) for j in range(32) if i in (0, 31) or j in (0, 31)])
        info = VGroup(
            Text("M35 concrete, Fe500 bars", font_size=22),
            Text("124 bars of 25 mm round the core", font_size=22),
            Text("12 mm ties every 125 mm", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([2.4, 0.9, 0])
        note = para("The envelopes in this video are my own recomputation of the method: a fibre section with the "
                    "Chapter 3 material laws and a plastic hinge. The shapes and trends follow the thesis's Figs 3.13 "
                    "and 3.14; the numbers are teaching values, not the thesis's.", size=19, color=MUTED, width=6.6).move_to([2.6, -1.5, 0])
        self.say("The thesis draws the envelopes for a representative pier: 1.3 metres square, 10 metres tall. The "
                 "thesis's figures are 3D surfaces, and the text has no numbers for them. So I rebuilt the method "
                 "myself: a fibre section of this pier, with exactly the material laws and alarm strains we derived, "
                 "and the plastic hinge. The shapes and the trends match the thesis. The exact millimetres are mine, so "
                 "treat them as teaching values.")
        self.play(FadeIn(sq), FadeIn(bars), LaggedStart(*[FadeIn(i) for i in info], lag_ratio=0.3))
        self.play(FadeIn(note))
        self.sync()
        self.clear_all()

        # one slice in plan: build the fences one by one
        pz = 0.102 if 0.102 in env else min(ps, key=lambda p: abs(p - 0.1))
        sl = env[pz]
        hd = self.headline(f"One slice: plan view at P/fckAg = {thesis_ratio(pz):.3f}")
        self.play(FadeIn(hd))
        cen = np.array([-2.2, -0.5, 0])
        R = 2.9
        rmax = max(max(r for _, r in sl[s] if r is not None) for s in STATE_ORDER if any(r is not None for _, r in sl[s]))
        scale = lambda r: R * np.sqrt(r / rmax)  # noqa: E731
        axes = VGroup(Line(cen + LEFT * (R + 0.2), cen + RIGHT * (R + 0.2), color=MUTED, stroke_width=1.5),
                      Line(cen + DOWN * (R + 0.2), cen + UP * (R + 0.2), color=MUTED, stroke_width=1.5))
        axl = VGroup(Text("Δx", font_size=20, color=MUTED).next_to(axes[0], RIGHT, buff=0.1),
                     Text("Δy", font_size=20, color=MUTED).next_to(axes[1], UP, buff=0.05))
        sqrt_note = Text("radial scale: square root of displacement, so the small fences show", font_size=17, color=MUTED).to_edge(DOWN, buff=0.35)
        self.say("Let's slice the envelope at one axial load, the gravity load of minus 0.102 times f c k A g, and look "
                 "from above. I'll use a square-root scale outwards, otherwise the cracking fence would be a dot.")
        self.play(Create(axes), FadeIn(axl), FadeIn(sqrt_note))
        polys = {}
        rows = VGroup()
        for i, s in enumerate(STATE_ORDER):
            ring = full_ring(sl[s])
            if ring is None:
                continue
            pts = [cen + scale(r) * np.array([np.cos(a), np.sin(a), 0]) for a, r in ring]
            polys[s] = Polygon(*pts, color=STATE_COL[s], stroke_width=3)
            r0 = sl[s][0][1]
            rows.add(VGroup(Text(STATE_NAMES[s], font_size=20, color=STATE_COL[s]),
                            Text(f"{r0:.0f} mm", font_size=20, color=INK)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([4.6, 0.2, 0])
        rt = Text("along x:", font_size=20, color=MUTED).next_to(rows, UP, buff=0.25).align_to(rows, LEFT)
        self.play(FadeIn(rt))
        for i, s in enumerate([k for k in STATE_ORDER if k in polys]):
            self.play(Create(polys[s]), FadeIn(rows[i]), run_time=0.9)
        self.say("Cracking first, at only a few millimetres. Then yielding, spalling, buckling, crushing, and fracture "
                 "way out at the edge. Each fence is a closed loop around the pier's top.")
        self.sync()
        # diagonal weakness
        dg = VGroup(*[DashedLine(cen, cen + 3.1 * np.array([np.cos(a), np.sin(a), 0]), color=MUTED) for a in (0, np.pi / 4)])
        r0 = env_radius(sl["S"], 0.0)
        r45 = env_radius(sl["S"], np.pi / 4)
        self.say(f"Now look at the shape. The fences aren't circles. They're pinched along the diagonals. Spalling, for "
                 f"example: about {r0:.0f} millimetres straight along x, but only about {r45:.0f} along the diagonal.")
        self.play(Create(dg))
        self.sync()
        self.why("Why is a square pier weaker along its diagonal?",
                 ["bending diagonally, the corner is the point farthest from the neutral axis",
                  "so the corner concrete and the corner bar get the biggest strain",
                  "the alarms go off sooner: the fences pinch in along 45°"],
                 q_say="Why would a square be weaker along its diagonal?",
                 a_say="Because when you bend it diagonally, one corner sticks out farthest from the neutral axis. Strain "
                       "grows with distance from that axis, so the corner concrete and the corner bar get hit hardest. "
                       "The alarms go off sooner, and the fences pinch inward along forty five degrees. Hold that "
                       "thought. It turns into a design tip at the end.")
        self.clear_all()

        # stacks: Fig 3.13 style, one panel per state
        self.set_corner("3.3.2  Reading the envelope")
        hd = self.headline("Figs 3.13, 3.14  Each fence, at every axial load")
        self.play(FadeIn(hd))
        self.say("Now stack the slices for every axial load, one on top of another, and each fence becomes a surface. "
                 "Here are all six, seen at an angle. Compression at the bottom, tension at the top, as the thesis "
                 "draws it. Each panel has its own scale.")
        panels = VGroup()
        order = ["C", "Y", "F", "S", "B", "Cr"]
        for idx, s in enumerate(order):
            px, py = -4.3 + 4.3 * (idx % 3), 1.0 - 3.0 * (idx // 3)
            box = VGroup()
            vals = [r for p in ps for _, r in env[p][s] if r is not None]
            if not vals:
                continue
            mx = max(vals)
            for p in ps:
                ring = full_ring(env[p][s])
                if ring is None:
                    continue
                yoff = -thesis_ratio(p) * 0.0 + (-p) * 0.95   # compression (p > 0) lower down
                pts = [np.array([px, py + yoff, 0]) + (1.5 * r / mx) * np.array([np.cos(a), 0.32 * np.sin(a), 0]) for a, r in ring]
                box.add(Polygon(*pts, color=STATE_COL[s], stroke_width=1.6, fill_color=STATE_COL[s], fill_opacity=0.06))
            box.add(Text(STATE_NAMES[s], font_size=20, color=STATE_COL[s]).move_to([px, py + 1.25, 0]))
            panels.add(box)
        panels.scale_to_fit_height(5.6).move_to([0, -0.55, 0])
        self.play(LaggedStart(*[FadeIn(p) for p in panels], lag_ratio=0.25), run_time=3)
        self.sync()
        self.say("Look at the top row: cracking, yielding, fracture. These are tension states, and their surfaces flare "
                 "out towards the bottom, where the compression is. The bottom row: spalling, buckling, crushing. These "
                 "are compression states, and they shrink towards the bottom.")
        self.play(Indicate(panels[0]), Indicate(panels[1]), Indicate(panels[2]))
        self.play(Indicate(panels[3]), Indicate(panels[4]), Indicate(panels[5]))
        self.sync()
        self.why("Why does compression push the tension fences outward, and pull the compression fences inward?",
                 ["axial compression pre-squeezes every fibre",
                  "to crack or yield a bar in tension, the bending must first undo that squeeze: more sway needed",
                  "to spall or crush, the squeeze gives a head start: less sway needed"],
                 q_say="Why does that happen? Same pier, same strains, but the fences move.",
                 a_say="Because axial compression pre-squeezes every fibre. To crack the concrete or yield a bar in "
                       "tension, the bending first has to undo that squeeze, so the top must sway further. But for "
                       "spalling and crushing, the squeeze is a head start, so less sway is needed. Tension fences "
                       "expand, compression fences contract.")
        self.clear_all()

        # numbers along x for each state vs axial load: a small line plot
        hd = self.headline("Along x: the fence distance against axial load")
        self.play(FadeIn(hd))
        tr = [thesis_ratio(p) for p in ps]
        ax, labs = plot_axes([-0.9, 0.5, 0.3], [0, 1200, 200], 8.6, 4.6, "P / fck Ag  (compression negative)", "displacement along x (mm)", 18)
        VGroup(ax, labs).move_to([-1.2, -0.6, 0])
        self.play(Create(ax), FadeIn(labs))
        lines = VGroup()
        for s in STATE_ORDER:
            xs, ys = [], []
            for p in ps:
                r = env[p][s][0][1]
                if r is not None:
                    xs.append(thesis_ratio(p))
                    ys.append(r)
            if len(xs) >= 2:
                order_i = np.argsort(xs)
                lines.add(curve(ax, np.array(xs)[order_i], np.array(ys)[order_i], STATE_COL[s], 4))
        lg = legend([(STATE_NAMES[s], STATE_COL[s]) for s in STATE_ORDER], 19).move_to([5.0, 0.6, 0])
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.2), FadeIn(lg), run_time=3)
        self.say("Same story as numbers, along the x direction. Moving left means more compression. Cracking and "
                 "yielding climb. Spalling, buckling and crushing fall. Fracture climbs too, and in my simplified model "
                 "it runs right off the chart once the compression gets heavy. The thesis's fuller model shows what "
                 "happens next: close to the compression limit, the fracture fence swiftly turns inward. Why? Because "
                 "there, the compression damage states arrive one after another in quick succession, the pier gives up "
                 "very soon after, and the push ends long before any bar is stretched to fracture.")
        self.sync()
        self.clear_all()

        # damage order changes
        hd = self.headline("Fig 3.13(g)  The damage order changes with axial load")
        self.play(FadeIn(hd))
        rows = VGroup()
        pick = [p for p in ps if p in (-0.25, 0.0, 0.25, 0.55, 0.85)] or ps[::2]
        for p in pick:
            items = [(env[p][s][0][1], s) for s in STATE_ORDER if env[p][s][0][1] is not None]
            items.sort()
            seq = VGroup(*[Text(STATE_NAMES[s], font_size=20, color=STATE_COL[s]) for _, s in items]).arrange(RIGHT, buff=0.3)
            lab = Text(f"{thesis_ratio(p):+.2f}", font_size=22, color=MUTED)
            rows.add(VGroup(lab, seq).arrange(RIGHT, buff=0.6))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.32).shift(DOWN * 0.2)
        cap = Text("P/fckAg      order along x →", font_size=20, color=MUTED).next_to(rows, UP, buff=0.3).align_to(rows, LEFT)
        self.say("And here's the punchline of the envelope. Sort the fences by distance, for different axial loads. The "
                 "order of damage is not fixed! Under axial tension, the concrete is cracked before the push even "
                 "starts, the bars yield, and the pier can reach fracture without the cover ever spalling. Under heavy "
                 "compression, spalling jumps ahead of yielding, and at the heaviest loads the bars may never yield at all "
                 "before the core crushes.")
        self.play(FadeIn(cap), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.3))
        self.sync()
        self.say("So any method that assumes one damage order is bound to be wrong somewhere. And in an earthquake with "
                 "vertical shaking, the axial load swings up and down all the time. This method assumes no order at "
                 "all. It just watches which fence gets crossed. That's its real strength, and it works the same for "
                 "one, two or three directions of shaking.")
        self.sync()
        self.clear_all()


# =============================================================================
class C3S09_DamageIdentification(LectureScene):
    def construct(self):
        self.section_title("3.4", "Damage evaluation", "part one: which damage, in which order?")
        self.clear_all()
        self.set_corner("3.4.1  Identification")
        hd = self.headline("Give every damage state a number")
        self.play(FadeIn(hd))
        self.say("Here comes the clever bit. Now the lumped hinge is allowed back, for speed, in the dynamic runs, "
                 "because the strains are already baked into the fences. The evaluation has two parts: identify which "
                 "damage happened and in what order, then quantify how bad. Part one: give each damage state a number.")
        nums = VGroup(*[VGroup(Text(STATE_NAMES[s], font_size=24, color=STATE_COL[s]),
                               Text(str(STATE_VALUE[s]), font_size=56, color=STATE_COL[s], weight=BOLD)).arrange(DOWN, buff=0.2)
                        for s in STATE_ORDER]).arrange(RIGHT, buff=0.7).shift(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.3) for n in nums], lag_ratio=0.25))
        self.sync()
        self.say("Cracking, 1. Yielding, 3. Spalling, 6. Buckling, 12. Crushing, 14. Fracture, 21. The least severe gets "
                 "the smallest number, the most severe gets the biggest. Now, a puzzle for you. Why these odd numbers? "
                 "Why not just one to six?")
        self.sync()
        q = Text("Pause and think: why not 1, 2, 3, 4, 5, 6?", font_size=30, color=ACCENT).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(q))
        self.wait(2)
        self.sync()
        self.clear_all()

        hd = self.headline("Add them up: the Unique Damage Identification Number")
        self.play(FadeIn(hd))
        ex1 = MathTex(r"C + Y + S + B \;\Rightarrow\; 1 + 3 + 6 + 12 = 22", font_size=40).move_to([0, 1.6, 0])
        self.say("Because we're going to add them. A pier that cracked, yielded, spalled and buckled scores 1 plus 3 plus 6 "
                 "plus 12. Twenty two. That sum is the Unique Damage Identification Number, the U D I N.")
        self.play(Write(ex1))
        self.sync()
        bad = MathTex(r"\text{with } 1..6:\quad C + Cr = 1 + 5 = 6 = B", font_size=36, color=RED_C).move_to([0, 0.2, 0])
        self.say("With one to six, sums collide. Cracking plus crushing would be one plus five, six, the same as buckling "
                 "alone! You couldn't read the combination back. The thesis's numbers are chosen so that every "
                 "combination that can really happen gives a different sum. Twenty two can only mean cracking, yielding, "
                 "spalling and buckling.")
        self.play(Write(bad))
        self.sync()
        self.clear_all()

        # Table 3.2
        hd = self.headline("Table 3.2  The 18 damage scenarios (+ no damage)")
        self.play(FadeIn(hd))
        qcol = {"None": MUTED, "Slight": BLUE_C, "Moderate": GREEN_C, "Extensive": ACCENT, "Collapse": RED_C}
        cells = VGroup()
        for i, (lab, u, qd) in enumerate(DAMAGE_SCENARIOS):
            c = VGroup(Text(lab, font_size=19, color=INK), Text(str(u), font_size=22, color=qcol[qd], weight=BOLD)).arrange(RIGHT, buff=0.25)
            bg = RoundedRectangle(width=2.75, height=0.52, corner_radius=0.08, stroke_color=qcol[qd], stroke_width=1.5,
                                  fill_color=qcol[qd], fill_opacity=0.12)
            c.move_to(bg)
            cells.add(VGroup(bg, c))
        cells.arrange_in_grid(rows=5, cols=4, buff=(0.2, 0.18), flow_order="dr").shift(DOWN * 0.3)
        self.say("Table three point two lists every damage scenario a flexure-governed pier can actually reach. Eighteen of "
                 "them, plus no damage at all. And notice they come in bands. Slight in blue. Moderate in green. "
                 "Extensive in amber. Collapse in red.")
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.06), run_time=3)
        self.sync()
        udins = [u for _, u, _ in DAMAGE_SCENARIOS]
        unique = len(set(udins)) == len(udins)
        top_ok = max(u for _, u, q_ in DAMAGE_SCENARIOS if q_ != "Collapse")
        low_col = min(u for _, u, q_ in DAMAGE_SCENARIOS if q_ == "Collapse")
        chk = VGroup(
            Text(f"all 19 sums different: {'yes' if unique else 'NO'}", font_size=22, color=GREEN_C if unique else RED_C),
            Text(f"largest non-collapse: {top_ok}    smallest collapse: {low_col}", font_size=22, color=GREEN_C),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.3)
        self.say(f"Let's check it live. Are all the sums different? Yes. And look at this: the largest score without "
                 f"collapse is {top_ok}, and the smallest collapse score is {low_col}. The line between standing and "
                 f"collapsed falls exactly between 24 and 25. Beautiful!")
        self.play(FadeIn(chk))
        self.sync()
        self.clear_all()

        hd = self.headline("Two puzzles in the table")
        self.play(FadeIn(hd))
        p1 = VGroup(MathTex(r"F = 21 \;=\; C + S + Cr = 1 + 6 + 14", font_size=36),
                    para("A clash! But fracture alone can't happen: a bar must yield long before it snaps, and the concrete "
                         "round it cracks even earlier. So fracture always comes with C and Y, and the clash never shows "
                         "up in a real scenario.", size=22, width=11)).arrange(DOWN, buff=0.25).shift(UP * 1.0)
        self.say("Sharp viewers might spot something. Fracture alone is 21. But cracking plus spalling plus crushing is "
                 "also 1 plus 6 plus 14, 21. A clash! Is the system broken? No. Fracture alone can never happen. A bar "
                 "yields long before it snaps, and the concrete around it cracks before that. So fracture always comes "
                 "with cracking and yielding. The clash is impossible in practice. Only the real scenarios need to be "
                 "unique.")
        self.play(FadeIn(p1))
        self.sync()
        p2 = VGroup(Text("Collapse = fracture,  or  crushing and buckling (either order)", font_size=26, color=RED_C),
                    para("Spalling can happen alone (6), without cracking: under heavy compression the cover pops before "
                         "any concrete is in tension.", size=22, width=11)).arrange(DOWN, buff=0.25).shift(DOWN * 1.4)
        self.say("And the collapse rule. A pier is treated as theoretically collapsed if a bar fractures, or if the core "
                 "crushes and the bars buckle, in either order. Either way, it can no longer reliably hold up the deck. "
                 "Also notice spalling can appear alone, score 6, without cracking. Under heavy compression, the cover "
                 "can pop off before any concrete is even in tension.")
        self.play(FadeIn(p2))
        self.sync()
        self.clear_all()

        # QDI bands
        hd = self.headline("Qualitative Damage Identifier (QDI)")
        self.play(FadeIn(hd))
        ax = NumberLine(x_range=[0, 45, 5], length=11.5, color=MUTED, include_numbers=True, font_size=22).shift(DOWN * 0.2)
        bands = [(0, 0.4, "None", MUTED), (1, 5, "Slight", BLUE_C), (6, 11, "Moderate", GREEN_C), (18, 25, "Extensive", ACCENT), (25, 45, "Collapse", RED_C)]
        bg = VGroup()
        for a, b, nm, c in bands:
            r = Rectangle(width=max(ax.n2p(b)[0] - ax.n2p(a)[0], 0.08), height=0.6, color=c, fill_color=c, fill_opacity=0.35).move_to(
                [(ax.n2p(a)[0] + ax.n2p(b)[0]) / 2, ax.get_center()[1] + 0.55, 0])
            t = Text(nm, font_size=20, color=c).next_to(r, LEFT if nm == "None" else UP, buff=0.12)
            if nm == "None":
                t.shift(DOWN * 0.55)
            bg.add(VGroup(r, t))
        rng = Text("{0}   [1, 5)   [6, 11)   [18, 25)   [25, 45]", font_size=24, color=INK).next_to(ax, DOWN, buff=0.7)
        self.say("The bands get names: the Qualitative Damage Identifier, Q D I. Zero means no damage. One up to five, "
                 "slight. Six up to eleven, moderate. Eighteen up to twenty five, extensive. And twenty five to forty "
                 "five, collapse. Notice the gap between 11 and 18. No scenario lands there. And these names are just "
                 "labels for performance levels. A different design code can rename them to suit its own objectives.")
        self.play(Create(ax))
        self.play(LaggedStart(*[FadeIn(b) for b in bg], lag_ratio=0.3), FadeIn(rng))
        self.sync()
        self.clear_all()

        # Fig 3.15 routes and Table 3.3
        hd = self.headline("Fig 3.15  Routes between scenarios, and the 64 sequences")
        self.play(FadeIn(hd))
        routes, succ_map = valid_routes()
        edges = {(a, b) for a, vs in succ_map.items() for b in vs}
        lab_of = {u: lab for lab, u, _ in DAMAGE_SCENARIOS}
        layer = {u: (0 if u == 0 else lab_of[u].count("+") + 1) for u in udins}
        nodes = sorted({u for e in edges for u in e})
        pos = {}
        for L in range(1, 6):
            us = sorted([u for u in nodes if layer[u] == L])
            for k, u in enumerate(us):
                pos[u] = np.array([-5.4 + 2.6 * (L - 1), 2.2 - (k + 0.5) * 4.8 / max(len(us), 1) + 0.0, 0]) + DOWN * 0.4
        qof = {u: qd for _, u, qd in DAMAGE_SCENARIOS}
        dots = VGroup(*[VGroup(Circle(0.3, color=qcol[qof[u]], fill_color=qcol[qof[u]], fill_opacity=0.25),
                               Text(str(u), font_size=20, color=INK)).move_to(pos[u]) for u in nodes])
        arrows = VGroup(*[Arrow(pos[a], pos[b], buff=0.32, color=MUTED, stroke_width=2, max_tip_length_to_length_ratio=0.08) for a, b in sorted(edges)])
        cols_lab = VGroup(*[Text(f"{L} state{'s' if L > 1 else ''}", font_size=18, color=MUTED).move_to([-5.4 + 2.6 * (L - 1), 2.55, 0]) for L in range(1, 6)])
        self.say("How can a pier travel from one scenario to the next? Each step adds one damage state. Figure three "
                 "point fifteen draws every possible step. Damage always starts with either cracking, 1, or spalling "
                 "alone, 6.")
        self.play(FadeIn(cols_lab), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.03), run_time=3)
        self.sync()
        total = len(routes)
        res = Text(f"one state at a time, every route stopped anywhere: {total} sequences  (Table 3.3: 64)", font_size=22,
                   color=GREEN_C if total == 64 else ACCENT).to_edge(DOWN, buff=0.35)
        self.say(f"Every path through this map, stopping at any point, is one possible damage sequence. The thesis numbers "
                 f"them from 1 to 64: the Damage Sequence Number, D S N, in table three point three. I counted the paths, "
                 f"adding one damage state at a time: {total}. It matches!")
        self.play(FadeIn(res))
        self.sync()
        self.play(FadeOut(res))
        typo = VGroup(Text("Detective moment: three printed rows of Table 3.3 skip the one-state rule", font_size=22, color=ACCENT),
                      Text("DSN 25: 1-7-10-24-43 → 1-7-10-24-36      DSN 29, 30: 1-7-19-24-… → 1-7-21-24-36, -45", font_size=19, color=INK),
                      Text("the corrected three are exactly the routes missing from the printed table", font_size=18, color=MUTED)
                      ).arrange(DOWN, buff=0.12)
        typo.add_background_rectangle(color=BG, opacity=0.92, buff=0.15)
        # at the top, in place of the column labels, so it never sits on the nodes
        typo.move_to([0, 2.5, 0])
        self.say("A little detective moment, though. Three rows of the printed table break the one-state-at-a-time rule. "
                 "D S N 25 jumps from 24 to 43, which would mean crushing disappears, and D S N 29 and 30 jump from 19 to "
                 "24, swapping buckling for two other states. Those are almost certainly typos. And the three corrected "
                 "routes are exactly the three missing from the printed table. So the count of 64 still stands.")
        self.play(FadeOut(cols_lab), FadeIn(typo))
        self.sync()
        self.play(FadeOut(typo))
        ex = VGroup(Text("DSN 19 = 1 → 4 → 10 → 22 → 36", font_size=26, color=INK),
                    Text("cracking, yielding, spalling, buckling, then crushing", font_size=20, color=MUTED)).arrange(DOWN, buff=0.12)
        ex.add_background_rectangle(color=BG, opacity=0.9, buff=0.15)
        ex.move_to([0, 2.55, 0])
        on = VGroup(*[a for a, e in zip(arrows, sorted(edges)) if e in {(1, 4), (4, 10), (10, 22), (22, 36)}])
        self.say("For example, D S N 19: one, four, ten, twenty two, thirty six. Cracking, then yielding, then spalling, "
                 "then buckling, then crushing. The classic textbook order. Remember D S N 19, it shows up in the test "
                 "verification.")
        self.play(FadeIn(ex), arrows.animate.set_opacity(0.25))
        self.play(on.animate.set_opacity(1).set_color(ACCENT))
        self.sync()
        self.clear_all()


# =============================================================================
class C3S10_DamageQuantification(LectureScene):
    def construct(self):
        env = load_envelope()
        ps = shown(env)
        pz = 0.102 if 0.102 in env else min(ps, key=lambda p: abs(p - 0.1))
        sl = env[pz]
        self.section_title("3.4.2", "Quantification of damage", "part two: how bad, as one number")
        self.clear_all()
        self.set_corner("3.4.2  Quantification")
        hd = self.headline("Eq 3.18  The new damage index")
        self.play(FadeIn(hd))
        e318 = MathTex(r"DI_i = \begin{cases} \max\left[DI_{i-1},\ UDIN_i + \dfrac{|\Delta_i| - |\Delta_{i,PDS}|}{|\Delta_{i,SDS}| - |\Delta_{i,PDS}|}\right] & UDIN_i < 25 \\[10pt] UDIN_i & UDIN_i \ge 25\end{cases}",
                       font_size=36).move_to([0, 1.3, 0])
        self.say("Part two. How bad is it, right now, at time i? Equation three point eighteen. And it's the heart of the "
                 "whole chapter, so let's take it slowly.")
        self.play(Write(e318), run_time=3)
        self.sync()
        defs = VGroup(
            MathTex(r"\Delta_i", r"\text{: the top's displacement vector now}", font_size=28),
            MathTex(r"\Delta_{i,PDS}", r"\text{: the fence of the preceding damage state, same direction}", font_size=28),
            MathTex(r"\Delta_{i,SDS}", r"\text{: the fence of the succeeding damage state, same direction}", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -1.5, 0])
        self.say("Delta i is where the top of the pier is now. Delta P D S is the fence of the last damage state already "
                 "crossed, measured in the same direction. Delta S D S is the next fence out. So the fraction measures "
                 "how far the top has travelled from the last fence towards the next one. Zero means just crossed. Close "
                 "to one means almost at the next fence.")
        self.play(LaggedStart(*[FadeIn(d) for d in defs], lag_ratio=0.3))
        self.sync()
        self.say("So the damage index is the U D I N, the integer, plus that fraction, the decimal. The integer tells you "
                 "which damage states happened. The decimal tells you how far the pier is into the last one. Exactly what "
                 "we promised at the start.")
        self.sync()
        self.why("Why take the maximum with the previous value?",
                 ["damage doesn't heal when the pier swings back",
                  "the top may return close to the centre, but the cracks and buckled bars stay",
                  "so the index can only stay level or grow"],
                 q_say="And why the max with the previous value?",
                 a_say="Because damage doesn't heal. The pier swings back towards the centre, the fraction gets smaller, "
                       "but the spalled cover is still lying on the ground. So the index can only stay level or climb. "
                       "It's a ratchet.")
        self.why("Why does collapse start at 25, and not at 1 like the classical indices?",
                 ["the integer part is the damage scenario, so the scale must hold all 18 of them",
                  "from Table 3.2 every collapse scenario scores 25 or more, every other scenario 24 or less",
                  "once collapsed, the fraction means nothing, so DI = UDIN"],
                 q_say="And why is collapse 25 or more, when the classical indices collapse at one?",
                 a_say="Because the integer is the damage scenario itself, so the scale must hold all eighteen of them. "
                       "We saw it in the table: every collapse scenario scores 25 or more, everything else 24 or less. "
                       "And once collapsed, there's no next fence to travel towards, so the index is just the U D I N.")
        self.clear_all()

        # animated example: tune a path so the final DI lands on 22.47
        hd = self.headline(f"Fig 3.16  Watching the index grow (P/fckAg = {thesis_ratio(pz):.3f})")
        self.play(FadeIn(hd))
        cen = np.array([-2.4, -0.55, 0])
        R = 2.85
        rmax = max(r for s in STATE_ORDER for _, r in sl[s] if r is not None)
        sc = lambda r: R * np.sqrt(max(r, 0) / rmax)  # noqa: E731

        def to_scr(dx, dy):
            r = np.hypot(dx, dy)
            a = np.arctan2(dy, dx)
            return cen + sc(r) * np.array([np.cos(a), np.sin(a), 0])

        polys = VGroup()
        for s in STATE_ORDER:
            ring = full_ring(sl[s])
            if ring is None:
                continue
            polys.add(Polygon(*[to_scr(r * np.cos(a), r * np.sin(a)) for a, r in ring], color=STATE_COL[s], stroke_width=2.5))
        t = np.linspace(0, 1, 700)
        env_amp = np.minimum(1, (t / 0.55) ** 1.5) * np.where(t > 0.75, 1 - 0.6 * (t - 0.75) / 0.25, 1)
        base_x = env_amp * (np.sin(2 * np.pi * 6.0 * t) + 0.35 * np.sin(2 * np.pi * 13.1 * t + 0.4))
        base_y = env_amp * (0.55 * np.sin(2 * np.pi * 4.3 * t + 1.1) + 0.25 * np.sin(2 * np.pi * 9.7 * t))

        def final_di(k):
            return di_history(list(zip(k * base_x, k * base_y)), sl)[-1][0]

        target = 22.47
        lo, hi = 50.0, 2000.0
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if final_di(mid) < target:
                lo = mid
            else:
                hi = mid
        k = 0.5 * (lo + hi)
        path = list(zip(k * base_x, k * base_y))
        hist = di_history(path, sl)
        pts = [to_scr(x, y) for x, y in path]
        self.say("Let's watch it work. Here are the six fences at the gravity load, square-root scale again. Now an "
                 "earthquake shakes the pier, and I'll trace its top. Keep your eyes on the counter.")
        self.play(LaggedStart(*[Create(p) for p in polys], lag_ratio=0.2))
        idx = ValueTracker(0)
        trail = always_redraw(lambda: VMobject(stroke_color=INK, stroke_width=1.6, stroke_opacity=0.8).set_points_as_corners(
            pts[: max(2, int(idx.get_value()) + 1)]))
        dot = always_redraw(lambda: Dot(pts[int(idx.get_value())], color=WHITE, radius=0.07))

        def di_txt():
            di, u, att = hist[int(idx.get_value())]
            g = VGroup(Text("DI", font_size=26, color=MUTED), Text(f"{di:.2f}", font_size=60, color=ACCENT, weight=BOLD),
                          Text(f"UDIN {u}   {qdi(u)}", font_size=24, color=INK),
                          Text(" + ".join(STATE_NAMES[s] for s in att) if att else "no damage", font_size=18, color=MUTED)
                          ).arrange(DOWN, buff=0.15)
            # keep the board (and the box drawn round it later) inside the frame
            if g.width > 4.4:
                g.scale_to_fit_width(4.4)
            return g.move_to([4.3, 0.4, 0])
        board = always_redraw(di_txt)
        self.add(trail, dot, board)
        self.play(idx.animate.set_value(len(pts) - 1), run_time=24, rate_func=linear)
        self.sync()
        fin = hist[-1][0]
        self.say(f"And it settles at {fin:.2f}. Hey, that's the number from the very start of this video! Now you can "
                 "read it. Twenty two: cracking, yielding, spalling and buckling. Point four seven: the pier is almost "
                 "halfway from the buckling fence to the crushing fence. Extensive damage, but still standing.")
        box = SurroundingRectangle(board, color=ACCENT)
        self.play(Create(box))
        self.sync()
        self.say("Did you notice the counter jump? From about 1 straight to 4, then to 10, then 22. Since the U D I Ns "
                 "aren't consecutive, the index leaps whenever a new fence is crossed. Between jumps, it creeps up "
                 "slowly as the pier sways further towards the next fence.")
        self.sync()
        self.clear_all()

        # one backbone, three users
        hd = self.headline("Table 3.2: one backbone for three people")
        self.play(FadeIn(hd))
        ppl = VGroup(
            box_label("Designer: picks the performance objective,\na preferred QDI, so a range of DI and UDIN", BLUE_C, 30, w=11.5, h=1.5),
            box_label("Analyst: runs Tri-NRHA, gets the DI,\nand checks it is in the preferred range", GREEN_C, 30, w=11.5, h=1.5),
            box_label("Inspector: after the quake, sees which states\nhappened and adds up the UDIN by eye", ACCENT, 30, w=11.5, h=1.5),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.3)
        self.say("Remember the three-fold inadequacy? Here's the fix, all in one table. The designer picks a performance "
                 "objective as a preferred Q D I, which means a range of D I and U D I N. The analyst runs the "
                 "tri-directional analysis and checks that the D I falls in that range. If it does, the design is done. "
                 "And after a real earthquake, the inspector looks at the pier, sees cracks, spalling, maybe a buckled "
                 "bar, adds up the numbers, and checks the U D I N against the same range. No strain gauges needed!")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in ppl], lag_ratio=0.4))
        self.sync()
        self.check("A pier has cracked, yielded, spalled and its bars have buckled, in that order. What is its UDIN, "
                   "and has it collapsed?",
                   ["UDIN = 1 + 3 + 6 + 12 = 22.",
                    "Not collapsed: collapse needs a UDIN of 25 or more.",
                    "That's the 22 in 22.47; the .47 says it is 47% of the way to the next fence."],
                   q_say="Your turn. A pier has cracked, yielded, spalled, and its bars have buckled. What's its U D I N? "
                         "And has it collapsed?",
                   a_say="One plus three plus six plus twelve: twenty two. And no, it hasn't collapsed, because collapse "
                         "needs twenty five or more. That's the twenty two in our opening number. The point four seven "
                         "says it's forty seven percent of the way to the next fence.", think=5.0)
        self.recap(["Damage envelope: fences for six damage states, at every axial load",
                    "Tension fences expand, compression fences shrink with compression; the order changes",
                    "UDIN = sum of 1, 3, 6, 12, 14, 21: unique for all 18 scenarios",
                    "Collapse: UDIN ≥ 25 (fracture, or crushing + buckling)",
                    "DI = UDIN + fraction of the way to the next fence, never decreasing"],
                   "Let's recap the core idea. The damage envelope draws fences for six damage states, at every axial "
                   "load. Compression pushes tension fences out and pulls compression fences in, so the damage order "
                   "changes. Adding 1, 3, 6, 12, 14 and 21 gives a unique number for each of the 18 scenarios. Twenty "
                   "five or more means collapse. And the damage index is that number plus the fraction of the way to "
                   "the next fence, and it never goes down. Next: does it actually beat the classic Park Ang index? "
                   "Let's test it.")
