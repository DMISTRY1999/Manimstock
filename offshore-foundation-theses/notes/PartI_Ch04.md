# Part I, Chapter 4 — Soil whose stiffness changes with depth

*Lecture notes to read alongside the video "Part I, Chapter 4: Soil whose stiffness changes with depth"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 4.3]**, **[S18 Def. 4.2]**, **[S18 Table 4.2]**, **[S18 Fig. 4.7]**, **[S18 §4.2]**, **[S18 Prop. 1a]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, definition, table, figure, section or proposition *as numbered in the thesis*. |
| **[G p. 72]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 72, where the item is explained. |
| **[cited in S18, via G p. 68]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation or check written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A worked example with assumed numbers that only shows how a formula behaves. |
| **Our calculation** | A number computed for this course with `ch04_common.py`; it is not printed in the thesis or the guide. |

**About thesis page numbers.** The guide gives the thesis's equation, definition, table, figure and section
numbers, but not the printed thesis page of each item. So every item below is cited by its thesis number
together with the **guide page** that explains it. If you have the thesis PDF, PDF page = printed thesis page + 7
[G p. 6].

**Notation.** $z$ is depth (pointing down), $D$ the diameter, $L$ the skirt length, $\tilde z = z/D$ the
normalised depth, $G$ the shear modulus, $\nu$ Poisson's ratio. $K_V$ is the global vertical stiffness of a footing
or caisson; lower-case $k$ is a local spring of one slice (Chapter 3). "Homogeneous" means $G$ is the same
everywhere.

Every formula from which a number is quoted (Eqs 4.3, 4.4, 4.27, 4.33–4.43 and Tables 4.2–4.3) is coded once in
[`part1/ch04/ch04_common.py`](../part1/ch04/ch04_common.py). Every "worked here" number below was re-computed with
that code.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Explain why the stiffness of real soil grows with depth (Def. 4.1, Eq. 4.1).
2. State the two classic design methods for a footing on such soil, Mayne & Poulos (1999) and Gao et al. (1992)
   (Eqs 4.2–4.4), and say why they can disagree by tens of percent.
3. Derive, from work-equivalence and the strain energy, the two families of "weighted shear modulus" methods:
   stress-based (harmonic mean, springs in series) and strain-based (arithmetic mean, springs in parallel)
   (Eqs 4.5–4.26).
4. Explain how the thesis used 3D finite elements (3DFE) to test the hidden assumptions, and what it found
   (Eqs 4.27–4.32, Figs 4.3–4.5).
5. Explain why the base springs of a caisson follow the series average and the skirt springs the parallel average
   (Figs 4.7–4.16).
6. Use the modulus weighting method (Eqs 4.33–4.43, Tables 4.2–4.3) to turn a measured $G$ profile into caisson
   springs, and judge how accurate it is (Tables 4.4–4.5).

**The chapter in one paragraph.** Chapter 3 calibrated oxCaisson-LE for homogeneous soil. Real seabed soil gets
stiffer with depth, so the springs need a rule for a $G$ that varies with $z$. The chapter starts with the
classic special case, a rigid circular footing on the surface (a caisson with $L/D = 0$). Two well-known methods
for it both replace the varying soil with one equivalent uniform modulus, but average $G$ differently. An energy
argument (work-equivalence) shows that every such method is a weighted average of $G$ resting on one of two
opposite assumptions: that the *stress* pattern stays fixed when $G$ changes (giving a harmonic mean) or that the
*strain* pattern does (giving an arithmetic mean). 3DFE shows that the stress pattern is the one that stays put, so
Mayne & Poulos are right for footings. For caissons, the base behaves like a footing (series) while the rigid skirt
imposes one displacement on all its slices (parallel). The modulus weighting method combines the two with fitted
Weibull and uniform weights and improves the predicted stiffness a great deal [G pp. 66, 78–85].

---

## 0. Introduction and roadmap (video scene 0)

The chapter opens with a puzzle: two respected methods give stiffnesses 41% apart for the same footing on the same
soil (the worked example of Section 4) [G p. 70]. The plan [G p. 66]:

| Step | Question | Thesis items |
|---|---|---|
| Depth and stiffness | why does $G$ grow with depth? | Def. 4.1, Eq. 4.1 |
| Surface footing | why do two published methods disagree? | Eqs 4.2–4.4 |
| Work-equivalence | what does "equivalent uniform soil" mean? | Def. 4.2, Eqs 4.5–4.26 |
| 3DFE test | which hidden assumption is true? | Eqs 4.27–4.32, Figs 4.3–4.5 |
| Caissons | does the naive spring idea work, and which average suits which spring? | Figs 4.6–4.16 |
| Modulus weighting | the new method, calibrated and checked | Eqs 4.33–4.43, Tables 4.2–4.5 |

The "obvious" approach, giving each spring the $G$ of the soil at its own depth, is called the *naive assumption*
later in the chapter; it turns out to be badly wrong for the vertical springs (Section 15) [G pp. 66, 79].

---

## 1. Why soil stiffness grows with depth (video scene 1)

**Definition 4.1 (non-homogeneous, linear elastic soil)** [S18 Def. 4.1] [G p. 67]: linear elastic soil whose
shear modulus varies with depth, $G = G(z)$, but is uniform across each horizontal ($x$–$y$) plane; Poisson's ratio
$\nu$ is uniform everywhere. So "non-homogeneous" in this chapter means layered or graded in the vertical direction
only, the usual picture of a seabed built up by deposition. This restriction is what later allows $G$ to be taken
outside any integral over a horizontal plane (Eq. 4.8, Section 6).

**Eq. 4.1** [S18 Eq. 4.1] [G p. 67] is the empirical law for the small-strain stiffness:

$$\frac{G_0}{p_r} \propto \left(\frac{p'}{p_r}\right)^m .$$

Here $G_0$ is the initial (small-strain) shear modulus, $p'$ the mean effective stress (the average of the three
principal effective stresses), $p_r$ a reference stress (usually atmospheric pressure, about 100 kPa) that makes
both sides dimensionless, and $m$ an empirical exponent. $m = 0.5$ suits most clays and sands (Hardin & Black 1966,
1968; Shibuya et al. 1997; Wroth et al. 1979), while some argue $m = 1$ for normally consolidated clays (Gourvenec
2007) [cited in S18, via G p. 67].

*Why pressing grains makes soil stiffer.* Soil is a packing of grains, and its stiffness comes from the contacts
between them. Press two grains harder and their contact flattens and grows, so it resists more. Deeper soil carries
more weight above it, so its grains are pressed harder [G p. 67]. (The vacuum-packed coffee picture in the video is
an added illustration.)

**Background (added): why $G$ grows as a power of depth** [G p. 67]. In a deposit with submerged unit weight
$\gamma'$ and earth-pressure coefficient $K_0$,
$\sigma'_v = \gamma' z$ and $\sigma'_h = K_0\gamma' z$, so
$p' = (\sigma'_v + 2\sigma'_h)/3 = (1+2K_0)\gamma' z/3 \propto z$. With Eq. 4.1, $G_0 \propto z^m$: a square-root
curve for $m = 0.5$ (steep near the surface, then flattening), a straight line for $m = 1$. The profile used later
(Eq. 4.27) has exactly this form, with $\alpha$ in the role of $m$.

*Worked example* [G p. 67]: between 2 m and 8 m, $p'$ rises 4 times; with $m = 0.5$, $G_0$ rises $\sqrt 4 = 2$
times, with $m = 1$, 4 times. Choosing one "representative" $G$ for an 8 m caisson is therefore a guess.

---

## 2. The surface footing: our test bed (video scene 2)

A rigid circular footing on the surface is a degenerate caisson with $L/D = 0$: any method meant for caissons must
work for it, and it has a long literature with exact reference solutions [G p. 67].

**Eq. 4.2** [S18 Eq. 4.2] [G p. 68], for a smooth rigid circular footing on a homogeneous elastic half-space
(Boussinesq 1885; Poulos & Davis 1974):

$$K_V = \frac{V}{S_z} = \frac{2DG}{1-\nu},$$

with $V$ the vertical load, $S_z$ the settlement and $D$ the diameter. A *half-space* fills all the space below a
flat surface and extends without limit sideways and downwards [G p. 68].

*Why $K_V \propto D$ and not $D^2$* [G p. 68]: a wider footing presses on more soil, but it also stresses a deeper
zone (the pressure bulb grows with $D$), so the strained column gets longer. *Why $1/(1-\nu)$* [G p. 68]: from
$\nu = 0$ to $0.5$ the stiffness doubles, because soil that cannot change volume has to be pushed sideways out from
under the footing, which mobilises much more shearing.

*Worked example (illustration)* [G p. 68]: $D = 8$ m, $G = 20$ MPa, $\nu = 0.2$ give
$K_V = 2\times8\times20/0.8 = 400$ MN/m, so $V = 10$ MN settles it by 25 mm; with $\nu = 0.5$, $K_V = 640$ MN/m and
$S_z \approx 16$ mm.

*Smooth versus rough* [G p. 68]. Eq. 4.2 is for a smooth footing; the 3DFE footings are tied to the soil (rough).
Spence's rough-footing formula (Table 3.3), $K_V/GD = 2\ln(3-4\nu)/(1-2\nu)$, gives 2.63 at $\nu = 0.2$ against
2.50 for a smooth one; the two agree as $\nu \to 0.5$ (both about 3.92 at $\nu = 0.49$; our calculation). This is
why the homogeneous rows of Table 4.1 show about 2.65.

Many studies treated footings on non-homogeneous soil (Gibson 1967; Carrier & Christian 1973; Kassir & Chuaprasert
1974; Boswell & Scott 1975; Vrettos 1991; Selvadurai 1996) [cited in S18, via G p. 68]; the thesis compares the two
most widely cited design methods.

---

## 3. Method 1: Mayne & Poulos (1999) (video scene 3)

**Eq. 4.3** [S18 Eq. 4.3] [G pp. 68–69]:

$$K_V = \frac{2D}{1-\nu}\,G_\text{mayne},\qquad
G_\text{mayne} = \frac{1-\nu^2}{\int_0^\infty \frac1G(\tilde\sigma_z - 2\nu\tilde\sigma_r)\,d\tilde z},$$

$$\tilde\sigma_z = 1 - \frac{1}{\big(1+(0.5/\tilde z)^2\big)^{1.5}},\qquad
\tilde\sigma_r = \frac12+\nu-\frac{1+\nu}{\big((0.5/\tilde z)^2+1\big)^{0.5}}+\frac{0.5}{\big((0.5/\tilde z)^2+1\big)^{1.5}}.$$

$\tilde\sigma_z$ and $\tilde\sigma_r$ are the vertical (Boussinesq 1885) and radial (Poulos & Davis 1974) stresses
below the centre of a uniform circular load, divided by the average contact stress $q_z = V/(\pi D^2/4)$. The method
assumes that the settlement of the footing's centre equals the integral of the vertical strains below it.

**Derivation (thesis Appendix A.1, as explained in the guide)** [S18 App. A.1] [G p. 69]:
on the centreline Hooke's law gives $\varepsilon_z = (\sigma_z - 2\nu\sigma_r)/E$. With $E = 2(1+\nu)G$ and
$dz = D\,d\tilde z$, the settlement of a flexible footing's centre is
$\frac{q_zD}{2(1+\nu)}\int_0^\infty(\tilde\sigma_z-2\nu\tilde\sigma_r)/G\,d\tilde z$. A rigid footing settles $\pi/4$
times this. With $V = q_z\pi D^2/4$ the factors $\pi/4$ cancel, and writing $1+\nu = (1-\nu^2)/(1-\nu)$ gives Eq. 4.3.

**Checks** [G p. 69]. For uniform $G$, $\int_0^\infty(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z = 1-\nu^2$, so
$G_\text{mayne} = G$ and Eq. 4.2 is recovered; that is why the numerator is $1-\nu^2$. At the surface,
$\tilde\sigma_z = 1$ and $\tilde\sigma_r = \frac12+\nu$.

*The weight, plotted (our calculation).* For $\nu = 0.2$ the normalised weight
$(\tilde\sigma_z - 2\nu\tilde\sigma_r)/(1-\nu^2)$ starts at 0.75 and decays; about 40% of it lies in the top
$0.5D$, consistent with the guide's worked example [G p. 70].

*Why soft layers dominate.* Settlement is a sum of strains, each strain is stress divided by $G$, so a very soft
layer with a large $1/G$ can create a large settlement by itself. $G_\text{mayne}$ averages the flexibility $1/G$
and is pulled towards the soft layers. This is the "series" idea of Section 7.

---

## 4. Method 2: Gao et al. (1992), and the clash (video scene 4)

**Eq. 4.4** [S18 Eq. 4.4] [G pp. 69–70], for a rigid cylindrical punch on a non-homogeneous half-space:

$$K_V = \frac{2D}{1-\nu}\,G_\text{gao},\qquad G_\text{gao} = \int_0^\infty G\,\frac{dI_0}{d\tilde z}\,d\tilde z,$$

$$I_0 = \frac2\pi\arctan(2\tilde z) + \frac{(1-2\nu)(2\tilde z)\ln\!\big(\tfrac{1+(2\tilde z)^2}{(2\tilde z)^2}\big) - \frac{2\tilde z}{1+(2\tilde z)^2}}{2\pi(1-\nu)} .$$

It was derived with a first-order *moduli-perturbation* method: the displacements and stresses of the
non-homogeneous body are estimated from the known solution for a reference homogeneous body [G p. 69].

**Ends of $I_0$** [G p. 70]: $I_0(0) = 0$; as $\tilde z\to\infty$ the arctangent tends to $\pi/2$ and the fraction
to 0, so $I_0\to1$. Hence $dI_0/d\tilde z$ is a weight that adds up to 1, and $G_\text{gao}$ is an ordinary weighted
average of $G$ itself. For $\nu = 0.2$, $I_0 = 0.48$, $0.68$ and $0.83$ at $\tilde z = 0.5$, 1 and 2 [G p. 70]
(re-computed: 0.483, 0.679, 0.826), so about half the weight lies within $D/2$ of the surface.

**The two methods side by side** [G p. 70]. Both keep $2D/(1-\nu)$ and only replace $G$ by an average. Mayne &
Poulos average $1/G$ (a *harmonic* mean, dominated by soft layers); Gao et al. average $G$ (an *arithmetic* mean,
dominated by stiff layers).

*Worked example (illustration)* [G p. 70]: $\nu = 0.2$, $G = 10$ MPa in the top $0.5D$, 40 MPa below. The Mayne
weight in the top $0.5D$ is 0.40, so $1/G_\text{mayne} = 0.40/10 + 0.60/40 \approx 0.055$ and
$G_\text{mayne}\approx18.1$ MPa. Gao's weight in the top layer is $I_0(0.5) = 0.48$, so
$G_\text{gao} = 0.48\times10 + 0.52\times40 \approx 25.5$ MPa. The predicted stiffnesses differ by 41%.

Despite their different derivations, the two methods are conceptually alike (both weight the $G$ profile) but rest
on somewhat opposite assumptions, and codes give little guidance (API 2002). The thesis puts both into one energy
framework and tests their assumptions with 3DFE [G p. 70].

---

## 5. Work-equivalence (video scene 5)

Let $H_1$ be the real, non-homogeneous half-space and $H_2$ a homogeneous one with modulus $G_{eq}$. What makes
them "equivalent", and what is $G_{eq}$? [G p. 70]

**Definition 4.2 (work-equivalence)** [S18 Def. 4.2] [G p. 70]: two half-spaces are work-equivalent if it takes the
same amount of work (or load) to produce the same amount of uniaxial displacement on both, for example vertical
displacement only. For linear elastic half-spaces, work-equivalence is the same as strain-energy equivalence.
Because the displacement is uniaxial, there is a separate $G_{eq}$ for each spring.

**Background: why equal work gives one $G_{eq}$** [G p. 71]. Push the footing down by $\Delta$; in a linear body
$V = K_V\Delta$, so the work is the triangle $W = \frac12V\Delta = \frac12K_V\Delta^2$. By Clapeyron's theorem all
of it is stored as strain energy, $W = U$. Equal $U$ at equal $\Delta$ means equal $K_V$, and for a homogeneous
half-space $K_V\propto G$ (Eq. 4.2), so exactly one $G_{eq}$ matches. The task is to find it from $U_1 = U_2$.

---

## 6. The strain energy, plane by plane (video scene 6)

**Eq. 4.5** [S18 Eq. 4.5] [G p. 71]: $U = \iiint\sum_{i,j}\frac12\sigma_{ij}\varepsilon_{ij}\,dx\,dy\,dz$, over the
whole half-space. The $\frac12$ appears because stress grows from zero in proportion to strain (a triangle); the sum
collects all nine normal and shear components.

**Eq. 4.6** [S18 Eq. 4.6] [G p. 71], Hooke's law:
$\varepsilon_{ij} = \big[(1+\nu)\sigma_{ij} - \nu\delta_{ij}\sum_k\sigma_{kk}\big]/\big[2(1+\nu)G\big]$, where
$\delta_{ij}$ is the Kronecker delta and $2(1+\nu)G = E$. *Check (worked in the guide)*: a uniaxial stress
$\sigma$ gives $\varepsilon_{xx} = \sigma/E$ and $\varepsilon_{yy} = -\nu\sigma/E$.

**Eq. 4.7** [S18 Eq. 4.7] [G p. 71] substitutes Eq. 4.6 into Eq. 4.5, giving $U$ in terms of stresses only.

**Eq. 4.8** [S18 Eq. 4.8] [G p. 71]: because $G$ varies with depth only (Def. 4.1), it is constant on each
horizontal plane and comes outside the $x$–$y$ integrals:

$$U = \int_0^\infty\frac1G\,u_\sigma\,dz,\qquad u_\sigma = \iint\sum_{i,j}\tfrac12\sigma_{ij}\,
\frac{(1+\nu)\sigma_{ij}-\nu\delta_{ij}\sum_k\sigma_{kk}}{2(1+\nu)}\,dx\,dy .$$

$u_\sigma(z)$ is the *stress-based energy* of the plane at depth $z$: the strain energy per unit depth it would store,
under its actual stresses, if its shear modulus were 1. The real energy per unit depth is $u_\sigma/G$: for given
stresses a soft layer stores more energy, because it strains more [G p. 71].

---

## 7. The stress-based route: springs in series (video scene 7)

**Eqs 4.9–4.11** [S18 Eqs 4.9–4.11] [G p. 72]:
$U_1 = \int_0^\infty\frac1G(u_\sigma)_1\,dz$, $U_2 = \frac1{G_{eq}}\int_0^\infty(u_\sigma)_2\,dz$, and $U_1 = U_2$ gives
$\frac1{G_{eq}}\int_0^\infty(u_\sigma)_2\,dz = \int_0^\infty\frac1G(u_\sigma)_1\,dz$. This is exact but not yet useful,
because $(u_\sigma)_2$ belongs to the unknown equivalent half-space.

**Proposition 1a** [S18 Prop. 1a] [G p. 72]: $\int_0^\infty u_\sigma\,dz$ is equal for any work-equivalent
half-space. Then Eq. 4.11 becomes **Eq. 4.12**, which refers to the real soil only, and dividing by
$\int_0^\infty u_\sigma\,dz$ gives

$$\frac1{G_{eq}} = \int_0^\infty\frac1G\,w_\sigma\,d\tilde z\quad\text{(Eq. 4.13)},\qquad
w_\sigma = \frac{u_\sigma}{\int_0^\infty u_\sigma\,d\tilde z}\quad\text{(Eq. 4.14)}$$

[S18 Eqs 4.12–4.14] [G p. 72]. The switch from $dz$ to $d\tilde z$ is harmless: with $dz = D\,d\tilde z$ the factor
$D$ appears top and bottom and cancels (worked in the guide).

**Proposition 1b** [S18 Prop. 1b] [G p. 72]: $w_\sigma$ is invariant to $G$. Then one $w_\sigma$ per $\nu$, computed
once from a uniform half-space, serves every profile. Like a probability density, $w_\sigma\ge0$ and adds up to 1,
so Eq. 4.13 says that $1/G_{eq}$ is the weighted average of $1/G$: $G_{eq}$ is the *weighted harmonic mean* of $G$,
the average obtained by treating the horizontal planes as *springs in series*.

**Background: why "in series"** [G p. 73]. Stack a soft layer on a stiff one and press on top: both carry the same
force, each compresses by force times flexibility, so the flexibilities add, $1/K = 1/K_1 + 1/K_2$. Averaging $1/G$
is the continuous version, and the soft layer dominates ("a chain is as weak as its weakest link"). In the
stress-based picture the stress field is fixed (Prop. 1b), so each plane contributes energy, and therefore
settlement, in proportion to its flexibility.

*Worked example (illustration)* [G p. 73]: two layers with equal weights 0.5, $G = 10$ and 40 MPa. The series
(harmonic) average is $1/(0.5/10 + 0.5/40) = 16$ MPa; the parallel (arithmetic) average is 25 MPa. For equal weights
the arithmetic mean always exceeds the harmonic mean except in uniform soil (Background: the AM–HM inequality).

---

## 8. Mayne & Poulos is a stress-based method (video scene 8)

**Eq. 4.15** [S18 Eq. 4.15] [G p. 73]: taking the reciprocal of Eq. 4.3 and dividing by $1-\nu^2$,

$$\frac1{G_\text{mayne}} = \int_0^\infty\frac1G\,w_\text{mayne}\,d\tilde z,\qquad
w_\text{mayne} = \frac{\tilde\sigma_z-2\nu\tilde\sigma_r}{1-\nu^2},\qquad 1-\nu^2 = \int_0^\infty(\tilde\sigma_z-2\nu\tilde\sigma_r)\,d\tilde z .$$

The last relation (the uniform-soil check) shows that $w_\text{mayne}$ adds up to 1, so it has the same form as
$w_\sigma$. **The method of Mayne & Poulos therefore implicitly assumes Propositions 1a and 1b** [G p. 73].

It actually assumes more: its normalised stresses are always the Boussinesq ones, whatever $G$ is. Work-equivalent
half-spaces carry the same load for the same displacement, so the same $q_z$, so identical stresses and
$(u_\sigma)_1 = (u_\sigma)_2$ *plane by plane*. Stress-distribution invariance implies Proposition 1a, but not
necessarily the other way round, so it is the stronger assumption [G p. 73]. (The set diagram in the video is an
added illustration of this logic.)

---

## 9. The strain-based route: springs in parallel (video scene 9)

**Eq. 4.16** [S18 Eq. 4.16] [G p. 73], Hooke's law as stress from strain:
$\sigma_{ij} = 2G\big(\frac{\nu}{1-2\nu}\delta_{ij}\sum_k\varepsilon_{kk} + \varepsilon_{ij}\big)$; $\sum_k\varepsilon_{kk}$
is the volumetric strain and $2G\nu/(1-2\nu)$ is Lamé's constant $\lambda$ (Background).

**Eqs 4.17–4.18** [S18 Eqs 4.17–4.18] [G p. 74]: substituting into Eq. 4.5 and taking $G$ outside each plane
integral, now as a multiplier, $U = \int_0^\infty G\,u_\varepsilon\,dz$ with
$u_\varepsilon = \iint\sum_{i,j}\frac12\varepsilon_{ij}\big(\frac{2\nu}{1-2\nu}\delta_{ij}\sum_k\varepsilon_{kk}+2\varepsilon_{ij}\big)dx\,dy$.
$u_\varepsilon$ is the *strain-based energy* of a plane: what it would store, under its actual strains, if its $G$
were 1. For given strains a stiff layer stores more energy.

**Eqs 4.19–4.24 and Propositions 2a, 2b** [S18 Eqs 4.19–4.24, Props 2a–2b] [G p. 74]:
$U_1 = \int_0^\infty G(u_\varepsilon)_1dz$, $U_2 = G_{eq}\int_0^\infty(u_\varepsilon)_2dz$, and $U_1 = U_2$ gives Eq. 4.21.
*Proposition 2a*: $\int_0^\infty u_\varepsilon\,dz$ is equal for any work-equivalent half-space. Then

$$G_{eq} = \int_0^\infty G\,w_\varepsilon\,d\tilde z\quad\text{(Eq. 4.23)},\qquad
w_\varepsilon = \frac{u_\varepsilon}{\int_0^\infty u_\varepsilon\,d\tilde z}\quad\text{(Eq. 4.24)} .$$

*Proposition 2b*: $w_\varepsilon$ is invariant to $G$. Then $G_{eq}$ is the *weighted arithmetic mean* of $G$: the
planes act as *springs in parallel*.

**Series versus parallel** [G p. 75]. Springs in parallel share one displacement and their stiffnesses add, so a
stiff layer dominates. With the strain pattern fixed (Prop. 2b) each plane adds energy in proportion to $G$; with the
stress pattern fixed, in proportion to $1/G$. Which picture is right depends on whether the stresses or the strains
stay put when $G$ changes.

| | Series (stress-based) | Parallel (strain-based) |
|---|---|---|
| Fixed when $G$ changes | stress pattern (Prop. 1b) | strain pattern (Prop. 2b) |
| Each plane adds energy ∝ | $1/G$ | $G$ |
| Average of $G$ | harmonic | arithmetic |
| Who dominates | soft layers | stiff layers |
| Published method | Mayne & Poulos (1999) | Gao et al. (1992) |

**Eqs 4.25–4.26** [S18 Eqs 4.25–4.26] [G p. 75]: $G_\text{gao} = \int_0^\infty G\,w_\text{gao}\,d\tilde z$ with
$w_\text{gao} = dI_0/d\tilde z$, so **Gao et al. implicitly assume Propositions 2a and 2b**.
*Correction noted in the guide*: the thesis prints $dz$ in Eq. 4.26; it must be $d\tilde z$, since only then does
$w_\text{gao}$ add up to 1 [G p. 75].

**Background: why a first-order perturbation is strain-based and errs on the stiff side** [G p. 75]. A first-order
perturbation keeps the displacement field of the uniform reference body and only changes the moduli: a fixed
$w_\varepsilon$. By the theorem of minimum potential energy, for a prescribed displacement the true field stores the
least energy of all compatible fields, so any assumed displacement field overestimates the stiffness. The mirror
theorem (minimum complementary energy) makes an assumed equilibrium stress field err on the soft side. This fits
what 3DFE shows next.

**Summary of the framework** [G p. 75]: finding a work-equivalent homogeneous half-space means taking a weighted
average of $G$, with the planes in series if $w_\sigma$ invariance is assumed and in parallel if $w_\varepsilon$
invariance is assumed. Both published methods belong to one family of *weighted shear modulus methods* and differ
only in how the weights are applied.

---

## 10. The 3D finite element test bed (video scene 10)

**Eq. 4.27** [S18 Eq. 4.27] [G pp. 75–76], the profile of Doherty et al. (2005):

$$G = G_R\left(\frac{2z}{D}\right)^\alpha .$$

$G_R$ is the modulus at $z = D/2$; $\alpha = 0$ is homogeneous soil, $\alpha = 1$ a linear increase from zero, and
$0<\alpha<1$ a curve rising steeply near the surface and then flattening; $\alpha$ plays the role of $m$ in Eq. 4.1.

**Model** [S18 Figs 4.1–4.2] [G p. 76]: a rigid circular surface footing on this profile; the Chapter 3 mesh, but a
half model because of symmetry; weightless linear elastic soil with $\alpha = 0$, 0.2, 0.6, 1 and $\nu = 0.2$, 0.49;
the depth variation coded as an Abaqus user material (UMAT), so that the stiffness at each integration point depends
on its depth; bottom fixed in all directions, periphery fixed radially; a vertical displacement prescribed at the
reference point RP, whose reaction gives $K_V$.

**Table 4.1** [S18 Table 4.1] [G p. 76], $K_V/G_RD$:

| $\nu$ | $\alpha$ | Doherty et al. (2005) | 3DFE | Deviation (%) |
|---|---|---|---|---|
| 0.2 | 0 | 2.65 | 2.67 | 0.75 |
| 0.2 | 0.2 | 2.5 | 2.5 | 0 |
| 0.2 | 0.6 | 1.63 | 1.61 | 1.23 |
| 0.2 | 1 | 0 | 0.58 | – |
| 0.49 | 0 | 4.04 | 4.04 | 0 |
| 0.49 | 0.2 | 4.37 | 4.26 | 2.52 |
| 0.49 | 0.6 | 4.39 | 3.99 | 9.11 |
| 0.49 | 1 | 3.72 | 2.71 | 27.15 |
| 0.499 | 0 | 4.04 | 4.11 | 1.73 |
| 0.499 | 0.2 | 4.37 | 4.37 | 0 |
| 0.499 | 0.6 | 4.39 | 4.26 | 2.96 |
| 0.499 | 1 | 3.72 | 3.34 | 10.21 |

Agreement is fair except for $\nu = 0.49$, because Doherty et al. used $\nu = 0.499$; rerunning at 0.499 agrees
better. For $\nu = 0.2$ the stiffness falls as $\alpha$ grows, because with $G_R$ fixed at $D/2$ a larger $\alpha$
softens the highly stressed surface soil. Near $\nu = 0.5$ the results are very sensitive to $\nu$: at $\alpha = 1$
the stiffness goes from 2.71 to 3.34 between 0.49 and 0.499 [G p. 76].

**Why Doherty reports 0 for $\nu = 0.2$, $\alpha = 1$ (interpretation, worked in the guide)** [G p. 76]: with
$\alpha = 1$ the surface has zero stiffness. In Eq. 4.3 the integrand near the surface is $(1-\nu-2\nu^2)/G$, and
with $G\propto z$ this behaves like $1/z$, whose integral diverges: the stiffness is zero whenever $\nu<0.5$. Only at
$\nu = 0.5$ does $1-\nu-2\nu^2$ vanish (it is 0.72 at $\nu = 0.2$). A mesh cannot resolve an infinitely soft surface,
which is presumably why 3DFE returns 0.58.

---

## 11. An exact benchmark: Booker et al. (1985) (video scene 11)

**Eq. 4.28** [S18 Eq. 4.28] [G p. 77], incompressible soil with $G$ growing linearly from zero:
$S_z = 3q_z/\big(2\cdot2(1+\nu)m\big)$, where $m = 2G_R/D$ is the *gradient* of $G$ (not the exponent of Eq. 4.1)
and $2(1+\nu)m$ is the gradient of Young's modulus. *Derivation (worked in the guide)*: with $\nu = 0.5$,
$2(1+\nu) = 3$, so $S_z = q_z/(2m)$; then $V/S_z = (q_z\pi D^2/4)/(q_z/2m) = 2m\pi D^2/4 = \pi G_RD$, so
$K_V/G_RD = \pi$.

Compared with $\pi = 3.14$, the 3DFE value 3.34 is about 6% high and Doherty's 3.72 about 18% high (worked in the
guide) [G p. 77]. **Background**: this is Gibson's (1967) soil, reproduced in thesis Appendix A.1 as
$S_z = q_z/2kG$; it behaves like a bed of independent springs, so rigid and flexible footings settle alike [G p. 77].

---

## 12. The verdict, and how to test the assumptions (video scene 12)

**Verdict (thesis Fig. 4.3)** [S18 Fig. 4.3] [G p. 77]: Mayne & Poulos agree remarkably well with 3DFE; Gao et al.
agree only at low $\alpha$ and perform poorly at higher $\alpha$; worse, Gao et al. predict a stiffness that rises
with $\alpha$, while 3DFE shows it falling.

*Our calculation (illustration of the trend)*, $K_V/G_RD$ for $\nu = 0.2$ with the smooth-footing factor
$2/(1-\nu)$:

| $\alpha$ | 3DFE (Table 4.1) | Mayne & Poulos (Eq. 4.3) | Gao et al. (Eq. 4.4) |
|---|---|---|---|
| 0 | 2.67 | 2.50 | 2.50 |
| 0.2 | 2.50 | 2.55 | 2.61 |
| 0.6 | 1.61 | 1.88 | 4.05 |
| 1 | 0.58 | 0 (diverges) | 10.38 |

**Eqs 4.29–4.30** [S18 Eqs 4.29–4.30] [G p. 77]: Abaqus reports each element's strain energy, so the thesis uses
$\partial U/\partial z = u_\sigma/G$ (from Eq. 4.8) and $\partial U/\partial z = Gu_\varepsilon$ (from Eq. 4.18):
$u_\sigma = (\partial U/\partial z)\,G$ and $u_\varepsilon = (\partial U/\partial z)/G$. $\partial U/\partial z$ is the
sum of the element energies at one depth divided by the element height there, which works because the mesh is
structured.

**Eqs 4.31–4.32** [S18 Eqs 4.31–4.32] [G p. 78]: the 3DFE runs are not work-equivalent (their stiffnesses differ),
so each is rescaled to unit work. Under a prescribed displacement $U\propto G$, so scaling the whole profile by
$k = 1/U$ gives unit work, and $(u_\sigma)_\text{unit} = k^2(\partial U/\partial z)G$ while
$(u_\varepsilon)_\text{unit} = (\partial U/\partial z)/G$. Physically, scaling $G$ by $k$ under the same displacement
leaves the strains unchanged and multiplies the stresses by $k$; $u_\sigma$ is quadratic in stress.
*Correction noted in the guide*: the thesis prints the last factor of Eq. 4.32 as $G$; since the $k$'s cancel it is
$1/G$, matching Eq. 4.30.

---

## 13. What the energies show (video scene 13)

[S18 Figs 4.4–4.5, §4.1.5] [G p. 78]

- **Props 1a vs 2a (Fig. 4.4)**: $\int u_\sigma\,dz$ per unit work barely changes between profiles, while
  $\int u_\varepsilon\,dz$ changes hugely, to about 30 times the homogeneous value at $\alpha = 1$. So 1a is
  approximately true and 2a is not.
- **Props 1b vs 2b (Fig. 4.5)**: $w_\sigma$ keeps nearly the same shape for all profiles, while $w_\varepsilon$
  changes significantly, bunching near the surface as $\alpha$ grows (deformation concentrates there). So 1b is
  approximately true and 2b is not.
- **Published weights**: $w_\text{mayne}$ matches $w_\sigma$ and $w_\text{gao}$ matches $w_\varepsilon$ at
  $\alpha = 0$. As $\alpha$ grows the true strain weight moves up to the soft surface but Gao's fixed weight does
  not, so it over-counts the stiffer deep soil and gives a modulus that is too high and rises with $\alpha$.

(The curves drawn in the video for Figs 4.4 and 4.5 are sketches of these trends, not thesis data.)

**Background: why the stresses stay put but the strains move** (worked in the guide) [G p. 78]. Cut the weightless
soil along any horizontal plane: the vertical stresses on it must add up to the footing load $V$, whatever $G$ is.
Equilibrium alone pins down much of the stress field. Strains are stress divided by stiffness, so they crowd into the
soft layers. Freezing the stress pattern is therefore far more robust than freezing the strain pattern.

**Conclusion (thesis §4.1.5)** [G p. 78]: Mayne & Poulos (1999) is more accurate than Gao et al. (1992) because its
assumptions (Props 1a and 1b) are more valid; it is theoretically more realistic, and the result shows how strongly
model accuracy depends on model assumptions.

---

## 14. Caissons in non-uniform soil: what was known (video scene 14)

[S18 §4.2] [G p. 79]. Seen through the framework, Mayne & Poulos find an equivalent, weighted-average,
homogeneous modulus; the thesis extends this to caissons. Winkler models for caissons are new (Gerolymos &
Gazetas 2006c; Varun et al. 2009). Related work is mostly on piles:

- Guo & Randolph (1996, 1997): closed-form reactions for axially and torsionally loaded piles in a profile like
  Eq. 4.27; explicit in $\alpha$, so they cannot handle arbitrary layered soil.
- Karatzia & Mylonakis (2017): dynamic stiffness and damping of laterally loaded piles for various depth variations.
- Poulos (1979), axial piles: either feed the average $G$ of the influenced and influencing layers into Mindlin's
  (1936) equations, or convert the soil into two layers, one along the shaft with the average shaft $G$ and one
  below the base with the average $G$ from the base to $5D$ below it.

Gaps [G p. 79]: effects shown for axial and torsional loading had never been shown for lateral and moment loading;
nobody had studied the base reactions; and codes (API 2002; DNV 2013) say little. Their p-y (lateral reaction $p$
against displacement $y$) and t-z (shaft friction $t$ against axial displacement $z$) methods implicitly assume each
spring depends only on the soil at its own depth: the **naive assumption**, never robustly checked.

The caisson 3DFE model is that of Chapter 3 with $G$ from Eq. 4.27, for $L/D = 0$, 0.25, 0.5, 1, 2;
$\nu = 0$, 0.1, 0.2, 0.3, 0.4, 0.49; $\alpha = 0$, 0.2, 0.4, 0.6, 0.8, 1; displacements of Table 3.1 at RP. Its
global stiffnesses agree very well with Doherty et al. (2005) (thesis Fig. 4.6) [G p. 79].

---

## 15. Does the naive assumption hold? (video scene 15)

**Test (thesis Fig. 4.7, $L/D = 1$, $\nu = 0.2$)** [S18 Fig. 4.7] [G p. 79]: divide each local stiffness by the local
modulus $G_z = G_R(2z/D)^\alpha$. If springs were local, the normalised profiles for different $\alpha$ would
coincide. They coincide only for the torsional springs; from $\alpha = 0$ to 1 the naive assumption under-predicts
$k_v^\text{skirt}$ by two-thirds; the other springs, especially the coupling springs, are less affected. The biggest
error is in the vertical stiffness.

**Naive predictions (thesis Fig. 4.8)** [S18 Fig. 4.8] [G pp. 79–80], with oxCaisson-LE, Gerolymos & Gazetas (2006c)
and Varun et al. (2009) all fed the local $G$ ($L/D = 0$ to 2, $\nu = 0.2$, $\alpha = 0$ to 1): $K_Q$ from
oxCaisson-LE is fairly good, $K_V$ is the most wrong, and $K_H$, $K_M$, $K_C$ are under-predicted by all three,
especially at $\alpha = 1$. The naive assumption is acceptable only for $K_Q$.

**Why torsion is local but vertical loading is not** (interpretation, worked in the guide) [G p. 80]: twisting
shears the soil around the circumference and the shear dies away quickly, level with each slice; pushing down drags
a wide zone and sends load past the skirt tip into deeper, stiffer soil, which the local $G$ misses.

---

## 16. Base or skirt: which propositions hold? (video scene 16)

[S18 Figs 4.9–4.16] [G p. 80]. The propositions were tested separately for the two kinds of reaction by removing tie
constraints in turn: between the outer skirt and the soil touching it (base reactions only), or between the base
(with the soil plug) and the soil beneath it (skirt reactions only). Untied soil gives no direct resistance.
Vertical, lateral, rotational and torsional displacements were applied one at a time.

| Test | Integrated energy | Weight function | Winner |
|---|---|---|---|
| Base only (Figs 4.9, 4.10, 4.13) | $\int u_\sigma dz$ largely constant across $L/D$, $\nu$, $\alpha$; $\int u_\varepsilon dz$ varies widely (less at higher $L/D$) | $w_\sigma$ more invariant | 1a, 1b (series) |
| Skirt only (Figs 4.11, 4.12, 4.14) | $\int u_\sigma dz$ generally varies more than $\int u_\varepsilon dz$ (both minor) | $w_\varepsilon$ more invariant | 2a, 2b (parallel) |
| Both together (Fig. 4.15, $L/D = 1$) | superposition approximately applies | — | findings still hold |

To compare $w_\sigma$ below the base for different $L/D$, the $L/D = 0$ curves are shifted down to start at depth
$L/D = 1$. **Conclusion**: the stress-based propositions (series) govern the base reactions; the strain-based
propositions (parallel) govern the skirt reactions [G p. 80].

**Why** (interpretation, worked in the guide) [G p. 80]: the base presses on the soil below like a footing; its load
passes through every horizontal plane in turn (series), and the stresses are pinned by equilibrium. The rigid skirt
moves every slice along its length by the same amount at the same time; the slices share one displacement and their
resistances add, which is the definition of springs in parallel.

Poulos's two-layer method implicitly says $w_\varepsilon$ matters down to $5D$ below the base, and thesis Fig. 4.16
agrees; but giving every layer in that zone the same weight over-counts the deeper layers and overestimates
$G_{eq}$. Better weights are needed [G p. 80].

---

## 17. The modulus weighting method (video scene 17)

**Eqs 4.33–4.34** [S18 Eqs 4.33–4.34] [G pp. 80–81]:

$$G^\text{base}_{eq} = 1\Big/\Big(\int_{L/D}^\infty\frac1G\,w_\sigma\,d\tilde z\Big),\qquad
G^\text{skirt}_{eq} = \int_0^\infty G\,w_\varepsilon\,d\tilde z .$$

$G^\text{base}_{eq}$ is a series (harmonic) average of the soil below base level; $G^\text{skirt}_{eq}$ a parallel
(arithmetic) average from the ground surface. Because the weights shrink rapidly away from the base, integrating
numerically to $30D$ below the base is enough.

The 3DFE weights look exponential below the base and roughly uniform along the skirt (thesis Figs 4.13–4.14); both
add up to 1 like probability densities, so they are approximated by a Weibull and a uniform density
[G p. 81]:

$$\hat w_\sigma = \frac\kappa\lambda\Big(\frac{\tilde z - L/D}{\lambda}\Big)^{\kappa-1}\exp\!\Big(-\Big(\frac{\tilde z-L/D}{\lambda}\Big)^\kappa\Big)\ (\tilde z\ge L/D),\ 0\ \text{above}\quad\text{(Eq. 4.35)};\qquad
\hat w_\varepsilon = \frac1b\ (0\le\tilde z\le b),\ 0\ \text{otherwise}\quad\text{(Eq. 4.36)} .$$

$\kappa>0$ is the Weibull shape parameter (not the Timoshenko shear coefficient of Chapter 2), $\lambda>0$ the scale
in diameters, $b>0$ the end of the uniform weight in diameters. With $\kappa = 1$ the Weibull is a plain exponential
decay $(1/\lambda)\exp(-(\tilde z-L/D)/\lambda)$ whose average depth below the base is $\lambda$; with $\kappa>1$ it
starts at zero, rises to a hump and decays. The uniform weight treats every depth from the surface to $b$ alike, and
$b$ may extend past the tip because the soil below the tip also affects the skirt springs [G p. 81].

---

## 18. Calibrating the weights (video scene 18)

Data: 3DFE local stiffness coefficients for $L/D = 0$, 0.125, 0.25, 0.5, 1, 2; $\nu = 0.2$, 0.49; $\alpha = 0$, 0.2,
0.6, 1; least squares on each base coefficient divided by its homogeneous value [G p. 81].

**Eq. 4.37** [S18 Eq. 4.37] [G p. 82]: each spring is a modulus times a normalised stiffness function
$f_k^\text{base}(L,D,\nu)$ (e.g. Eq. 3.20), so

$$\frac{\chi^\text{base}}{\chi^\text{base}_\text{homo}} = \frac{G^\text{base}_{eq}f_k^\text{base}}{G_Rf_k^\text{base}}
= 1\Big/\Big(\int_0^\infty\frac{1}{(2\tilde z)^\alpha}\,\hat w_\sigma\,d\tilde z\Big).$$

The left side is measured by 3DFE; best-fit $\kappa$ and $\lambda$ make the right side agree (the integral may start
at 0 because $\hat w_\sigma = 0$ above the base). **The key trick is that $f_k^\text{base}$ cancels**: the calibrated
weights are independent of the spring formulas and can be reused with other Winkler models [G p. 82].

**Eqs 4.38–4.39** [S18 Eqs 4.38–4.39] [G p. 82]: $\hat\kappa = 1 + a_1\exp(-1000L/D)$,
$\hat\lambda = a_2 + a_3\nu^{a_4} + a_5(L/D)^{a_6}$, with **Table 4.2** [S18 Table 4.2]:

| Base spring | $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_6$ |
|---|---|---|---|---|---|---|
| $k_v^\text{base}$ | 0.265 | 0.489 | 27.3 | 5 | 0.711 | 0.914 |
| $k_q^\text{base}$ | 0.459 | 0.076 | 0 | 0 | 0.069 | 0.346 |
| $k_h^\text{base}$ | 0.269 | 0.237 | −0.049 | 0.988 | 0.558 | 0.68 |
| $k_m^\text{base}$ | 0.388 | 0.144 | 5.10 | 4.34 | 0.122 | 0.549 |
| $k_c^\text{base}$ | 0.197 | 0.19 | −0.37 | 1 | 0 | 0 |

$\exp(-1000L/D)$ matters only when $L/D$ is practically zero (at $L/D = 0.005$ it is 0.0067), so
$\kappa = 1 + a_1$ for a surface footing (a humped weight) and $\kappa\approx1$ for any real skirt (an exponential).
$\lambda$ grows with $L/D$: the deeper the base, the deeper the zone it "feels" [G p. 82].

*Worked example (worked in the guide from Table 4.2)* [G p. 82]: for $L/D = 1$, $\nu = 0.2$,
$\hat\lambda_v = 0.489 + 27.3\times0.2^5 + 0.711 \approx 1.21$, but $\hat\lambda_q = 0.076 + 0.069 = 0.145$.
**Note**: the guide prints "27.3 × 0.25"; it means $27.3\times0.2^5\approx0.009$, and its total of 1.21 is right
(re-computed 1.209). An exponential holds 95% of its weight within $3\lambda$ ($1-e^{-3} = 0.95$), so the vertical
base spring averages the soil over about $3.6D$ below the base, the torsional one only about $0.4D$.

**Eqs 4.40–4.41** [S18 Eqs 4.40–4.41] [G pp. 82–83]: the same for every skirt coefficient except $k_c^\text{skirt}$,
with $f_k^\text{skirt}$ (e.g. Eq. 3.12) cancelling:
$\chi^\text{skirt}/\chi^\text{skirt}_\text{homo} = \int_0^\infty(2\tilde z)^\alpha\hat w_\varepsilon\,d\tilde z$, and
$\hat b = (a_1 + a_2\nu)(L/D)^{a_3}$, with **Table 4.3** [S18 Table 4.3] (the last column is our calculation):

| Skirt spring | $a_1$ | $a_2$ | $a_3$ | $b$ at $L/D = 1$, $\nu = 0.2$ |
|---|---|---|---|---|
| $k_v^\text{skirt}$ | 2.28 | 0.272 | 0.720 | 2.33 |
| $k_q^\text{skirt}$ | 1.18 | 0 | 0.877 | 1.18 |
| $k_h^\text{skirt}$ | 1.77 | 0 | 0.791 | 1.77 |
| $k_m^\text{skirt}$ | 1.44 | 0.23 | 0.8 | 1.49 |

For $L/D = 1$, $b$ runs from 1.18 to 2.33, always greater than $L/D$: every skirt spring averages some soil below the
tip, the vertical one the most, matching the large naive error for $k_v^\text{skirt}$. The fitted weights are crude
(e.g. the uniform weight under-counts the soil right at the tip and over-counts the soil below it) but capture the
main features (thesis Figs 4.13–4.14) [G p. 83].

---

## 19. The skirt non-homogeneity factor, and the recipe (video scene 19)

One constant $G^\text{skirt}_{eq}$ along the skirt would make the skirt springs constant with depth, which is wrong.
So the method keeps the local profile and scales it by a constant $\eta^\text{skirt}$ chosen so that the factored
springs do the same work as springs using $G^\text{skirt}_{eq}$ [G p. 83]. A spring moved by $\Delta s$ stores
$\frac12k(\Delta s)^2$; adding up along the skirt [S18 Eq. 4.42] [G p. 83]:

$$\eta^\text{skirt} = G^\text{skirt}_{eq}\,\frac{\int_0^{L/D}f_k^\text{skirt}\,d\tilde z}{\int_0^{L/D}G\,f_k^\text{skirt}\,d\tilde z}.$$

For a rigid caisson moving in the matching mode, $\Delta s$ is the same at every depth and cancels (worked in the
guide), and $f_k^\text{skirt}$ does not vary with depth (except for $k_c^\text{skirt}$), so [S18 Eq. 4.43]
[G p. 83]: $\eta^\text{skirt} = G^\text{skirt}_{eq}/G_{sk}$, with $G_{sk}$ the average $G$ along the skirt. The skirt
springs use $G_\text{fac}(z) = \eta^\text{skirt}G(z)$: the real profile's shape with the equivalent soil's total
work. With this factor the normalised vertical and lateral skirt profiles for all $\alpha$ collapse onto the
homogeneous one (thesis Fig. 4.17, $L/D = 1$, $\nu = 0.2$). For $k_c^\text{skirt}$, $\eta^\text{skirt} = 1$, because
no sensible $w_\varepsilon$ could be fitted [G p. 84].

*Worked example (worked in the guide from Tables 4.2–4.3; the soil is an illustration)* [G p. 84]: $L/D = 1$,
$\nu = 0.2$, $\alpha = 1$. For Eq. 4.27 and the uniform weight,
$G^\text{skirt}_{eq} = G_R(2b)^\alpha/(1+\alpha)$ and $G_{sk} = G_R(2L/D)^\alpha/(1+\alpha)$, so
$\eta^\text{skirt} = (bD/L)^\alpha$. With $b = 2.33$ for $k_v^\text{skirt}$, $\eta^\text{skirt} = 2.33$: naive
springs would be 57% too soft, close to the two-thirds error of Fig. 4.7. For $k_v^\text{base}$ ($\kappa = 1$,
$\lambda = 1.21$) numerical integration of Eq. 4.33 gives $G^\text{base}_{eq}\approx3.57G_R$ (re-computed 3.574),
well above the local value $2G_R$ at base level.

**The recipe** [G p. 84]:

1. Compute $\eta^\text{skirt} = G^\text{skirt}_{eq}/G_{sk}$ for each skirt spring (Eqs 4.34, 4.36, 4.41, Table 4.3);
   use $\eta^\text{skirt} = 1$ for $k_c^\text{skirt}$.
2. Compute $G^\text{base}_{eq}$ for each base spring (Eqs 4.33, 4.35, 4.38, 4.39, Table 4.2).
3. Skirt springs from Eqs 3.12–3.17 with $G_\text{fac}(z) = \eta^\text{skirt}G(z)$.
4. Base springs from Eqs 3.20–3.25 with $G^\text{base}_{eq}$.

Nothing else in oxCaisson-LE changes: same spring formulas, same assembly into global stiffnesses (Chapter 3).

---

## 20. Validation (video scene 20)

**Continuous profiles (thesis Fig. 4.18)** [G p. 84]: Fig. 4.8 repeated with weighted predictions; a huge
improvement, with some overestimation of $K_M$ and $K_C$ at high $\alpha$. The method also improves Gerolymos &
Gazetas (2006c) and Varun et al. (2009).

**Layered soil, Table 4.4** [S18 Table 4.4] [G p. 84], reference Young's modulus $E_R = 100$ MPa, three-layer
systems like that of Poulos (1979); the method had already worked for a surface footing on layered soil
(Suryasentana et al. 2017):

| Depth | Case 1 (stiffening) | Case 2 (softening) | Case 3 (soft middle) |
|---|---|---|---|
| $0\le z/L\le0.3$ | $1E_R$ | $4E_R$ | $2E_R$ |
| $0.3<z/L\le0.7$ | $2E_R$ | $2E_R$ | $1E_R$ |
| $z/L>0.7$ | $4E_R$ | $1E_R$ | $4E_R$ |

**Table 4.5** [S18 Table 4.5, Fig. 4.19] [G p. 85], $L/D = 1$ (average difference shows bias; RMSPE, defined in
Chapter 3, the typical size of the error):

| Stiffness | Naive avg. diff (%) | Naive RMSPE (%) | Weighted avg. diff (%) | Weighted RMSPE (%) |
|---|---|---|---|---|
| $K_V$ | 5.59 | 38.42 | 4.87 | 8.67 |
| $K_Q$ | −4.88 | 13.37 | −2.28 | 4.84 |
| $K_H$ | −3.10 | 26.18 | −0.01 | 2.45 |
| $K_M$ | −2.50 | 2.72 | 0.77 | 12.25 |
| $K_C$ | −13.98 | 16.93 | −11.27 | 30.09 |

Weighting improves $K_V$, $K_Q$ and $K_H$ but not $K_M$ and $K_C$. Overall, oxCaisson-LE with modulus weighting
agrees well with 3DFE for continuous and layered profiles. Its key advantage is transferability: unlike closed-form
solutions such as Guo & Randolph (1996, 1997), it is not tied to oxCaisson-LE and improves other Winkler models too
[G p. 85].

---

## 21. Chapter summary (video scene 21)

[G p. 85]

1. Real soil stiffens with depth: $G_0\propto(p')^m$ with $m\approx0.5$ (Eq. 4.1), so oxCaisson-LE's homogeneous
   springs need a rule for non-homogeneous soil.
2. Mayne & Poulos (1999) and Gao et al. (1992) both put an average modulus into $K_V = 2DG/(1-\nu)$; the first
   averages $1/G$ (series), the second $G$ (parallel).
3. Work-equivalence: equal work for equal displacement means equal stiffness; $U_1 = U_2$ defines $G_{eq}$
   (Eqs 4.5–4.24).
4. Propositions 1a/1b (stress-based) give a weighted harmonic mean; 2a/2b (strain-based) a weighted arithmetic mean.
5. For surface footings 3DFE confirms the stress-based propositions ($\int u_\varepsilon dz$ grows about 30 times at
   $\alpha = 1$, $\int u_\sigma dz$ barely changes): Mayne & Poulos are accurate; Gao et al. overestimate, with the
   wrong trend.
6. The naive assumption holds only for torsion; it under-predicts $k_v^\text{skirt}$ by two-thirds and $K_H$, $K_M$,
   $K_C$ at high $\alpha$.
7. Base springs follow the stress-based (series) average, skirt springs the strain-based (parallel) average.
8. Modulus weighting: Weibull weight below the base (Table 4.2; $\kappa\approx1$ for real skirts), uniform weight from
   the surface to $b>L/D$ (Table 4.3), integrated to $30D$ below the base.
9. Skirt springs use $G_\text{fac} = \eta^\text{skirt}G$ with $\eta^\text{skirt} = G^\text{skirt}_{eq}/G_{sk}$;
   $\eta^\text{skirt} = 1$ for $k_c^\text{skirt}$.
10. Validation: big gains for continuous profiles; in three-layer soil the RMSPE of $K_V$ falls from 38% to 9%, but
    $K_M$ and $K_C$ worsen. The method transfers to other Winkler models.

### Check your understanding (answers from the guide, pp. 85–86)

1. *Why does "same work for the same displacement" pin down a single $G_{eq}$?* Work equals strain energy
   $\frac12K\Delta^2$, so equal work at equal displacement means equal stiffness; a homogeneous half-space's stiffness
   is proportional to its modulus, so only one $G_{eq}$ matches.
2. *In the stress-based form, why are soft layers dominant?* For fixed stresses each plane stores energy in proportion
   to $1/G$, so flexibilities add like springs in series and $G_{eq}$ is a weighted harmonic mean, pulled towards the
   softest layers.
3. *Why does Gao et al.'s method predict a stiffness that rises with $\alpha$?* It uses fixed strain weights from
   homogeneous soil, but the strains move up into the soft surface soil as $\alpha$ grows; the fixed weights
   over-count the stiff deep soil and overestimate $G_{eq}$.
4. *Why do base springs use $w_\sigma$ and skirt springs $w_\varepsilon$?* 3DFE with skirt or base contact removed
   showed $\int u_\sigma dz$ and $w_\sigma$ nearly invariant for the base and $\int u_\varepsilon dz$ and $w_\varepsilon$
   more invariant for the skirt; physically the base loads planes in series and the rigid skirt moves all its slices
   together, in parallel.
5. *For $L/D = 1$, $\nu = 0.2$, what is $\hat b$ for $k_v^\text{skirt}$?* $\hat b = (2.28 + 0.272\times0.2)\times1 = 2.33$:
   the vertical skirt springs average $G$ uniformly from the surface to $2.33D$, well below the tip at $1D$.

Extra check questions asked in the video (answers in the sections above): the factor $\sqrt2\approx1.41$ when $p'$
doubles (Section 1); doubling $D$ doubles $K_V$ (Section 2); $G_\text{mayne} = G$ in uniform soil (Section 3); the
harmonic mean is pulled towards the soft layer (Section 4); work-equivalent half-spaces share $K_V$ (Section 5); the
soft layer stores more energy under the same stresses (Section 6); the harmonic mean of 20 and 80 MPa is 32 MPa
(Section 7); stress invariance guarantees Proposition 1a (Section 8); the stiffest layer dominates the parallel
average (Section 9); why stiffness falls as $\alpha$ rises (Section 10); the meaning of $m$ in Eq. 4.28 (Section 11);
$u_\sigma$ quadruples when $G$ doubles (Section 12); the stress pattern stays nearly fixed (Section 13); the naive
assumption (Section 14); torsion is the local spring (Section 15); skirts use the parallel average (Section 16); the
mean depth of an exponential weight is $\lambda$ (Section 17); $\hat b = 2.33$ (Section 18); why $\eta$ scales the
profile (Section 19); $K_V$ improves the most (Section 20).

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. PDF page = printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018).
  (Cited as G with its printed page numbers; Chapter 4 is on pp. 66–86.)

**Works cited by the thesis and mentioned in these notes** (author–year as the guide gives them; full details are
in the thesis's own reference list): Hardin & Black 1966, 1968; Shibuya et al. 1997; Wroth et al. 1979; Gourvenec
2007; Boussinesq 1885; Poulos & Davis 1974; Spence 1968; Gibson 1967; Carrier & Christian 1973; Kassir &
Chuaprasert 1974; Boswell & Scott 1975; Vrettos 1991; Selvadurai 1996; Mayne & Poulos 1999; Gao et al. 1992;
API 2002; DNV 2013; Doherty et al. 2005; Booker et al. 1985; Gerolymos & Gazetas 2006c; Varun et al. 2009; Guo &
Randolph 1996, 1997; Karatzia & Mylonakis 2017; Poulos 1979; Mindlin 1936; Suryasentana et al. 2017.

**Background material** (Clapeyron's theorem, Hooke's law in both forms, Lamé's constant, series and parallel
springs, the AM–HM inequality, the theorems of minimum potential and complementary energy, the Weibull and uniform
probability densities) is standard textbook content explained in the guide and written out in this course; no
textbook page numbers are given, because they could not be checked here.
