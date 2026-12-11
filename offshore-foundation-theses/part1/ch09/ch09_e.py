"""Part I, Chapter 9 (scenes 18-21): spring-level quantities (Definitions 9.3-9.5), the spring capacities
(Eqs 9.19-9.26), associated flow at the spring level (Figs 9.13-9.14) and the trends of the spring yield
surfaces with the skirt-to-base load hand-over (Figs 9.15-9.23).

Source: guide pp. 162-166 (thesis Sections 9.2.3-9.2.4). The limits of the fitted capacities, the plausibility
checks (N ~ 9, pile lateral 9-12, 1/pi), the V0 and Q0 sums, the normality background and the hand-over
interpretation are the guide's additions (marked)."""
from ch09_common import *  # noqa: F401,F403


# =====================================================================================
class S18_SpringDefs(C9Base):
    SECTION = "9.2.3 Spring quantities: Definitions 9.3-9.5"

    def construct(self):
        self.hook("The caisson carries zero moment. So the springs carry zero moment too, right? Wrong. Why?",
                  ["The global capacities describe the whole caisson.",
                   "oxCaisson-LEPP needs something finer: the capacity of every spring.",
                   "So we need a new, lower case vocabulary. Three definitions."])
        self.section("Section 18", "From the caisson to each spring",
                     "thesis Section 9.2.3 · Definitions 9.3–9.5 · Fig. 9.12 · guide pp. 162–163")
        self.header("9.2.3 · Recap of the springs (Chapter 2; guide p. 162)")
        self.tag("thesis")
        soil = Rectangle(width=7, height=3.6, color=SOIL, fill_color=SOIL, fill_opacity=0.18).shift(DOWN * 1.0)
        lid = Line(LEFT * 1.0, RIGHT * 1.0, color=STEEL, stroke_width=10).move_to(soil.get_top())
        sk = VGroup(Line(lid.get_left(), lid.get_left() + DOWN * 2.2, color=STEEL, stroke_width=5),
                    Line(lid.get_right(), lid.get_right() + DOWN * 2.2, color=STEEL, stroke_width=5))
        slices = VGroup(*[VGroup(Line(lid.get_left() + DOWN * (0.3 + 0.45 * k) + LEFT * 0.6,
                                      lid.get_left() + DOWN * (0.3 + 0.45 * k), color=GOLD, stroke_width=3),
                                 Line(lid.get_right() + DOWN * (0.3 + 0.45 * k),
                                      lid.get_right() + DOWN * (0.3 + 0.45 * k) + RIGHT * 0.6, color=GOLD,
                                      stroke_width=3)) for k in range(4)])
        base = Line(lid.get_left() + DOWN * 2.2, lid.get_right() + DOWN * 2.2, color=PURPLE, stroke_width=6)
        ls = T("skirt springs: per metre, outer perimeter", size=22, color=GOLD).to_edge(LEFT, buff=0.5).shift(UP)
        lb = T("base spring: skirt-tip level, plug included", size=22, color=PURPLE).to_edge(RIGHT, buff=0.4
                                                                                           ).shift(DOWN * 2.6)
        self.play(FadeIn(soil), Create(lid), Create(sk))
        self.say("A quick reminder from Chapter 2. Each skirt slice and the base carry six soil reactions: a "
                 "torsional reaction q, a vertical reaction v, two lateral reactions h and two moment reactions m.")
        self.say("Skirt reactions sum the soil tractions around the outer perimeter, per metre of skirt.",
                 FadeIn(slices), FadeIn(ls))
        self.say("Base reactions sum them over the base area at skirt tip level, soil plug included.", Create(base),
                 FadeIn(lb))
        self.clear_stage()
        self.definition("Definition 9.3 — q₀, v₀, h₀, m₀",
                        "The uniaxial capacities of the torsional, vertical, lateral and moment soil reactions: the "
                        "limiting value of one reaction when the others are zero (e.g. q₀ is the limit of q for "
                        "v = h = m = 0).",
                        spoken="Definition 9.3. q nought, v nought, h nought and m nought are the uniaxial capacities "
                               "of the torsional, vertical, lateral and moment soil reactions. Like their global "
                               "twins, each is the limiting value of one reaction when the others are zero.",
                        note="Skirt and base versions of each. [S18 Def. 9.3; G p. 162]")
        self.why("Then why not read h₀ and m₀ from the runs that gave H₀ and M₀?",
                 ["In the **H₀ run** the caisson carries **zero global moment**...",
                  "...but the **local** moment reactions are **not zero**: skirt and base resist with moments that "
                  "**balance** about the lid.",
                  "So in general **α_HM′ ≠ α_hm′**, and **H₀** isn't a pure-h state for any spring.",
                  "Instead: read **h₀, m₀** where the **hm yield surface** crosses the **h and m axes**, with "
                  "**v = q = 0**."],
                 kind="BUT WHY?",
                 narration=["Here's the opening puzzle. In the run that gave H nought, the caisson carries zero "
                            "global moment.",
                            "But the local moment reactions aren't zero. The skirt and base each resist with moments, "
                            "and those balance about the lid.",
                            "So in general the global direction angle and the spring direction angle differ, and the "
                            "H nought run isn't a pure h state for any spring.",
                            "Instead, h nought and m nought are read where the h m yield surface crosses the h and m "
                            "axes, with v and q zero."])
        self.definition("Definition 9.4 — q̃, ṽ, h̃ᵢ, m̃ⱼ",
                        "The soil reactions divided by their uniaxial capacities: q̃ = q/q₀, ṽ = v/v₀, h̃ᵢ = hᵢ/h₀, "
                        "m̃ⱼ = mⱼ/m₀, with hᵢ and mⱼ along general axes i and j.",
                        formula=r"\tilde q=\frac q{q_0},\ \ \tilde v=\frac v{v_0},\ \ \tilde h_i=\frac{h_i}{h_0},\ \ "
                                r"\tilde m_j=\frac{m_j}{m_0}",
                        spoken="Definition 9.4. q tilde, v tilde, h tilde and m tilde are the soil reactions divided "
                               "by their uniaxial capacities, with skirt and base versions.",
                        note="[S18 Def. 9.4; G p. 163]")
        self.definition("Definition 9.5 — α_hm′",
                        "The reaction-level twin of α_HM′: the angle between the hᵢ axis and the m′ⱼ axis, which is "
                        "clockwise orthogonal to the mⱼ axis. α_hm′^skirt and α_hm′^base for the two springs.",
                        spoken="Definition 9.5. Alpha h m prime is the reaction level twin of alpha H M prime: the "
                               "angle between the h i axis and the m prime j axis, clockwise orthogonal to m j. One "
                               "for the skirt and one for the base.",
                        note="[S18 Def. 9.5; G p. 163]")
        self.header("9.2.3 · How the surfaces are shown (guide p. 163)")
        self.tag("thesis")
        b = bullets(["**hm contours**, called **hm yield surfaces**, in normalised reactions",
                     "3DFE in one or two quadrants; fitted surfaces drawn in **all four**",
                     "skirt surfaces calibrated from the **average limiting reactions along the skirt**, matching how "
                     "the Chapter 3 elastic springs were calibrated"], width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["Results are shown mainly as h m contours, called h m yield surfaces, in normalised reactions.",
                      "As before, symmetry meant the finite elements were run for one or two quadrants, but the "
                      "fitted surfaces are drawn in all four.",
                      "And because most of the elastic skirt springs were calibrated in Chapter 3 from the average "
                      "reactions along the skirt, the skirt yield surfaces were likewise calibrated from the average "
                      "limiting reactions along the skirt. Consistent bookkeeping."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.2.3 · Trends with embedment (Fig. 9.12; guide p. 163)")
        self.tag("thesis")
        t = table([["Spring", "rises with L/D", "falls slightly", "constant"],
                   ["Skirt", "h₀", "m₀", "v₀, q₀"],
                   ["Base", "v₀ (levels off beyond L/D = 1), h₀ (slightly, levels off)", "—", "m₀, q₀"]],
                  [1.8, 6.2, 2.2, 2.2], size=23)
        self.play(FadeIn(t))
        self.say("Figure 9.12 shows how the spring capacities change with embedment. For the skirt: as L over D grows, "
                 "the lateral capacity rises, the moment capacity falls slightly, and the vertical and torsional "
                 "capacities stay constant.")
        self.say("For the base: the vertical capacity rises and then levels off beyond L over D one, the lateral "
                 "capacity rises slightly and levels off too, and the moment and torsional capacities stay constant. "
                 "Next scene, we put numbers on all of that.")
        self.recap(["six reactions per spring: **q, v, hₓ, hᵧ, mₓ, mᵧ** (skirt per metre; base with plug)",
                    "**Def 9.3** capacities q₀…m₀; **h₀, m₀** read from the **hm surfaces**, not the H₀, M₀ runs",
                    "**Def 9.4** normalised reactions; **Def 9.5** α_hm′"],
                   next_up="Next: eight capacity formulas, and the physics hiding in them.")


# =====================================================================================
class S19_SpringCapacities(C9Base):
    SECTION = "9.2.3 Spring capacities: Eqs 9.19-9.26"

    def construct(self):
        self.hook("A deep foundation in clay has a bearing capacity factor of about 9. The fitted base spring levels "
                  "off at 9.43. Coincidence?",
                  ["Eight formulas, one per capacity.",
                   "Three are exact, five are curve fits, and they all share one shape.",
                   "Then we'll check them against textbook physics, and against the caisson's own capacities."])
        self.section("Section 19", "The spring capacities",
                     "thesis Section 9.2.3 · Eqs 9.19–9.26 · guide pp. 163–165")
        self.header("9.2.3 · Skirt springs, per metre (guide p. 163)   A_skirt = πD")
        self.tag("thesis")
        sk = VGroup(MathTex(r"\frac{v_0^{\rm skirt}}{A_{\rm skirt}s_u}=1\qquad(9.19)", font_size=36, color=INK),
                    MathTex(r"\frac{h_0^{\rm skirt}}{A_{\rm skirt}s_u}=1.11\big(1-e^{-0.75L/D}\big)+1.73\qquad(9.20)",
                            font_size=36, color=INK),
                    MathTex(r"\frac{m_0^{\rm skirt}}{A_{\rm skirt}Ds_u}=-0.171\big(1-e^{-1.32L/D}\big)+0.337\qquad"
                            r"(9.21)", font_size=36, color=INK),
                    MathTex(r"\frac{q_0^{\rm skirt}}{A_{\rm skirt}Ds_u}=0.5\qquad(9.22)", font_size=36, color=INK)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(UP, buff=1.4)
        self.say("The skirt springs, per metre of skirt. A skirt is pi D, the outer skirt area per metre. Vertical "
                 "capacity: exactly one. Equation 9.19.", Write(sk[0]))
        self.say("Lateral: 1.73 plus 1.11 times one minus e to the minus 0.75 L over D. Equation 9.20.", Write(sk[1]))
        self.say("Moment: 0.337 minus 0.171 times one minus e to the minus 1.32 L over D. Equation 9.21.",
                 Write(sk[2]))
        self.say("Torsion: exactly a half. Equation 9.22.", Write(sk[3]))
        self.clear_stage()
        self.header("9.2.3 · Base spring (guide pp. 163–164)   A_base = πD²/4")
        self.tag("thesis")
        bs = VGroup(MathTex(r"\frac{v_0^{\rm base}}{A_{\rm base}s_u}=3.8\big(1-e^{-2.19L/D}\big)+5.63\qquad(9.23)",
                            font_size=36, color=INK),
                    MathTex(r"\frac{h_0^{\rm base}}{A_{\rm base}s_u}=0.41\big(1-e^{-2.56L/D}\big)+1\qquad(9.24)",
                            font_size=36, color=INK),
                    MathTex(r"\frac{m_0^{\rm base}}{A_{\rm base}Ds_u}=0.73\qquad(9.25)", font_size=36, color=INK),
                    MathTex(r"\frac{q_0^{\rm base}}{A_{\rm base}Ds_u}=\frac13\qquad(9.26)", font_size=36, color=INK)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(UP, buff=1.4)
        self.say("And the base spring: vertical 5.63 plus 3.8 times one minus e to the minus 2.19 L over D. Lateral "
                 "one plus 0.41 times one minus e to the minus 2.56 L over D. Moment 0.73, and torsion a third.",
                 LaggedStart(*[Write(x) for x in bs], lag_ratio=0.3), run_time=4)
        n = self.box("thesis", "Eqs **9.19, 9.22, 9.26** are **analytical**; the others are **curve fits** to 3DFE "
                     "(dotted lines in Fig. 9.12).", width_chars=58, size=26).next_to(bs, DOWN, buff=0.45)
        self.say("Equations 9.19, 9.22 and 9.26 are analytical solutions. The other five are curve fits to the finite "
                 "element results.", FadeIn(n))
        self.clear_stage()
        self.board("One shape for every fit (guide p. 164)",
                   [(r"c(L/D)=c_0+c_1\big(1-e^{-\lambda L/D}\big)",
                     "Every fitted capacity has the form: starting value plus a rise, or fall, that saturates."),
                    (r"L/D=0:\ c=c_0;\qquad L/D\to\infty:\ c\to c_0+c_1",
                     "At L over D zero it equals c nought. For long skirts it tends to c nought plus c one."),
                    (r"\lambda:\ \text{how quickly; e.g. } e^{-2.19L/D}=e^{-1}\ \text{at}\ L/D=0.46",
                     "And lambda sets how quickly the change happens. For the base vertical capacity, lambda is 2.19, "
                     "so two thirds of the rise is done by L over D 0.46. That's the change then level off shape of "
                     "Figure 9.12.")],
                   kind="worked")
        self.header("9.2.3 · The capacities against L/D (our plot of Eqs 9.20–9.24)")
        self.tag("worked")
        ax = Axes(x_range=[0, 2, 0.5], y_range=[0, 10, 2], x_length=7.5, y_length=4.6,
                  axis_config=dict(color=MUTED, include_numbers=True, font_size=20)).shift(DOWN * 0.4 + LEFT * 1.2)
        xl = MathTex("L/D", font_size=30, color=INK).next_to(ax.x_axis, RIGHT)
        L = np.linspace(0, 2, 81)
        cv = curve(ax, L, sat(5.63, 3.8, 2.19, L), color=PURPLE)
        ch = curve(ax, L, sat(1.73, 1.11, 0.75, L), color=GOLD)
        chb = curve(ax, L, sat(1.0, 0.41, 2.56, L), color=ACCENT)
        lab = VGroup(T("v₀ base / (A_base sᵤ)", size=20, color=PURPLE), T("h₀ skirt / (A_skirt sᵤ)", size=20,
                                                                          color=GOLD),
                     T("h₀ base / (A_base sᵤ)", size=20, color=ACCENT)).arrange(DOWN, aligned_edge=LEFT
                                                                                ).to_edge(RIGHT, buff=0.4)
        self.play(FadeIn(ax), FadeIn(xl))
        self.say("Here are three of them drawn. The base vertical capacity in purple shoots up from 5.63 and flattens "
                 "out near 9.4.", Create(cv), FadeIn(lab[0]))
        self.say("The skirt lateral capacity in gold rises more gently. And the base lateral capacity in blue creeps "
                 "from one up to about 1.4.", Create(ch), Create(chb), FadeIn(lab[1:]))
        self.clear_stage()
        c0, cinf = spring_caps(0), {k: v for k, v in zip(["v", "h", "m", "hb"], [9.43, 2.84, 0.166, 1.41])}
        self.header("9.2.3 · Reading the limits (worked in the guide, p. 164)")
        self.tag("worked")
        t = table([["Capacity", "L/D = 0", "long skirt", "meaning"],
                   ["v₀ skirt", "1", "1", "πDsᵤ per metre: full sᵤ as friction outside"],
                   ["q₀ skirt", "0.5", "0.5", "same friction at lever arm D/2"],
                   ["q₀ base", "1/3", "1/3", "uniform sᵤ over a disc (App. A.3)"],
                   ["v₀ base", "5.63", "≈ 9.43", "surface footing → deep base"],
                   ["h₀ base", "1.00", "≈ 1.41", ""],
                   ["h₀ skirt", "1.73", "≈ 2.84", ""],
                   ["m₀ skirt", "0.337", "≈ 0.166", ""],
                   ["m₀ base", "0.73", "0.73", "= surface footing M₀/(ADsᵤ)"]], [2.2, 1.8, 2.0, 6.4], size=21)
        self.play(FadeIn(t))
        self.say("Reading the limits. The skirt vertical capacity is pi D s u per metre: the full undrained strength "
                 "acting as friction on the outer skirt. Inside, the plug moves with the rigid caisson, so it adds no "
                 "friction.")
        self.say("The skirt torque is that same friction acting around the circumference at lever arm D over two: "
                 "half. The base torque is uniform shear over a disc: a third, as for the footing.")
        self.say("The base vertical capacity starts at 5.63, the surface footing value, and levels off near 9.43. The "
                 "base lateral rises from one to about 1.41, the skirt lateral from 1.73 to about 2.84, and the skirt "
                 "moment falls from 0.337 to about 0.166. The base moment stays at 0.73, the footing's value.")
        self.clear_stage()
        self.why("Do these fitted numbers make physical sense? (background checks, guide p. 164)",
                 ["**Base, vertical:** a **deep** circular base in clay has **N_c ≈ 9**: soil can't heave to the "
                  "surface, it flows **around**. Plateau **9.43** fits.",
                  "**Skirt, lateral:** in units of **Dsᵤ** per metre: **1.73π = 5.4** to **2.84π = 8.9**. Long piles: "
                  "**9–12** at depth, less near the surface. Longer skirt ⇒ more deep zone ⇒ higher average.",
                  "**Skirt, moment:** full sᵤ as vertical friction, **up** one side, **down** the other: "
                  "**sᵤ(D/2)² ∫|cos θ| dθ = sᵤD²**, i.e. **1/π = 0.318**: close to **0.337**."],
                 kind="BUT DOES IT?",
                 narration=["Let's sanity check, with textbook physics the guide adds. Base, vertical: a deep circular "
                            "foundation in clay is classically given a bearing capacity factor of about nine, because "
                            "soil below a deep base can't heave up to the surface and must flow around it. The plateau "
                            "of 9.43 fits that picture. Not a coincidence!",
                            "Skirt, lateral: in units of D s u per metre, it runs from 1.73 pi, 5.4, to 2.84 pi, 8.9. "
                            "Classical solutions for a long pile in clay give about 9 to 12 at depth, where soil flows "
                            "round the pile, and less near the surface, where a wedge can lift. A longer skirt "
                            "averages over more of the deep zone, so it's higher.",
                            "Skirt, moment: imagine the full strength acting as vertical friction, upwards on one half "
                            "of the circumference and downwards on the other. The moment per metre is s u times D over "
                            "two squared, times the integral of the absolute value of cos theta, which is four. That's "
                            "s u D squared, or one over pi, 0.318, in our units. Close to the fitted 0.337 for short "
                            "skirts."])
        self.header("9.2.3 · A puzzle (worked in the guide, p. 164)")
        self.tag("worked")
        pz = self.box("caution", "No shear stress can exceed **sᵤ** on any plane, so shear on the horizontal base plane "
                      "alone can never exceed **sᵤA_base**. A fitted **h₀^base up to 1.41** shows the calibrated base "
                      "spring carries **more** than that plane's shear. The thesis reports the trend **without "
                      "discussing the mechanism**.", width_chars=58, size=26)
        self.say("A puzzle the guide points out. No shear stress can exceed s u on any plane, so the shear on the "
                 "horizontal base plane alone could never exceed s u times the base area. A fitted h nought of up to "
                 "1.41 therefore shows the calibrated base spring carries more than that plane's shear. Perhaps the "
                 "plug and the soil around the tip join in. The thesis reports the trend without discussing it.",
                 FadeIn(pz))
        self.clear_stage()
        rows = [["L/D", "h₀ˢ", "m₀ˢ", "v₀ᵇ", "h₀ᵇ", "v₀ᵇ + 4L/D", "3DFE V₀"]]
        ref = {0: "5.63", 0.25: "–", 0.5: "10.09", 1: "13.12", 2: "–"}
        for LD in (0, 0.25, 0.5, 1, 2):
            c = spring_caps(LD)
            rows.append([f"{LD:g}", f"{c['h_skirt']:.2f}", f"{c['m_skirt']:.3f}", f"{c['v_base']:.2f}",
                         f"{c['h_base']:.2f}", f"{V0_from_springs(LD):.2f}", ref[LD]])
        self.header("9.2.3 · Do the springs add up to the caisson? (worked in the guide, p. 164)")
        self.tag("worked")
        tb = table(rows, [1.0, 1.4, 1.5, 1.5, 1.4, 2.4, 2.0], size=22).shift(UP * 0.5)
        self.play(FadeIn(tb))
        self.say("Here are the capacities at the calibrated embedment ratios. Now the acid test. Under pure vertical "
                 "load, the caisson's capacity should be roughly the base capacity plus the skirt friction over the "
                 "length L.")
        eq = MathTex(r"\pi Ds_uL\Big/\Big(\tfrac{\pi D^2}{4}s_u\Big)=4\frac LD\ \Rightarrow\ 8.16+2=10.16\ (10.09),\ "
                     r"\ 9.00+4=13.00\ (13.12)", font_size=32, color=GOLD).next_to(tb, DOWN, buff=0.45)
        self.say("The skirt adds pi D s u L, which in units of A s u is four L over D. At L over D a half: 8.16 plus "
                 "two is 10.16, against 10.09 from the finite elements. At one: 9.00 plus four is 13.00, against "
                 "13.12. Within one per cent!", Write(eq))
        eq2 = MathTex(r"Q:\ \tfrac13+0.5\times4\frac LD=2\frac LD+\frac13\ \ \checkmark\ (\text{App. A.4})",
                      font_size=32, color=GREEN).next_to(eq, DOWN, buff=0.3)
        self.say("And torque adds up exactly the same way: a third plus a half times four L over D is two L over D "
                 "plus a third. Appendix A.4's exact result. The springs and the caisson agree.", Write(eq2))
        self.check("For L/D = 0.5, what does Eq. 9.23 give for v₀^base/(A_base sᵤ)?", ["5.63", "7.23", "8.16", "9.43"],
                   correct=2,
                   explanation=["5.63 plus 3.8 times one minus e to the minus 1.095. e to the minus 1.095 is about "
                                "0.335, so 3.8 times 0.665 is 2.53, and the total is 8.16."])
        self.recap(["skirt: **v₀ = 1**, **q₀ = 0.5** exact; **h₀** 1.73 → 2.84, **m₀** 0.337 → 0.166",
                    "base: **v₀** 5.63 → 9.43 (**N_c ≈ 9**), **h₀** 1 → 1.41, **m₀ = 0.73**, **q₀ = 1/3**",
                    "**c₀ + c₁(1 − e^{−λL/D})**; springs add up: **v₀ᵇ + 4L/D ≈ V₀**, **Q₀ = 2L/D + 1/3**"],
                   next_up="Next: a lucky break that halves the calibration work.")


# =====================================================================================
class S20_AssociatedFlow(C9Base):
    SECTION = "9.2.3 Associated flow at the spring level (Figs 9.13-9.14)"

    def construct(self):
        self.hook("To build a plasticity model you normally need two functions: where it yields, and which way it "
                  "flows. What if one function could do both jobs?",
                  ["Here's a finding that saves a huge amount of work.",
                   "The springs obey associated flow.",
                   "Let's see the evidence, and why it isn't actually a surprise."])
        self.section("Section 20", "Associated flow holds for the springs",
                     "thesis Section 9.2.3 · Figs 9.13–9.14 · guide p. 165")
        self.header("9.2.3 · The finding (guide p. 165)")
        self.tag("thesis")
        e = MathTex(r"d\vec u^{\,p}=d\lambda\,\frac{\partial g}{\partial\vec r},\qquad g=f\ \ \text{(associated)}",
                    font_size=46, color=GOLD).shift(UP * 1.5)
        self.play(Write(e))
        self.say("Associated flow was found to apply in soil reaction space. Remember the flow rule: the plastic "
                 "displacement increment is d lambda times the gradient of a plastic potential g. Associated means g "
                 "is the yield function f itself.")
        b = self.box("reason", "So **f** can also serve as the plastic potential **g**, and only **one function per "
                     "spring** has to be fitted. A big simplification of the calibration.", width_chars=56, size=27
                     ).next_to(e, DOWN, buff=0.6)
        self.say("That simplifies the calibration a great deal: the yield function can serve as the plastic "
                 "potential too, so only one function per spring has to be fitted.", FadeIn(b))
        self.clear_stage()
        self.header("9.2.3 · The evidence (Figs 9.13–9.14; L/D = 0.5, α = 0, Ṽ = Q̃ = 0)")
        self.tag("worked")
        ax = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 5.0, 5.0, r"\tilde h", r"\tilde m").shift(LEFT * 2.8 +
                                                                                                     DOWN * 0.3)
        a = blend(0.5, "skirt")
        fn = lambda h, m: eq927_hm(h, m, a)
        crv = poly_from_points(ax[0], section_HM(fn), color=GOLD)
        self.play(FadeIn(ax), Create(crv))
        pts = [p for p in section_HM(fn, n=16) if np.all(np.isfinite(p))]
        arrows = VGroup()
        for x, y in pts:
            g = np.array([(fn(x + 1e-5, y) - fn(x - 1e-5, y)), (fn(x, y + 1e-5) - fn(x, y - 1e-5))])
            g = g / np.linalg.norm(g) * 0.55
            arrows.add(Arrow(ax[0].c2p(x, y), ax[0].c2p(x, y) + np.array([g[0], g[1], 0]) * 1.7, buff=0,
                             color=ACCENT, stroke_width=3, tip_length=0.15))
        txt = bullets(["at the end of each swipe step the **loads had stabilised**",
                       "so the displacement increments **δsᵢ, δθⱼ** are **purely plastic**",
                       "drawn at their yield points, they point **approximately normal** to the surface",
                       "hm space for **skirt and base**; also skirt **m–v, m–q**, base **h–v, m–v**"],
                      width_chars=28, size=22).to_edge(RIGHT, buff=0.4)
        self.say("The evidence. At the end of each incremental swipe the loads had stabilised. So the displacement "
                 "increments there are purely plastic. For the skirt, these are the average plastic increments along "
                 "the skirt.", FadeIn(txt[0]), FadeIn(txt[1]))
        self.say("Drawn as arrows at their yield points, their directions are approximately normal to the yield "
                 "surfaces. Here's the idea, drawn on the skirt surface for L over D a half.",
                 LaggedStart(*[GrowArrow(x) for x in arrows], lag_ratio=0.1), FadeIn(txt[2]), run_time=3)
        self.say("The thesis shows this in h m space for both skirt and base, Figure 9.13, and in the skirt's m v and "
                 "m q spaces and the base's h v and m v spaces, Figure 9.14.", FadeIn(txt[3]))
        self.clear_stage()
        self.why("Why does a stabilised load mean the displacement is purely plastic?",
                 ["In a displacement-controlled step, **elastic displacement = load / stiffness**.",
                  "If the **load stops changing**, the **elastic** displacement stops changing.",
                  "So any **further** displacement must be **plastic**."],
                 kind="BUT HOW?")
        self.why("And why isn't associated flow a surprise? (background, standard plasticity)",
                 ["The soil was **given** an associated flow rule: plastic strain **normal** to the yield surface in "
                  "**stress** space (= **maximum plastic dissipation**).",
                  "Sum stresses into **resultant forces and moments**, and strains into the **matching displacements**: "
                  "the property is **inherited**.",
                  "The generalised loads that cause yield form a **convex set**, and generalised plastic displacements "
                  "are **normal** to its boundary.",
                  "Classical reason foundation envelopes on associated soil show normality. The 3DFE confirms it holds "
                  "**approximately** for the **averaged** skirt and base reactions too."],
                 kind="BUT WHY?")
        self.check("A load-controlled step ends with the reaction still rising. Can you treat that step's displacement "
                   "increment as purely plastic?",
                   ["Yes, always", "No: a changing load means the elastic part is still changing",
                    "Only for the skirt", "Only if the step is small"], correct=1,
                   explanation=["The elastic displacement is load over stiffness. If the load is still changing, so is "
                                "the elastic part, so the increment mixes elastic and plastic displacement."])
        self.recap(["**associated flow** in soil-reaction space: **g = f**",
                    "evidence: stabilised loads ⇒ **plastic** increments, **normal** to the surfaces",
                    "inherited from the associated **soil** model; **one function per spring**"],
                   next_up="Next: who gives up first, the skirt or the base?")


# =====================================================================================
class S21_SpringTrends(C9Base):
    SECTION = "9.2.3 How the spring yield surfaces behave (Figs 9.15-9.23)"

    def construct(self):
        self.hook("Pile designers learn that shaft friction is used up before end bearing. In a caisson under storm "
                  "loading, it's the other way round. Why?",
                  ["Now the answer to the question I opened the chapter with.",
                   "We'll look at how the spring yield surfaces change with embedment, vertical load, direction and "
                   "torque.",
                   "And we'll catch the skirt quietly handing its load to the base."])
        self.section("Section 21", "How the spring yield surfaces behave",
                     "thesis Section 9.2.3 · Figs 9.15–9.23 · guide pp. 165–166")
        self.header("9.2.3 · Embedment (Fig. 9.15; α = 0, ṽ = q̃ = 0; our drawing of Eq. 9.27)")
        self.tag("worked")
        axs = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 4.3, 4.3, r"\tilde h", r"\tilde m",
                         numbers=False).shift(LEFT * 3.2 + DOWN * 0.5)
        axb = plane_axes((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), 4.3, 4.3, r"\tilde h", r"\tilde m",
                         numbers=False).shift(RIGHT * 3.2 + DOWN * 0.5)
        ls = T("skirt: L/D = 0.25, 0.5, 1, 2", size=22, color=GOLD).next_to(axs, UP, buff=0.1)
        lb = T("base: L/D = 0, 0.25, 0.5, 1, 2", size=22, color=PURPLE).next_to(axb, UP, buff=0.1)
        cols = [ACCENT, GREEN, GOLD, RED, PURPLE]
        cs = VGroup(*[poly_from_points(axs[0], section_HM(lambda h, m, a=TABLE_94[k]: eq927_hm(h, m, a), n=180),
                                       color=c, width=3) for k, c in zip([0.25, 0.5, 1, 2], cols)])
        cb = VGroup(*[poly_from_points(axb[0], section_HM(lambda h, m, a=TABLE_95[k]: eq927_hm(h, m, a), n=180),
                                       color=c, width=3) for k, c in zip([0, 0.25, 0.5, 1, 2], cols)])
        self.play(FadeIn(axs), FadeIn(axb), FadeIn(ls), FadeIn(lb))
        self.say("First, embedment. On the left, the skirt h m yield surfaces drawn from the fitted coefficients: as L "
                 "over D grows they get more angular, but keep similar, parallelogram like shapes.",
                 LaggedStart(*[Create(c) for c in cs], lag_ratio=0.4), run_time=3)
        self.say("On the right, the base. The surfaces for L over D above zero are much alike and rounder than the L "
                 "over D zero one. So the h m asymmetry matters less once there's a skirt.",
                 LaggedStart(*[Create(c) for c in cb], lag_ratio=0.4), run_time=3)
        self.clear_stage()
        self.header("9.2.3 · Vertical load (Fig. 9.16; L/D = 0.5; guide p. 165)")
        self.tag("thesis")
        b = bullets(["hm capacity of skirt **and** base **shrinks**: slightly for **Ṽ ≤ 0.5**, rapidly above",
                     "**skirt** surfaces keep almost the **same asymmetry** as V grows; **base** ones don't",
                     "global V fixed, but its **split** between skirt and base **shifts** during the swipe (Fig. 9.19a)",
                     "so each surface is labelled by its **average ṽ**"], width_chars=60, size=26)
        for i, x in enumerate(b):
            self.say(["Vertical load, at L over D a half. The h m capacity of both skirt and base shrinks, only "
                      "slightly up to V a half and rapidly above. Familiar by now.",
                      "Unlike the base surfaces, the skirt surfaces keep almost the same asymmetry as V grows.",
                      "Here's the subtle part. Although the global V was held fixed while each surface was traced, its "
                      "split between skirt and base shifted during the swipe. So each yield point has its own v "
                      "tilde, which scatters the points.",
                      "So each surface is labelled with its average v tilde."][i], FadeIn(x))
        self.clear_stage()
        self.header("9.2.3 · Average ṽ for each global Ṽ (guide p. 166)")
        self.tag("thesis")
        ax = Axes(x_range=[0, 0.8, 0.25], y_range=[0, 0.85, 0.25], x_length=6.0, y_length=4.4,
                  axis_config=dict(color=MUTED, include_numbers=True, font_size=20,
                                   decimal_number_config=dict(num_decimal_places=2, color=MUTED))
                  ).shift(LEFT * 2.2 + DOWN * 0.4)
        xl = MathTex(r"\tilde V\ \text{(global)}", font_size=28, color=INK).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = MathTex(r"\bar{\tilde v}", font_size=32, color=INK).next_to(ax.y_axis, UP, buff=0.1)
        Vs = sorted(AVG_V_SKIRT)
        sk = VGroup(*[Dot(ax.c2p(v, AVG_V_SKIRT[v]), color=GOLD) for v in Vs])
        bs = VGroup(*[Dot(ax.c2p(v, AVG_V_BASE[v]), color=PURPLE) for v in Vs])
        skl = curve(ax, Vs, [AVG_V_SKIRT[v] for v in Vs], color=GOLD, width=3)
        bsl = curve(ax, Vs, [AVG_V_BASE[v] for v in Vs], color=PURPLE, width=3)
        lg = VGroup(T("base", size=24, color=PURPLE), T("skirt", size=24, color=GOLD)).arrange(DOWN,
                                                                                               aligned_edge=LEFT)
        t = table([["Ṽ", "0", "0.25", "0.5", "0.75"],
                   ["skirt ṽ̄"] + [f"{AVG_V_SKIRT[v]:g}" for v in Vs],
                   ["base ṽ̄"] + [f"{AVG_V_BASE[v]:g}" for v in Vs]], [1.6, 0.9, 0.9, 0.9, 0.9], size=21)
        VGroup(lg, t).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(yl))
        self.say("Here are the averages. Global V of zero, a quarter, a half and three quarters gives average skirt v "
                 "of zero, 0.06, 0.24 and 0.59, and average base v of zero, 0.30, 0.56 and 0.79.",
                 Create(skl), Create(bsl), FadeIn(sk), FadeIn(bs), FadeIn(lg), FadeIn(t), run_time=2)
        self.say("The base's vertical reaction is always closer to its capacity. The base approaches capacity first!")
        self.clear_stage()
        self.header("9.2.3 · Conventional wisdom, reversed (guide p. 166)")
        self.tag("thesis")
        sw = table([["At Ṽ = 0.5", "before the HM swipe", "during the swipe"],
                    ["skirt: share of its v₀ mobilised", "≈ 85 %", "20 – 40 %"],
                    ["base: share of its v₀ mobilised", "≈ 41 %", "50 – 60 %"]], [5.6, 3.4, 3.4], size=24)
        self.play(FadeIn(sw))
        self.say("This contradicts the conventional wisdom of pile design, that shaft friction is fully mobilised "
                 "before end bearing. Under vertical load alone, the skirt does reach capacity first, as for piles.")
        self.say("But once the H M swipe starts, the roles reverse. At V a half, about 85 per cent of the skirt's and "
                 "41 per cent of the base's vertical capacity were mobilised before the swipe. During it, the skirt "
                 "fell to between 20 and 40 per cent, and the base rose to between 50 and 60.")
        self.clear_stage()
        self.why("Why does the skirt hand its vertical load to the base? (interpretation, guide p. 166)",
                 ["Skirt friction is **stiff**: under vertical load it picks up load **first**, like a pile shaft.",
                  "When the caisson **rotates**, the skirt wall moves **up** on one side and **down** on the other.",
                  "The **same wall shear** that carried V is now needed to resist **rotation**: skirt moment = vertical "
                  "wall shear × lever arm.",
                  "So the average **vertical** skirt reaction **drops**, and the **base** must carry more of V.",
                  "Table 9.4's large skirt **m̃²ṽ²** coefficient says the same thing."],
                 kind="BUT WHY?")
        self.header("9.2.3 · Direction and torque (Figs 9.17–9.23; guide p. 166)")
        self.tag("thesis")
        b = bullets(["**direction** (Figs 9.17–9.18): far fewer points for α_hm′ > 0 (runs at α_SΘ = π/4, π/2 "
                     "scatter); still, asymmetry **fades** and **vanishes at π/2**, as for the footing",
                     "**torque** (Figs 9.20–9.21): surfaces **shrink**, keep their **shape**",
                     "but the skirt's **torsional** reaction stays **more** mobilised than the base's (Fig. 9.19b)",
                     "e.g. **Q̃ = 0.75, α_hm′ = π/4**: average **q̃ = 0.77** skirt, **0.72** base (Figs 9.22–9.23)"],
                    width_chars=60, size=25)
        for i, x in enumerate(b):
            self.say(["Direction: there are far fewer finite element points for alpha above zero, because the pi over "
                      "four and pi over two runs scatter over the whole range. Still, the asymmetry fades as alpha "
                      "grows and vanishes at pi over two, as for the footing. The mirror argument works for springs "
                      "too.",
                      "Torque: the h m surfaces shrink but keep their shape.",
                      "But unlike the vertical reaction, the skirt's torsional reaction stays more mobilised than the "
                      "base's during the swipe.",
                      "For example, at Q three quarters and alpha pi over four, the average q tilde was 0.77 for the "
                      "skirt and 0.72 for the base. Twisting has nowhere else to go: the wall shear is the skirt's only "
                      "way to resist it."][i], FadeIn(x))
        self.check("During an HM swipe at constant global Ṽ = 0.5, which spring's vertical reaction rises?",
                   ["the skirt's", "the base's", "neither: both stay constant", "both rise together"], correct=1,
                   explanation=["The base's. The skirt's wall shear is diverted to resist rotation, so the skirt's "
                                "vertical reaction drops from about 85 per cent to 20 to 40 per cent, and the base "
                                "takes up the difference, rising to 50 to 60 per cent."])
        self.recap(["skirt surfaces: **angular parallelograms**; base: **rounder** once L/D > 0",
                    "V shrinks both; split shifts: average ṽ **0.06/0.24/0.59** skirt vs **0.30/0.56/0.79** base",
                    "**base yields first** under storm loading: **85 % → 20–40 %** skirt, **41 % → 50–60 %** base",
                    "torque: shapes kept; skirt **q̃ 0.77** vs base **0.72**"],
                   next_up="Next: one formula for every spring surface.")
