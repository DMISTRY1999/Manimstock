"""Part I, Chapter 3 (scenes 00-04): roadmap and why linear elastic soil, Definition 3.1 and the global
stiffness matrix of Eq. 3.1 (its zeros, its signs, why K_C is negative), a coupled worked example, the
local spring matrices of Eqs 3.2-3.3 and how they add up to the global stiffness (Eqs 3.4-3.9).

Source: guide pp. 50-54 (thesis Section 3.1, Def. 3.1, Eqs 3.1-3.9)."""
from ch03_common import *  # noqa: F401,F403


# =====================================================================================
class S00_Intro(C3Base):
    SECTION = "Chapter 3 overview"

    def construct(self):
        self.hook("Can a laptop match 36 hours of 3D finite element analysis in under one second?",
                  ["Welcome to Chapter 3! Let's start with a bold claim.",
                   "The 3D finite element runs behind this chapter took thirty-six hours. The model we build "
                   "today gives the same stiffnesses, within a few percent, in under one second.",
                   "That sounds too good to be true. So today we find out exactly how it's done, and where the "
                   "catches are."])
        self.section("Chapter 3", "Linear elastic soil: oxCaisson-LE", "thesis Eqs 3.1 to 3.30 · guide pages 50 to 65")
        self.objectives([
            "Read the 6×6 global stiffness matrix of a caisson in elastic soil (Eq. 3.1), including its signs.",
            "Show how local springs add up to the global stiffnesses (Eqs 3.4–3.9).",
            "Explain how the springs are measured from 3DFE, ring by ring, using J⁻¹ (Eq. 3.10).",
            "Use the fitted spring formulas (Eqs 3.11–3.25) to compute a caisson's stiffness by hand.",
            "Explain why energy forces K_CH = K_CM, and why back-calculated springs can mislead.",
        ], intro="Chapter 2 built the skeleton. Chapter 3 puts the first real flesh on it. By the end of this "
                 "lecture you should be able to do five things.")

        # ---------------- where we are
        self.header("Chapter 3: what is still missing?")
        self.tag("thesis")
        st = spring_column(top=(-3.6, 2.3, 0), L=3.8, n=7, w=1.0)
        qs = VGroup(*[T("?", size=28, color=GOLD, weight=BOLD).move_to(s.get_center() + UP * 0.25)
                      for s in st[2][::2]])
        self.play(LaggedStart(*[Create(m) for m in st[:4]], FadeIn(st[4]), lag_ratio=0.2), run_time=2.0)
        self.say("Here's where Chapter 2 left us: the caisson as a vertical line of rigid slices, each held by "
                 "soil springs, plus a base spring at the tip.")
        self.say("But look at the springs. Chapter 2 never said how stiff they are! It only said what to do "
                 "with them once we know them.", LaggedStart(*[FadeIn(q, scale=1.4) for q in qs], lag_ratio=0.1))
        txt = bullets(["**Soil:** uniform (homogeneous), isotropic, linear elastic",
                       "**Springs:** read directly from 3D finite element stresses",
                       "**Fit:** simple formulas in L/D and Poisson's ratio ν",
                       "**Check:** global stiffness within a few percent of 3DFE",
                       "**Name:** the calibrated model is **oxCaisson-LE**"],
                      width_chars=40, size=24).move_to([2.7, 0.3, 0])
        self.say("Chapter 3 answers that for the simplest useful soil: a uniform, linear elastic one. The springs "
                 "are measured straight from 3D finite element analyses, fitted with simple formulas in the "
                 "skirt length ratio L over D and Poisson's ratio nu, and then checked against the 3D global "
                 "stiffness. The result is called oxCaisson-LE.", FadeIn(txt, lag_ratio=0.2), run_time=3)
        self.clear_stage()

        self.why("Why start with linear elastic soil? Real soil is not linear!",
                 ["The **fatigue limit state** (FLS) of Chapter 1 involves millions of **small** load cycles; "
                  "under small loads soil behaves very nearly elastically.",
                  "The foundation's **stiffness** sets the turbine's **natural frequency**, which must stay "
                  "away from the rotor and blade-passing frequencies. That is a stiffness question.",
                  "And it is the **base** for everything after: Chapter 4 adds non-uniform soil, Chapter 5 a "
                  "bending skirt, Chapters 6 to 9 non-linearity and plasticity (guide p. 50)."])

        # ---------------- roadmap
        self.header("Chapter 3 roadmap")
        self.tag("thesis")
        rows = table([["Part", "Question it answers", "Equations", "Scenes"],
                      ["Global stiffness", "what does the whole caisson do?", "3.1", "1 – 2"],
                      ["Local springs", "how do slices add up?", "3.2 – 3.9", "3 – 4"],
                      ["3DFE and extraction", "how are the springs measured?", "3.10", "5 – 9"],
                      ["Fitted formulas", "what formula fits each spring?", "3.11 – 3.25", "10 – 14"],
                      ["Symmetry", "why must the coupling match?", "3.26 – 3.29", "15 – 16"],
                      ["Back-calculation", "why not just fit the global answer?", "3.30", "17"]],
                     [3.0, 4.6, 2.0, 1.5], size=21)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Here's the plan. First the global stiffness matrix: what the whole caisson does. Then the local "
                 "springs and how they add up. Then the 3D finite element model, and how the springs are "
                 "pulled out of it.")
        self.say("Then the fitted formulas, which are the heart of oxCaisson-LE. Then a lovely energy argument "
                 "that forces a symmetry. And finally a warning about back-calculated springs.")
        self.matters("For a wind farm with dozens of caissons, the design team may test hundreds of geometries. "
                     "A stiffness in under a second, instead of 36 hours, is what makes that possible.")
        self.recap(["Chapter 2 left the springs unknown; Chapter 3 measures them for uniform elastic soil.",
                    "Elastic stiffness is what the fatigue limit state and natural frequency need.",
                    "Springs are read from 3DFE, fitted in L/D and ν, then checked globally.",
                    "The calibrated model is oxCaisson-LE."],
                   next_up="The 6×6 stiffness matrix of a caisson, and its surprising minus signs.")


# =====================================================================================
class S01_StiffnessMatrix(C3Base):
    SECTION = "3.1 The global stiffness matrix (Eq. 3.1)"

    def construct(self):
        self.hook("A 6×6 matrix has 36 entries. Why does a caisson's need only six numbers?",
                  ["Quick question before we start.",
                   "A six by six matrix has thirty-six entries. Yet the stiffness of a caisson in elastic soil "
                   "needs only six distinct numbers.",
                   "Where did the other thirty go? Symmetry ate them. Let's watch it happen."])
        self.section("Section 1", "The global stiffness matrix", "Definition 3.1 · Eq. 3.1 · guide pages 50 to 52")
        self.objectives([
            "State Definition 3.1, a stiffness coefficient, and get its units right.",
            "Read Eq. 3.1 row by row.",
            "Explain the zeros and the signs, and why K_C is negative.",
        ])
        self.definition("Stiffness coefficient (thesis Definition 3.1)",
                        "A load, or a load per unit length, divided by a displacement, where the displacement can "
                        "be a translation or a rotation.",
                        formula=r"K_V=\frac{V}{S_z},\qquad k^{\mathrm{skirt}}_v=\frac{v^{\mathrm{skirt}}\ "
                                r"(\mathrm{kN/m})}{s_z\ (\mathrm{m})}",
                        note="Guide pp. 50–51. In the Winkler literature a skirt coefficient is also called the "
                             "modulus of subgrade reaction, the subgrade modulus or the Winkler modulus.")
        # ---------------- capital K versus small k, units
        self.header("3.1 Capital K and small k: watch the units")
        self.tag("thesis")
        st = spring_column(top=(-4.2, 2.3, 0), L=3.6, n=6, w=1.0)
        self.play(FadeIn(st), run_time=1.0)
        bigK = Tex_(r"K\ :\ \text{global, at RP}", size=34, color=GOLD).move_to([-4.2, 2.9, 0])
        smallk = Tex_(r"k\ :\ \text{local, one slice}", size=34, color=ACCENT).move_to([-1.2, 0.6, 0])
        self.say("A notation rule that runs through the whole chapter. Capital K is a global coefficient of the "
                 "whole caisson, measured at the reference point RP, the centre of the underside of the lid.",
                 FadeIn(bigK))
        self.say("Small k is a local coefficient of one slice.", FadeIn(smallk))
        rows = table([["Coefficient", "Meaning", "Units"],
                      ["K_V", "vertical force / vertical movement", "kN/m"],
                      ["k_v (skirt)", "(kN per m of skirt) / m", "kN/m² (a modulus)"],
                      ["k_v (base)", "concentrated force / m", "kN/m"]],
                     [2.0, 3.8, 2.2], size=20).move_to([2.9, -0.6, 0])
        self.say("Now the units, which trip up a lot of people. K V is a force per length, kilonewtons per metre. A "
                 "skirt coefficient is a reaction per metre of skirt, divided by a displacement. Kilonewtons per "
                 "metre, per metre: kilonewtons per square metre, the unit of a modulus.", FadeIn(rows), run_time=2)
        self.say("And a base coefficient is a concentrated force over a displacement, so it has the same unit as "
                 "capital K V.")
        rule = para("So every skirt spring is normalised with **one power of D fewer** than the matching base "
                    "spring: **k_v(skirt)/G** but **k_v(base)/GD** (guide p. 51).", width_chars=44,
                    size=22).next_to(rows, DOWN, buff=0.35)
        self.say("That's why the fitted formulas later divide a skirt spring by G, but the matching base spring "
                 "by G times D. One power of D fewer for the skirt.", FadeIn(rule))
        self.clear_stage()

        # ---------------- Eq 3.1
        self.header("3.1 Eq. 3.1: the global stiffness of a caisson in elastic soil")
        self.tag("thesis")
        rows_m = [["K_H", "0", "0", "0", "-K_{CH}", "0"],
                  ["0", "K_H", "0", "K_{CH}", "0", "0"],
                  ["0", "0", "K_V", "0", "0", "0"],
                  ["0", "K_{CM}", "0", "K_M", "0", "0"],
                  ["-K_{CM}", "0", "0", "0", "K_M", "0"],
                  ["0", "0", "0", "0", "0", "K_Q"]]
        mat = matrix_tex(rows_m, size=30, h_buff=1.15, v_buff=0.62)
        lhs = Tex_(r"\vec P=\mathbf K_e\vec S,\qquad \mathbf K_e=", size=36)
        grp = VGroup(lhs, mat).arrange(RIGHT, buff=0.2).move_to([0, 0.5, 0])
        num = eq_label("3.1").next_to(grp, RIGHT, buff=0.25)
        cite = src("Doherty et al. (2005) · thesis Eq. 3.1 · guide p. 51").to_edge(DOWN, buff=1.35)
        self.say("Here it is: thesis Equation 3.1. The loads at RP equal the elastic stiffness matrix K e times "
                 "the displacements of RP. This result is known from Doherty and colleagues, 2005.",
                 Write(lhs), Create(mat), FadeIn(num), FadeIn(cite), run_time=3)
        vec_l = Tex_(r"\vec P=[H_x,H_y,V,M_x,M_y,Q]^\top\qquad \vec S=[S_x,S_y,S_z,\Theta_x,\Theta_y,\Theta_z]^\top",
                     size=28, color=MUTED).next_to(grp, UP, buff=0.35)
        self.say("Same ordering as Chapter 2: two horizontal forces, the vertical force, two overturning moments "
                 "and the torque, paired with three translations and three rotations, with z pointing down.",
                 FadeIn(vec_l))
        ents = mat.get_entries()
        names = [(14, "K_V: vertical stiffness, kN/m"), (35, "K_Q: torsional stiffness, kNm/rad"),
                 (0, "K_H: lateral stiffness, kN/m"), (21, "K_M: rotational or rocking stiffness, kNm/rad"),
                 (4, "K_CH, K_CM: coupling stiffnesses, kN/rad = kNm/m")]
        for idx, text in names:
            lab = T(text, size=22, color=GOLD).to_edge(DOWN, buff=0.75)
            self.say(text.replace("K_", "K ").replace("kN/m", "kilonewtons per metre").replace(
                "kNm/rad", "kilonewton metres per radian").replace("kN/rad", "kilonewtons per radian").replace(
                "kNm/m", "kilonewton metres per metre"),
                Indicate(ents[idx], color=GOLD, scale_factor=1.4), FadeIn(lab), run_time=1.2)
            self.play(FadeOut(lab), run_time=0.3)
        self.clear_stage()

        # ---------------- row by row
        self.board("Reading Eq. 3.1 row by row",
                   [(r"H_x = K_H S_x - K_{CH}\,\Theta_y", "Row one: the horizontal force in x is K H times the slide "
                     "in x, minus K C H times the rotation about y."),
                    (r"H_y = K_H S_y + K_{CH}\,\Theta_x", "Row two: the same in y, but with a plus sign on the "
                     "rotation about x. Hold that thought."),
                    (r"V = K_V S_z", "Row three: the vertical force depends only on settlement."),
                    (r"M_x = K_{CM} S_y + K_M\Theta_x", "Row four: the moment about x collects the slide in y and the "
                     "rotation about x."),
                    (r"M_y = -K_{CM} S_x + K_M\Theta_y", "Row five: the moment about y, with a minus sign this time."),
                    (r"Q = K_Q\,\Theta_z", "And row six: torque depends only on twist.")],
                   intro="Let's multiply the matrix out, one row at a time. This is guide page 51.",
                   kind="thesis", box_last=False, size=40)

        self.why("Why are there so many zeros?",
                 ["A circular caisson in soil that is the same in every horizontal direction is **axially "
                  "symmetric**.",
                  "A vertical push cannot then make a sideways force or a tilt: **no horizontal direction is "
                  "preferred**. And a twist makes only a torque.",
                  "So the **vertical and torsional modes stand alone**.",
                  "Lateral and rocking modes link only in **matching pairs**: a slide along x with a rotation about "
                  "y (both move the slices along x), and a slide along y with a rotation about x.",
                  "And since x and y are identical, both pairs share **K_H, K_M and the coupling values** "
                  "(guide p. 51)."])

        self.why("Why does the coupling carry a minus sign in the H_x and M_y rows, but a plus in the H_y and "
                 "M_x rows?",
                 ["Go back to Eq. 2.3: a slice at depth z moves by **s_x = S_x + zΘ_y** and **s_y = S_y − zΘ_x**.",
                  "So a positive **Θ_y** pushes the deeper slices in **+x**, like a positive S_x.",
                  "But a positive **Θ_x** pushes them in **−y**.",
                  "That one sign difference, inherited from the right-hand rule with z pointing down, is the "
                  "whole story (guide pp. 51–52)."])

        # ---------------- why K_C negative
        self.header("3.1 Why is K_C negative?")
        self.tag("derivation")
        g = ground(width=6.4, top=0.9, depth=3.8, x0=-3.4)
        cs = caisson_section(D=1.8, L=2.4, t=0.07, lid=0.14, top_y=1.3).shift(LEFT * 3.4)
        rp = Dot([-3.4, 1.16, 0], color=GOLD, radius=0.08)
        push = Arrow([-5.6, 1.16, 0], [-3.5, 1.16, 0], buff=0, color=GOLD, stroke_width=6)
        pl = Tex_("H_x", size=32, color=GOLD).next_to(push, UP, buff=0.05)
        self.play(FadeIn(g), FadeIn(cs), FadeIn(rp), run_time=1.0)
        self.say("Here's a really nice piece of reasoning from the guide. In thesis Table 3.2, K C over G D squared "
                 "is about minus 1.6. Negative! Why?")
        self.say("Push RP in plus x, while holding the caisson upright.", GrowArrow(push), FadeIn(pl))
        res = VGroup(*[Arrow([-2.4, y, 0], [-3.2, y, 0], buff=0, color=ORANGE, stroke_width=4)
                       for y in [0.6, 0.0, -0.6]])
        self.say("The soil pushes back, in minus x, but at points below RP: along the skirt and under the base.",
                 LaggedStart(*[GrowArrow(a) for a in res], lag_ratio=0.2))
        spin = curly_arrow([-3.4, 0.3, 0], radius=0.9, start=PI * 0.9, angle=-PI * 0.6, color=RED)
        self.say("A force at the top, resisted lower down. That's a couple! On its own it would rotate the caisson "
                 "so that its top moves further than its bottom: a negative theta y.", Create(spin))
        steps = bullets(["To stop that rotation we must **apply a positive M_y**.",
                         "Row 5: **M_y = −K_CM S_x**.",
                         "Positive M_y for positive S_x needs **K_CM below zero**."],
                        width_chars=36, size=24).move_to([2.9, 0.4, 0])
        self.say("To hold the caisson upright, we must apply a positive moment M y. Now read row five: M y equals "
                 "minus K C M times S x. A positive M y for a positive S x needs K C M to be negative.",
                 FadeIn(steps, lag_ratio=0.3), run_time=2.5)
        punch = self.box("interpretation", "The sign is a consequence of **placing RP at the lid**, above the "
                         "centre of the soil resistance (guide p. 52).", width_chars=36, size=22)
        punch.next_to(steps, DOWN, buff=0.4)
        self.say("So the minus sign isn't mysterious at all. It's a consequence of placing RP at the lid, above the "
                 "centre of the soil resistance. Move RP down to that centre and the coupling would vanish.",
                 FadeIn(punch))
        self.clear_stage()
        self.check("If RP were moved down to the depth where the lateral soil resistance acts, what would happen "
                   "to the coupling K_C?",
                   options=["It would double", "It would become about zero", "It would become positive and large",
                            "Nothing; coupling is a soil property"],
                   correct=1,
                   explanation=["It would become about zero. The coupling exists because the push and the "
                                "resistance act at different heights. Line them up and the couple disappears. "
                                "That's why coupling is a property of where you put RP, not only of the soil."])
        self.recap(["Def 3.1: stiffness coefficient = load (per length) ÷ displacement.",
                    "Capital K is global at RP; small k is local. Skirt k has one power of D fewer.",
                    "Eq 3.1: six distinct numbers, K_V, K_Q, K_H, K_M, K_CH, K_CM.",
                    "Zeros from axial symmetry; ± signs from s_y = S_y − zΘ_x.",
                    "K_C below zero because RP sits above the soil resistance."],
                   next_up="A number example: how much does coupling add to a caisson's sideways movement?")


# =====================================================================================
class S02_CouplingExample(C3Base):
    SECTION = "3.1 Worked example: coupling under a horizontal load"

    def construct(self):
        self.hook("Push a caisson sideways. Does it just slide, or does it tilt as well?",
                  ["Let's put real numbers in.",
                   "We push a caisson sideways with a thousand kilonewtons and no moment. Does it just slide? "
                   "Or does it tilt too, and by how much?",
                   "Make a guess now: how much extra movement could the coupling add? Five percent? Fifty?"])
        self.section("Section 2", "Coupling, in numbers", "worked example with thesis Table 3.2 values · guide p. 52")
        self.objectives(["Solve the coupled H–M rows of Eq. 3.1 for a pure horizontal load.",
                         "See how much the coupling changes the movement, and which way the caisson tilts."])
        self.board("Worked example: H_x = 1000 kN, no moment",
                   [(r"G D = 10\,000\times 10 = 100\,000\ \mathrm{kN/m}", "First the scale: G D is a hundred "
                     "thousand kilonewtons per metre."),
                    (r"K_H=4.66\,GD=466\,000\ \mathrm{kN/m},\quad K_M=2.14\,GD^3=21.4\times10^6\ \mathrm{kNm/rad}",
                     "From Table 3.2: K H is 4.66 G D, which is 466 thousand kilonewtons per metre. K M is 2.14 G D "
                     "cubed, 21.4 million kilonewton metres per radian."),
                    (r"K_C=-1.63\,GD^2=-1.63\times 10^6\ \mathrm{kN/rad}", "And K C is minus 1.63 G D squared, minus "
                     "1.63 million kilonewtons per radian."),
                    (r"\begin{pmatrix}1000\\0\end{pmatrix}=\begin{pmatrix}K_H & -K_C\\ -K_C & K_M\end{pmatrix}"
                     r"\begin{pmatrix}S_x\\ \Theta_y\end{pmatrix}",
                     "Now the two coupled rows, one and five. H x is a thousand, M y is zero."),
                    (r"S_x = 2.93\ \mathrm{mm},\qquad \Theta_y=-2.23\times10^{-4}\ \mathrm{rad}",
                     "Solve the two-by-two system, and you get S x equal to 2.93 millimetres, and theta y equal to "
                     "minus 2.23 times ten to the minus four radians.")],
                   given=[r"L/D=0.5,\ \nu=0.2,\ D=10\ \mathrm{m},\ G=10\ \mathrm{MPa}"],
                   find=r"S_x,\ \Theta_y",
                   intro="Take L over D equal to 0.5, nu equal to 0.2, a ten metre caisson, and a soil shear "
                         "modulus of ten megapascals. These are the thesis Table 3.2 stiffnesses with an assumed size "
                         "and soil.",
                   kind="illustration")
        self.board("What the coupling does",
                   [(r"\text{no coupling: } S_x = H_x/K_H = 2.15\ \mathrm{mm}", "Compare with what we'd get if we "
                     "ignored coupling: H x over K H, just 2.15 millimetres."),
                    (r"2.93/2.15 \approx 1.36\ \Rightarrow\ \text{coupling adds about } 36\%",
                     "So the coupling adds about thirty-six percent to the horizontal movement. Thirty-six percent! "
                     "How did your guess do?"),
                    (r"s_x(z)=S_x+z\Theta_y = 2.93 - 0.223\,z\ \ \mathrm{mm}", "The negative rotation means the "
                     "caisson leans: each metre of depth moves 0.223 millimetres less."),
                    (r"s_x(5\ \mathrm{m}) = 2.93-5\times0.223 = 1.81\ \mathrm{mm}", "So the tip, five metres down, "
                     "moves only 1.81 millimetres.")],
                   intro="Now the interesting part.", kind="illustration")
        # picture of the leaning caisson
        self.header("3.1 The caisson slides and leans")
        self.tag("illustration")
        g = ground(width=7.0, top=1.0, depth=4.0, x0=-2.5)
        cs = caisson_section(D=2.0, L=2.6, t=0.08, lid=0.16, top_y=1.4).shift(LEFT * 2.5)
        self.play(FadeIn(g), FadeIn(cs), run_time=1.0)
        piv = np.array([-2.5, 1.24, 0])
        self.say("Here's what it looks like, hugely exaggerated. The whole caisson slides to the right, and at the "
                 "same time leans so its top moves further than its tip.",
                 cs.animate.shift(RIGHT * 0.5).rotate(-0.12, about_point=piv + RIGHT * 0.5), run_time=2.5)
        msg = bullets(["Top moves **2.93 mm**", "Tip moves **1.81 mm**",
                       "Ignoring coupling would predict **2.15 mm** everywhere"],
                      width_chars=30, size=24).move_to([3.6, 0.4, 0])
        self.say("Top 2.93 millimetres, tip 1.81. If we'd ignored the coupling, we'd have predicted a uniform "
                 "2.15 millimetres, and been wrong at both ends.", FadeIn(msg, lag_ratio=0.3))
        self.clear_stage()
        self.why("Why does it matter in design whether the top moves 2.15 or 2.93 mm?",
                 ["Serviceability limits are set on the **tower's tilt and movement at the seabed**; a 36% "
                  "error is large.",
                  "The foundation stiffness feeds the **natural frequency** of the turbine; an over-stiff "
                  "foundation predicts too high a frequency.",
                  "So the coupling is not a detail: **leave it out and the foundation looks stiffer than it is** "
                  "(our interpretation)."])
        self.check("With a pure horizontal load at RP and K_C below zero, which way does the caisson rotate?",
                   options=["Θ_y positive: the tip moves further than the top",
                            "Θ_y negative: the top moves further than the tip",
                            "No rotation, because there is no moment"],
                   correct=1,
                   explanation=["Theta y is negative, so the top moves further than the tip. There's no applied "
                                "moment, but the soil resists below RP, so the load and the resistance make a "
                                "couple."])
        self.recap(["Coupled rows 1 and 5: solve a 2×2 system for S_x and Θ_y.",
                    "Example: S_x = 2.93 mm instead of 2.15 mm, about 36% more.",
                    "Θ_y = −2.23×10⁻⁴ rad: the tip at 5 m moves only 1.81 mm.",
                    "Coupling makes the foundation softer than K_H alone suggests."],
                   next_up="Zooming in: the springs on each slice, and their own coupling terms.")


# =====================================================================================
class S03_LocalSprings(C3Base):
    SECTION = "3.1 Eqs 3.2–3.3: the local springs"

    def construct(self):
        self.hook("Can one slice of soil couple a slide to a tilt, all by itself?",
                  ["Now we zoom in from the whole caisson to a single slice.",
                   "We just saw the whole caisson couple sliding to tilting. But can a single thin slice do that "
                   "on its own?",
                   "The earlier caisson models said no. The 3D analyses say yes. Let's see why."])
        self.section("Section 3", "The local springs", "thesis Eqs 3.2 and 3.3 · guide pages 52 to 53")
        self.objectives(["Write the local spring matrices of Eqs 3.2 and 3.3.",
                         "Say in words what each of the six local springs measures.",
                         "Explain why local coupling springs can exist."])
        self.header("3.1 Eqs 3.2–3.3: every slice gets its own stiffness matrix")
        self.tag("thesis")
        e2 = Tex_(r"\vec p^{\,\mathrm{skirt}}=\mathbf k^{\mathrm{skirt}}\,\vec s", size=44)
        e3 = Tex_(r"\vec p^{\,\mathrm{base}}=\mathbf k^{\mathrm{base}}\,\vec s^{\,\mathrm{base}}", size=44)
        n2 = eq_label("3.2")
        n3 = eq_label("3.3")
        g2 = VGroup(e2, n2).arrange(RIGHT, buff=0.4)
        g3 = VGroup(e3, n3).arrange(RIGHT, buff=0.4)
        VGroup(g2, g3).arrange(RIGHT, buff=1.4).move_to([0, 2.0, 0])
        self.say("In linear elastic soil, the skirt and base reactions are linear in the slice displacements. "
                 "Equation 3.2 for the skirt, Equation 3.3 for the base.", Write(g2), Write(g3), run_time=2.5)
        rows_m = [["k_h", "0", "0", "0", "-k_{ch}", "0"],
                  ["0", "k_h", "0", "k_{ch}", "0", "0"],
                  ["0", "0", "k_v", "0", "0", "0"],
                  ["0", "k_{cm}", "0", "k_m", "0", "0"],
                  ["-k_{cm}", "0", "0", "0", "k_m", "0"],
                  ["0", "0", "0", "0", "0", "k_q"]]
        mat = matrix_tex(rows_m, size=30, h_buff=1.0, v_buff=0.6, color=ACCENT).move_to([0, -0.6, 0])
        lab = Tex_(r"\mathbf k^{\mathrm{skirt}},\ \mathbf k^{\mathrm{base}} = ", size=36).next_to(mat, LEFT, buff=0.2)
        self.say("And here's the beautiful thing: both local matrices have exactly the same pattern as the global "
                 "matrix K e, just with lower-case coefficients. Same zeros, same signs.", Create(mat), FadeIn(lab),
                 run_time=2.5)
        cap = src("For the skirt: reactions per metre at depth z. For the base: concentrated reactions at z = L. "
                  "Guide pp. 52–53").to_edge(DOWN, buff=1.35)
        self.play(FadeIn(cap))
        self.say("For the skirt, the reactions are per metre of skirt at depth z. For the base, they're "
                 "concentrated reactions at the skirt tip, z equals L.")
        self.clear_stage()

        # ---------------- each spring in words
        self.header("3.1 What each local spring measures")
        self.tag("thesis")
        rows = table([["Spring", "What it measures (guide p. 53)"],
                      ["k_v", "vertical shear on the outer skirt, or bearing pressure under the base, per unit "
                              "vertical movement"],
                      ["k_q", "circumferential shear × lever arm, per unit twist"],
                      ["k_h", "sideways push and side shear, per unit horizontal slide"],
                      ["k_m", "moment per unit tilt: skirt shear up on one side and down on the other; or base "
                              "pressure rising on one side, falling on the other"],
                      ["k_ch", "horizontal reaction when the slice **tilts without sliding**"],
                      ["k_cm", "moment reaction when the slice **slides without tilting**"]],
                     [1.6, 9.6], size=21)
        self.play(FadeIn(rows), run_time=1.0)
        self.say("Let's read them in words. k v: the vertical shear the soil applies to the outer skirt, or the "
                 "vertical bearing pressure under the base, per unit vertical movement.")
        self.say("k q: the circumferential shear around the skirt, or under the base, times its lever arm, per unit "
                 "twist.")
        self.say("k h: the sideways push and side shear per unit horizontal slide.")
        self.say("k m: the moment per unit tilt. On the skirt it comes from vertical shear acting up on one side "
                 "and down on the other, exactly the tilting friction of Chapter 2. On the base, from bearing "
                 "pressure rising on one side and falling on the other.")
        self.say("And the two new ones. k c h: the horizontal reaction produced when the slice tilts without "
                 "sliding. k c m: the moment reaction produced when the slice slides without tilting.")
        self.clear_stage()

        # ---------------- background: why local coupling can exist
        self.header("Background: why can a single slice couple?")
        self.tag("background")
        g = ground(width=6.2, top=1.6, depth=4.4, x0=-3.3)
        sk_l = Rectangle(width=0.1, height=3.0, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([-4.3, 0.1, 0])
        sk_r = sk_l.copy().move_to([-2.3, 0.1, 0])
        band = Rectangle(width=2.1, height=0.5, color=GOLD, stroke_width=3).move_to([-3.3, 0.1, 0])
        self.play(FadeIn(g), FadeIn(sk_l), FadeIn(sk_r), Create(band), run_time=1.0)
        self.say("Here's the physical reason, which is background reasoning from the guide, not a thesis claim. "
                 "The soil doesn't know it's been cut into slices!")
        up = Arrow([-4.75, -0.4, 0], [-4.75, 0.6, 0], buff=0, color=ACCENT, stroke_width=5)
        dn = Arrow([-1.85, 0.6, 0], [-1.85, -0.4, 0], buff=0, color=ACCENT, stroke_width=5)
        side = VGroup(*[Arrow([-5.6, y, 0], [-4.9, y, 0], buff=0, color=ORANGE, stroke_width=4) for y in [0.0, 0.3]])
        self.say("A tilting slice drags the soil up on one side and down on the other.", GrowArrow(up), GrowArrow(dn))
        self.say("In a continuum, that shearing also changes the sideways stress on the skirt. So a tilt produces "
                 "a horizontal reaction: that's k c h.", LaggedStart(*[GrowArrow(a) for a in side], lag_ratio=0.2))
        txt = bullets(["**Tilt → horizontal reaction:** k_ch",
                       "**Slide → vertical stresses of opposite sign on the leading and trailing faces → a "
                       "moment:** k_cm",
                       "Earlier caisson Winkler models **left both out**"],
                      width_chars=34, size=23).move_to([3.1, 0.3, 0])
        self.say("And a sliding slice shears the soil, producing vertical stresses of opposite sign on its leading "
                 "and trailing faces. Those add up to a moment: k c m. The local coupling springs package these "
                 "cross effects, and the earlier caisson models simply left them out.",
                 FadeIn(txt, lag_ratio=0.3), run_time=3)
        self.clear_stage()
        self.why("If a slice is so thin, why doesn't its coupling just vanish?",
                 ["Each spring is a reaction **per metre of skirt**, so thinness is already divided out.",
                  "What matters is whether a slide produces a moment **per metre**; in a continuum it does, "
                  "because the soil around the slice is sheared in 3D.",
                  "The 3DFE results (thesis Fig. 3.4) show **k_ch and k_cm clearly non-zero** for the skirt and "
                  "the base (guide p. 57)."])
        self.recap(["Eqs 3.2–3.3: p = k s for each skirt slice and for the base.",
                    "Local matrices have the same pattern as K_e, with k_v, k_q, k_h, k_m, k_ch, k_cm.",
                    "k_ch: horizontal reaction from a tilt; k_cm: moment from a slide.",
                    "They exist because the soil is a continuum; older models ignored them."],
                   next_up="Adding the slices up: where the lever arms and the L³ come from.")


# =====================================================================================
class S04_SumUp(C3Base):
    SECTION = "3.1 Eqs 3.4–3.9: from local springs to global stiffness"

    def construct(self):
        self.hook("Double the skirt length. Does the rocking stiffness double, quadruple, or more?",
                  ["Here's a design question with a surprising answer.",
                   "If you double the skirt length of a caisson, what happens to the skirt's contribution to its "
                   "rocking stiffness? Double? Four times?",
                   "Hold your answer. In about five minutes we'll derive it."])
        self.section("Section 4", "How the springs add up", "thesis Eqs 3.4 to 3.9 · guide pages 53 to 54")
        self.objectives(["Derive Eqs 3.4–3.9 from K = J^T k J (Eq. 2.14).",
                         "Explain why K_M collects lever arms squared.",
                         "Notice what K_M depends on, and what K_CH and K_CM differ in."])
        self.header("3.1 The recipe from Chapter 2")
        self.tag("thesis")
        e = Tex_(r"\mathbf K=\mathbf J_{\mathrm{base}}^\top\mathbf k^{\mathrm{base}}\mathbf J_{\mathrm{base}}"
                 r"+\int_0^L\mathbf J^\top\mathbf k^{\mathrm{skirt}}\mathbf J\,dz", size=46).move_to([0, 1.6, 0])
        n = eq_label("2.14").next_to(e, RIGHT, buff=0.3)
        self.say("Remember Equation 2.14: the global stiffness of a rigid caisson is the base spring carried up to "
                 "RP, plus the integral down the skirt of J transpose k J.", Write(e), FadeIn(n), run_time=2.5)
        e2 = Tex_(r"\vec s = \mathbf J\vec S:\quad s_x = S_x + z\,\Theta_y", size=40, color=ACCENT).next_to(e, DOWN,
                                                                                                        buff=0.6)
        self.say("And J is the matrix that moves RP's displacements down to depth z. For example, s x equals S x "
                 "plus z theta y.", Write(e2))
        plan = para("Expand the right-hand side, and match it **term by term** with K_e of Eq. 3.1.",
                    width_chars=50, size=26).next_to(e2, DOWN, buff=0.6)
        self.say("So all we do is expand the right-hand side, and match it term by term with K e from Equation "
                 "3.1. Let's do the matching for the x–theta y pair.", FadeIn(plan))
        self.clear_stage()
        self.board("Derivation: entries (1,1), (5,5), (1,5), (5,1) of J^T k J",
                   [(r"\text{col 1 of }\mathbf J=[1,0,0,0,0,0]^\top,\qquad \text{col 5 of }\mathbf J=[z,0,0,0,1,0]^\top",
                     "Column one of J is just a one in the first place. Column five is z in the first place and one "
                     "in the fifth, because s x equals S x plus z theta y."),
                    (r"(1,1):\ k_h", "The one-one entry is simply k h. That gives Equation 3.6."),
                    (r"(5,5):\ k_h z^2-(k_{ch}+k_{cm})\,z+k_m", "The five-five entry: k h z squared, minus k c h plus "
                     "k c m times z, plus k m. That's the integrand of Equation 3.7."),
                    (r"(1,5):\ k_h z-k_{ch},\qquad (5,1):\ k_h z-k_{cm}", "The off-diagonal entries: k h z minus k c h, "
                     "and k h z minus k c m."),
                    (r"\mathbf K_e\text{ has }-K_{CH},\,-K_{CM}\text{ there}\ \Rightarrow\ \text{Eqs 3.8, 3.9}",
                     "And since K e has minus K C H and minus K C M in those places, Equations 3.8 and 3.9 follow. "
                     "The base terms are the same with z replaced by L.")],
                   intro="This derivation is worked in the guide, page 54. Let's take four entries of J transpose "
                         "k J.", kind="derivation")
        # ---------------- the six results
        self.header("3.1 Eqs 3.4–3.9: the six global stiffnesses")
        self.tag("thesis")
        eqs = VGroup(
            Tex_(r"K_V=\int_0^L k^{s}_v\,dz+k^{b}_v", size=32),
            Tex_(r"K_Q=\int_0^L k^{s}_q\,dz+k^{b}_q", size=32),
            Tex_(r"K_H=\int_0^L k^{s}_h\,dz+k^{b}_h", size=32),
            Tex_(r"K_M=\int_0^L\!\big[(k^s_{ch}-k^s_h z)(-z)+k^s_m-k^s_{cm}z\big]dz+(k^b_{ch}-k^b_hL)(-L)+k^b_m-k^b_{cm}L",
                 size=30),
            Tex_(r"K_{CH}=\int_0^L (k^s_{ch}-k^s_h z)\,dz+k^b_{ch}-k^b_hL", size=32),
            Tex_(r"K_{CM}=\int_0^L (k^s_{cm}-k^s_h z)\,dz+k^b_{cm}-k^b_hL", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([-0.4, 0.2, 0])
        if eqs.width > 12.4:
            eqs.scale_to_fit_width(12.4)
        nums = VGroup(*[eq_label(f"3.{i}").next_to(eqs[i - 4], RIGHT, buff=0.3).set_x(6.4) for i in range(4, 10)])
        key = src("s = skirt, b = base · guide pp. 53–54").to_edge(DOWN, buff=1.35)
        self.play(LaggedStart(*[Write(m) for m in eqs], lag_ratio=0.25), FadeIn(nums), FadeIn(key), run_time=4)
        self.say("Here are all six, thesis Equations 3.4 to 3.9. In each, the integral covers the whole skirt "
                 "expression up to d z, and the base terms are added after.")
        self.say("Vertical, torsional and lateral: simply the springs added down the skirt, plus the base spring.",
                 Indicate(VGroup(eqs[0], eqs[1], eqs[2]), color=GOLD))
        self.say("Rocking stiffness K M also collects the lateral springs times their lever arm squared: z squared "
                 "down the skirt and L squared at the base.", Indicate(eqs[3], color=GOLD))
        self.say("And the couplings collect the lateral springs times their lever arm once, plus the local coupling "
                 "springs.", Indicate(VGroup(eqs[4], eqs[5]), color=GOLD))
        self.clear_stage()

        self.why("Look closely at Eq. 3.7. Which combination of coupling springs does K_M depend on?",
                 ["In the (5,5) entry the couplings appear only as **(k_ch + k_cm) z**.",
                  "So K_M depends on the coupling springs **only through their sum**.",
                  "Keep this in mind: in Section 15 we'll replace k_ch and k_cm by their **average**, and this is "
                  "exactly why K_M will not change.",
                  "And K_CH and K_CM differ **only in which coupling spring** they contain (guide p. 54)."])

        # ---------------- constant springs and the L^3
        self.board("Constant springs: where the L³ comes from",
                   [(r"K_H = k^s_h L + k^b_h", "If the springs are constant with depth, the integrals are easy. K H "
                     "is k h times L plus the base spring."),
                    (r"\int_0^L k^s_h z^2\,dz = k^s_h\,\frac{L^3}{3}", "But in K M the lateral skirt spring is "
                     "multiplied by z squared, and the integral of z squared is L cubed over three."),
                    (r"\text{lateral part of }K_M = k^s_h\frac{L^3}{3}+k^b_h L^2", "So the lateral springs contribute "
                     "k h L cubed over three, plus the base spring times L squared. This form comes back in Equation "
                     "3.30."),
                    (r"L\to 2L:\quad K_H\text{ part}\times 2,\qquad K_M\text{ part}\times 2^3 = 8",
                     "Double the skirt length: the skirt's contribution to K H doubles, but its lateral contribution "
                     "to rocking stiffness goes up eight times!")],
                   intro="Now back to the opening puzzle.", kind="derivation")
        self.header("3.1 Why deep springs dominate rocking")
        self.tag("interpretation")
        ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=4.5, y_length=3.0,
                  axis_config=dict(color=MUTED, include_tip=False)).move_to([-3.0, -0.2, 0])
        xl = Tex_("z/L", size=28, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.2)
        c1 = ax.plot(lambda t: 1.0, color=ACCENT, stroke_width=4)
        c2 = ax.plot(lambda t: t * t, color=GOLD, stroke_width=4)
        l1 = Tex_(r"K_H\text{ weight}: 1", size=26, color=ACCENT).next_to(ax, UP, buff=0.1).shift(LEFT * 0.6)
        l2 = Tex_(r"K_M\text{ weight}: z^2", size=26, color=GOLD).next_to(ax, UP, buff=0.1).shift(RIGHT * 1.4)
        self.play(Create(ax), FadeIn(xl), run_time=0.8)
        self.say("Picture the weight each depth gets. In K H, every metre of skirt counts the same.",
                 Create(c1), FadeIn(l1))
        self.say("In K M, a metre of skirt counts with the square of its depth. The top barely matters; the bottom "
                 "counts most.", Create(c2), FadeIn(l2))
        txt = para("A spring at the **tip** of the skirt counts **L² times more** for rocking than for sliding. "
                   "Getting the deep springs right is what gets K_M right.", width_chars=34,
                   size=24).move_to([3.4, 0.0, 0])
        self.say("So a spring at the tip of the skirt counts L squared times more for rocking than for sliding. "
                 "Getting the deep springs right is what gets K M right. We'll see this matter twice later in the "
                 "chapter.", FadeIn(txt))
        self.clear_stage()
        self.check("A caisson's skirt length goes from 5 m to 10 m. By what factor does the skirt's lateral "
                   "contribution to K_M change, if k_h is constant?",
                   options=["2", "4", "8", "16"], correct=2,
                   explanation=["Eight. The lateral skirt part of K M is k h times L cubed over three, and two "
                                "cubed is eight."])
        self.recap(["Expanding K = J^T k J and matching with K_e gives Eqs 3.4–3.9.",
                    "K_V, K_Q, K_H: springs summed down the skirt + base spring.",
                    "K_M adds k_h z² (and k_h L² at the base); K_C adds k_h z once.",
                    "K_M depends on the couplings only through k_ch + k_cm.",
                    "Constant springs: K_M lateral part = k_h L³/3 + k_h(base) L²; doubling L gives ×8."],
                   next_up="Why the earlier caisson models weren't good enough.")
