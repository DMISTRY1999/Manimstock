"""Chapter 1 (Introduction), part A: opening, the 18 loadings, static vs dynamic,
deterministic vs random (thesis Sections 1.0, Tables 1.1 and 1.2, Figure 1.1)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403


# =============================================================================
class C1S00_Opening(LectureScene):
    def construct(self):
        title = Text("Uniform Risk-Based Earthquake-Resistant Design", font_size=40,
                     color=INK, weight=BOLD)
        title2 = Text("of Single-Column RC Bridge Piers", font_size=40, color=INK, weight=BOLD)
        title3 = Text("involving Tri-directional Nonlinear Analysis", font_size=30, color=ACCENT)
        who = Text("PhD thesis, Trishit Chandra, IIT Madras (2025)", font_size=24, color=MUTED)
        head = VGroup(title, title2, title3, who).arrange(DOWN, buff=0.25)
        head.scale_to_fit_width(min(head.width, 12.8))
        self.say("Welcome. This is a lecture series on one PhD thesis, from start to finish. "
                 "The thesis is called Uniform Risk-Based Earthquake-Resistant Design of "
                 "Single-Column R C Bridge Piers, involving Tri-directional Nonlinear Analysis. "
                 "It was written by Trishit Chandra at I I T Madras, in 2025.")
        self.play(Write(title), run_time=2)
        self.play(Write(title2), run_time=1.5)
        self.play(FadeIn(title3, shift=UP * 0.2), run_time=1)
        self.play(FadeIn(who), run_time=0.8)
        self.sync()

        self.say("Every word in that title will matter, and by the end of the series you will "
                 "be able to explain each of them. Uniform risk. Earthquake-resistant design. "
                 "Single-column piers. Tri-directional. Nonlinear. Let me underline them one by one, "
                 "because each is a promise of something we will learn.")
        marks = [
            (title, "Uniform Risk-Based Earthquake-Resistant Design", PURPLE_C),
            (title2, "Single-Column RC Bridge Piers", BLUE_C),
            (title3, "Tri-directional Nonlinear", GREEN_C),
        ]
        unders = VGroup()
        for mob, _, col in marks:
            u = Underline(mob, color=col, buff=0.05)
            unders.add(u)
        for u in unders:
            self.play(Create(u), run_time=0.9)
        self.sync()
        self.play(FadeOut(unders), head.animate.scale(0.55).to_edge(UP, buff=0.3))

        # Road map of chapter 1
        self.say("This first video covers Chapter One, the Introduction. It is short in the thesis, "
                 "about ten pages, but it carries the whole motivation of the work. So we will go "
                 "slowly, and wherever the thesis assumes something you may not have met yet, like "
                 "inertia forces, random processes, backbone curves or probability of exceedance, "
                 "we will stop and build it from the ground up.")
        items = [
            "1.0  Why is earthquake loading special?",
            "        the 18 loadings, static vs dynamic, random vs deterministic",
            "        uncertainty, stationary vs non-stationary",
            "1.1  Earthquake-resistant design",
            "        damage-permitted-no-collapse, bridges vs buildings",
            "        can no-collapse design ever be collapse-proof?",
            "1.2  Risk-based design: risk-targeted vs uniform",
            "1.3  Intent of the study    1.4  Organisation of the thesis",
        ]
        road = VGroup(*[Text(t.strip(), font_size=24, color=(INK if not t.startswith("  ") else MUTED))
                        for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        for t, r in zip(items, road):
            if t.startswith("  "):
                r.shift(RIGHT * 0.7)
        road.next_to(head, DOWN, buff=0.5)
        for r in road:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.sync()
        self.clear_all()

        self.objectives(
            ["Explain why earthquake loading differs from the other 17 loadings",
             "Write the equation of motion for ground shaking and read each term",
             "Tell aleatory from epistemic uncertainty, stationary from non-stationary",
             "Describe the damage-permitted, no-collapse design philosophy and its price",
             "Give seven reasons why single-column bridges are more vulnerable than buildings",
             "Define risk-targeted and uniform risk-based design, and state the thesis's aim"],
            "Here are today's learning objectives. By the end of this lecture you should be able "
            "to do six things. Explain why earthquake loading is different from every other loading. "
            "Write the equation of motion for a structure on shaking ground, and say what each term "
            "means. Tell the two kinds of uncertainty apart, and stationary from non-stationary "
            "processes. Describe the design philosophy of damage permitted, no collapse, and what it "
            "costs. List the reasons bridges are more vulnerable than buildings. And define "
            "risk-targeted and uniform risk-based design. Keep these six in mind; we will tick them "
            "off as we go.")

        # The quote
        q = para("“...it is evident that earthquake engineering is to the rest of the "
                 "engineering disciplines what psychiatry is to other branches of medicine: it is "
                 "a study of pathological cases to gain insight into the mental structure of normal "
                 "human beings. This aspect of earthquake engineering makes it challenging and "
                 "fascinating, and gives it an educational value beyond its immediate objectives.”",
                 size=26, width=11.5)
        src = Text("Nathan M. Newmark and Emilio Rosenblueth", font_size=24, color=ACCENT)
        VGroup(q, src).arrange(DOWN, buff=0.4, aligned_edge=RIGHT).move_to(ORIGIN)
        self.say("The chapter opens with a famous quotation from Newmark and Rosenblueth, two "
                 "founders of earthquake engineering. Earthquake engineering is to the rest of "
                 "engineering what psychiatry is to the rest of medicine: a study of pathological "
                 "cases, to gain insight into the structure of normal beings.")
        self.play(Write(q), run_time=6)
        self.play(FadeIn(src))
        self.sync()

        self.play(q.animate.scale(0.6).to_edge(UP, buff=0.4), FadeOut(src))
        # analogy picture: a structure in normal life vs under an earthquake
        normal = self._building(GREEN_C).shift(LEFT * 3.5 + DOWN * 1)
        shaken = self._building(RED_C).shift(RIGHT * 3.5 + DOWN * 1)
        l1 = Text("everyday loads", font_size=24, color=GREEN_C).next_to(normal, DOWN)
        l2 = Text("earthquake: the 'pathological case'", font_size=24, color=RED_C).next_to(shaken, DOWN)
        self.play(FadeIn(normal), FadeIn(l1))
        self.say("What does that mean for us? Under everyday loads a structure is calm. It stays "
                 "elastic, nothing cracks, and its hidden weaknesses stay hidden. An earthquake is "
                 "the extreme case. It pushes the structure to its limits, and suddenly you see "
                 "where it is strong and where it is weak.")
        self.play(FadeIn(shaken), FadeIn(l2))
        for _ in range(4):
            self.play(shaken.animate.apply_function(lambda p: p + RIGHT * 0.25 * (p[1] + 2.2) / 3),
                      run_time=0.35)
            self.play(shaken.animate.apply_function(lambda p: p + LEFT * 0.5 * (p[1] + 2.2) / 3),
                      run_time=0.5)
            self.play(shaken.animate.apply_function(lambda p: p + RIGHT * 0.25 * (p[1] + 2.2) / 3),
                      run_time=0.35)
        self.sync()

        self.why("So why should a student of structures care about this?",
                 ["Because an earthquake is a stress test of the whole structure.",
                  "What it reveals, about load paths, ductility and weak links,",
                  "improves design for every other kind of loading too."],
                 a_say="Because an earthquake is a stress test of the whole structure. The thesis says "
                       "it plainly: the core intent of earthquake engineering is to understand how a "
                       "structure behaves and to identify its strengths and weaknesses. Those lessons, "
                       "about load paths, about ductility, about which element fails first, improve "
                       "design whatever the loading is.",
                 pos=DOWN * 0.6)
        self.wait(0.5)
        self.clear_all()

    def _building(self, color):
        floors = VGroup()
        for i in range(3):
            floors.add(Rectangle(width=2.2, height=0.9, stroke_color=color, stroke_width=3)
                       .shift(UP * (i * 0.9)))
        floors.add(Line(LEFT * 1.6, RIGHT * 1.6, color=MUTED).shift(DOWN * 0.45))
        return floors


# =============================================================================
class C1S01_EighteenLoads(LectureScene):
    def construct(self):
        self.section_title("1.0", "Why is earthquake loading special?",
                           "Part 1: the 18 loadings and their type of action")
        self.say("Section one point zero asks a simple question. Why is earthquake loading special? "
                 "To answer it, the thesis first lists every loading that can act on a structure. "
                 "It counts eighteen of them.")
        self.sync()
        self.clear_all()

        names = ["Dead", "Imposed", "Snow", "Earth pressure", "Construction", "Prestress",
                 "Wind", "Liquid pressure", "Machine vibration", "Blast", "Impact",
                 "Creep", "Shrinkage", "Elastic shortening", "Temperature (solar)",
                 "Temperature (fire)", "Earthquake", "Foundation settlement"]
        tiles = VGroup(*[box_label(n, color=MUTED, size=20, w=2.9, h=0.6, fill=0.08) for n in names])
        tiles.arrange_in_grid(rows=6, cols=3, buff=(0.25, 0.2)).move_to(DOWN * 0.2)
        hd = self.headline("Eighteen possible loadings")
        self.play(FadeIn(hd))
        self.say("Here they are. Dead load, imposed load, snow, earth pressure, construction load, "
                 "prestress, wind, liquid pressure, machine vibration, blast and impact. Then creep, "
                 "shrinkage, elastic shortening, solar temperature, fire, earthquake, and foundation "
                 "settlement.")
        self.play(LaggedStart(*[FadeIn(t, scale=0.8) for t in tiles], lag_ratio=0.25),
                  run_time=self.left() * 0.9)
        self.sync()

        self.say("The first way to sort them is by their type of action. Some loadings act as "
                 "forces. Others act as imposed displacements, or deformations. The thesis calls "
                 "these two families force loads and displacement effects. This is Table one point one.")
        self.sync()

        # Teach the difference with two cantilevers
        self.play(FadeOut(tiles), FadeOut(hd))
        hd2 = self.headline("Force load vs displacement effect")
        self.play(FadeIn(hd2))
        g1 = ground(3, 0).shift(LEFT * 3.5 + DOWN * 2)
        p1 = pier(2.6).next_to(g1[0], UP, buff=0)
        g2 = ground(3, 0).shift(RIGHT * 3.5 + DOWN * 2)
        p2 = pier(2.6).next_to(g2[0], UP, buff=0)
        self.play(FadeIn(g1), FadeIn(p1), FadeIn(g2), FadeIn(p2))

        arrowP = Arrow(p1.get_top() + LEFT * 1.6, p1.get_top() + LEFT * 0.05, color=RED_C, buff=0)
        labP = MathTex("P", color=RED_C).next_to(arrowP, UP)
        self.say("Take a simple cantilever, a column fixed at the base. On the left, I push its top "
                 "with a known force P. That is a force load. I decide the force. How far the top "
                 "moves is then the structure's business. It depends on the stiffness.")
        self.play(GrowArrow(arrowP), FadeIn(labP))
        bent1 = self._bent(p1, 0.45)
        self.play(Transform(p1, bent1), arrowP.animate.shift(RIGHT * 0.45), labP.animate.shift(RIGHT * 0.45),
                  run_time=1.5)
        e1 = MathTex(r"\Delta = \frac{P}{k}", color=INK).next_to(g1, DOWN, buff=0.3)
        self.play(Write(e1))
        self.sync()

        self.say("On the right, I do something different. I take hold of the ground and move the "
                 "base sideways by a known amount, delta. That is a displacement effect. I decide the "
                 "movement. The force that develops is now the structure's business: it is the "
                 "stiffness times the deformation it is forced into.")
        shift = 0.5
        top_hold = Dot(p2.get_top(), color=ACCENT)
        self.play(FadeIn(top_hold))
        bent2 = self._bent(p2, -shift).shift(RIGHT * shift)
        self.play(g2.animate.shift(RIGHT * shift), Transform(p2, bent2), run_time=1.5)
        br = BraceBetweenPoints(g2[0].get_left() + LEFT * shift + DOWN * 0.3,
                                g2[0].get_left() + DOWN * 0.3, direction=DOWN)
        e2 = MathTex(r"F = k\,\Delta", color=INK).next_to(g2, DOWN, buff=0.3)
        self.play(Write(e2))
        self.sync()

        self.why("Does a displacement effect always create a force?",
                 ["No. Only if the structure is restrained against that movement.",
                  "A free bar that warms up just gets longer: zero stress.",
                  "Hold both ends, and the same warming creates a large force."],
                 a_say="No, and this is a lovely subtlety. A displacement effect creates force only "
                       "when the structure is not free to follow the movement. A free steel bar that "
                       "warms up simply gets longer, and carries no stress at all. Clamp both ends, "
                       "and the very same warming produces a large compressive force. So with "
                       "displacement effects, the force depends on the structure, not just on the load.",
                 pos=UP * 0.6)
        self.clear_all()

        # Table 1.1
        hd3 = self.headline("Table 1.1  Classification by type of action")
        self.play(FadeIn(hd3))
        force = ["Dead load", "Imposed load", "Snow load", "Earth pressure load", "Construction load",
                 "Prestress load", "Wind load", "Liquid pressure load", "Machine vibration load",
                 "Blast load", "Impact load"]
        disp = ["Creep", "Shrinkage", "Elastic shortening", "Temperature - Solar",
                "Temperature - Fire", "Earthquake", "Foundation settlement"]
        colF = VGroup(Text("Force Loads", font_size=28, color=RED_C, weight=BOLD),
                      *[Text(f"{i+1}. {n}", font_size=22) for i, n in enumerate(force)]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        colD = VGroup(Text("Displacement Effects", font_size=28, color=BLUE_C, weight=BOLD),
                      *[Text(f"{i+1}. {n}", font_size=22) for i, n in enumerate(disp)]
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(colF, colD).arrange(RIGHT, buff=2.0, aligned_edge=UP).next_to(hd3, DOWN, buff=0.4)
        sep = Line(colF.get_corner(UR) + RIGHT * 1.0, colF.get_corner(DR) + RIGHT * 1.0, color=MUTED)
        self.say("Now the table. Eleven force loads on the left: dead, imposed, snow, earth pressure, "
                 "construction, prestress, wind, liquid pressure, machine vibration, blast and impact. "
                 "Seven displacement effects on the right: creep, shrinkage, elastic shortening, "
                 "solar temperature, fire temperature, earthquake, and foundation settlement.")
        self.play(FadeIn(colF[0]), FadeIn(colD[0]), Create(sep))
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in colF[1:]], lag_ratio=0.3),
                  run_time=self.left() * 0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in colD[1:]], lag_ratio=0.3),
                  run_time=max(1, self.left() * 0.8))
        self.sync()
        eqk = colD[6]
        self.play(Indicate(eqk, color=ACCENT, scale_factor=1.3), run_time=1.5)
        self.say("Look where earthquake sits. Not with wind, which pushes on a structure, but with "
                 "settlement and shrinkage. Earthquake is a displacement effect.")
        self.play(Circumscribe(eqk, color=ACCENT), run_time=2)
        self.sync()
        self.clear_all()

        # Why is earthquake a displacement loading?
        self.why("Why is an earthquake a displacement effect and not a force?",
                 ["The earthquake does not push the structure. It moves the ground.",
                  "The base is dragged along; the mass on top lags behind.",
                  "The forces come from the structure's own mass and stiffness."],
                 a_say="Because the earthquake never pushes on the structure directly. What the fault "
                       "rupture sends out is ground motion. The ground under the foundation moves "
                       "back and forth, and drags the base of the structure with it. The mass on top "
                       "wants to stay where it is, so it lags behind, and the column bends. Every force "
                       "in the structure comes from its own mass and its own stiffness reacting to "
                       "that imposed movement.",
                 pos=UP * 1.6, width=12)
        g = ground(5, 0).shift(DOWN * 3.2)
        p = pier(1.5, 0.35).next_to(g[0], UP, buff=0)
        m = Square(0.6, fill_color=ACCENT, fill_opacity=0.9, stroke_color=INK).next_to(p, UP, buff=0)
        rig = VGroup(g, p, m)
        self.play(FadeIn(rig))
        self.say("Watch. The ground moves to the right, the base follows, and the mass is left "
                 "behind for an instant. The column bends, and that bending is where the force comes "
                 "from. Then the mass catches up and overshoots, and the story repeats.")
        base0 = p.get_bottom().copy()
        tracker = ValueTracker(0)

        def upd(mob):
            t = tracker.get_value()
            ug = 0.6 * np.sin(2.2 * t) * np.exp(-0.05 * t)
            ur = 0.35 * np.sin(2.2 * t - 1.0) * np.exp(-0.05 * t)
            new = self._bent_pts(base0 + RIGHT * ug, 1.5, 0.35, ur)
            mob[1].become(new)
            mob[0].move_to(DOWN * 3.2 + RIGHT * ug + DOWN * 0.06)
            mob[2].move_to(new.get_top() + UP * 0.3)
        rig.add_updater(upd)
        self.play(tracker.animate.set_value(12), run_time=max(6, self.left()), rate_func=linear)
        rig.clear_updaters()
        self.sync()
        self.clear_all()

    # bent cantilever helpers ---------------------------------------------
    def _bent(self, col, tip):
        return self._bent_pts(col.get_bottom(), col.height, col.width, tip)

    def _bent_pts(self, base, h, w, tip):
        n = 20
        left, right = [], []
        for i in range(n + 1):
            s = i / n
            dx = tip * (3 * s**2 - s**3) / 2
            y = s * h
            left.append(base + np.array([dx - w / 2, y, 0]))
            right.append(base + np.array([dx + w / 2, y, 0]))
        pts = left + right[::-1]
        return Polygon(*pts, stroke_color=INK, fill_color=CONCRETE, fill_opacity=0.85, stroke_width=2)


# =============================================================================
def sdof_response(p_func, Tn=1.0, xi=0.0, t_end=6.0, dt=0.002):
    """Central-difference/RK4 integration of u'' + 2 xi wn u' + wn^2 u = wn^2 p(t)/k-normalised.
    p_func returns the *static* displacement p(t)/k."""
    wn = 2 * np.pi / Tn
    t = np.arange(0, t_end + dt, dt)
    u = np.zeros_like(t)
    v = 0.0
    x = 0.0

    def acc(tt, xx, vv):
        return wn**2 * (p_func(tt) - xx) - 2 * xi * wn * vv
    for i in range(1, len(t)):
        tt = t[i - 1]
        k1x, k1v = v, acc(tt, x, v)
        k2x, k2v = v + dt / 2 * k1v, acc(tt + dt / 2, x + dt / 2 * k1x, v + dt / 2 * k1v)
        k3x, k3v = v + dt / 2 * k2v, acc(tt + dt / 2, x + dt / 2 * k2x, v + dt / 2 * k2v)
        k4x, k4v = v + dt * k3v, acc(tt + dt, x + dt * k3x, v + dt * k3v)
        x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        u[i] = x
    return t, u


class C1S02_StaticDynamic(LectureScene):
    def construct(self):
        self.section_title("1.0", "Static or dynamic?",
                           "Part 2: inertia, natural period and Table 1.2")
        self.say("The second way to sort loadings is static versus dynamic. The thesis gives the rule: "
                 "it depends on the magnitude of the inertial effects caused by the rate at which the "
                 "load is applied. If inertial effects are small, the load is static. If they are "
                 "significant, the load is dynamic. To really understand that sentence, we need "
                 "Newton's second law and one equation of motion.")
        self.sync()
        self.clear_all()

        # --- Newton & SDOF
        hd = self.headline("A pier as a single-degree-of-freedom system")
        self.play(FadeIn(hd))
        g = ground(3).shift(LEFT * 4 + DOWN * 2.3)
        col = pier(2.5, 0.35).next_to(g[0], UP, buff=0)
        deck = Rectangle(width=1.6, height=0.4, fill_color=ACCENT, fill_opacity=0.9,
                         stroke_color=INK).next_to(col, UP, buff=0)
        mlab = MathTex("m", color=BG).move_to(deck)
        klab = MathTex("k", color=BLUE_C).next_to(col, RIGHT, buff=0.2)
        self.say("Picture a bridge pier carrying a deck. Almost all the mass is in the deck, up at "
                 "the top. The column is the spring that holds it. So we lump everything into one "
                 "mass, m, on top of one spring of stiffness k. One mass, moving sideways: a single "
                 "degree of freedom. We call it an S D O F system.")
        self.play(FadeIn(g), FadeIn(col), FadeIn(deck), FadeIn(mlab), FadeIn(klab))
        # equivalent spring-mass
        wall = Line(UP * 0.6, DOWN * 0.6, color=MUTED).shift(RIGHT * 0.3 + DOWN * 0.8)
        spring = self._spring(wall.get_center(), wall.get_center() + RIGHT * 2.0)
        blk = Square(0.9, fill_color=ACCENT, fill_opacity=0.9, stroke_color=INK).move_to(
            wall.get_center() + RIGHT * 2.45)
        bm = MathTex("m", color=BG).move_to(blk)
        floor = Line(wall.get_bottom(), wall.get_bottom() + RIGHT * 5, color=MUTED)
        dash = DashedLine(wall.get_center() + UP * 0.2 + RIGHT * 0.0, wall.get_center() + UP * 0.2 + RIGHT * 2.0,
                          color=PURPLE_C).shift(DOWN * 0.55)
        damper = Text("c", font_size=26, color=PURPLE_C).next_to(dash, DOWN, buff=0.08)
        self.play(Create(wall), Create(floor), Create(spring), FadeIn(blk), FadeIn(bm),
                  Create(dash), FadeIn(damper))
        self.sync()

        eom = MathTex(r"m\,\ddot u", "+", r"c\,\dot u", "+", r"k\,u", "=", r"p(t)", font_size=48)
        eom.shift(UP * 1.6 + RIGHT * 2.3)
        self.say("Newton's second law for that mass gives the equation of motion: m times the "
                 "acceleration, plus c times the velocity, plus k times the displacement, equals the "
                 "applied load p of t.")
        self.play(Write(eom), run_time=2.5)
        self.sync()
        expl = [
            (0, "inertia force", ACCENT),
            (2, "damping force", PURPLE_C),
            (4, "restoring (elastic) force", BLUE_C),
            (6, "applied load", RED_C),
        ]
        tags = VGroup()
        for idx, txt, col_ in expl:
            b = Brace(eom[idx], DOWN, color=col_)
            t = Text(txt, font_size=20, color=col_).next_to(b, DOWN, buff=0.08)
            tags.add(VGroup(b, t))
        # stagger vertically to avoid overlap
        tags[1].shift(DOWN * 0.55)
        tags[3].shift(DOWN * 0.55)
        self.say("Each term is a force. m u double dot is the inertia force: the resistance of the "
                 "mass to being accelerated. c u dot is the damping force, energy lost to friction "
                 "and cracking. k u is the elastic restoring force from the bent column. And p of t "
                 "is the load. The equation says the load is shared between these three.")
        for tg in tags:
            self.play(FadeIn(tg), run_time=0.9)
            self.wait(0.8)
        self.sync()

        self.why("So when is a load 'static'?",
                 ["When it changes so slowly that the acceleration, and so mü, is tiny.",
                  "Then k u ≈ p(t): the spring alone carries the load.",
                  "When the load changes fast, mü becomes large: the load is dynamic."],
                 a_say="When the load changes so slowly that the mass hardly accelerates. Then the "
                       "inertia term m u double dot is tiny, the damping term is tiny too, and the "
                       "equation collapses to k u equals p. The spring alone carries the load, exactly "
                       "as in your static analysis courses. But when the load changes quickly, the "
                       "acceleration is large, the inertia force is large, and we cannot ignore it. "
                       "That is a dynamic load.",
                 pos=DOWN * 1.2, width=12.5)
        self.clear_all()

        # --- natural period
        hd = self.headline("Slow or fast compared to what? The natural period")
        self.play(FadeIn(hd))
        tn = MathTex(r"\omega_n=\sqrt{\frac{k}{m}}", r"\qquad T_n=\frac{2\pi}{\omega_n}=2\pi\sqrt{\frac{m}{k}}",
                     font_size=46).shift(UP * 1.5)
        self.say("But slow compared to what? Every structure has its own clock. Pull the mass aside "
                 "and let go, and it swings back and forth at its natural circular frequency, omega n, "
                 "equal to the square root of k over m. The time for one full swing is the natural "
                 "period, T n, equal to two pi times the square root of m over k.")
        self.play(Write(tn), run_time=2.5)
        ax = Axes(x_range=[0, 4, 1], y_range=[-1.2, 1.2, 1], x_length=8, y_length=2.6,
                  axis_config={"color": MUTED}).shift(DOWN * 1.5)
        xl = MathTex("t", font_size=30).next_to(ax.x_axis, RIGHT)
        yl = MathTex("u", font_size=30).next_to(ax.y_axis, UP)
        free = ax.plot(lambda t: np.cos(2 * np.pi * t) * np.exp(-0.15 * t), x_range=[0, 4, 0.01], color=ACCENT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(free), run_time=4, rate_func=linear)
        br = BraceBetweenPoints(ax.c2p(0, 1.15), ax.c2p(1, 1.15), direction=UP)
        brl = MathTex("T_n", font_size=34).next_to(br, UP, buff=0.05)
        self.play(FadeIn(br), FadeIn(brl))
        self.sync()
        self.say("A heavy deck on a slender column has a long period. A light, stocky structure has "
                 "a short period. A load is 'slow' if it builds up over a time much longer than T n, "
                 "and 'fast' if it builds up in a time comparable to, or shorter than, T n.")
        self.sync()
        self.clear_all()

        # --- ramp loading demo: tr/Tn
        hd = self.headline("Same final load, different speeds")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 2.1, 0.5], x_length=7.2, y_length=4,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 20}).shift(LEFT * 2.3 + DOWN * 0.5)
        xl = MathTex(r"t/T_n", font_size=30).next_to(ax.x_axis, RIGHT)
        yl = MathTex(r"u\,/\,(p_0/k)", font_size=30).next_to(ax.y_axis, UP)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.say("Here is the classic experiment. Apply a load that rises in a straight line from zero "
                 "to a final value p zero, over a rise time t r, and then stays constant. The static "
                 "answer would be p zero over k. I plot the displacement divided by that static value.")
        legend = VGroup()
        drawn = []
        for tr, colr in [(4.0, GREEN_C), (1.0, BLUE_C), (0.5, ACCENT), (0.05, RED_C)]:
            def pf(t, tr=tr):
                return min(t / tr, 1.0)
            t, u = sdof_response(pf, Tn=1.0, xi=0.0, t_end=6)
            idx = np.arange(0, len(t), 10)
            curve = ax.plot_line_graph(t[idx], u[idx], line_color=colr, add_vertex_dots=False, stroke_width=3)
            load = ax.plot(lambda x, tr=tr: min(x / tr, 1.0), x_range=[0, 6, 0.01], color=colr,
                           stroke_opacity=0.35, stroke_width=2)
            lab = MathTex(rf"t_r/T_n={tr:g}", font_size=36, color=colr)
            legend.add(lab)
            legend.arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.6 + UP * 1.3)
            if drawn:
                self.play(*[d.animate.set_stroke(opacity=0.25) for d in drawn], run_time=0.4)
            self.play(Create(load), run_time=0.6)
            self.play(Create(curve), FadeIn(lab), run_time=2.2)
            drawn.append(curve)
        self.sync()
        self.play(*[d.animate.set_stroke(opacity=1) for d in drawn], run_time=0.5)
        self.say("Green: the load takes four natural periods to build up. The structure follows it "
                 "almost perfectly and settles at one. That is static behaviour. Blue: rise time equal "
                 "to one period. Interesting, still exactly one. Amber: half a period, and the response "
                 "overshoots to about one point six. Red: the load appears almost instantly, and the "
                 "displacement shoots to two, twice the static value, and keeps oscillating. Same "
                 "final load, very different peaks. The only thing that changed was the speed.")
        self.sync()
        daf = MathTex(r"\frac{u_{\max}}{p_0/k}=1+\frac{|\sin(\pi t_r/T_n)|}{\pi t_r/T_n}",
                      font_size=36)
        daf.scale_to_fit_width(min(daf.width, 4.8)).move_to(RIGHT * 4.6 + DOWN * 1.6)
        self.say("For this ramp load, the peak can be written exactly. The dynamic amplification "
                 "factor is one plus the absolute value of sine of pi t r over T n, divided by pi t r "
                 "over T n. As t r over T n grows large, the second term dies away and we recover the "
                 "static answer of one. As it shrinks to zero, the term tends to one, and the factor "
                 "tends to two.")
        self.play(Write(daf), run_time=2.5)
        self.sync()
        self.clear_all()

        # --- harmonic: resonance
        hd = self.headline("Harmonic loading and resonance")
        self.play(FadeIn(hd))
        rd = MathTex(r"R_d=\frac{u_0}{(u_{st})_0}=\frac{1}{\sqrt{\left[1-(\omega/\omega_n)^2\right]^2+"
                     r"\left[2\xi\,(\omega/\omega_n)\right]^2}}", font_size=40).shift(UP * 2)
        ax = Axes(x_range=[0, 3, 0.5], y_range=[0, 6, 1], x_length=8, y_length=3.6,
                  axis_config={"color": MUTED, "include_numbers": True, "font_size": 20}).shift(DOWN * 1.2)
        xl = MathTex(r"\omega/\omega_n", font_size=30).next_to(ax.x_axis, RIGHT)
        yl = MathTex(r"R_d", font_size=30).next_to(ax.y_axis, UP)
        self.say("A second classic case is a load that oscillates like a sine wave, with frequency "
                 "omega. The steady-state amplitude, divided by the static displacement, is the "
                 "deformation response factor R d. Here xi is the damping ratio: the damping as a "
                 "fraction of the critical damping that would stop all oscillation.")
        self.play(Write(rd), run_time=3)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        cols = [(0.05, RED_C), (0.1, ACCENT), (0.2, BLUE_C), (0.7, GREEN_C)]
        labs = VGroup()
        for xi, c in cols:
            f = ax.plot(lambda r, xi=xi: min(5.9, 1 / np.sqrt((1 - r**2) ** 2 + (2 * xi * r) ** 2)),
                        x_range=[0, 3, 0.005], color=c)
            lab = MathTex(rf"\xi={xi}", font_size=26, color=c)
            labs.add(lab)
            self.play(Create(f), run_time=1.3)
        labs.arrange(DOWN, aligned_edge=LEFT).next_to(ax, RIGHT, buff=0.3)
        self.play(FadeIn(labs))
        self.sync()
        self.say("Three regions. On the far left, the load is slow, omega much less than omega n, "
                 "and R d is one: static. On the far right, the load is so fast that the mass cannot "
                 "follow it at all, and the response becomes small. And in the middle, when the loading "
                 "frequency matches the natural frequency, we get resonance. With five percent "
                 "damping the response is ten times the static value, which is off the top of this "
                 "plot. This is exactly why earthquakes with energy near a structure's natural "
                 "period are so dangerous, and why damping matters so much. Keep this picture in mind: "
                 "it is the seed of the response spectrum, which we will meet in Chapter Two.")
        self.sync()
        self.clear_all()

        # --- earthquake: effective force
        hd = self.headline("The earthquake version of the equation")
        self.play(FadeIn(hd))
        l1 = MathTex(r"u^t(t)=u_g(t)+u(t)", font_size=44)
        l2 = MathTex(r"m\,\ddot u^t+c\,\dot u+k\,u=0", font_size=44)
        l3 = MathTex(r"m\,\ddot u+c\,\dot u+k\,u=", r"-m\,\ddot u_g(t)", font_size=48)
        VGroup(l1, l2, l3).arrange(DOWN, buff=0.55).shift(DOWN * 0.2)
        self.say("Now let us write this equation for an earthquake. No one pushes on the mass. "
                 "Instead, the ground moves by u g of t. The total displacement of the mass is the "
                 "ground movement plus the deformation of the column, u.")
        self.play(Write(l1))
        self.sync()
        self.say("The spring and damper only feel the relative movement, u. But Newton's law cares "
                 "about the true, total acceleration of the mass. So the inertia force uses u t double "
                 "dot, and there is no external force on the right-hand side at all.")
        self.play(Write(l2))
        self.sync()
        self.say("Substitute u t double dot equals u g double dot plus u double dot, and move the "
                 "ground term to the right. We get m u double dot plus c u dot plus k u equals minus "
                 "m times the ground acceleration.")
        self.play(Write(l3))
        self.play(Circumscribe(l3[1], color=ACCENT))
        self.sync()
        self.why("Then isn't the earthquake a force after all?",
                 ["−müᵍ is only an 'effective' force: an accounting trick.",
                  "It is proportional to the structure's own mass.",
                  "And the real forces depend on k and c: on the structure itself."],
                 a_say="It looks like one, but notice what kind of force it is. Minus m u g double dot "
                       "is an effective force. Nobody applies it. It is the bookkeeping that appears "
                       "when we describe the motion relative to the moving ground. And it is "
                       "proportional to the structure's own mass. A heavier deck gets a bigger effective "
                       "force from the very same earthquake. The actual internal force, k u, depends "
                       "on how the structure's own stiffness and damping respond. That is precisely "
                       "what it means for the earthquake to be a displacement effect.",
                 pos=DOWN * 0.3, width=12.5)
        self.clear_all()

        # --- Table 1.2
        hd = self.headline("Table 1.2  Classification by induced inertial effects")
        self.play(FadeIn(hd))
        static = ["Dead load", "Imposed load", "Snow load", "Earth pressure load", "Construction load",
                  "Prestress load", "Liquid pressure load", "Creep", "Shrinkage", "Elastic shortening",
                  "Temperature - Solar", "Foundation settlement", "Temperature - Fire"]
        det = ["Imposed load", "Earth pressure load", "Construction load", "Liquid pressure load",
               "Machine vibration load", "Blast load", "Impact load"]
        rnd = ["Wind load", "Earthquake"]

        def col(title, items, c):
            return VGroup(Text(title, font_size=24, color=c, weight=BOLD),
                          *[Text(n, font_size=23) for n in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        cS = col("Static", static, GREEN_C)
        cD = col("Deterministic", det, BLUE_C)
        cR = col("Random", rnd, RED_C)
        dyn = Text("Dynamic", font_size=26, color=ACCENT, weight=BOLD)
        grid = VGroup(cS, cD, cR).arrange(RIGHT, buff=1.4, aligned_edge=UP).next_to(hd, DOWN, buff=0.9)
        dyn.next_to(VGroup(cD[0], cR[0]), UP, buff=0.2)
        dl = Line(cD[0].get_left() + UP * 0.35, cR[0].get_right() + UP * 0.35, color=ACCENT)
        self.say("With that in hand, Table one point two sorts all eighteen loadings. Static "
                 "loadings on the left: dead load, imposed load in buildings, snow, earth pressure, "
                 "construction, prestress, liquid pressure, and all the slow displacement effects, "
                 "creep, shrinkage, elastic shortening, solar temperature, settlement and fire. "
                 "Then the dynamic loadings, split into two groups we will study next: deterministic "
                 "ones, and random ones.")
        self.play(FadeIn(cS[0]), FadeIn(dyn), Create(dl), FadeIn(cD[0]), FadeIn(cR[0]))
        self.play(LaggedStart(*[FadeIn(t) for t in cS[1:]], lag_ratio=0.25), run_time=self.left() * 0.5)
        self.play(LaggedStart(*[FadeIn(t) for t in cD[1:]], lag_ratio=0.3), run_time=max(1, self.left() * 0.6))
        self.play(LaggedStart(*[FadeIn(t) for t in cR[1:]], lag_ratio=0.3), run_time=max(1, self.left() * 0.8))
        self.sync()
        self.play(Indicate(cS[2], color=ACCENT), Indicate(cD[1], color=ACCENT), run_time=1.5)
        self.say("Notice that imposed load appears twice. Is that a mistake? No. The same name can be "
                 "static in one context and dynamic in another. In a building, imposed load means "
                 "people, furniture and equipment, which hardly ever cause real dynamic action. On a "
                 "bridge, imposed load means moving vehicles, which do. Context decides. The same is "
                 "true of earth pressure, construction and liquid pressure loads, which also appear "
                 "in both columns.")
        self.sync()
        self.play(Circumscribe(cR, color=RED_C), run_time=2)
        self.say("And in the random column, only two names: wind and earthquake. Those are the two "
                 "most random dynamic loadings. Hold on to them; they are about to be compared "
                 "head to head.")
        self.sync()
        self.clear_all()
        self.check("A pier has a natural period of 1 second. The ground shakes harmonically at "
                   "1 hertz. What happens, and what limits the response?",
                   ["Resonance: the forcing frequency equals the natural frequency.",
                    "Only damping limits it: the amplification is 1/(2ζ), about 10 at 5% damping."],
                   q_say="Let me check that this has landed. A pier has a natural period of one "
                         "second, and the ground shakes harmonically at one hertz. What happens, "
                         "and what limits the response?",
                   a_say="This is resonance. The forcing frequency equals the natural frequency, "
                         "so the stiffness and inertia terms cancel. Only damping is left to limit the "
                         "response. The amplification becomes one over two zeta, which is about ten for "
                         "five percent damping. That is why real ground motions, with energy near a "
                         "pier's period, are so dangerous.")

    def _spring(self, a, b, n=8, amp=0.18):
        pts = [a]
        L = b - a
        for i in range(1, 2 * n):
            frac = i / (2 * n)
            off = UP * amp * (1 if i % 2 else -1)
            pts.append(a + L * frac + off)
        pts.append(b)
        return VMobject(color=BLUE_C).set_points_as_corners(pts)


# =============================================================================
class C1S03_DeterministicRandom(LectureScene):
    def construct(self):
        self.section_title("1.0", "Deterministic or random?",
                           "Part 3: Figure 1.1, periodic, aperiodic and random loadings")
        self.say("Among dynamic loadings, the thesis draws one more line. If the variation of the "
                 "loading in time has a recognisable pattern throughout its duration, the loading is "
                 "deterministic. If it has no recognisable pattern, it is random. This is Figure one "
                 "point one.")
        self.sync()
        self.clear_all()

        def mk_axes(pos, label, ylen=1.9):
            ax = Axes(x_range=[0, 10, 1], y_range=[-1.3, 1.3, 1], x_length=5.6, y_length=ylen,
                      axis_config={"color": MUTED}, tips=False).move_to(pos)
            tl = MathTex("t", font_size=24).next_to(ax.x_axis, RIGHT, buff=0.1)
            fl = MathTex("F(t)", font_size=24).next_to(ax.y_axis, UP, buff=0.05)
            lab = Text(label, font_size=20, color=MUTED).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
            return VGroup(ax, tl, fl, lab)

        ttlA = Text("(a) Deterministic", font_size=26, color=BLUE_C).move_to(LEFT * 3.4 + UP * 3.1)
        ttlB = Text("(b) Random", font_size=26, color=RED_C).move_to(RIGHT * 3.4 + UP * 3.1)
        A1 = mk_axes(LEFT * 3.1 + UP * 1.4, "Periodic")
        A2 = mk_axes(LEFT * 3.1 + DOWN * 1.4, "Aperiodic")
        self.play(FadeIn(ttlA), FadeIn(ttlB), FadeIn(A1), FadeIn(A2))

        per = A1[0].plot(lambda t: 0.9 * np.sin(2 * np.pi * t / 2.0) + 0.25 * np.sin(2 * np.pi * t / 0.7),
                         x_range=[0, 10, 0.01], color=BLUE_C)
        self.say("Deterministic first. The upper-left curve is periodic: it repeats itself exactly "
                 "after a fixed interval, like the force from an unbalanced rotating machine. "
                 "Know one cycle, and you know the whole history. You can write it as a function "
                 "of time, F of t plus T equals F of t.")
        self.play(Create(per), run_time=4, rate_func=linear)
        self.sync()

        def blast(t):
            t0 = 1.0
            if t < t0:
                return 0.0
            s = t - t0
            return 1.2 * (1 - s / 1.6) * np.exp(-1.3 * s) if s < 6 else 0.0
        ap = A2[0].plot(blast, x_range=[0, 10, 0.01], color=BLUE_C)
        self.say("The lower-left curve is aperiodic. It does not repeat, but it still has a clear, "
                 "describable shape. A blast pressure, for example: a sudden peak, a decay, a small "
                 "negative phase, and then nothing. Impact loads are similar. We can still write a "
                 "formula for it, so it is still deterministic.")
        self.play(Create(ap), run_time=4, rate_func=linear)
        self.sync()

        rng = np.random.default_rng(3)
        B = [mk_axes(RIGHT * 3.6 + UP * (1.6 - 1.5 * i), "", ylen=1.1) for i in range(3)]
        for b in B:
            b[3].set_opacity(0)
        tt = np.linspace(0, 10, 600)
        self.say("Now the right side. Random loading. There is no recognisable pattern. At any "
                 "instant, you cannot say what the next value will be. Here are three records of the "
                 "same kind of random loading. Same process, same statistics, three completely "
                 "different histories.")
        for i, b in enumerate(B):
            sig = self._random_series(tt, rng)
            self.play(FadeIn(b), run_time=0.3)
            line = b[0].plot_line_graph(tt, sig, line_color=RED_C, add_vertex_dots=False, stroke_width=2)
            self.play(Create(line), run_time=2.0, rate_func=linear)
        self.sync()

        self.why("If a random load can never be predicted, how can we design for it?",
                 ["We give up predicting the history and describe its statistics instead:",
                  "mean, variance, distribution, frequency content.",
                  "Design then asks: how likely is a given level to be exceeded?"],
                 a_say="We stop trying to predict the exact history. Instead, we describe it with "
                       "statistics: its mean, its variance, its probability distribution, its frequency "
                       "content. Then design asks a probabilistic question: how likely is it that the "
                       "load, or the structural response, will exceed some level? That single change "
                       "of question is the seed from which the whole risk-based design of this thesis "
                       "grows.",
                 pos=ORIGIN, width=12.5)
        self.clear_all()
        self.check("Which of these is a random dynamic loading?",
                   ["(c) Wind: no pattern can be predicted, only statistics.",
                    "(a) is periodic deterministic, (b) aperiodic deterministic, (d) static."],
                   options=["a machine running at constant speed", "a blast wave from a known charge",
                            "wind on a long-span deck", "the self-weight of the deck"],
                   q_say="A quick check. Which of these four is a random dynamic loading? A machine "
                         "running at constant speed, a blast wave from a known charge, wind on a "
                         "long-span deck, or the self-weight of the deck?",
                   a_say="The answer is c, wind. Its future history cannot be predicted, only described "
                         "statistically. The machine is periodic and deterministic. The blast is "
                         "deterministic but aperiodic. And self-weight is static.")

    def _random_series(self, tt, rng):
        x = np.zeros_like(tt)
        for _ in range(25):
            f = rng.uniform(0.3, 3.0)
            ph = rng.uniform(0, 2 * np.pi)
            a = rng.normal(0, 1) / np.sqrt(f)
            x += a * np.sin(2 * np.pi * f * tt + ph)
        return 1.1 * x / np.max(np.abs(x))
