"""Part I, Chapter 5 (scenes 0-3): why real caisson skirts are flexible, how thin they are (thin-ring section
properties), why a flexible skirt loses stiffness, and the background idea of a beam on springs that leads to the
relative stiffness J.

Source: guide pp. 87-88 (thesis Section 5.1). Background on beams on springs is added in this course."""
from ch05_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C5Base):
    SECTION = "Chapter 5: flexible caisson skirts"

    def construct(self):
        self.hook("Eight metres wide. Three centimetres thick. Does that steel skirt really behave like a rigid "
                  "block?",
                  ["Welcome to Chapter 5!",
                   "For two whole chapters we've treated the caisson as perfectly rigid. Every spring, every "
                   "formula, every table.",
                   "But a real caisson skirt is a thin steel tube. Thinner, for its size, than a drinks can.",
                   "So here's the question of the chapter: can the springs we built for a rigid caisson survive "
                   "when the skirt bends? Spoiler: yes. And the reason why is beautiful."])
        self.section("Chapter 5", "Flexible caisson skirts", "thesis Sections 5.1–5.4 · Eq. 5.1 · Tables 5.1–5.2 · "
                     "guide pages 87 to 90")
        self.header("5 · Where we are (guide p. 87)")
        self.tag("thesis")
        recap = bullets(["**Chapters 3 and 4** calibrated oxCaisson-LE against 3D finite element (3DFE) analyses of a "
                         "**fully rigid** caisson.",
                         "A real skirt is a **thin steel tube**, a few centimetres thick and metres across, and it "
                         "**bends**.",
                         "**Chapter 5** asks: can those rigid-caisson springs simply be **reused** for a "
                         "**flexible caisson**?"], width_chars=64, size=26)
        for i, ln in enumerate(["Quick recap. Chapters 3 and 4 calibrated oxCaisson-LE against 3D finite element "
                                "analyses of a fully rigid caisson.",
                                "But a real caisson's skirt is a thin steel tube, a few centimetres thick and metres "
                                "across. And it bends.",
                                "So Chapter 5 asks: can the soil springs found for rigid caissons simply be reused for "
                                "a flexible caisson?"]):
            self.say(ln, FadeIn(recap[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.definition("Flexible caisson",
                        "A suction caisson with a **deformable skirt**: the skirt can stretch, twist, bend and shear, "
                        "while the lid stays rigid.",
                        spoken="Definition. A flexible caisson is a suction caisson with a deformable skirt. The "
                               "skirt can stretch, twist, bend and shear. The lid stays rigid.",
                        note="thesis Chapter 5 · guide p. 87")
        self.header("5 · The answer, up front (guide p. 87)")
        self.tag("thesis")
        ans = bullets(["**Yes.** Keep the springs of Chapters 3–4, let the skirt deform with **beam (“frame”) "
                       "elements**.",
                       "Prediction of flexible-caisson stiffness: **within about 2 %** of published results in "
                       "uniform soil.",
                       "So the springs describe **the soil**, not the caisson used to calibrate them."],
                      width_chars=64, size=26)
        for i, ln in enumerate(["Here's the answer straight away, because the interesting part is why. Yes: keep the "
                                "springs, and let the skirt deform using beam elements, which the thesis calls frame "
                                "elements.",
                                "That predicts the stiffness of a flexible caisson within about two percent of "
                                "published results in uniform soil.",
                                "And that tells us something deep: the springs describe the soil, not the particular "
                                "caisson that was used to calibrate them."]):
            self.say(ln, FadeIn(ans[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.why("If the springs were calibrated on a rigid caisson, why should they work for a bendy one at all?",
                 ["A spring is meant to describe **how the soil pushes back** on one slice.",
                  "If that is true, it shouldn't care **what the slice is attached to**.",
                  "But that only holds if the springs were measured from the **true local soil stresses**: "
                  "Chapter 3's careful method pays off here (Section 15)."],
                 kind="BUT WHY?")
        self.objectives(["Explain why a thin skirt makes a caisson softer, and where its stiffness must lie.",
                         "Work out the **thin-ring** section properties of a skirt.",
                         "Derive why one number, the relative stiffness **J**, controls the effect.",
                         "Use **Eq. 5.1** to blend the rigid-footing and rigid-caisson limits, and the J = 1000 rule.",
                         "Explain how oxCaisson models a flexible skirt by **removing one constraint**.",
                         "Read thesis **Tables 5.1–5.2**, and explain the K_C error and why the method works."],
                        intro="Here's what you'll be able to do by the end of this chapter.")
        self.header("5 · The plan of the chapter")
        self.tag(None)
        rows = table([["Step", "Question it answers", "Thesis", "Scenes"],
                      ["Thin skirts", "how thin, and why does that soften a caisson?", "§5.1", "1 – 2"],
                      ["Beam on springs", "what single number controls it?", "background, Eq. 5.1", "3 – 4"],
                      ["Eq. 5.1", "how much stiffness is kept?", "§5.1", "5 – 7"],
                      ["The method", "how does oxCaisson let the skirt bend?", "§5.2, §2.6", "8 – 11"],
                      ["Results", "how good is it, and where does it struggle?", "§5.3, Tables 5.1–5.2", "12 – 14"],
                      ["Meaning", "why does it work at all?", "§5.4", "15 – 16"]],
                     [2.9, 5.4, 2.6, 1.3], size=20)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's our route. First, just how thin a skirt is, and why thinness costs stiffness. Then a bit of "
                 "background on beams resting on springs, which shows that a single number, the relative stiffness "
                 "J, controls everything.")
        self.say("Then Doherty's Equation 5.1, which tells us how much stiffness survives. Then how oxCaisson lets "
                 "the skirt bend, the results, and finally the big lesson of why it all works.")
        self.say("And because I couldn't resist, we've also built our own little version of the flexible oxCaisson "
                 "model in Python for this course. It reproduces the thesis table to within about one percent, so "
                 "we can poke at it and ask what if.")
        self.matters("Real skirts are made as thin as possible to save steel and to help them penetrate the seabed. "
                     "If designers wrongly assume they're rigid, they overestimate the foundation's stiffness, and "
                     "with it the natural frequency of the whole wind turbine.")
        self.recap(["Chapters 3–4: springs calibrated on a rigid caisson.",
                    "A real skirt is a thin steel tube that bends.",
                    "Chapter 5: reuse the springs with a deformable skirt; it works within about 2 %."],
                   next_up="Just how thin is a caisson skirt?")


# =====================================================================================
class S01_ThinSkirt(C5Base):
    SECTION = "5.1 How thin is a skirt? Thin-ring section properties"

    def construct(self):
        self.hook("A skirt eight metres across and thirty millimetres thick. Is that thick or thin?",
                  ["Let's get a feel for the numbers before any theory.",
                   "The thesis's example caisson is eight metres in diameter with a skirt thickness ratio of "
                   "0.00375. That's thirty millimetres of steel.",
                   "Thirty millimetres sounds chunky. You couldn't bend that plate by hand! But compared with eight "
                   "metres..."])
        self.section("Section 1", "How thin is a skirt?", "thesis Section 5.2 · guide pp. 87 and 89 · section "
                     "properties from Section 2.6, guide p. 41")
        self.header("5.1 The proportions, to scale")
        self.tag("illustration")
        D, d = 8.0, 0.03
        scale = 6.0 / D
        ring_o = Circle(radius=(D / 2 + d / 2) * scale, color=STEEL, stroke_width=3).shift(LEFT * 3.2 + DOWN * 0.3)
        lab = T("D = 8 m, d = 30 mm\n(drawn to scale: the wall\nis thinner than this line!)", size=22, color=INK
                ).next_to(ring_o, RIGHT, buff=0.5)
        self.play(Create(ring_o), run_time=1.5)
        self.say("Here's the skirt in plan, drawn to scale. Eight metres across. And the thirty millimetre wall? "
                 "At this scale it's thinner than the line I drew it with.", FadeIn(lab))
        cmp = bullets([f"Skirt: d/D = 0.03/8 = **{0.03 / 8:.5f}** (thesis: 0.00375; guide p. 89)",
                       "A drinks can: roughly 0.1 mm of aluminium on a 66 mm can, d/D ≈ **0.0015**",
                       "An A4 sheet rolled into a 27 mm tube: d/D ≈ **0.004**"],
                      width_chars=50, size=22).move_to([3.4, -2.0, 0])
        self.say("For comparison: the wall of an aluminium drinks can is roughly a tenth of a millimetre on a can "
                 "about sixty-six millimetres across. A ratio of about 0.0015. And a sheet of printer paper rolled "
                 "into a tube about the width of your thumb is about 0.004.", FadeIn(cmp, lag_ratio=0.3))
        self.say("Those two are my rough, everyday numbers, just for feel. The point stands: a caisson skirt is, in "
                 "proportion, about as thin as a rolled-up sheet of paper.")
        self.clear_stage()
        self.why("If it's that thin, why doesn't the skirt just crumple?",
                 ["Because a **tube** is enormously stiff for its weight: the steel sits as far as possible from the "
                  "middle.",
                  "Bending stiffness grows with **distance from the axis squared**, so a big thin ring beats a small "
                  "solid bar.",
                  "And the **soil** around it supports it all the way down. But stiff isn't **rigid**: it still "
                  "flexes."])
        self.board("Background: section properties of a thin ring",
                   [(r"A=\pi\big(R_{ext}^2-R_{int}^2\big),\quad I=\tfrac{\pi}{4}\big(R_{ext}^4-R_{int}^4\big),\quad "
                     r"J_s=2I", "Back in Chapter 2, guide page 41, the thesis gave the exact annulus properties: area, "
                     "second moment of area I, and polar moment J s, which is twice I for a circle."),
                    (r"R_{ext,int}=\tfrac{D}{2}\pm\tfrac{d}{2}\ \Rightarrow\ R_{ext}^2-R_{int}^2=Dd",
                     "Now let the outer and inner radii be D over two plus or minus d over two. Then the difference "
                     "of squares is exactly D times d."),
                    (r"A=\pi Dd", "So the area is pi D d. That's just the circumference times the thickness. "
                     "Of course!"),
                    (r"R_{ext}^4-R_{int}^4=(R_{ext}^2+R_{int}^2)\,Dd\approx\tfrac{D^2}{2}\,Dd",
                     "For the fourth powers, factor again. The first bracket is about D squared over two when d is "
                     "tiny."),
                    (r"I\approx\tfrac{\pi}{8}D^3d,\qquad J_s\approx\tfrac{\pi}{4}D^3d",
                     "So I is about pi over eight, D cubed, d. And J s twice that. Thin-ring formulas you can do in "
                     "your head.")],
                   kind="background")
        rp = ring_props(8.0, 0.03)
        E = 200e6  # kPa
        self.board("Worked here: the thesis caisson (D = 8 m, d = 30 mm, E = 200 GPa)",
                   [(r"A=\pi\times8\times0.03=" + f"{rp['A']:.3f}" + r"\ \text{m}^2",
                     f"Area: pi times eight times 0.03, about {rp['A']:.3f} square metres."),
                    (r"I\approx\tfrac{\pi}{8}\times8^3\times0.03=" + f"{rp['I_thin']:.1f}" + r"\ \text{m}^4"
                     r"\quad(\text{exact: }" + f"{rp['I']:.2f}" + r")",
                     f"I: pi over eight, times 512, times 0.03, about {rp['I_thin']:.1f} metres to the fourth. The "
                     "exact annulus value is the same to three figures. The thin-ring formula is excellent."),
                    (r"EA\approx" + f"{E * rp['A'] / 1e6:.0f}" + r"\ \text{GN},\qquad EI\approx"
                     + f"{E * rp['I'] / 1e9:.0f}" + r"\ \text{GN m}^2",
                     f"Times Young's modulus of 200 gigapascals: axial stiffness about {E * rp['A'] / 1e6:.0f} "
                     f"giganewtons, and bending stiffness about {E * rp['I'] / 1e9:.0f} giganewton metres squared."),
                    (r"\text{huge numbers}\ \ldots\ \text{but compared with what?}",
                     "Huge numbers. But stiff compared with what? That's the real question, and we'll answer it "
                     "properly in Section 4.")],
                   kind="worked")
        self.check("A skirt has D = 10 m and d = 25 mm. What is its cross-sectional area, roughly?",
                   options=["0.25 m²", "0.79 m²", "2.5 m²", "7.9 m²"], correct=1,
                   explanation=["A ≈ π D d = π × 10 × 0.025 ≈ 0.79 m².",
                                "Circumference, 31.4 metres, times thickness, 0.025 metres."])
        self.recap(["d/D = 0.00375: a 30 mm wall on an 8 m caisson; in proportion, paper-thin.",
                    "Thin ring: A ≈ πDd, I ≈ (π/8)D³d, J_s = 2I.",
                    "Steel is stiff, but whether the skirt is “rigid” depends on what it is compared with."],
                   next_up="Why does a flexible skirt make the whole caisson softer?")


# =====================================================================================
def _springs_along(skirt_x, top_y, L, n, wall_x, color=GOLD, disp=None):
    """Horizontal springs from a (possibly displaced) skirt to a fixed wall. disp(t) is the skirt's sideways
    movement at depth fraction t."""
    g = VGroup()
    for k in range(n):
        t = (k + 0.5) / n
        y = top_y - t * L
        x = skirt_x + (disp(t) if disp else 0.0)
        g.add(spring([x, y, 0], [wall_x, y, 0], coils=5, width=0.12, color=color, stroke_width=2.5))
    return g


class S02_RigidVsFlexible(C5Base):
    SECTION = "5.1 Rigid and flexible caissons: why a flexible skirt loses stiffness"

    def construct(self):
        self.hook("Push the lid of a caisson sideways. A rigid skirt and a floppy skirt. Which one fights back "
                  "harder, and why?",
                  ["Here's a little thought experiment.",
                   "Two caissons, identical, except one skirt is perfectly rigid and the other one is a bit floppy.",
                   "We push both lids sideways by the same amount. Which needs the bigger force? And more "
                   "importantly: why?"])
        self.section("Section 2", "Rigid and flexible caissons", "thesis Section 5.1 · guide pp. 87–88")
        self.header("5.1 What earlier studies did (guide p. 87)")
        self.tag("thesis")
        lit = bullets(["Most numerical studies treat the caisson as **rigid**, for speed (Bransby & Yun 2009; "
                       "Hung & Kim 2014; Vulpe 2015; Mehravar et al. 2016).",
                       "Only a few model a **flexible** caisson: Thieken et al. (2014), tensile behaviour in sand at "
                       "different loading rates.",
                       "**Doherty et al. (2005)**: global stiffness of rigid **and** flexible caissons in "
                       "non-homogeneous elastic soil, G = G_R(2z/D)^α (Eq. 4.27)."],
                      width_chars=66, size=24)
        for i, ln in enumerate(["Most numerical studies treat the caisson as rigid, simply because it's faster: "
                                "Bransby and Yun 2009, Hung and Kim 2014, Vulpe 2015, Mehravar and colleagues 2016.",
                                "Only a few model a flexible caisson. Thieken and colleagues, in 2014, studied the "
                                "tensile behaviour of flexible caissons in sand at different loading rates.",
                                "And Doherty and colleagues, in 2005, found the global stiffness of rigid and "
                                "flexible caissons in non-homogeneous elastic soil, with the same depth profile as "
                                "Chapter 4's Equation 4.27. Remember: G R is the modulus at depth D over two, and "
                                "alpha sets how fast it grows."]):
            self.say(ln, FadeIn(lit[i], shift=RIGHT * 0.2))
        self.clear_stage()
        self.header("5.1 Doherty et al. (2005): between two limits (guide p. 87)")
        self.tag("thesis")
        g = ground5(width=13, top=0.4, depth=3.4)
        self.add(g)
        foot = Rectangle(width=2.0, height=0.15, fill_color=STEEL, fill_opacity=1, stroke_width=0
                         ).move_to([-4.4, 0.475, 0])
        rig = tube_section(D=2.0, L=2.0, t=0.08, top_y=0.4).shift(RIGHT * 4.4)
        flex = VGroup(Rectangle(width=2.16, height=0.1, fill_color=STEEL, fill_opacity=1, stroke_width=0
                                ).move_to([0, 0.45, 0]),
                      skirt_line(top=(-1.0, 0.4), L=2.0, width=4, shape=lambda t: t ** 2, amp=-0.15),
                      skirt_line(top=(1.0, 0.4), L=2.0, width=4, shape=lambda t: t ** 2, amp=0.15))
        labs = VGroup(T("rigid surface footing\nK₀", size=22).next_to(foot, UP, buff=0.5),
                      T("flexible caisson\nK(J)", size=22, color=GOLD).move_to([0, 1.4, 0]),
                      T("rigid caisson\nK∞", size=22).move_to([4.4, 1.4, 0]))
        self.play(FadeIn(foot), FadeIn(labs[0]))
        self.say("Doherty and colleagues found that a flexible caisson behaves somewhere between two extremes.")
        self.play(FadeIn(rig), FadeIn(labs[2]))
        self.say("At one extreme: a fully rigid caisson of the same diameter and skirt length. That's the stiffest "
                 "it could ever be. Call its stiffness K infinity.")
        self.say("At the other extreme: a rigid circular footing on the surface. No skirt at all. Call its "
                 "stiffness K nought.")
        self.play(FadeIn(flex), FadeIn(labs[1]))
        self.say("A flexible caisson sits in between. And in their homogeneous undrained clay example, a flexible "
                 "caisson with a thickness ratio of 0.00375 and L over D of one had twenty-nine percent less "
                 "rotational stiffness than a rigid caisson of the same size.")
        big = T("29 % less rotational stiffness", size=34, color=RED, weight=BOLD).move_to([0, -2.6, 0])
        self.play(FadeIn(big, scale=1.2))
        self.say("Twenty-nine percent! That is not a rounding error.")
        self.clear_stage(keep_header=False)
        self.header("5.1 Why a flexible skirt loses stiffness (background reasoning, guide pp. 87–88)")
        self.tag("background")
        topy, L, n = 2.3, 4.2, 7
        lid_l = Line([-5.6, topy, 0], [-3.6, topy, 0], color=STEEL, stroke_width=10)
        lid_r = Line([0.8, topy, 0], [2.8, topy, 0], color=STEEL, stroke_width=10)
        sk_r = skirt_line(top=(-3.6, topy), L=L, width=7)
        sk_f = skirt_line(top=(2.8, topy), L=L, width=7)
        wall_r = Line([-1.2, topy, 0], [-1.2, topy - L, 0], color=SOIL, stroke_width=6)
        wall_f = Line([5.6, topy, 0], [5.6, topy - L, 0], color=SOIL, stroke_width=6)
        sp_r = _springs_along(-3.6, topy, L, n, -1.2)
        sp_f = _springs_along(2.8, topy, L, n, 5.6)
        heads = VGroup(T("rigid skirt", size=26, color=ACCENT).move_to([-3.3, 3.0, 0]),
                       T("flexible skirt", size=26, color=GOLD).move_to([3.4, 3.0, 0]))
        self.play(FadeIn(VGroup(lid_l, lid_r, sk_r, sk_f, wall_r, wall_f, sp_r, sp_f, heads)), run_time=1.2)
        self.say("Let's see it with springs. On the left, a rigid skirt. On the right, a flexible one. Each is held "
                 "by soil springs, here pushing against a fixed wall of soil.")
        u = 0.7
        sk_r2 = skirt_line(top=(-3.6 + u, topy), L=L, width=7)
        sp_r2 = _springs_along(-3.6, topy, L, n, -1.2, disp=lambda t: u)
        shape = lambda t: 1 - 0.75 * t ** 1.3  # noqa: E731
        sk_f2 = skirt_line(top=(2.8, topy), L=L, width=7, shape=shape, amp=u)
        sp_f2 = _springs_along(2.8, topy, L, n, 5.6, disp=lambda t: u * shape(t))
        self.say("Now the loads arrive at the lid, and we push both lids sideways by the same amount.")
        self.play(Transform(sk_r, sk_r2), Transform(sp_r, sp_r2), lid_l.animate.shift(RIGHT * u),
                  Transform(sk_f, sk_f2), Transform(sp_f, sp_f2), lid_r.animate.shift(RIGHT * u), run_time=2.5)
        self.say("A rigid skirt carries the lid's movement unchanged all the way to the tip. Every slice of soil is "
                 "fully pushed. Every spring is squashed by the same amount.")
        self.say("A flexible skirt bends on the way down. So the deeper slices move less than the lid. The deep soil "
                 "is only partly mobilised. Look at the springs at the bottom right: hardly squashed at all.")
        concl = para("Same lid movement → **less total spring force** → the same load causes **more lid movement** → "
                     "**lower stiffness**.", width_chars=70, size=26, color=GOLD).move_to([0, -2.6, 0])
        self.say("Fewer springs working hard means less total resisting force for the same lid movement. Or turn it "
                 "around: the same load causes more lid movement. And that is exactly what lower stiffness means.",
                 FadeIn(concl))
        self.clear_stage(keep_header=False)
        self.why("And what happens if the skirt has no stiffness at all?",
                 ["Then the lid's movement **doesn't travel down the skirt** at all.",
                  "Only the lid and the soil just below it take load.",
                  "That's a **rigid surface footing**: the lower limit K₀ (guide p. 88)."],
                 kind="BUT WHAT IF?")
        self.check("Which statement is true for a caisson with a flexible skirt?",
                   options=["It is stiffer than a rigid caisson of the same size",
                            "Its stiffness lies between a rigid surface footing and a rigid caisson",
                            "Its stiffness is always half that of a rigid caisson",
                            "It is softer than a rigid surface footing"], correct=1,
                   explanation=["Between the two limits: K₀ (no skirt) and K∞ (rigid skirt), as Doherty et al. "
                                "(2005) found.",
                                "How far between depends on the skirt's stiffness relative to the soil: next."])
        self.recap(["Most studies assume rigid caissons; Doherty et al. (2005) studied flexible ones.",
                    "A flexible caisson lies between a rigid surface footing (K₀) and a rigid caisson (K∞).",
                    "Why: the skirt bends, deep slices move less, deep soil is only partly mobilised.",
                    "Doherty's clay example: 29 % less rotational stiffness (d/D = 0.00375, L/D = 1)."],
                   next_up="What decides how much a skirt bends? A beam resting on springs.")


# =====================================================================================
class S03_BeamOnSprings(C5Base):
    SECTION = "Background: a beam resting on springs"

    def construct(self):
        self.hook("Why is a long, thin pile flexible but a short, fat one rigid? There's a length hidden in the "
                  "maths.",
                  ["Before we meet Doherty's equation, let's borrow a classic piece of structural engineering: a beam "
                   "lying on a bed of springs.",
                   "It's the same picture as our skirt held by soil springs, just turned on its side.",
                   "And it hides a natural length that tells you whether a beam acts rigid or flexible."])
        self.section("Section 3", "Background: a beam resting on springs",
                     "added in this course · standard beam-on-elastic-foundation theory · not from the thesis")
        self.header("Background: the beam on a bed of springs")
        self.tag("background")
        beam = Line([-5, 0.8, 0], [5, 0.8, 0], color=STEEL, stroke_width=9)
        sps = VGroup(*[spring([x, 0.8, 0], [x, -0.6, 0], coils=4, width=0.12, color=GOLD, stroke_width=2.5)
                       for x in np.linspace(-4.8, 4.8, 17)])
        base = Line([-5.2, -0.6, 0], [5.2, -0.6, 0], color=SOIL, stroke_width=6)
        P = Arrow([-5, 2.2, 0], [-5, 0.9, 0], color=RED, buff=0)
        Pl = T("P", size=26, color=RED).next_to(P, LEFT, buff=0.1)
        self.play(FadeIn(VGroup(beam, sps, base)), run_time=1.0)
        self.say("Here's a beam with bending stiffness E I, lying on springs of stiffness k per unit length. This "
                 "model goes back to Winkler in 1867 and was worked out in detail by Hetényi in 1946.")
        defl = VMobject(stroke_color=STEEL, stroke_width=9).set_points_smoothly(
            [np.array([x, 0.8 - 0.9 * np.exp(-0.7 * (x + 5)) * np.cos(0.7 * (x + 5)), 0])
             for x in np.linspace(-5, 5, 60)])
        self.play(GrowArrow(P), FadeIn(Pl))
        self.say("Push down on one end. What happens?")
        self.play(Transform(beam, defl), run_time=2.0)
        self.say("The beam dips near the load and the dip dies away along the beam, with a little wiggle. Far from "
                 "the load the beam barely notices. The load only reaches a limited length of beam.")
        self.clear_stage()
        self.board("Background: the governing equation and its natural length",
                   [(r"EI\,\frac{d^4y}{dx^4}+k\,y=0", "Balance the forces on a tiny piece: the bending term, E I times "
                     "the fourth derivative of the deflection, plus the spring push, k y, must add to zero."),
                    (r"y\propto e^{-\lambda x}\cos(\lambda x),\qquad \lambda=\Big(\frac{k}{4EI}\Big)^{1/4}",
                     "The solution decays like e to the minus lambda x, times a cosine. Lambda is the characteristic "
                     "number: the fourth root of k over four E I."),
                    (r"\frac1\lambda=\text{the beam's natural length}",
                     "So one over lambda is a length. It's how far a disturbance travels along the beam before it "
                     "fades."),
                    (r"\lambda L\ \text{small}\Rightarrow\text{acts rigid},\qquad \lambda L\ \text{large}\Rightarrow"
                     r"\text{acts flexible}", "Compare it with the beam's real length L. If L is small compared with "
                     "one over lambda, the whole beam moves together: it acts rigid. If L is much longer, the far end "
                     "doesn't feel the load: it acts flexible.")],
                   kind="background")
        self.why("Why the fourth root? Why not just k over EI?",
                 ["k (force per length per length) and EI (force × length²) **don't have the same units**.",
                  "k/EI has units of 1/length⁴, so the only way to get a **length** is a **fourth root**.",
                  "Dimensional analysis alone tells you the answer's shape."])
        self.board("Background: the same idea for stretching",
                   [(r"EA\,\frac{d^2w}{dz^2}-k_v\,w=0", "The same happens when a bar is pulled along its axis while "
                     "springs hold it: E A times the second derivative, minus k v w, equals zero."),
                    (r"w\propto e^{-\mu z},\qquad \mu=\sqrt{k_v/EA}", "Now the decay number mu is the square root of "
                     "k v over E A."),
                    (r"EA\gg k_vL^2\ \Rightarrow\ \mu L\ \text{small}\Rightarrow\text{the bar moves as one piece}",
                     "A steel tube is enormously stiff in stretching, so mu L is small: vertical loading barely "
                     "bends anything. Remember this. It will explain a result in Table 5.1.")],
                   kind="background")
        self.board("Worked here: our skirt (L/D = 1, ν = 0.49, J = 75, from our mini-model)",
                   [(r"k_h\approx" + f"{skirt_springs(0.49, 1)['h']:.2f}" + r"\,G_R,\quad EI\approx"
                     + f"{skirt_to_soil(75)['bending']:.1f}" + r"\,G_RD^4", "Our numbers: the horizontal skirt spring from "
                     "Chapter 3 is about 6.4 G R; the skirt's bending stiffness is about 14.7 G R D to the fourth. "
                     "We'll derive that 14.7 in the next section."),
                    (r"\lambda L=\Big(\frac{6.43}{4\times14.7}\Big)^{1/4}\times1\approx"
                     + f"{(skirt_springs(0.49, 1)['h'] / (4 * skirt_to_soil(75)['bending'])) ** 0.25:.2f}",
                     "So lambda L is about 0.58. Smaller than one: fairly short and stiff, but not by a huge margin."),
                    (r"\mu L=\sqrt{\frac{4.23}{117.8}}\times1\approx"
                     + f"{(skirt_springs(0.49, 1)['v'] / skirt_to_soil(75)['axial']) ** 0.5:.2f}",
                     "For stretching, mu L is about 0.19: very small. The skirt barely stretches."),
                    (r"\Rightarrow\ \text{bending matters, stretching hardly}",
                     "So we expect bending to cost real stiffness, and vertical stiffness to hardly change. Hold that "
                     "prediction!")],
                   kind="illustration")
        cau = self.box("background", "**Caution.** These are rules of thumb for a long beam on springs. A caisson is short "
                 "and wide, its lid holds the top level, and the thin tube also **shears** (Chapter 2: shear "
                 "deflection can be bigger than bending deflection). So we'll trust our full model, not this "
                 "estimate, for the actual numbers.", width_chars=64, size=24)
        self.say("A word of caution, though. These are rules of thumb for a long beam on springs. A caisson is short "
                 "and wide, its lid holds the top, and a thin tube also shears. Remember Chapter 2: for a thin skirt "
                 "the shear deflection can be bigger than the bending deflection. So the estimate gives the feel; the "
                 "full model gives the numbers.", FadeIn(cau))
        self.clear_stage()
        self.check("If the bending stiffness EI of a beam on springs is made 16 times larger, its natural length "
                   "1/λ becomes...",
                   options=["16 times longer", "4 times longer", "2 times longer", "unchanged"], correct=2,
                   explanation=["1/λ = (4EI/k)^(1/4), so it scales with EI to the power ¼.",
                                "16^(1/4) = 2. Twice as long."])
        self.recap(["A beam on springs: EI y'''' + k y = 0; disturbances decay over 1/λ, λ = (k/4EI)^(1/4).",
                    "λL small → acts rigid; λL large → acts flexible. For stretching, μ = √(k_v/EA).",
                    "For our skirt: λL ≈ 0.58 (bending matters), μL ≈ 0.19 (stretching hardly)."],
                   next_up="Skirt stiffness over soil stiffness: the number J.")
