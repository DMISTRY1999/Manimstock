# Part I, Chapter 9 — Clay: yield surfaces and oxCaisson-LEPP

*Lecture notes to read alongside the video "Part I, Chapter 9: Clay, yield surfaces and oxCaisson-LEPP"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 9.27]**, **[S18 Table 9.4]**, **[S18 Fig. 9.16]**, **[S18 Def. 9.3]**, **[S18 Thm 9.6]**, **[S18 §9.2.5]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, table, figure, definition, theorem or section *as numbered in the thesis*. |
| **[S18 App. A.3]** | An appendix of the thesis. |
| **[G p. 169]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 169, where the item is explained. Chapter 9 is on guide pp. 143–179. |
| **[cited in S18, via G p. 160]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in the guide or in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation, check or number written out in the guide or in this course that the thesis does not print. |
| **Illustration** | An example with assumed numbers that only shows how an idea behaves. |
| **Our calculation** | A number or drawing computed for this course in `part1/ch09/ch09_common.py` from the thesis's own formulas and tables (for example an hm section of Eq. 9.27 with the Table 9.4 coefficients). The thesis prints the formulas and tables, not these particular pictures. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure, definition and section numbers,
but not the printed thesis page of each item (with one exception: the guide notes a typo on thesis p. 207). So every
item below is cited by its thesis number together with the **guide page** that explains it. If you have the thesis
PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** Capital letters are global loads on the whole foundation: $V$ vertical, $H$ horizontal (lateral), $M$
moment, $Q$ torque, with components $H_x, H_y, M_x, M_y$. $V_0, H_0, M_0, Q_0$ are the uniaxial capacities and a tilde
means "divided by its capacity": $\tilde V = V/V_0$ and so on. Lower-case letters are the **soil reactions** of one
spring (a skirt slice, per metre, or the base): $q, v, h, m$ with capacities $q_0, v_0, h_0, m_0$ and normalised
values $\tilde q, \tilde v, \tilde h, \tilde m$. $\alpha_{HM'}$ and $\alpha_{hm'}$ are the direction angles of
Definitions 9.2 and 9.5. $A = \pi D^2/4$ is the base area (also written $A_{\rm base}$) and $A_{\rm skirt} = \pi D$ the
outer skirt area per metre. $s_u$ is the undrained shear strength, $L$ the skirt length, $D$ the diameter. $f$ is a
yield function (yield surface $f = 0$), $g$ a plastic potential, $a_1,\dots,a_{10}$ the coefficients of Eq. 9.27.
3DFE = three-dimensional finite elements; FELA = finite element limit analysis; LEPP = linear elastic–perfectly
plastic; SOS = sum of squares; RP = the reference point at the centre of the underside of the lid.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Explain what "Tresca soil" and "von Mises soil" are and why von Mises soil, matched in pure shear, is never stronger.
2. Read the four published footing formulas (Eqs 9.1–9.4) and say where each one breaks down.
3. Describe the footing 3DFE study, the swipe-test programme (Definition 9.1) and the direction angle
   $\alpha_{HM'}$ (Definition 9.2), and check Table 9.1 against exact solutions.
4. Read the fitted envelopes $f_4$ and $f_6$ (Eqs 9.5–9.6) and rewrite them in x–y components (Eqs 9.7–9.13).
5. Read the published skirted-foundation formulas (Eqs 9.14–9.18) and name the two gaps they leave.
6. Define the spring capacities (Definitions 9.3–9.5), evaluate Eqs 9.19–9.26 and check them against physics.
7. Explain the evidence for associated flow at the spring level and why the base yields first under storm loading.
8. Use Eq. 9.27, the blends of Eqs 9.28–9.29 and the component form Eq. 9.30, and prove Theorem 9.6.
9. List the four ingredients of oxCaisson-LEPP and judge its check against 3DFE (Figs 9.24–9.25).

---

## Scene 0 — Where we are (`S00_Intro`)

Chapter 2 built an elasto-plastic Winkler model: every skirt slice, and the base, is a spring that stays elastic
until its soil reaction reaches a yield surface, and then slides along that surface while plastic displacement builds
up. Chapter 7 chose the sequential swipe test as the best way to trace failure envelopes with 3DFE, and Chapter 8
gave a recipe that fits envelope formulas guaranteed to be convex and thermodynamically consistent. Chapter 9 puts
the three together for **uniform undrained clay with no separation** at the soil–foundation interface. Its question:
what are the yield surfaces $f^{\rm skirt}$ and $f^{\rm base}$, and does the resulting model, **oxCaisson-LEPP**,
reproduce 3DFE failure under full six-degree-of-freedom (6DoF) loading? [G p. 143]

The chapter has two halves. The first studies a rigid circular **surface footing**: a gentler problem that trains the
method, and whose envelope is also the base-spring yield surface of a caisson with $L/D = 0$. The second studies
**caissons** with $L/D = 0.25$ to 2, finds the local yield surfaces of the skirt and base reactions, and completes
oxCaisson-LEPP, the only member of the oxCaisson family that can check all three limit states (FLS, SLS and ULS)
[G p. 143]. Chapter 10 then puts the model inside an optimiser.

---

## Scene 1 — Undrained clay: Tresca soil and von Mises soil (`S01_TrescaVonMises`)

Earlier studies modelled undrained clay as an incompressible, elasto-plastic, cohesive material with either the
Tresca or the von Mises yield criterion; the thesis calls these **"Tresca soil"** and **"von Mises soil"**
[S18 §9.1; G p. 144].

**Background (added): undrained and cohesive.** Clay has a very low permeability. Loaded quickly, as in a storm, its
pore water cannot flow out, so it cannot change volume and behaves as incompressible. In a total stress analysis its
shear strength is then a single number, $s_u$, independent of the mean stress. A material whose strength does not
depend on confinement is called cohesive, unlike sand [G p. 144].

**Background (added): the two criteria.** Tresca yields when the largest shear stress reaches $s_u$,
$(\sigma_1-\sigma_3)/2 = s_u$. Von Mises yields when $\sqrt{J_2} = k$, with $J_2$ the second invariant of the
deviatoric stress (a root-mean-square measure of all the shear) and $k$ the strength in pure shear, set equal to $s_u$
as in Chapter 7 [G p. 144]. In pure shear the two agree. In the plane perpendicular to the hydrostatic axis Tresca is a
hexagon and von Mises, matched in pure shear, the **inscribed circle**, so von Mises soil is never stronger, and in
triaxial compression it is weaker by $2/\sqrt3 \approx 1.15$ (yield at $\sigma_1-\sigma_3 = \sqrt3\,s_u$ rather than
$2s_u$). This is why the thesis's capacities differ slightly from published Tresca values [G p. 144].

Two more idealisations run through the chapter: the soil is **elastic–perfectly plastic** (no hardening), so the
failure envelope is simply the yield surface in global load space (Definition 7.3); and soil and foundation are
**tied**, so the interface carries tension [G p. 144].

**Worked here [G p. 144]: why capacities are the same in both directions.** The soil is weightless and starts
stress-free, the interface is tied, and both criteria give the same strength for a stress state and its negative. In
small strain, negating a solution gives the solution for the negated loads. So every load can be normalised by one
uniaxial capacity, every envelope crosses each axis at ±1, and the new formulas contain only even powers of
$\tilde V$ and $\tilde Q$.

---

## Scenes 2–5 — Published footing formulas, Eqs 9.1–9.4

The footing envelope on undrained clay is well researched (Taiebat & Carter 2000; Gourvenec & Randolph 2003;
Randolph & Puzrin 2003; Vulpe et al. 2014; Shen et al. 2017), but mostly for **planar VHM** loading
[cited in S18, via G p. 145]. An envelope formula is a function $f$ of the normalised loads: $f = 0$ on the envelope,
$f < 0$ safe, $f > 0$ impossible.

### Scene 2 — Eq. 9.1, Taiebat & Carter (2000) (`S02_TaiebatCarter`)

$$f(\tilde V,\tilde H,\tilde M)=\tilde V^2+\big(\tilde M(1-0.3\tilde H\,{\rm sgn}(\tilde M))\big)^2+|\tilde H^3|-1
\qquad [\text{S18 Eq. 9.1; G p. 145}]$$

Each load uses up part of the capacity; the factor $1-0.3\tilde H\,{\rm sgn}(\tilde M)$ makes the moment cheaper when
$\tilde H$ and $\tilde M$ share a sign and dearer when they don't, which gives the lopsided HM shape. It passes
through ±1 on every axis and is unchanged when both $\tilde H$ and $\tilde M$ flip (worked here). It has **no torque
term**, so it cannot serve 6DoF loading [G p. 145]. *Illustration [G p. 145]:* at $\tilde V = 0$, $\tilde H = 0.5$,
failure needs $\tilde M = 0.935/0.85 = 1.10$ with matching signs but $0.935/1.15 = 0.81$ with opposite signs.

### Scene 3 — Eq. 9.2, Vulpe et al. (2014) (`S03_Vulpe`)

$$f=\Big|\frac{\tilde H}{\xi_H}\Big|^a+\Big(\frac{\tilde M}{\xi_M}\Big)^a+2b\frac{\tilde H\tilde M}{\xi_H\xi_M}-1,\quad
\xi_H=1-\tilde V^{4.69},\ \xi_M=1-\tilde V^{2.12}\qquad[\text{S18 Eq. 9.2; G p. 146}]$$

with $a = 2.13$, $b = -0.26$ for $\tilde V \le 0.5$ and $a = 1.63$, $b = -0.05$ otherwise. It is an "HM-based" formula
(the same as Eq. 8.6): fit the HM envelope at $\tilde V = 0$, then shrink it by $\xi_H$, $\xi_M$. *Illustration
[G p. 146]:* $\xi_H = 0.998$, $\xi_M = 0.947$ at $\tilde V = 0.25$ but 0.741 and 0.457 at 0.75: slow shrinkage, then
fast. **Watch out [G p. 146]:** $(\tilde M/\xi_M)^a$ is not real for $\tilde M < 0$; at $\tilde V = 1$ it divides by
zero; and $a$, $b$ jump at $\tilde V = 0.5$, so the surface jumps (observation worked in the guide).

### Scene 4 — Eq. 9.3, Martin (1994), Model B in 6DoF (`S04_Martin`)

$$f=(\tilde H_x^2+\tilde H_y^2)+(\tilde M_x^2+\tilde M_y^2)-b\tilde V^{2\beta_1}(1-\tilde V^{2\beta_2})+\tilde Q^2
-2a(\tilde H_y\tilde M_x-\tilde H_x\tilde M_y)\qquad[\text{S18 Eq. 9.3; G pp. 146–147}]$$

The squared horizontal load, squared moment and squared torque, minus an HM cross term, must not exceed an allowance
set by $V$. That allowance is zero at $\tilde V = 0$ and 1, giving the "cigar" of footings on sand; it was later used in
macro-element models by Bienen et al. (2006) and Salciarini & Tamagnini (2009) [cited in S18, via G p. 147]. The
cross term $\tilde H_y\tilde M_x-\tilde H_x\tilde M_y$ is the 6DoF version of $\tilde H\tilde M$. **Watch out
[G p. 147]:** the thesis prints $(1-\tilde V^{2\beta_2})$ where Model B (Eq. 8.3) has $(1-\tilde V)^{2\beta_2}$; more
importantly, at $\tilde V = 0$ the allowance is zero, so the formula gives **no H, M or Q capacity** at zero vertical
load. That suits sand, not tied clay, so Eq. 9.3 cannot fit the data here. (The video's sand "cigar" drawing is an
illustration with made-up parameters.)

### Scene 5 — Eq. 9.4, Shen et al. (2017), and what was missing (`S05_Shen`)

Shen et al. (2017) found that the HM envelope changes when $H$ and $M$ act in different directions but could not
capture it, so they proposed a **conservative lower bound** meant to hold for every direction [S18 Eq. 9.4;
G p. 147]:

$$\Big(\frac{\tilde H}{\xi_H}\Big)^2+\Big(\frac{\tilde M}{\xi_M}\Big)^a\Big(1-b\frac{\tilde H}{\xi_H}\Big)-1=0,$$

with $a$, $b$ quadratic in $\tilde V$ and switched by $1+{\rm sgn}(\tilde H)$, and $\xi_H$, $\xi_M$, $\xi_Q$,
$\xi_{H0}$ shrinking with $\tilde V$ and $\tilde Q$. Worked in the guide [G p. 148]: for $\tilde H > 0$,
$a = 2.5-0.9\tilde V-1.2\tilde V^2$, $b = 0.7-0.1\tilde V-0.6\tilde V^2$; for $\tilde H<0$, $a = 2.1-1.1\tilde V+
2.4\tilde V^2$, $b = 0.5-0.1\tilde V-0.6\tilde V^2$. *Illustration [G p. 148]:* at $\tilde V = \tilde Q = 0$,
$\tilde H = +0.5$ gives $\tilde M = 1.06$ and $\tilde H = -0.5$ gives 0.78; but $\tilde M = -0.5$ needs $(-0.5)^{2.5}$,
not a real number.

**Three gaps [G p. 148].** (1) No 6DoF formula gave non-zero H, M, Q capacities at $V = 0$ *and* captured how the
envelope changes with the directions of $H$ and $M$. (2) Eq. 9.4 is unwieldy to differentiate, singular at
$\tilde V = 1$ ($\xi_Q$, $\xi_{H0}\to 0$) and undefined for negative Q, V, M. (3) Most formulas are not globally
convex and not guaranteed consistent as plastic potentials. *Why convexity matters [G p. 148]:* the closest point
projection method projects a trial reaction back onto the surface; on a convex surface the closest point is unique.

---

## Scene 6 — The footing 3DFE model (`S06_FootingFE`)

A rigid circular surface footing of diameter $D$ on homogeneous soil [S18 §9.1.2; G pp. 148–149]:

- **Mesh** $6D$ across and $2.5D$ deep, checked for boundary effects and mesh convergence (thesis Fig. 9.1).
- **Soil** homogeneous, isotropic, linear elastic–perfectly plastic, uniform $s_u$, von Mises with associated flow;
  soil and footing weightless, because weight does not affect the failure states.
- **Elastic constants** $\nu = 0.49$, $E = 1000\sqrt3\,s_u$; $E$ is arbitrary because elasticity does not affect
  the final failure states (Chen & Liu 1990) [cited in S18, via G p. 149].
- **Elements** C3D8H (first-order, fully integrated, hybrid bricks). **Footing** rigid (rigid body constraint), RP at
  the centre of its base, tied to the soil.

**Background (added) [G p. 149].** With $\nu$ near 0.5, ordinary displacement elements "lock"; hybrid elements carry
the pressure as a separate unknown. The limit theorems say elastic stiffness does not change the collapse load, only
the displacement to reach it. $E = 1000\sqrt3\,s_u$ is a thousand times the von Mises uniaxial yield stress $\sqrt3 k$.

## Scene 7 — The swipe-test programme (`S07_SwipeProgram`)

**Definition 9.1** [S18 Def. 9.1; G p. 149]: an *m-swipe sequential swipe test* has $m$ equally spaced displacement
increments in each quadrant of displacement space (Chapter 7). The programme: (1) uniaxial capacities by prescribing
translations of $0.1D$ and rotations of 0.1 rad; (2) **16-swipe** tests in HM with $Q$ and $V$ held by load control,
at $\tilde Q = 0, 0.25, 0.5, 0.75$ and $\tilde V = 0, 0.25, 0.5, 0.75$: 16 combinations. In plain words: the 6DoF
envelope is a closed shell that can't be drawn, so it is sliced into HM contours.

## Scene 8 — Which way do H and M point? (`S08_AlphaHM`)

**Definition 9.2** [S18 Def. 9.2; G pp. 149–150]: $H_i$ and $M_j$ are the lateral load and moment along general
horizontal axes $i$ and $j$; only their relative direction matters, measured by $\alpha_{HM'}$, **the angle between
the $H_i$ axis and the $M'_j$ axis, clockwise orthogonal to $M_j$** (thesis Fig. 9.2). $\alpha_{HM'} = 0$ is the
standard planar case of Butterfield et al. (1997).

*Why not the angle between $H_i$ and $M_j$?* For planar loading it is always 90°, whatever the signs, so all four HM
quadrants would look identical, which is false. Against $M'_j$, $(H_i, M'_j)$ is at 0° and $(-H_i, M'_j)$ at 180°
[G p. 150]. In plain words: $M'_j$ is the horizontal direction in which the rocking moves the footing, so
$\tilde H_i\tilde M_j\cos\alpha_{HM'}$ is a signed measure of how much H and M work in the same plane.

To get points at different $\alpha_{HM'}$, the rotation $\Theta_x$ was applied with the lateral displacement $S_H$ at
$\alpha_{S\Theta} = 0, \pi/4, \pi/2$ (thesis Fig. 9.3). The load need not follow the displacement, because the
elasto-plastic stiffness matrix need not be diagonal, so the $\pi/4$ runs spread over a range of $\alpha_{HM'}$
[G p. 150]. *Background (added):* off-diagonal stiffness terms make a displacement in one direction call up loads in
others.

## Scene 9 — Validation: Table 9.1 (`S09_Table91`)

| Method | $Q_0/(ADs_u)$ | $V_0/(As_u)$ | $H_0/(As_u)$ | $M_0/(ADs_u)$ |
|---|---|---|---|---|
| 3DFE | 0.344 | 5.63 | 1.04 | 0.73 |
| 3D FELA (LB / UB / avg.) | – | 5.45 / 5.77 / 5.61 | 1.00 / 1.00 / 1.00 | 0.667 / 0.715 / 0.691 |
| Analytical | 0.333 | – | 1 | – |

[S18 Table 9.1; G p. 150]. The model is validated. The torque is slightly high because the model does not allow
contact breaking; $V_0 = 5.63$ compares well with the exact Tresca 5.69 (smooth, Shield 1955) and 6.05 (rough, Eason
& Shield 1960) [cited in S18, via G p. 151]. **Appendix A.3** (following Dunne & Martin 2017) gives equal lower and
upper bounds: torsion $Q_0 = \int_0^{2\pi}\!\int_0^{D/2} s_u r\cdot r\,dr\,d\theta = s_u\pi D^3/12$ (Eqs A.10–A.11),
so $Q_0/(ADs_u) = 1/3$; sliding $H_0 = s_uA$ (Eqs A.12–A.13) [S18 App. A.3; G p. 151]. *Worked here [G p. 151]:*
3DFE is +3 %, +4 % and +2 % high on torque, sliding and moment, typical of slightly stiff displacement meshes, and
5.63 below 6.05 fits "von Mises never stronger".

## Scene 10 — What the footing envelopes look like (`S10_FootingTrends`)

The envelopes are shown as **HM contours** at fixed $Q$, $V$ [S18 §9.1.3; G p. 151]:

- **Vertical load** (Fig. 9.4): HM capacity falls slightly for $\tilde V\le 0.5$, rapidly above; asymmetry becomes
  negligible at $\tilde V = 0.75$.
- **Direction** (Fig. 9.5): fewer points at $\pi/8$, $\pi/4$; asymmetry shrinks as $\alpha_{HM'}$ grows and
  **vanishes at $\pi/2$**.
- **Torque** (Fig. 9.6): envelopes shrink but keep their shape; torque barely affects the H–M interaction.
- **Combined** (Fig. 9.7, $\alpha_{HM'} = \pi/4$): consistent with the above.

*Worked here [G p. 152]: why the asymmetry vanishes at $\pi/2$.* Mirror the problem in the plane $x = 0$ with the
moment about x and H along x: the footing and soil are unchanged, H reverses, but the moment about x does not. So
$(H, M)$ and $(-H, M)$ have the same capacity. At $\alpha_{HM'} = 0$ the only mirror flips both together, so the
quadrants are free to differ. The video's curves here are drawn from Eq. 9.5 (our calculation).

---

## Scene 11 — Eq. 9.5: the degree-4 envelope $f_4$ (`S11_Eq95`)

Chapter 8's recipe (normalise, homogeneous even degree, single-load coefficients 1, drop forbidden terms, least squares
under SOS-convexity) gave [S18 §9.1.4; G p. 152]:

$$f_4=\tilde H_i^4+\tilde M_j^4+\tilde V^4+\tilde Q^4-1+I_{HM}+I_{VH}+I_{VM}+I_{QH}+I_{QM}+I_{VHM}+I_{QHM}
\qquad[\text{S18 Eq. 9.5}]$$

with $X = \tilde H_i\tilde M_j\cos\alpha_{HM'}$: $I_{HM} = -0.36\tilde H_i^2X+0.9X^2-1.43\tilde M_j^2X$,
$I_{VH} = 0.4\tilde H_i^2\tilde V^2$, $I_{VM} = 1.64\tilde M_j^2\tilde V^2$, $I_{QH} = 2.61\tilde H_i^2\tilde Q^2$,
$I_{QM} = 0.33\tilde M_j^2\tilde Q^2$, $I_{VHM} = 0.84X\tilde V^2$, $I_{QHM} = -0.84X\tilde Q^2$. The planar
coefficients are the surface-footing $f_4$ of Table 8.1 [G p. 152]. A positive coefficient means two loads compete;
with every $I = 0$ the envelope would be a super-ellipsoid [G p. 153].

*Interpretation worked here [G p. 153]:* torque–horizontal (2.61) is largest because sliding and twisting both use the
base shear, capped at $s_u$; torque–moment (0.33) is small because overturning uses normal stresses and a deeper
scoop. $I_{VM}$ (1.64) > $I_{VH}$ (0.4), as the exponents of Eq. 9.2 also say. *Illustration [G p. 153]:* at
$\tilde V = \tilde Q = 0$, $\tilde H = 0.5$: $\tilde M = +1.16$ (same sign) or $-0.80$ (opposite) when planar, ±0.98
at $\pi/2$; $\tilde Q = 0.5$ cuts pure H capacity to 0.83 but pure M only to 0.96.

## Scene 12 — Eq. 9.6: the degree-6 envelope $f_6$, Table 9.2 (`S12_Eq96`)

$f_6$ has sixth powers and four more interaction groups, $I_{QV}$, $I_{QVH}$, $I_{QVM}$, $I_{QVHM}$, coupling torque
with vertical load, which degree 4 could not express [S18 Eq. 9.6; G pp. 153–154]. Its planar VHM coefficients are
those of Table 8.2. **Table 9.2** gives the minimised $f_{\rm obj}$: **114.46** for $f_4$, **86.26** for $f_6$, so
$f_6$ fits better [S18 Table 9.2; G p. 154]. **Watch out:** $f_{\rm obj}$ is a sum over points, so it can't be compared
with Chapter 8's 36.96 and 31.05 [G p. 154].

## Scene 13 — Eqs 9.7–9.13: components (`S13_Components`)

A program works with $H_x, H_y, M_x, M_y$. With unit vectors along $H_i$ and $M'_j$ [S18 Eqs 9.7–9.11; G p. 155]:

$$H_iM_j\cos\alpha_{HM'}=\vec H_i\cdot\vec M'_j\ (9.7),\quad \vec H_r=[H_x,H_y]\ (9.8),\quad \vec M_r=[M_x,M_y]\ (9.9),$$
$$[H_x,H_y]\cdot[-M_y,M_x]=H_yM_x-H_xM_y\ (9.10),\qquad \tilde H_i\tilde M_j\cos\alpha_{HM'}=\tilde H_y\tilde M_x-
\tilde H_x\tilde M_y\ (9.11).$$

Squares become sums of component squares. *Checked in the guide [G p. 155]:* H along y with M about x gives $HM$
($\alpha = 0$); H along x gives 0 ($\pi/2$); rotating both leaves it unchanged (it is the vertical component of
$\vec M_r\times\vec H_r$). The three building blocks are rotation invariant and polynomial, so easy to differentiate.
**Watch out:** "clockwise" depends on how the axes are drawn; trust the components [G p. 156]. **Eq. 9.12** ($f_4$)
and **Eq. 9.13** ($f_6$) are the component forms; the thesis prints slightly different coefficients from Eqs 9.5–9.6
(degree 4 by at most 0.02, degree 6 up to about 0.3, e.g. 4.72 vs 4.41), unexplained; base Set 1 of Table 9.5 uses the
Eq. 9.12 values [S18 Eqs 9.12–9.13; G pp. 156–157].

## Scene 14 — oxCaisson-LEPP for $L/D = 0$ and the verdict (`S14_FootingLEPP`)

$f_4$ (more concise than $f_6$) was implemented as $f^{\rm base}$ and $g^{\rm base}$ for $L/D = 0$, with capacities
from Table 9.1 and elastic springs from Chapter 3 [S18 §9.1.5; G p. 157]. The check (Fig. 9.8): a swipe in HM,
$\alpha_{HM'} = 0$, $\tilde V = 0.25$, $\tilde Q = 0$. Envelopes match very well; the settlement from holding
$\tilde V$ is $S_z/D$ = **0.00635** (3DFE) vs **0.0108** (LEPP). *Worked here [G pp. 157–158]:* associated flow makes
the plastic displacement follow the outward normal, which points down where $\partial f/\partial\tilde V > 0$, so each
step adds settlement; small surface differences change it. **Speed:** 14 s (15 s explicit) vs 1.7 h, **440×**
(6120/14 ≈ 437) [G p. 158].

**Verdict [G p. 158].** $f_4$, $f_6$ beat Eq. 9.4 in 6DoF (Figs 9.4–9.7) and capture the change with $\alpha_{HM'}$;
Eq. 9.4 stays asymmetric at $\pi/2$ and is undefined for negative M. In planar VHM (Fig. 9.9) they beat Eqs 9.1, 9.2,
9.4; only Eq. 9.1 is defined in all quadrants. In VH, VM, QH, QM (Fig. 9.10) they agree excellently; Eq. 9.4 is
defined only for $0\le\tilde V<1$. Eq. 9.3 shares the cross term but is non-homogeneous and has no Q cross terms.
$f_4$ is recommended: accurate enough, concise, convex and consistent.

---

## Scenes 15–16 — Published skirted-foundation formulas, Eqs 9.14–9.18

Suction caissons are less studied, especially in 6DoF, but skirted strip footings (their plane-strain version) were
studied by Bransby & Randolph (1998, 1999), Bransby & Yun (2009) and Gourvenec & Barnett (2011)
[cited in S18, via G p. 159]. **Moving a moment's reference point down by $L$ adds $H\times L$** [G p. 159].

- **Eq. 9.14, Bransby & Randolph** [S18 Eq. 9.14; G p. 159]:
  $f = |\tilde V|^{2.5}-(1-|\tilde H|)^{1/3}(1-|\tilde M^*|)+0.5|\tilde M^*||\tilde H|^5$ with
  $\tilde M^* = \tilde M - z_{\rm rotation}H/M_0$; $z_{\rm rotation}$ is hard to pin down. Bransby & Yun (2009) found
  plug deformation can cut capacity well below a solid embedded footing, so the rigid-plug assumption needs care.
- **Eq. 9.15, Gourvenec & Barnett** [S18 Eq. 9.15; G pp. 159–160]: HM-based form with
  $\tilde M^* = \tilde M + LH/M_0$, $a = 1.3+1.05(L/D)-0.55(L/D)^2$, $b = 0.15-1.45(L/D)+0.67(L/D)^2$ and cubic
  $\xi_H$, $\xi_M$; both cubics are zero at $\tilde V = 1$, so it divides by zero there; at $L/D = 0.5$, $a = 1.69$,
  $b = -0.41$ (checked in the guide).
- **Eq. 9.16, Hung & Kim** [S18 Eq. 9.16; G p. 160]: $\tilde H^2+\tilde M^2-abc\,\tilde H\tilde M+\tilde V^2-1$ for
  $s_u = s_{um}+kz$; unusable for uniform strength since $b\to\infty$ as $k\to 0$. *Worked in the guide:* the HM part
  is an ellipse only if $|s| < 2$; at $L/D = 2$, $kD/s_{um} = 1$, $\tilde V = 0.9$, $s = 2.34$: a hyperbola, i.e.
  unlimited capacity. (The video's ellipse/hyperbola drawing uses made-up $s$ values: illustration.)
- **Eq. 9.17, Vulpe (2015)** [S18 Eq. 9.17; G p. 160]: like Eq. 9.15, $a$ and $b$ given only at $L/D = 0, 0.1, 0.25,
  0.5$; fractional power undefined for negative moments.
- **Eq. 9.18, Karapiperis & Gerolymos (2014)** [S18 Eq. 9.18; G pp. 160–161]: solid cuboid caissons in von Mises soil,
  $1\le L/D\le 3$; tilted ellipse with $n_3 = 1.84-0.21(L/D)^{-1.98}$ and $\xi = (1-\tilde V)^{0.17}$ (0.89 at
  $\tilde V = 0.5$, 0.68 at 0.9); $n_3 = 1.63$ at $L/D = 1$ but $-1.43$ at 0.25, and below about 0.23 the ellipse opens.

**The two gaps [G p. 161]:** no study of suction caissons in clay under **6DoF**; and nobody had studied the **local**
yield surfaces of the skirt and base reactions.

## Scene 17 — The caisson 3DFE study, Table 9.3 (`S17_CaissonFE`)

Rigid caisson, $d_{\rm skirt}/D = 0.005$, $L/D = 0.25, 0.5, 1, 2$; mesh $6D$ across and $2L+2.5D$ deep (Fig. 9.11);
soil and boundary conditions as for the footing; RP at the centre of the underside of the lid (Fig. 2.1a); tied
[S18 §9.2.2; G p. 161].

| Method | $L/D$ | $Q_0/(ADs_u)$ | $V_0/(As_u)$ | $H_0/(As_u)$ | $M_0/(ADs_u)$ |
|---|---|---|---|---|---|
| 3DFE | 0.5 | 1.39 | 10.09 | 4.94 | 1.64 |
| Fu et al. (2017) / Vulpe (2015) | 0.5 | – | 10.51 / 10.69 | 4.47 / 4.17 | 1.6 / 1.48 |
| Analytical | 0.5 | 1.333 | – | – | – |
| 3DFE | 1 | 2.42 | 13.12 | 5.92 | 3.71 |
| 3D FELA (LB / UB / avg.) | 1 | – | 12.52 / 13.68 / 13.10 | 5.52 / 6.28 / 5.90 | 3.36 / 3.96 / 3.66 |
| Analytical | 1 | 2.333 | – | – | – |

[S18 Table 9.3; G p. 162]. For $L/D = 1$ every 3DFE value lies inside the FELA bounds and within 1.5 % of their
average. **Appendix A.4** adds the base, $s_u\pi D^3/12$, and the skirt, $s_u(\pi DL)(D/2)$ (Eq. A.14, equal upper
bound A.16): $Q_0/(ADs_u) = 2L/D + 1/3$ [S18 App. A.4; G p. 162].

---

## Scene 18 — Spring quantities: Definitions 9.3–9.5 (`S18_SpringDefs`)

Each skirt slice and the base carry six reactions: $q$, $v$, two $h$ and two $m$. Skirt reactions sum the tractions
around the **outer perimeter, per metre**; base reactions sum them **over the base at skirt-tip level, plug included**
[G p. 162].

- **Definition 9.3** — $q_0, v_0, h_0, m_0$: the uniaxial capacities of the reactions, each the limit of one reaction
  with the others zero [S18 Def. 9.3; G p. 162].
- **Why $h_0$, $m_0$ are not read from the $H_0$, $M_0$ runs.** Even with zero global moment, the local moment
  reactions are not zero, so in general $\alpha_{HM'}\ne\alpha_{hm'}$; instead $h_0$, $m_0$ are read where the **hm
  yield surface crosses the h and m axes** with $v = q = 0$ [G pp. 162–163].
- **Definition 9.4** — $\tilde q = q/q_0$, $\tilde v = v/v_0$, $\tilde h_i = h_i/h_0$, $\tilde m_j = m_j/m_0$
  [S18 Def. 9.4; G p. 163].
- **Definition 9.5** — $\alpha_{hm'}$: the angle between the $h_i$ axis and the $m'_j$ axis, clockwise orthogonal to
  $m_j$; one for the skirt, one for the base [S18 Def. 9.5; G p. 163].

Results are shown as **hm yield surfaces**; 3DFE ran one or two quadrants and the fits are drawn in all four; skirt
surfaces are calibrated from the **average limiting reactions along the skirt**, consistent with the Chapter 3 elastic
springs [G p. 163]. **Fig. 9.12 trends** [S18 Fig. 9.12; G p. 163]: skirt $h_0$ rises, $m_0$ falls slightly, $v_0$ and
$q_0$ constant; base $v_0$ rises then levels off beyond $L/D = 1$, $h_0$ rises slightly and levels off, $m_0$ and $q_0$
constant.

## Scene 19 — The spring capacities, Eqs 9.19–9.26 (`S19_SpringCapacities`)

With $A_{\rm skirt} = \pi D$ (per metre) and $A_{\rm base} = \pi D^2/4$ [S18 Eqs 9.19–9.26; G pp. 163–164]:

| Spring | Equation | Normalised capacity |
|---|---|---|
| skirt | 9.19 | $v_0/(A_{\rm skirt}s_u) = 1$ |
| skirt | 9.20 | $h_0/(A_{\rm skirt}s_u) = 1.11(1-e^{-0.75L/D})+1.73$ |
| skirt | 9.21 | $m_0/(A_{\rm skirt}Ds_u) = -0.171(1-e^{-1.32L/D})+0.337$ |
| skirt | 9.22 | $q_0/(A_{\rm skirt}Ds_u) = 0.5$ |
| base | 9.23 | $v_0/(A_{\rm base}s_u) = 3.8(1-e^{-2.19L/D})+5.63$ |
| base | 9.24 | $h_0/(A_{\rm base}s_u) = 0.41(1-e^{-2.56L/D})+1$ |
| base | 9.25 | $m_0/(A_{\rm base}Ds_u) = 0.73$ |
| base | 9.26 | $q_0/(A_{\rm base}Ds_u) = 1/3$ |

Eqs 9.19, 9.22 and 9.26 are **analytical**; the others are **curve fits** (dotted lines in Fig. 9.12) [G p. 164].
Every fit has the saturating form $c_0 + c_1(1-e^{-\lambda L/D})$: $c_0$ at $L/D = 0$, $c_0+c_1$ for long skirts,
$\lambda$ the speed (worked here; e.g. two thirds of the base-vertical rise is done by $L/D = 0.46$).

**Worked in the guide [G p. 164]: limits and meanings.** Skirt $v_0 = \pi Ds_u$ per metre: full $s_u$ as friction on
the outer skirt (the plug moves with the caisson). Skirt $q_0$: the same friction at lever arm $D/2$. Base $q_0$:
uniform $s_u$ over a disc. Base $v_0$: 5.63 (the footing) → about **9.43**; base $h_0$: 1 → 1.41; skirt $h_0$:
1.73 → 2.84; skirt $m_0$: 0.337 → 0.166; base $m_0 = 0.73$ (the footing's $M_0$).

**Background checks (added) [G p. 164].** (i) A deep circular base in clay has $N_c\approx 9$ because soil must flow
around it; the plateau 9.43 fits. (ii) In units of $Ds_u$ per metre the skirt lateral capacity is $1.73\pi = 5.4$ to
$2.84\pi = 8.9$; long piles give 9–12 at depth and less near the surface. (iii) Full $s_u$ as vertical friction, up on
one half and down on the other, gives $s_u(D/2)^2\int|\cos\theta|d\theta = s_uD^2$, i.e. $1/\pi = 0.318$, close to
0.337. **A puzzle:** shear on the base plane alone cannot exceed $s_uA_{\rm base}$, so a base $h_0$ up to 1.41 means the
calibrated base spring carries more than that plane's shear; the thesis reports the trend without the mechanism.

**Do the springs add up? (worked in the guide [G pp. 164, 174])** Under pure vertical load the skirt adds
$\pi Ds_uL = 4(L/D)A_{\rm base}s_u$, so $V_0/(As_u)\approx 8.16+2 = 10.16$ at $L/D = 0.5$ (3DFE 10.09) and
$9.00+4 = 13.00$ at 1 (3DFE 13.12); torque: $1/3+0.5\times4L/D = 2L/D+1/3$, exactly Appendix A.4. Our calculation of
the capacities at $L/D = 0, 0.25, 0.5, 1, 2$: skirt $h_0$ 1.73/1.92/2.08/2.32/2.59; skirt $m_0$
0.337/0.289/0.254/0.212/0.178; base $v_0$ 5.63/7.23/8.16/9.00/9.38; base $h_0$ 1.00/1.19/1.30/1.38/1.41.

## Scene 20 — Associated flow at the spring level (`S20_AssociatedFlow`)

Associated flow applies in soil-reaction space, so $f$ can serve as the plastic potential $g$ and only **one function
per spring** needs fitting [S18 §9.2.3; G p. 165]. **Evidence** (Figs 9.13–9.14, $L/D = 0.5$, $\alpha_{S\Theta} = 0$,
$\tilde V = \tilde Q = 0$): at the end of each swipe step the loads had **stabilised**, so the displacement increments
$\delta s_i$, $\delta\theta_j$ (skirt: averages along the skirt) are **purely plastic**; drawn at their yield points they
point approximately **normal** to the surfaces, in hm space for skirt and base (Fig. 9.13) and in the skirt's m–v, m–q
and the base's h–v, m–v spaces (Fig. 9.14) [S18 Figs 9.13–9.14; G p. 165]. The video's arrows are drawn as normals to
the blended skirt surface of Eq. 9.28 (our calculation).

**Background (added).** A stabilised load means unchanging elastic displacement (load/stiffness), so further
displacement is plastic. Normality is inherited: the soil was given associated flow (plastic strain normal to the yield
surface in stress space, maximum plastic dissipation), and summing stresses into resultants and strains into matching
displacements keeps the property; generalised loads at yield form a convex set with plastic displacements normal to
its boundary.

## Scene 21 — How the spring surfaces behave (`S21_SpringTrends`)

- **Embedment** (Fig. 9.15): skirt surfaces get more **angular** with $L/D$ but keep similar, parallelogram-like shapes;
  base surfaces for $L/D>0$ are alike and **rounder** than at $L/D = 0$, so hm asymmetry matters less [G p. 165]. (The
  video draws them from Tables 9.4–9.5: our calculation.)
- **Vertical load** (Fig. 9.16, $L/D = 0.5$): skirt and base surfaces shrink, slightly up to $\tilde V = 0.5$ then
  rapidly; skirt surfaces keep their asymmetry; the global $V$ is fixed but its **split shifts** during the swipe
  (Fig. 9.19a), so each surface is labelled by its **average** $\tilde v$ [G p. 165].
- **Averages** [G p. 166]: global $\tilde V = 0, 0.25, 0.5, 0.75$ gives skirt $\bar{\tilde v} = 0, 0.06, 0.24, 0.59$
  and base $0, 0.30, 0.56, 0.79$: the **base approaches capacity first**.
- **Pile wisdom reversed** [G p. 166]: under vertical load alone the skirt reaches capacity first, as for piles, but at
  $\tilde V = 0.5$ about **85 %** of the skirt's and **41 %** of the base's vertical capacity were mobilised before the
  swipe, and **20–40 %** and **50–60 %** during it.
- **Direction** (Figs 9.17–9.18): fewer points for $\alpha_{hm'}>0$; asymmetry fades and vanishes at $\pi/2$.
- **Torque** (Figs 9.20–9.21): surfaces shrink, keep their shape; the skirt's torsional reaction stays more mobilised
  (Fig. 9.19b), e.g. $\tilde Q = 0.75$, $\alpha_{hm'} = \pi/4$: average $\tilde q$ 0.77 skirt vs 0.72 base
  (Figs 9.22–9.23) [G p. 166].

**Interpretation (added, following [G pp. 167, 175]):** the skirt's vertical, moment and torsional reactions all draw
on the same wall shear (large skirt $a_6$), so when the caisson rotates the wall shear is diverted to resist moment and
the skirt sheds vertical load to the base.

---

## Scene 22 — Eq. 9.27 and Tables 9.4–9.5 (`S22_Eq927`)

$$f=\tilde h_i^4+\tilde m_j^4+\tilde v^4+\tilde q^4-1+I_{hm}+I_{vh}+I_{vm}+I_{qh}+I_{qm}+I_{qv}+I_{vhm}+I_{qhm}
\qquad[\text{S18 Eq. 9.27; G p. 166}]$$

with $X = \tilde h_i\tilde m_j\cos\alpha_{hm'}$: $I_{hm} = a_1\tilde h^2X+a_2X^2+a_3\tilde m^2X$,
$I_{vh} = a_4\tilde h^2\tilde v^2$, $I_{vhm} = a_5X\tilde v^2$, $I_{vm} = a_6\tilde m^2\tilde v^2$,
$I_{qh} = a_7\tilde h^2\tilde q^2$, $I_{qhm} = a_8X\tilde q^2$, $I_{qm} = a_9\tilde m^2\tilde q^2$,
$I_{qv} = a_{10}\tilde v^2\tilde q^2$. It is Eq. 9.5 in lower case plus $I_{qv}$. **Note [G p. 166]:** the thesis lists
$a_1,\dots,a_9$ as arguments, but ten parameters appear.

**Table 9.4 (skirt)** and **Table 9.5 (base)** [S18 Tables 9.4–9.5; G pp. 166–167]:

| | skirt 0.25 | 0.5 | 1 | 2 | base 0 | 0.25 | 0.5 | 1 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| $a_1$ | −1.11 | −0.97 | −1.1 | −1.59 | −0.35 | −0.26 | −0.7 | −1.32 | −1.74 |
| $a_2$ | 0.76 | 0.87 | 1.4 | 2.15 | 0.89 | 2.23 | 2.61 | 2.87 | 3.6 |
| $a_3$ | −0.76 | −1.26 | −1.8 | −2.16 | −1.43 | −0.99 | −1.07 | −1.38 | −1.25 |
| $a_4$ | 1.38 | 1.43 | 1.22 | 0.59 | 0.4 | 0.44 | 0.73 | 1.17 | 0.76 |
| $a_5$ | −2.14 | −3.44 | −4.05 | −3.21 | 0.82 | 0.32 | 0.55 | 1.82 | 1.44 |
| $a_6$ | 5.83 | 5.69 | 5.36 | 4.43 | 1.66 | 0.69 | 1.27 | 2 | 1.96 |
| $a_7$ | 0.28 | 0.37 | 0.29 | 0.12 | 2.6 | 2.68 | 2.76 | 2.83 | 3.22 |
| $a_8$ | −0.57 | −1.17 | −0.95 | −0.68 | −0.85 | −0.62 | −0.84 | −1.23 | −1.41 |
| $a_9$ | 1.35 | 1.72 | 1.44 | 1.55 | 0.341 | 0.77 | 0.71 | 0.59 | 0.4 |
| $a_{10}$ | 2.34 | 2.14 | 2.3 | 3.76 | 0 | 0 | 0 | 0 | 0 |

Base Set 1 reproduces the footing $f_4$ (Eq. 9.12); the base never needs a v–q term ($a_{10} = 0$) [G p. 167].
*Interpretation worked in the guide [G p. 167]:* large positive coefficients mark reactions that draw on the same
resistance. On the skirt, v, m and q all come from wall shear, so $a_6$ (4.4–5.8) and $a_{10}$ (2.1–3.8) are large,
while h comes mainly from normal pressure, so $a_7$ is small. On the base, h and q both use base-plane shear, so $a_7$
is large (2.6–3.2), and v is a normal stress, so $a_{10} = 0$.

## Scene 23 — Eqs 9.28–9.29: blending (`S23_Blend`)

Tables 9.4–9.5 give coefficients only at listed $L/D$; jumping between sets would make the capacity change abruptly,
which an optimiser (Chapter 10) cannot tolerate [G p. 167]. So:

$$f^{\rm skirt}=e^{-2(L/D)^2}f_0^{\rm skirt}+\big(1-e^{-2(L/D)^2}\big)f_1^{\rm skirt}\quad[\text{S18 Eq. 9.28}]$$
$$f^{\rm base}=e^{-100L/D}f_0^{\rm base}+\big(1-e^{-100L/D}\big)f_1^{\rm base}\quad[\text{S18 Eq. 9.29}]$$

with $f_0^{\rm skirt}$, $f_1^{\rm skirt}$ from Table 9.4 Sets 1 and 4 ($L/D = 0.25$, 2) and $f_0^{\rm base}$,
$f_1^{\rm base}$ from Table 9.5 Sets 1 and 3 ($L/D = 0$, 0.5); the weights were chosen because they best captured the
variation [G p. 168].

**Worked in the guide [G pp. 168–169]:** the skirt weight is flat at 0, one half at $L/D\approx0.59$, negligible
beyond 1.5 (0.88 at 0.25, 0.61 at 0.5, 0.14 at 1); at 0.25 the skirt surface is 88 % Set 1, 12 % Set 4, and Sets 2–3
are not used. The base weight is 0.37 at 0.01, 0.0067 at 0.05 and $4.5\times10^{-5}$ at 0.1.

**Derivation worked in the guide [G p. 169].** With $f = P+\sum_k a_kT_k$ and $P$ common,
$wf_0+(1-w)f_1 = P+\sum_k(wa_k^{(0)}+(1-w)a_k^{(1)})T_k$: **Eq. 9.27 with averaged coefficients**. So one routine
plus ten numbers per spring suffices, and the blend still passes through ±1 on every axis: shape changes, size is set by
Eqs 9.19–9.26.

**Blend vs fitted sets (worked in the guide [G p. 169]).** E.g. $a_5$ is −2.56 in the blend at 0.5 but −3.44 in Set 2.
Compare surfaces: on the diagonals of the hm plane the reach is $t_\pm = (2\pm a_1+a_2\pm a_3)^{-1/4}$; blend 1.094 /
0.641 vs Set 2 1.118 / 0.665 at $L/D = 0.5$, and 1.210 / 0.605 vs 1.189 / 0.631 at 1: within about 2 % and 4 %. From
Set 1 to Set 4, $t_+$ grows 1.03 → 1.26 and $t_-$ shrinks 0.68 → 0.60: the parallelogram-like stretching of Fig. 9.15
[G p. 170].

**Why the base switches at once [G p. 170].** The fitted base surfaces for $L/D>0$ follow no simple trend (they shrink
from 0 to 0.25, then grow to 2), so a near-instant switch to one skirted surface is simpler and about as accurate.
Diagonal reach: footing $t_+ = 0.974$, skirted 0.761/0.770/0.824/0.787; $t_-$ 0.680 vs 0.654/0.629/0.603/0.584; Set 3
stays within about 8 %, and $t_+/t_-$ is 1.43 for the footing vs 1.22 for Set 3 (rounder). Why Set 3 is not stated; a
plausible reading is a representative mid-range set. Against Eq. 9.27 (Fig. 9.15) and 3DFE (Figs 9.16–9.23, curves
drawn at the average $\tilde v$, $\tilde q$) the blends are reasonable, capturing size and shape [G p. 170].

## Scene 24 — Theorem 9.6 (`S24_Theorem96`)

The SOS optimisation certified only Eq. 9.27 with the tabulated sets; the blends have new numbers [G p. 170].
**Theorem 9.6:** Eqs 9.28 and 9.29 are convex and thermodynamically consistent for $L/D\ge0$ [S18 Thm 9.6; G p. 170].
**Proof** [G p. 171]: (1) the anchors are convex and consistent by construction; (2) for $L/D\ge0$ both weights are
non-negative, and a non-negative weighted sum of convex functions is convex (Boyd & Vandenberghe 2004); (3) the weights
sum to 1, so the blend is $\ge -1$ and its homogeneous part is $\ge0$, which suffices.

**Step 2, worked in the guide.** $f(\theta\mathbf r_1+(1-\theta)\mathbf r_2) = wf_0(\cdot)+(1-w)f_1(\cdot)\le
\theta f(\mathbf r_1)+(1-\theta)f(\mathbf r_2)$, because neither inequality flips with $w, 1-w\ge0$. For $L/D<0$ the
base weight exceeds 1 and the other is negative. *Background (added in the guide):* non-negative combinations of sums of
squares are sums of squares, so the blends are even SOS-convex.

**Step 3, worked in the guide.** $f_0 = p_0-1$, $f_1 = p_1-1$ with $p$ homogeneous of degree 4. A convex homogeneous
quartic is never negative: $p(\tilde{\mathbf r})\ge p(\mathbf 0)+\nabla p(\mathbf 0)\cdot\tilde{\mathbf r} = 0$.
Euler's theorem gives $\tilde{\mathbf r}\cdot\nabla p = 4p\ge0$; with $g = f$ that is Eq. 8.16 for one spring (exactly
4 on the surface). **Thesis slips [G p. 171]:** step 3 cites "Theorem ??"; and "Eqs. 9.28 and 9.28" appears twice
where 9.29 is meant (thesis p. 207).

## Scene 25 — Eq. 9.30: components and a worked example (`S25_Eq930`)

A 6DoF program stores $(q, v, h_x, h_y, m_x, m_y)$ in fixed axes; $\alpha_{hm'}$ is undefined when h or m is zero, and
$\partial f/\partial\alpha$ is not a displacement component [G pp. 171–172]. As in Eqs 9.7–9.11:
$\tilde h_i\tilde m_j\cos\alpha_{hm'}\to\tilde h_y\tilde m_x-\tilde h_x\tilde m_y$,
$\tilde h_i^2\to\tilde h_x^2+\tilde h_y^2$, $\tilde m_j^2\to\tilde m_x^2+\tilde m_y^2$, giving

$$f=(\tilde h_x^2+\tilde h_y^2)^2+(\tilde m_x^2+\tilde m_y^2)^2+\tilde v^4+\tilde q^4-1+I_{hm}+\dots+I_{qhm}
\qquad[\text{S18 Eq. 9.30; G p. 172}]$$

The argument order $(\tilde q,\tilde v,\tilde h_y,\tilde m_x,\tilde h_x,\tilde m_y)$ pairs each lateral component
with its natural moment; with base Set 1 it is exactly Eq. 9.12 [G p. 172]. *Reasoning in the guide:* the building
blocks are two squared lengths and a dot product, unchanged by rotation, which is also why both lateral components
share $h_0$; and as a polynomial its gradient and Hessian exist everywhere [G pp. 172–173].

**Worked example (illustration, guide p. 173), checked by our calculation.** Skirt spring, $L/D = 0.5$, blended
coefficients −1.30, 1.31, −1.31, 1.07, −2.56, 5.28, 0.22, −0.61, 1.43, 2.90; $\tilde h_x = 0.4$, $\tilde h_y = 0.3$,
$\tilde m_x = 0.3$, $\tilde m_y = 0$, $\tilde v = 0.2$, $\tilde q = 0.1$. Blocks 0.25, 0.09, 0.09 ($\tilde h = 0.5$,
$\tilde m = 0.3$, $\cos\alpha = 0.6$, $\alpha\approx53°$). Pure terms 0.0723; interactions $I_{hm} = -0.0292$,
$I_{vh} = 0.0107$, $I_{vhm} = -0.0092$, $I_{vm} = 0.0190$, $I_{qh} = 0.0005$, $I_{qhm} = -0.0005$, $I_{qm} = 0.0013$,
$I_{qv} = 0.0012$, total −0.0063; $p = 0.0660$, $f = -0.934$ (elastic); proportional yield at
$\lambda = p^{-1/4} = 1.97$; unchanged after turning the axes 37°. Gradient
$(0.342, 0.162, 0.078, 0.126, 0.248, 0.053)$: the $\tilde m_y$ entry is non-zero although $\tilde m_y = 0$, because
$\partial(\tilde h_y\tilde m_x-\tilde h_x\tilde m_y)/\partial\tilde m_y = -\tilde h_x$, so plastic flow would rotate
the spring about y: out-of-plane coupling that needs fixed components. $\tilde{\mathbf r}\cdot\nabla f = 0.264 = 4p$.

## Scene 26 — oxCaisson-LEPP: the recipe (`S26_LEPPRecipe`)

**Four ingredients** [S18 §9.2.5; G p. 173]: (1) uniaxial capacities, Eqs 9.19–9.26 (size); (2) yield surfaces,
Eqs 9.28 (skirt) and 9.29 (base), via Eq. 9.27 or, for 6DoF, Eq. 9.30 (shape); (3) plastic potentials, associated,
$g = f$, supported by Figs 9.13–9.14, with Theorem 9.6 guaranteeing non-negative plastic work; (4) the elastic springs
of Chapter 3.

**Background (added) [G pp. 173–174].** For each displacement increment at RP, rigid-body kinematics gives each spring's
increment; the elastic springs give a trial reaction; accept it if $f<0$, otherwise return it to the surface with the
plastic increment along $\partial g/\partial\mathbf r$; sum about RP for the global loads. Implicit algorithms use the
gradient and Hessian in large steps; explicit ones many small sub-steps.

**Example caisson (illustration, guide p. 174)**, $D = 10$ m, $L = 5$ m, $s_u = 30$ kPa ($A_{\rm skirt} = 31.4$ m,
$A_{\rm base} = 78.5$ m²): skirt $v_0$ 942 kN/m, $h_0$ 1958 kN/m, $m_0$ 2397 kNm/m, $q_0$ 4712 kNm/m; base $v_0$
19,224 kN, $h_0$ 3054 kN, $m_0$ 17,200 kNm, $q_0$ 7854 kNm. Skirt blend weight $e^{-0.5} = 0.61$; base weight $e^{-50}$,
so Set 3. Vertical and torque capacities add up (same sense, no lever arms): $V_0\approx4712+19{,}224 = 23{,}936$ kN.
Lateral and moment ones do not: the caisson rotates, local moments appear and each h has a lever arm about RP; this is
why $h_0$, $m_0$ came from the hm surfaces, and why the global envelope must emerge from integrating the springs
[G p. 174].

## Scene 27 — The check against 3DFE (`S27_CaissonCheck`)

**The test** (Fig. 9.24): 8-swipe sequential swipe in HM, $L/D = 0.5$, $\alpha_{HM'} = 0$, $\tilde V = 0.25$,
$\tilde Q = 0$. **Excellent agreement**; the LEPP HM envelope matches 3DFE very well [S18 Fig. 9.24; G p. 174].
Settlement from holding $\tilde V$: $S_z/D$ = 0.00279 (3DFE) vs **0.00259** (LEPP), 7 % less (worked in the guide;
27.9 mm vs 25.9 mm for a 10 m caisson), far closer than the footing's +70 % [G pp. 174–175]. 3DFE slightly
over-predicts the elastic vertical stiffness here (smaller mesh, nearer boundaries); failure loads are unaffected.

**Inside the springs** (Fig. 9.25, skirt at $z/L = 0.5$): the reactions travel along their own yield surfaces; with 25 %
of $V_0$ applied, the swipe used on average **31 %** of the base's vertical capacity but **1 %** of the skirt's,
consistent with Fig. 9.16 (0.30 and 0.06) [S18 Fig. 9.25; G p. 175]. *Bookkeeping worked in the guide:*
$V = 0.25\times10.09\approx2.52$; base $0.31\times8.16 = 2.53$, skirt $0.01\times2.0 = 0.02$; total 2.55; 3DFE
averages $0.30\times8.16+0.06\times2.0 = 2.57$. A plausible reading: shared wall resistance (large $a_6$) sheds the
skirt's vertical share to the base.

**Statics (derivation worked in the guide [G p. 175]):** $H = \int_0^Lh(z)\,dz+h_{\rm base}$ and
$M = \int_0^L(m(z)+z\,h(z))\,dz+m_{\rm base}+L\,h_{\rm base}$ (signs depend on the convention); the integral is a sum
over ten skirt elements. A uniform $h$ gives $H = hL$ and $hL^2/2 = HL/2$ about RP: the h reactions make up H and much
of M, which is why caisson envelopes are strongly HM-coupled and why Eqs 9.15 and 9.17 use $\tilde M^*$.

**Speed [G pp. 175–176].** 2.3 min (10.5 min explicit) vs 58.1 min: **25×** (5.5× explicit), much less than the
footing's 440×, because the caisson has eleven soil elements integrated one at a time (MATLAB has no native parallel
processing); a parallel rewrite should approach the footing's efficiency. *Illustration:* 138 s / 11 ≈ 12.5 s per
element, close to 14 s; in parallel about 13 s, roughly 280×.

**Against earlier formulas (Fig. 9.24d) [G p. 176].** Karapiperis & Gerolymos (Eq. 9.18) agrees best, surprisingly for
a solid cuboid, possibly because it used von Mises soil while Vulpe used Tresca. Vulpe's Eq. 9.17 is undefined for some
HM values ($(-0.5)^{1.83}$ is not real), so its envelope is incomplete. oxCaisson-LEPP is a significant improvement on
both, although calibrated at the local level with simplified surfaces.

**Strengths and limitations [G pp. 176–177].** It derives the envelope for **any undrained clay profile** directly
(ULS), removing the need for profile-specific envelopes (Gourvenec & Randolph 2003; Gourvenec & Barnett 2011; Vulpe et
al. 2014; Vulpe 2015), because each spring is local and every capacity is proportional to $s_u$ (interpretation in the
guide). It reaches further than macro-element models (e.g. Cassidy et al. 2006) for SLS in layered clay. Accuracy for
non-homogeneous $s_u$ still needs verification (p-y methods, API 2002 and DNV 2013, have done fairly well). **One yield
surface per spring** means linear elasticity up to yield, so no small-strain non-linearity (Chapter 6); nested surfaces
would fix it at extra cost (background: multi-surface plasticity builds a curved response from straight pieces), but
the aim is rapid preliminary design, refined later with 3DFE.

## Scene 28 — Chapter summary (`S28_Summary`)

The guide's fifteen-point summary [S18 §9.3; G pp. 177–178], grouped as in the video:

1. **Soil and footing.** Uniform, weightless, elastic–perfectly plastic von Mises soil ($\nu = 0.49$,
   $E = 1000\sqrt3 s_u$, C3D8H), tied. Published footing formulas (Eqs 9.1–9.4) are mostly planar, undefined or
   singular, not certified convex. 16-swipe tests; Table 9.1 ($V_0 = 5.63$, $Q_0 = 0.344$, $H_0 = 1.04$,
   $M_0 = 0.73$). $\alpha_{HM'}$ captures the asymmetry, which fades with V and vanishes at $\pi/2$; torque shrinks
   without changing shape. SOS-convex $f_4$, $f_6$ ($f_{\rm obj}$ 114.46, 86.26); $f_4$ as base spring: 440× faster,
   $S_z/D$ 0.0108 vs 0.00635.
2. **Caisson and springs.** Earlier caisson formulas are planar and global (Hung & Kim fails for uniform strength,
   Karapiperis & Gerolymos for $L/D\ll1$, Vulpe for negative $\tilde M^*$). Table 9.3 ($L/D = 0.5$: 10.09, 4.94, 1.64,
   1.39). Spring capacities with clear meanings; vertical capacities add up (10.16 vs 10.09). Associated flow at the
   reaction level. Base vertical mobilised first during swipes (85 % → 20–40 % skirt, 41 % → 50–60 % base).
3. **One formula and the check.** Eq. 9.27 with ten coefficients; base Set 1 = $f_4$; base $a_{10} = 0$. Blends
   (Eqs 9.28–9.29) = averaged coefficients, within a few per cent; Theorem 9.6. Eq. 9.30: rotation-invariant, gradient
   everywhere. LEPP at $L/D = 0.5$ matches the 3DFE envelope, $S_z/D$ 0.00259 vs 0.00279, base 31 % and skirt 1 %,
   25× faster, better than Eqs 9.17–9.18. Any clay profile; one surface per spring is the main limit.

---

## Check your understanding

From the guide's questions [G pp. 178–179] and the video:

1. **Why $\alpha_{HM'}$ rather than the angle between $H_i$ and $M_j$?** In planar loading that angle is always 90°, so
   it can't tell quadrants apart; measured against $M'_j$, the angles are 0° or 180°, and in components the variable is
   $\tilde H_y\tilde M_x-\tilde H_x\tilde M_y$.
2. **Why can Eq. 9.3 not fit the data, and why is Eq. 9.4 unsuitable in 6DoF?** Eq. 9.3 has no H, M, Q capacity at
   $V = 0$; Eq. 9.4 ignores $\alpha_{HM'}$, is undefined for negative Q, V, M and singular at $\tilde V = 1$.
3. **Where does 10.16 come from, and why can $H_0$ not be checked the same way?** $4(L/D) + 8.16$; under lateral load
   the caisson rotates, local moments appear and each lateral reaction has a lever arm.
4. **During the swipe at $\tilde V = 0.25$, which spring carries V?** The base (31 % of its capacity, ≈ 2.53 of 2.52).
5. **Skirt weight at $L/D = 0.75$, and $a_6$?** $e^{-1.125}\approx0.32$; $a_6\approx0.32\times5.83+0.68\times4.43\approx
   4.89$.
6. **Why Theorem 9.6, and its key steps?** The blends have uncertified coefficients; non-negative weights preserve
   convexity, and weights summing to 1 give $p\ge0$, so Euler gives $\tilde{\mathbf r}\cdot\nabla g = 4p\ge0$.
7. **Why Eq. 9.30 for 6DoF?** Fixed components, no undefined angle, rotation-invariant polynomial with gradient and
   Hessian everywhere, and out-of-plane flow.
8. **Why 440× for the footing but 25× for the caisson?** Eleven elements integrated in series vs one; the main limit is
   one yield surface per spring.
9. *(video)* **For $L/D = 0.5$, what is $v_0^{\rm base}/(A_{\rm base}s_u)$?** 8.16.
10. *(video)* **During a swipe at constant $\tilde V = 0.5$, whose vertical reaction rises?** The base's.

---

## References

Works the thesis cites, as listed in the guide (author and year; see the thesis's bibliography for full details):
API (2002); Bienen et al. (2006); Boyd & Vandenberghe (2004); Bransby & Randolph (1998, 1999); Bransby & Yun (2009);
Butterfield et al. (1997); Cassidy et al. (2006); Chen & Liu (1990); DNV (2013); Dunne & Martin (2017); Eason & Shield
(1960); Fu et al. (2017); Gourvenec & Barnett (2011); Gourvenec & Randolph (2003); Hung & Kim (2014); Karapiperis &
Gerolymos (2014); Martin (1994); Randolph & Puzrin (2003); Salciarini & Tamagnini (2009); Shen et al. (2017); Shield
(1955); Taiebat & Carter (2000); Vulpe (2015); Vulpe et al. (2014).

Background in these notes (undrained behaviour, Tresca and von Mises criteria, hybrid elements and locking, limit
theorems, off-diagonal stiffness, $N_c\approx9$ for deep bases, lateral pile capacity, normality and maximum plastic
dissipation, Euler's theorem for homogeneous functions, elasto-plastic integration, multi-surface plasticity) follows
the guide's background boxes [G pp. 144–177] and standard texts on soil mechanics, plasticity and finite elements.

Primary sources: Suryasentana, S. K. (2018), DPhil thesis, University of Oxford; *Two Offshore Foundation Theses, Fully
Explained* (study guide), Part I Chapter 9, pp. 143–179.
