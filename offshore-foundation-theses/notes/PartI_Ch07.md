# Part I, Chapter 7 — Finding failure envelopes numerically

*Lecture notes to read alongside the video "Part I, Chapter 7: Finding failure envelopes numerically"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 7.1]**, **[S18 Table 7.1]**, **[S18 Fig. 7.2]**, **[S18 Def. 7.3]**, **[S18 §7.3]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, table, figure, definition or section *as numbered in the thesis*. |
| **[G p. 110]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 110, where the item is explained. Chapter 7 is on guide pp. 105–117. |
| **[cited in S18, via G p. 109]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation, check or number written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A picture or example with assumed numbers that only shows how an idea behaves. |
| **Our calculation** | A path or number computed for this course with the toy model in `ch07_common.py`. It is not the thesis's finite element model, and its numbers are not printed in the thesis or the guide. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure and section numbers, but not
the printed thesis page of each item (one exception, thesis p. 129, is noted in Section 12). So every item below is
cited by its thesis number together with the **guide page** that explains it. If you have the thesis PDF, PDF page
= printed thesis page + 7 [G p. 6].

**Notation.** $V$, $H$, $M$ are the vertical, horizontal and moment loads, and $Q$ the torsional load. $S_z$, $S_y$,
$\Theta_x$ are the vertical, horizontal and rotational displacements that go with $V$, $H$, $M$ [S18 Fig. 7.1; G
p. 107]. $V_0$, $H_0$, $M_0$, $Q_0$ are the uniaxial capacities, and $\tilde V = V/V_0$, $\tilde H = H/H_0$,
$\tilde M = M/M_0$ the normalised loads. $D$ is the foundation diameter, $A = \pi D^2/4$ its base area, $L$ the
caisson's skirt length and $t_s$ its skirt thickness. $s_u$ is the undrained shear strength and $k$ the von Mises
strength in pure shear; $E$, $G$, $\nu$ are Young's modulus, the shear modulus and Poisson's ratio. $f$ is a yield
function, $m$ (Section 1) a level, and $m$ (from Section 9 on) the number of swipes; $\psi$ is the turn per swipe and
$\psi_t$ the total turn. LB and UB are FELA's lower and upper bounds.

**About "our calculation".** The thesis's 3D finite element models can't be run for this course, so the videos use a
deliberately small toy to *show* the behaviour the chapter describes: five elastic, perfectly plastic elements in
parallel, each with the normalised envelope $|\tilde H| = 4\tilde V(1-\tilde V)$ scaled by its share of the capacity,
and each with its own elastic stiffnesses (`ToyFoundation` in
[`part1/ch07/ch07_common.py`](../part1/ch07/ch07_common.py)). Its total envelope is exactly that parabola. Every path
and number from it is labelled **Our calculation**; the parabola is not the shape of any envelope in the thesis.

---

## Learning objectives

By the end of this chapter you should be able to:

1. define sublevel and level sets and use them to describe a yield surface (Definitions 7.1–7.2);
2. explain why, for non-hardening soil, the failure envelope is the yield surface (Definition 7.3), and what uniaxial
   capacities are (Definition 7.4);
3. tell finite element analysis (FEA) from finite element limit analysis (FELA), and explain how FELA's bounds bracket
   the answer;
4. predict where a displacement probe ends, using normality;
5. explain why a single swipe can drift inside the envelope;
6. use Eq. 7.1 to plan a sequential swipe;
7. read Tables 7.1 and 7.2 and justify the thesis's verdict.

---

## 0. What the chapter is for (video scene 0)

Chapters 3 to 6 of the thesis treated the soil as elastic, first linear and then non-linear: however hard the
caisson was pushed, the soil only deformed. Chapters 7 to 9 switch to **linear elastic, perfectly plastic** soil,
which can fail [G p. 105]. Before Chapter 9 can derive the plastic part of the oxCaisson springs, the thesis builds
two tools: a reliable way to **compute a failure envelope numerically** (this chapter) and a way to **turn the
computed points into a well-behaved formula** (Chapter 8) [G p. 105].

A **failure envelope** is the boundary, in a space whose axes are the load components, between the load combinations
a foundation can carry and those that make it fail [G p. 105]. The chapter asks which of four numerical procedures
traces such an envelope best:

| Procedure | You prescribe | You read off | Run with [G p. 108] |
|---|---|---|---|
| Displacement probe | the direction of movement | the load at the end | 3D FEA (Abaqus 6.13) |
| Load probe | the direction of the load | how large it can become | 3D FELA (OxLim) |
| Single swipe | a push in one direction, then a sideways swipe | the loads along the way | 3D FEA |
| Sequential swipe | a push whose direction turns in small steps | the loads along the way | 3D FEA |

The procedures are compared on a circular surface footing and a suction caisson in undrained clay, and judged on
**accuracy**, **computing time** and **resolution** (how many reliable envelope points a run delivers) [G p. 105].
The winner is the **sequential swipe**: as accurate as probing point by point, nearly three times faster, and with far
more points, so Chapter 9 uses it [G p. 105]. The surprise is that the classic **single swipe under-predicts**, often
badly [G pp. 105, 114].

*Why this matters (Background, added).* Offshore foundations carry vertical load, horizontal load and moment at the
same time. A failure envelope shows every safe combination in one picture; drawn too small it makes the design
expensive, drawn too big it makes it unsafe.

---

## 1. Sublevel sets and level sets (video scene 1)

Throughout, $f:\mathbb R^n\to\mathbb R$ is a real-valued function of $n$ real variables. In plasticity the variables
are stresses or, for a whole foundation, load components, and $f$ is a yield function [G p. 106].

**Definition 7.1 (sublevel set)** [S18 Def. 7.1, after Boyd & Vandenberghe 2004; G p. 106]. The $m$-sublevel set of
$f$ is the set of all points at which $f$ is less than or equal to a given constant $m$:

$$C_m = \{(x_1,\dots,x_n)\mid f(x_1,\dots,x_n)\le m\}.$$

In conventional elasto-plasticity, the 0-sublevel set of a yield function is the set of stress states within the
yield surface, where the behaviour is elastic, together with the surface itself.

**Definition 7.2 (level set)** [S18 Def. 7.2; G p. 106]. The $m$-level set of $f$ is the set of all points at which
$f$ equals $m$ exactly:

$$C^*_m = \{(x_1,\dots,x_n)\mid f(x_1,\dots,x_n) = m\}.$$

The thesis writes the level set with a star to keep the two apart [G p. 106]. The 0-level set of a yield function is
the set of stress states that lie on the yield surface.

**In plain words** [G p. 106]. Think of $f$ as a landscape over load space. The level set $f = m$ is a contour line
at height $m$; the sublevel set $f\le m$ is everything at or below that contour, like the area flooded when the water
stands at height $m$. A yield surface is the contour at height zero, and the elastic region is the "lake" below it.

**Example** (Illustration, from the guide) [G p. 106]. For $f = x_1^2 + x_2^2 - 1$, the 0-level set is the unit
circle and the 0-sublevel set is the unit disc. The state $(1, 1)$ gives $f = 1 > 0$, which a perfectly plastic
material can never reach. The video draws the contours $f = -0.5, 0, 0.5, 1$ (circles of radius $\sqrt{1+m}$) and
floods the disc.

So a yield function splits space into three regions [G p. 105]: $f<0$, elastic states; $f = 0$, the yield surface
(for non-hardening material, the failure envelope); $f>0$, states that a perfectly plastic material cannot reach.

*Why $f>0$ can't be reached (Background, added).* Inside the surface the material is elastic. On reaching $f = 0$ it
yields and can deform without limit at that stress; further straining adds only plastic deformation and the stress
stays on the surface. A perfectly plastic material never hardens, so the surface never grows to let the state out.

*Check (video).* Which of $(0,0)$, $(0.6, 0.8)$, $(1,1)$, $(0.5, 0.5)$ lies on the 0-level set of the example? Only
$(0.6, 0.8)$, since $0.36 + 0.64 - 1 = 0$.

---

## 2. Failure envelopes and uniaxial capacities (video scene 2)

**Definition 7.3 (failure envelope)** [S18 Def. 7.3; G p. 106]. A failure envelope is a hypersurface that defines the
combinations of $n$-dimensional loads ($n\ge1$) that cause the ultimate limit state, that is, plastic failure of a
foundation. For the special case of a non-hardening plastic material, the failure envelope is the yield surface in
the space of the global load vector $\vec P$, and by convention it is written as the 0-level set of the yield
function,

$$\{\vec P \mid f(\vec P) = 0\}.$$

A **hypersurface** is the $n$-dimensional version of a surface [G p. 106]: with two load components it is a curve,
with three an ordinary surface, and with all six a five-dimensional "skin" in six-dimensional load space.

**Why "failure envelope" and "yield surface" coincide here** [G p. 106]. In a hardening material the yield surface
grows as plastic deformation builds up, so first yield comes before final failure. In a non-hardening (perfectly
plastic) model the yield surface never moves or grows, so reaching it means reaching the ultimate limit state. Hence
the procedures that find failure envelopes also find the yield surfaces of a non-hardening model, which is how
Chapter 9 uses them. The video animates this with a growing orange surface (hardening) beside a fixed green one
(Illustration).

**Definition 7.4 (uniaxial capacity)** [S18 Def. 7.4, stated in §7.5; G p. 106]. The uniaxial capacity of a
foundation is its capacity when only one load component is applied (only one of $Q$, $V$, $H$, $M$). Under torsional,
vertical, lateral and moment loading they are written $Q_0$, $V_0$, $H_0$, $M_0$.

Geometrically, the uniaxial capacities are where the envelope cuts the load axes [G pp. 106–107]. Dividing each load
by its uniaxial capacity makes every envelope cross the axes at 1 (or at ±1 when the capacities are symmetric), so
envelopes of very different foundations become directly comparable. This is the idea behind Step 1 of the recipe in
Chapter 8 [G p. 107]. In this chapter envelopes are drawn in normalised loads [G p. 107]:

$$\tilde V = \frac{V}{V_0},\qquad \tilde H = \frac{H}{H_0},\qquad \tilde M = \frac{M}{M_0},$$

each load divided by the uniaxial capacity found *with the same numerical procedure*. That way every envelope passes
through 1 on each axis, and shapes are compared without being muddled by small differences in the uniaxial values,
which Table 7.1 compares separately [G pp. 107–108].

---

## 3. Why compare the procedures? (video scene 3)

**The classical alternative** (Background, added, from the guide's note) [G p. 107]. Bearing capacity formulas
(Terzaghi 1943; Meyerhof 1951; Vesić 1973) start from the capacity under vertical load and reduce it with empirical
factors for the inclination and eccentricity of the load. Offshore, horizontal load and moment are the main loads,
not corrections, which is one reason the envelope approach is attractive.

**The failure envelope approach** [S18 §7.1; G p. 107]. Over the past two decades there has been strong interest in
the failure envelope approach for the ultimate capacity of foundations under combined loading, and its advantages
over the classical formulas have been widely discussed (Tan 1990; Nova & Montrasio 1991; Gottardi & Butterfield 1993;
Bransby & Randolph 1998; Martin & Houlsby 2000; Houlsby & Byrne 2001; Gourvenec 2007) [cited in S18, via G p. 107].
Roscoe & Schofield (1957) introduced it, using envelopes of normalised forces to analyse the interaction between a
steel frame and its foundations [cited in S18, via G p. 107]. It has since been used widely for surface footings,
skirted and caisson foundations, spudcans and mudmats.

**The gap** [S18 §7.1; G p. 107]. Surprisingly little attention had been paid to how well the numerical procedures
that find these envelopes perform. The displacement probe test is the most widely used, but it was unclear whether it
is better than the others. With the trend towards bespoke design methods (Byrne et al. 2015), more problem-specific
envelopes are needed, so the performance of these procedures matters.

**The study** [S18 §7.1; G p. 107]. Undrained failure envelopes of shallow foundations in linear elastic, perfectly
plastic (von Mises) soil, under total stress conditions. Dr Helen Dunne computed the FELA results, and Prof. Chris
Martin gave feedback on the chapter.

**Three terms** [G p. 107]. *Undrained*: the clay is loaded too quickly for pore water to flow, so its volume does not
change and its strength is the undrained shear strength $s_u$; a *total stress* analysis uses this strength without
tracking pore pressures. The *von Mises* criterion says the material yields when $\sqrt{J_2}$, the square root of the
second invariant of the deviatoric stress, reaches $k$, the strength in pure shear; here $k = s_u$. The *Tresca*
criterion uses the largest shear stress instead; in plane strain the two coincide when both use the same $k$
(Background) [G p. 107]. The video also writes out (Background, added)

$$J_2 = \tfrac16\left[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2\right],\qquad
\text{Tresca: } \tfrac12(\sigma_\text{max}-\sigma_\text{min}) = k.$$

---

## 4. Notation, and the two families: FEA and FELA (video scene 4)

The study looks at **planar loading only** [S18 §7.3; G p. 107]: $V$, $H$, $M$ with displacements $S_z$, $S_y$,
$\Theta_x$. Strictly $H$ is $H_y$ and $M$ is $M_x$, but the subscripts are dropped because no other components are
used. Thesis Fig. 7.1 gives the sign conventions for (a) the surface footing and (b) the caisson.

The four procedures fall into two families [S18 §7.3; G p. 108]:

* **Displacement-controlled**: the displacement probe, the single swipe and the sequential swipe. They prescribe how
  the foundation moves and record the loads, using 3D FEA in Abaqus version 6.13 (Dassault Systèmes 2014).
* **Load-controlled**: the load probe. It prescribes the direction of the load and finds how large it can become,
  using 3D FELA in OxLim (Makrodimopoulos & Martin 2006, 2007; Martin 2011), used before for bearing capacity in
  plane strain (Martin & White 2012; Mana et al. 2013; Dunne et al. 2015) and in 3D (Dunne & Martin 2017)
  [cited in S18, via G p. 108].

**Two kinds of analysis** (Background, from the guide) [G p. 108]. FEA follows the loading step by step, solving for
equilibrium with the soil's elasto-plastic stress–strain law, so it gives the whole load–displacement history; the
failure load is where the load stops rising. FELA skips the history: it combines finite elements with the bound
theorems of plasticity and finds the collapse load directly by optimisation, with no elastic properties and no load
steps, as a lower and an upper bound that bracket the exact value. FELA therefore acts as the referee for the other
procedures [G p. 105].

*Why not use FELA for everything?* (Interpretation, added.) FELA gives collapse loads only, with no history and no
elastic response, and it needs the load direction fixed in advance. Chapter 9 needs yield surfaces in a model with
elastic and plastic parts, computed in FEA, so FELA is the benchmark and the real question is which FEA procedure to
trust.

*Check (video).* With LB = 5.45 and UB = 5.77 (the surface footing's $V_0/(As_u)$ in Table 7.1) the best estimate is
$(5.45+5.77)/2 = 5.61$, and the true value lies in $[5.45, 5.77]$.

---

## 5. Procedure 1: the displacement probe (video scene 5)

**Recipe** [S18 §7.3; G p. 108]. Starting from zero load, apply a displacement increment in a prescribed direction;
the final steady load state gives one point on the failure envelope. Repeat for many directions to map the whole
envelope. The procedure converges robustly, and if the prescribed displacement is large enough a well-defined failure
load is obtained.

**Drawbacks** [G p. 108]. It is inefficient, because each run gives only one point. And it does not allow a systematic
exploration of the envelope, because the load path is curved and hard to predict (thesis Fig. 7.2): it starts in a
direction set by the elastic stiffness, bends as the soil yields, reaches the envelope and settles at a steady state
while the displacement keeps increasing. The video shows a 45° probe on our toy (Our calculation): it sets off steeply
and ends at $(\tilde V,\tilde H) = (0.625, 0.94)$, on the parabola.

**The elastic start** [S18 §7.3; G pp. 108–109]. While the soil is elastic, $\delta V = k^e_V\,\delta S_z$ and
$\delta H = k^e_H\,\delta S_y$, so the initial direction of the load path is

$$\frac{\delta H}{\delta V} = \frac{k^e_H\,\delta S_y}{k^e_V\,\delta S_z},$$

where $k^e_H$, $k^e_V$ are the elastic horizontal and vertical stiffnesses of the foundation (kN/m) and $\delta S_y$,
$\delta S_z$ the displacement increments (m). By symmetry, pushing sideways to the left or right must change $V$
equally, so there is no linear $V$–$H$ coupling term (Background) [G p. 109]. The path therefore leaves the origin in a
direction set by the stiffness ratio as well as by the probe direction.

**Worked example** (Illustration, from the guide) [G p. 109]. Standard elastic solutions for a rigid disc of diameter
$D$ on a half-space give $k^e_V\approx 2GD/(1-\nu)$ and $k^e_H\approx 4GD/(2-\nu)$, i.e. $3.92\,GD$ and $2.65\,GD$ for
$\nu = 0.49$. A 45° probe ($\delta S_y = \delta S_z$) starts along $\delta H/\delta V = 2.65/3.92 = 0.68$. With the
surface footing capacities of Table 7.1 this becomes
$\delta\tilde H/\delta\tilde V = 0.68\times5.63/1.02\approx3.7$, about 75° to the $\tilde V$ axis, before plasticity
bends the path. (`probe_start()` in `ch07_common.py` gives 0.676, 3.73 and 75.0°.)

**Where a probe ends** [S18 Fig. 7.2 caption; G p. 109]. Once the load has become steady, the loads no longer change,
so the elastic displacements no longer change either: every further displacement increment is plastic. With
associated flow (normality) the plastic increment is normal to the yield surface,

$$\delta\vec S^{\,p} = \delta\lambda\,\nabla f,\qquad \delta\lambda\ge0,$$

so the probe direction is parallel to the outward normal at the final load point: the path ends where the envelope's
gradient is codirectional with the probe direction. Hence equally spaced probe directions do not give equally spaced
points, and at a corner of the envelope a whole fan of directions ends at the same point [G p. 109]. The video shows
six toy probes at 10°–85° (Our calculation): the end points bunch up, and the 10° and 30° probes both end at the
corner $\tilde V = 1$. (The arrow drawn as "the normal" is the gradient of the toy envelope in normalised loads; strictly
normality holds in the space of displacements paired with the loads.)

*Check (video).* Two probes, at 5° and 20°, both end at the vertical tip of an envelope: nothing is wrong, because at a
corner there is a fan of outward normals.

---

## 6. Procedure 2: the load probe (video scene 6)

**Recipe** [S18 §7.3; G p. 109]. Load components are applied in a prescribed ratio and increased until failure. Each
load path runs straight from the origin until it meets the envelope (thesis Fig. 7.2), so the chosen direction is
followed exactly and the envelope can be mapped systematically. The video draws nine straight paths to the toy
parabola (Illustration).

**Why not in FEA?** [G p. 109]. Convergence cannot be obtained if the prescribed load exceeds the capacity, so trial and
error, or a careful approach to the envelope, is needed to find the largest load that still converges. (Background,
from the guide: near the failure load the foundation's tangent stiffness falls towards zero, and beyond it no
equilibrium state exists, so the equation solver cannot find one.) The video shows this on a load–displacement curve:
a load line at 70 % of capacity meets the curve; a line above the capacity never does.

**So FELA** [G p. 109]. FELA does not suffer from this, so it was used for all load probes. Its lower bound (LB) and
upper bound (UB) rigorously bracket the failure load; thesis Fig. 7.2 marks the LB, UB, their average and the bound
difference.

*Check (video).* An FEA load probe fails to converge above the capacity because no equilibrium state exists there.

---

## 7. Procedure 3: the single (side)swipe (video scene 7)

**Origin** [S18 §7.3; G p. 109]. Tan (1990) introduced the sideswipe test to find the $VH$ envelope of a surface
footing in physical experiments: push the foundation vertically to a prescribed embedment, then hold the vertical
displacement constant and swipe it horizontally. Martin (1994) and Gottardi et al. (1999), among others, generalised
it to $VHM$, and numerical studies (for example Bransby & Randolph 1998; Gourvenec & Randolph 2003) applied it in many
load spaces: a displacement in one degree of freedom (DoF), then in another while the first is held fixed [cited in
S18, via G p. 109]. It is really **two displacement probes in a row**.

**The assumption** [G pp. 109–110]. The test rests on one assumption: that the swipe phase produces a load path close
to the failure envelope. It comes from analogies with hardening plasticity applied to soils (Tan 1990; Martin 1994).
(Background, from the guide: in a hardening model whose yield surface grows with plastic vertical displacement,
holding the total vertical displacement fixed keeps the plastic vertical displacement almost fixed, because the
elastic part is small, so the yield surface hardly changes size and the swipe should trace it.)

**The problem** [G p. 110]. In numerical studies the swipe path can fall well inside the envelope (Bransby & Randolph
1998). The video's toy single swipe (Our calculation) sags below the parabola: the largest drop is about
$0.12$ in $\tilde H$, i.e. 12 % of the horizontal capacity, before the path climbs back to the top of the parabola.

---

## 8. Why can a swipe drift inside? (video scene 8)

**Two explanations that conflict** [S18 §7.3; G p. 110].

* Taiebat & Carter (2010), for Tresca soil, suggest that the path moves inside the envelope when the magnitude of the
  elastic displacement in the first DoF exceeds the corresponding plastic displacement during the swipe phase.
* Bransby & Randolph (1998) and Gourvenec & Randolph (2003) point out that, because no additional displacement is
  allowed in the first DoF during the swipe, the elastic displacement in that DoF is equal in size and opposite in
  sign to the plastic displacement, $\delta S^e_z + \delta S^p_z = 0$. Yet the path still moves inside.

**What a swipe tracks** (Worked here, interpretation in the guide, not from the thesis) [G p. 110]. A probe uses only
its final, steady state, and FELA has no history at all, but a swipe reads every intermediate state as a failure
load, so its result depends on the history of the analysis. For an idealised single-surface, perfectly plastic model
with elastic stiffness $\mathbf K$, an increment $\delta\vec S$ from a point on the surface keeps the state on the
surface (plastic loading) when $\vec n^\top\mathbf K\,\delta\vec S > 0$, where $\vec n$ is the outward normal, and
sends it inside (elastic unloading) when this is negative. At the end of a vertical push the normal points along $V$;
an abrupt 90° swipe gives $\vec n^\top\mathbf K\,\delta\vec S = 0$, exactly the borderline. In a real continuum,
yielding is spread over a zone and the old collapse mechanism does not fit the new direction of movement, so parts of
the plastic zone unload elastically while a new mechanism forms, and the global load drops inside the envelope. A turn
by a small angle $\psi$ keeps a component $\cos\psi$ of the movement along the old direction, so the soil keeps
loading plastically and the mechanism can evolve smoothly.

**The same thing in our toy** (Our calculation; reasoning added in this course). Each toy element's load divided by
its own capacity must lie on or inside the same parabola, and the total load is the capacity-weighted average of
those points. A short way into a single swipe the five elements sit at $(0.97, 0.13)$, $(0.91, 0.32)$, $(0.77, 0.71)$,
$(0.54, 0.995)$ and $(0.52, 0.999)$ in their own normalised loads, so the total, $(0.68, 0.75)$, lies $0.12$ below the
envelope. Because the envelope is convex, a weighted average of points spread along it lies strictly inside unless
all the points coincide. An abrupt turn scatters the elements (they have different stiffness ratios); small turns
keep them together. This is one way to see the guide's "parts of the plastic zone unload" picture; it is not an
argument made in the thesis.

*Check (video).* $\vec n^\top\mathbf K\,\delta\vec S\propto k_V\cos\psi$ is zero for $\psi = 90°$, the abrupt single
swipe.

---

## 9. Procedure 4: the sequential swipe and Eq. 7.1 (video scene 9)

**Many names, one idea** [S18 §7.3; G p. 110]. The sequential swipe test is a rarely used procedure that removes the
possible under-prediction of the single swipe. It is a multi-swipe test that changes the displacement direction
gradually, through a series of steps. It first appeared in physical experiments (Martin 1994; Byrne 2000; Martin &
Houlsby 2000) as the "loop test", a closed loop of displacements. Taiebat & Carter (2010) and Shen et al. (2017) used a
similar "modified swipe test", in which the displacement increment in the first DoF is reduced gradually with a sine
function while the increment in the other DoF is increased gradually with a cosine function [cited in S18, via G
p. 110]. Whatever the name, the key principle is the same: changes of displacement direction should be applied
gradually. The sequential swipe is a discrete version, in which the user controls how gradual the change is through
the number of swipes.

**Two swipes first** [G p. 110]. Let $\psi$ be the angle between the current and the previous displacement increment,
the same for every step. A 2-swipe test in the first quadrant of $S_z$–$S_y$ space, starting from a pure $S_z$ push,
uses $\psi = \pi/4$: the increments have $\delta S_y/\delta S_z = \tan(\pi/4) = 1$ and then $\tan(\pi/2)$, a pure
$S_y$ push.

**Eq. 7.1** [S18 Eq. 7.1; G pp. 110–111]. An $m$-swipe test that turns through a total angle $\psi_t$ uses
$\psi = \psi_t/m$, and the direction of the $i$-th swipe is

$$\left(\frac{\delta S_y}{\delta S_z}\right)_i = \tan\!\left(\frac{i\,\psi_t}{m}\right)\qquad\text{for } 1\le i\le m
\tag{7.1}$$

where $(\delta S_y/\delta S_z)_i$ is the ratio of horizontal to vertical displacement increment in swipe $i$, $i$
counts the swipes, $m$ is the number of swipes, and $\psi_t$ is the total change of displacement direction over the
swipe phase (for example $\pi/2$ from pure $S_z$ to pure $S_y$). Swipe $i$ makes the angle $\theta_i = i\psi_t/m$ with
the $S_z$ axis. The bigger $m$ is, the gentler each turn; $m = 1$ gives a single abrupt turn, so **the single swipe is
the special case $m = 1$** [G p. 111].

**Worked example** (Worked here, from the guide) [G p. 111]. For $m = 8$ and $\psi_t = \pi/2$, each step turns by
11.25°:

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $\theta_i$ | 11.25° | 22.5° | 33.75° | 45° | 56.25° | 67.5° | 78.75° | 90° |
| $\delta S_y/\delta S_z$ | 0.199 | 0.414 | 0.668 | 1.000 | 1.497 | 2.414 | 5.027 | ∞ |

Since $\tan 90°$ is infinite, each increment is best written as a length times a unit direction,
$(\delta S_z,\delta S_y) = \ell(\cos\theta_i, \sin\theta_i)$. With the $0.1D$ length used later, swipe 2 is
$\delta S_z = 0.1D\cos22.5° = 0.092D$ and $\delta S_y = 0.1D\sin22.5° = 0.038D$.

**How many swipes? Our toy** (Our calculation). The largest drop of the swipe path below the toy envelope:

| $m$ | 1 | 2 | 8 | 16 |
|---|---|---|---|---|
| largest drop in $\tilde H$ | 0.12 | 0.064 | 0.016 | 0.004 |

Every toy swipe ends at the top of the parabola, $(0.5, 1)$, where the normal points along $H$, as normality predicts
for a final pure $S_y$ push.

*Check (guide question 3)* [G p. 117]. A 4-swipe test with $\psi_t = \pi/2$ has $\psi = \pi/8$, so the directions make
22.5°, 45°, 67.5° and 90° with the $S_z$ axis: $\delta S_y/\delta S_z = 0.414$, 1, 2.414 and ∞.

---

## 10. Testing $m$ on a strip footing (video scene 10)

**Set-up** [S18 Figs 7.3–7.4; G p. 111]. Sequential swipes were run for a surface strip footing on von Mises soil in
2D plane strain FEA (a long footing whose cross-section deforms identically along its length). The mesh had 7200
quadratic, hybrid quadrilateral elements (CPE8H) in a domain $5D$ deep and $10D$ wide (Fig. 7.3; the caption calls the
strip width the "diameter" $D$). $k = s_u$, uniform; $\nu = 0.49$; $E = 1000\sqrt3\,s_u$; the soil was weightless; and
the footing was a rigid body constraint on the soil nodes beneath it.

**Why these values** (Background, from the guide) [G p. 111]. A von Mises material with shear strength $k$ has uniaxial
strength $\sqrt3\,k$, so $E = 1000\sqrt3\,s_u$ makes Young's modulus 1000 times the uniaxial strength
($G = E/[2(1+\nu)]\approx580\,s_u$). $\nu = 0.49$ makes the soil nearly incompressible, as undrained clay is, while
avoiding the numerical locking of $\nu = 0.5$; hybrid elements are designed for this case. Weight does not matter
(thesis) because an all-round stress growing with depth balances gravity without changing any shear stress, so the
yield criterion does not see it.

**Green's exact envelope** (Background, standard theory, not from the thesis) [G p. 112]. For a strip of width $B$ on
uniform undrained clay, Green (1954) gives

$$\frac{V}{Bs_u} = 1+\pi-\arcsin h+\sqrt{1-h^2},\qquad h = \frac{H}{Bs_u}\le1.$$

At $h = 0$ this is the Prandtl value $2+\pi = 5.14$; at $h = 1$, where the base slides at full adhesion, it is
$1+\pi/2$, exactly half. Below $\tilde V = 0.5$ the envelope is the flat line $\tilde H = 1$, which the curve meets
smoothly at point A, $(\tilde V,\tilde H) = (0.5, 1)$. A swipe ending with a pure $S_y$ push slides along the curve until
the normal first becomes horizontal (pointing along $H$), which happens at A; from then on all further displacement can
be plastic, so the load stops changing there.

**What the thesis found** [S18 Fig. 7.4; G p. 111]. Swiping from maximum $V$ to maximum $H$ (Fig. 7.4a) and the reverse
(Fig. 7.4b), with $m = 2$, 8 and 16 besides the single swipe:

1. All swipes towards maximum $H$ end at point A, beyond which the exact envelope's gradient does not change any more.
2. The single swipe under-predicts slightly on the first route and badly on the second. The sequential swipes track
   the envelope accurately whichever end they start from.
3. For $m\ge8$ the path is indistinguishable from the exact envelope. So below some critical $\psi$, the load path
   tracks the envelope with negligible deviation.

**Cost** [G p. 112]. Compared with the single swipe, the extra total computing time was about 19 % (2 swipes), 24 % (8)
and 28 % (16). It grows ever more slowly with $m$, because smaller $\psi$ needs fewer increment cutbacks and
equilibrium iterations. So it is more practical to pick an arbitrary large number of swipes (small $\psi$) than to hunt
for the optimal $\psi$, which would anyway vary with the problem and the current load state.

**Limitation** [G p. 112]. Taiebat & Carter (2010) used full displacement control to find the $VHM$ envelope of a
surface footing; with no control over the load paths, segments of the envelope were never reached, and supplementary
load-controlled tests were needed. So the sequential swipe should be used in two dimensions only, with load control on
any other dimensions: it is a tool for tracing 2D contours of an envelope with $n\ge3$ dimensions.

*Check (guide question 4)* [G p. 117]. Extra swipes cost little (28 % extra for 16 swipes against 19 % for 2, relative
to a single swipe), and the optimal $\psi$ varies with the problem and the load state, so a large $m$ is the sensible
choice.

---

## 11. Test set-up: circular footing and caisson on clay (video scene 11)

**Foundations** [S18 §7.4; G p. 112]. Both foundations are rigid, of diameter $D$, and were chosen because their
envelopes are very different. The caisson has skirt thickness $t_s = 0.005D$ and skirt length $L = D$.

**Soil** [G p. 112]. Von Mises with associated flow, $k = s_u$, uniform. FEA treats it as linear elastic, perfectly
plastic ($\nu = 0.49$, $E = 1000\sqrt3\,s_u$); FELA treats it as rigid, perfectly plastic, since limit analysis needs no
elastic properties. Soil and foundations are weightless (weight does not affect these capacities).

**FEA models** [S18 Fig. 7.5; G p. 112]. Abaqus C3D8R brick elements for the foundation and their hybrid counterparts
C3D8RH for the near-incompressible soil. A rigid body constraint makes the foundation rigid, and no separation between
foundation and soil is allowed. Half models exploit symmetry: no radial movement on the curved outer faces, no
out-of-plane movement on the symmetry plane, base fixed.

| | Surface footing | Caisson |
|---|---|---|
| domain | $2.5D$ deep, radius $3D$ | $4.5D$ deep, radius $3D$ |
| elements | about 40,000 | about 44,000 |

Boundary effects are negligible: a larger domain hardly changes the uniaxial capacities [G p. 112].

*A naming slip* [G p. 112]. The thesis describes the elements as first-order and fully integrated, but in Abaqus naming
the "R" stands for reduced integration, so name and description disagree. The guide notes that this slip does not
affect the comparison.

**FELA models** [S18 Fig. 7.6; G pp. 112–113]. TetGen (Si 2015) builds a tetrahedral mesh. Two constrained optimisation
problems then bound the **load multiplier**, the factor by which the specified live loads must be increased to cause
collapse. The LB uses a piecewise linear stress field and the UB a piecewise linear velocity field; the best estimate is
$(LB+UB)/2$. Both are second-order cone programs, solved with Mosek (2014). Meshes adapt to where the maximum shear
strain rate of the UB velocity field varies.

| | Surface footing | Caisson |
|---|---|---|
| mesh | mostly unstructured, with "singularity facets" round the footing edge; refined **twice**, about 6,500 → 25,000 elements | refined **once**, about 14,000 → 30,000, keeping the count comparable with FEA |
| domain (deep × wide × thick) | $3.5D\times7D\times3.5D$ | $4.5D\times9D\times4.5D$ |

Both are fixed at the base and sides apart from the symmetry plane. The average of the bounds, the main measure compared
with FEA, typically changes little as the bounds converge [G p. 113].

**How FELA brackets the answer** (Background, from the guide) [G p. 113]. *Lower bound theorem*: any stress field in
equilibrium with the loads that nowhere exceeds the yield criterion carries a load no larger than the true collapse
load, so FELA maximises over such fields. *Upper bound theorem*: any mechanism (velocity field) that fits the boundary
conditions gives, by equating the external work rate to the internal dissipation, a load no smaller than the true one,
so FELA minimises over mechanisms. The von Mises criterion is a quadratic (cone-shaped) constraint, hence the
second-order cone programs; refining the mesh where the mechanism concentrates squeezes the bracket.

---

## 12. The loading plan (video scene 12)

[S18 §7.4; G p. 113.] Envelopes were explored in order of increasing dimension:

* uniaxial $V$, $H$ and $M$ first; then $VH$ and $VM$ (one quadrant suffices by symmetry) and $HM$ (two adjoining
  quadrants suffice);
* **displacement probes**: 9 equally spaced directions per quadrant; **sequential swipe**: the same directions taken
  in sequence, from Eq. 7.1 with $m = 8$, $\psi_t = \pi/2$ ($VH$, $VM$) or $m = 16$, $\psi_t = \pi$ ($HM$), after
  replacing $\delta S_y$ and $\delta S_z$ by the increments that match the load space;
* **single swipe**: Eq. 7.1 with $m = 1$, $\psi_t = \pi/2$ ($VH$, $VM$) or $m = 2$, $\psi_t = \pi$ ($HM$). Every
  displacement increment in the three FEA procedures had length $0.1D$, large enough for the load to reach a steady
  state;
* **load probes** (FELA): 9 equally spaced load directions per quadrant;
* **full $VHM$**: mixed control in FEA, $V$ under load control and $HM$ under displacement control, giving $HM$
  contours at $\tilde V = 0.25$, 0.5, 0.625, 0.75 and 0.875; FELA probed $HM$ load space at the same fixed $V$ levels.

*Why two quadrants for HM?* (Background, added.) $H$ and $M$ interact, so the $HM$ envelope is tilted and the quadrant
with $H>0$, $M>0$ differs from the one with $H>0$, $M<0$.

**Correction** (Worked here; checked by the guide against thesis p. 129) [G p. 113]. For $HM$ loading, the thesis
replaces $\delta S_y/\delta S_z$ in Eq. 7.1 by $\delta(D\Theta_x)/\delta S_y$, not by $\delta S_y/(D\,\delta\Theta_x)$.
The angle is measured from the $S_y$ axis, so the 16 swipes turn from $+S_y$ through pure rotation to $-S_y$, covering
$D\Theta_x\ge0$ as in thesis Fig. 7.7. Multiplying $\Theta_x$ by $D$ gives it units of length, comparable with $S_y$.

**Where the counts in Table 7.2 come from** (Worked here) [G p. 113]. With directions $i = 0$ to $m$, a $VH$ or $VM$
quadrant has 9 directions and the $HM$ half-plane has 17. So

$$9\,(VH) + 9\,(VM) + 17\,(HM) + 5\times17\,(HM \text{ at five } \tilde V\text{ levels}) = 120 \text{ probes}.$$

The single swipe uses only the first and last direction of each quadrant:

$$2 + 2 + 3 + 5\times3 = 22 \text{ increments}.$$

Both match Table 7.2 (guide question 6, [G p. 117]). The video's sketch of the five $HM$ contours uses made-up shapes
(Illustration).

---

## 13. Results: pure $V$, $H$ and $M$ (video scene 13)

In one dimension the probe and swipe procedures are identical, so Table 7.1 has one FEA row per foundation
[S18 §7.5; G p. 113]. $A = \pi D^2/4$ is the base area.

**Table 7.1 (thesis): uniaxial capacities of the surface footing and the caisson** [S18 Table 7.1; G p. 114]

| Foundation, method | $V_0/(As_u)$ | $H_0/(As_u)$ | $M_0/(ADs_u)$ |
|---|---|---|---|
| Surface, displacement probe | 5.63 | 1.02 | 0.714 |
| Surface, load probe LB | 5.45 | 1.00 | 0.667 |
| Surface, load probe UB | 5.77 | 1.00 | 0.715 |
| Surface, load probe average | 5.61 | 1.00 | 0.691 |
| Caisson, displacement probe | 13.12 | 5.86 | 3.64 |
| Caisson, load probe LB | 12.52 | 5.52 | 3.36 |
| Caisson, load probe UB | 13.68 | 6.28 | 3.96 |
| Caisson, load probe average | 13.10 | 5.90 | 3.66 |

**Reading the table** [G p. 114].

* The FEA values fall within the FELA bounds, except for pure $H$. The surface $V_0$ of 5.63 compares well with the exact
  solutions, albeit for Tresca soil, of 5.69 for a smooth footing (Shield 1955) and 6.05 for a rough one (Eason &
  Shield 1960) [cited in S18, via G p. 114].
* (Worked here.) The only value outside the bounds is the surface footing's $H_0$, 1.02 against bounds that meet at
  exactly 1.00, a 2 % overshoot. A sliding surface footing mobilises $s_u$ over its whole base, so $H_0 = As_u$ exactly,
  which is why LB = UB. Elsewhere the FEA values lie within 0.2 % to 3.3 % of the FELA averages.
* (Worked here.) The bound gaps, $(UB-LB)$ divided by the average, are 5.7 % ($V$) and 6.9 % ($M$) for the surface
  footing, against 8.9 %, 12.9 % and 16.4 % ($V$, $H$, $M$) for the caisson, whose mesh was refined only once.

**What the skirt buys** (Worked here, FELA averages) [G p. 114]. Per unit base area the caisson carries about
$13.10/5.61 = 2.3$, $5.90/1.00 = 5.9$ and $3.66/0.691 = 5.3$ times the surface footing's $V$, $H$ and $M$ capacities,
because its skirts push the failure mechanism one diameter deep. (Background, added: $H$ and $M$ gain most because a
surface footing resists them only by sliding or tipping on its base.)

*Why might von Mises and Tresca differ here but not for the strip?* (Background, added.) They coincide in plane strain
with the same $k$; a circular footing is not in plane strain, so a von Mises value close to, rather than equal to, the
Tresca solutions is what one expects.

*Check (guide question 5)* [G p. 117]. The FEA value outside the bounds is the surface $H_0/(As_u) = 1.02$; the bracket
is so tight (LB = UB = 1.00) because sliding mobilises the full $s_u$ over the base area.

---

## 14. Results: combined $VH$, $VM$, $HM$ and $VHM$ loading (video scene 14)

**The quadrant puzzle** [S18 Fig. 7.7; G p. 114]. Displacement probes from one quadrant of displacement space need not
give loads in the same quadrant of load space. For the caisson's $HM$ envelope, probes with $D\Theta_x\ge0$ produced
failure loads in three quadrants of $HM$ space, and symmetry then gives the full envelope. (Background, from the guide:
the caisson's envelope is tilted because $H$ and $M$ interact, so the normal at a point can point into a different
quadrant from the point itself, and by normality the probe direction is the normal.) The video illustrates this with
the tilted ellipse $\tilde h^2+\tilde m^2+1.6\,\tilde h\tilde m = \text{const}$ (Illustration): the arc where the
outward normal has a non-negative $M$ component runs through quadrants I, II and IV.

**Markers and resolution** [G p. 114]. The small black markers along the sequential swipe paths in the thesis's figures
are the intermediate equilibrium states produced by Abaqus's automatic step sizing. Their density, the envelope's
resolution, can be controlled by changing the incrementation scheme.

**$VH$, $VM$ and $HM$ envelopes** [S18 Figs 7.8–7.10; G p. 114]. The displacement probe points and the sequential swipe
paths all lie within the FELA bounds, with no significant difference from the FELA average. The single swipe
consistently under-predicts, especially for the caisson, and is particularly poor for the surface footing's $HM$
envelope. Comparing the FELA averages with the sequential swipes gives strong evidence that the swipe path tracks on
or close to the envelope, so its intermediate points can be taken as fairly accurate failure loads. (The video sketches
this pattern on the toy envelope with a ±5 % band; the paths are Our calculation, not the thesis's curves.)

**Combined $VHM$ loading** [S18 Figs 7.11–7.12; G p. 115]. Fig. 7.11 shows $HM$ contours at $\tilde V = 0.25$, 0.5 and
0.75 for both foundations: again, displacement probes and sequential swipes lie within the FELA bounds. Fig. 7.12 shows
single and sequential swipe contours at all levels ($\tilde V = 0$, 0.25, 0.5, 0.625, 0.75, 0.875), shrinking as
$\tilde V$ grows. The single swipe performs poorly against the sequential swipe, which also gives higher resolution.

---

## 15. Computing time (video scene 15)

[S18 §7.5; G p. 115.] Times on an Intel Xeon 3.60 GHz processor (8 cores, 16 GB RAM). Displacement probes and
sequential swipes used 120 probe directions per foundation; the single swipe used only 22 increments (the first and
last probe directions per quadrant); FELA ran 120 load probes for 120 failure loads.

**Table 7.2 (thesis): time taken by each procedure to find all the envelopes of §7.5** [S18 Table 7.2; G p. 115]

| Foundation, method | Probes | Total time (h) | Time per probe (h) |
|---|---|---|---|
| Surface, displacement probe | 120 | 68.6 | 0.571 |
| Surface, single swipe | 22 | 21.4 | 0.971 |
| Surface, sequential swipe | 120 | 25.5 | 0.212 |
| Surface, load probe (FELA) | 120 | 31.2 | 0.260 |
| Caisson, displacement probe | 120 | 152.8 | 1.27 |
| Caisson, single swipe | 22 | 23.0 | 1.05 |
| Caisson, sequential swipe | 120 | 59.5 | 0.496 |
| Caisson, load probe (FELA) | 120 | 22.3 | 0.186 |

(Worked here) [G p. 115]: $68.6/25.5 = 2.7$ and $152.8/59.5 = 2.6$, the "nearly three times faster" of the verdict.

**Why the sequential swipe is cheaper per probe** (reasoning added in the guide) [G p. 115]. It never restarts from
zero load: after the first push, each new direction begins from a state already on the envelope. A displacement probe
climbs from zero every time.

**FELA, and the single swipe** [S18 §7.6; G p. 115]. FELA is the fastest procedure overall. That the surface case took
longer than the caisson only reflects the extra adaptive mesh round for the surface footing, which gave tighter bounds.
The single swipe is relatively inefficient per probe. (Interpretation, added: abrupt turns cost the solver extra
cutbacks and iterations, as the strip footing costs of Section 10 suggest.)

---

## 16. The verdict (video scene 16)

[S18 §7.6; G pp. 115–116.] The two foundations were chosen to have very different envelopes, and the procedures were
judged on accuracy, efficiency and resolution.

| | Accuracy | Efficiency | Resolution |
|---|---|---|---|
| Displacement probe | similar to the others | slowest FEA procedure | one point per run |
| Load probe (FELA) | similar, bracketed | fastest overall | one point per run |
| Single swipe | generally under-predicts, often badly | relatively inefficient per probe | intermediate states not reliable, rightly not counted |
| Sequential swipe | similar to probes and FELA | fastest FEA procedure, nearly 3× probes | intermediate states are reliable failure loads |

So the sequential swipe is the best FEA-based procedure in accuracy, efficiency and resolution, and Chapter 9 uses it to
find the soil-reaction yield surfaces [G p. 116].

*Why not crown FELA?* (Interpretation, added.) FELA gives collapse loads only, one per probe, with no elastic behaviour
or history, while Chapter 9 needs yield surfaces of springs in an elastic–plastic model computed with FEA. FELA is the
referee that shows the sequential swipe is right.

*Why this matters* (Illustration, added). For a bespoke caisson envelope, displacement probes took more than six days
of computing in this study (152.8 h); sequential swipes took about two and a half (59.5 h), with more points and no
loss of accuracy.

---

## 17. Chapter summary (video scene 17)

From the guide's summary [G p. 116], in this course's words:

1. Chapters 7 and 8 build the tools for the plastic part of the springs: computing an envelope (Chapter 7) and fitting
   a formula to it (Chapter 8).
2. A yield surface is the 0-level set of the yield function; the elastic states lie in its 0-sublevel set. For
   non-hardening material the failure envelope is the yield surface in global load space, so the same procedures find
   both. The uniaxial capacities $Q_0$, $V_0$, $H_0$, $M_0$ are where the envelope cuts the axes.
3. Displacement probe: one point per run, robust, curved and unpredictable load path; with associated flow it ends
   where the envelope's normal is parallel to the probe direction.
4. Load probe: follows its load direction exactly; awkward in FEA, so run in FELA, whose lower and upper bounds
   bracket the true failure load.
5. Single swipe: two probes in a row, assumed to track the envelope, but numerically its path can fall well inside;
   published explanations conflict.
6. Sequential swipe (Eq. 7.1): turns the direction by a constant $\psi = \psi_t/m$ per step ($m = 1$ is the single
   swipe). On a strip footing it matched Green's (1954) envelope for $m\ge8$ from either end, for 19 %, 24 % and 28 %
   extra time (2, 8, 16 swipes). Use it in two dimensions, with load control on the rest.
7. Set-up: rigid footing and caisson ($L = D$, $t_s = 0.005D$); von Mises soil, $k = s_u$, $\nu = 0.49$,
   $E = 1000\sqrt3\,s_u$, weightless; 3D FEA against adaptive 3D FELA; 9 directions per quadrant, $0.1D$ increments,
   $HM$ contours at five $\tilde V$ levels.
8. Table 7.1: FEA lies within the FELA bounds except the surface $H_0$ (1.02 against exactly 1.00); surface
   $V_0 = 5.63$, close to the exact Tresca values 5.69 (smooth) and 6.05 (rough).
9. Combined loading: displacement probes and sequential swipes lie inside the FELA bounds; the single swipe
   under-predicts, especially for the caisson and the surface footing's $HM$ envelope.
10. Table 7.2: FELA is fastest overall; among FEA procedures the sequential swipe is about 2.6–2.7 times faster than
    displacement probes, and its intermediate states are reliable failure loads. It is the procedure used in
    Chapter 9.

---

## Check your understanding

The guide's six questions with their answers [G pp. 116–117]; the video asks 1 and 2 at the end and 3–6 in earlier
scenes.

1. **Why does a displacement probe with associated flow end where the envelope's normal is parallel to the probe
   direction?** At the steady state the loads stop changing, so the elastic displacements stop changing and every
   further increment is plastic. Normality makes plastic increments parallel to the outward normal $\nabla f$, so the
   probe direction must be parallel to the normal at the final load point.
2. **Why were the load probes run in FELA rather than in FEA?** Under load control, FEA cannot converge once the
   prescribed load exceeds the capacity, so finding the failure load needs trial and error or a very careful approach.
   FELA computes the collapse load directly, follows the load direction exactly, and gives lower and upper bounds that
   bracket the true value.
3. **Using Eq. 7.1, list the swipe directions of a 4-swipe test with $\psi_t = \pi/2$.** $\psi = \pi/8$, so the
   directions make 22.5°, 45°, 67.5° and 90° with the $S_z$ axis: $\delta S_y/\delta S_z = 0.414$, 1, 2.414 and ∞.
4. **Why is it sensible to choose a large number of swipes rather than search for the best $\psi$?** Extra swipes cost
   little (28 % extra for 16 swipes against 19 % for 2, relative to a single swipe), because small turns need fewer
   increment cutbacks and iterations; the optimal $\psi$ would also vary with the problem and the load state.
5. **In Table 7.1, which FEA value lies outside the FELA bounds, and why is that bracket so tight?** The surface
   footing's $H_0/(As_u) = 1.02$, against LB = UB = 1.00. A sliding surface footing mobilises the full $s_u$ over its
   base area, so the exact value is $As_u$ and the bounds meet.
6. **Where do the 120 probes and the 22 single-swipe increments of Table 7.2 come from?** $VH$ and $VM$ have 9
   directions each, $HM$ has 17 over its two quadrants, and $HM$ is repeated at five $\tilde V$ levels:
   $9+9+17+85 = 120$. The single swipe uses only the first and last direction of each quadrant: $2+2+3+15 = 22$.

Two more from the video (Worked here):

7. **With $m = 3$ and $\psi_t = \pi/2$, what is $\delta S_y/\delta S_z$ for swipe 2?** $\theta_2 = 2\times30° = 60°$, so
   $\tan60° = 1.732$.
8. **Why is the sequential swipe cheaper per point than the displacement probe?** It never restarts from zero load:
   each new direction begins from a state already on the envelope [G p. 115].

---

## References

Works the thesis cites, as listed in the guide (author and year; see the thesis's bibliography for full details):
Boyd & Vandenberghe (2004); Bransby & Randolph (1998); Byrne (2000); Byrne et al. (2015); Dassault Systèmes (2014,
Abaqus 6.13); Dunne et al. (2015); Dunne & Martin (2017); Eason & Shield (1960); Gottardi & Butterfield (1993);
Gottardi et al. (1999); Gourvenec (2007); Gourvenec & Randolph (2003); Houlsby & Byrne (2001); Makrodimopoulos & Martin
(2006, 2007); Mana et al. (2013); Martin (1994); Martin (2011); Martin & Houlsby (2000); Martin & White (2012); Meyerhof
(1951); Mosek (2014); Nova & Montrasio (1991); Roscoe & Schofield (1957); Shen et al. (2017); Shield (1955); Si (2015,
TetGen); Taiebat & Carter (2010); Tan (1990); Terzaghi (1943); Vesić (1973).

Background in these notes (Green's strip footing envelope and point A, the rigid-disc stiffnesses, the bound theorems,
$J_2$ and Tresca) follows the guide's background boxes [G pp. 107–113] and standard soil mechanics and plasticity texts;
Green, A. P. (1954) is the source of the strip footing solution as the guide gives it.

Primary sources: Suryasentana, S. K. (2018), DPhil thesis, University of Oxford; *Two Offshore Foundation Theses, Fully
Explained* (study guide), Part I Chapter 7, pp. 105–117.
