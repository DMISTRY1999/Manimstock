# Part I, Chapter 10 — Case study: sizing a caisson by optimisation

*Lecture notes to read alongside the video "Part I, Chapter 10: Case study, sizing a caisson by optimisation"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every equation, table,
figure and number comes from.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 10.2]**, **[S18 Table 10.1]**, **[S18 Fig. 10.6]**, **[S18 §10.4]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains, *as numbered in the thesis*. |
| **[G p. 183]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 183. Chapter 10 is on guide pp. 180–186. |
| **[cited in S18, via G p. 181]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in the guide or in this course to help you follow the thesis. Not a claim of the thesis. |
| **Worked here** | A derivation, check or number written out in the guide or in this course that the thesis does not print. |
| **Illustration** | An example with assumed or made-up numbers that only shows how an idea behaves. |
| **Our calculation** | A number or drawing computed for this course in `part1/ch10/ch10_common.py`. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure and section numbers but not the
printed thesis page of each item, so items are cited by thesis number together with the guide page. If you have the
thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** $D$ outer diameter of the caisson (m); $L$ skirt length (m); $L/D$ aspect ratio; $d_{\rm skirt}$,
$d_{\rm lid}$ wall and lid thickness; $H$, $M$ horizontal load and moment at ground level; SLS, ULS, FLS
serviceability, ultimate and fatigue limit states; $\theta_M$ rotation of the foundation at ground level under the
SLS loads; $d_{\rm ULS}$ the "distance to failure"; $s_u$ undrained shear strength and $\bar s_u$ its average over
the skirt; $G_0$ small-strain shear modulus; $\varepsilon_q$ deviatoric strain; $\vec x$ decision variables; $f$
objective; $\vec c$ inequality constraints; $\vec{lb}$, $\vec{ub}$ bounds; 3DFE three-dimensional finite elements.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Explain why sizing a foundation is a constrained optimisation problem, and use the words objective, constraint,
   feasible region, active and slack.
2. Read the London Array design loads (Table 10.1) and the Cowden clay inputs (Figs 10.1–10.2).
3. Derive the steel-volume cost (Eq. 10.1) and explain why it is cubic in $D$ and linear in $L/D$.
4. Define the SLS rotation limit and the distance to failure $d_{\rm ULS}$ (Fig. 10.3).
5. Write the design problem (Eq. 10.2) in fmincon's standard form (Eq. 10.3).
6. Explain why the optimum ignoring installation lies in the top-left corner of the design space.
7. Estimate the installation suction and explain how the 350 kPa limit flips the optimum.

---

## Scene 0 — Where we are (`S00_Intro`)

Chapter 1 argued that wind-farm design needs methods fast enough to search the whole space of candidate designs,
not just a short list. Chapter 10 tests that claim: with oxCaisson inside an optimiser, can a computer find the
cheapest suction caisson that passes the design checks, in minutes? The serviceability check uses
**oxCaisson-NLE** (Chapter 6); the ultimate check uses **oxCaisson-LEPP** (Chapter 9), with envelopes from
sequential swipe tests (Chapter 7) [G p. 180].

The headline results [G p. 180]: it took about 13 minutes. The best design that ignores installation has
$D = 6.4$ m, $L/D = 2$ and 18.5 m³ of steel, but it cannot be sucked into the ground. With an installability limit
the optimum becomes $D = 11.2$ m, $L/D = 0.74$ and 71.4 m³. The guide lists the main ideas: sizing is a constrained
optimisation; cost is steel volume, growing with $D^3$ but only linearly with $L/D$ (Eq. 10.1); ULS is checked
with $d_{\rm ULS}$ and SLS with $\theta_M \le 0.5^\circ$; there are two solution routes (contour plots and
fmincon, Eq. 10.3); ULS governs and pushes the design to small, deep caissons, while installability (at most about
350 kPa of suction) reverses this and roughly quadruples the steel [G p. 180].

## Scene 1 — The design loop (`S01_DesignLoop`)

For simplicity only SLS and ULS are considered; the **fatigue limit state is left out** [S18 §10.1; G p. 180].
SLS requires the displacement and rotation of the foundation to stay under set limits; ULS requires the design
geotechnical and structural capacities to exceed the extreme design loads. The aim is the most cost-effective
design meeting both.

By hand this is an iterative loop [G p. 180]: (1) guess the size; (2) compute its behaviour under the design loads;
(3) check the limit states; (4) if it passes with too much margin try smaller, if it fails try larger; (5) repeat
until the cheapest passing design is found. Done manually it is slow, but it need not be, because **the design
problem is a constrained optimisation problem**: steps 2–3 evaluate the constraints, step 4 chooses a search
direction and step 5 tests convergence, which is exactly what an optimisation algorithm automates [G p. 181]. Every
trial needs one foundation analysis, so the approach stands or falls on how fast that analysis is.

## Scene 2 — Background: constrained optimisation (`S02_OptPrimer`)

**Background (added) [G p. 181].** A constrained optimisation problem has *decision variables* the designer
chooses, an *objective function* to minimise (such as cost), and *constraints* every acceptable choice must
satisfy; the choices that satisfy all constraints form the *feasible region*.

**Illustration (this course).** Minimise $x^2 + y^2$ subject to $x + y \ge 1$. The contours of the objective are
circles; the optimum is where the smallest circle touches the line, $x = y = 1/2$, $f = 1/2$. At a constrained
optimum the objective's contour is **tangent** to the active constraint: otherwise you could slide along the
constraint to a cheaper contour. In symbols (the Karush–Kuhn–Tucker conditions), $\nabla f + \mu\nabla c = 0$ with
$\mu \ge 0$; for the toy, $c = 1 - x - y$ gives $x = y = \mu/2$ and $\mu = 1$. The multiplier $\mu$ is the rate at
which the best cost would improve if the constraint were relaxed: the "price" of the constraint. A constraint that
holds with equality at the optimum is **active**; one satisfied with room to spare is **slack** and has $\mu = 0$.
These words matter later, because in the caisson problem ULS is active and SLS is slack.

## Scene 3 — Why speed is everything (`S03_SpeedMatters`)

Because each trial needs one analysis, speed decides whether optimisation is practical [G p. 181]. *Worked here:*
the thesis's d_ULS grid of 42 designs took 14 minutes with oxCaisson-LEPP (about 20 s each) and the θ_M grid 6
minutes with oxCaisson-NLE [G p. 184]; one 3DFE footing swipe test took about 1.7 h in Chapter 9, so 42 such runs
would take about 71 h, roughly three days (our arithmetic; the thesis does not run it).

**A precedent.** Doherty & Lehane (2017) automated monopile design this way: they minimised cost subject to the
limit states and found the embedded length and diameter of the minimum-weight monopile satisfying ULS and SLS.
Their lateral soil reactions (Suryasentana & Lehane 2014) take digital cone penetration test (CPT) data as direct
input, which removes much subjective interpretation of soil parameters, a large source of uncertainty in foundation
design (Doherty et al. 2018) [cited in S18, via G p. 181]. **Background (added) [G p. 181]:** in a CPT a cone is
pushed steadily into the ground while its tip and sleeve resistance are recorded with depth.

## Scene 4 — The unknowns (`S04_Unknowns`)

The unknowns are the skirt length $L$ and diameter $D$ of a single ("mono") suction caisson under a wind turbine
[S18 §10.1; G p. 181]. The optimiser works with $D$ and $L/D$, and because the wall and lid thicknesses are fixed
fractions of $D$ (Scene 8), these two numbers fix the caisson. Unlike a monopile, a caisson's design is heavily
influenced by its **installability**, whether it can actually be sucked into the seabed, so the optimum is found
first without installation, then with it [G p. 181].

---

## Scene 5 — Design loads: London Array (`S05_Loads`)

The design loads [S18 Table 10.1; G p. 181] are those of Doherty & Lehane (2017), from a case history at the London
Array wind farm: water about 25 m deep and a 3.6 MW turbine on a driven steel monopile of 5.7 m diameter and about
40 m embedment. Vertical load (for example self-weight) is ignored.

| Load at ground level | SLS | ULS | ULS/SLS (worked here) |
|---|---|---|---|
| Maximum lateral load $H$ | 5.33 MN | 7.20 MN | 1.35 |
| Maximum bending moment $M$ | 219 MNm | 295.65 MNm | 1.35 |

**What the numbers reveal (worked in the guide) [G p. 181].** Both ULS loads are 1.35 times the SLS loads
($1.35 \times 219 = 295.65$ exactly), as if one load factor of 1.35 had been applied; the thesis does not comment.
$M/H \approx 41$ m in both cases ($219/5.33 = 41.1$, $295.65/7.20 = 41.1$): the resultant horizontal load acts about
41 m above the mudline. So the SLS and ULS points lie on **one ray** from the origin of the H–M plane, with $H$ and
$M$ of the same sign.

## Scene 6 — The site: Cowden clay (`S06_Soil`)

The real site is silica sand, but oxCaisson-LEPP is calibrated only for cohesive soil, so the Cowden stiff clay
profile of the PISA project (Byrne et al. 2017) is used instead: a **hypothetical** site chosen to demonstrate the
method, not to redesign London Array [S18 §10.2; G p. 181].

Thesis Fig. 10.1 gives the design profiles of $G_0$ and $s_u$, both uniform below 14 m. Read roughly by the guide
[G p. 181]: $G_0$ rises from about 15 MPa at the surface to about 245 MPa at 14 m; $s_u$ starts near 50 kPa, peaks
at about 165 kPa near 2 m, dips to about 110 kPa at 4–5 m and climbs back to about 165 kPa at 14 m. *The video's
drawn profiles join these rough readings with straight lines (illustration).* **Background (added in this
course):** a strong crust near the surface of a stiff clay is commonly due to past drying or overconsolidation;
this is general knowledge, not a claim of the thesis about Cowden.

## Scene 7 — Stiffness degradation (`S07_Degradation`)

For oxCaisson-NLE, a least-squares fit of published Cowden data (Zdravković et al. 2015) to the stiffness
degradation law of Eq. 6.8,

$$\frac{G}{G_0} = \frac{1}{1 + (\varepsilon_q/\varepsilon_{q,\rm ref})^{\kappa}},$$

gives $\varepsilon_{q,\rm ref} = 0.00031$ and $\kappa = 0.77$ [S18 Fig. 10.2; G p. 182]. So the clay has lost half
its stiffness at a deviatoric strain of only 0.031 % (the reference strain, where the bracket equals 1), and about
70 % of it at 0.1 %. *Worked in the guide:* $0.001/0.00031 = 3.23$, $3.23^{0.77} = 2.46$, $G/G_0 = 1/3.46 = 0.29$.
*Interpretation (this course):* this softening is why rotation under working loads is checked with the non-linear
elastic model rather than with LEPP, which is linear until yield (Scene 10).

## Scene 8 — Eq. 10.1: cost as steel volume (`S08_Eq101`)

Cost is assumed to be set mainly by material cost, that is by steel volume. The skirt wall thickness is
$d_{\rm skirt}/D = 0.005$ (following Houlsby, Kelly, Huxtable & Byrne 2005) and the lid thickness
$d_{\rm lid}/D = 0.05$ [G p. 182]. Then

$$\mathrm{Vol}_{\rm caisson} = L\pi D^2\left(\frac{d_{\rm skirt}}{D} - \left(\frac{d_{\rm skirt}}{D}\right)^2\right)
+ \left(\frac{d_{\rm lid}}{D}\right)\frac{\pi D^3}{4} = \pi D^3\left(0.004975\,\frac{L}{D} + 0.0125\right)
\qquad [\text{S18 Eq. 10.1; G p. 182}]$$

**Derivation (worked in the guide) [G p. 182].** The skirt is a ring of outer diameter $D$ and inner diameter
$D - 2d_{\rm skirt}$, so its area is
$\frac{\pi}{4}\left(D^2-(D-2d_{\rm skirt})^2\right) = \pi(Dd_{\rm skirt}-d_{\rm skirt}^2) =
\pi D^2\left(\frac{d_{\rm skirt}}{D}-\left(\frac{d_{\rm skirt}}{D}\right)^2\right)$; times $L$ this is the skirt
volume. The lid is a disc of area $\pi D^2/4$ and thickness $0.05D$. Then $0.005 - 0.000025 = 0.004975$,
$0.05/4 = 0.0125$ and $L\pi D^2 = \pi D^3(L/D)$.

## Scene 9 — What Eq. 10.1 tells us (`S09_VolumeInsight`)

**In plain words [G p. 182].** Both thicknesses are fixed fractions of $D$, so every dimension scales with $D$ and
the volume grows with $D^3$; $L/D$ only adds skirt steel linearly. Halving $D$ at the same $L/D$ cuts the steel
eightfold, so slender caissons (small $D$, large $L/D$) are cheapest. *The video draws exact contours of Eq. 10.1
over the design space (our calculation): they are nearly vertical, because cost depends far more on $D$ than on
$L/D$.*

**The lid is a large share (worked in the guide) [G p. 182]:** lid share $= 0.0125/(0.004975\,L/D + 0.0125)$, about
56 % at $L/D = 2$ and 77 % at $L/D = 0.74$. **Checks (worked in the guide) [G pp. 182, 184]:**
$\pi(6.4)^3(0.00995 + 0.0125) = 18.5$ m³; $\pi(11.2)^3(0.00368 + 0.0125) = 71.4$ m³; and the starting guess
$(12, 1)$ gives $\pi(1728)(0.017475) = 94.9$ m³. *Check question (this course):* at fixed $L/D$, $D = 12$ m uses
$1.5^3 \approx 3.4$ times the steel of $D = 8$ m.

---

## Scene 10 — Constraint 1: SLS rotation (`S10_SLS`)

**SLS:** the foundation's rotation at ground level, $\theta_M$, must not exceed 0.5° (DNV 2013)
[S18 §10.3; G p. 182]. $\theta_M$ is computed with oxCaisson-NLE and oxCaisson-LEPP [G p. 183].
*Illustration (this course):* the top of a 90 m structure moves about $h\theta = 90 \times 0.0087 \approx 0.79$ m
at 0.5°. *Interpretation (this course):* under working loads the clay is mostly below yield but already softened,
so a model that is linear until yield would be too stiff; NLE captures the non-linear stiffness of Chapter 6.

## Scene 11 — Constraint 2: the distance to failure (`S11_DistanceToFailure`)

**ULS:** the Table 10.1 design loads must not exceed the foundation's capacity. Structural capacity is not checked,
because the caisson itself is assumed linear elastic [G p. 183]. ULS is measured by a **distance to failure**: how
close the ULS loads are to the global failure envelope. In thesis Fig. 10.3, O is the origin of the H–M plane, X the
ULS load point and A the point where the ray OX meets the envelope (its "codirectional projection");

$$d_{\rm ULS} = \frac{|OX|}{|OA|} \qquad [\text{S18 Fig. 10.3; G p. 183}].$$

$d_{\rm ULS} = 1$ puts the loads on the envelope; $d_{\rm ULS} > 1$ outside it (failure). Because the swipe tests
give discrete failure points, A is found by fitting a second-degree polynomial to the points near the load
direction and intersecting it with the ray [G p. 183]. *The video's envelope is made up (illustration).*

**Why a ratio along a ray (worked in the guide) [G p. 183].** Write $A = \lambda^\ast X$, where $\lambda^\ast$ is the
factor by which all loads could grow in proportion before failure. Then $d_{\rm ULS} = 1/\lambda^\ast$:
$d_{\rm ULS} = 0.8$ means the loads could rise 1.25 times. As O, X and A are collinear, the ratio does not depend on
how the H (MN) and M (MNm) axes are scaled.

## Scene 12 — The design problem, Eq. 10.2 (`S12_Eq102`)

$$\min_{D,\ L/D}\ \pi D^3\left(0.004975\,\frac{L}{D} + 0.0125\right)\quad\text{subject to}\quad
d_{\rm ULS} \le 1\ (\text{ULS}),\quad \theta_M \le 0.5^\circ\ (\text{SLS})\qquad[\text{S18 Eq. 10.2; G p. 183}]$$

$\theta_M$ is computed with oxCaisson-NLE and oxCaisson-LEPP; $d_{\rm ULS}$ with oxCaisson-LEPP, whose H–M
envelopes come from **4-swipe** sequential swipe tests (Chapter 7) [G p. 183]. *Interpretation (this course):* the
objective is a one-line formula, so nearly all of the solver's time is spent evaluating the constraints.

## Scene 13 — fmincon's standard form, Eq. 10.3 (`S13_Eq103`)

Eq. 10.2 is solved with **fmincon** from MATLAB's Optimization Toolbox, which minimises problems of the form

$$\min_{\vec x}\ f(\vec x)\quad\text{subject to}\quad \vec c(\vec x)\le \vec 0,\quad \vec{lb}\le\vec x\le\vec{ub}
\qquad[\text{S18 Eq. 10.3; G p. 183}]$$

with $f$ the objective, $\vec c$ the inequality constraint function (a vector, each entry $\le 0$), $\vec x$ the
decision variables and $\vec{lb}$, $\vec{ub}$ their bounds. The mapping [G p. 183]: $\vec x = [D, L/D]$,
$\vec{lb} = [6, 0]$, $\vec{ub} = [18, 2]$, $f$ = Eq. 10.1, $\vec c = [d_{\rm ULS} - 1;\ \theta_M - 0.5]$
($\theta_M$ in degrees, $D$ in metres). The starting guess is $[12, 1]$, the average of the bounds.

**Watch out (guide's observation) [G p. 184].** The upper bound $L/D = 2$ is the largest aspect ratio used to
calibrate the springs in Chapters 3, 4 and 6, so the springs are never extrapolated; the thesis gives no reason for
the bounds. The optimum ends up on this bound.

## Scene 14 — Background: how a gradient-based solver works (`S14_HowSolversWork`)

**Background (added) [G p. 183]:** fmincon is a gradient-based local solver, so in general it may stop at a local
minimum. **Background (added in this course):** each iteration of such a method evaluates the objective and
constraints, estimates their gradients (for a black-box model such as oxCaisson, typically by finite differences,
one extra analysis per variable), builds a simple local model, solves it for a step that lowers the cost while
keeping the constraints satisfied, and repeats until the steps become tiny. Sequential quadratic programming is one
such method; the guide does not say which fmincon algorithm the thesis used. A grid of $n$ points per variable needs
$n^k$ analyses for $k$ variables, whereas a gradient step needs roughly $k + 1$, which is why solvers scale better
to more design variables. The price is a local guarantee only, so it is good practice to check the answer another
way, which the thesis does with contour plots.

---

## Scene 15 — The graphical route (`S15_Graphical`)

Contours of $d_{\rm ULS}$ and $\theta_M$ were interpolated from data points at $D = 6, 8, \dots, 18$ m and
$L/D = 0, 0.25, 0.5, 1, 1.5, 2$ ($7 \times 6 = 42$ designs, worked in the guide). The $d_{\rm ULS}$ points took 14
minutes with oxCaisson-LEPP (about 20 s per design); the $\theta_M$ points 6 minutes with oxCaisson-NLE (7 with
oxCaisson-LEPP) [S18 §10.3; G p. 184].

- **Fig. 10.4:** $d_{\rm ULS}$ contours, from 10 for small, shallow caissons to 0.15 for large, deep ones; the filled
  region $d_{\rm ULS} \le 1$ is ULS-feasible.
- **Fig. 10.5:** $\theta_M$ contours from (a) oxCaisson-LEPP and (b) oxCaisson-NLE, filled where
  $\theta_M \le 0.5^\circ$. The LEPP values never exceeded 0.5°, so its SLS boundary is a coarse extrapolation.
  Convergence problems prevented computing $\theta_M$ where $d_{\rm ULS} > 1$; unfilled regions include designs
  where the SLS loads exceed the capacity, and some NLE contours stop short of $L/D = 0$ for this reason where
  $L/D \le 0.25$.
- **Fig. 10.6:** steel-volume contours (10 to 220 m³) with both constraints overlaid. The minimum lies at low $D$ and
  high $L/D$, and ULS governs. The graphical optimum is the top-left corner of the feasible region: $D = 6.7$ m,
  $L/D = 2$, 21.2 m³ [G p. 184].

**About the video's maps (illustration, our calculation).** We do not have the thesis's oxCaisson data, so the
d_ULS and θ_M maps in the video are drawn from a smooth made-up surface,
$d(D, L/D) = c\,D^{-a}/(1 + b\,L/D)$ with $c = 139.3$, $a = 1.47$, $b = 4.05$, fitted to pass through $d = 10$ at
$(6, 0)$ and $d = 1$ at both reported optima, and a made-up rotation surface that reaches 0.5° only where
$d = 1.6$, so that SLS is slack on the ULS boundary as in the thesis. The steel contours are exact.

## Scene 16 — Why the top-left corner (`S16_TopLeftCorner`)

**Reasoning (guide) [G p. 184].** On the boundary $d_{\rm ULS} = 1$, a smaller $D$ needs a deeper skirt. Steel falls
with $D^3$ but rises only linearly with $L/D$, so sliding along the boundary to smaller $D$ keeps saving steel until
$L/D$ reaches its bound of 2. There $d_{\rm ULS} = 1$ and $L/D = 2$ are both active; SLS is slack. *What-if
(this course):* without the bound the slide would continue to longer skirts, but beyond $L/D = 2$ the springs would
be extrapolated, and installability (Scenes 19–21) stops it much earlier anyway.

## Scene 17 — The solver result (`S17_Solver`)

fmincon went from $(D = 12$ m, $L/D = 1)$ to $(D = 6.4$ m, $L/D = 2)$ in **11 trials and 13 minutes** (path drawn on
Fig. 10.6), giving **18.5 m³**, against about 94.9 m³ at the start (worked in the guide): an 80 % saving
[S18 §10.3; G p. 184]. This is close to the graphical $(6.7, 2)$; more data points would sharpen the graphical
estimate, at more computing time. The small gap still matters: 5 % more diameter costs $1.047^3 \approx 1.15$, that
is 15 % more steel (21.2 against 18.5 m³; worked in the guide) [G p. 184].

*Demonstration (our calculation).* SciPy's SLSQP solver, run from the same start on the made-up surface of Scene 15,
reaches $(6.4, 2)$ and 18.5 m³ in 7 steps. Because that surface was fitted through the thesis's optimum, the
agreement is not a check; it only shows how a gradient-based search moves through the design space.

## Scene 18 — Discussion and the 3DFE check (`S18_Check3DFE`)

From thesis Section 10.4 [G pp. 184–185]:

- Both routes were quick only because oxCaisson is fast (about 20 minutes graphically, 13 with the solver); with 3DFE
  they would be impractical.
- The graphical route shows the whole feasible space, which aids understanding, but it is not automated, is less
  accurate, and is unusable beyond two decision variables.
- **3DFE check of the optimum** ($D = 6.4$ m, $L/D = 2$, von Mises soil with the Fig. 10.1 profiles): the
  oxCaisson-LEPP rotation $\theta_M$ under the SLS loads agrees reasonably and stays below 0.5° (Fig. 10.7a). The H–M
  envelope agrees very well where $H$ and $M$ have the same sign, less well elsewhere, and the ULS loads lie inside it
  (Fig. 10.7b). The design loads ($M/H \approx +41$ m) lie in that best-matching quadrant [S18 Fig. 10.7].

*Interpretation (this course):* $d_{\rm ULS}$ is measured along the load ray, so it only needs the envelope in that
direction; the mismatch in the other quadrants does not affect this particular check.

---

## Scene 19 — Installability: the suction ceiling (`S19_Installability`)

**Background (added in this course).** A suction caisson is lowered so that its skirt penetrates under self-weight;
then water is pumped out from under the lid, the pressure inside drops, and the pressure difference on the lid
pushes the caisson down, resisted by friction on the outside and inside of the skirt and by the soil at the tip.

**The ceiling [S18 §10.4; G p. 185].** In 25 m of water the most suction available before cavitation is about
**350 kPa**. The thesis calls this a highly simplified figure: the real limit depends on factors such as the pump
location and whether the pump can truly reduce the pressure to zero. The guide explains it: it is roughly the water
pressure at 25 m (about 250 kPa) plus atmospheric pressure (about 100 kPa); pumping cannot lower the absolute
pressure below zero, and near zero the water cavitates, boiling into vapour. *Background check (this course):*
$\rho_w g h \approx 1025 \times 9.81 \times 25 \approx 251$ kPa, plus about 101 kPa.

## Scene 20 — How much suction is needed? (`S20_RequiredSuction`)

The required suction follows Houlsby & Byrne (2005a), assuming a total vertical load of 3 MN during installation
and adhesion factors $\alpha_o = \alpha_i = 0.5$ (skirt friction outside and inside equals $0.5 s_u$). The optimum
above needs **962 kPa**, far more than 350 kPa, so it cannot be installed. Fig. 10.8a maps the required suction; the
unfilled region below the installable band holds caissons that would go in under self-weight alone
[S18 Fig. 10.8a; G p. 185].

**Rough check (illustration, not the thesis's calculation) [G p. 185].** Ignore tip resistance and balance the skirt
friction on both faces, $2\alpha s_u\pi DL$, against the load $V$ plus the suction $s$ on the lid area
$A = \pi D^2/4$. With $\alpha = 0.5$:

$$s \approx 4\,\bar s_u\,\frac{L}{D} - \frac{V}{A}.$$

For $(6.4, 2)$, $\bar s_u \approx 128$ kPa gives about 930 kPa (thesis: 962); for $(11.2, 0.74)$,
$\bar s_u \approx 121$ kPa gives about 330 kPa (thesis: 349.9). **Required suction grows roughly with $L/D$** —
friction acts on an area proportional to $DL$, suction on one proportional to $D^2$ — so a 350 kPa limit caps $L/D$
near 0.7–0.75 in this clay [G p. 185]. *The video's suction contours use this rough formula with our piecewise
reading of Fig. 10.1 (our calculation; it gives 951 and 333 kPa because our average strengths are 130.6 and 122.7
kPa).*

## Scene 21 — Re-optimising with installability (`S21_Reoptimise`)

Re-optimising with "required suction ≤ 350 kPa" gives **$D = 11.2$ m and $L/D = 0.74$** ($L \approx 8.3$ m), with
**71.4 m³** of steel, about four times the 18.5 m³ found before. All constraints hold: $d_{\rm ULS} = 0.9996$,
$\theta_M = 0.22^\circ$ and suction 349.9 kPa (Fig. 10.8b). **ULS and installability are both active; SLS is
slack.** Installability has flipped the answer from a slender, deep caisson to a wide, shallow one
[S18 Fig. 10.8b; G p. 185].

**Limitations [G p. 185].** The study is highly simplified: a real design must also check structural fatigue (FLS),
structural capacity (ULS) and cyclic loading (SLS). Still, the approach proved very efficient; it saves design time
and may give better designs. *The video's "flip" map overlays the rough suction limit on the made-up d_ULS surface
(illustration).*

## Scene 22 — Chapter summary (`S22_Summary`)

The guide's summary [G pp. 185–186]:

1. Sizing a caisson is a constrained optimisation: minimise steel volume subject to SLS ($\theta_M \le 0.5^\circ$)
   and ULS ($d_{\rm ULS} \le 1$), Eqs 10.2–10.3.
2. Loads: London Array (SLS 5.33 MN and 219 MNm; ULS 7.20 MN and 295.65 MNm); soil: Cowden clay with
   $\varepsilon_{q,\rm ref} = 0.00031$ and $\kappa = 0.77$.
3. Steel volume is $\pi D^3(0.004975\,L/D + 0.0125)$: cubic in $D$, linear in $L/D$ (Eq. 10.1).
4. ULS governs. Graphical optimum: 6.7 m, $L/D = 2$, 21.2 m³; fmincon: 6.4 m, $L/D = 2$, 18.5 m³ in 11 trials and 13
   minutes.
5. 3DFE confirms the optimum: rotation below 0.5°, ULS loads inside the envelope.
6. That optimum needs 962 kPa of suction, against about 350 kPa available; with this limit the optimum is 11.2 m,
   $L/D = 0.74$, 71.4 m³ (about four times more steel).
7. The method works only because oxCaisson is fast; a real design must add FLS, structural ULS and cyclic SLS checks.

---

## Check your understanding

From the guide [G p. 186]:

1. **Why is the cheapest caisson ignoring installation slender and deep?** Steel grows with $D^3$ but only linearly
   with $L/D$, so the optimiser trades diameter for skirt length along $d_{\rm ULS} = 1$ until $L/D$ reaches its bound
   of 2.
2. **What does $d_{\rm ULS} = 0.8$ mean?** The ULS load point lies 80 % of the way from the origin to the envelope
   along its own direction; the loads could grow 1.25 times before failure.
3. **Why can the 6.4 m caisson not be installed, and what fixes it?** It needs 962 kPa of suction, but only about
   350 kPa (water plus atmospheric pressure) is available before cavitation. A wider, shallower caisson (11.2 m,
   $L/D = 0.74$) has less skirt friction per unit lid area.
4. **Give two drawbacks of the graphical approach.** It is not automated and is less accurate than the solver, and it
   cannot handle more than two decision variables.

From the video (this course):

5. **Two caissons have the same $L/D$, with $D = 8$ and 12 m. How much more steel does the larger use?**
   $1.5^3 \approx 3.4$ times.
6. **$d_{\rm ULS} = 1.25$: by what factor must the loads shrink to pass?** To 0.8 of their value.

---

## References

Works the thesis cites, as listed in the guide (author and year; see the thesis's bibliography for full details):
Byrne et al. (2017); DNV (2013); Doherty & Lehane (2017); Doherty et al. (2018); Houlsby & Byrne (2005a); Houlsby,
Kelly, Huxtable & Byrne (2005); Suryasentana & Lehane (2014); Zdravković et al. (2015).

Background in these notes (constrained optimisation, the Karush–Kuhn–Tucker conditions, gradient-based solvers and
sequential quadratic programming, the cone penetration test, suction installation mechanics, hydrostatic pressure
and cavitation) follows the guide's background notes [G pp. 181–185] and standard texts on optimisation and offshore
geotechnics.

Primary sources: Suryasentana, S. K. (2018), DPhil thesis, University of Oxford; *Two Offshore Foundation Theses, Fully
Explained* (study guide), Part I Chapter 10, pp. 180–186.
