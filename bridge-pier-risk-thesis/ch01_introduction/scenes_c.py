"""Chapter 1 (Introduction), part C: design philosophy (Section 1.1.1, Figures 1.3 and 1.4)
and bridges versus buildings (Section 1.1.2)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403


def pier_backbone(d, dy=1.0, vy=1.0, dp=3.0, vp=1.18, dc=6.0, vc=0.85):
    """Smooth illustrative pushover backbone V(d) of an RC pier."""
    d = float(d)
    if d <= dy:
        return vy * (1.6 * d / dy - 0.6 * (d / dy) ** 2) if d < dy else vy
    if d <= dp:
        s = (d - dy) / (dp - dy)
        return vy + (vp - vy) * (2 * s - s * s)
    s = (d - dp) / (dc - dp)
    return vp - (vp - vc) * s ** 1.6


def bent_column(base, h, w, tip, color=CONCRETE):
    n = 24
    left, right = [], []
    for i in range(n + 1):
        s = i / n
        dx = tip * (3 * s**2 - s**3) / 2
        left.append(base + np.array([dx - w / 2, s * h, 0]))
        right.append(base + np.array([dx + w / 2, s * h, 0]))
    return Polygon(*(left + right[::-1]), stroke_color=INK, fill_color=color, fill_opacity=0.85,
                   stroke_width=2)


# =============================================================================
class C1S07_DesignPhilosophy(LectureScene):
    def construct(self):
        self.section_title("1.1.1", "Design philosophy",
                           "from 'prevent failure' to damage-permitted-no-collapse")
        self.say("Section one point one point one is about design philosophy. Traditional design "
                 "focused on preventing failure, and it assumed the loads to be deterministic. Pick a "
                 "load, multiply it by a safety factor, make sure the member stays strong enough. That "
                 "works well when the uncertainty is mild, or when the variability can be "
                 "characterised.")
        self.sync()
        self.say("For earthquakes, neither is true. The uncertainty is large, and the variability "
                 "cannot be characterised. So what should we do?")
        self.sync()
        self.clear_all()

        # --- teach the backbone curve
        hd = self.headline("A tool first: the backbone (pushover) curve of a pier")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 6.6, 1], y_range=[0, 1.5, 0.5], x_length=6.6, y_length=4.2,
                  axis_config={"color": MUTED}, tips=True).shift(RIGHT * 2.4 + DOWN * 0.5)
        xl = MathTex(r"\Delta", font_size=36).next_to(ax.x_axis, RIGHT)
        yl = MathTex(r"V", font_size=36).next_to(ax.y_axis, UP)
        g = ground(2.6).move_to(LEFT * 4.2 + DOWN * 2.6)
        base = g[0].get_center()
        H, W = 3.2, 0.45
        col = bent_column(base, H, W, 0)
        self.say("To talk about damage, we need one picture that every chapter of this thesis uses. "
                 "Take a pier and push its top sideways, slowly, with a force V. Record the top "
                 "displacement, delta. Plot V against delta. The curve you get is the force-deformation "
                 "curve, also called the backbone curve, or the pushover curve.")
        self.play(FadeIn(g), FadeIn(col), Create(ax), FadeIn(xl), FadeIn(yl))
        dt = ValueTracker(0.0)
        scale = 0.12

        def col_upd(m):
            m.become(bent_column(base, H, W, scale * dt.get_value()))
        col.add_updater(col_upd)
        arrow = always_redraw(lambda: Arrow(base + UP * H + LEFT * 1.4 + RIGHT * scale * dt.get_value(),
                                            base + UP * H + RIGHT * (scale * dt.get_value() - W / 2),
                                            buff=0, color=RED_C))
        curve = always_redraw(lambda: ax.plot(pier_backbone, x_range=[0, max(0.011, dt.get_value()), 0.01],
                                              color=BLUE_C, stroke_width=4))
        dot = always_redraw(lambda: Dot(ax.c2p(dt.get_value(), pier_backbone(dt.get_value())), color=ACCENT))
        self.add(curve, dot, arrow)
        cracks = VGroup()
        hinge = VGroup()

        stages = [
            (0.55, "Elastic: the concrete is uncracked, then cracks; the line bends a little.",
             "First, the elastic stage. The pier behaves almost like a spring. The concrete "
             "cracks on the tension side and the slope drops slightly, but if you let go, the top "
             "comes back."),
            (1.0, "Yield: the steel bars at the base start to yield.",
             "Then yield. The longitudinal steel bars near the base, where the bending moment is "
             "largest, start to yield. Beyond this point the slope flattens dramatically. The pier "
             "keeps moving, but its resistance grows only slowly."),
            (3.0, "Peak: the maximum lateral force capacity, V c.",
             "The resistance reaches its maximum. That peak is the lateral force capacity, V c. "
             "By now the base has formed a plastic hinge: a short zone where the steel yields "
             "repeatedly and the concrete cover begins to spall."),
            (6.0, "Softening, until the displacement capacity, Δc: collapse.",
             "After the peak, the curve goes down. The core concrete crushes, bars may buckle, and "
             "the resistance falls. The pier can still move further, but it carries less and less "
             "force. At some point it can no longer hold itself up. That displacement is the lateral "
             "displacement capacity, delta c. Beyond it, collapse."),
        ]
        cap = None
        for target, caption, words in stages:
            c = Text(caption, font_size=22, color=ACCENT).to_edge(DOWN, buff=0.55)
            if c.width > 12.5:
                c.scale_to_fit_width(12.5)
            self.say(words)
            if cap is None:
                cap = c
                self.play(FadeIn(cap))
            else:
                self.play(Transform(cap, c))
            self.play(dt.animate.set_value(target), run_time=max(2, self.left() * 0.75), rate_func=smooth)
            if target == 0.55:
                cracks = VGroup(*[Line(base + LEFT * W / 2 + UP * y, base + LEFT * W / 2 + UP * y + RIGHT * 0.15,
                                       color=RED_C, stroke_width=2) for y in [0.3, 0.7, 1.1, 1.5]])
                self.play(FadeIn(cracks))
            if target == 3.0:
                hinge = Ellipse(width=0.9, height=0.55, color=RED_C, stroke_width=4).move_to(base + UP * 0.25)
                hl = Text("plastic hinge", font_size=20, color=RED_C).next_to(hinge, LEFT, buff=0.15)
                self.play(Create(hinge), FadeIn(hl))
            self.sync()
        col.clear_updaters()
        # labels
        vc_line = DashedLine(ax.c2p(0, 1.18), ax.c2p(3.0, 1.18), color=GREEN_C)
        vc_lab = MathTex("V_c", color=GREEN_C, font_size=32).next_to(ax.c2p(0, 1.18), LEFT)
        dc_line = DashedLine(ax.c2p(6.0, 0), ax.c2p(6.0, 0.85), color=RED_C)
        dc_lab = MathTex(r"\Delta_c", color=RED_C, font_size=32).next_to(ax.c2p(6.0, 0), DOWN)
        self.play(Create(vc_line), FadeIn(vc_lab), Create(dc_line), FadeIn(dc_lab))
        self.sync()
        self.clear_all()

        # --- elastic design is impractical
        hd = self.headline("Why not simply design the pier to stay elastic?")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 6.6, 1], y_range=[0, 5, 1], x_length=7.5, y_length=4.6,
                  axis_config={"color": MUTED}).shift(DOWN * 0.6 + LEFT * 1.5)
        xl = MathTex(r"\Delta", font_size=36).next_to(ax.x_axis, RIGHT)
        yl = MathTex(r"V", font_size=36).next_to(ax.y_axis, UP)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        bb = ax.plot(pier_backbone, x_range=[0, 6, 0.01], color=BLUE_C, stroke_width=4)
        el = ax.plot(lambda d: 1.0 * d, x_range=[0, 4.6, 0.01], color=RED_C, stroke_width=4)
        self.say("Here is the backbone curve again, in blue. Now suppose a severe earthquake demands "
                 "a displacement of four and a half units. If we wanted the pier to stay elastic, "
                 "undamaged, all the way there, it would have to follow the red line. It would have to "
                 "resist a force more than four times its actual capacity.")
        self.play(Create(bb))
        self.play(Create(el), run_time=2)
        ve = Dot(ax.c2p(4.5, 4.5), color=RED_C)
        vel = MathTex("V_e", color=RED_C, font_size=34).next_to(ve, LEFT)
        self.play(FadeIn(ve), FadeIn(vel))
        self.sync()
        cost = VGroup(bullet_text("much bigger column and foundation", 24),
                      bullet_text("much more steel and concrete", 24),
                      bullet_text("for an event that may never come", 24)).arrange(DOWN, aligned_edge=LEFT)
        cost.to_edge(RIGHT, buff=0.4).shift(UP * 0.8)
        self.say("That means a much bigger column, a much bigger foundation, far more steel and "
                 "concrete, all for an event that may never happen during the bridge's life. The "
                 "thesis puts it simply: designing structures to remain elastic, or undamaged, during "
                 "severe earthquakes is not always feasible, because it would require resources beyond "
                 "what is practical.")
        self.play(LaggedStart(*[FadeIn(c) for c in cost], lag_ratio=0.6), run_time=3)
        self.sync()
        principle = box_label("damage-permitted-no-collapse", color=ACCENT, size=30, fill=0.25).next_to(cost, DOWN, buff=0.6)
        self.say("So the modest, practical approach is to permit controlled damage, without collapse. "
                 "That principle is the foundation of earthquake-resistant design. The thesis calls it "
                 "damage-permitted-no-collapse design.")
        self.play(FadeIn(principle, scale=1.1))
        self.sync()
        self.clear_all()

        # --- Figure 1.3
        self.why("Why does 'damage-permitted' work for earthquakes, but not for, say, a heavy load?",
                 ["Because an earthquake is a displacement loading.",
                  "A displacement loading can carry the structure past its peak, safely.",
                  "A force loading cannot. Figure 1.3 shows why."],
                 a_say="The thesis's answer is the one we prepared in the first part. An earthquake is a "
                       "displacement loading. A displacement loading lets the structure use its inelastic "
                       "reserve, even beyond the peak of the curve. A force loading does not. Figure one "
                       "point three makes this precise.",
                 width=12.5)
        self.clear_all()
        hd = self.headline("Figure 1.3  Displacement loading vs force loading")
        self.play(FadeIn(hd))

        def mk(pos):
            a = Axes(x_range=[0, 6.6, 1], y_range=[0, 1.5, 0.5], x_length=5.6, y_length=3.6,
                     axis_config={"color": MUTED}).move_to(pos)
            return VGroup(a, MathTex(r"\Delta", font_size=30).next_to(a.x_axis, RIGHT, buff=0.1),
                          MathTex("V", font_size=30).next_to(a.y_axis, UP, buff=0.1))
        A = mk(LEFT * 3.4 + DOWN * 0.5)
        B = mk(RIGHT * 3.4 + DOWN * 0.5)
        ta = Text("(a) displacement loading", font_size=24, color=BLUE_C).next_to(A, UP, buff=0.15)
        tb = Text("(b) force loading", font_size=24, color=RED_C).next_to(B, UP, buff=0.15)
        self.play(FadeIn(A), FadeIn(B), FadeIn(ta), FadeIn(tb))
        cA = A[0].plot(pier_backbone, x_range=[0, 6, 0.01], color=BLUE_C, stroke_width=4)
        cB = B[0].plot(pier_backbone, x_range=[0, 6, 0.01], color=BLUE_C, stroke_width=4)
        self.play(Create(cA), Create(cB))
        for ax_ in (A[0], B[0]):
            self.add(DashedLine(ax_.c2p(0, 1.18), ax_.c2p(3, 1.18), color=GREEN_C, stroke_width=2),
                     MathTex("V_c", font_size=26, color=GREEN_C).next_to(ax_.c2p(0, 1.18), LEFT, buff=0.1),
                     DashedLine(ax_.c2p(6, 0), ax_.c2p(6, 0.85), color=MUTED, stroke_width=2),
                     MathTex(r"\Delta_c", font_size=26).next_to(ax_.c2p(6, 0), DOWN, buff=0.1))

        # (a) displacement loading: demand marched along the x axis
        a_ax = A[0]
        dd = ValueTracker(0)
        mark = always_redraw(lambda: VGroup(
            DashedLine(a_ax.c2p(dd.get_value(), 0), a_ax.c2p(dd.get_value(), pier_backbone(dd.get_value())), color=ACCENT),
            Dot(a_ax.c2p(dd.get_value(), pier_backbone(dd.get_value())), color=ACCENT),
            DashedLine(a_ax.c2p(0, pier_backbone(dd.get_value())), a_ax.c2p(dd.get_value(), pier_backbone(dd.get_value())), color=ACCENT, stroke_opacity=0.6)))
        self.say("On the left, displacement loading. The earthquake imposes a displacement demand. "
                 "Suppose the demand is before the peak: delta pre d. We go along the axis to delta "
                 "pre d, up to the curve, and read the force that develops: V pre d. The pier is "
                 "damaged a little, but not collapsed.")
        self.add(mark)
        self.play(dd.animate.set_value(1.8), run_time=3)
        l1 = MathTex(r"\Delta_{pre,d}", font_size=28, color=ACCENT).next_to(a_ax.c2p(1.8, 0), DOWN, buff=0.1)
        v1 = MathTex(r"V_{pre,d}", font_size=28, color=ACCENT).next_to(a_ax.c2p(1.8, pier_backbone(1.8)), UL, buff=0.08)
        self.add(DashedLine(a_ax.c2p(1.8, 0), a_ax.c2p(1.8, pier_backbone(1.8)), color=ACCENT, stroke_opacity=0.5))
        self.play(FadeIn(l1), FadeIn(v1))
        self.sync()
        self.say("Now a bigger earthquake. The demand goes past the peak, to delta post d. Is that a "
                 "problem? Not necessarily. The earthquake just needs the pier to reach that "
                 "displacement. The pier gets there, carrying a smaller force, V post d, which is "
                 "simply whatever the curve gives. As long as delta post d is less than delta c, the "
                 "pier has not collapsed. Badly damaged, perhaps, but standing.")
        self.play(dd.animate.set_value(4.8), run_time=4)
        l2 = MathTex(r"\Delta_{post,d}", font_size=28, color=ACCENT).next_to(a_ax.c2p(4.8, 0), DOWN, buff=0.1)
        v2 = MathTex(r"V_{post,d}", font_size=28, color=ACCENT).next_to(a_ax.c2p(4.8, pier_backbone(4.8)), UR, buff=0.08)
        nc = Text("not collapsed", font_size=24, color=GREEN_C).move_to(a_ax.c2p(3.5, 0.4))
        self.play(FadeIn(l2), FadeIn(v2), FadeIn(nc))
        self.sync()

        # (b) force loading
        b_ax = B[0]
        self.say("On the right, force loading. Now the load is a force, like a heavy weight. A force "
                 "below the peak, V pre d, is fine. Go horizontally across at that force until you meet "
                 "the curve; the pier settles at that displacement. Not collapsed.")
        fp = 0.95
        hline = DashedLine(b_ax.c2p(0, fp), b_ax.c2p(2.6, fp), color=ACCENT)
        dpt = Dot(b_ax.c2p(0.74, fp), color=ACCENT)
        self.play(Create(hline), run_time=1.5)
        self.play(FadeIn(dpt))
        vpb = MathTex(r"V_{pre,d}", font_size=24, color=ACCENT).next_to(b_ax.c2p(0, fp), LEFT, buff=0.05)
        self.play(FadeIn(vpb))
        self.sync()
        self.say("But now try to continue the loading past the peak. Ask the pier to carry a force "
                 "V post d on the descending branch. Can it? Think about what happens just past the "
                 "peak. The weight is still pushing with its full force, but the pier's resistance is "
                 "now dropping. The pier cannot push back hard enough, so it moves further, which makes "
                 "its resistance drop further, which makes it move further still. There is no point "
                 "of equilibrium. The structure runs away along the curve to collapse.")
        fpk = 1.18
        h2 = DashedLine(b_ax.c2p(0, fpk), b_ax.c2p(6.4, fpk), color=RED_C)
        self.play(Create(h2), run_time=1.5)
        runner = Dot(b_ax.c2p(3.0, fpk), color=RED_C)
        self.play(FadeIn(runner))
        self.play(MoveAlongPath(runner, b_ax.plot(pier_backbone, x_range=[3.0, 6.0, 0.01])), run_time=2.5, rate_func=rush_into)
        boom = Text("collapsed", font_size=28, color=RED_C, weight=BOLD).move_to(b_ax.c2p(4.8, 0.4))
        self.play(FadeIn(boom, scale=1.4), Flash(runner, color=RED_C))
        vpo = MathTex(r"V_{post,d}", font_size=24, color=RED_C).next_to(b_ax.c2p(4.4, pier_backbone(4.4)), UP, buff=0.1)
        self.play(FadeIn(vpo))
        self.sync()

        self.why("Then how do laboratories ever measure the falling branch?",
                 ["They test under displacement control: the actuator imposes Δ, step by step.",
                  "Under force control the specimen would run away at the peak.",
                  "Exactly the distinction of Figure 1.3."],
                 a_say="Good question, and the answer confirms the whole idea. Testing machines are run "
                       "under displacement control. The actuator imposes the displacement step by step, "
                       "and the machine measures whatever force the specimen offers. That is how the "
                       "descending branch is traced. Under force control, the specimen would run away "
                       "at the peak, and the falling branch would never be seen.",
                 width=12.5)
        self.say("So the conclusion of Figure one point three: since an earthquake imposes "
                 "displacement demands, the inherent inelasticity of the structure, even past its peak "
                 "strength, can be used. A force loading cannot be continued once the peak is reached.")
        self.sync()
        self.clear_all()


# =============================================================================
class C1S08_ForceDemand(LectureScene):
    def construct(self):
        self.section_title("1.1.1", "Same displacement, different forces",
                           "Figure 1.4 and the idea of reduced-force design")
        self.say("There is one more consequence of displacement loading, and it is subtle. Since the "
                 "earthquake imposes displacement demands, the force demand it induces depends on the "
                 "structure's own capacity, its backbone curve.")
        self.sync()
        self.clear_all()

        hd = self.headline("Figure 1.4  Different force demands from one displacement demand")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 4.6, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": MUTED}).shift(LEFT * 1.6 + DOWN * 0.6)
        xl = MathTex(r"\Delta", font_size=36).next_to(ax.x_axis, RIGHT)
        yl = MathTex("V", font_size=36).next_to(ax.y_axis, UP)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        dd = 3.6
        specs = [(4.0, BLUE_C), (2.8, GREEN_C), (1.9, ACCENT), (1.1, PURPLE_C)]
        curves, labs = VGroup(), VGroup()
        self.say("Take four structures, with four different backbone curves: different stiffness, "
                 "different strength. Subject all four to the same displacement demand, delta d.")
        for k, (vp, c) in enumerate(specs):
            f = (lambda d, vp=vp: vp * (1 - np.exp(-1.6 * d / (vp / 1.6))) * (1 - 0.03 * max(0, d - 3)))
            cv = ax.plot(f, x_range=[0, 5.8, 0.01], color=c, stroke_width=4)
            curves.add(cv)
            self.play(Create(cv), run_time=1.0)
        dl = DashedLine(ax.c2p(dd, 0), ax.c2p(dd, 4.3), color=RED_C)
        dlab = MathTex(r"\Delta_d", font_size=34, color=RED_C).next_to(ax.c2p(dd, 0), DOWN)
        self.play(Create(dl), FadeIn(dlab))
        self.sync()
        self.say("Read the force each one develops at that displacement. Four different forces: V one d, "
                 "V two d, V three d, V four d. Same earthquake displacement, four levels of force "
                 "demand. The strong, stiff structure attracts a big force. The weaker one attracts a "
                 "small force.")
        for k, (vp, c) in enumerate(specs):
            f = (lambda d, vp=vp: vp * (1 - np.exp(-1.6 * d / (vp / 1.6))) * (1 - 0.03 * max(0, d - 3)))
            y = f(dd)
            hl = DashedLine(ax.c2p(0, y), ax.c2p(dd, y), color=c, stroke_width=2)
            lab = MathTex(rf"V_{{{4 - k},d}}", font_size=34, color=c).next_to(ax.c2p(0, y), LEFT, buff=0.1)
            dot = Dot(ax.c2p(dd, y), color=c)
            self.play(Create(hl), FadeIn(dot), FadeIn(lab), run_time=1.0)
            self.wait(0.6)
        self.sync()
        self.why("Why is this such good news for designers?",
                 ["We may choose a lower strength and still survive the same displacement,",
                  "provided the structure can deform that far without collapse.",
                  "This is reduced-force design, the basis of today's force-based codes."],
                 a_say="Because it means strength is, to a large extent, our choice. If the earthquake "
                       "only asks for a displacement, we can choose a lower strength, and the structure "
                       "will simply attract a lower force, provided it can deform that far without "
                       "collapsing. That is the idea behind reduced-force design, used in today's "
                       "state-of-practice force-based earthquake-resistant design.",
                 width=12.5)
        self.clear_all()

        # --- equal displacement & R
        hd = self.headline("Background: the response reduction factor, R")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 4.4, 1], x_length=6.8, y_length=4.6,
                  axis_config={"color": MUTED}).shift(LEFT * 2.6 + DOWN * 0.6)
        xl = MathTex(r"\Delta", font_size=36).next_to(ax.x_axis, RIGHT)
        yl = MathTex("V", font_size=36).next_to(ax.y_axis, UP)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.say("Let me show you how the codes turn this into numbers. This is background beyond the "
                 "chapter, but you need it for Chapters Two and Five. Researchers observed, as early as "
                 "Veletsos and Newmark around 1960, that for structures that are not too stiff, the "
                 "peak displacement of a yielding structure is roughly the same as that of an elastic "
                 "structure with the same initial stiffness. This is called the equal displacement "
                 "approximation.")
        Ve, dd = 4.0, 4.0
        el = ax.plot(lambda d: d, x_range=[0, dd, 0.01], color=RED_C, stroke_width=4)
        ved = Dot(ax.c2p(dd, Ve), color=RED_C)
        vel = MathTex("V_e", color=RED_C, font_size=32).next_to(ax.c2p(0, Ve), LEFT)
        hv = DashedLine(ax.c2p(0, Ve), ax.c2p(dd, Ve), color=RED_C, stroke_width=2)
        self.play(Create(el), FadeIn(ved), Create(hv), FadeIn(vel), run_time=2)
        self.sync()
        self.say("So the elastic structure reaches delta d with force V e. A structure with half the "
                 "strength yields at half the force and then flows plastically, but ends up at about "
                 "the same delta d. A quarter of the strength, the same story.")
        dlin = DashedLine(ax.c2p(dd, 0), ax.c2p(dd, Ve), color=MUTED)
        dl = MathTex(r"\Delta_d", font_size=30).next_to(ax.c2p(dd, 0), DOWN)
        self.play(Create(dlin), FadeIn(dl))
        for R, c in [(2, ACCENT), (4, GREEN_C)]:
            vy = Ve / R
            ep = ax.plot_line_graph([0, vy, dd], [0, vy, vy], line_color=c, add_vertex_dots=False, stroke_width=4)
            lab = MathTex(rf"V_y=V_e/{R}", font_size=28, color=c).next_to(ax.c2p(dd, vy), RIGHT, buff=0.15)
            self.play(Create(ep), FadeIn(lab), run_time=1.5)
        self.sync()
        eqs = VGroup(MathTex(r"R=\frac{V_e}{V_y}", font_size=40),
                     MathTex(r"\mu=\frac{\Delta_d}{\Delta_y}", font_size=40),
                     MathTex(r"\text{equal displacement: } R\approx\mu", font_size=34, color=ACCENT),
                     MathTex(r"V_{\text{design}}=\frac{V_e}{R}", font_size=40, color=GREEN_C)
                     ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        self.say("The ratio of the elastic force to the yield strength is the response reduction "
                 "factor, R. The ratio of the peak displacement to the yield displacement is the "
                 "ductility demand, mu. Under the equal displacement approximation, R is about equal "
                 "to mu. And so codes let you design for V e divided by R, a much smaller force, "
                 "on one condition: the structure must have the ductility, the displacement capacity, "
                 "to reach delta d without collapsing. That is why seismic codes insist on careful "
                 "detailing, such as closely spaced confining hoops in the plastic hinge zone.")
        for e in eqs:
            self.play(Write(e), run_time=1.2)
            self.wait(0.8)
        self.sync()
        self.clear_all()
        badge = self.example_badge()
        hd = self.headline("Equal displacement in numbers", color=ACCENT)
        self.play(FadeIn(hd))
        self.board([r"V_e = 1000\ \text{kN},\qquad \Delta_d = 40\ \text{mm}",
                    r"R = 4 \;\Rightarrow\; V_{\text{design}} = V_e/R = 250\ \text{kN}",
                    r"\Delta_y = \Delta_d/R = 10\ \text{mm}",
                    r"\mu = \Delta_d/\Delta_y = 40/10 = 4 \approx R"],
                   ["Let us put numbers on it, as a worked example. Suppose an elastic pier would need "
                    "one thousand kilonewtons to stay elastic, and would reach a peak displacement of "
                    "forty millimetres.",
                    "The code allows a response reduction factor of four. So we design the pier for "
                    "one thousand divided by four, two hundred and fifty kilonewtons.",
                    "With the same initial stiffness, the weaker pier yields at a quarter of the "
                    "displacement, ten millimetres.",
                    "But by equal displacement it still reaches forty millimetres. So its ductility "
                    "demand is forty over ten, four, equal to R. Seventy-five percent of the force "
                    "has been saved, and the price is a pier that must deform four times beyond "
                    "yield without collapsing."],
                   pos=DOWN * 0.3)
        self.wait(0.6)
        self.clear_all()
        qn = para("Does a pier designed for V_e / R end up with an acceptable, and uniform, "
                  "risk of collapse?", size=34, color=ACCENT, width=11)
        qn2 = Text("the question this thesis will answer", font_size=24, color=MUTED)
        VGroup(qn, qn2).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(FadeIn(qn, shift=UP * 0.2), FadeIn(qn2))
        self.say("Keep in mind that this reduced-force design is exactly what the thesis will "
                 "question later: does a pier designed this way end up with an acceptable, and "
                 "uniform, risk of collapse? The thesis also notes that the approach to allowing "
                 "damage in bridges is different from the conventional approach for buildings. "
                 "That comparison is next.")
        self.sync()
        self.clear_all()


# =============================================================================
class C1S09_BridgesBuildings(LectureScene):
    def construct(self):
        self.section_title("1.1.2", "Bridges versus buildings",
                           "seven fundamental differences")
        self.say("Section one point one point two compares bridges and buildings. Globally, the most "
                 "common building system is the moment-resisting frame, an M R F: beams and columns "
                 "joined rigidly so that the joints transfer moments. For bridges, the most common "
                 "substructure varies from country to country, even region to region, depending on "
                 "available space, local practice, economy and aesthetics.")
        self.sync()
        self.clear_all()

        hd = self.headline("Why single-column piers in Indian cities?")
        self.play(FadeIn(hd))
        road = Rectangle(width=12, height=0.25, fill_color=MUTED, fill_opacity=0.4, stroke_width=0).shift(DOWN * 2.2)
        lanes = VGroup(*[DashedLine(LEFT * 6, RIGHT * 6, color=INK, stroke_width=1.5).shift(DOWN * 2.2)])
        # multi-column bent vs single column
        deck1 = Rectangle(width=4.6, height=0.35, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(LEFT * 3.3 + UP * 0.8)
        cols1 = VGroup(*[pier(2.8, 0.3).move_to(LEFT * 3.3 + RIGHT * x + DOWN * 0.75) for x in (-1.7, 0, 1.7)])
        cap1 = Rectangle(width=4.2, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).next_to(deck1, DOWN, buff=0)
        deck2 = Rectangle(width=4.6, height=0.35, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(RIGHT * 3.3 + UP * 0.8)
        cap2 = Polygon(RIGHT * 1.6, RIGHT * -1.6, LEFT * 0.35 + DOWN * 0.5, RIGHT * 0.35 + DOWN * 0.5,
                       fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).next_to(deck2, DOWN, buff=0)
        col2 = pier(2.45, 0.6).next_to(cap2, DOWN, buff=0)
        fp1 = Brace(VGroup(cols1), DOWN, color=RED_C)
        fp2 = Brace(col2, DOWN, color=GREEN_C)
        t1 = Text("multi-column bent: wide footprint", font_size=22, color=RED_C).next_to(fp1, DOWN, buff=0.1)
        t2 = Text("single column: small footprint", font_size=22, color=GREEN_C).next_to(fp2, DOWN, buff=0.1)
        self.say("In India, single-column bridge piers are becoming increasingly common, at least in "
                 "urban cities and towns. The reason is space. A flyover built over a busy road must "
                 "leave the road below usable. One slim column in the median takes far less room than "
                 "a row of columns.")
        self.play(FadeIn(deck1), FadeIn(cap1), FadeIn(cols1), FadeIn(deck2), FadeIn(cap2), FadeIn(col2))
        self.play(FadeIn(fp1), FadeIn(t1), FadeIn(fp2), FadeIn(t2))
        self.sync()
        self.say("The thesis then lists seven fundamental differences in earthquake behaviour and design "
                 "between an M R F building and a single-column bridge pier. Let us take them one at a "
                 "time.")
        self.sync()
        self.clear_all()

        self._d1_configuration()
        self._d2_units()
        self._d3_modes()
        self._d4_damping()
        self._d5_redundancy()
        self._d6_pdelta()
        self._d7_principle()

        # wrap
        hd = self.headline("Seven differences, one conclusion")
        self.play(FadeIn(hd))
        items = ["1 Configuration: multi-support excitation", "2 Vibration units differ by direction",
                 "3 Mostly the fundamental mode", "4 Lower damping", "5 Little or no redundancy",
                 "6 Larger P-Δ effects", "7 The pier is the only element allowed to be damaged"]
        lst = VGroup(*[Text(i, font_size=26) for i in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.2)
        self.say("Let us collect the seven differences. Configuration, vibration units, natural modes, "
                 "damping, redundancy, P delta effects, and the design principle. And the thesis's "
                 "conclusion: owing to the displacement-based loading of earthquakes and the high "
                 "uncertainty attached to them, design shifted from elastic design towards "
                 "damage-permitted-no-collapse design, and for single-column bridges, all of that "
                 "damage is concentrated in the pier.")
        self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in lst], lag_ratio=0.4), run_time=max(4, self.left() * 0.7))
        self.sync()
        self.clear_all()
        self.check("Which of these is NOT a reason a single-column bridge is more vulnerable "
                   "than a building?",
                   ["(c) is false: a bridge responds mostly in its fundamental mode.",
                    "Little redundancy, low damping and large P-Δ all make bridges more vulnerable."],
                   options=["it has little or no redundancy", "its damping is lower",
                            "many higher modes contribute to its response", "P-Δ effects are larger"],
                   q_say="Let us test that list. Which of these is not a reason a single-column bridge "
                         "is more vulnerable than a building? Little redundancy, lower damping, many "
                         "higher modes contributing, or larger P delta effects?",
                   a_say="The odd one out is c. A bridge responds mostly in its fundamental mode; it is "
                         "the building with many storeys that has important higher modes. The other "
                         "three are genuine reasons for the extra vulnerability of bridges.")

    # ------------------------------------------------------------------ 1
    def _numbered(self, n, title):
        hd = self.headline(f"({n}) {title}")
        self.play(FadeIn(hd))
        return hd

    def _d1_configuration(self):
        self._numbered(1, "Configuration")
        self.say("One. Configuration. Bridges span horizontally, while buildings span vertically. A "
                 "building stands on one compact foundation, so the whole base moves together. A bridge "
                 "stretches over hundreds of metres. Seismic waves travel through the ground at a "
                 "finite speed, so they reach each pier at a different time, and soil conditions under "
                 "each pier can differ. The supports are shaken differently. This is called non-uniform "
                 "multi-support excitation.")
        gl = Line(LEFT * 6.5, RIGHT * 6.5, color=MUTED).shift(DOWN * 2)
        xs = [-4.5, -1.5, 1.5, 4.5]
        piers = VGroup(*[pier(2.2, 0.3).move_to(RIGHT * x + DOWN * 0.9) for x in xs])
        deck = Rectangle(width=11, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).move_to(UP * 0.35)
        self.play(Create(gl), FadeIn(piers), FadeIn(deck))
        tr = ValueTracker(-7)
        front = always_redraw(lambda: VGroup(
            Line(RIGHT * tr.get_value() + DOWN * 2.6, RIGHT * tr.get_value() + DOWN * 1.4, color=RED_C, stroke_width=6),
            Text("wave front", font_size=20, color=RED_C).next_to(RIGHT * tr.get_value() + DOWN * 2.6, DOWN, buff=0.05)))
        self.add(front)
        base_pos = [p.get_center() for p in piers]

        def shake(m):
            for p, x, b in zip(m, xs, base_pos):
                lag = tr.get_value() - x
                amp = 0.32 * np.sin(3 * lag) * (1 if lag > 0 else 0) * np.exp(-0.25 * max(lag, 0))
                p.move_to(b + RIGHT * amp)
        piers.add_updater(shake)
        self.play(tr.animate.set_value(8), run_time=max(7, self.left() * 0.9), rate_func=linear)
        piers.clear_updaters()
        self.remove(front)
        self.sync()
        self.say("In a building this effect is far less common. For a long bridge, it means the piers "
                 "are not all doing the same thing at the same moment.")
        self.sync()
        self.clear_all()

    def _d2_units(self):
        self._numbered(2, "Vibration units")
        self.say("Two. Vibration units. Modern bridge decks sit on bearings. Bearings let the deck "
                 "slide or rotate in some directions while holding it in others. So along each of the "
                 "three orthogonal directions, longitudinal, transverse and vertical, a different "
                 "set of parts moves together as one vibrating unit. Each direction then has its own "
                 "seismic weight and its own load path. A typical building, by contrast, vibrates as "
                 "a single unit in all three directions.")
        gl = Line(LEFT * 6, RIGHT * 1, color=MUTED).shift(DOWN * 2)
        p1 = pier(2.3, 0.35).move_to(LEFT * 4 + DOWN * 0.85)
        p2 = pier(2.3, 0.35).move_to(LEFT * 1 + DOWN * 0.85)
        brgs = VGroup(*[Rectangle(width=0.4, height=0.15, fill_color=ACCENT, fill_opacity=1, stroke_width=0).next_to(p, UP, buff=0)
                        for p in (p1, p2)])
        d1 = Rectangle(width=2.9, height=0.3, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).next_to(brgs[0], UP, buff=0).shift(RIGHT * 1.45)
        d0 = Rectangle(width=1.4, height=0.3, fill_color=CONCRETE, fill_opacity=0.5, stroke_color=INK).next_to(d1, LEFT, buff=0.05)
        d2 = Rectangle(width=1.3, height=0.3, fill_color=CONCRETE, fill_opacity=0.5, stroke_color=INK).next_to(d1, RIGHT, buff=0.05)
        bl = Text("bearings", font_size=20, color=ACCENT).next_to(brgs[1], RIGHT, buff=0.6)
        ba = Arrow(bl.get_left(), brgs[1].get_right(), buff=0.05, color=ACCENT, stroke_width=3)
        self.play(Create(gl), FadeIn(p1), FadeIn(p2), FadeIn(brgs), FadeIn(d0), FadeIn(d1), FadeIn(d2), FadeIn(bl), GrowArrow(ba))
        # building at right
        bld = VGroup(*[Rectangle(width=2.2, height=0.9, stroke_color=BLUE_C) .shift(UP * (0.9 * i)) for i in range(4)]).move_to(RIGHT * 4.2 + DOWN * 0.2)
        gl2 = Line(RIGHT * 2.6, RIGHT * 5.8, color=MUTED).shift(DOWN * 2)
        bt = Text("one unit, all directions", font_size=20, color=BLUE_C).next_to(gl2, DOWN)
        self.play(FadeIn(bld), Create(gl2), FadeIn(bt))
        self.sync()
        hl = SurroundingRectangle(VGroup(p2, d1), color=GREEN_C, buff=0.12)
        hlt = Text("one possible vibration unit", font_size=20, color=GREEN_C).next_to(hl, UP, buff=0.1)
        self.say("For example, a single-column pier with the deck it carries can respond as a unit in "
                 "the transverse direction, while in the longitudinal direction, sliding bearings may "
                 "let the deck move relative to the pier. Different mass, different stiffness, different "
                 "path for the force to reach the ground. That is why this thesis insists on looking at "
                 "all three directions at once.")
        self.play(Create(hl), FadeIn(hlt))
        self.play(VGroup(p2, d1, brgs[1]).animate.shift(RIGHT * 0.15), bld.animate.shift(RIGHT * 0.15), run_time=0.4)
        self.play(VGroup(p2, d1, brgs[1]).animate.shift(LEFT * 0.3), bld.animate.shift(LEFT * 0.3), run_time=0.6)
        self.play(VGroup(p2, d1, brgs[1]).animate.shift(RIGHT * 0.15), bld.animate.shift(RIGHT * 0.15), run_time=0.4)
        self.sync()
        self.clear_all()

    def _d3_modes(self):
        self._numbered(3, "Natural modes of vibration")
        self.say("Three. Natural modes. A structure with many masses has many natural ways of "
                 "vibrating, called modes, each with its own shape and its own period. A bridge with a "
                 "bearing-supported deck on a single-column pier is close to the single-degree-of-freedom "
                 "system we drew earlier: heavy mass on top, one column. It vibrates primarily in its "
                 "fundamental mode. A mid- to high-rise building has mass at every floor, and several "
                 "of its modes take part in the response.")
        # pier sdof
        g = Line(LEFT * 1.5, RIGHT * 1.5, color=MUTED).move_to(LEFT * 4.5 + DOWN * 2.2)
        self.play(Create(g))
        tr = ValueTracker(0)

        def pier_shape():
            tip = 0.5 * np.sin(tr.get_value())
            c = bent_column(g.get_center(), 3.0, 0.35, tip)
            m = Rectangle(width=1.4, height=0.35, fill_color=ACCENT, fill_opacity=0.9, stroke_color=INK).move_to(c.get_top() + UP * 0.17)
            return VGroup(c, m)
        ps = always_redraw(pier_shape)
        pl = Text("pier: one dominant mode", font_size=22, color=ACCENT).next_to(g, DOWN)
        self.add(ps)
        self.play(FadeIn(pl))
        # building modes
        def bmode(shape, x0, period, color):
            g2 = Line(LEFT * 0.8, RIGHT * 0.8, color=MUTED).move_to(RIGHT * x0 + DOWN * 2.2)
            n = len(shape)

            def draw():
                ph = np.sin(tr.get_value() * 2 * np.pi / period)
                pts = [g2.get_center()] + [g2.get_center() + UP * 0.75 * (i + 1) + RIGHT * 0.55 * shape[i] * ph for i in range(n)]
                lines = VGroup(VMobject(color=color, stroke_width=4).set_points_as_corners(pts))
                lines.add(*[Dot(p, color=color, radius=0.06) for p in pts[1:]])
                return lines
            return VGroup(g2, always_redraw(draw))
        m1 = bmode([0.2, 0.45, 0.7, 0.88, 1.0], 0.8, 2 * np.pi, BLUE_C)
        m2 = bmode([0.6, 0.95, 0.5, -0.3, -0.9], 3.0, 2 * np.pi / 3, GREEN_C)
        m3 = bmode([0.9, 0.3, -0.85, -0.2, 0.9], 5.2, 2 * np.pi / 5, PURPLE_C)
        labs = VGroup(Text("mode 1", font_size=20, color=BLUE_C).next_to(m1[0], DOWN),
                      Text("mode 2", font_size=20, color=GREEN_C).next_to(m2[0], DOWN),
                      Text("mode 3", font_size=20, color=PURPLE_C).next_to(m3[0], DOWN))
        bt = Text("building: several modes matter", font_size=22, color=BLUE_C).move_to(RIGHT * 3 + UP * 2.4)
        self.add(m1, m2, m3)
        self.play(FadeIn(labs), FadeIn(bt))
        self.play(tr.animate.set_value(4 * np.pi), run_time=max(6, self.left()), rate_func=linear)
        self.sync()
        self.say("This is good news for the bridge engineer. A single-column pier can be understood, "
                 "and analysed, far more simply than a tall building. It is one of the reasons this "
                 "thesis can afford very detailed nonlinear analysis of many piers.")
        self.play(tr.animate.set_value(8 * np.pi), run_time=max(4, self.left()), rate_func=linear)
        self.sync()
        self.clear_all()

    def _d4_damping(self):
        self._numbered(4, "Damping")
        self.say("Four. Damping. Damping is the loss of energy in each cycle of vibration: friction "
                 "at cracks and joints, rubbing between partition walls and the frame, cladding, "
                 "finishes. Buildings are full of these non-structural elements. Bridges have few or "
                 "none. So bridges typically have lower damping than buildings.")
        ax = Axes(x_range=[0, 10, 1], y_range=[-1.1, 1.1, 0.5], x_length=11, y_length=3.6,
                  axis_config={"color": MUTED}, tips=False).shift(DOWN * 0.6)
        self.play(Create(ax))
        legend = VGroup()
        for xi, c, lab in [(0.05, BLUE_C, "building, about 5% damping"), (0.02, RED_C, "bridge, about 2% damping")]:
            wn = 2 * np.pi
            f = ax.plot(lambda t, xi=xi: np.exp(-xi * wn * t) * np.cos(wn * np.sqrt(1 - xi**2) * t), x_range=[0, 10, 0.01], color=c)
            env = ax.plot(lambda t, xi=xi: np.exp(-xi * wn * t), x_range=[0, 10, 0.05], color=c, stroke_opacity=0.5)
            tl = Text(lab, font_size=22, color=c)
            self.play(Create(f), Create(env), run_time=2.5)
            legend.add(tl)
            legend.arrange(DOWN, aligned_edge=LEFT).next_to(ax, UP, buff=0.1).to_edge(RIGHT, buff=0.6)
            self.play(FadeIn(tl))
        self.sync()
        self.why("Why does a small difference in damping matter?",
                 ["Near resonance, peak response grows roughly as 1/(2ξ).",
                  "Halving the damping can nearly double the resonant response.",
                  "Each cycle of the bridge keeps more of its energy."],
                 a_say="Remember the resonance curve. Near resonance, the peak response grows roughly as "
                       "one over two xi. Going from five percent to two percent damping can more than "
                       "double the resonant response. The bridge simply holds on to more of its energy, "
                       "cycle after cycle.",
                 width=12)
        self.clear_all()

    def _d5_redundancy(self):
        self._numbered(5, "Redundancy")
        self.say("Five. Redundancy. A structure is redundant if it has more than one path to carry its "
                 "loads, so that when one part yields, others pick up the load. A moment frame building "
                 "has many beams and columns. A plastic hinge in one beam simply sends force elsewhere, "
                 "and many hinges must form before the frame becomes a mechanism.")
        # frame
        gl = Line(LEFT * 6, LEFT * 1, color=MUTED).shift(DOWN * 2.2)
        cols = VGroup(*[Line(LEFT * x + DOWN * 2.2, LEFT * x + UP * 1.4, color=BLUE_C, stroke_width=5) for x in (5.5, 3.5, 1.5)])
        beams = VGroup(*[Line(LEFT * 5.5 + UP * y, LEFT * 1.5 + UP * y, color=BLUE_C, stroke_width=5) for y in (-0.4, 1.4)])
        self.play(Create(gl), Create(cols), Create(beams))
        hpts = [LEFT * 5.3 + UP * 1.4, LEFT * 3.7 + UP * 1.4, LEFT * 3.3 + UP * 1.4, LEFT * 1.7 + UP * 1.4,
                LEFT * 5.3 + DOWN * 0.4, LEFT * 3.7 + DOWN * 0.4, LEFT * 3.3 + DOWN * 0.4, LEFT * 1.7 + DOWN * 0.4,
                LEFT * 5.5 + DOWN * 2.1, LEFT * 3.5 + DOWN * 2.1, LEFT * 1.5 + DOWN * 2.1]
        for p in hpts:
            self.play(FadeIn(Dot(p, color=RED_C, radius=0.1), scale=2), run_time=0.35)
        ft = Text("many hinges before a mechanism", font_size=22, color=BLUE_C).next_to(gl, DOWN)
        self.play(FadeIn(ft))
        self.sync()
        g2 = Line(RIGHT * 2, RIGHT * 5, color=MUTED).shift(DOWN * 2.2)
        pc = Line(RIGHT * 3.5 + DOWN * 2.2, RIGHT * 3.5 + UP * 1.2, color=ACCENT, stroke_width=8)
        dk = Rectangle(width=2.2, height=0.3, fill_color=CONCRETE, fill_opacity=0.9).next_to(pc, UP, buff=0)
        self.say("A single-column pier is a cantilever. It has no redundancy. When one plastic hinge "
                 "forms at its base, it becomes a mechanism. There is no alternative load path that "
                 "could help during inelastic behaviour. Everything rides on that one hinge.")
        self.play(Create(g2), Create(pc), FadeIn(dk))
        hd_ = Dot(RIGHT * 3.5 + DOWN * 2.0, color=RED_C, radius=0.14)
        self.play(FadeIn(hd_, scale=2))
        self.play(Rotate(VGroup(pc, dk), angle=-0.12, about_point=RIGHT * 3.5 + DOWN * 2.0), run_time=1.2)
        pt = Text("one hinge = mechanism", font_size=22, color=ACCENT).next_to(g2, DOWN)
        self.play(FadeIn(pt))
        self.sync()
        self.clear_all()

    def _d6_pdelta(self):
        self._numbered(6, "P-Δ effects")
        self.say("Six. P delta effects. When a column carrying a vertical load P moves sideways by delta, "
                 "the load is no longer directly above the base. It acts with a lever arm delta, and adds "
                 "a moment P times delta at the base. That extra moment pushes the column further, and so "
                 "it is destabilising.")
        g = Line(LEFT * 2, RIGHT * 2, color=MUTED).move_to(LEFT * 3.5 + DOWN * 2.4)
        base = g.get_center()
        H = 4.0
        col = bent_column(base, H, 0.35, 0.8)
        P = Arrow(base + UP * (H + 1.2) + RIGHT * 0.8, base + UP * (H + 0.05) + RIGHT * 0.8, buff=0, color=RED_C)
        Pl = MathTex("P", color=RED_C).next_to(P, RIGHT)
        dline = DashedLine(base + UP * H, base + UP * H + RIGHT * 0.8, color=ACCENT)
        dl = MathTex(r"\Delta", color=ACCENT, font_size=30).next_to(dline, UP, buff=0.05)
        vert = DashedLine(base, base + UP * H, color=MUTED)
        self.play(Create(g), FadeIn(col), Create(vert))
        self.play(GrowArrow(P), FadeIn(Pl), Create(dline), FadeIn(dl))
        eq1 = MathTex(r"M_{\text{base}}=V\,H+P\,\Delta", font_size=42).move_to(RIGHT * 2.8 + UP * 1.8)
        eq2 = MathTex(r"\theta=\frac{\Delta}{H}\;\Rightarrow\;P\,\Delta=P\,\theta\,H", font_size=42).next_to(eq1, DOWN, buff=0.5)
        self.play(Write(eq1))
        self.sync()
        self.say("Now compare a building and a bridge at the same drift ratio, theta, the sideways "
                 "displacement divided by the height. For a building, theta is the inter-storey drift "
                 "over a storey of about three metres. For a bridge pier, theta is the drift over the "
                 "full pier height, often ten metres or more. The same theta then means a much larger "
                 "delta, and so a much larger P delta moment.")
        self.play(Write(eq2))
        tbl = VGroup(
            Text("same drift ratio, 2 percent (illustrative)", font_size=22, color=MUTED),
            Text("building storey, H = 3 m:  Δ = 0.06 m", font_size=24, color=BLUE_C),
            Text("bridge pier, H = 10 m:  Δ = 0.20 m", font_size=24, color=ACCENT),
            Text("same P: PΔ is about 3.3 times larger", font_size=24, color=RED_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(eq2, DOWN, buff=0.6)
        self.play(LaggedStart(*[FadeIn(t) for t in tbl], lag_ratio=0.6), run_time=4)
        self.sync()
        self.say("Bridge piers are generally taller than building columns, so P delta effects are "
                 "higher in bridge piers. And remember: after the peak of the backbone curve, P delta "
                 "steepens the fall, bringing collapse closer.")
        self.sync()
        self.clear_all()

    def _d7_principle(self):
        self._numbered(7, "Design principle")
        self.say("Seven, and the most important for this thesis: the design principle. Buildings are "
                 "designed by the strong-column-weak-beam principle. Columns are made stronger than the "
                 "beams that frame into them, so that the damage, the plastic hinges, form in the beams. "
                 "This spreads damage over many locations and gives the building its maximum "
                 "displacement capacity.")
        gl = Line(LEFT * 6, LEFT * 1.4, color=MUTED).shift(DOWN * 2.2)
        cols = VGroup(*[Line(LEFT * x + DOWN * 2.2, LEFT * x + UP * 1.6, color=BLUE_C, stroke_width=7) for x in (5.4, 3.7, 2.0)])
        beams = VGroup(*[Line(LEFT * 5.4 + UP * y, LEFT * 2.0 + UP * y, color=BLUE_C, stroke_width=4) for y in (-0.7, 0.4, 1.6)])
        self.play(Create(gl), Create(cols), Create(beams))
        hs = VGroup(*[Dot(LEFT * x + UP * y, color=RED_C, radius=0.09) for y in (-0.7, 0.4, 1.6) for x in (5.15, 3.95, 3.45, 2.25)])
        self.play(LaggedStart(*[FadeIn(h, scale=2) for h in hs], lag_ratio=0.15), run_time=2.5)
        bt = Text("damage in beams", font_size=22, color=BLUE_C).next_to(gl, DOWN)
        self.play(FadeIn(bt))
        self.sync()

        # bridge hierarchy
        x0 = 2.9
        gl2 = Line(RIGHT * (x0 - 2.2), RIGHT * (x0 + 2.2), color=MUTED).shift(DOWN * 2.2)
        fnd = Rectangle(width=2.2, height=0.5, fill_color="#5c6370", fill_opacity=1, stroke_color=INK).move_to(RIGHT * x0 + DOWN * 2.45)
        col = pier(2.6, 0.5).move_to(RIGHT * x0 + DOWN * 0.9)
        br = Rectangle(width=0.6, height=0.18, fill_color=ACCENT, fill_opacity=1, stroke_width=0).next_to(col, UP, buff=0)
        dk = Rectangle(width=4.0, height=0.35, fill_color=CONCRETE, fill_opacity=0.9, stroke_color=INK).next_to(br, UP, buff=0)
        self.say("In a bridge with simply-supported decks on single-column piers, the deck looks like a "
                 "beam, but it cannot be the place of damage. Moments are not transferred through the "
                 "bearings, so a damaged deck gains nothing. The bearings cannot be allowed to fail "
                 "either, because a failed bearing can let the deck fall off its support: unseating. "
                 "And foundations are never designed to be damaged, because repairing them after an "
                 "earthquake is so difficult.")
        self.play(Create(gl2), FadeIn(fnd), FadeIn(col), FadeIn(br), FadeIn(dk))
        tags = [
            (dk, "deck: elastic", GREEN_C, UP),
            (br, "bearings: elastic\n(no unseating)", GREEN_C, RIGHT),
            (fnd, "foundation: elastic (hard to repair)", GREEN_C, DOWN),
        ]
        tl = VGroup()
        for m, t, c, d in tags:
            lab = Text(t, font_size=19, color=c).next_to(m, d, buff=0.15)
            if d is RIGHT:
                lab.next_to(m, RIGHT, buff=1.0).shift(DOWN * 0.45)
                ar = Arrow(lab.get_left(), m.get_right(), buff=0.05, color=c, stroke_width=2)
                tl.add(ar)
            tl.add(lab)
        for t in tl:
            self.play(FadeIn(t), run_time=0.6)
        self.sync()
        hinge = Ellipse(width=0.95, height=0.6, color=RED_C, stroke_width=5).move_to(col.get_bottom() + UP * 0.3)
        hl = Text("pier: the designed 'fuse'", font_size=22, color=RED_C, weight=BOLD).next_to(hinge, LEFT, buff=0.25)
        self.say("What is left? Only the pier. It is the one component that can provide the "
                 "displacement capacity, and that is relatively easy to retrofit afterwards. So piers "
                 "are designed to sustain damage without collapse. The plastic hinge at the base of the "
                 "pier is the bridge's deliberate fuse. Everything else is protected by making it "
                 "stronger than the fuse.")
        self.play(Create(hinge), FadeIn(hl))
        self.play(Indicate(col, color=RED_C), run_time=1.5)
        self.sync()
        self.why("Why is this so central to the thesis?",
                 ["If all damage is in the pier, the bridge's fate is the pier's fate.",
                  "So the risk of the bridge can be studied through the damage in its pier.",
                  "That is why Chapter 3 is all about quantifying pier damage."],
                 a_say="Because it means that, for this kind of bridge, the bridge's fate is the pier's "
                       "fate. If we can measure how damaged the pier is, we can measure how the bridge "
                       "performs, and from that, its risk. That is why Chapter Three of the thesis is "
                       "entirely about identifying and quantifying damage in R C bridge piers.",
                 width=12.5)
        self.clear_all()
