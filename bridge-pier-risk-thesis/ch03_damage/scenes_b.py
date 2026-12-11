"""Chapter 3, part B: the concrete laws, the six damage strains, and the check against tests
(3.1.1.3 to 3.1.3).

C3S04  Concrete in tension (Reinhardt, Eq 3.8), unconfined concrete (Carreira-Chu, Eq 3.9),
       confined concrete (Mander-Priestley-Park, Eq 3.10, circular 3.10.4, rectangular
       3.10.5 and Fig 3.6), fcp = 0.67 fck, hysteresis rules
C3S05  Strain-based identification of the six damage states (Eqs 3.11 to 3.15, fracture
       strain 0.05, Fig 3.7)
C3S06  Verification against five column tests (Table 3.1, Fig 3.8, Fig 3.9), including a
       live recomputation of the Table 3.1 strains from the equations

All curves are computed in common/damage.py. The Fig 3.9 force-displacement curves are not
in the text, so the scene reports the thesis's numbers instead of drawing invented curves.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.damage import *  # noqa: E402,F401,F403
from ch03_damage.plotting import plot_axes, curve, legend  # noqa: E402

ORANGE_C = "#ff9f43"


# =============================================================================
class C3S04_ConcreteLaws(LectureScene):
    def construct(self):
        self.section_title("3.1.1.3", "Concrete", "in tension, unconfined, and confined")
        self.clear_all()

        # ---- tension
        self.set_corner("3.1.1.3  Concrete in tension")
        hd = self.headline("3.1.1.3  Concrete in tension: Reinhardt")
        self.play(FadeIn(hd))
        self.say("Concrete next. And concrete has a famous weakness: it hates being pulled. Its tensile strength is only "
                 "about a tenth of its compressive strength. So why model tension at all? Because cracking is our very "
                 "first damage state, and cracking is a tension story.")
        self.sync()
        fck = 35.0
        Ec = ec_irc(fck)
        ft = 0.259 * fck ** (2 / 3)
        e1 = ft / Ec
        ax, labs = plot_axes([0, 4.5 * e1, e1], [0, 3.5, 0.5], 6.2, 3.8, "strain", "stress (MPa)", 18)
        VGroup(ax, labs).move_to([-3.1, -0.8, 0])
        ee = np.linspace(0, 4.2 * e1, 300)
        cr = curve(ax, ee, reinhardt(ee, fck), BLUE_C, 4)
        pk = Dot(ax.c2p(e1, ft), color=ACCENT)
        pkl = MathTex(r"(\varepsilon_{ctp}, f_t)", font_size=28, color=ACCENT).next_to(pk, UR, buff=0.1)
        ul = MathTex(r"\varepsilon_{ctu} = 4\,\varepsilon_{ctp}", font_size=28, color=MUTED).move_to(ax.c2p(3.6 * e1, 1.2))
        self.say("The Reinhardt model, from 1984. A straight line with slope E c up to the tensile strength f t. Then "
                 "a curved, softening tail down to zero.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(cr), run_time=2.5)
        self.play(FadeIn(pk), FadeIn(pkl), FadeIn(ul))
        self.sync()
        eqs = VGroup(
            MathTex(r"f_t = 0.259\,f_{ck}^{2/3}", font_size=32),
            MathTex(r"\varepsilon_{ctp} = f_t / E_c", font_size=32),
            MathTex(r"\varepsilon_{ctu} = 4\,\varepsilon_{ctp}", font_size=32),
            MathTex(r"E_c = 22000\left(\frac{f_{ck}+10}{12.5}\right)^{0.3}", font_size=32),
            Text("Eqs 3.8.1 to 3.8.4 (MPa)", font_size=18, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([3.6, 0.3, 0])
        self.say(f"The pieces. Tensile strength: 0.259 times f c k to the two thirds. For M 35 concrete that's about "
                 f"{ft:.1f} megapascals. The cracking strain is f t over E c, and E c comes from the Indian bridge "
                 f"code, I R C 112. That gives about {Ec/1000:.0f} gigapascals here, so the concrete cracks at a strain "
                 f"of only about {e1*1e6:.0f} millionths. Tiny! And the tail ends at four times that strain.")
        self.play(LaggedStart(*[FadeIn(e) for e in eqs], lag_ratio=0.3))
        self.sync()
        self.why("Why does the tail end at exactly four times the cracking strain?",
                 ["after cracking, the 'strain' is really a crack opening smeared over a length",
                  "Reinhardt's crack-opening law gives an opening at which no stress is left",
                  "divide that opening by the element size used in this study: about four cracking strains"],
                 q_say="But why four? It looks suspiciously round.",
                 a_say="Good eye. After cracking, the strain isn't really a strain any more. It's a crack opening, "
                       "smeared over the length of the element. Reinhardt's crack opening law says at what opening the "
                       "crack carries no more stress. Divide that opening by the mesh size used in this study, and you "
                       "land at about four times the cracking strain. So four comes from the mesh, not from thin air.")
        self.say("One more thing. Confinement doesn't change tension: ties squeeze concrete, they don't stop it cracking. "
                 "So the same tension law serves both the cover and the core.")
        self.sync()
        self.clear_all()

        # ---- unconfined
        self.set_corner("3.1.1.4  Concrete in compression")
        hd = self.headline("3.1.1.4  Unconfined concrete: Carreira-Chu")
        self.play(FadeIn(hd))
        e39 = MathTex(r"f_c = f_{cp}\,\frac{\beta\,(\varepsilon_c/\varepsilon_{cp})}{\beta - 1 + (\varepsilon_c/\varepsilon_{cp})^{\beta}}", font_size=40).move_to([0, 2.0, 0])
        t39 = Text("Eq 3.9", font_size=20, color=MUTED).next_to(e39, RIGHT, buff=0.3)
        self.say("Now compression, starting with the cover concrete, which has no ties outside it to hold it in. The "
                 "thesis uses Carreira and Chu, 1985. It's built on Popovics' famous single-expression curve: one "
                 "formula that rises, peaks, and falls, all in one go. And it was validated for cylinder strengths from "
                 "10 to 70 megapascals.")
        self.play(Write(e39), FadeIn(t39))
        self.sync()
        p2 = VGroup(MathTex(r"\beta = \left(\frac{f_{cp}}{32.4}\right)^3 + 1.55", font_size=32),
                    MathTex(r"\varepsilon_{cp} = (0.71 f_{cp} + 168)\times 10^{-5}", font_size=32)).arrange(RIGHT, buff=0.8).next_to(e39, DOWN, buff=0.3)
        self.play(FadeIn(p2))
        ax, labs = plot_axes([0, 0.006, 0.001], [0, 60, 10], 6.6, 3.0, "strain", "stress (MPa)", 18)
        VGroup(ax, labs).move_to([-2.6, -1.8, 0])
        ee = np.linspace(0, 0.006, 300)
        grades = [(20, BLUE_C), (35, ACCENT), (60, RED_C)]
        cs = VGroup(*[curve(ax, ee, carreira_chu(ee, g), c, 4)
                      for g, c in grades])
        lg = legend([(f"fcp = {g} MPa", c) for g, c in grades], 19).move_to([4.6, -1.6, 0])
        self.say("Watch what strength does to the shape. The weak 20 megapascal concrete has a broad, gentle peak and a "
                 "long tail. The strong 60 megapascal concrete has a sharp peak and a steep fall. That's what beta "
                 "does: it grows with the cube of strength, so stronger concrete is more brittle.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.3), FadeIn(lg), run_time=3)
        self.sync()
        self.clear_all()

        # ---- why 0.67
        hd = self.headline("Which concrete strength? fcp = 0.67 fck")
        self.play(FadeIn(hd))
        chain = VGroup(
            box_label("fck\ncube strength\n(the number on the drawing)", BLUE_C, 22, w=3.4, h=1.8),
            box_label("× 0.80\ncube → cylinder", MUTED, 22, w=2.6, h=1.4),
            box_label("× 0.85\ndirect → bending\ncompression", MUTED, 22, w=2.8, h=1.6),
            box_label("fcp = 0.67 fck", ACCENT, 26, w=2.8, h=1.2),
        ).arrange(RIGHT, buff=0.35)
        self.say("Small detail, big effect. Which strength goes into these formulas? The models were calibrated on "
                 "cylinders crushed in direct compression. But Indian designers specify cube strength, f c k. A cube "
                 "is squat, and the platens grip it, so it reads higher. Times 0.8 converts cube to cylinder. Then "
                 "concrete in a bending member performs a bit below a cylinder in pure compression, so times 0.85. "
                 "Together: f c p equals 0.67 f c k. Ring a bell? It's the same 0.67 in the Indian code's stress block!")
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in chain], lag_ratio=0.4))
        self.sync()
        self.clear_all()

        # ---- confined
        self.set_corner("3.1.1.4  Confined concrete")
        hd = self.headline("Confined concrete: Mander-Priestley-Park")
        self.play(FadeIn(hd))
        self.say("Now the core, inside the ties. Here's a party trick. Squeeze a sponge in your fist and press down on "
                 "it: it's much harder to crush. Concrete is the same. When you press concrete, it tries to bulge "
                 "sideways. The ties resist that bulge, so they squeeze back. That sideways squeeze is the confining "
                 "pressure, and it makes the core both stronger and far more ductile.")
        core = Square(side_length=2.6, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.35).move_to([-3.5, -0.4, 0])
        tie = Square(side_length=2.8, color=BLUE_C, stroke_width=5).move_to(core)
        arrows_out = VGroup(*[Arrow(core.get_center() + d * 0.6, core.get_center() + d * 1.5, color=RED_C, buff=0) for d in (LEFT, RIGHT, UP, DOWN)])
        arrows_in = VGroup(*[Arrow(core.get_center() + d * 2.2, core.get_center() + d * 1.45, color=BLUE_C, buff=0) for d in (LEFT, RIGHT, UP, DOWN)])
        tl1 = Text("concrete bulges", font_size=20, color=RED_C).next_to(core, DOWN, buff=0.7)
        tl2 = Text("ties push back", font_size=20, color=BLUE_C).next_to(tl1, DOWN, buff=0.1)
        self.play(FadeIn(core), Create(tie))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows_out], lag_ratio=0.1), FadeIn(tl1))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows_in], lag_ratio=0.1), FadeIn(tl2))
        self.sync()
        e310 = VGroup(
            MathTex(r"f_c = f_{ccp}\,\frac{x\,r}{r - 1 + x^r}", font_size=34),
            MathTex(r"x = \varepsilon_c/\varepsilon_{ccp}", font_size=30),
            MathTex(r"\varepsilon_{ccp} = \varepsilon_{cp}\left[1 + 5\left(\frac{f_{ccp}}{f_{cp}} - 1\right)\right]", font_size=30),
            MathTex(r"r = \frac{E_c}{E_c - f_{ccp}/\varepsilon_{ccp}}", font_size=30),
            Text("Eqs 3.10 to 3.10.3", font_size=18, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([2.6, -0.3, 0])
        self.say("Mander, Priestley and Park, 1988, turned that into equations. Same Popovics shape again. But the peak "
                 "is now the confined strength f c c p, and the strain at the peak grows five times as fast as the "
                 "strength gain. Ten percent stronger means fifty percent more strain at peak. Confinement buys "
                 "ductility much more than strength.")
        self.play(LaggedStart(*[FadeIn(e) for e in e310], lag_ratio=0.3))
        self.sync()
        self.clear_all()

        # Mander fccp from fl, and the curves
        hd = self.headline("Eq 3.10.4  How much stronger? (circular sections)")
        self.play(FadeIn(hd))
        e3104 = MathTex(r"f_{ccp} = f_{cp}\left[-1.254 + 2.254\sqrt{1 + \frac{7.94 f_l'}{f_{cp}}} - \frac{2 f_l'}{f_{cp}}\right]", font_size=36).move_to([0, 2.1, 0])
        e3104a = MathTex(r"f_l' = \tfrac12\,K_e\,\rho_s\,f_{yT}", font_size=32).next_to(e3104, DOWN, buff=0.3)
        self.say("How much stronger? For a circular pier, equation three point ten point four. Feed in the effective "
                 "confining pressure f l prime: half of the confinement effectiveness K e, times the volumetric ratio "
                 "of ties, times their yield stress.")
        self.play(Write(e3104))
        self.play(Write(e3104a))
        self.sync()
        fcp = 0.67 * 35
        ax, labs = plot_axes([0, 0.025, 0.005], [0, 50, 10], 6.6, 3.4, "strain", "stress (MPa)", 18)
        VGroup(ax, labs).move_to([-2.6, -1.5, 0])
        ee = np.linspace(0, 0.025, 400)
        fl = ValueTracker(2.0)
        unc = curve(ax, ee, carreira_chu(ee, fcp), MUTED, 3)
        conf = always_redraw(lambda: curve(ax, ee, mander(ee, fcp, mander_fccp(fcp, fl.get_value()), 35.0), RED_C, 4))
        rd = always_redraw(lambda: MathTex(rf"f_l' = {fl.get_value():.1f}\ \text{{MPa}} \Rightarrow f_{{ccp}} = {mander_fccp(fcp, fl.get_value()):.1f}\ \text{{MPa}}",
                                           font_size=28).move_to([3.7, -0.6, 0]))
        lg = legend([("unconfined (cover)", MUTED), ("confined (core)", RED_C)], 19).move_to([3.7, -2.0, 0])
        self.say("Let's turn the squeeze up. Grey is the cover concrete. Red is the core.")
        self.play(Create(ax), FadeIn(labs), Create(unc))
        self.add(conf, rd)
        self.play(FadeIn(lg))
        self.sync()
        self.play(fl.animate.set_value(6.0), run_time=3)
        self.say("More squeeze, and the red peak climbs, and slides far to the right. And notice the root and the minus "
                 "sign in the formula: the benefit grows more and more slowly. Doubling the ties doesn't double the "
                 "gain.")
        self.sync()
        self.play(fl.animate.set_value(3.0), run_time=1.5)
        self.why("Why the effectiveness factor Ke? Isn't all the tie steel useful?",
                 ["between two hoops, the concrete arches: the part outside the arches gets no squeeze",
                  "only the effectively confined area counts",
                  "Ke = effective area / core area, smaller for widely spaced hoops"],
                 q_say="Why that effectiveness factor K e? Isn't all the tie steel working?",
                 a_say="Not quite. Between two hoops, the squeeze travels through the concrete in arches. The concrete "
                       "outside those arches, near the surface between the hoops, gets no squeeze at all. So only the "
                       "effectively confined area counts. K e is that area over the core area. Spread the hoops out, "
                       "the arches get deeper, and K e drops.")
        self.clear_all()

        # rectangular
        hd = self.headline("Eq 3.10.5, Fig 3.6  Rectangular and square sections")
        self.play(FadeIn(hd))
        B = 2.8
        sq = Square(side_length=B, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.3).move_to([-3.6, -0.3, 0])
        bars = VGroup()
        for i in range(4):
            for j in range(4):
                if i in (0, 3) or j in (0, 3):
                    bars.add(Dot(sq.get_corner(DL) + np.array([0.25 + i * (B - 0.5) / 3, 0.25 + j * (B - 0.5) / 3, 0]), color=GREEN_C, radius=0.07))
        arches = VGroup()
        for k in range(4):
            side = [(UP, RIGHT), (DOWN, RIGHT), (LEFT, UP), (RIGHT, UP)][k]
            n, t = side
            for m in range(3):
                a = sq.get_center() + n * (B / 2 - 0.25) + t * (-(B - 0.5) / 2 + m * (B - 0.5) / 3)
                b = a + t * (B - 0.5) / 3
                arches.add(ArcBetweenPoints(a, b, angle=(-1 if (k in (0, 3)) else 1) * 0.9 * (1 if k < 2 else -1), color=ACCENT, stroke_width=3))
        self.say("Square piers, like our representative pier, are harder. A circular hoop squeezes evenly, like a belt. "
                 "A square tie pulls straight between corners, so it only really pushes where bars are held by ties or "
                 "cross ties. In between, the concrete arches again, now in plan as well. K e for a rectangle, the "
                 "thesis's K three r, subtracts those arch areas: the sum of the clear spacings squared, over six times "
                 "the core area.")
        self.play(FadeIn(sq), FadeIn(bars))
        self.play(LaggedStart(*[Create(a) for a in arches], lag_ratio=0.05), run_time=2)
        self.sync()
        k = VGroup(MathTex(r"K_{3r} = \frac{\left(1 - \frac{\sum S_h^2}{6 B_{cx} B_{cy}}\right)\left(1 - \frac{S_v}{2B_{cx}}\right)\left(1 - \frac{S_v}{2B_{cy}}\right)}{1 - \rho_{cc}}", font_size=30),
                   MathTex(r"f_{Mx} = K_{3r}\,\rho_x\,f_{yT},\quad f_{My} = K_{3r}\,\rho_y\,f_{yT}", font_size=30)).arrange(DOWN, buff=0.35).move_to([2.6, 0.7, 0])
        self.play(Write(k[0]))
        self.play(Write(k[1]))
        Kv, fmx, fmy = rect_confinement(1200, 1200, 4, 4, 32, 32, 200 - 25, 200 - 25, 125, 12, 124, 25, 500)
        n2 = para(f"For our 1.3 m pier with 12 mm ties every 125 mm: K3r ≈ {Kv:.2f}, fM ≈ {fmx:.2f} MPa each way. "
                  f"With unequal fMx and fMy, read fccp/fcp off Mander's chart (Fig 3.6).", size=20, color=MUTED, width=6.2).move_to([2.6, -1.6, 0])
        self.say("And since a rectangle can be confined differently in x and y, there are two confining stresses, f M x "
                 "and f M y. Mander's chart, figure three point six, turns that pair into the strength gain. When they "
                 "are equal, it gives the same answer as the circular formula.")
        self.play(FadeIn(n2))
        self.sync()
        self.clear_all()

        hd = self.headline("Loading and unloading: hysteresis rules")
        self.play(FadeIn(hd))
        hy = VGroup(
            box_label("concrete: Mander's cyclic rule", RED_C, 24, w=5.4, h=1.0),
            box_label("bars: Prager's isotropic hardening", GREEN_C, 24, w=5.4, h=1.0),
        ).arrange(RIGHT, buff=0.5).shift(UP * 0.5)
        self.say("Last piece. Earthquakes don't push once, they push back and forth. So each law needs rules for "
                 "unloading and reloading. Concrete follows Mander's cyclic rules. Bars follow Prager's isotropic "
                 "hardening rule, from 1955: every time the bar yields further, its yield surface grows equally in "
                 "tension and compression. We met these rules back in chapter two.")
        self.play(FadeIn(hy[0]), FadeIn(hy[1]))
        self.sync()
        self.clear_all()


# =============================================================================
class C3S05_DamageStrains(LectureScene):
    def construct(self):
        self.section_title("3.1.2", "Strain-based identification of damage states", "six strains, six alarms")
        self.clear_all()
        hd = self.headline("We need six alarm thresholds")
        self.play(FadeIn(hd))
        self.say("The laws tell the analysis how materials behave. But we also need six alarm thresholds: the strain at "
                 "which each damage state is declared. Think of six smoke detectors, each tuned to a different fire.")
        self.sync()
        rows = [
            ("cracking", r"\varepsilon_{ctp} = f_t / E_c", "Eq 3.11, Reinhardt", BLUE_C),
            ("spalling", r"\varepsilon_{cu} = \dfrac{3 + 0.29 f_{cp}}{145 f_{cp} - 1000}", "Eq 3.12, Kent-Park", ACCENT),
            ("crushing", r"\varepsilon_{ccu} = \varepsilon_{cu}\left[1 + 5\left(\dfrac{f_{ccp}}{f_{cp}} - 1\right)\right]", "Eq 3.13, Zahn-Park-Priestley", RED_C),
            ("yielding", r"\varepsilon_y = \varepsilon_p + f_y / E_s", "Eq 3.14", GREEN_C),
            ("buckling", r"\varepsilon_b = \dfrac{f_b}{E_s} + \varepsilon_p\left(\dfrac{f_b}{f_y}\right)^{\alpha}", "Eq 3.15, Papia-Russo-Zingone", PURPLE_C),
            ("fracture", r"\varepsilon_f = 0.05", "low-cycle fatigue", ORANGE_C),
        ]
        g = VGroup()
        for nm, tex, src, col in rows:
            g.add(VGroup(Text(nm, font_size=24, color=col, weight=BOLD),
                         MathTex(tex, font_size=30), Text(src, font_size=18, color=MUTED)))
        for r in g:
            r[0].move_to([-5.3, 0, 0]); r[1].move_to([-0.6, 0, 0]); r[2].move_to([4.6, 0, 0])
        g.arrange(DOWN, buff=0.22).shift(DOWN * 0.3)
        for r in g:
            r[0].set_x(-5.3); r[1].set_x(-0.6); r[2].set_x(4.6)
        self.play(LaggedStart(*[FadeIn(r) for r in g], lag_ratio=0.3), run_time=3)
        self.say("Here's the full set. Let's go through them, because each one has a story.")
        self.sync()
        self.play(Indicate(g[0]))
        self.say("Cracking: the strain at peak tensile stress, straight from Reinhardt. Same as equation three point "
                 "eight point two.")
        self.sync()
        self.play(Indicate(g[1]))
        self.say("Spalling. The Carreira Chu curve has no end point, it's silent on that. So the thesis borrows Kent and "
                 "Park, 1971. Their formula gives the strain where the falling branch has dropped to half the peak "
                 "stress. When cover concrete has lost half its strength, it's coming off.")
        self.sync()
        self.clear_all()

        hd = self.headline("Crushing: why not use Mander's own limit?")
        self.play(FadeIn(hd))
        self.say("Crushing is more interesting. Mander's tests were pure axial compression, and they declared the core "
                 "crushed when the first hoop snapped. The thesis says: that's not realistic for a pier. Two reasons.")
        rs = VGroup(
            box_label("1  Once a hoop yields, its tangent stiffness is nearly zero.\nThe extra squeeze stops growing, long before it snaps.", BLUE_C, 22, w=11.4, h=1.3),
            box_label("2  In bending, the neutral axis sits inside the section,\nso only part of the core is squeezed. The curvature\nneeded to snap a hoop is far too large to rely on.", RED_C, 22, w=11.4, h=1.6),
        ).arrange(DOWN, buff=0.4).shift(DOWN * 0.2)
        self.play(FadeIn(rs[0], shift=UP * 0.2))
        self.sync()
        self.play(FadeIn(rs[1], shift=UP * 0.2))
        self.sync()
        self.say("So the thesis takes Zahn, Park and Priestley's convention from 1990. Scale the spalling strain by the "
                 "same factor that confinement scales the peak strain. Remember that one plus five times the strength "
                 "gain? Same factor. Crushing strain over spalling strain equals confined peak strain over unconfined "
                 "peak strain. Simple and self-consistent.")
        self.sync()
        self.clear_all()

        hd = self.headline("Yielding, buckling, fracture")
        self.play(FadeIn(hd))
        self.say("Yielding: with no plateau, yield is the 0.2 percent proof point, so the yield strain is 0.002 plus f y "
                 "over E s. For a 500 megapascal bar, that's 0.0045. Notice: more than double the elastic strain of "
                 "0.0025. Buckling: plug f b into Ramberg Osgood, as we saw.")
        ey = MathTex(r"\varepsilon_y = 0.002 + \frac{500}{200000} = 0.0045", font_size=36).move_to([0, 1.6, 0])
        self.play(Write(ey))
        self.sync()
        ax, labs = plot_axes([0, 4, 1], [0, 0.18, 0.03], 5.5, 3.2, "", "fracture strain", 18)
        VGroup(ax, labs).move_to([-3.0, -1.3, 0])
        b1 = Rectangle(width=1.0, height=ax.y_axis.unit_size * 0.15, color=BLUE_C, fill_opacity=0.7).move_to(ax.c2p(1, 0.075))
        b2 = Rectangle(width=1.0, height=ax.y_axis.unit_size * 0.05, color=ORANGE_C, fill_opacity=0.7).move_to(ax.c2p(3, 0.025))
        l1 = Text("one pull", font_size=18).next_to(b1, DOWN, buff=0.15)
        l2 = Text("cyclic, in a pier", font_size=18).next_to(b2, DOWN, buff=0.15)
        v1 = Text("~0.15", font_size=20, color=BLUE_C).next_to(b1, UP, buff=0.1)
        v2 = Text("0.05", font_size=20, color=ORANGE_C).next_to(b2, UP, buff=0.1)
        self.say("And fracture. Pull a bar once in a testing machine and it stretches to about fifteen percent before "
                 "it snaps. But in an earthquake, it's bent back and forth, sometimes buckled and straightened again. "
                 "That's low-cycle fatigue, like bending a paperclip until it breaks. So the thesis takes a modest five "
                 "percent, for every grade, every number of cycles, every tie spacing.")
        self.play(Create(ax), FadeIn(labs))
        self.play(GrowFromEdge(b1, DOWN), FadeIn(l1), FadeIn(v1))
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), FadeIn(v2))
        clip = VMobject(stroke_color=MUTED, stroke_width=5).set_points_smoothly(
            [[3.0, -2.0, 0], [3.0, 0.0, 0], [3.4, 0.3, 0], [3.8, 0.0, 0], [3.8, -1.6, 0], [3.5, -1.8, 0], [3.2, -1.6, 0], [3.2, -0.3, 0]])
        self.play(Create(clip))
        self.play(Wiggle(clip))
        self.sync()
        self.why("Why not use a smarter fatigue model, one that counts the cycles?",
                 ["the alarm strains must be known BEFORE the analysis, to draw the envelope",
                  "a cycle-counting limit is only known after the analysis has run",
                  "any other material model can be swapped in, as long as it gives fixed strains"],
                 q_say="But wouldn't a cleverer model, one that counts cycles or strain rate, be more accurate?",
                 a_say="Maybe! But here's the catch. The alarm thresholds must be known before the analysis, because "
                       "the damage envelope is drawn from them. A limit that depends on the number of cycles is only "
                       "known after the earthquake analysis has run. So it can't be used to draw the fences. The thesis "
                       "is honest about it: any other model can be swapped in, as long as it gives fixed strains.")
        self.clear_all()

        # Fig 3.7
        st = damage_strains(fck=35.0, fy=500.0, fu_fy=1.25, fccp=1.45 * 0.67 * 35, fb=1.06 * 500)
        hd = self.headline("Fig 3.7  The six alarms on the material curves (M35, fy 500)")
        self.play(FadeIn(hd))
        fcp = 0.67 * 35
        ax1, l1 = plot_axes([0, 0.022, 0.005], [0, 40, 10], 5.6, 3.6, "strain", "stress (MPa)", 17)
        VGroup(ax1, l1).move_to([-3.3, -0.7, 0])
        ee = np.linspace(0, 0.022, 300)
        cu = curve(ax1, ee, carreira_chu(ee, fcp), MUTED, 3)
        cc = curve(ax1, ee, mander(ee, fcp, st.fccp, 35.0), RED_C, 4)
        ax2, l2 = plot_axes([0, 0.06, 0.01], [0, 700, 100], 5.6, 3.6, "strain", "stress (MPa)", 17)
        VGroup(ax2, l2).move_to([3.3, -0.7, 0])
        es = np.linspace(0, 0.06, 300)
        cs = curve(ax2, es, ro_stress(es, 500, 1.25), GREEN_C, 4)
        self.say("Figure three point seven puts the alarms on the curves. On the left, concrete in compression: grey "
                 "cover, red core. On the right, a bar.")
        self.play(Create(ax1), FadeIn(l1), Create(ax2), FadeIn(l2))
        self.play(Create(cu), Create(cc), Create(cs), run_time=2.5)
        marks = VGroup()
        # label placement: (height fraction, side) so the close yield/buckling lines don't collide
        for axx, x, nm, col, hf, side in [(ax1, st.eps_cu, "spalling", ACCENT, 0.92, UP), (ax1, st.eps_ccu, "crushing", RED_C, 0.92, UP),
                                          (ax2, st.eps_y, "yielding", GREEN_C, 0.40, LEFT), (ax2, st.eps_b, "buckling", PURPLE_C, 0.25, RIGHT),
                                          (ax2, st.eps_f, "fracture", ORANGE_C, 0.92, UP)]:
            top = axx.c2p(x, axx.y_range[1] * 0.92)
            ln = DashedLine(axx.c2p(x, 0), top, color=col)
            tx = Text(f"{nm}\n{x:.4f}", font_size=15, color=col)
            if side is UP:
                tx.next_to(top, UP, buff=0.05)
            else:
                tx.next_to(axx.c2p(x, axx.y_range[1] * hf), side, buff=0.08)
            tx.add_background_rectangle(color=BG, opacity=0.85, buff=0.03)
            marks.add(VGroup(ln, tx))
        self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.4), run_time=3)
        crk = Text(f"cracking: {st.eps_ctp:.5f} (tension, too small to see here)", font_size=18, color=BLUE_C).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(crk))
        self.say(f"For M 35 concrete and 500 megapascal bars: spalling at {st.eps_cu:.4f}, crushing at {st.eps_ccu:.3f}. "
                 f"Yield at {st.eps_y:.4f}, buckling at {st.eps_b:.4f}, fracture at 0.05. And cracking at a minuscule "
                 f"{st.eps_ctp*1e6:.0f} millionths, way too small to see on this scale. Six alarms, ready.")
        self.sync()
        self.clear_all()


# =============================================================================
class C3S06_Verification(LectureScene):
    def construct(self):
        self.section_title("3.1.3", "Verification", "do these laws reproduce real column tests?")
        self.clear_all()
        hd = self.headline("Five columns, pushed back and forth in labs")
        self.play(FadeIn(hd))
        names = ["GillS3\nGill 1979", "Ghee81U3\nGhee 1981", "Tanaka90U9\nTanaka 1990", "BaeS17-3UT\nBae 2005", "BaeS24-2UT\nBae 2005"]
        cards = VGroup(*[box_label(n, c, 20, w=2.3, h=1.2) for n, c in zip(names, [BLUE_C, GREEN_C, ACCENT, PURPLE_C, RED_C])]).arrange(RIGHT, buff=0.25).shift(UP * 1.0)
        self.say("Fine-tuned models are nice. But do they work? The thesis checks them against five real columns, tested "
                 "under slow, reversed cyclic pushes, by Gill, Ghee, Tanaka, and two by Bae. They're modelled in "
                 "SAP 2000, with these material laws and alarm strains.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.25))
        self.sync()
        # Fig 3.8 section sketch
        sq = Square(side_length=2.4, color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.25).move_to([-3.6, -1.6, 0])
        core = Square(side_length=1.95, color=BLUE_C).move_to(sq)
        bars = VGroup(*[Dot(core.get_corner(DL) + np.array([0.12 + i * 1.71 / 3, 0.12 + j * 1.71 / 3, 0]), color=GREEN_C, radius=0.06)
                        for i in range(4) for j in range(4) if i in (0, 3) or j in (0, 3)])
        bl = Text("Bx × By, core Bcx × Bcy,\nties every Sv", font_size=18, color=MUTED).next_to(sq, RIGHT, buff=0.3)
        self.say("Figure three point eight shows a typical section: square or rectangular, ties around the edge bars, "
                 "cross ties inside, loaded along y.")
        self.play(FadeIn(sq), Create(core), FadeIn(bars), FadeIn(bl))
        self.sync()
        self.clear_all()

        # Table 3.1 inputs
        hd = self.headline("Table 3.1  Inputs and computed strains (selected rows)")
        self.play(FadeIn(hd))
        hdrs = ["", "GillS3", "Ghee81U3", "Tanaka90U9", "BaeS17-3UT", "BaeS24-2UT"]
        data = [
            ["H (mm)", "1500", "1600", "1784", "3048", "3048"],
            ["Bx × By", "550²", "400²", "400×600", "440²", "610²"],
            ["P (kN)", "2719", "1435", "646", "4118", "7947"],
            ["fcp (MPa)", "21.4", "23.6", "26.9", "43.4", "43.4"],
            ["fy (MPa)", "375", "427", "432", "496", "503"],
            ["fu/fy", "1.695", "1.25", "1.25", "1.28", "1.315"],
            ["fb (MPa)", "538", "456", "485", "540", "572"],
            ["fccp (MPa)", "32.6", "37.1", "40.0", "60.1", "61.3"],
            ["Lp (mm)", "528", "354", "426", "521", "612"],
        ]
        tbl = Table([r[1:] for r in data], row_labels=[Text(r[0], font_size=20, color=MUTED) for r in data],
                    col_labels=[Text(h, font_size=20, color=ACCENT) for h in hdrs[1:]],
                    include_outer_lines=False, element_to_mobject=lambda s: Text(s, font_size=20, color=INK),
                    line_config={"stroke_color": MUTED, "stroke_width": 1}, h_buff=0.45, v_buff=0.16)
        tbl.scale_to_fit_width(11.5).shift(DOWN * 0.3)
        self.say("Table three point one has every input. Heights from one and a half to three metres. Axial loads up to "
                 "almost 8000 kilonewtons. Concrete from 21 to 43 megapascals. And every row below is computed from "
                 "the equations we've just built: buckling stresses, confined strengths, and so on.")
        self.play(FadeIn(tbl))
        self.sync()
        self.say("Notice GillS3. Its steel has a strength ratio of 1.695, way above the usual. That much hardening pushes "
                 "its buckling stress to 538, way above its 375 yield.")
        self.play(Indicate(tbl.get_columns()[1], color=ACCENT))
        self.sync()
        self.clear_all()

        # live check
        hd = self.headline("Let's check: recompute the strains ourselves")
        self.play(FadeIn(hd))
        self.say("Now, I didn't want to just trust the table. So I recomputed the strains from the equations, using the "
                 "table's inputs. Here's what came out. Thesis value on the left, my value on the right.")
        rows = check_table_3_1()
        want = ["eps_y", "eps_b", "eps_cu", "eps_ccu", "ft"]
        nice = {"eps_y": "εy", "eps_b": "εb", "eps_cu": "εcu", "eps_ccu": "εccu", "ft": "ft"}
        specs = ["GillS3", "Ghee81U3", "Tanaka90U9", "BaeS17-3UT"]
        cells = []
        for q in want:
            row = [nice[q]]
            for s in specs:
                th, c = [(t, v) for (k, qq, t, v) in rows if k == s and qq == q][0]
                fmt = "{:.2f}" if q == "ft" else "{:.5f}"
                row.append(fmt.format(th) + " | " + fmt.format(c))
            cells.append(row)
        t2 = Table([c[1:] for c in cells], row_labels=[Text(c[0], font_size=20, color=MUTED) for c in cells],
                   col_labels=[Text(s, font_size=20, color=ACCENT) for s in specs],
                   include_outer_lines=False, element_to_mobject=lambda s: Text(s, font_size=19, color=INK),
                   line_config={"stroke_color": MUTED, "stroke_width": 1}, h_buff=0.5, v_buff=0.22)
        t2.scale_to_fit_width(11.8).shift(DOWN * 0.2)
        self.play(FadeIn(t2))
        ticks = VGroup(*[Text("✓", font_size=30, color=GREEN_C).next_to(t2.get_rows()[i + 1], RIGHT, buff=0.15) for i in range(len(want))])
        self.play(LaggedStart(*[FadeIn(t, scale=1.6) for t in ticks], lag_ratio=0.3))
        self.say("Every one matches, to the rounding! The yield strains, the buckling strains from Ramberg Osgood, Kent "
                 "Park's spalling strains, the Zahn crushing strains, and Reinhardt's tensile strengths. That tells us "
                 "two things. The equations as written in the thesis are the ones actually used. And now we really "
                 "understand where every number in that table comes from.")
        self.sync()
        self.clear_all()

        # Fig 3.9 results
        self.set_corner("3.1.3  Verification")
        hd = self.headline("Fig 3.9  How close did the analysis get?")
        self.play(FadeIn(hd))
        res = VGroup(
            VGroup(Text("initial stiffness", font_size=26, color=INK), Text("within 0.82%", font_size=34, color=GREEN_C, weight=BOLD)).arrange(DOWN, buff=0.15),
            VGroup(Text("peak strength, first three", font_size=26, color=INK), Text("within 1.78%", font_size=34, color=GREEN_C, weight=BOLD)).arrange(DOWN, buff=0.15),
            VGroup(Text("peak strength, the two Bae columns", font_size=26, color=INK), Text("+8.28%  and  +11.76%", font_size=34, color=ACCENT, weight=BOLD)).arrange(DOWN, buff=0.15),
        ).arrange(DOWN, buff=0.5).shift(UP * 0.2)
        self.say("Figure three point nine compares force against displacement, test against analysis. The initial "
                 "stiffness matches all five within 0.82 percent. The peak strength of the first three within 1.78 "
                 "percent. For the two Bae columns, the analysis overshoots the peak by about 8 and 12 percent. Still "
                 "reasonable for a cyclic test.")
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in res], lag_ratio=0.5))
        self.sync()
        self.clear_all()

        hd = self.headline("Deformation capacity: the analysis plays safe")
        self.play(FadeIn(hd))
        self.say("What about how far a column can deflect before it's done? The thesis defines that as crushing of the "
                 "core or buckling of the bars, whichever comes first. Only the Bae columns were pushed that far in the "
                 "lab. The other three clearly had more to give, but the tests stopped.")
        ax, labs = plot_axes([0, 1, 0.25], [0, 1.3, 0.25], 6.6, 3.6, "drift (normalised)", "force (normalised)", 18)
        VGroup(ax, labs).move_to([-2.4, -0.8, 0])
        d = np.linspace(0, 1, 200)
        test = np.where(d < 0.62, np.minimum(1.0, 3.2 * d - 1.6 * d ** 2 * 1.0), 1.0 - 0.9 * (d - 0.62))
        test = np.minimum(test, 1.0)
        ana = np.where(d < 0.55, np.minimum(1.05, 3.2 * d - 1.6 * d ** 2), np.maximum(0.2, 1.05 - 6 * (d - 0.55)))
        ana = np.minimum(ana, 1.05)
        c1 = curve(ax, d, test, BLUE_C, 4)
        c2 = curve(ax, d, ana, RED_C, 4)
        lg = legend([("test: gradual drop after buckling", BLUE_C), ("analysis: sudden drop", RED_C)], 19).move_to([3.8, 0.8, 0])
        sk = Text("schematic shapes, not the thesis's curves", font_size=17, color=MUTED).move_to([3.8, -0.1, 0])
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(c1), Create(c2), FadeIn(lg), FadeIn(sk), run_time=2.5)
        self.say("The real Bae columns reached 5.26 and 22.15 percent more deformation than the analysis predicted. Why? "
                 "In the lab, the strength faded gradually after the bars buckled. In the analysis, it drops suddenly. "
                 "So the analysis calls it a day a bit early. That's the safe side to be wrong on.")
        self.sync()
        self.say("And the first appearance of each damage state, cracking, yielding, spalling, buckling or crushing, "
                 "lined up with what the experimenters saw. So the material ensemble passes. We can trust it to raise "
                 "the alarms.")
        self.sync()
        self.clear_all()
        self.check("Spread the hoops further apart. What happens to the effectiveness factor Ke, and to the confined core?",
                   ["Ke drops: the arches between hoops get deeper, so less of the core is squeezed.",
                    "Less confinement means less strength gain and, above all, less strain capacity."],
                   q_say="Quick check. Keep the same hoops, but space them further apart. What happens to K e, and to "
                         "the confined core?",
                   a_say="K e drops. The arches between the hoops get deeper, so a smaller part of the core is actually "
                         "squeezed. Less squeeze means less extra strength, and above all, less ductility.")
        self.recap(["Concrete in tension: Reinhardt, cracking at ft/Ec, tail to 4 εctp",
                    "Cover: Carreira-Chu; core: Mander (squeeze buys ductility)",
                    "fcp = 0.67 fck (0.80 × 0.85)",
                    "Six alarm strains: Eqs 3.11 to 3.15, fracture at 0.05",
                    "Recomputed Table 3.1 strains match; analysis is close, and safe-side on capacity"],
                   "Recap time! Concrete in tension follows Reinhardt. The cover follows Carreira Chu, the core follows "
                   "Mander, where the squeeze buys ductility. The strength used is 0.67 times the cube strength. Six "
                   "alarm strains come from equations three point eleven to three point fifteen, with fracture at five "
                   "percent. And the whole ensemble reproduces five real column tests. Next, we build the pier model, "
                   "and then, finally, the damage envelope!")
