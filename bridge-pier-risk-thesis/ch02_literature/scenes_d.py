"""Chapter 2, part D: the virtual bridge (2.5 to 2.5.2).

C2S11  How performance is evaluated (Fig 2.27) and which analytical model to use
       (Fig 2.28, plastic hinge length Eq 2.9)
C2S12  Constitutive laws for longitudinal steel, in tension and in compression (Fig 2.29)
C2S13  Constitutive laws for concrete, in tension and in compression, with confinement
       (Figs 2.30 to 2.35)

The material curves are real calculations from common/materials.py (standard forms of
each published model), so they keep the shapes the thesis figures show.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.materials import *  # noqa: E402,F401,F403


def plot_axes(xr, yr, xl, yl, xlab, ylab, size=20):
    """Axes with plain-text labels: x label under the right end, y label above the top."""
    ax = Axes(x_range=xr, y_range=yr, x_length=xl, y_length=yl, axis_config={"color": MUTED}, tips=False)
    labels = VGroup()
    if xlab:  # an empty Text has no points and cannot be aligned, so skip blank labels
        labels.add(Text(xlab, font_size=size, color=MUTED).next_to(ax, DOWN, buff=0.15).align_to(ax, RIGHT))
    if ylab:
        labels.add(Text(ylab, font_size=size, color=MUTED).next_to(ax.y_axis.get_top(), UP, buff=0.12).align_to(ax, LEFT))
    return ax, labels


def curve(ax, xs, ys, color, width=4):
    """Polyline through the finite points that lie inside the axis ranges."""
    (x0, x1), (y0, y1) = ax.x_range[:2], ax.y_range[:2]
    pts = [ax.c2p(x, y) for x, y in zip(xs, ys)
           if np.isfinite(y) and x0 - 1e-12 <= x <= x1 + 1e-12 and y0 - 1e-9 <= y <= y1 + 1e-9]
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)


def sa_target(T, a=0.4, Tc=0.5):
    """Illustrative design spectrum (g): ramp, plateau 2.5a up to Tc, then 2.5a Tc/T."""
    if T < 0.1:
        return a * (1 + 15 * T)
    if T <= Tc:
        return 2.5 * a
    return 2.5 * a * Tc / T


def legend(items, size=20):
    rows = VGroup()
    for name, col in items:
        rows.add(VGroup(Line(ORIGIN, RIGHT * 0.45, color=col, stroke_width=5), Text(name, font_size=size, color=INK)).arrange(RIGHT, buff=0.15))
    return rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12)


# =============================================================================
class C2S11_PerformanceAndModels(LectureScene):
    def construct(self):
        self.section_title("2.5", "Structural performance evaluation",
                           "is the bridge good enough, and how would we even know?")
        self.say("Okay, here's a puzzle for you! You've designed a bridge pier. It looks great on paper. But you can't "
                 "build the real bridge and shake it to pieces just to check. So how do engineers find out how it will "
                 "behave in a big earthquake? We build a virtual bridge, inside a computer, and we shake that instead! "
                 "In this part we build that virtual bridge, piece by piece.")
        self.sync()

        # ---------------- Fig 2.27: two approaches
        self.clear_all()
        hd = self.headline("Two ways to evaluate performance (Figure 2.27)")
        self.play(FadeIn(hd))
        trad = Text("Traditional", font_size=28, color=ACCENT, weight=BOLD).move_to([-3.6, 2.4, 0])
        cont = Text("Contemporary", font_size=28, color=GREEN_C, weight=BOLD).move_to([3.9, 2.4, 0])
        div = DashedLine([1.2, 2.6, 0], [1.2, -3.4, 0], color=MUTED)
        cap = box_label("Capacity\nnonlinear static\nanalysis", BLUE_C, 19).move_to([-5.2, 1.0, 0])
        dem_a = box_label("Demand (a)\nmodified Standard\nspectrum", RED_C, 19).move_to([-1.5, 1.55, 0])
        dem_b = box_label("Demand (b)\nresponse history\nanalysis", RED_C, 19).move_to([-1.5, -0.25, 0])
        perf = box_label("Performance", ACCENT, 22, w=3.0, h=0.8).move_to([-3.3, -2.3, 0])
        a1 = Arrow(cap.get_bottom(), perf.get_top() + LEFT * 0.6, buff=0.1, color=MUTED)
        a2 = Arrow(dem_b.get_bottom(), perf.get_top() + RIGHT * 0.6, buff=0.1, color=MUTED)
        orl = Text("or", font_size=20, color=MUTED).move_to([-1.5, 0.65, 0])
        self.say("There are two broad approaches. The first, the traditional one, works out two things separately. "
                 "The capacity of the bridge: how much it can take. And the demand from the earthquake: how much it "
                 "will be asked to take. Then it compares them.")
        self.play(FadeIn(trad), Create(div))
        self.play(FadeIn(cap), FadeIn(dem_a), FadeIn(orl), FadeIn(dem_b))
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(perf))
        self.sync()
        self.say("Capacity usually comes from nonlinear static analysis, pushing the bridge sideways, monotonically or "
                 "back and forth. For the demand there are two options. Option a: a Standard response spectrum, "
                 "modified for nonlinear behaviour. Option b: nonlinear response history analysis, actually shaking "
                 "the model with real earthquake records. Option a is simple. Option b captures dynamic effects, "
                 "but it is a lot more work.")
        self.play(Indicate(cap), run_time=1.2)
        self.play(Indicate(dem_a), run_time=1.2)
        self.play(Indicate(dem_b), run_time=1.2)
        self.sync()
        nrha = box_label("Nonlinear response\nhistory analysis", RED_C, 20).move_to([3.9, 1.1, 0])
        chk = box_label("Is a performance quantity\nreached? e.g. crushing strain,\nyield curvature of the hinge", GREEN_C, 19).move_to([3.9, -1.4, 0])
        a3 = Arrow(nrha.get_bottom(), chk.get_top(), buff=0.1, color=MUTED)
        self.say("The second approach is the contemporary one, used by FEMA P695 and FEMA P58. Skip the separate "
                 "capacity curve. Shake the model directly, and simply check whether a chosen performance quantity is "
                 "reached. For example, has the concrete reached its crushing strain? Has the hinge section reached "
                 "its yield curvature? Clean and direct!")
        self.play(FadeIn(cont), FadeIn(nrha), GrowArrow(a3), FadeIn(chk))
        self.sync()

        # ---------------- capacity spectrum demo
        self.clear_all()
        hd = self.headline("Option a in action: capacity meets demand")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 3, 0.5], [0, 1.2, 0.2], 6.0, 4.2, "SD (spectral displacement)", "SA (g)")
        VGroup(ax, labs).shift(DOWN * 0.5 + LEFT * 3.0)
        Ts = np.linspace(0.05, 3.0, 300)
        spec_T = [sa_target(T) for T in Ts]
        self.say("Let me show you option a, because it's beautiful. The earthquake demand is a response spectrum: "
                 "spectral acceleration against period. Our pushover capacity curve is base shear against "
                 "displacement. Different axes, different languages! So how can they ever meet?")
        tax, tlabs = plot_axes([0, 3, 0.5], [0, 1.2, 0.2], 6.0, 4.2, "T (s)", "SA (g)")
        VGroup(tax, tlabs).move_to(VGroup(ax, labs))
        tc = curve(tax, Ts, spec_T, RED_C)
        self.play(Create(tax), FadeIn(tlabs), Create(tc), run_time=2)
        self.sync()
        g = 9.81
        sd = [s * g * (T / (2 * np.pi)) ** 2 * 10 for T, s in zip(Ts, spec_T)]   # scaled to fit (x10, in cm/10)
        keep = [i for i, x in enumerate(sd) if x <= 3.0]
        dc = curve(ax, [sd[i] for i in keep], [spec_T[i] for i in keep], RED_C)
        f1 = MathTex(r"SD=\frac{T^2}{4\pi^2}\,SA", font_size=40, color=ACCENT).move_to([3.9, 1.9, 0])
        self.say("Here's the trick. Every period T turns spectral acceleration into spectral displacement through SD "
                 "equals T squared over four pi squared, times SA. Watch the spectrum walk over to the new axes. "
                 "Now short periods sit near the origin and long periods stretch far to the right.")
        self.play(Write(f1))
        self.play(ReplacementTransform(tax, ax), ReplacementTransform(tlabs, labs), ReplacementTransform(tc, dc), run_time=2.5)
        self.sync()
        dd = np.linspace(0, 3, 200)
        capc = [0.55 * pier_backbone(d / 0.5, dy=1.0, vy=1.0, dp=3.0, vp=1.12, dc=6.0, vc=0.85) for d in dd]
        cc = curve(ax, dd, capc, BLUE_C)
        f2 = MathTex(r"SA_{cap}=\frac{V}{M^*g},\quad SD_{cap}=\frac{\Delta}{\Gamma}", font_size=32, color=BLUE_C).next_to(f1, DOWN, buff=0.45)
        self.say("And the pushover curve is converted too: base shear divided by the effective modal mass gives an "
                 "acceleration, and roof displacement divided by the participation factor gives a displacement. "
                 "Same language now!")
        self.play(Write(f2), Create(cc), run_time=2)
        self.sync()
        # intersection
        k = int(np.argmin([abs(np.interp(x, sd, spec_T) - c) for x, c in zip(dd[20:], capc[20:])])) + 20
        pp = Dot(ax.c2p(dd[k], capc[k]), color=ACCENT, radius=0.11)
        ppl = Text("performance point", font_size=22, color=ACCENT).next_to(pp, UR, buff=0.15)
        self.say("And where they cross is the performance point: the displacement the bridge is expected to reach in "
                 "that earthquake. Read off the damage there, and you have your answer.")
        self.play(FadeIn(pp, scale=2), FadeIn(ppl))
        self.play(Flash(pp, color=ACCENT))
        self.sync()
        meths = VGroup(Text("Capacity Spectrum Method (ATC 40, 1996)", font_size=21),
                       Text("Target Displacement Method (EN 1998-1, 2004)", font_size=21),
                       Text("Equivalent Linearization (FEMA 440, 2005)", font_size=21)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        meths.scale_to_fit_width(5.4).next_to(f2, DOWN, buff=0.6).set_x(3.9)
        self.say("Three well-known methods make this efficient while keeping it simple: the capacity spectrum method "
                 "of ATC 40, the target displacement method of Eurocode 8, and the equivalent linearization method of "
                 "FEMA 440. They differ in how they reduce the elastic spectrum for the extra damping and ductility "
                 "of a yielding bridge.")
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in meths], lag_ratio=0.4))
        self.sync()
        self.why("Why bother converting both curves?",
                 ["capacity speaks force and displacement; the spectrum speaks acceleration and period",
                  "SD = T²SA/4π² turns each period into a straight line through the origin",
                  "on common axes, 'capacity equals demand' becomes a single crossing point"],
                 a_say="Because they literally speak different languages. Capacity is force and displacement; the "
                       "spectrum is acceleration and period. The conversion puts each period on a straight line "
                       "through the origin, so a demand and a capacity can finally sit on the same graph. Then "
                       "'capacity equals demand' is just a crossing point. Neat, right?")
        self.say("But wait. Both approaches need something first: a model of the bridge that behaves realistically "
                 "when it goes nonlinear. And then, laws that tell each material how to behave. So, which model?")
        self.sync()

        # ---------------- 2.5.1 analytical models
        self.clear_all()
        self.set_corner("2.5.1  Analytical model")
        hd = self.headline("2.5.1  Five ways to model a plastic hinge (Figure 2.28)")
        self.play(FadeIn(hd))
        self.say("The thesis focuses on relatively slender piers, the common kind in bridges, with enough shear "
                 "capacity, which capacity design from section two point one guarantees. Such a pier bends; it doesn't "
                 "fail in shear. So it can be modelled as a one-dimensional frame element, a line with section "
                 "properties, plus hinge properties where it yields. Or, for more accuracy, as a full finite element "
                 "model, at a much higher cost.")
        xs = [-5.2, -2.6, 0.0, 2.6, 5.2]
        models = VGroup()
        for i, x in enumerate(xs):
            base = np.array([x, -1.5, 0])
            gnd = Line(base + LEFT * 0.6, base + RIGHT * 0.6, color=MUTED)
            hatch = VGroup(*[Line(base + RIGHT * (-0.5 + 0.2 * j), base + RIGHT * (-0.62 + 0.2 * j) + DOWN * 0.15, color=MUTED, stroke_width=1.5) for j in range(6)])
            if i == 4:
                col = VGroup()
                for r in range(10):
                    for c in range(3):
                        col.add(Rectangle(width=0.18, height=0.33, stroke_color=BLUE_C, stroke_width=1, fill_opacity=0.1, fill_color=BLUE_C).move_to(base + np.array([-0.18 + 0.18 * c, 0.165 + 0.33 * r, 0])))
            else:
                col = Line(base, base + UP * 3.3, color=INK, stroke_width=4)
            extra = VGroup()
            if i == 0:
                extra.add(Dot(base + UP * 0.05, color=RED_C, radius=0.11))
            elif i == 1:
                extra.add(ParametricFunction(lambda t, b=base: b + np.array([0.12 * np.sin(t), 0.06 + t / 40, 0]), t_range=[0, 6 * np.pi], color=RED_C, stroke_width=3))
            elif i == 2:
                extra.add(Rectangle(width=0.22, height=0.8, fill_color=RED_C, fill_opacity=0.6, stroke_width=0).move_to(base + UP * 0.4))
            elif i == 3:
                for j in range(4):
                    sl = VGroup(*[Square(0.07, stroke_width=0.8, stroke_color=RED_C, fill_color=RED_C, fill_opacity=0.5).move_to(base + np.array([-0.18 + 0.09 * a, 0.1 + 0.22 * j, 0])) for a in range(5)])
                    extra.add(sl)
            lab = Text("(" + "abcde"[i] + ")", font_size=22, color=ACCENT).next_to(base, DOWN, buff=0.35)
            nm = Text(["zero-length\nhinge", "rotational\nspring", "finite-length\nhinge", "fibre-section\nhinge", "finite\nelements"][i], font_size=18, color=INK).next_to(lab, DOWN, buff=0.12)
            models.add(VGroup(gnd, hatch, col, extra, lab, nm))
        for m in models:
            self.play(FadeIn(m, shift=UP * 0.2), run_time=0.6)
        self.sync()
        lum = BraceBetweenPoints([-5.9, 2.0, 0], [-1.9, 2.0, 0], UP, color=ACCENT)
        luml = Text("lumped plastic hinge", font_size=20, color=ACCENT).next_to(lum, UP, buff=0.08)
        dis = BraceBetweenPoints([-0.7, 2.0, 0], [3.3, 2.0, 0], UP, color=GREEN_C)
        disl = Text("distributed plastic hinge", font_size=20, color=GREEN_C).next_to(dis, UP, buff=0.08)
        self.say("Models a and b are lumped plastic hinge models. All the plasticity is squeezed into one point at the "
                 "end of the element: a zero-length segment in a, or a rotational spring in b. Both need a member-level "
                 "law: moment against rotation.")
        self.play(GrowFromCenter(lum), FadeIn(luml))
        self.play(Indicate(models[0][3]), Indicate(models[1][3]))
        self.sync()
        self.say("Models c and d are distributed plastic hinge models. In c, a finite-length nonlinear element sits at "
                 "the end, and it needs a section-level law: moment against curvature. In d, the hinge region is "
                 "sliced into fibre cross-sections at regular intervals, and every little fibre gets a material-level "
                 "law: stress against strain. Then e, a full three-dimensional finite element model, also needs "
                 "material laws. From a to e, the rigour and the accuracy both go up.")
        self.play(GrowFromCenter(dis), FadeIn(disl))
        self.play(Indicate(models[2][3]), Indicate(models[3][3]), Indicate(models[4][2]))
        laws = VGroup(*[Text(t, font_size=18, color=PURPLE_C).move_to([x, -3.2, 0]) for t, x in
                        [("M–θ", -5.2), ("M–θ", -2.6), ("M–φ", 0.0), ("σ–ε", 2.6), ("σ–ε", 5.2)]])
        self.play(FadeIn(laws))
        self.sync()
        self.why("Why not always use the full finite element model?",
                 ["risk needs thousands of nonlinear analyses: many records, many intensities",
                  "a 3D mesh of a pier is slow, and much harder to build and check",
                  "a fibre model keeps the material physics at a fraction of the cost"],
                 a_say="Because of numbers! Remember, risk needs the bridge shaken by many records at many intensity "
                       "levels. That's thousands of nonlinear analyses. A full 3D mesh of a pier is slow, and much "
                       "harder to build and check. A fibre model keeps the material physics at a tiny fraction of the "
                       "cost. That's the sweet spot, and you'll see the thesis use it.")
        self.sync()

        # ---------------- plastic hinge length, Eq 2.9
        self.clear_all()
        hd = self.headline("How long is a plastic hinge?  Three mechanisms")
        self.play(FadeIn(hd))
        self.say("If plasticity spreads over a length, the next question is obvious: how long is it? Many expressions "
                 "exist, from Priestley and Park in 1987 to Bae and Bayrak in 2008. Over the years, researchers "
                 "realised that a hinge grows from three separate mechanisms. Let's meet them one by one.")
        # mechanism 1: moment gradient
        base = np.array([-4.6, -2.8, 0])
        col = Rectangle(width=0.6, height=4.2, fill_color=CONCRETE, fill_opacity=0.8, stroke_color=INK).move_to(base + UP * 2.1)
        F = Arrow(base + UP * 4.0 + LEFT * 1.4, base + UP * 4.0 + LEFT * 0.32, buff=0, color=RED_C)
        Hb = BraceBetweenPoints(base + LEFT * 0.6, base + LEFT * 0.6 + UP * 4.2, LEFT, color=MUTED)
        Hl = MathTex("H", font_size=30, color=MUTED).next_to(Hb, LEFT, buff=0.1)
        mdia = Polygon(base + RIGHT * 0.5, base + RIGHT * 2.6, base + RIGHT * 0.5 + UP * 4.2, fill_color=BLUE_C, fill_opacity=0.3, stroke_color=BLUE_C)
        my = DashedLine(base + RIGHT * (0.5 + 2.1 * 0.8), base + RIGHT * (0.5 + 2.1 * 0.8) + UP * 4.2, color=ACCENT)
        myl = MathTex("M_y", font_size=28, color=ACCENT).next_to(my, UP, buff=0.05)
        spread = Polygon(base + RIGHT * 0.5, base + RIGHT * 2.6, base + RIGHT * 2.18 + UP * 0.84, base + RIGHT * 0.5 + UP * 0.84, fill_color=RED_C, fill_opacity=0.6, stroke_width=0)
        t1 = Text("1  Moment gradient", font_size=24, color=ACCENT, weight=BOLD).move_to([2.2, 2.0, 0])
        d1 = para("Moment grows from zero at the top to its peak at the base. Every part where M > My is yielding. A taller "
                  "pier (longer shear span) and more axial load give a longer yielding zone.", 20, width=6.2).next_to(t1, DOWN, buff=0.2).align_to(t1, LEFT)
        self.say("Mechanism one, the moment gradient. Push the top of a cantilever pier sideways. The bending moment is "
                 "zero at the top and grows linearly to its biggest value at the base.")
        self.play(FadeIn(col), GrowArrow(F), GrowFromCenter(Hb), FadeIn(Hl))
        self.play(DrawBorderThenFill(mdia))
        self.sync()
        self.say("Now draw the yield moment. Everywhere the moment exceeds it, the steel has yielded. That red zone is "
                 "the spread of plasticity! A longer shear span, so a taller pier, and a higher compressive axial "
                 "load both make that zone longer.")
        self.play(Create(my), FadeIn(myl))
        self.play(FadeIn(spread), FadeIn(t1), FadeIn(d1))
        self.sync()
        self.clear_all()
        hd = self.headline("Mechanisms 2 and 3: tension shift, strain penetration")
        self.play(FadeIn(hd))
        base = np.array([-4.2, -2.6, 0])
        col = Rectangle(width=1.6, height=3.8, fill_color=CONCRETE, fill_opacity=0.6, stroke_color=INK).move_to(base + UP * 1.9)
        cracks = VGroup(*[Line(base + np.array([0.8, 0.3 + 0.45 * i, 0]), base + np.array([-0.5, 1.0 + 0.45 * i, 0]), color=RED_C, stroke_width=3) for i in range(4)])
        db = BraceBetweenPoints(base + UP * 4.0 + LEFT * 0.8, base + UP * 4.0 + RIGHT * 0.8, UP, color=MUTED)
        dl = MathTex("d", font_size=30, color=MUTED).next_to(db, UP, buff=0.05)
        t2 = Text("2  Tension shift", font_size=24, color=ACCENT, weight=BOLD).move_to([2.0, 2.0, 0])
        d2 = para("Diagonal cracks tie the steel force at one level to the moment about d/2 lower. Deeper sections "
                  "shift from pure bending towards shear, so plasticity spreads further.", 20, width=6.4).next_to(t2, DOWN, buff=0.2).align_to(t2, LEFT)
        self.say("Mechanism two, tension shift. In a deep section, cracks run diagonally, not flat. So the force in the "
                 "tension steel at one level is set by the moment a bit further down. As the depth d grows, the "
                 "deformation shifts from mainly flexural towards shear, and the plasticity spreads further up.")
        self.play(FadeIn(col), GrowFromCenter(db), FadeIn(dl))
        self.play(LaggedStart(*[Create(c) for c in cracks], lag_ratio=0.3), FadeIn(t2), FadeIn(d2))
        self.sync()
        foot = Rectangle(width=4.0, height=1.2, fill_color=MUTED, fill_opacity=0.35, stroke_color=INK).move_to(base + DOWN * 0.6 + RIGHT * 0.2)
        bar = Line(base + np.array([0.55, 3.7, 0]), base + np.array([0.55, -1.0, 0]), color=GREEN_C, stroke_width=6)
        slip = Arrow(base + np.array([1.2, -0.2, 0]), base + np.array([1.2, 0.5, 0]), buff=0, color=GREEN_C, stroke_width=4)
        t3 = Text("3  Strain penetration", font_size=24, color=ACCENT, weight=BOLD).move_to([2.25, -0.6, 0])
        d3 = para("The bar keeps straining inside the footing as force passes into the concrete, until it slips. "
                  "A thicker bar needs a longer anchorage, so this part grows with the bar diameter.", 20, width=6.4).next_to(t3, DOWN, buff=0.2).align_to(t3, LEFT)
        self.say("Mechanism three, strain penetration. The longitudinal bar doesn't stop straining at the top of the "
                 "footing. It keeps going inside, passing its force gradually into the surrounding concrete, until it "
                 "slips. A thicker bar has more force to pass, so it penetrates further. The rotation from that slip "
                 "looks like extra hinge length.")
        self.play(FadeIn(foot), Create(bar))
        self.play(GrowArrow(slip), FadeIn(t3), FadeIn(d3))
        self.play(bar.animate.shift(UP * 0.12), run_time=0.6)
        self.play(bar.animate.shift(DOWN * 0.12), run_time=0.6)
        self.sync()
        self.clear_all()
        hd = self.headline("Equation 2.9: plastic hinge length")
        self.play(FadeIn(hd))
        e29 = MathTex(r"L_p", r"=", r"\alpha_1\left(\frac{P}{P_c}\right)H", r"+", r"\alpha_2\, d", r"+", r"\alpha_3\,\phi_L", r"+", r"\alpha_4", font_size=54).shift(UP * 0.9)
        b1 = Brace(e29[2], DOWN, color=BLUE_C)
        b1l = Text("moment gradient", font_size=22, color=BLUE_C).next_to(b1, DOWN, buff=0.1)
        b2 = Brace(e29[4], DOWN, color=RED_C)
        b2l = Text("tension shift", font_size=22, color=RED_C).next_to(b2, DOWN, buff=0.55)
        b3 = Brace(e29[6], DOWN, color=GREEN_C)
        b3l = Text("strain penetration", font_size=22, color=GREEN_C).next_to(b3, DOWN, buff=0.1).shift(RIGHT * 0.3)
        self.say("Put the three together and you get the form of equation two point nine. The hinge length L p equals "
                 "alpha one times the axial load ratio P over P c times the height H, the moment gradient part. Plus "
                 "alpha two times d, the tension shift part. Plus alpha three times phi L, the bar diameter, for strain "
                 "penetration. Plus a constant, alpha four.")
        self.play(Write(e29), run_time=2.5)
        self.play(GrowFromCenter(b1), FadeIn(b1l))
        self.play(GrowFromCenter(b2), FadeIn(b2l))
        self.play(GrowFromCenter(b3), FadeIn(b3l))
        self.sync()
        wl = VGroup(MathTex(r"H:\ \text{pier height}", font_size=28), MathTex(r"P:\ \text{axial load on top of the pier}", font_size=28),
                    MathTex(r"P_c:\ \text{axial capacity, gross section } A_g", font_size=28), MathTex(r"d:\ \text{largest cross-section dimension}", font_size=28),
                    MathTex(r"\phi_L:\ \text{longitudinal bar diameter}", font_size=28)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.5)
        self.say("Here P is the axial load on top, P c the axial capacity of the gross cross-section, d the largest "
                 "cross-section dimension, and phi L the diameter of a longitudinal bar. The alphas are statistical "
                 "coefficients that Ning and Li fitted in 2016 to a large number of past experiments.")
        self.play(FadeIn(wl, shift=UP * 0.2))
        self.sync()
        self.why("Why do bridge piers need distributed hinges?",
                 ["bridge piers are much bigger than building columns",
                  "so plasticity spreads a long way up the pier, gradually",
                  "a lumped hinge squeezes it into one point and misses that spread"],
                 a_say="Because bridge piers are big, much bigger than building columns. In a big pier, plasticity "
                       "spreads a long way up, gradually. A lumped hinge squeezes all of that into one point and "
                       "misses it. A distributed hinge follows the spread. And of the two distributed options, the "
                       "fibre model is the one the thesis picks, which means we now need material laws for every "
                       "fibre.")
        self.recap(["Traditional: capacity (pushover) vs demand (spectrum or response history)",
                    "Contemporary: response history directly, check a performance quantity",
                    "Hinge models: lumped (a, b), distributed (c, d), full FE (e)",
                    "Eq 2.9: Lp from moment gradient + tension shift + strain penetration",
                    "Big piers: distributed fibre hinges, so we need stress-strain laws"],
                   "Quick recap! Two ways to evaluate: capacity against demand, or shake directly and check. Five ways "
                   "to model a hinge, from a single point to a full mesh. A hinge grows from three mechanisms. And big "
                   "bridge piers want fibre hinges. Which raises the next question: how does each fibre behave? "
                   "Steel first!")


# =============================================================================
class C2S12_SteelLaws(LectureScene):
    def construct(self):
        self.section_title("2.5.2", "Constitutive laws: steel", "how does a reinforcing bar behave, pulled, pushed, and pulled again?")
        self.say("Steel and concrete are like two characters in a film. Very different personalities! Steel is the "
                 "dependable one: strong in tension, stretchy, forgiving. Concrete is tough in compression but cracks "
                 "the moment you pull it. And our pier needs both to cooperate. Let's start with steel.")
        self.sync()
        self.clear_all()
        hd = self.headline("A fibre section: every fibre needs a law")
        self.play(FadeIn(hd))
        sec = VGroup()
        n = 10
        for i in range(n):
            for j in range(n):
                cover = i in (0, n - 1) or j in (0, n - 1)
                sec.add(Square(0.38, stroke_width=1, stroke_color=MUTED, fill_color=CONCRETE if cover else BLUE_C, fill_opacity=0.25 if cover else 0.45).move_to([-4.0 + 0.38 * i - 1.71, 1.71 - 0.38 * j - 0.4, 0]))
        bars = VGroup(*[Dot([x, y, 0], color=ACCENT, radius=0.07) for x in np.linspace(-5.33, -2.67, 6) for y in (1.0, -1.8)]
                      + [Dot([x, y, 0], color=ACCENT, radius=0.07) for x in (-5.33, -2.67) for y in np.linspace(-1.24, 0.44, 4)])
        lab = VGroup(legend([("cover concrete (unconfined)", CONCRETE), ("core concrete (confined)", BLUE_C), ("longitudinal steel", ACCENT)], 20)).move_to([3.2, 1.0, 0])
        four = VGroup(Text("1  steel in tension", font_size=22), Text("2  steel in compression (buckling!)", font_size=22),
                      Text("3  concrete in tension", font_size=22), Text("4  concrete in compression (confinement!)", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.2, -1.6, 0])
        self.say("Here's a pier cross-section, chopped into fibres. The outer ring is cover concrete, unconfined. The "
                 "inside is the core, squeezed by the hoops, so confined. And the dots are the longitudinal bars. "
                 "Each fibre needs a stress-strain law.")
        self.play(LaggedStart(*[FadeIn(s) for s in sec], lag_ratio=0.005), run_time=2)
        self.play(FadeIn(bars), FadeIn(lab))
        self.sync()
        self.say("And here's the twist: both materials behave differently in compression and in tension. Steel, because "
                 "a bar in compression can buckle. Concrete, because in compression it depends on the confinement from "
                 "the hoops. So we need four laws. Let's go!")
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in four], lag_ratio=0.3))
        self.sync()

        # ---- Ramberg-Osgood
        self.clear_all()
        self.set_corner("2.5.2.1  Longitudinal reinforcement in tension")
        hd = self.headline("Ramberg-Osgood (1943): one smooth power law")
        self.play(FadeIn(hd))
        ro = MathTex(r"\varepsilon=\frac{\sigma}{E_s}+0.002\left(\frac{\sigma}{f_y}\right)^{n}", font_size=44).move_to([4.0, 0.9, 0])
        ax, labs = plot_axes([0, 0.02, 0.005], [0, 600, 100], 6.2, 4.2, "strain", "stress (MPa)")
        VGroup(ax, labs).shift(LEFT * 2.6 + DOWN * 0.5)
        self.say("Three classic laws are widely used for steel in tension. First, Ramberg and Osgood, 1943. Strain equals "
                 "the elastic part, sigma over E, plus a plastic part that grows as a power of the stress. That single "
                 "smooth expression bends gracefully from elastic to plastic.")
        self.play(Create(ax), FadeIn(labs), Write(ro))
        sig = np.linspace(0, 560, 300)
        cols = [MUTED, BLUE_C, ACCENT]
        crvs = VGroup()
        for nn, c in zip((5, 10, 25), cols):
            crvs.add(curve(ax, ramberg_osgood_strain(sig, n=nn), sig, c))
        lg = legend([("n = 5", MUTED), ("n = 10", BLUE_C), ("n = 25", ACCENT)]).next_to(ro, DOWN, buff=0.6)
        self.play(LaggedStart(*[Create(c) for c in crvs], lag_ratio=0.4), FadeIn(lg), run_time=3)
        self.sync()
        self.say("The exponent n sets how sharp the knee is. Small n, a lazy, rounded yield. Big n, an almost sharp "
                 "corner. It's simple and fast, so it's ideal for monotonic loading, the kind you use in a pushover. "
                 "The original model had no cyclic rules; those were added later, in 1967 and 1981.")
        self.play(Indicate(crvs[2]))
        self.sync()

        # ---- Bauschinger + Menegotto-Pinto
        self.clear_all()
        hd = self.headline("Menegotto-Pinto (1973): built for load reversals")
        self.play(FadeIn(hd))
        self.say("But an earthquake doesn't pull once. It pulls, pushes, pulls, pushes. And here's something weird "
                 "about steel. Pull a bar past yield, then reverse the load. It doesn't stay elastic until minus f y. "
                 "It starts yielding much earlier, with a rounded curve. That's the Bauschinger effect. Why does that "
                 "happen?")
        self.sync()
        self.why("Why does steel yield early after a reversal?",
                 ["yielding moves dislocations inside the metal grains and piles them up",
                  "the piled-up dislocations leave back-stresses in the grains",
                  "on reversal those back-stresses help the load, so yielding starts sooner"],
                 a_say="Because yielding leaves a memory inside the metal. Plastic flow moves tiny defects, "
                       "dislocations, and piles them up against grain boundaries. Those pile-ups leave back-stresses "
                       "behind. When you reverse the load, the back-stresses push in the same direction as your load, "
                       "so yielding starts sooner and more gently. A good cyclic law has to capture that rounding.",
                 dim=False)
        self.clear_all()
        hd = self.headline("Menegotto-Pinto: the curve after each reversal")
        self.play(FadeIn(hd))
        mp1 = MathTex(r"\sigma^*=b\,\varepsilon^*+\frac{(1-b)\,\varepsilon^*}{\left(1+|\varepsilon^*|^{R}\right)^{1/R}}", font_size=40)
        mp2 = MathTex(r"\varepsilon^*=\frac{\varepsilon-\varepsilon_r}{\varepsilon_0-\varepsilon_r},\quad \sigma^*=\frac{\sigma-\sigma_r}{\sigma_0-\sigma_r}", font_size=34)
        mp3 = MathTex(r"R=R_0-\frac{a_1\,\xi}{a_2+\xi}", font_size=36)
        mpg = VGroup(mp1, mp2, mp3).arrange(DOWN, buff=0.35).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        ax, labs = plot_axes([-7, 7, 2], [-1.3, 1.3, 0.5], 6.2, 4.6, "strain / yield strain", "stress / fy")
        VGroup(ax, labs).shift(LEFT * 3.2 + DOWN * 0.4)
        self.say("The Menegotto-Pinto model, 1973, handles this. Between two reversals, the curve runs from the "
                 "reversal point, epsilon r and sigma r, towards the point where two straight lines meet: the elastic "
                 "line and the hardening line. In normalised form, sigma star equals b epsilon star, plus one minus b "
                 "epsilon star over one plus epsilon star to the R, all to the power one over R. b is the hardening "
                 "ratio, and R controls how round the corner is.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Write(mp1), FadeIn(mp2))
        self.sync()
        e = strain_history((2, 4, 6), n=140)
        s = menegotto_pinto(e, b=0.02)
        loop = curve(ax, e, s, BLUE_C, 3)
        self.say("Here's the magic: R shrinks as the plastic excursion xi grows, so each new loop is rounder. That's "
                 "the Bauschinger effect, built in. The model also has an isotropic hardening rule, and a memory rule "
                 "that keeps it numerically stable when the loading is messy. Watch a bar go through three growing "
                 "cycles.")
        self.play(Write(mp3))
        self.play(Create(loop), run_time=7, rate_func=linear)
        self.sync()
        self.say("That's why it's so popular for reinforced concrete members under complicated histories with lots of "
                 "load reversals. Like, say, an earthquake!")
        self.sync()

        # ---- Dodd-Restrepo and comparison
        self.clear_all()
        hd = self.headline("Dodd-Restrepo (1995), and the three side by side (Figure 2.29)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([-7, 7, 2], [-1.3, 1.3, 0.5], 7.0, 4.6, "strain / yield strain", "stress / fy")
        VGroup(ax, labs).shift(LEFT * 2.4 + DOWN * 0.4)
        ro_sig = np.linspace(0, 1.17, 400)
        ro_e = ro_sig + 0.8 * ro_sig ** 12          # Ramberg-Osgood in normalised units
        ro_s = ro_sig[ro_e <= 6.0]
        ro_e = ro_e[ro_e <= 6.0]
        c_ro = curve(ax, ro_e, ro_s, MUTED)
        c_mp = curve(ax, e, s, BLUE_C, 3)
        c_dr = curve(ax, e, menegotto_pinto(e, b=0.02, unload_soft=0.35), ACCENT, 3)
        lg = legend([("Ramberg-Osgood (monotonic)", MUTED), ("Menegotto-Pinto", BLUE_C), ("Dodd-Restrepo (softer unloading)", ACCENT)], 19).to_edge(RIGHT, buff=0.3).shift(UP * 1.4)
        self.say("The third model, Dodd and Restrepo, 1995, goes further. It lets the unloading stiffness drop as "
                 "plastic strain builds up, and it links the ultimate tensile strain to how much the bar was "
                 "compressed before. Perfect for low-cycle fatigue, where a bar fails after a few big cycles. The "
                 "price? Eight calibration parameters, and more computing.")
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(c_ro), Create(c_mp), run_time=3)
        self.play(Create(c_dr), FadeIn(lg), run_time=3)
        self.sync()
        tb = table([["Model", "Best for", "Catch"],
                    ["Ramberg-Osgood", "monotonic, pushover", "no cyclic rules (original)"],
                    ["Menegotto-Pinto", "cyclic, many reversals", "no buckling"],
                    ["Dodd-Restrepo", "low-cycle fatigue", "8 parameters, slower"]], col_w=[2.8, 3.2, 3.6], size=19).to_edge(DOWN, buff=0.3).shift(RIGHT * 2.2)
        self.say("So, pick the law for the job. Ramberg-Osgood for a quick monotonic pushover. Menegotto-Pinto for "
                 "realistic cycles. Dodd-Restrepo when fatigue matters. The choice depends on how much detail you need.")
        self.play(VGroup(ax, labs, c_ro, c_mp, c_dr).animate.scale(0.75).to_corner(UL, buff=0.6).shift(DOWN * 0.6), lg.animate.scale(0.9).to_corner(UR, buff=0.4).shift(DOWN * 1.0))
        self.play(FadeIn(tb))
        self.sync()
        self.why("Notice anything about all three loops?",
                 ["they are symmetric: the same in tension and in compression",
                  "none of them knows that a bar in compression can buckle",
                  "once the cover spalls, a real bar bends out between the hoops"],
                 q_say="Now look closely at all three loops. Notice anything? Here's a hint: compare the top half with the bottom half.",
                 a_say="They're perfectly symmetric! Same in tension, same in compression. None of these laws knows that "
                       "a bar in compression can buckle. And in a real pier, once the cover concrete spalls off, the "
                       "bar has nothing holding it between the hoops, and it bends out sideways. Spooky, and "
                       "important.")

        # ---- compression and buckling
        self.clear_all()
        self.set_corner("2.5.2.2  Longitudinal reinforcement in compression")
        hd = self.headline("2.5.2.2  Steel in compression: buckling")
        self.play(FadeIn(hd))
        hoops = VGroup(*[Line([-5.0, y, 0], [-3.4, y, 0], color=MUTED, stroke_width=5) for y in (-2.2, -0.2, 1.8)])
        barA = Line([-4.2, -2.6, 0], [-4.2, 2.2, 0], color=ACCENT, stroke_width=8)
        barB = VMobject(stroke_color=ACCENT, stroke_width=8).set_points_smoothly([[-4.2, -2.6, 0], [-4.2, -2.2, 0], [-3.85, -1.2, 0], [-4.2, -0.2, 0], [-3.85, 0.8, 0], [-4.2, 1.8, 0], [-4.2, 2.2, 0]])
        pa = Arrow([-4.2, 3.2, 0], [-4.2, 2.3, 0], buff=0, color=RED_C)
        pb = Arrow([-4.2, -3.5, 0], [-4.2, -2.7, 0], buff=0, color=RED_C)
        sl = BraceBetweenPoints([-3.3, -0.2, 0], [-3.3, 1.8, 0], RIGHT, color=MUTED)
        sll = MathTex("s", font_size=30, color=MUTED).next_to(sl, RIGHT, buff=0.1)
        self.say("Push on a bar that's restrained only at the hoops, spaced s apart, and at some point it bows out between "
                 "them. Buckling! Its stress drops, and on the next pull it has to straighten out first. So in "
                 "compression the curve looks completely different from tension.")
        self.play(FadeIn(hoops), Create(barA), GrowArrow(pa), GrowArrow(pb), GrowFromCenter(sl), FadeIn(sll))
        self.play(Transform(barA, barB), run_time=2)
        self.sync()
        ex = box_label("Explicit approach\nPapia et al. 1988, Russo 1988\nbuckling stress or strain from the\nsection geometry, given as input", BLUE_C, 19).move_to([1.8, 1.3, 0])
        im = box_label("Implicit approach\nMonti-Nuti 1992, Chang-Mander 1994,\nSuda 1996, Pantazopoulou 1998,\nDhakal-Maekawa 2002: asymmetric curves", GREEN_C, 19).move_to([1.8, -1.3, 0])
        self.say("Classically there are two ways to include it. The explicit approach, like Papia and co-workers, or "
                 "Russo, both 1988, works out the buckling stress or strain separately, from the geometry of the "
                 "section, and feeds it to the analysis. So you can say exactly when the bar buckled.")
        self.play(FadeIn(ex, shift=LEFT * 0.2))
        self.sync()
        self.say("The implicit approach builds buckling right into the cyclic curve, which becomes asymmetric. Monti "
                 "and Nuti, Chang and Mander, Suda, Pantazopoulou, and Dhakal and Maekawa all went this way. It's more "
                 "realistic, but there's no single number that says 'buckled here'.")
        self.play(FadeIn(im, shift=LEFT * 0.2))
        self.sync()
        self.clear_all()
        hd = self.headline("Symmetric versus asymmetric (implicit buckling)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([-8, 8, 2], [-1.3, 1.3, 0.5], 7.0, 4.4, "strain / yield strain", "stress / fy")
        VGroup(ax, labs).shift(LEFT * 2.3 + DOWN * 0.4)
        et = np.linspace(0, 8, 200)
        st = [min(1 + 0.02 * (x - 1), x) for x in et]
        ec = np.linspace(0, -8, 200)
        sc_sym = [-min(1 + 0.02 * (-x - 1), -x) for x in ec]
        sc_buck = [-(-x) if -x < 1 else -(1.0 if -x < 2.5 else max(0.25, 1 - 0.75 * (-x - 2.5) / 5.5)) for x in ec]
        self.play(Create(ax), FadeIn(labs))
        self.play(Create(curve(ax, et, st, BLUE_C)), Create(curve(ax, ec, sc_sym, BLUE_C)), run_time=2)
        cb = curve(ax, ec, sc_buck, RED_C)
        bl = Text("with buckling:\nstress falls away", font_size=20, color=RED_C).move_to(ax.c2p(-4.5, 0.6))
        self.say("Here's the difference on one graph. In blue, a symmetric law. In red, an implicit buckling law: after "
                 "a little plateau, the compressive stress falls away as the bar bows out.")
        self.play(Create(cb), FadeIn(bl), run_time=2.5)
        self.sync()
        self.why("So which approach should we use?",
                 ["explicit: gives the moment of buckling, but the curve ignores it",
                  "implicit: the curve is realistic, but buckling has no clear marker",
                  "best of both: flag buckling explicitly, use the implicit law in the analysis"],
                 a_say="Why choose? The explicit approach tells you when buckling happens, but its curve ignores it. "
                       "The implicit approach has a realistic curve, but no clear marker. So the efficient strategy "
                       "is to use both: get the buckling stress or strain from an explicit model, and use the implicit "
                       "model as the law in the analysis. Keep this in mind, because buckling becomes one of the "
                       "damage states later on!")
        self.recap(["Fibre sections need four laws: steel and concrete, tension and compression",
                    "Ramberg-Osgood: smooth power law, monotonic",
                    "Menegotto-Pinto: rounded reversals (Bauschinger), widely used",
                    "Dodd-Restrepo: softer unloading, low-cycle fatigue, 8 parameters",
                    "Buckling: explicit to flag it, implicit to shape the curve"],
                   "Quick recap! Each fibre needs a law, four in total. For steel in tension: Ramberg-Osgood, "
                   "Menegotto-Pinto and Dodd-Restrepo, from simple to sophisticated. And in compression, the bar can "
                   "buckle, so we flag it explicitly and shape the curve implicitly. Next up, concrete, the dramatic "
                   "one!")


# =============================================================================
class C2S13_ConcreteLaws(LectureScene):
    def construct(self):
        self.section_title("2.5.2", "Constitutive laws: concrete", "cracks in tension, and why hoops make it stronger")
        self.say("Concrete! Amazing in compression, and almost hopeless in tension: it cracks at roughly a tenth of its "
                 "compressive strength. So surely we can ignore the tension part? Nope! That tiny bit of tension "
                 "changes how stiff a pier is, and so how it moves in an earthquake. Let's see how.")
        self.sync()
        self.clear_all()
        self.set_corner("2.5.2.3  Concrete in tension")
        hd = self.headline("2.5.2.3  Four laws for concrete in tension, M40 (Figure 2.30)")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 0.0018, 0.0003], [0, 5, 1], 6.6, 4.2, "strain", "tensile stress (MPa)")
        VGroup(ax, labs).shift(LEFT * 2.6 + DOWN * 0.5)
        eps = np.linspace(0, 0.0018, 400)
        kinds = [("Brittle", RED_C), ("Linear", GREEN_C), ("Hordijk", BLUE_C), ("Reinhardt", ACCENT)]
        self.say("Two widely accepted models describe concrete in tension: Hordijk, and Reinhardt, from the 1980s. "
                 "Tension doesn't care about confinement, so the same law serves cover and core. Because there are so "
                 "few models, the thesis adds two simple extremes to compare with: a brittle one and a linear one.")
        self.play(Create(ax), FadeIn(labs))
        up = curve(ax, eps[eps <= 1.5e-4], tension_law(eps[eps <= 1.5e-4], "Linear"), INK)
        self.play(Create(up))
        self.sync()
        self.say("All four rise in a straight line to the tensile strength, with the same slope as in compression. "
                 "After the peak, they part ways. Brittle: a sudden drop to zero. Linear: a straight line down to an "
                 "ultimate tensile strain. Hordijk and Reinhardt: smooth, curved descents in between.")
        crv = VGroup(*[curve(ax, eps, tension_law(eps, k), c, 3) for k, c in kinds])
        lg = legend(kinds).to_edge(RIGHT, buff=1.0).shift(UP * 0.6)
        self.play(LaggedStart(*[Create(c) for c in crv], lag_ratio=0.5), FadeIn(lg), run_time=4)
        self.sync()

        # ---- moment curvature of a 2 m pier
        self.clear_all()
        hd = self.headline("Does it matter? A 2 m x 2 m pier section (Figure 2.31)")
        self.play(FadeIn(hd))
        phis, Ms = {}, {}
        for k, _ in kinds:
            p, M = moment_curvature(k)
            phis[k], Ms[k] = p * 1e7, M / 1e3
        ax, labs = plot_axes([0, 16, 4], [0, 20, 5], 6.8, 4.2, "curvature (x 1e-7 per mm)", "moment (x 1000 kNm)")
        VGroup(ax, labs).shift(LEFT * 2.3 + DOWN * 0.5)
        self.say("Does the choice matter? The thesis tests it on a real-sized pier section, two metres by two metres. "
                 "I've rebuilt that check here with a fibre section: about one percent steel, a modest axial load, "
                 "and each of the four tension laws.")
        self.play(Create(ax), FadeIn(labs))
        self.sync()
        cm = VGroup(*[curve(ax, phis[k], Ms[k], c, 3) for k, c in kinds])
        lg = legend(kinds).to_edge(RIGHT, buff=0.8).shift(UP * 0.4)
        self.say("Watch the moment just after cracking. Brittle: a sudden drop, as all the concrete tension vanishes at "
                 "once. Linear: the most gradual. Hordijk and Reinhardt fall in between the two extremes.")
        self.play(LaggedStart(*[Create(c) for c in cm], lag_ratio=0.4), FadeIn(lg), run_time=4)
        self.sync()
        self.why("Concrete really does crack suddenly. So why not the brittle law?",
                 ["the sudden crack is true at the micro level, for a tiny piece",
                  "a fibre in a pier section is big: it holds cracks and the concrete between them",
                  "between cracks, the bond still lets concrete carry tension: tension stiffening",
                  "so a big fibre needs an averaged, mean-stress mean-strain law"],
                 a_say="Great question. A crack is sudden, at the micro level, for a tiny piece of concrete. But a fibre "
                       "in a pier section is big. It holds several cracks and the concrete in between. And between the "
                       "cracks, the bond with the steel still lets the concrete carry some tension. That's called "
                       "tension stiffening. So a big fibre needs a spatially averaged law, mean stress against mean "
                       "strain.")
        self.say("That's the idea of control volume, from Maekawa and co-workers: micro, meso and macro levels. Our fibres "
                 "are macro. The brittle law would only work with tiny fibres, far too expensive for a pier. The linear "
                 "law misses tension stiffening after cracking, so it's unrealistic. Hordijk and Reinhardt both capture "
                 "it. And against tests by Carreira and Chu, and by Espion and Halleux, on five columns with one-third "
                 "of a percent up to 1.68 percent steel, Reinhardt does slightly better. Winner: Reinhardt!")
        win = Text("Chosen for tension: Reinhardt", font_size=28, color=ACCENT, weight=BOLD).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(win, shift=UP * 0.2))
        self.sync()

        # ---- unconfined compression
        self.clear_all()
        self.set_corner("2.5.2.4  Concrete in compression")
        hd = self.headline("2.5.2.4  Unconfined concrete, M40: three classics (Figure 2.33)")
        self.play(FadeIn(hd))
        hg = MathTex(r"f_c=f'_c\left[\frac{2\varepsilon}{\varepsilon_0}-\left(\frac{\varepsilon}{\varepsilon_0}\right)^2\right]", font_size=38).to_corner(UR, buff=0.6).shift(DOWN * 0.8)
        ax, labs = plot_axes([0, 0.005, 0.001], [0, 50, 10], 6.6, 4.2, "strain", "stress (MPa)")
        VGroup(ax, labs).shift(LEFT * 2.6 + DOWN * 0.5)
        e2 = np.linspace(0, 0.005, 400)
        self.say("Now the big one, compression. The Hognestad model, 1951, was the first widely accepted law. A parabola "
                 "up to the peak strength at strain epsilon zero, then a straight line down to 85 percent of the peak "
                 "at an ultimate strain of 0.0038. Simple, and great for design.")
        self.play(Create(ax), FadeIn(labs), Write(hg))
        self.play(Create(curve(ax, e2, hognestad(e2), MUTED)), run_time=2)
        self.sync()
        kp = MathTex(r"\varepsilon_{50u}=\frac{3+0.29f'_c}{145f'_c-1000}\ \ (f'_c\ \text{in MPa})", font_size=30).next_to(hg, DOWN, buff=0.4).align_to(hg, RIGHT)
        self.say("Kent and Park, 1971, keep the same rising parabola, but give an empirical expression for the strain "
                 "at 50 percent of the peak on the way down. It's calibrated up to M60.")
        self.play(Write(kp))
        self.play(Create(curve(ax, e2, kent_park(e2), BLUE_C)), run_time=2)
        self.sync()
        cc = MathTex(r"f_c=f'_c\,\frac{\beta\,(\varepsilon/\varepsilon_0)}{\beta-1+(\varepsilon/\varepsilon_0)^{\beta}}", font_size=36).next_to(kp, DOWN, buff=0.4).align_to(hg, RIGHT)
        lg = legend([("Hognestad", MUTED), ("Kent-Park", BLUE_C), ("Carreira-Chu", ACCENT)]).next_to(cc, DOWN, buff=0.4).align_to(hg, RIGHT)
        self.say("And Carreira and Chu, 1985, based on Popovics, use one single expression for the whole curve, with a "
                 "shape factor beta. Validated from M10 to M70! It has no ultimate strain of its own, so the thesis "
                 "borrows the Kent-Park value to end it.")
        self.play(Write(cc))
        self.play(Create(curve(ax, e2, carreira_chu(e2, eu=kent_park_ult(40)), ACCENT)), FadeIn(lg), run_time=2)
        self.sync()
        self.clear_all()
        hd = self.headline("Carreira-Chu for M20 to M60: the peak moves right")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 0.007, 0.001], [0, 70, 10], 7.4, 4.4, "strain", "stress (MPa)")
        e2 = np.linspace(0, 0.007, 500)
        VGroup(ax, labs).shift(LEFT * 1.6 + DOWN * 0.4)
        self.play(Create(ax), FadeIn(labs))
        fam = VGroup()
        grades = [20, 30, 40, 50, 60]
        cols = [GREEN_C, BLUE_C, PURPLE_C, ACCENT, RED_C]
        for fc, c in zip(grades, cols):
            fam.add(curve(ax, e2, carreira_chu(e2, fc, eu=kent_park_ult(fc)), c, 3))
        lg = legend([(f"M{g}", c) for g, c in zip(grades, cols)]).to_edge(RIGHT, buff=0.7)
        pk = VGroup(*[Dot(ax.c2p(carreira_chu_peak_strain(fc), fc), color=c, radius=0.07) for fc, c in zip(grades, cols)])
        self.say("Here are five grades with Carreira-Chu. Look at the peaks: as the grade goes up, the strain at the "
                 "peak moves to the right. Stronger unconfined concrete peaks a little later. Remember that, because "
                 "a plot twist is coming.")
        self.play(LaggedStart(*[Create(f) for f in fam], lag_ratio=0.3), FadeIn(lg), run_time=4)
        self.play(FadeIn(pk))
        self.sync()

        # ---- confinement
        self.clear_all()
        hd = self.headline("Confinement: why hoops make concrete stronger")
        self.play(FadeIn(hd))
        tl = VGroup(Text("1906  Considère: hooped columns are stronger", font_size=22),
                    Text("1928-29  Richart et al.: confining pressure tests", font_size=22),
                    Text("1955-61  Chan, Blume et al.: more rotation capacity", font_size=22),
                    Text("then: analytical laws for confined concrete", font_size=22, color=ACCENT)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.5).shift(UP * 0.4)
        self.say("Quick history. Back in 1906, Considère noticed that concrete columns wrapped in transverse steel are "
                 "stronger. Richart and colleagues measured it in 1928 and 1929. By the mid-twentieth century, people "
                 "saw that good hoops also give much more rotation capacity, and that shaped earthquake design. So "
                 "everyone wanted a law for confined concrete.")
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in tl], lag_ratio=0.4))
        core = Square(2.6, fill_color=BLUE_C, fill_opacity=0.35, stroke_width=0).move_to([-3.6, -0.6, 0])
        hoop = Square(2.6, stroke_color=ACCENT, stroke_width=6).move_to(core)
        self.play(FadeIn(core), Create(hoop))
        self.sync()
        out = VGroup(*[Arrow(core.get_center(), core.get_center() + d * 1.9, buff=0, color=RED_C, stroke_width=4) for d in (LEFT, RIGHT, UP, DOWN)])
        inn = VGroup(*[Arrow(core.get_center() + d * 2.0, core.get_center() + d * 1.35, buff=0, color=GREEN_C, stroke_width=5) for d in (LEFT, RIGHT, UP, DOWN)])
        self.say("Here's the mechanism. Squeeze concrete along the pier, and it wants to bulge sideways. That's the "
                 "Poisson effect, and near crushing it grows dramatically. The hoops resist the bulge, so they push "
                 "back with a lateral pressure. And concrete squeezed from the sides can carry much more stress, and "
                 "strain much further before it crushes!")
        self.play(core.animate.scale(1.08), LaggedStart(*[GrowArrow(a) for a in out], lag_ratio=0.1))
        self.play(LaggedStart(*[GrowArrow(a) for a in inn], lag_ratio=0.1), core.animate.scale(1 / 1.08))
        self.sync()
        arch = VGroup(*[ArcBetweenPoints(core.get_corner(a), core.get_corner(b), angle=-0.8, color=MUTED, stroke_width=3) for a, b in ((UL, UR), (UR, DR), (DR, DL), (DL, UL))])
        self.say("One catch: between the ties, the pressure arches inwards, so the concrete near the middle of each side "
                 "is less confined. That's why the tying arrangement matters so much.")
        self.play(FadeOut(out), FadeOut(inn), Create(arch))
        self.sync()
        self.clear_all()
        hd = self.headline("What controls confinement, and five models (Figure 2.34)")
        self.play(FadeIn(hd))
        fac = VGroup(*[Text(t, font_size=21) for t in
                       ["(a) concrete strength", "(b) amount, layout of longitudinal steel", "(c) amount, spacing, tying of hoops",
                        "(d) size and shape of the core", "(e) strain rate and strain gradient", "(f) axial load"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_corner(UL, buff=0.6).shift(DOWN * 0.8)
        self.say("Researchers found six factors that control confinement: a, the concrete strength. b, the amount and "
                 "layout of longitudinal steel. c, the amount, spacing and tying of the hoops. d, the size and shape of "
                 "the confined core. e, the strain rate and strain gradient. And f, the axial load.")
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in fac], lag_ratio=0.3))
        self.sync()
        tb = table([["Model", "Shape", "Note"],
                    ["Park-Priestley-Gill 1982", "Kent-Park + factor", "square only; ult. at 50% peak"],
                    ["Sheikh-Uzumeri 1982", "parabola, plateau, line", "axial load; ult. at 85%"],
                    ["Mander-Priestley-Park 1988", "Popovics-based", "any shape, cyclic, strain rate"],
                    ["Kappos 1991", "Park-Priestley-Gill", "tying arrangement"],
                    ["Saatcioglu-Razvi 1992", "Hognestad power curve", "no ultimate strain"]], col_w=[3.9, 3.3, 3.8], size=17).to_edge(DOWN, buff=0.35).shift(RIGHT * 0.6)
        self.say("Among many models, five are well validated. Park, Priestley and Gill: Kent-Park with a confinement "
                 "factor, square columns only. Sheikh and Uzumeri: parabola, flat plateau, then a straight drop, and it "
                 "considers axial load. Mander, Priestley and Park: built on Popovics, with a mechanics-based "
                 "confining pressure, valid for circular, square and rectangular sections, cyclic loading and "
                 "different strain rates. Kappos: adjusts for the tying arrangement. And Saatcioglu and Razvi: "
                 "mechanics-based too, but with no ultimate strain.")
        self.play(VGroup(fac).animate.scale(0.85).to_corner(UR, buff=0.5).shift(DOWN * 0.7))
        self.play(FadeIn(tb))
        self.sync()
        self.say("The catch with all of them? Each was fitted to its own experiments, limited in geometry, material, "
                 "loading and supports. With no closed-form expression purely from mechanics, no single model is "
                 "universal. Still, one is used far more than the others, because it was checked against so many "
                 "tests: Mander, Priestley and Park.")
        self.play(Indicate(tb.cells[3][0], color=ACCENT, scale_factor=1.15), run_time=1.5)
        self.sync()

        # ---- Mander
        self.clear_all()
        hd = self.headline("Mander-Priestley-Park: the workhorse")
        self.play(FadeIn(hd))
        m1 = MathTex(r"f'_l=\tfrac12\,k_e\,\rho_s\,f_{yh}", font_size=34)
        m2 = MathTex(r"f'_{cc}=f'_{co}\left(-1.254+2.254\sqrt{1+\frac{7.94f'_l}{f'_{co}}}-\frac{2f'_l}{f'_{co}}\right)", font_size=32)
        m3 = MathTex(r"\varepsilon_{cc}=\varepsilon_{co}\left[1+5\left(\frac{f'_{cc}}{f'_{co}}-1\right)\right]", font_size=32)
        m4 = MathTex(r"f_c=\frac{f'_{cc}\,x\,r}{r-1+x^r},\quad x=\frac{\varepsilon}{\varepsilon_{cc}},\ r=\frac{E_c}{E_c-E_{sec}}", font_size=32)
        mg = VGroup(m1, m2, m3, m4).arrange(DOWN, buff=0.3).shift(DOWN * 0.3)
        self.say("Here's how Mander works, in four steps. First, the lateral confining pressure: half of an "
                 "effectiveness factor k e, which accounts for that arching, times the hoop steel ratio rho s, times "
                 "the hoop yield strength.")
        self.play(Write(m1))
        self.sync()
        self.say("Second, the confined strength, from a failure surface fitted to triaxial tests. Third, the strain at "
                 "the confined peak: five times the strength gain, added on. Fourth, the Popovics curve through that "
                 "peak. The standard forms are on screen.")
        self.play(Write(m2))
        self.play(Write(m3))
        self.play(Write(m4))
        self.sync()
        self.clear_all()
        hd = self.headline("Mander curves: grade and hoop spacing (Figure 2.35)")
        self.play(FadeIn(hd))
        axA, lA = plot_axes([0, 0.022, 0.005], [0, 70, 10], 5.6, 3.9, "strain", "stress (MPa)", 18)
        axB, lB = plot_axes([0, 0.022, 0.005], [0, 70, 10], 5.6, 3.9, "strain", "stress (MPa)", 18)
        VGroup(axA, lA).move_to([-3.4, -0.6, 0])
        VGroup(axB, lB).move_to([3.5, -0.6, 0])
        ta = Text("(a) grade M20 to M50, spacing 100 mm", font_size=19, color=MUTED).next_to(axA, DOWN, buff=0.55)
        tb_ = Text("(b) M40, spacing 75 to 225 mm", font_size=19, color=MUTED).next_to(axB, DOWN, buff=0.55)
        self.say("And here's what it produces. On the left, grades from M20 to M50 with the same hoops. On the right, "
                 "M40 with hoop spacing from 75 to 225 millimetres. The dashed curve is unconfined M40 for "
                 "comparison. I've used a 500 millimetre core and 12 millimetre hoops, just to show the trends.")
        self.play(Create(axA), FadeIn(lA), Create(axB), FadeIn(lB), FadeIn(ta), FadeIn(tb_))
        eu0 = np.linspace(0, 0.005, 200)
        unc = VGroup(DashedVMobject(curve(axA, eu0, carreira_chu(eu0, 40, eu=kent_park_ult(40)), MUTED, 3)),
                     DashedVMobject(curve(axB, eu0, carreira_chu(eu0, 40, eu=kent_park_ult(40)), MUTED, 3)))
        ga, pa_ = VGroup(), VGroup()
        for fc, c in zip((20, 30, 40, 50), (GREEN_C, BLUE_C, PURPLE_C, ACCENT)):
            ee, ff, fcc, ecc, ecu = mander_confined(fc)
            ga.add(curve(axA, ee, ff, c, 3))
            pa_.add(Dot(axA.c2p(ecc, fcc), color=c, radius=0.07))
        gb = VGroup()
        for sp, c in zip((75, 125, 175, 225), (RED_C, ACCENT, BLUE_C, GREEN_C)):
            ee, ff, *_ = mander_confined(40, s=sp)
            gb.add(curve(axB, ee, ff, c, 3))
        lgA = legend([("M20", GREEN_C), ("M30", BLUE_C), ("M40", PURPLE_C), ("M50", ACCENT)], 16).next_to(axA, UP, buff=0.05).shift(RIGHT * 1.6)
        lgB = legend([("75 mm", RED_C), ("125 mm", ACCENT), ("175 mm", BLUE_C), ("225 mm", GREEN_C)], 16).next_to(axB, UP, buff=0.05).shift(RIGHT * 1.6)
        self.play(Create(unc))
        self.play(LaggedStart(*[Create(g) for g in ga], lag_ratio=0.3), FadeIn(lgA), run_time=3)
        self.play(LaggedStart(*[Create(g) for g in gb], lag_ratio=0.3), FadeIn(lgB), run_time=3)
        self.sync()
        self.say("Closer hoops: higher strength and far more strain capacity. That's why seismic codes are so fussy "
                 "about hoop spacing! Now, the plot twist I promised. Look at the peaks on the left. As the grade goes "
                 "up, the strain at the confined peak goes down. But for unconfined concrete, it went up! What?")
        self.play(FadeIn(pa_), Indicate(pa_))
        self.sync()
        self.why("Why does a stronger grade peak earlier when confined?",
                 ["the same hoops give the same pressure f'l",
                  "for a stronger concrete, f'l / f'co is a smaller fraction",
                  "so the strength gain f'cc / f'co is smaller",
                  "and Mander's peak strain grows with that gain: 1 + 5(gain - 1)"],
                 a_say="Here's the reason. The same hoops give the same confining pressure, whatever the grade. But for a "
                       "stronger concrete, that pressure is a smaller fraction of its strength. So the relative strength "
                       "gain is smaller. And in Mander's law, the peak strain grows with that relative gain. Smaller "
                       "gain, earlier peak. Stronger concrete simply gets less help from the same hoops!")
        self.say("One last honest point. Mander ties the ultimate compressive strain to the fracture of the hoops, "
                 "through an energy balance. The thesis notes that this gives unrealistically high ultimate strains. "
                 "So the ultimate strain needs care, and that matters later, when crushing of the core becomes a "
                 "damage state.")
        self.sync()
        self.check("Raise the concrete grade but keep the same hoops. What happens to the strain at the confined "
                   "peak, and why?",
                   ["It goes down.",
                    "Stronger concrete gets a smaller relative gain from the same confining hoops."],
                   q_say="Check your understanding. Same hoops, stronger concrete. Does the strain at the "
                         "confined peak go up or down? And why?",
                   a_say="It goes down. The same hoops give stronger concrete a smaller relative boost, so the "
                         "confined peak arrives earlier. That's the plot twist from a minute ago.")
        self.recap(["Tension: four laws; Reinhardt wins for big fibres (tension stiffening)",
                    "Unconfined compression: Hognestad, Kent-Park, Carreira-Chu",
                    "Confinement: hoops resist bulging, so strength and strain grow",
                    "Mander-Priestley-Park: most used; but its ultimate strain is too high",
                    "Stronger grade: confined peak strain drops (smaller relative gain)"],
                   "Quick recap! In tension, the averaged Reinhardt law wins. In compression, three classic unconfined "
                   "laws. Hoops squeeze the core, so it gets stronger and much more ductile. Mander is the workhorse, "
                   "with one caution on ultimate strain. So our virtual pier is built! Next: how do we shake it?")
