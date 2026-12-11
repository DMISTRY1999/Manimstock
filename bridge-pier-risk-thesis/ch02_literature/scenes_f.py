"""Chapter 2, part F: damage, risk, and what this thesis sets out to do (2.5.6 to 2.9).

C2S16  Damage evaluation: the six phenomenological damage states, the classical damage
       indices of Fig 2.36, modern strain-based methods and the three-fold inadequacy (2.5.6)
C2S17  Earthquake risk evaluation: Eq 2.10 and Fig 2.37, conditional risk (cloud and single
       stripe analysis), absolute risk (Eq 2.11, multiple stripes, MLE, IDA) (2.6)
C2S18  Gap areas, objectives and scope of the study, Figs 2.42 and 2.43 (2.7 to 2.9)

Every number on screen is computed here:
  * the damage indices come from a real bilinear SDOF run (common/materials.py);
  * the cloud, stripe, multiple-stripe and IDA examples use seeded random "analysis results"
    that follow the lognormal assumptions the thesis describes, then the same statistics
    (least squares in log space, lognormal fits, binomial maximum likelihood).
The thesis describes the classical damage indices in words; the formulas shown for them are
the usual forms from the original papers it cites, and the narration says so.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.lecture import *  # noqa: E402,F401,F403
from common.structures import *  # noqa: E402,F401,F403
from common.materials import *  # noqa: E402,F401,F403
from ch02_literature.scenes_d import plot_axes, curve, legend  # noqa: E402
from scipy.stats import norm as _norm  # noqa: E402
from scipy.optimize import minimize  # noqa: E402

G = 9.81
EDP_YIELD = 200.0          # mm: the thesis's example drift demand for yielding
IM_EVAL = 0.70             # g: the thesis's example intensity, SA(0.8 s)


# -----------------------------------------------------------------------------
# small calculations used by the scenes
# -----------------------------------------------------------------------------
def damage_indices():
    """Run the bilinear SDOF of part E and compute the classical damage indices.

    Returns a dict with the response arrays and DDDI, modified FSDI, PRDI, HEDI and the
    Park-Ang combined index (beta = 0.1), using a displacement ductility capacity of 8."""
    t = np.arange(0, 20, 0.01)
    ag = ground_motion(t, seed=11, fmin=0.3, fmax=6.0) * 0.45 * G
    T, fy, alpha = 0.8, 0.22 * G, 0.04
    k = (2 * np.pi / T) ** 2
    u, fs = elastoplastic_sdof(ag, 0.01, T=T, fy=fy, alpha=alpha)
    uy = fy / k
    umax = float(np.abs(u).max())
    mu_d, mu_u = umax / uy, 8.0
    du = mu_u * uy
    work = np.cumsum(np.r_[0.0, 0.5 * (fs[1:] + fs[:-1]) * np.diff(u)])
    eh = float(work[-1] - fs[-1] ** 2 / (2 * k))            # dissipated, not stored
    e_el = 0.5 * fy * uy
    up = u - fs / k                                          # plastic part of displacement
    # secant stiffness at the peak excursion, for the modified flexural-stiffness index
    i_pk = int(np.argmax(np.abs(u)))
    ks = abs(fs[i_pk] / u[i_pk])
    beta_pa = 0.1
    return dict(t=t, u=u, fs=fs, uy=uy, fy=fy, umax=umax, mu_d=mu_d, mu_u=mu_u,
                dddi=mu_d / mu_u, fsdi=1 - ks / k, prdi=float(np.sum(np.abs(np.diff(up))) / uy),
                hedi=eh / e_el, pa=umax / du + beta_pa * eh / (fy * du), eh=eh, beta_pa=beta_pa)


def return_period(p, td):
    """Eq 2.10 turned around: return period that gives probability p in td years."""
    return 1.0 / (1.0 - (1.0 - p) ** (1.0 / np.asarray(td, dtype=float)))


def cloud_data(n=30, seed=5):
    """A cloud of unscaled records: IM between 0.5 g and 1.0 g, lognormal drift demand."""
    rng = np.random.default_rng(seed)
    im = rng.uniform(0.5, 1.0, n)
    edp = np.exp(np.log(EDP_YIELD * (im / IM_EVAL) ** 1.1) + 0.15 + rng.normal(0, 0.4, n))
    b, a = np.polyfit(np.log(im), np.log(edp), 1)
    res = np.log(edp) - (a + b * np.log(im))
    s = float(res.std(ddof=2))
    med = float(np.exp(a + b * np.log(IM_EVAL)))
    p = float(1 - _norm.cdf(np.log(EDP_YIELD / med) / s))
    return im, edp, a, b, s, med, p


def stripe_data(n=20, seed=8):
    """Twenty records scaled to IM = 0.70 g: one stripe of drift demands."""
    rng = np.random.default_rng(seed)
    edp = np.exp(np.log(EDP_YIELD) + 0.2 + rng.normal(0, 0.45, n))
    med = float(np.exp(np.log(edp).mean()))
    s = float(np.log(edp).std(ddof=1))
    p = float(1 - _norm.cdf(np.log(EDP_YIELD / med) / s))
    return edp, med, s, p, int((edp > EDP_YIELD).sum())


MSA_IMS = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2]


def msa_data(n=20, seed=21):
    """Multiple stripes: a stripe of n records at each IM level.

    Returns (edps per level, parametric P per level, observed counts, MLE theta, MLE beta)."""
    rng = np.random.default_rng(seed)
    edps, p_par, counts = [], [], []
    for j, im in enumerate(MSA_IMS):
        beta_j = 0.30 + 0.04 * j                 # spread grows with intensity, not linearly fixed
        e = np.exp(np.log(EDP_YIELD * (im / 0.62) ** 1.15) + rng.normal(0, beta_j, n))
        edps.append(e)
        m, s = np.log(e).mean(), np.log(e).std(ddof=1)
        p_par.append(float(1 - _norm.cdf((np.log(EDP_YIELD) - m) / s)))
        counts.append(int((e > EDP_YIELD).sum()))
    theta, beta = mle_fragility(MSA_IMS, counts, n)
    return edps, p_par, counts, theta, beta


def mle_fragility(ims, z, n):
    """Binomial maximum likelihood fit of a lognormal fragility (Baker 2015 style)."""
    ims, z = np.asarray(ims, float), np.asarray(z, float)

    def nll(x):
        th, be = np.exp(x[0]), np.exp(x[1])
        p = np.clip(_norm.cdf(np.log(ims / th) / be), 1e-9, 1 - 1e-9)
        return -np.sum(z * np.log(p) + (n - z) * np.log(1 - p))

    r = minimize(nll, x0=[np.log(0.6), np.log(0.4)], method="Nelder-Mead")
    return float(np.exp(r.x[0])), float(np.exp(r.x[1]))


def ida_data(n=12, seed=3):
    """IDA curves EDP(IM) for n records, each reaching 200 mm at its own IM_c."""
    rng = np.random.default_rng(seed)
    imc = np.sort(np.exp(np.log(0.62) + rng.normal(0, 0.35, n)))

    def edp(i, im):
        r = np.asarray(im) / imc[i]
        return EDP_YIELD * r * (1 + 0.6 * r ** 4) / 1.6
    th = float(np.exp(np.log(imc).mean()))
    be = float(np.log(imc).std(ddof=1))
    return imc, edp, th, be


# =============================================================================
class C2S16_DamageEvaluation(LectureScene):
    def construct(self):
        self.section_title("2.5.6", "How damaged is the pier?",
                           "damage states, damage indices, and what is still missing")

        # ---------------- hook
        self.clear_all()
        q = Text("The shaking stops. An inspector walks up to the pier.", font_size=32, color=INK).shift(UP * 1.0)
        q2 = Text("How damaged is it, and can traffic go back on?", font_size=32, color=ACCENT).next_to(q, DOWN, buff=0.4)
        self.say("Picture this. The shaking has just stopped. An inspector walks up to a pier, looks at it, and has "
                 "to answer one question. How damaged is it? And can traffic go back on the bridge tonight?")
        self.play(FadeIn(q, shift=UP * 0.2))
        self.play(FadeIn(q2, shift=UP * 0.2))
        self.sync()
        self.say("This thesis uses damage as its definition of performance. So how we describe damage, and how we "
                 "put a number on it, is not a side detail. It's the heart of everything that follows. Let's see "
                 "what the literature offers, and where it falls short.")
        self.sync()

        # ---------------- six damage states
        self.clear_all()
        self.set_corner("2.5.6  Damage evaluation")
        hd = self.headline("Six phenomenological damage states")
        self.play(FadeIn(hd))
        sec = Square(3.4, stroke_color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.35)
        core = Square(2.7, stroke_color=CONCRETE, stroke_width=2, fill_color=CONCRETE, fill_opacity=0.25)
        bars = VGroup()
        for i in range(5):
            for j in range(5):
                if i in (0, 4) or j in (0, 4):
                    bars.add(Dot([-1.2 + 0.6 * i, -1.2 + 0.6 * j, 0], radius=0.09, color=GREY_B))
        section = VGroup(sec, core, bars).move_to([-3.6, -0.4, 0])
        cap_cov = Text("cover concrete", font_size=20, color=MUTED).next_to(sec, UP, buff=0.12)
        cap_core = Text("core (confined) concrete", font_size=20, color=MUTED).next_to(sec, DOWN, buff=0.12)
        self.say("Damage in a reinforced concrete pier shows up as six things you could actually see, or measure. "
                 "Engineers call them phenomenological damage states. Three happen to the concrete, and three to "
                 "the longitudinal bars.")
        self.play(FadeIn(section), FadeIn(cap_cov), FadeIn(cap_core))
        self.sync()
        states = [("1  cracking of concrete", BLUE_C, "tension opens hairline cracks in the concrete"),
                  ("2  yielding of bars", GREEN_C, "the steel goes past its elastic limit"),
                  ("3  spalling of cover", ACCENT, "the unconfined cover concrete flakes off"),
                  ("4  crushing of core", RED_C, "the confined core finally gives up in compression"),
                  ("5  buckling of bars", PURPLE_C, "with the cover gone, bars bow out sideways"),
                  ("6  fracture of bars", RED_C, "a bar snaps: the pier is close to collapse")]
        lst = VGroup(*[VGroup(Text(a, font_size=26, color=c, weight=BOLD), Text(b, font_size=19, color=MUTED))
                       .arrange(DOWN, aligned_edge=LEFT, buff=0.06) for a, c, b in states])
        lst.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([2.6, -0.4, 0])
        marks = [
            VGroup(*[Line([x, -1.7, 0], [x + 0.05, -1.25, 0], color=BLUE_C, stroke_width=3) for x in (-0.9, -0.2, 0.5, 1.1)]).shift(section.get_center()),
            VGroup(*[Circle(radius=0.16, color=GREEN_C, stroke_width=3).move_to(d) for d in bars if d.get_center()[1] < section.get_center()[1] - 1.1]),
            Rectangle(width=3.4, height=0.35, stroke_width=0, fill_color=ACCENT, fill_opacity=0.55).move_to(section.get_top() + DOWN * 0.18),
            Rectangle(width=2.7, height=0.45, stroke_width=0, fill_color=RED_C, fill_opacity=0.5).move_to(section.get_top() + DOWN * 0.6),
            VGroup(*[Arc(radius=0.25, start_angle=-PI / 2, angle=PI, color=PURPLE_C, stroke_width=4).move_to(d.get_center() + UP * 0.12)
                     for d in bars if d.get_center()[1] > section.get_center()[1] + 1.1]),
            Cross(scale_factor=0.18, stroke_color=RED_C, stroke_width=5).move_to(bars[0].get_center()),
        ]
        says = ["First, cracking. Concrete is weak in tension, so the tension face cracks early. Hairline cracks. "
                "Annoying, but not dangerous on their own.",
                "Then the bars on the tension side yield. They stretch past their elastic limit, and the pier starts "
                "to keep some permanent deformation.",
                "On the compression side, the cover concrete, the outer skin with no hoops around it, spalls. It "
                "flakes off. This is the first damage that really looks scary to the public.",
                "Push further, and the confined core itself crushes. Now the pier is losing its ability to carry "
                "the deck.",
                "With the cover gone, the compression bars have nothing to hold them in. Between the hoops, they "
                "bow outwards. That's buckling.",
                "And finally a bar fractures. Often a bar that buckled, and then got pulled straight again in the "
                "next cycle. At this point, collapse is near."]
        for item, mk, s in zip(lst, marks, says):
            self.say(s)
            self.play(FadeIn(item, shift=RIGHT * 0.2), Create(mk) if not isinstance(mk, Rectangle) else FadeIn(mk))
            self.sync()
        self.say("Notice something, though. I told you a neat order: crack, yield, spall, crush, buckle, fracture. "
                 "Hold on to that thought. Whether that order is always true turns out to be the whole story of "
                 "this section.")
        self.play(Indicate(lst, color=ACCENT, scale_factor=1.03))
        self.sync()

        # ---------------- standards
        self.clear_all()
        hd = self.headline("How design codes describe damage")
        self.play(FadeIn(hd))
        tb = table([["Code", "Severity words", "Linked to damage states?"],
                    ["CALTRANS SDC 2019 (USA)", "minimal, moderate, major", "yes, some states"],
                    ["CSA S6 2014 (Canada)", "minimal, moderate, major", "yes, some states"],
                    ["NZTA BM 2014 (NZ)", "minor, moderate, extensive", "no details given"]],
                   size=22).move_to(UP * 0.2)
        tb.cells[3][2].set_color(RED_C)
        self.say("Design codes that use performance-based design describe performance through damage, plus what the "
                 "bridge must still do after the earthquake. CALTRANS in the U S and C S A in Canada grade damage as "
                 "minimal, moderate or major, and link each grade to some of these damage states. New Zealand's "
                 "N Z T A uses minor, moderate and extensive, but doesn't say how you'd recognise them.")
        self.play(FadeIn(tb))
        self.sync()
        note = para("So codes speak in damage states. Remember that: the tools we use to measure damage should "
                    "speak the same language.", 24, ACCENT, 10.5).to_edge(DOWN, buff=0.8)
        self.say("So the codes speak in the language of damage states. Keep that in mind, because the tools we're "
                 "about to meet mostly speak in numbers.")
        self.play(FadeIn(note))
        self.sync()

        # ---------------- Fig 2.36 tree
        self.clear_all()
        self.set_corner("2.5.6.1  Classical damage indices")
        hd = self.headline("Fig 2.36  Classical damage indices (DI)")
        self.play(FadeIn(hd))
        root = box_label("Damage Index (DI)", ACCENT, 24).move_to([0, 2.0, 0])
        stat = box_label("static characteristics", BLUE_C, 22).move_to([-2.6, 0.7, 0])
        dyn = box_label("dynamic characteristics", PURPLE_C, 22).move_to([4.0, 0.7, 0])
        nonc = box_label("non-cumulative", BLUE_C, 20).move_to([-4.6, -0.6, 0])
        cum = box_label("cumulative", GREEN_C, 20).move_to([-0.6, -0.6, 0])
        leaves = [("DDDI\ndisplacement ductility", BLUE_C, [-5.6, -2.3, 0]),
                  ("FSDI\nflexural stiffness", BLUE_C, [-3.6, -2.3, 0]),
                  ("PRDI\nplastic rotation", GREEN_C, [-1.7, -2.3, 0]),
                  ("HEDI\nhysteretic energy", GREEN_C, [0.2, -2.3, 0]),
                  ("CDI\ncombined", GREEN_C, [1.9, -2.3, 0]),
                  ("NPDI\nnatural period", PURPLE_C, [3.5, -2.3, 0]),
                  ("DDI\ndamping", PURPLE_C, [5.3, -2.3, 0])]
        lv = VGroup(*[box_label(a, c, 16) for a, c, p in leaves]).arrange(RIGHT, buff=0.14)
        if lv.width > 13.2:
            lv.scale_to_fit_width(13.2)
        lv.move_to([0, -2.3, 0])
        # put each parent box above the middle of its own children
        nonc.set_x(VGroup(lv[0], lv[1]).get_x())
        cum.set_x(VGroup(lv[2], lv[3], lv[4]).get_x())
        dyn.set_x(VGroup(lv[5], lv[6]).get_x())
        stat.set_x(VGroup(nonc, cum).get_x())
        links = VGroup(
            Line(root.get_bottom(), stat.get_top(), color=MUTED), Line(root.get_bottom(), dyn.get_top(), color=MUTED),
            Line(stat.get_bottom(), nonc.get_top(), color=MUTED), Line(stat.get_bottom(), cum.get_top(), color=MUTED),
            *[Line(nonc.get_bottom(), lv[i].get_top(), color=MUTED) for i in (0, 1)],
            *[Line(cum.get_bottom(), lv[i].get_top(), color=MUTED) for i in (2, 3, 4)],
            *[Line(dyn.get_bottom(), lv[i].get_top(), color=MUTED) for i in (5, 6)])
        self.say("From the nineteen eighties onwards, researchers tried to boil damage down to a single number: a "
                 "damage index, D I. Figure two point thirty six sorts them. They are based either on static "
                 "characteristics, like displacement and stiffness, or on dynamic ones, like period and damping.")
        self.play(FadeIn(root))
        self.play(FadeIn(stat), FadeIn(dyn), Create(links[0]), Create(links[1]))
        self.sync()
        self.say("The static ones split again. Non-cumulative indices only look at the worst moment. Cumulative "
                 "ones also count how many times the pier was pushed back and forth. And why would that matter? "
                 "Because a pier that swings to its peak once is in better shape than one that swings there ten "
                 "times. Each cycle grinds a bit more.")
        self.play(FadeIn(nonc), FadeIn(cum), Create(links[2]), Create(links[3]))
        self.play(LaggedStart(*[FadeIn(x) for x in lv], lag_ratio=0.12), Create(VGroup(*links[4:])))
        self.sync()

        # ---------------- the indices one by one, with a real SDOF run
        d = damage_indices()
        self.clear_all()
        hd = self.headline("Let's measure one earthquake response with every index")
        self.play(FadeIn(hd))
        hax, hlab = plot_axes([-0.15, 0.15, 0.05], [-0.4, 0.4, 0.2], 5.4, 4.4, "displacement (m)", "force / weight", 18)
        VGroup(hax, hlab).move_to([-3.4, -0.5, 0])
        loop = curve(hax, d["u"], d["fs"] / G, BLUE_C, 2)
        self.say("To make these concrete, let's take the nonlinear oscillator from the last part. Period zero point "
                 "eight seconds, yield force twenty two percent of its weight, hit by one of our records. Here's its "
                 "force-displacement history. Every one of these loops is energy turned into damage and heat.")
        self.play(Create(hax), FadeIn(hlab))
        self.play(Create(loop), run_time=5)
        self.sync()

        rows_ = VGroup()

        def show(name, tex, val, color, text):
            f = MathTex(tex, font_size=30, color=INK)
            v = Text(val, font_size=22, color=color)
            r = VGroup(Text(name, font_size=22, color=color, weight=BOLD), f, v).arrange(RIGHT, buff=0.3)
            rows_.add(r)
            rows_.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
            if rows_.width > 6.6:
                rows_.scale_to_fit_width(6.6)
            if rows_.height > 3.9:
                rows_.scale_to_fit_height(3.9)
            rows_.move_to([3.2, 0.35, 0])
            self.say(text)
            self.play(FadeIn(r, shift=LEFT * 0.2))
            self.sync()

        show("DDDI", r"\frac{\mu_d}{\mu_u}", f"= {d['dddi']:.2f}", BLUE_C,
             f"The first and simplest: the displacement ductility damage index. Ductility demand over ductility "
             f"capacity. Our oscillator reached a ductility of {d['mu_d']:.1f}, and say its capacity is eight. So the "
             f"index is {d['dddi']:.2f}. Zero means no damage, one means collapse. Simple, and conceptually solid. "
             f"But it only sees the single worst moment, and says nothing about which damage states happened.")
        show("FSDI", r"1-\frac{k_s}{k_0}", f"= {d['fsdi']:.2f}", BLUE_C,
             "Next, the flexural stiffness index. Originally the ratio of initial stiffness to secant stiffness, "
             "which runs from one to infinity, awkward. So it was flipped to one minus secant over initial, which "
             "runs from zero to one. It feels the stiffness loss, but once the peak is reached, it freezes, even "
             "though the pier keeps swinging and getting more damaged.")
        show("PRDI", r"\frac{\sum|\Delta\theta_p|}{\theta_y}", f"= {d['prdi']:.1f}", GREEN_C,
             f"That's why cumulative indices were born. The plastic rotation index adds up the plastic rotation of "
             f"every half cycle, and divides by the yield rotation. For our run, about {d['prdi']:.0f}. "
             f"Notice the problem? That's not between zero and one at all.")
        show("HEDI", r"\frac{\sum E_h}{E_{el}}", f"= {d['hedi']:.0f}", GREEN_C,
             f"The hysteretic energy index adds up the energy in all the loops, and divides by the elastic strain "
             f"energy at yield. Our pier: about {d['hedi']:.0f}. Again, it runs from one to infinity, so one "
             f"member might collapse at ten, another at fifty. Different numbers for the same event: collapse.")
        show("CDI", r"\frac{\delta_m}{\delta_u}+\beta\frac{\int dE_h}{F_y\,\delta_u}", f"= {d['pa']:.2f}", ACCENT,
             f"The combined index, the famous Park and Ang index, fixes that. It adds the ductility term to a "
             f"scaled energy term, with a factor beta, here {d['beta_pa']}, that normalises the energy against the "
             f"plastic energy capacity. Result: {d['pa']:.2f}, back between zero and one, and still counting "
             f"cycles.")
        dyn_t = VGroup(MathTex(r"\text{NPDI}=1-\frac{T_0^2}{T_m^2}", font_size=28),
                       MathTex(r"\text{DDI}=\frac{\xi-\xi_0}{\xi_0}", font_size=28)).arrange(RIGHT, buff=0.8).next_to(rows_, DOWN, buff=0.45)
        self.say("And the two dynamic ones. The natural period index watches the period lengthen as the pier "
                 "softens. Since stiffness is the only thing that changes the period, it behaves much like the "
                 "stiffness index. The damping index compares current damping with initial damping, but measuring "
                 "damping reliably in every cycle is very hard.")
        self.play(FadeIn(dyn_t))
        self.sync()
        src = Text("formulas: usual forms from the cited papers; the thesis describes them in words",
                   font_size=15, color=MUTED).to_corner(DR, buff=0.3)
        self.say("A small note: the thesis describes these indices in words. The formulas here are the usual forms "
                 "from the original papers it cites.")
        self.play(FadeIn(src))
        self.sync()

        self.why("Why does the range zero to one matter so much?",
                 ["design needs one threshold that means collapse for every member",
                  "an index from one to infinity collapses at different values for different piers",
                  "zero to one gives a common scale: 0 no damage, 1 collapse"],
                 a_say="Because design needs one fixed meaning. If collapse is one point zero for every pier, you can "
                       "set limits and compare bridges. If one pier collapses at ten and another at fifty, the number "
                       "means nothing on its own.")

        self.why("Park-Ang is the favourite. So what's wrong with it?",
                 ["it was checked against many experiments, so it is widely trusted",
                  "but it was built for one-direction loading; later work added two directions",
                  "no study gives it for three-directional loading",
                  "its factor beta is empirical, fitted to limited one- and two-direction tests"],
                 a_say="It's the most used index because it was verified against lots of experiments. But it was "
                       "developed for loading in one direction. Later studies extended it to two. Nobody has done it "
                       "for three directions. And that beta factor is empirical, fitted to limited tests. So for "
                       "tri-directional shaking, which is exactly what this thesis does, it's on thin ice.")

        # ---------------- modern methods
        self.clear_all()
        self.set_corner("2.5.6.2  Modern damage evaluation methods")
        hd = self.headline("Modern methods: read the strains")
        self.play(FadeIn(hd))
        b1 = VGroup(Text("3D finite element", font_size=26, color=BLUE_C, weight=BOLD),
                    para("damage = free energy of damaged material / elastic free energy. Finds any mode, any "
                         "location. Far too expensive for everyday design.", 20, INK, 5.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        b2 = VGroup(Text("fibre element", font_size=26, color=GREEN_C, weight=BOLD),
                    para("frame analysis with fibre hinges at chosen spots. Fast. Damage states read from strains "
                         "at critical fibres.", 20, INK, 5.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(b1, b2).arrange(RIGHT, buff=0.9, aligned_edge=UP).move_to(UP * 0.4)
        self.say("For single-column piers, where the damage concentrates in the pier, it's far more useful to know "
                 "which damage states happened, and how severe, than to have one overall number. So modern methods "
                 "read strains. There are two families.")
        self.sync()
        self.say("Three dimensional finite element methods define damage as the free energy of the damaged material "
                 "over the elastic free energy. They can catch any damage mode, anywhere. Beautiful, but way too "
                 "expensive for a designer's Tuesday afternoon.")
        self.play(FadeIn(b1, shift=UP * 0.2))
        self.sync()
        self.say("Fibre element methods are the practical ones. A frame model, with fibre hinges at the spots where "
                 "damage will happen, and you read the strains in the fibres.")
        self.play(FadeIn(b2, shift=UP * 0.2))
        self.sync()
        cal = para("The shortcut: from tests, find the strain at one or two spots (say, the cover concrete) when each "
                   "damage state was seen. Then monitor only those spots.", 22, ACCENT, 11).to_edge(DOWN, buff=0.7)
        self.say("But most of them take a shortcut. Instead of watching the cover, the core and the bars all at once, "
                 "they calibrate from experiments. When was spalling seen? What was the cover strain then? Then they "
                 "monitor just one or two locations, and infer the rest. And that hides an assumption.")
        self.play(FadeIn(cal))
        self.sync()

        # ---------------- why the damage order changes with axial load
        self.clear_all()
        hd = self.headline("The hidden assumption: the order of damage")
        self.play(FadeIn(hd))
        cd = ValueTracker(0.25)
        H, W = 3.6, 2.4
        sec2 = Rectangle(width=W, height=H, stroke_color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.3).move_to([-4.2, -0.4, 0])
        top_y, bot_y = sec2.get_top()[1], sec2.get_bottom()[1]
        x0 = -1.2                                    # x of the strain diagram's zero line
        eps_y, eps_sp = 0.0025, 0.004                # illustrative yield and spalling strains

        def na_y():
            return top_y - cd.get_value() * H

        def diag():
            c = cd.get_value() * H
            phi = 1.0 / max(c, H - c)               # scale so the larger side reaches 1 unit
            top = Line([x0, top_y, 0], [x0 + 1.6 * phi * c, top_y, 0], color=ACCENT, stroke_width=4)
            bot = Line([x0, bot_y, 0], [x0 - 1.6 * phi * (H - c), bot_y, 0], color=GREEN_C, stroke_width=4)
            tri = Polygon([x0, na_y(), 0], top.get_end(), [x0, top_y, 0], stroke_width=0, fill_color=ACCENT, fill_opacity=0.25)
            tri2 = Polygon([x0, na_y(), 0], bot.get_end(), [x0, bot_y, 0], stroke_width=0, fill_color=GREEN_C, fill_opacity=0.25)
            na = DashedLine([-5.6, na_y(), 0], [1.2, na_y(), 0], color=MUTED)
            return VGroup(tri, tri2, top, bot, na, Line([x0, top_y, 0], [x0, bot_y, 0], color=MUTED))
        dg = always_redraw(diag)

        def verdict():
            c = cd.get_value()
            ratio = (1 - c) / c                     # steel strain / cover strain for any curvature
            first = "yielding of bars first" if ratio > eps_y / eps_sp else "spalling of cover first"
            col = GREEN_C if ratio > eps_y / eps_sp else ACCENT
            return VGroup(Text(f"neutral axis depth c/d = {c:.2f}", font_size=24, color=INK),
                          Text(first, font_size=30, color=col, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.6, 0.6, 0])
        vd = always_redraw(verdict)
        labs = VGroup(Text("compression: cover concrete", font_size=18, color=ACCENT).next_to(sec2, UP, buff=0.1),
                      Text("tension: bars", font_size=18, color=GREEN_C).next_to(sec2, DOWN, buff=0.1))
        rule = MathTex(r"\frac{\varepsilon_s}{\varepsilon_c}=\frac{d-c}{c}", font_size=34).move_to([3.6, -1.4, 0])
        thr = Text("illustrative limits: bar yield 0.0025, cover spalling 0.004", font_size=18, color=MUTED).next_to(rule, DOWN, buff=0.3)
        self.say("Here's why that assumption is dangerous. This is the pier's cross-section, bending. The strain is a "
                 "straight line: compression on top, where the cover concrete is, tension at the bottom, where the "
                 "bars are. The dashed line is the neutral axis, where the strain is zero.")
        self.play(FadeIn(sec2), FadeIn(labs), FadeIn(dg))
        self.sync()
        self.say("Because the strain is linear, the ratio of bar strain to cover strain is just d minus c, over c. "
                 "With little axial load, the neutral axis sits high. The bars are far from it, so they're strained "
                 "a lot. They yield before the cover spalls.")
        self.play(FadeIn(vd), FadeIn(rule), FadeIn(thr))
        self.sync()
        self.say("Now add axial load. Say the vertical component of the earthquake presses down on the pier. The "
                 "neutral axis moves down, and watch what happens.")
        self.play(cd.animate.set_value(0.72), run_time=5, rate_func=smooth)
        self.sync()
        self.say("The order flips! Now the cover spalls before the bars yield. Same pier, same materials, different "
                 "axial load, different sequence of damage. So a method calibrated on a fixed sequence can simply get "
                 "it wrong when the vertical shaking changes the axial load from moment to moment.")
        self.play(cd.animate.set_value(0.35), run_time=2.5)
        self.play(cd.animate.set_value(0.68), run_time=2.5)
        self.sync()

        # ---------------- three-fold inadequacy
        self.clear_all()
        self.set_corner("2.5.6.3  Three-fold inadequacy")
        hd = self.headline("The three-fold inadequacy")
        self.play(FadeIn(hd))
        cols = [("1  Design", BLUE_C, "codes speak in damage states; classical indices can't mark them with numbers"),
                ("2  Evaluation", ACCENT, "strain methods presume a damage order; vertical shaking changes it"),
                ("3  Inspection", RED_C, "nobody can read a strain gauge inside a real pier after an earthquake")]
        cards = VGroup(*[VGroup(RoundedRectangle(width=3.8, height=3.2, corner_radius=0.15, stroke_color=c, fill_color=c, fill_opacity=0.08),
                                VGroup(Text(a, font_size=28, color=c, weight=BOLD), para(b, 20, INK, 3.3)).arrange(DOWN, buff=0.3))
                         for a, c, b in cols])
        for cdx in cards:
            cdx[1].move_to(cdx[0])
        cards.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.2)
        self.say("Put it together, and the thesis finds a three-fold inadequacy. The existing methods can't serve "
                 "design, evaluation and inspection all at the same time.")
        self.sync()
        self.say("One. In design. The codes describe damage as damage states, but the classical indices can't draw "
                 "clean lines between those states with their numbers. Is point four spalling? Is it crushing? Nobody "
                 "can say.")
        self.play(FadeIn(cards[0], shift=UP * 0.2))
        self.sync()
        self.say("Two. In performance evaluation. The strain-based methods presume the order of damage, and we just "
                 "watched the vertical component rearrange that order. So they don't carry over to tri-directional "
                 "analysis.")
        self.play(FadeIn(cards[1], shift=UP * 0.2))
        self.sync()
        self.say("Three. In post-earthquake inspection. In a computer, you can read the strain at one fibre and infer "
                 "the rest. In the field, the inspector from our opening can't measure a strain inside the pier. "
                 "They can only see cracks, spalling, exposed bars.")
        self.play(FadeIn(cards[2], shift=UP * 0.2))
        self.sync()
        tease = para("Chapter 3 answers this with a Damage Envelope and a new damage index: its integer part names the "
                     "damage states reached, its decimal part says how severe the last one is.", 22, ACCENT, 10.5).to_edge(DOWN, buff=0.6)
        self.say("And here's the teaser. Chapter three builds something called the damage envelope, and a new damage "
                 "index where the whole-number part tells you which damage states happened, and the decimal part "
                 "tells you how far into the last one you are. One number that an inspector, a designer and an "
                 "analyst can all read. Pretty clever, right?")
        self.play(FadeIn(tease))
        self.sync()

        self.recap(["Six damage states: crack, yield, spall, crush, buckle, fracture",
                    "Codes grade damage by states (CALTRANS, CSA; NZTA without details)",
                    "Classical indices: DDDI, FSDI, PRDI, HEDI, Park-Ang, NPDI, DDI",
                    "Park-Ang: 0 to 1 and cyclic, but 1D/2D only, empirical beta",
                    "Strain methods presume a damage order; axial load can flip it",
                    "Three-fold inadequacy: design, evaluation, inspection"],
                   "Quick recap. Six damage states, which codes use to grade damage. Classical indices squeeze damage "
                   "into one number, and Park and Ang is the favourite, but only for one or two directions. Strain "
                   "methods presume an order of damage that axial load can flip. And so, a three-fold inadequacy, "
                   "which chapter three sets out to fix.")


# =============================================================================
class C2S17_RiskEvaluation(LectureScene):
    def construct(self):
        self.section_title("2.6", "Earthquake risk evaluation",
                           "from damage to the chance of damage")

        # ---------------- what risk means
        self.clear_all()
        q = Text("Risk, in everyday words: something bad might happen.", font_size=30, color=INK).shift(UP * 1.2)
        q2 = Text("Risk, for an engineer: the probability of exceeding a performance level.", font_size=30, color=ACCENT).next_to(q, DOWN, buff=0.5)
        if q2.width > 12.4:
            q2.scale_to_fit_width(12.4)
        self.say("Now we can say how damaged a pier is. But a designer has to decide before any earthquake has "
                 "happened. So the real question isn't how damaged. It's how likely. In everyday English, risk just "
                 "means something bad might happen. In earthquake engineering, it's precise: the probability of "
                 "exceeding a specific performance level, like a damage state.")
        self.play(FadeIn(q))
        self.play(FadeIn(q2))
        self.sync()
        rf = MathTex(r"\text{risk}", r"=", r"\text{hazard}", r"\otimes", r"\text{vulnerability}", font_size=48).shift(DOWN * 1.4)
        rf[2].set_color(BLUE_C)
        rf[4].set_color(RED_C)
        self.say("And that risk is a convolution of two things. The hazard, how hard and how often the ground shakes "
                 "here. And the vulnerability, how easily this bridge gets damaged by that shaking.")
        self.play(Write(rf))
        self.sync()

        # ---------------- uniform hazard, zones, categories
        self.clear_all()
        self.set_corner("2.6  Earthquake risk evaluation")
        hd = self.headline("Uniform hazard, zones and bridge categories")
        self.play(FadeIn(hd))
        p1 = para("Uniform hazard: the design spectrum has the same chance of being exceeded at every period.", 24, INK, 11)
        p2 = para("Earthquake zones: regions with different shaking at that same chance.", 24, INK, 11)
        VGroup(p1, p2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 1.2)
        self.say("Remember uniform hazard from section two point four? The hazard is built so that the design "
                 "spectrum has the same chance of being exceeded at every natural period. And the country is split "
                 "into earthquake zones, which have different shaking at that same chance.")
        self.play(FadeIn(p1))
        self.play(FadeIn(p2))
        self.sync()
        cats = VGroup(*[box_label(f"{a}\n{b}", c, 22, w=3.4, h=1.3) for a, b, c in
                        [("Critical", "low risk: no damage", GREEN_C), ("Important", "moderate risk", ACCENT),
                         ("Normal", "high risk: damage, no collapse", RED_C)]]).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.3)
        self.say("Bridges are sorted into categories by how bad their failure would be. Critical bridges should "
                 "face the lowest risk: they shouldn't be damaged at all. Normal bridges may be damaged, but must not "
                 "collapse, so they're allowed the highest risk. Important bridges sit in between.")
        self.play(LaggedStart(*[FadeIn(c_) for c_ in cats], lag_ratio=0.25))
        self.sync()

        # ---------------- Eq 2.10
        self.clear_all()
        hd = self.headline("Eq 2.10  Probability of exceedance in T_D years")
        self.play(FadeIn(hd))
        steps = VGroup(
            MathTex(r"P(\text{exceeded in one year})=\frac{1}{T_R}", font_size=36),
            MathTex(r"P(\text{not exceeded in one year})=1-\frac{1}{T_R}", font_size=36),
            MathTex(r"P(\text{not exceeded in } T_D \text{ years})=\left(1-\frac{1}{T_R}\right)^{T_D}", font_size=36),
            MathTex(r"p=1-\left(1-\frac{1}{T_R}\right)^{T_D}", font_size=46, color=ACCENT),
        ).arrange(DOWN, buff=0.34).move_to(UP * 0.15)
        says = ["Let's build equation two point ten ourselves. It's only three steps. An earthquake with a return "
                "period T R has a chance of one over T R of being exceeded in any one year.",
                "So the chance it is not exceeded in one year is one minus one over T R.",
                "Treat the years as independent. The chance it's never exceeded in T D years is that, multiplied T D "
                "times: raised to the power T D.",
                "And the chance it is exceeded at least once is one minus all of that. That's equation two point ten."]
        for s_, m_ in zip(says, steps):
            self.say(s_)
            self.play(Write(m_))
            self.sync()
        ex = VGroup(*[Text(f"p = {p:.0%} in 50 years  →  T_R = {return_period(p, 50):.0f} years", font_size=22, color=c)
                      for p, c in [(0.10, RED_C), (0.05, ACCENT), (0.02, GREEN_C)]]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        ex.to_edge(DOWN, buff=0.3)
        self.play(steps[:3].animate.set_opacity(0.35))
        self.say(f"Flip it around and you get the famous numbers. Ten percent in fifty years? A return period of "
                 f"{return_period(0.10, 50):.0f} years. Five percent: {return_period(0.05, 50):.0f}. Two percent: "
                 f"{return_period(0.02, 50):.0f}. So that four seventy five you keep hearing about isn't magic. It's "
                 f"just ten percent in fifty years.")
        self.play(FadeIn(ex))
        self.sync()

        # ---------------- Fig 2.37
        self.clear_all()
        hd = self.headline("Fig 2.37  Return period, probability and design life")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 200, 50], [0, 5000, 1000], 7.4, 4.8, "T_D (years)", "T_R (years)", 20)
        VGroup(ax, labs).move_to([-2.2, -0.5, 0])
        nums = VGroup(*[Text(str(v), font_size=16, color=MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (1000, 2000, 3000, 4000, 5000)],
                      *[Text(str(v), font_size=16, color=MUTED).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (50, 100, 150, 200)])
        td = np.linspace(1, 200, 300)
        ps = [(0.50, MUTED), (0.25, PURPLE_C), (0.10, RED_C), (0.05, ACCENT), (0.02, GREEN_C), (0.01, BLUE_C)]
        cvs, tags = VGroup(), VGroup()
        for p, c in ps:
            tr = return_period(p, td)
            cvs.add(curve(ax, td, tr, c, 3))
            ok = tr <= 5000
            xe, ye = td[ok][-1], tr[ok][-1]
            tags.add(Text(f"{p:.0%}", font_size=18, color=c).next_to(ax.c2p(xe, ye), RIGHT if xe > 190 else UP, buff=0.08))
        self.say("Figure two point thirty seven plots that equation. Design life T D along the bottom, return period up "
                 "the side, and one curve for each probability of exceedance.")
        self.play(Create(ax), FadeIn(labs), FadeIn(nums))
        self.play(LaggedStart(*[Create(c_) for c_ in cvs], lag_ratio=0.2), run_time=4)
        self.play(FadeIn(tags))
        self.sync()
        pts = VGroup()
        for tr_, name, c in [(475, "Normal", RED_C), (975, "Important", ACCENT), (2475, "Critical", GREEN_C)]:
            dot = Dot(ax.c2p(50, tr_), color=c, radius=0.09)
            lab_ = Text(f"{tr_}  {name}", font_size=18, color=c).next_to(dot, RIGHT, buff=0.12).shift(UP * 0.12)
            pts.add(dot, BackgroundRectangle(lab_, color=BG, fill_opacity=0.85, buff=0.04), lab_)
        self.say("The draft Indian code, I S eighteen ninety three of twenty twenty five, uses three of these points at "
                 "fifty years. Four seventy five years for Normal bridges, nine seventy five for Important, and twenty "
                 "four seventy five for Critical. The more critical the bridge, the rarer the earthquake it's designed "
                 "for.")
        self.play(LaggedStart(*[FadeIn(x) for x in pts], lag_ratio=0.2))
        self.sync()
        side = VGroup(Text("design life T_D used by codes", font_size=20, color=INK, weight=BOLD),
                      Text("50 yr: draft IS 1893 (2025)", font_size=18, color=MUTED),
                      Text("75 yr: AASHTO, CSA S6, CALTRANS", font_size=18, color=MUTED),
                      Text("100 yr: NZTA", font_size=18, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UR, buff=0.5).shift(DOWN * 0.9)
        self.say("Some codes talk in return periods, some in probabilities, but they all follow this rule. They just "
                 "pick different design lives: fifty years in the Indian draft, seventy five in AASHTO, C S A and "
                 "CALTRANS, and a hundred in New Zealand.")
        self.play(FadeIn(side))
        self.sync()
        self.why("Why does the return period climb with design life?",
                 ["a longer life gives the earthquake more years to turn up",
                  "to keep the same chance over more years, each year must be safer",
                  "so the design earthquake must be rarer: a longer return period"],
                 a_say="Because a longer life gives the earthquake more chances to happen. If you still want only ten "
                       "percent over a hundred years, each single year has to be safer, so you design for a rarer, "
                       "stronger earthquake.")

        # ---------------- conditional vs absolute
        self.clear_all()
        hd = self.headline("Two kinds of risk")
        self.play(FadeIn(hd))
        c1 = VGroup(Text("conditional risk", font_size=28, color=BLUE_C, weight=BOLD),
                    MathTex(r"P(DS\ge ds\,|\,IM=im)", font_size=34),
                    para("assume an earthquake of this intensity happens. Intensity- and scenario-based.", 20, INK, 5.0)).arrange(DOWN, buff=0.3)
        c2 = VGroup(Text("absolute risk", font_size=28, color=RED_C, weight=BOLD),
                    MathTex(r"P(DS\ge ds\,;\,L)", font_size=34),
                    para("all earthquakes, weighted by how likely they are at location L. Time-based.", 20, INK, 5.0)).arrange(DOWN, buff=0.3)
        VGroup(c1, c2).arrange(RIGHT, buff=1.2, aligned_edge=UP).move_to(DOWN * 0.1)
        self.say("Earthquakes are low-probability, high-consequence events, so we need probabilistic answers. There "
                 "are two flavours of risk. Conditional risk says: suppose an earthquake of this intensity happens. "
                 "What's the chance of reaching this damage state? Absolute risk drops the suppose. It counts every "
                 "earthquake, weighted by how likely it is at this location.")
        self.play(FadeIn(c1, shift=UP * 0.2))
        self.play(FadeIn(c2, shift=UP * 0.2))
        self.sync()

        # ---------------- cloud analysis
        im, edp, a, b, s, med, pc = cloud_data()
        self.clear_all()
        self.set_corner("2.6.1.1  Cloud analysis")
        hd = self.headline("Cloud analysis: unscaled records, a regression line")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0.4, 1.1, 0.1], [0, 500, 100], 7.0, 4.6, "IM = SA(0.8 s) (g)", "EDP = drift demand (mm)", 20)
        VGroup(ax, labs).move_to([-1.8, -0.5, 0])
        dots = VGroup(*[Dot(ax.c2p(x, min(y, 495)), radius=0.06, color=BLUE_C) for x, y in zip(im, edp)])
        self.say("First, cloud analysis. Our example bridge has a period of zero point eight seconds, and we want its "
                 "performance at an intensity of zero point seven g. We pick records whose intensity is already near "
                 "that, say zero point five to one g, and we don't scale them at all.")
        self.play(Create(ax), FadeIn(labs))
        self.play(LaggedStart(*[FadeIn(d_, scale=0.5) for d_ in dots], lag_ratio=0.05), run_time=3)
        self.sync()
        xs = np.linspace(0.42, 1.08, 60)
        reg = curve(ax, xs, np.exp(a + b * np.log(xs)), ACCENT, 4)
        yl = DashedLine(ax.c2p(0.4, EDP_YIELD), ax.c2p(1.1, EDP_YIELD), color=GREEN_C)
        yl_t = Text("yielding: 200 mm", font_size=18, color=GREEN_C).next_to(ax.c2p(1.1, EDP_YIELD), UP, buff=0.08).shift(LEFT * 0.8)
        self.say("Run the analysis, plot every result, and you get a scattered cloud: that's the name. Now we assume "
                 "demand is lognormal, so we fit a straight line by least squares, in log-log space. Yielding happens "
                 "at a drift of two hundred millimetres.")
        self.play(Create(reg), Create(yl), FadeIn(yl_t))
        self.sync()
        vline = DashedLine(ax.c2p(IM_EVAL, 0), ax.c2p(IM_EVAL, 500), color=MUTED)
        ys = np.linspace(20, 495, 120)
        surv = 1 - _norm.cdf(np.log(ys / med) / s)
        sx = [IM_EVAL + 0.25 * v for v in surv]
        ccdf = curve(ax, sx, ys, PURPLE_C, 3)
        res = MathTex(r"P(EDP>200\,|\,IM=0.7g)", r"=", f"{pc:.0%}".replace("%", r"\%"), font_size=27).move_to([3.4, 1.3, 0])
        res[2].set_color(ACCENT)
        regf = MathTex(r"\ln EDP = a + b\ln IM", font_size=30).next_to(res, DOWN, buff=0.4)
        sig = Text(f"spread around the line: beta = {s:.2f}", font_size=20, color=MUTED).next_to(regf, DOWN, buff=0.25)
        self.say(f"At zero point seven g, the line gives a median drift, and the scatter around the line gives the "
                 f"spread. That defines a lognormal distribution, drawn sideways here. The area above two hundred "
                 f"millimetres is the conditional risk of yielding: {pc:.0%} for our toy cloud. The thesis's example "
                 f"gives fifty seven percent.")
        self.play(Create(vline), Create(ccdf))
        self.play(Write(regf), FadeIn(sig))
        self.play(Write(res))
        self.sync()
        self.why("Cloud analysis: what's good and what's risky?",
                 ["good: no scaling, so every record keeps its real character",
                  "risky: it assumes the median and spread change linearly (in logs) with IM",
                  "over a wide range of IM that assumption can be badly wrong"],
                 a_say="The good part: the records aren't scaled, so they keep their real character. The risky part: "
                       "the whole thing leans on a straight line. Over a narrow range of intensity, fine. Over a wide "
                       "range, the median and spread don't really follow a straight line, and the errors pile up.")

        # ---------------- single stripe
        e_s, med_s, s_s, p_s, n_s = stripe_data()
        self.clear_all()
        self.set_corner("2.6.1.2  Single stripe analysis")
        hd = self.headline("Single stripe analysis: scale everything to one IM")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0.4, 1.1, 0.1], [0, 500, 100], 7.0, 4.6, "IM = SA(0.8 s) (g)", "EDP = drift demand (mm)", 20)
        VGroup(ax, labs).move_to([-1.8, -0.5, 0])
        rng = np.random.default_rng(2)
        src_im = rng.uniform(0.45, 1.05, len(e_s))
        moving = VGroup(*[Dot(ax.c2p(x, min(y, 495)), radius=0.06, color=BLUE_C) for x, y in zip(src_im, e_s)])
        self.say("Single stripe analysis takes another route. Every record is scaled to exactly the intensity we "
                 "care about, zero point seven g, and then analysed.")
        self.play(Create(ax), FadeIn(labs), FadeIn(moving))
        self.play(*[d_.animate.move_to(ax.c2p(IM_EVAL, min(y, 495))) for d_, y in zip(moving, e_s)], run_time=2.5)
        yl = DashedLine(ax.c2p(0.4, EDP_YIELD), ax.c2p(1.1, EDP_YIELD), color=GREEN_C)
        ys = np.linspace(20, 495, 120)
        surv = 1 - _norm.cdf(np.log(ys / med_s) / s_s)
        ccdf = curve(ax, [IM_EVAL + 0.25 * v for v in surv], ys, PURPLE_C, 3)
        res = MathTex(r"P(EDP>200\,|\,IM=0.7g)", r"=", f"{p_s:.0%}".replace("%", r"\%"), font_size=27).move_to([3.4, 1.3, 0])
        res[2].set_color(ACCENT)
        st = VGroup(Text(f"median {med_s:.0f} mm, beta {s_s:.2f}", font_size=20, color=MUTED),
                    Text(f"{n_s} of {len(e_s)} records exceed 200 mm", font_size=20, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(res, DOWN, buff=0.35)
        self.say(f"The results line up in one vertical stripe: hence the name. From the stripe we simply compute the "
                 f"median and the spread, fit a lognormal, and read off the chance of exceeding two hundred "
                 f"millimetres: {p_s:.0%} here, and sixty eight percent in the thesis's example. No regression "
                 f"line needed.")
        self.play(Create(yl), Create(ccdf))
        self.play(Write(res), FadeIn(st))
        self.sync()
        self.why("So is single stripe simply better?",
                 ["more accurate: no extra regression assumption",
                  "but every record must be scaled, which brings its own problems",
                  "and it only answers intensity-based questions"],
                 a_say="It's more accurate, because there's no regression assumption. But every record has to be "
                       "scaled, which brings in all the scaling headaches from part E. And since everything sits at one "
                       "intensity, it only serves intensity-based evaluation.")

        # ---------------- Eq 2.11
        self.clear_all()
        self.set_corner("2.6.2  Absolute risk")
        hd = self.headline("Eq 2.11  Absolute risk: total probability theorem")
        self.play(FadeIn(hd))
        e211 = MathTex(r"P(DS\ge ds\,;\,L)", r"=", r"\int_0^\infty", r"P(DS\ge ds\,|\,im)",
                       r"\left|\frac{d\lambda(IM\ge im\,;\,L)}{d(im)}\right|", r"d(im)", font_size=40).move_to(UP * 1.0)
        e211[3].set_color(PURPLE_C)
        e211[4].set_color(BLUE_C)
        b1 = Brace(e211[3], DOWN, color=PURPLE_C)
        b1t = Text("fragility function", font_size=20, color=PURPLE_C).next_to(b1, DOWN, buff=0.1)
        b2 = Brace(e211[4], DOWN, color=BLUE_C)
        b2t = Text("hazard function (slope)", font_size=20, color=BLUE_C).next_to(b2, DOWN, buff=0.1)
        self.say("Absolute risk is what uniform risk really needs, because it is about a category of bridges in a "
                 "region, not one hypothetical earthquake. Equation two point eleven comes from the total probability "
                 "theorem.")
        self.play(Write(e211))
        self.sync()
        self.say("Read it slowly. For every intensity level, take the chance of reaching the damage state at that "
                 "intensity: that's the fragility function, from our nonlinear analyses. Multiply by how often that "
                 "intensity happens at location L: the slope of the hazard curve. Then add it up over all "
                 "intensities.")
        self.play(GrowFromCenter(b1), FadeIn(b1t))
        self.play(GrowFromCenter(b2), FadeIn(b2t))
        self.sync()
        wl = para("The hazard function comes from Eq 2.5 (site-specific) or Eq 2.8 (code-based). The fragility "
                  "function has to come from nonlinear response history analysis, by one of two methods.",
                  22, MUTED, 11).to_edge(DOWN, buff=0.6)
        self.say("The hazard part we already have, from equation two point five for a site-specific study, or two "
                 "point eight from a code. The fragility part has to come from nonlinear response history analysis. "
                 "And there are two popular ways to do it.")
        self.play(FadeIn(wl))
        self.sync()

        # ---------------- multiple stripes analysis + MLE
        edps, p_par, counts, th_m, be_m = msa_data()
        self.clear_all()
        self.set_corner("2.6.2.1  Multiple stripes analysis")
        hd = self.headline("Multiple stripes analysis: a stripe at every level")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 1.4, 0.2], [0, 700, 100], 6.0, 4.4, "IM = SA(0.8 s) (g)", "EDP (mm)", 18)
        VGroup(ax, labs).move_to([-3.6, -0.6, 0])
        yl = DashedLine(ax.c2p(0, EDP_YIELD), ax.c2p(1.4, EDP_YIELD), color=GREEN_C)
        stripes = VGroup()
        for im_, e in zip(MSA_IMS, edps):
            stripes.add(VGroup(*[Dot(ax.c2p(im_, min(y, 690)), radius=0.045, color=RED_C if y > EDP_YIELD else BLUE_C) for y in e]))
        self.say("Multiple stripes analysis simply repeats the single stripe at several intensity levels. Here, six "
                 "levels, twenty records each. Red dots crossed two hundred millimetres, blue ones didn't.")
        self.play(Create(ax), FadeIn(labs), Create(yl))
        self.play(LaggedStart(*[FadeIn(s_) for s_ in stripes], lag_ratio=0.25), run_time=4)
        self.sync()
        fx, flab = plot_axes([0, 1.4, 0.2], [0, 1, 0.25], 5.0, 4.4, "IM = SA(0.8 s) (g)", "P(yielding)", 18)
        VGroup(fx, flab).move_to([3.6, -0.6, 0])
        hollow = VGroup(*[Circle(radius=0.09, color=PINK, stroke_width=3).move_to(fx.c2p(x, p)) for x, p in zip(MSA_IMS, p_par)])
        solid = VGroup(*[Dot(fx.c2p(x, c / 20), radius=0.06, color=BLUE_C) for x, c in zip(MSA_IMS, counts)])
        self.say("Two ways to turn stripes into a fragility. Parametric: fit a lognormal to each stripe, and read the "
                 "chance of passing two hundred millimetres. Those are the hollow pink circles. Empirical: just count. "
                 f"At the first level, {counts[0]} of twenty records yielded. At the fourth, {counts[3]} of twenty. "
                 "Those are the solid blue dots.")
        self.play(Create(fx), FadeIn(flab))
        self.play(LaggedStart(*[Create(h) for h in hollow], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(d_) for d_ in solid], lag_ratio=0.15))
        self.sync()
        self.say("They land more or less on top of each other. But counting is simpler, and makes no assumption about "
                 "the distribution. And look at the stripes on the left: their spread grows with intensity. So the "
                 "straight-line assumption of cloud analysis doesn't hold across a wide range.")
        self.play(Indicate(stripes[-1], color=ACCENT))
        self.sync()
        # make room for the likelihood: drop the stripes, slide the fragility plot left
        self.play(FadeOut(VGroup(ax, labs, yl, stripes)),
                  VGroup(fx, flab, hollow, solid).animate.move_to([-3.0, -0.6, 0]), run_time=1.2)
        xs = np.linspace(0.02, 1.4, 120)
        frag = curve(fx, xs, _norm.cdf(np.log(xs / th_m) / be_m), GREEN_C, 4)
        mle = MathTex(r"L=\prod_j \binom{n}{z_j} p_j^{\,z_j}(1-p_j)^{\,n-z_j}", font_size=34)
        mle2 = MathTex(r"p_j=\Phi\!\left(\frac{\ln(im_j/\theta)}{\beta}\right)", font_size=34)
        mres = Text(f"MLE: theta = {th_m:.2f} g, beta = {be_m:.2f}", font_size=20, color=GREEN_C)
        mg = VGroup(mle, mle2, mres).arrange(DOWN, buff=0.35).move_to([3.4, -0.2, 0])
        bg = BackgroundRectangle(mg, color=BG, fill_opacity=0.0, buff=0.1)
        self.say("Now we need a smooth curve through those points. The best tool is maximum likelihood estimation. "
                 "Each record either reached the damage state or it didn't, a yes or no. So at each level, the count "
                 "follows a binomial distribution. We pick the median theta and spread beta that make the counts we "
                 f"actually saw most likely. Here, theta comes out at {th_m:.2f} g and beta at {be_m:.2f}. That green "
                 "curve is the fragility function.")
        self.play(FadeIn(bg), Write(mle), Write(mle2))
        self.play(Create(frag), FadeIn(mres))
        self.sync()
        self.why("Why binomial likelihood, not a least squares fit?",
                 ["the outcome per record is binary: damage state reached or not",
                  "a binomial count is exactly that kind of data",
                  "so it weighs each level by how many records it really had"],
                 a_say="Because the data is yes or no. Damage state reached, or not. A binomial count describes exactly "
                       "that kind of data, so it gives each stripe the weight its records deserve, instead of "
                       "treating probabilities like ordinary measurements.")

        # ---------------- IDA
        imc, edpf, th_i, be_i = ida_data()
        self.clear_all()
        self.set_corner("2.6.2.2  Incremental dynamic analysis")
        hd = self.headline("Incremental dynamic analysis: turn up the volume")
        self.play(FadeIn(hd))
        ax, labs = plot_axes([0, 1.4, 0.2], [0, 400, 100], 6.0, 4.4, "IM = SA(0.8 s) (g)", "EDP (mm)", 18)
        VGroup(ax, labs).move_to([-3.6, -0.6, 0])
        yl = DashedLine(ax.c2p(0, EDP_YIELD), ax.c2p(1.4, EDP_YIELD), color=GREEN_C)
        xs = np.linspace(0, 1.4, 120)
        idas = VGroup(*[curve(ax, xs, edpf(i, xs), MUTED, 2) for i in range(len(imc))])
        hits = VGroup(*[Dot(ax.c2p(c, EDP_YIELD), radius=0.06, color=BLUE_C) for c in imc])
        self.say("Incremental dynamic analysis works the other way round. Take one suite of records. Scale each one "
                 "up, step by step, running an analysis every time, until it pushes the pier past the damage state. "
                 "Join the points and you get one I D A curve per record.")
        self.play(Create(ax), FadeIn(labs), Create(yl))
        self.play(LaggedStart(*[Create(c_) for c_ in idas], lag_ratio=0.1), run_time=4)
        self.sync()
        fn = Text("note: like the thesis, IM is on the x-axis and EDP on the y-axis", font_size=17, color=MUTED).to_edge(DOWN, buff=0.35)
        self.say("A small detail the thesis is proud of: it puts intensity on the horizontal axis and demand on the "
                 "vertical one, the opposite of most papers. Why? Because demand depends on intensity, and the "
                 "independent variable belongs on the x axis. Mathematicians everywhere nod.")
        self.play(FadeIn(fn))
        self.sync()
        fx, flab = plot_axes([0, 1.4, 0.2], [0, 1, 0.25], 5.0, 4.4, "IM = SA(0.8 s) (g)", "P(yielding)", 18)
        VGroup(fx, flab).move_to([3.6, -0.6, 0])
        n = len(imc)
        emp = VGroup(*[Circle(radius=0.08, color=PINK, stroke_width=3).move_to(fx.c2p(c, (k + 1) / n)) for k, c in enumerate(imc)])
        frag = curve(fx, xs[1:], _norm.cdf(np.log(xs[1:] / th_i) / be_i), GREEN_C, 4)
        res = Text(f"theta = {th_i:.2f} g, beta = {be_i:.2f}", font_size=20, color=GREEN_C).next_to(fx.c2p(1.4, 0.08), UL, buff=0.1)
        self.say("Mark where each curve crosses two hundred millimetres: the blue dots. Below any intensity, count how "
                 "many records have already crossed, divide by the total, and you get the empirical fragility points. "
                 f"Fit a lognormal, and there's the fragility curve: median {th_i:.2f} g, spread {be_i:.2f}.")
        self.play(LaggedStart(*[FadeIn(h) for h in hits], lag_ratio=0.08))
        self.play(Create(fx), FadeIn(flab))
        self.play(LaggedStart(*[Create(e_) for e_ in emp], lag_ratio=0.08))
        self.play(Create(frag), FadeIn(res))
        self.sync()
        self.why("IDA is so neat. What's the catch?",
                 ["one suite of records is scaled to every intensity",
                  "but weak and strong earthquakes really have different characteristics",
                  "so heavily scaled records can give unrealistic results",
                  "fixes: truncated IDA with MLE, or MSA with a record set per level"],
                 a_say="The catch is that the same records get scaled to every intensity. But real small earthquakes "
                       "and real big ones are different animals: different duration, different frequency content. "
                       "Scaling a small one up five times doesn't make it a big one. Fixes include truncated I D A "
                       "with maximum likelihood, or multiple stripes with a fresh record set for each level.")

        # ---------------- comparison
        self.clear_all()
        hd = self.headline("Four ways to get from analyses to probabilities")
        self.play(FadeIn(hd))
        tb = table([["Method", "Records", "Gives", "Watch out for"],
                    ["Cloud", "unscaled, IM near target", "conditional risk", "linear regression over wide IM"],
                    ["Single stripe", "scaled to one IM", "conditional risk", "scaling; one IM only"],
                    ["Multiple stripes", "a set per IM level", "fragility, absolute risk", "effort and data"],
                    ["IDA", "one set, scaled up", "fragility, absolute risk", "unrealistic scaled records"]],
                   size=21).move_to(UP * 0.1)
        self.say("Let's line them up. Cloud and single stripe give conditional risk at one intensity. Multiple stripes "
                 "and I D A give the whole fragility curve, which feeds the absolute risk of equation two point "
                 "eleven. Multiple stripes is the most realistic, at the price of more effort. And cloud analysis is "
                 "also used for fragility, if you have a big enough set of records to cover a wide range.")
        self.play(FadeIn(tb))
        self.sync()

        self.check("Using Eq. 2.10, what is the chance of exceeding the 2475-year shaking in a 50-year design life?",
                   [r"p = 1 - (1 - 1/2475)^50 = 0.020, about 2 percent.",
                    "The same sum with 475 years gives about 10 percent."],
                   q_say="Let's use equation two point ten. A design life of fifty years, and shaking with a return "
                         "period of two thousand four hundred and seventy-five years. What's the chance it is "
                         "exceeded during the design life? Grab a calculator.",
                   a_say="One minus, one minus one over two four seven five, to the power fifty. That's zero point "
                         "zero two, about two percent. Do the same with four hundred and seventy-five years and you "
                         "get about ten percent. Those are the two classic design levels.", think=5.0)
        self.recap(["Eq 2.10: p = 1 - (1 - 1/T_R)^T_D; 475, 975, 2475 years",
                    "Conditional risk: given one IM (cloud, single stripe)",
                    "Absolute risk, Eq 2.11: fragility x hazard slope, integrated",
                    "Fragility from multiple stripes (+ binomial MLE) or IDA",
                    "MSA is most realistic; IDA scales one set too far"],
                   "Quick recap. Equation two point ten links probability, design life and return period. Conditional "
                   "risk comes from cloud or single stripe analysis. Absolute risk, equation two point eleven, needs "
                   "a fragility curve, from multiple stripes with maximum likelihood, or from I D A.")


# =============================================================================
class C2S18_GapsObjectivesScope(LectureScene):
    def construct(self):
        self.section_title("2.7 – 2.9", "So what's missing, and what will this thesis do?",
                           "gap areas, objectives and scope")

        # ---------------- gaps
        self.clear_all()
        self.set_corner("2.7  Gap areas")
        hd = self.headline("Three gaps in the literature")
        self.play(FadeIn(hd))
        g = VGroup(
            para("1  Codes use uniform hazard, but uniform hazard does not give uniform risk: bridges differ in "
                 "capacity, and hazard curves differ in shape from region to region.", 22, INK, 11.5),
            para("2  Category-wise uniform risk-based design of single-column piers is barely explored, and there is no "
                 "guidance to cut down the design iterations it needs.", 22, INK, 11.5),
            para("3  The effect of all three components of shaking together on risk is even less explored.", 22, INK, 11.5),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.5)
        says = ["We've walked through two hundred years of earthquake engineering in one chapter. So, what's missing? "
                "Gap one. Codes design for uniform hazard. But as we saw in chapter one, uniform hazard does not "
                "give uniform risk. Bridges have different capacities, and hazard curves have different shapes in "
                "different regions.",
                "Gap two. Designing so that every bridge in a category has the same risk, for single-column piers, is "
                "barely explored. And performance-based design needs several rounds of revisions, but nobody tells "
                "you how to cut them down.",
                "Gap three. Doing all of this with all three components of shaking at once is even less trodden."]
        for s_, x in zip(says, g):
            self.say(s_)
            self.play(FadeIn(x, shift=UP * 0.15))
            self.sync()
        sub = VGroup(*[Text(t, font_size=21, color=ACCENT) for t in
                       ["(a) identify and quantify damage", "(b) select and scale ground motions",
                        "(c) pick an efficient intensity measure"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(g, DOWN, buff=0.45).align_to(g, LEFT).shift(RIGHT * 0.5)
        if sub.width > 12.5:
            sub.scale_to_fit_width(12.5)
        self.say("And with tri-directional analysis, three specific challenges stand in the way. How to identify and "
                 "quantify damage. How to select and scale the ground motions. And which intensity measure gives the "
                 "most efficient fragility. Plus, the three-fold inadequacy we met a moment ago.")
        self.play(LaggedStart(*[FadeIn(x) for x in sub], lag_ratio=0.3))
        self.sync()

        # ---------------- Fig 2.42
        self.clear_all()
        self.set_corner("2.8  Objectives of the study")
        hd = self.headline("Fig 2.42  Category-wise uniform risk: expectation, status, fix")
        self.play(FadeIn(hd))
        tb = table([["", "Risk", "=  Hazard", "x  Vulnerability"],
                    ["Expectation", "uniform per bridge\ncategory", "uniform across region\nand periods", "uniform per bridge\ncategory"],
                    ["Current status", "not achieved", "achieved", "not achieved"],
                    ["Addressal", "", "", "category-specific improved\ndesign recommendations"]],
                   size=21).move_to(DOWN * 0.2)
        tb.cells[2][1].set_color(RED_C)
        tb.cells[2][2].set_color(GREEN_C)
        tb.cells[2][3].set_color(RED_C)
        tb.cells[3][3].set_color(ACCENT)
        self.say("Figure two point forty two puts the whole thesis in one table. Risk equals hazard times "
                 "vulnerability. What do codes expect? Risk that's the same for every bridge in a category, in every "
                 "zone. The hazard is uniform across regions and periods.")
        self.play(FadeIn(tb.cells[0][0]), *[FadeIn(c) for c in tb.cells[0][1:]], FadeIn(tb[0]))
        self.play(*[FadeIn(c) for c in tb.cells[1]])
        self.sync()
        self.say("Status? The hazard part is done: it really is uniform. But the risk is not uniform, and neither is "
                 "the vulnerability. So if risk must be equal, and hazard is fixed, there's only one knob left to turn. "
                 "The vulnerability. In other words, the structural design.")
        self.play(*[FadeIn(c) for c in tb.cells[2]])
        self.sync()
        self.say("And that's the fix: design recommendations specific to each bridge category, and each zone.")
        self.play(*[FadeIn(c) for c in tb.cells[3]])
        self.play(Indicate(tb.cells[3][3], color=ACCENT))
        self.sync()

        # ---------------- three design parameters
        self.clear_all()
        hd = self.headline("Three knobs on a single-column pier")
        self.play(FadeIn(hd))
        sec = Square(3.0, stroke_color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.3).move_to([-3.6, -0.4, 0])
        hoop = Square(2.5, stroke_color=BLUE_C, stroke_width=4).move_to(sec)
        bars = VGroup(*[Dot(sec.get_center() + np.array([x, y, 0]), radius=0.1, color=GREEN_C)
                        for x in np.linspace(-1.05, 1.05, 5) for y in np.linspace(-1.05, 1.05, 5)
                        if abs(x) > 1 or abs(y) > 1])
        arr = Arrow(sec.get_top() + UP * 1.1, sec.get_top(), color=ACCENT, buff=0.05, stroke_width=6)
        knobs = VGroup(Text("axial load ratio  P / (f'c A)", font_size=26, color=ACCENT),
                       Text("longitudinal reinforcement  (%)", font_size=26, color=GREEN_C),
                       Text("transverse reinforcement  (%)", font_size=26, color=BLUE_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([2.6, -0.3, 0])
        self.say("So the thesis focuses on the structural design of single-column R C piers, through three design "
                 "parameters. The axial load ratio: how hard the deck presses on the pier, relative to its strength.")
        self.play(FadeIn(sec), GrowArrow(arr), FadeIn(knobs[0]))
        self.sync()
        self.say("The percentage of longitudinal reinforcement: the vertical bars that carry bending.")
        self.play(LaggedStart(*[FadeIn(b_, scale=0.5) for b_ in bars], lag_ratio=0.04), FadeIn(knobs[1]))
        self.sync()
        self.say("And the percentage of transverse reinforcement: the hoops that confine the core and hold the bars "
                 "from buckling. Remember Mander's model? This is where it pays off. The goal: prescribe these three "
                 "for each zone and each category, so that risk comes out uniform across the country.")
        self.play(Create(hoop), FadeIn(knobs[2]))
        self.sync()

        # ---------------- objectives
        self.clear_all()
        hd = self.headline("The four objectives")
        self.play(FadeIn(hd))
        objs = [("1", "A damage method usable for risk, and for design, evaluation and inspection at once", BLUE_C),
                ("2", "Ground motion scaling methods for tri-directional analysis, and the most efficient one", GREEN_C),
                ("3", "A uniform risk-based design procedure, with ways to cut design iterations", ACCENT),
                ("4", "Ready-to-use design recommendations for single-column RC piers in India", PURPLE_C)]
        ol = VGroup(*[VGroup(Text(a, font_size=40, color=c, weight=BOLD), para(b, 24, INK, 10.0)).arrange(RIGHT, buff=0.4)
                      for a, b, c in objs]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(DOWN * 0.2)
        says = ["So, the aim: a category-wise uniform risk-based earthquake-resistant design procedure for single-column "
                "R C piers, using tri-directional nonlinear response history analysis. Four objectives get us there. "
                "One: a way to identify and quantify damage that works for risk, and also for design, evaluation and "
                "inspection. That's the three-fold inadequacy, solved. Chapter three.",
                "Two: methods to scale ground motions for tri-directional analysis, and find the most efficient one.",
                "Three: a design procedure that delivers uniform risk, with strategies to cut down the revisions.",
                "And four: specific design recommendations for Indian bridge piers that engineers can use straight "
                "away. Not just a paper result, a practical tool."]
        for s_, o in zip(says, ol):
            self.say(s_)
            self.play(FadeIn(o, shift=RIGHT * 0.2))
            self.sync()

        # ---------------- scope: Fig 2.43
        self.clear_all()
        self.set_corner("2.9  Scope of the study")
        hd = self.headline("Fig 2.43  The bridge this thesis studies")
        self.play(FadeIn(hd))
        ground = Line([-6.6, -1.6, 0], [-0.4, -1.6, 0], color=MUTED)
        deck = Rectangle(width=6.2, height=0.32, stroke_color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.6).move_to([-3.5, 0.9, 0])
        piers = VGroup(*[Rectangle(width=0.32, height=2.34, stroke_color=CONCRETE, fill_color=CONCRETE, fill_opacity=0.5).move_to([x, -0.43, 0])
                         for x in (-5.0, -3.5, -2.0)])
        joints = VGroup(*[Line([x, 0.74, 0], [x, 1.06, 0], color=BG, stroke_width=3) for x in (-4.25, -2.75)])
        span = VGroup(DoubleArrow([-5.0, 1.5, 0], [-3.5, 1.5, 0], color=ACCENT, buff=0, tip_length=0.15),
                      Text("20 m", font_size=18, color=ACCENT).move_to([-4.25, 1.75, 0]))
        hd_t = Text("H / D > 3", font_size=20, color=INK).next_to(piers[2], RIGHT, buff=0.2)
        bear = VGroup(*[Triangle(color=c, fill_opacity=0.9).scale(0.11).move_to([x, 0.66, 0])
                        for x, c in [(-5.0, RED_C), (-3.5, ACCENT), (-2.0, GREEN_C)]])
        key = VGroup(*[VGroup(Triangle(color=c, fill_opacity=0.9).scale(0.1), Text(t, font_size=16, color=MUTED)).arrange(RIGHT, buff=0.12)
                       for c, t in [(RED_C, "restraint"), (ACCENT, "guided"), (GREEN_C, "free bearing")]]).arrange(RIGHT, buff=0.3).move_to([-3.5, -2.2, 0])
        sk = VGroup(ground, piers, deck, joints, span, hd_t, bear, key)
        self.say("Finally, the scope: exactly what kind of bridge is studied. Here's a sketch, like figure two point "
                 "forty three. A straight, horizontal bridge, with simply supported box girder spans of twenty metres, "
                 "on modern bearings: restrained, guided, and free. Each pier is a single column, slender, with height "
                 "more than three times its width.")
        self.play(FadeIn(sk))
        self.sync()
        sc = VGroup(*[VGroup(Text("•", font_size=20, color=ACCENT), para(t, 19, INK, 5.6)).arrange(RIGHT, buff=0.15, aligned_edge=UP) for t in
                      ["square solid section, single curvature, flexure-governed, concentric load",
                       "damage method also covers eccentric load and rectangular or circular sections",
                       "M35 concrete, Fe500 steel",
                       "hard rock: open foundation, fixed base, no soil-structure interaction",
                       "1-way 3-lane traffic on a 12 m carriageway, plus dead loads",
                       "shear failure still checked",
                       "risk: semi-probabilistic, record-to-record variability only",
                       "demonstrated for collapse; works for other damage states"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        if sc.height > 5.6:
            sc.scale_to_fit_height(5.6)
        sc.move_to([3.4, -0.4, 0])
        self.say("And the fine print. Square solid sections, bending in single curvature, governed by flexure, loaded "
                 "concentrically. The damage method itself is wider: it also handles eccentric loads, and rectangular "
                 "and circular sections. Concrete grade M thirty five, steel Fe five hundred.")
        self.play(LaggedStart(*[FadeIn(x) for x in sc[:3]], lag_ratio=0.3))
        self.sync()
        self.say("Hard rock underneath, so an open foundation with a fixed base and no soil-structure interaction. "
                 "Traffic from a one-way, three-lane road on a twelve metre carriageway, plus dead loads. Shear failure "
                 "is still checked, even though the piers are flexure-governed.")
        self.play(LaggedStart(*[FadeIn(x) for x in sc[3:6]], lag_ratio=0.3))
        self.sync()
        self.say("And the risk estimates are semi-probabilistic: the only spread considered is record-to-record "
                 "variability of the ground motions. The examples focus on collapse risk, but the procedure works for "
                 "any damage state.")
        self.play(LaggedStart(*[FadeIn(x) for x in sc[6:]], lag_ratio=0.3))
        self.sync()
        self.why("Why fence the scope in so tightly?",
                 ["every extra variable multiplies thousands of tri-directional analyses",
                  "fixed choices make the trends from the three design knobs clear",
                  "the method itself is general; the recommendations are specific"],
                 a_say="Because every extra variable multiplies the number of tri-directional analyses, and each one "
                       "is expensive. Fixing the rest lets the effect of the three design knobs shine through. The "
                       "method stays general. Only the recommendations are specific.")

        # ---------------- chapter close
        self.clear_all()
        self.set_corner("End of Chapter 2")
        big = Text("Chapter 2, done!", font_size=48, color=ACCENT, weight=BOLD).shift(UP * 2.2)
        items = VGroup(*[bullet_text(t, 24) for t in
                         ["design codes and how they set the design earthquake",
                          "hazard: deterministic, probabilistic, uniform hazard spectra",
                          "how we model piers: hinges, fibres, steel and concrete laws",
                          "pushover, response history, record selection and scaling",
                          "damage indices, risk, fragility, and the gaps"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(DOWN * 0.1)
        self.say("And that's chapter two! Look how far we've come. Design codes and their design earthquakes. Hazard, "
                 "deterministic and probabilistic. How to model a pier, right down to the stress-strain laws. How to "
                 "push it and shake it. And finally damage, risk and fragility, and the gaps this thesis fills.")
        self.play(FadeIn(big, shift=DOWN * 0.2))
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in items], lag_ratio=0.25))
        self.sync()
        quote = VGroup(Text("“Damage assessment is not about pointing fingers —", font_size=24, color=INK, slant=ITALIC),
                       Text("it's about learning, evolving, and protecting lives.”", font_size=24, color=INK, slant=ITALIC),
                       Text("Mete Sozen, quoted at the start of Chapter 3", font_size=18, color=MUTED)).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.6)
        self.say("Chapter three opens with a quote from Mete Sozen. Damage assessment is not about pointing fingers. "
                 "It's about learning, evolving, and protecting lives. Next time, we build the damage envelope, and that "
                 "clever new damage index. See you there!")
        self.play(FadeIn(quote))
        self.sync(1.0)
