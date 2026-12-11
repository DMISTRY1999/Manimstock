# Part I, Chapter 3 — Linear elastic soil: oxCaisson-LE

*Lecture notes to read alongside the video "Part I, Chapter 3: Linear elastic soil, oxCaisson-LE"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 3.7]**, **[S18 Def. 3.1]**, **[S18 Table 3.3]**, **[S18 Fig. 3.5]**, **[S18 §3.3]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, definition, table, figure or section *as numbered in the thesis*. |
| **[G p. 58]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 58, where the item is explained. |
| **[cited in S18, via G p. 54]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation or check written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A worked example with assumed numbers that only shows how a formula behaves. |

**About thesis page numbers.** The guide gives the thesis's equation, definition, table, figure and section
numbers, but not the printed thesis page of each item. So every item below is cited by its thesis number
together with the **guide page** that explains it; the original thesis page was not available when these
notes were written. If you have the thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** Capital $K$ is a *global* stiffness of the whole caisson, measured at the reference point RP
(the centre of the underside of the lid); lower-case $k$ is a *local* spring of one slice [G p. 51].
Superscripts "skirt" and "base" tell the two kinds of local spring apart. $z$ points down, $x = L/D$ is the
skirt length ratio, $\nu$ is Poisson's ratio and $G$ is the shear modulus.

The numerical formulas of this chapter (Eqs 3.11–3.25) are coded once in
[`part1/ch03/ch03_common.py`](../part1/ch03/ch03_common.py) (functions `h1`, `h2`, `h3`, `skirt_springs`,
`base_springs`, `global_stiffness`). Every "worked here" number below was re-computed with that code.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Read the $6\times6$ elastic stiffness matrix of a rigid caisson (Eq. 3.1), including its zeros, its signs and
   why the coupling $K_C$ is negative.
2. Show how local skirt and base springs add up to the six global stiffnesses (Eqs 3.4–3.9).
3. Explain how the thesis measures the springs directly from 3D finite element (3DFE) analyses, and why the
   change of variables of Eq. 3.10 is needed.
4. Use the fitted formulas (Eqs 3.11–3.25) to compute springs and global stiffness by hand.
5. Explain, with an energy argument, why $K_{CH}$ must equal $K_{CM}$, and how Eqs 3.26–3.29 enforce it.
6. Explain why back-calculated springs can be misleading (Eq. 3.30).

**The chapter in one paragraph.** Chapter 2 built the skeleton of oxCaisson: a rigid line of slices held by
soil springs. Chapter 3 supplies the springs for the simplest soil, homogeneous linear elastic soil. The thesis
runs 3DFE analyses of a rigid suction caisson, measures the soil reactions on the skirt and under the base
directly from the contact forces, converts them into local springs, and fits simple formulas to them. The
calibrated model, oxCaisson-LE, reproduces the 3DFE global stiffness to within a few percent in under a second,
where the 3DFE runs took 36 hours [G pp. 50, 64]. Along the way the chapter uncovers a limit of the Winkler
idea (the local coupling springs are not symmetric), fixes it with an energy argument, and warns against
back-calculated springs [G pp. 61–64].

---

## 0. Introduction and roadmap (video scene 0)

The chapter answers six questions in order: what the whole caisson does (Eq. 3.1); how the local springs add
up (Eqs 3.2–3.9); how the springs are measured (3DFE and Eq. 3.10); which formula fits each spring
(Eqs 3.11–3.25); why the two couplings must match (Eqs 3.26–3.29); and why one should not simply fit the global
answer (Eq. 3.30) [G p. 50]. The roadmap table in the video is our own arrangement of these items.

**Why start with linear elastic soil?** At the small strains of everyday operation (for example the vibrations
of a wind turbine) soil behaves nearly elastically, and the elastic stiffness sets the natural frequency of the
structure. Elastic soil is also the only case with closed-form surface solutions to anchor the formulas
(Table 3.3), and the springs found here become the starting stiffness of the non-linear models of later
chapters (Background, added; the guide introduces the non-linear springs in Chapter 6 [G p. 25]).

---

## 1. The global stiffness matrix: Definition 3.1 and Eq. 3.1 (scene 1)

**Definition 3.1 (stiffness coefficient).** A stiffness coefficient is a load, or a load per unit length,
divided by a displacement, which may be a translation or a rotation [S18 Def. 3.1; G p. 50]. For example,
$K_V$ is the global vertical force divided by the global vertical movement of the caisson, and
$k_v^{\text{skirt}}$ is the vertical skirt reaction (a force per metre of skirt) divided by the vertical
movement of that skirt slice. In the Winkler literature the stiffness of a skirt reaction is also called the
modulus of subgrade reaction, the subgrade modulus or the Winkler modulus [G p. 50].

**Units.** $K_V$ is a force per length (kN/m). A skirt coefficient is a reaction per metre of skirt divided by a
displacement, (kN/m)/m = kN/m², the unit of a modulus. A base coefficient has the same unit as $K_V$. So the
fitted formulas normalise each skirt spring with **one power of $D$ fewer** than the matching base spring:
$k_v^{\text{skirt}}/G$ but $k_v^{\text{base}}/GD$ [G p. 51].

**Eq. 3.1.** For a rigid caisson in linear elastic soil the loads at RP follow from the displacements of RP
through a known stiffness matrix (Doherty et al. 2005, cited in S18 via G p. 51):

$$
\vec P=\mathbf K_e\vec S,\qquad
\mathbf K_e=\begin{bmatrix}
K_H&0&0&0&-K_{CH}&0\\
0&K_H&0&K_{CH}&0&0\\
0&0&K_V&0&0&0\\
0&K_{CM}&0&K_M&0&0\\
-K_{CM}&0&0&0&K_M&0\\
0&0&0&0&0&K_Q
\end{bmatrix}
\qquad\text{[S18 Eq. 3.1; G p. 51]}
$$

with $\vec P=[H_x,H_y,V,M_x,M_y,Q]^\top$ and $\vec S=[S_x,S_y,S_z,\Theta_x,\Theta_y,\Theta_z]^\top$. $K_V$ is the
vertical stiffness (kN/m), $K_Q$ the torsional stiffness (kNm/rad), $K_H$ the lateral stiffness (kN/m),
$K_M$ the rocking stiffness (kNm/rad), and $K_{CH}$, $K_{CM}$ the H- and M-coupling stiffnesses (kN/rad, the
same as kNm/m) [G p. 51]. Row by row:

$$H_x=K_HS_x-K_{CH}\Theta_y,\quad H_y=K_HS_y+K_{CH}\Theta_x,\quad V=K_VS_z,$$
$$M_x=K_{CM}S_y+K_M\Theta_x,\quad M_y=-K_{CM}S_x+K_M\Theta_y,\quad Q=K_Q\Theta_z\qquad\text{[G p. 51]}$$

In words: pushing the caisson down only makes it settle, and twisting it only makes it twist; but pushing it
sideways also tilts it, and tilting it also pushes it sideways. The reason is that RP sits at the lid, while the
soil that resists a sideways push lies lower down, along the skirt and under the base [G p. 51].

**Why so many zeros?** A circular caisson in soil that is the same in every horizontal direction is axially
symmetric. A vertical push cannot produce a sideways force or a tilt, since no horizontal direction is
preferred, and a twist produces only a torque. Lateral and rocking modes are linked only in matching pairs:
a slide along $x$ with a rotation about $y$, and a slide along $y$ with a rotation about $x$, and the two pairs
share the same values [G p. 51].

**Why the signs differ.** From Eq. 2.3 a slice at depth $z$ moves by $s_x=S_x+z\Theta_y$ and
$s_y=S_y-z\Theta_x$. A positive $\Theta_y$ moves the deeper slices in $+x$, like a positive $S_x$, but a
positive $\Theta_x$ moves them in $-y$. That is why the coupling carries a minus sign in the $H_x$ and $M_y$
rows and a plus sign in the $H_y$ and $M_x$ rows [G pp. 51–52].

For elastic soil the two couplings are equal, $K_{CH}=K_{CM}=K_C$, because a strain energy exists and the matrix
must be symmetric (Section 15 below) [G p. 52].

**Why $K_C$ is negative (worked here).** In Table 3.2, $K_C/GD^2\approx-1.6$. Push RP in $+x$ while holding the
caisson upright. The soil pushes back in $-x$ below RP, which would rotate the caisson so that its top moves
further than its bottom, a negative $\Theta_y$. To stop that rotation a positive $M_y$ must be applied, and
$M_y=-K_{CM}S_x>0$ for $S_x>0$ needs $K_{CM}<0$. The sign is a consequence of placing RP at the lid, above the
centre of the soil resistance [G p. 52].

---

## 2. A worked example of the coupling (scene 2)

**Illustration** (Table 3.2 values with an assumed size and soil) [G p. 52]. Take $L/D=0.5$, $\nu=0.2$,
$D=10$ m and $G=10$ MPa, so $GD=100{,}000$ kN/m. Then $K_H=4.66\,GD=466{,}000$ kN/m,
$K_M=2.14\,GD^3=21.4\times10^6$ kNm/rad and $K_C=-1.63\,GD^2=-1.63\times10^6$ kN/rad. Apply $H_x=1000$ kN with
no moment. Rows 1 and 5 of Eq. 3.1 give two equations:

$$1000=K_HS_x-K_C\Theta_y,\qquad 0=-K_CS_x+K_M\Theta_y\ \Rightarrow\ \Theta_y=\frac{K_C}{K_M}S_x .$$

Substituting, $S_x=\dfrac{1000}{K_H-K_C^2/K_M}=2.93$ mm and $\Theta_y=-2.23\times10^{-4}$ rad [G p. 52]
(our Python check: 2.925 mm and $-2.228\times10^{-4}$ rad). Without the coupling, $S_x=H_x/K_H=2.15$ mm, so
the coupling adds about **36%** to the horizontal movement under a pure horizontal load. The negative rotation
means the tip, at $z=5$ m, moves less: $s_x=2.93-5\times0.223=1.81$ mm [G p. 52]. The caisson "leans": its top
slides more than its tip.

---

## 3. Local springs: Eqs 3.2–3.3 (scene 3)

Each slice gets its own stiffness matrix. The skirt and base reactions are linear in the slice displacements:

$$\vec p^{\,\text{skirt}}=\mathbf k^{\text{skirt}}\vec s\quad(3.2),\qquad
\vec p^{\,\text{base}}=\mathbf k^{\text{base}}\vec s^{\,\text{base}}\quad(3.3)\qquad\text{[S18 Eqs 3.2–3.3; G p. 52]}$$

The local matrices have the same pattern as $\mathbf K_e$, with lower-case coefficients
$k_h,k_v,k_q,k_m,k_{ch},k_{cm}$ in place of $K_H,K_V,K_Q,K_M,K_{CH},K_{CM}$ [G p. 52]. Skirt reactions are per
metre of skirt at depth $z$; base reactions are concentrated, at the skirt tip $z=L$ [G p. 53].

What each spring measures [G p. 53]:

- $k_v$: the vertical shear on the outer skirt (or the bearing pressure under the base) per unit vertical movement.
- $k_q$: the circumferential shear around the skirt (or under the base), times its lever arm, per unit twist.
- $k_h$: the sideways push and side shear per unit horizontal slide.
- $k_m$: the moment per unit tilt. On the skirt it comes from vertical shear acting up on one side and down on
  the other (Eq. 2.1); on the base, from bearing pressure rising on one side and falling on the other.
- $k_{ch}$: the horizontal reaction produced when the slice **tilts without sliding**.
- $k_{cm}$: the moment reaction produced when the slice **slides without tilting**.

**Background (from the guide, not the thesis): why local coupling springs can exist.** The soil does not know it
has been cut into slices. A tilting slice drags the soil up on one side and down on the other, and in a continuum
that also produces some sideways stress on the skirt; a sliding slice shears the soil and produces vertical
stresses of opposite sign on its leading and trailing faces, which add up to a moment. The local coupling springs
package these cross effects; the earlier caisson Winkler models left them out [G p. 53].

---

## 4. Summing up the springs: Eqs 3.4–3.9 (scene 4)

Eq. 2.14 gives the global stiffness of a rigid caisson as
$\mathbf K=\mathbf J_{\text{base}}^\top\mathbf k^{\text{base}}\mathbf J_{\text{base}}+\int_0^L\mathbf J^\top\mathbf k^{\text{skirt}}\mathbf J\,dz$.
Matching it term by term with $\mathbf K_e$ gives [S18 Eqs 3.4–3.9; G p. 53]:

$$K_V=\int_0^Lk_v^{\text{skirt}}dz+k_v^{\text{base}}\quad(3.4)\qquad
K_Q=\int_0^Lk_q^{\text{skirt}}dz+k_q^{\text{base}}\quad(3.5)\qquad
K_H=\int_0^Lk_h^{\text{skirt}}dz+k_h^{\text{base}}\quad(3.6)$$

$$K_M=\int_0^L\Big[\big(k^{\text{skirt}}_{ch}+k^{\text{skirt}}_h(-z)\big)(-z)+k^{\text{skirt}}_m+k^{\text{skirt}}_{cm}(-z)\Big]dz
+\big(k^{\text{base}}_{ch}+k^{\text{base}}_h(-L)\big)(-L)+k^{\text{base}}_m+k^{\text{base}}_{cm}(-L)\quad(3.7)$$

$$K_{CH}=\int_0^L\big(k^{\text{skirt}}_{ch}+k^{\text{skirt}}_h(-z)\big)dz+k^{\text{base}}_{ch}+k^{\text{base}}_h(-L)\quad(3.8)$$

$$K_{CM}=\int_0^L\big(k^{\text{skirt}}_{cm}+k^{\text{skirt}}_h(-z)\big)dz+k^{\text{base}}_{cm}+k^{\text{base}}_h(-L)\quad(3.9)$$

In Eqs 3.7–3.9 the integral covers the whole skirt expression; the base terms are added after it [G p. 54].

**In words.** Vertical, torsional and lateral stiffness are the springs added down the skirt plus the base
spring. Rocking stiffness also collects the lateral springs times their lever arm *squared* ($z^2$ down the skirt,
$L^2$ at the base), which is why deep lateral resistance matters so much for moment. The couplings collect the
lateral springs times their lever arm once, plus the local coupling springs [G p. 54].

**Derivation (worked here) [G p. 54].** Column 1 of $\mathbf J$ is $[1,0,0,0,0,0]^\top$ and column 5 is
$[z,0,0,0,1,0]^\top$, because $s_x=S_x+z\Theta_y$. Multiplying out $\mathbf J^\top\mathbf k\mathbf J$:

- the (1,1) entry is $k_h$, which gives Eq. 3.6;
- the (5,5) entry is $k_hz^2-(k_{ch}+k_{cm})z+k_m$, the integrand of Eq. 3.7 written compactly;
- the (1,5) entry is $k_hz-k_{ch}$ and the (5,1) entry is $k_hz-k_{cm}$; since $\mathbf K_e$ holds $-K_{CH}$
  and $-K_{CM}$ there, Eqs 3.8 and 3.9 follow. The base terms are the same with $z$ replaced by $L$.

Two things to notice [G p. 54]. First, $K_M$ depends on the coupling springs only through the sum
$k_{ch}+k_{cm}$; this is why the symmetry fix of Section 15 leaves $K_M$ unchanged. Second, $K_{CH}$ and $K_{CM}$
differ only in which local coupling spring they contain.

**Constant springs.** Then $K_H=k^{\text{skirt}}_hL+k^{\text{base}}_h$, and the lateral springs contribute
$k^{\text{skirt}}_hL^3/3+k^{\text{base}}_hL^2$ to $K_M$. Because of the $L^3$, doubling the skirt length
multiplies the skirt's lateral contribution to rocking stiffness by **eight**, but only doubles its
contribution to $K_H$ [G p. 54].

---

## 5. Why a new model was needed (scene 5)

Two Winkler models already existed for caissons in elastic soil under lateral and moment load: Gerolymos &
Gazetas (2006c) and Varun et al. (2009) [cited in S18, via G p. 54]. Like the PISA method for monopiles
(Byrne et al. 2015, 2017), each has two distributed reactions along the length (a lateral force and a moment)
and two concentrated reactions at the base (a shear force and a moment). PISA computes its reactions directly
from 3DFE local soil stresses; Gerolymos & Gazetas back-calculated theirs from published global stiffness
solutions (Gazetas 1991), and Varun et al. back-calculated theirs from 3DFE global stiffness [G p. 54].

Three limitations of the existing caisson models [G p. 54]:

1. They were calibrated for **solid caissons without skirts**, so the deformable soil plug is missing.
2. They are **incomplete**: lateral and moment loads only, not all six degrees of freedom.
3. Their reactions are **not the true soil reactions** but "equivalent" springs back-calculated to hit a target
   global behaviour; such values can change a lot with the model's assumptions.

**Why back-calculation is not unique (worked here) [G p. 55].** If only $K_H$ is known and the model has a
constant skirt spring and a base spring, Eq. 3.6 gives one equation, $K_H=k_h^{\text{skirt}}L+k_h^{\text{base}}$,
for two unknowns. Every pair on that line, from "all skirt" to "all base", reproduces $K_H$ exactly. The video
animates this line.

**The method of the chapter** [G p. 55]: (1) run 3DFE analyses under 6DoF loading in linear elastic soil;
(2) compute the soil reactions directly from the local soil stresses; (3) derive formulas for the reactions,
giving oxCaisson-LE; (4) compare its predictions with 3DFE.

---

## 6. The 3DFE model (scene 6)

A fully rigid suction caisson in homogeneous linear elastic soil [S18 §3.2, Fig. 3.1; G p. 55]:

| Item | Choice [G p. 55] |
|---|---|
| Diameter | $D=1$ (unit length) |
| Skirt length | $L/D=0$, 0.125, 0.25, 0.5, 1, 2 ($L/D=0$ is a circular surface foundation) |
| Skirt thickness | $d_{\text{skirt}}/D=0.001$, 0.005, 0.01 (rigid caisson, so this tests geometry, not skirt stiffness) |
| Mesh | domain 100 $D$ wide and 100 $D$ deep; mesh fineness from convergence studies [S18 §3.2.1] |
| Soil | weightless, homogeneous, isotropic, linear elastic; $E=100$ MPa; $\nu=0$, 0.1, 0.2, 0.3, 0.4, 0.49 [S18 §3.2.2] |
| Elements | C3D8 linear bricks, hybrid C3D8H for $\nu=0.49$; C3D20(H) gave insignificant differences |
| Caisson | rigid body constraint with reference point at RP; tie constraints at the interface (no separation) |
| Boundaries | all displacements fixed at the bottom; radial displacements fixed on the side [S18 §3.2.3] |

**Background (from the guide, not the thesis): why these choices make sense [G p. 55].** In linear elasticity,
self-weight only adds an initial stress and does not change stiffness, and every stiffness scales with
$G=E/(2(1+\nu))$, so neither the weight nor the value of $E$ matters. Elastic displacements decay slowly with
distance, so the boundaries must be far away. Ordinary bricks "lock" (become artificially stiff) as $\nu\to0.5$;
hybrid elements carry the pressure as a separate unknown and avoid this. Tie constraints make the interface fully
rough and able to carry tension.

**Table 3.1: four displacement modes** [S18 Table 3.1; G pp. 55–56]. Rigid axial translation ($S_z/D=u_0$),
rigid lateral translation ($S_y/D=u_0$), rigid rotation ($\Theta_x=u_0$) and rigid torsion ($\Theta_z=u_0$),
with $u_0=0.1$; any non-zero $u_0$ works in linear elastic soil. Four runs suffice: the axial and torsion
modes give everything vertical and torsional; a slide along $y$ gives a force and a moment about $x$, and a
rotation about $x$ gives a moment and a force, together giving $K_H$, $K_M$ and both couplings; the $x$-pair is
the mirror image; and because the response is linear, dividing by $u_0$ removes it [G p. 56].

---

## 7. Validation against Doherty et al. (2005) (scene 7)

For $L/D=0.5$ and $d_{\text{skirt}}/D=0.005$, in compressible ($\nu=0.2$) and nearly incompressible
($\nu=0.49$) soil [S18 §3.2.4, Table 3.2; G p. 56]:

| Stiffness | $\nu$ | Doherty et al. (2005) | 3DFE | Deviation (%) |
|---|---|---|---|---|
| $K_V/GD$ | 0.2 | 3.88 | 3.94 | 1.81 |
| $K_Q/GD^3$ | 0.2 | 2.43 | 2.45 | 0.82 |
| $K_H/GD$ | 0.2 | 4.55 | 4.66 | 2.42 |
| $K_M/GD^3$ | 0.2 | 2.10 | 2.14 | 1.90 |
| $K_C/GD^2$ | 0.2 | −1.58 | −1.63 | 3.16 |
| $K_V/GD$ | 0.49 | 5.39 | 5.43 | 0.74 |
| $K_Q/GD^3$ | 0.49 | 2.43 | 2.45 | 0.82 |
| $K_H/GD$ | 0.49 | 5.45 | 5.56 | 2.02 |
| $K_M/GD^3$ | 0.49 | 2.50 | 2.42 | 3.20 |
| $K_C/GD^2$ | 0.49 | −1.73 | −1.73 | 0.00 |

The deviation is the difference divided by the Doherty et al. value, e.g. $(2.14-2.10)/2.10=1.90\%$. The largest
deviation is 3.2% [G p. 56].

**Note (checked in the guide).** All deviations follow from the rounded values except the first:
$(3.94-3.88)/3.88=1.55\%$, not 1.81%, presumably because unrounded stiffnesses were used [G p. 56].

**Two patterns (background reasoning in the guide, not from the thesis) [G p. 56].** $K_Q$ is the same for both
$\nu$, because twisting shears the soil without changing its volume, so only $G$ matters. $K_V$ rises from 3.94 to
5.43 $GD$ as $\nu$ goes from 0.2 to 0.49, because nearly incompressible soil cannot squeeze out of the way.

---

## 8. Getting the springs out of 3DFE: Eq. 3.10 (scene 8)

**Reactions from contact forces** [S18 §3.2.5, Fig. 3.2; G pp. 56–57]. The soil reactions are built from the
contact nodal forces on the interface between caisson and soil. The soil plug counts as part of the caisson, so
the plug's response appears in the base reaction, not the skirt reaction.

- Skirt reactions come from the soil elements touching the outer skirt: one "ring" of elements at each depth.
- Base reactions come from the elements directly below the caisson, so they include the soil under the skirt tip
  and under the plug.
- The traction in each element is its total contact force divided by its contact area (a constant stress per
  element, exact for first-order elements); the reactions then follow from Eqs 2.1–2.2 [G p. 57].

**Eq. 3.10.** Each run imposes a global displacement $\vec S$, so dividing the reactions by $u_0$ gives
$\partial\vec p/\partial\vec S$, but the local springs are the entries of $\partial\vec p/\partial\vec s$. The
chain rule with $\vec s=\mathbf J\vec S$ converts one into the other [S18 §3.2.6, Eq. 3.10; G p. 57]:

$$\frac{\partial\vec p}{\partial\vec S}=\frac{\partial\vec p}{\partial\vec s}\frac{\partial\vec s}{\partial\vec S}
=\frac{\partial\vec p}{\partial\vec s}\mathbf J\quad\therefore\quad
\frac{\partial\vec p}{\partial\vec s}=\frac{\partial\vec p}{\partial\vec S}\mathbf J^{-1}\qquad(3.10)$$

with $\mathbf J$ evaluated at the depth of the slice ($z=L$ for the base).

**Why it is needed (worked here) [G p. 57].** In the rotation mode ($\Theta_x=u_0$) a slice at depth $z$ also
slides, $s_y=-zu_0$. Its measured horizontal reaction is therefore $h_y=k_hs_y+k_{ch}\theta_x=(k_{ch}-k_hz)u_0$,
a mixture of two springs. The lateral mode gives $h_y/u_0=k_h$ and $m_x/u_0=k_{cm}$ directly, and adding $zk_h$
back to the rotation result isolates $k_{ch}$. Multiplying by $\mathbf J^{-1}$ does this bookkeeping for all six
components at once. The inverse always exists: it is $\mathbf J$ with $z$ replaced by $-z$ (undoing a shift by
$z$ is a shift by $-z$).

---

## 9. What the 3DFE results show (scene 9)

Results are normalised by $G$, with $D$ as the length scale [S18 §3.3; G p. 57].

- **Skirt thickness barely matters** [S18 §3.3.1, Fig. 3.3]. Compared with $d/D=0.005$, the global stiffness of the
  other thicknesses differs by at most **0.81%**; the effect on skirt reactions is negligible and on base reactions
  marginal. The 0.005 results are used for $0.001\le d/D\le0.01$, the range of most operational caissons [G p. 57].
- **Local coupling springs exist** [S18 §3.3.2, Fig. 3.4]: $k_{ch}$ and $k_{cm}$ of skirt and base are clearly
  non-zero for $L/D=0.5$, 1 and 2; the earlier models ignored them [G p. 57].
- **Idealisation** [S18 §3.3.3, Fig. 3.5]. Each skirt spring is taken as constant with depth, equal to its average,
  except $k^{\text{skirt}}_{ch}$, which varies linearly: $k^{\text{skirt}}_{ch}/GD=A(z/L)+B$. The constant version
  over-estimates the true springs near the surface and under-estimates them deeper down; the stiffness also jumps
  at the skirt tip, where stress concentrates. The over- and under-estimates cancel when integrated, but only for a
  homogeneous elastic half-space [G p. 58].
- $k^{\text{skirt}}_{ch}$ needs the linear form because a constant one under-predicts $K_M$ through Eq. 3.7; and
  Fig. 3.5e,f show $k_{ch}^{\text{skirt}}\ne k_{cm}^{\text{skirt}}$ locally even though $K_{CH}=K_{CM}$ globally
  [G p. 58].
- **Trends** [S18 §3.3.4, Figs 3.6–3.7]: the size of every local spring falls, then levels off, as $L/D$ grows.
  Most rise with $\nu$; $k^{\text{skirt}}_q$ does not depend on $\nu$ [G p. 58].

**Worked example (worked here, using Eq. 3.15) [G p. 58].** For $L/D=1$ and $\nu=0.2$ the fit gives
$A\approx-13.3$ and $B\approx7.05$, so $k^{\text{skirt}}_{ch}/GD$ runs from $+7.05$ at the top to $-6.24$ at the tip,
averaging only $+0.41$. In Eq. 3.7 it enters as $-k_{ch}z$, weighted by depth. With $L=D$ the linear profile
contributes $-\int_0^1(A\zeta+B)\zeta\,d\zeta=-(A/3+B/2)\approx+0.90$ to $K_M/GD^3$, while its constant average
contributes only $-0.41/2\approx-0.20$. Replacing the profile by its average would lose about $1.1\,GD^3$ of
rocking stiffness. The video shows this as a schematic (not the thesis figure).

---

## 10. Function approximation: Definition 3.2 and Eq. 3.11 (scene 10)

**Definition 3.2 (function approximation).** Function approximation selects a function $\hat h$ that closely
matches the output of a target function $h$ whose formula is usually unknown but which has generated a finite set
of known data points; regression then identifies $\hat h$, called an "approximating function"
[S18 Def. 3.2; G p. 58]. Here the target is each local spring as a function of $L/D$ and $\nu$, and the 3DFE
springs of Figs 3.6–3.7 are the training data. Selecting a form and then learning its coefficients is
"parametric model learning" (Russell & Norvig 2005, cited in S18 via G p. 58). Simple forms are preferred to
minimise **overfitting** (background: an overfitted formula follows the quirks of its training points so closely
that it behaves badly between or beyond them) [G p. 58]. The degree-5 polynomial in the video is our own
illustration of overfitting, not from the thesis.

**Eq. 3.11.** One form fits all six skirt springs:

$$\hat h_1(a_1,\dots,a_6)=(a_1+a_2\nu)\left(1-\frac{(a_3+a_4\nu)\,\frac LD}{(a_5+a_6\nu)\,\frac LD+1}\right)
\qquad\text{[S18 Eq. 3.11; G p. 58]}$$

**Why this shape fits (worked here) [G p. 58].** At $L/D=0$ the bracket is 1, so $\hat h_1=a_1+a_2\nu$. As $L/D$
grows the fraction tends to $b/c$ with $b=a_3+a_4\nu$, $c=a_5+a_6\nu$, so the function levels off at
$(a_1+a_2\nu)(1-b/c)$: the "fall, then plateau" trend. Writing $x=L/D$, the drop at $x$ is the full drop times
$cx/(cx+1)$, so **half the change has happened by $L/D=1/c$**. Each group is linear in $\nu$, the simplest way to
let a spring rise with $\nu$; setting $a_2=a_4=a_6=0$ removes the $\nu$ dependence. The video animates $c$ to show
this.

---

## 11. The skirt springs: Eqs 3.12–3.17 (scene 11)

Least squares (LS) regression picks the constants that minimise the sum of squared differences between formula
and data [S18 Eqs 3.12–3.17; G p. 59]:

$$\frac{k_v^{\text{skirt}}}{G}=\hat h_1(10.8,14.4,4.2,5.2,5,5.8)\quad(3.12)\qquad
\frac{k_q^{\text{skirt}}}{GD^2}=\hat h_1(10.7,0,10.4,0,14.9,0)\quad(3.13)$$

$$\frac{k_h^{\text{skirt}}}{G}=\hat h_1(23.3,7.6,10.5,-8.9,12.2,-10.5)\quad(3.14)$$

$$\frac{k_{ch}^{\text{skirt}}}{GD}=\hat h_1(-170,-20,360,-470,387,-500)\frac zL+\hat h_1(51,-8.7,71,-80.4,80.5,-87)\quad(3.15)$$

$$\frac{k_m^{\text{skirt}}}{GD^2}=\hat h_1(3.8,1.6,9.55,-3,13.4,-6.8)\quad(3.16)\qquad
\frac{k_{cm}^{\text{skirt}}}{GD}=\hat h_1(-2.4,8.8,21,-27.4,21,-26.5)\quad(3.17)$$

In Eq. 3.15 the first $\hat h_1$ is the slope $A$ and the second the intercept $B$ of the linear profile. In
Eq. 3.13 all the $\nu$ coefficients are zero, building in that $k^{\text{skirt}}_q$ does not depend on $\nu$.
Thesis Fig. 3.6 shows the formulas match the 3DFE springs closely [G p. 59].

**Worked example (worked here) [G p. 59].** For $k_v^{\text{skirt}}$ at $\nu=0.2$: $a_1+a_2\nu=13.68$,
$b=5.24$, $c=6.16$. At $L/D=0.5$, $k_v^{\text{skirt}}/G=13.68\times(1-2.62/4.08)=4.90$. The plateau is
$13.68\times(1-5.24/6.16)=2.04$, and half the drop has happened by $L/D=1/6.16\approx0.16$. With $G=10$ MPa,
$k_v^{\text{skirt}}\approx49$ MPa: each metre of skirt resists about 49 kN per millimetre of settlement. The video
also plots $k_h$, $k_v$, $k_q$ and $k_m$ against $L/D$ at $\nu=0.2$, drawn from Eqs 3.12–3.16 with our code.

---

## 12. The base springs: Eqs 3.18–3.25 and Table 3.3 (scene 12)

Two forms are used [S18 Eqs 3.18–3.19; G p. 59]:

$$\hat h_2(k_0,a_1,\dots,a_4)=k_0\left(1-\frac{(a_1+a_2\nu)\frac LD}{(a_3+a_4\nu)\frac LD+1}\right)\quad(3.18)
\qquad
\hat h_3(k_0,a_1,a_2,a_3)=k_0+\left(a_1+\frac{a_2}{1-\nu}\right)\left(1-\frac1{a_3\frac LD+1}\right)\quad(3.19)$$

where $k_0$ is the stiffness of a rough, rigid, circular surface foundation on a homogeneous elastic half-space.
Both give exactly $k_0$ at $L/D=0$, so a caisson with no skirt reproduces the classical surface solutions.
$\hat h_2$ scales $k_0$ by a factor that falls and levels off; $\hat h_3$ adds a change that grows from zero to
$a_1+a_2/(1-\nu)$, half of it by $L/D=1/a_3$. An additive form suits the coupling and rocking springs, whose change
need not be proportional to $k_0$ (the coupling $k_0$ is small); its $1/(1-\nu)$ term mirrors the surface solutions
for $K_M$ and $K_C$ (worked-here interpretation) [G p. 59].

**Table 3.3: $k_0$ values** [S18 Table 3.3; G p. 60]. Most are summarised in Poulos & Davis (1974); all are for a
rough footing except $K_M$ (smooth).

| Stiffness | $k_0$ formula | Source | Value at $\nu=0.2$ (our calc.) |
|---|---|---|---|
| $K_V/GD$ | $2\ln(3-4\nu)/(1-2\nu)$ | Spence (1968) | 2.63 |
| $K_H/GD$ | $4/(2-\nu)$ | Mindlin (1949) | 2.22 |
| $K_M/GD^3$ | $1/(3(1-\nu))$ | Borowicka (1943) | 0.417 |
| $K_Q/GD^3$ | $2/3$ | Reissner (1944) | 0.667 |
| $K_C/GD^2$ | $0.185/(1-\nu)-0.37$ | 3DFE results (this study) | −0.139 |

**Background check (worked here) [G p. 60].** As $\nu\to0.5$ Spence's $K_V/GD$ tends to 4 (by L'Hôpital's rule,
$-8/-2$), equal to the smooth-punch value $2/(1-\nu)$: incompressible soil has no tendency to slip radially under the
footing, so roughness stops mattering. The fitted coupling is $-0.185\,GD^2$ at $\nu=0$ and zero at $\nu=0.5$.

The fitted base springs [S18 Eqs 3.20–3.25; G p. 60]:

$$\frac{k_v^{\text{base}}}{GD}=\hat h_2\!\left(\tfrac{2\ln(3-4\nu)}{1-2\nu},5,-5.5,9,-9.5\right)\ (3.20)\qquad
\frac{k_q^{\text{base}}}{GD^3}=\hat h_2\!\left(\tfrac23,12.2,0,28.2,0\right)\ (3.21)$$

$$\frac{k_h^{\text{base}}}{GD}=\hat h_2\!\left(\tfrac4{2-\nu},5.3,6.7,9.6,8.4\right)\ (3.22)\qquad
\frac{k_{ch}^{\text{base}}}{GD^2}=\hat h_3\!\left(\tfrac{0.185}{1-\nu}-0.37,-0.9,-0.02,2.7\right)\ (3.23)$$

$$\frac{k_m^{\text{base}}}{GD^3}=\hat h_3\!\left(\tfrac1{3(1-\nu)},0.01,-0.15,12\right)\ (3.24)\qquad
\frac{k_{cm}^{\text{base}}}{GD^2}=\hat h_3\!\left(\tfrac{0.185}{1-\nu}-0.37,0.52,-0.314,25.7\right)\ (3.25)$$

They agree well with 3DFE (Fig. 3.7). Eqs 3.12–3.17 and 3.20–3.25 together complete oxCaisson-LE [G p. 60].

---

## 13. oxCaisson-LE by hand (scene 13)

**Worked example (worked here) [G p. 60]** for $L/D=0.5$, $\nu=0.2$, the case of Table 3.2:

- Eq. 3.12: $k_v^{\text{skirt}}/G=4.90$. Eq. 3.20: $k_0=2\ln(2.2)/0.6=2.63$ and
  $k_v^{\text{base}}/GD=2.63\times(1-1.95/4.55)=1.50$.
- Eq. 3.4: $K_V/GD=4.90\times0.5+1.50=3.95$, against 3.94 from 3DFE.
- Eq. 3.14: $k_h^{\text{skirt}}/G=6.93$; Eq. 3.22: $k_h^{\text{base}}/GD=2.22\times0.5=1.11$; Eq. 3.6:
  $K_H/GD=3.47+1.11=4.58$, against 4.66 from 3DFE (1.8% low).
- Even this short skirt supplies about **62%** of the vertical and **76%** of the lateral stiffness.

**All six (our own calculation, not printed in the thesis).** Pushing Eqs 3.4–3.9 through with constant skirt
springs and the linear $k_{ch}^{\text{skirt}}$ (function `global_stiffness` in `ch03_common.py`):

| Stiffness | oxCaisson-LE (our calc.) | 3DFE [S18 Table 3.2] |
|---|---|---|
| $K_V/GD$ | 3.95 | 3.94 |
| $K_Q/GD^3$ | 2.45 | 2.45 |
| $K_H/GD$ | 4.58 | 4.66 |
| $K_M/GD^3$ | 2.12 | 2.14 |
| $K_{CH}/GD^2$ | −1.70 | −1.63 |
| $K_{CM}/GD^2$ | −1.48 | −1.63 |

The first four are within about 2%. The two couplings differ from each other, while 3DFE has them equal: the puzzle
that Section 15 resolves.

---

## 14. How accurate is it? Table 3.4 (scene 14)

The global stiffnesses from Eqs 3.4–3.9 were compared with 3DFE for all six $L/D$ and six $\nu$
[S18 §3.3.6, Fig. 3.8; G p. 61], using

$$PD_i=100\left(\frac{K_{\text{pred.}}(i)}{K_{\text{3DFE}}(i)}-1\right),\qquad
\text{Avg. Diff}=\frac1n\sum_{i=1}^nPD_i,\qquad
\text{RMSPE}=\sqrt{\frac1n\sum_{i=1}^nPD_i^2}\qquad\text{[G p. 61]}$$

The average difference shows bias (negative means too soft on average). The RMSPE approximates the typical size of
the error, because squaring stops opposite errors cancelling: errors of +3% and −3% have an average difference of
0 but an RMSPE of 3% [G p. 61].

| Stiffness [S18 Table 3.4] | Avg. diff (%) | RMSPE (%) |
|---|---|---|
| $K_V$ | −0.47 | 2.06 |
| $K_Q$ | 0.057 | 0.9 |
| $K_H$ | −0.37 | 2.62 |
| $K_M$ | −3.96 | 5.43 |
| $K_{CH}$ | −0.98 | 6.47 |
| $K_{CM}$ | −6.50 | 7.89 |

What the table shows [G p. 61]:

- $K_V$, $K_Q$ and $K_H$ are more accurate than $K_M$ and the couplings; on average all differences are minor.
- $K_M$ is under-predicted at $L/D=0$ because the Borowicka $k_0$ is for a **smooth** footing while 3DFE is rough;
  and at larger $L/D$ because a constant $k_h^{\text{skirt}}$ misses the large lateral reaction near the tip
  (Fig. 3.5c), which acts on a long lever arm ($z^2$ in Eq. 3.7).
- Predicted $K_{CH}\ne K_{CM}$, unlike 3DFE (Fig. 3.8e,f); the thesis calls this an unfortunate limitation.
- **Caution:** matching global stiffness in a homogeneous half-space may hide over-counting the shallow soil and
  under-counting the deep soil (Fig. 3.5). That matters for non-homogeneous soil (Chapter 4).

---

## 15. Energy forces a symmetric coupling: Eqs 3.26–3.29 (scene 15)

For an elastic material with a strain-energy potential the two coupling terms must be identical, otherwise energy
is not conserved [S18 §3.4; G p. 61].

**Why energy demands symmetry (worked here) [G p. 62].** If a strain energy $U(\vec S)$ exists, the loads are its
slopes, $P_i=\partial U/\partial S_i$, so $K_{ij}=\partial^2U/\partial S_i\partial S_j$, and the order of
differentiation does not matter: $K_{ij}=K_{ji}$. In Eq. 3.1 the (1,5) and (5,1) places hold $-K_{CH}$ and
$-K_{CM}$, so they must be equal.

**The closed loop (worked here) [G p. 62].** Drive the caisson round a loop in the $(S_x,\Theta_y)$ plane: slide by
$a$, rotate by $b$, slide back, rotate back. Using rows 1 and 5 of Eq. 3.1, the work on the four legs is

$$W_1=\tfrac12K_Ha^2,\quad W_2=-K_{CM}ab+\tfrac12K_Mb^2,\quad W_3=-\tfrac12K_Ha^2+K_{CH}ab,\quad W_4=-\tfrac12K_Mb^2$$

(the four separate leg values are our own expansion; the guide gives the total). The $K_H$ and $K_M$ terms cancel
and the net work is $(K_{CH}-K_{CM})\,ab$. An elastic body that returns to its starting point must give back exactly
the work put in, so this must vanish for every $a$ and $b$: $K_{CH}=K_{CM}$ [G p. 62].

**Where the mismatch comes from** [G p. 61]. From the local coupling springs: $k_{ch}\ne k_{cm}$ for the skirt
(Eq. 3.15 against 3.17) and the base (Eq. 3.23 against 3.25). It is not an artefact of idealising the skirt
springs: the true base reactions (Fig. 3.7e,f) also have $k^{\text{base}}_{ch}\ne k^{\text{base}}_{cm}$, except at
$L/D=0$. It exposes a limit of the Winkler assumption: defining the reactions only by the local displacements gives
relationships that do not respect energy [G p. 62]. (Background interpretation in the guide, not from the thesis: in
a continuum each slice is also pushed by its neighbours' movement; springs measured in rigid-body modes absorb
those effects, so nothing forces each local matrix to be symmetric [G p. 62].)

**The fix.** To guarantee symmetry in any soil profile, including one where $G$ varies with depth, the model uses
one symmetric coupling spring each for skirt and base, the average of the two measured ones
[S18 Eqs 3.26–3.29; G p. 62]:

$$k_c^{\text{skirt}}=0.5\big(k_{ch}^{\text{skirt}}+k_{cm}^{\text{skirt}}\big)\quad(3.28),\qquad
k_c^{\text{base}}=0.5\big(k_{ch}^{\text{base}}+k_{cm}^{\text{base}}\big)\quad(3.29)$$

$$K_M=\int_0^L\Big[k_h^{\text{skirt}}z^2+k_m^{\text{skirt}}-2k_c^{\text{skirt}}z\Big]dz+k_h^{\text{base}}L^2+k_m^{\text{base}}-2k_c^{\text{base}}L\quad(3.26)$$

$$K_C=K_{CH}=K_{CM}=\int_0^L\big(k_c^{\text{skirt}}-k_h^{\text{skirt}}z\big)dz+k_c^{\text{base}}-k_h^{\text{base}}L\quad(3.27)$$

(Eqs 3.26–3.27 are written here with the signs multiplied out; the thesis form keeps the $(-z)$ factors
[G p. 62].) $k_c^{\text{skirt}}$ is normalised by $GD$ and $k_c^{\text{base}}$ by $GD^2$. Thesis Fig. 3.9 plots them;
comparing it with Figs 3.6e,f and 3.7e,f shows that $k_{ch}$ dominates both averages [G p. 62].

**What changes and what does not** [G p. 62]. $K_M$ is unchanged, because it depends on the coupling springs only
through their sum, and $2k_c=k_{ch}+k_{cm}$. $K_C$ becomes the average of the old $K_{CH}$ and $K_{CM}$, because
Eqs 3.8 and 3.9 differ only in their coupling spring. The result matches 3DFE better (Fig. 3.10).

**Quick check (worked here) [G p. 62].** Since the 3DFE values of $K_{CH}$ and $K_{CM}$ are equal, the new percentage
difference at every point is the mean of the old two, so the new average difference is
$(-0.98-6.50)/2=-3.74\%$, exactly the value in Table 3.5. The RMSPE (5.49%) is lower than both old values because
the two old errors partly cancel. **Our own numbers** for $L/D=0.5$, $\nu=0.2$: $K_C=\tfrac12(-1.70-1.48)\approx-1.59$
against $-1.63$ from 3DFE, about 2% low.

---

## 16. Comparison with earlier models: Table 3.5 (scene 16)

Earlier models are shown only for their calibrated range, $L/D\ge0.5$; for the symmetric models $K_C=K_{CH}=K_{CM}$
[S18 §3.4.1, Fig. 3.10, Table 3.5; G p. 63].

| Prediction ÷ 3DFE [S18 Table 3.5] | Avg. diff (%) | RMSPE (%) |
|---|---|---|
| $K_{CH}$, oxCaisson-LE (asymm) | −0.98 | 6.47 |
| $K_{CM}$, oxCaisson-LE (asymm) | −6.50 | 7.89 |
| $K_C$, oxCaisson-LE | −3.74 | 5.49 |
| $K_C$, Gerolymos & Gazetas | 6.10 | 9.41 |
| $K_C$, Varun et al. | 1.00 | 10.77 |
| $K_H$, oxCaisson-LE | −0.37 | 2.62 |
| $K_H$, Gerolymos & Gazetas | 0.85 | 5.10 |
| $K_H$, Varun et al. | −1.28 | 8.97 |
| $K_M$, oxCaisson-LE | −3.96 | 5.43 |
| $K_M$, Gerolymos & Gazetas | 30.90 | 67.41 |
| $K_M$, Varun et al. | 7.09 | 11.43 |

Points made in the guide [G p. 63]:

- The earlier models were calibrated for solid caissons without skirts, so higher errors are expected. For $K_H$
  they are reasonable (RMSPE 5.10% and 8.97%), and Varun et al. are satisfactory for $K_M$ (11.43%).
- Gerolymos & Gazetas over-predict $K_M$ badly, especially at $L/D=0.5$ (Fig. 3.10b), because their
  $k_m^{\text{skirt}}\to\infty$ as $L/D\to0$ (Fig. 3.11b). (Our interpretation: the error is largest for the short
  skirts where real suction caissons live.)
- The springs' sensitivity to $L/D$ shrinks as $L/D$ grows, so for $L/D\gg2$ they are likely nearly independent of
  $L/D$, agreeing with the p-y design curves for long flexible monopiles, which ignore pile length (API 2002;
  DNV 2013).
- The results agree with Kraft et al. (1981), who take the base axial reaction of a long pile as half the rigid-punch
  solution. Check (worked here): the plateau factor of Eq. 3.20, $1-(5-5.5\nu)/(9-9.5\nu)$, is 0.44 to 0.47 for
  $\nu=0$ to 0.49 (our calculation: 0.444 and 0.470).
- The springs apply equally to short monopiles ($0.5\le L/D\le2$) treated as plugged open-ended piles; extra 3DFE
  analyses, not shown in the thesis, confirmed this. The lid has negligible effect on the soil outside the skirt or at
  the base, provided the soil is linear elastic and the interface cannot separate.

**Note on a figure reference (checked in the guide) [G p. 63].** The thesis cites Fig. 3.6a for the Kraft et al.
agreement, but Fig. 3.6a shows $k_v^{\text{skirt}}$; the base axial spring is in Fig. 3.7a, which is probably meant.

---

## 17. Why back-calculated springs mislead: Eq. 3.30 (scene 17)

The true $k_h^{\text{skirt}}$ and $k_m^{\text{skirt}}$ (Eqs 3.14 and 3.16, $\nu=0.2$) were compared with the
plane-strain solution of Novak et al. (1978) and with the earlier models (Fig. 3.11) [G p. 63]. Gerolymos & Gazetas
and Varun et al. back-calculated vastly different $k_m^{\text{skirt}}$ despite using the same four-spring framework;
Novak's plane-strain solution matches the true $k_m^{\text{skirt}}$ better than Varun's back-calculated value. Varun
et al. also found $k_m^{\text{skirt}}$ and $k_h^{\text{base}}$ rising with $L/D$ for $L/D\le2$ and called it a
"trench effect"; the true reactions (Figs 3.6d and 3.7c) show no such rise [G p. 64].

**Eq. 3.30.** To show the risk, $k_c^{\text{skirt}}$ and $k_c^{\text{base}}$ are back-calculated as if only $K_M$ and
$K_C$ from 3DFE were known, with $k_c^{\text{skirt}}$ assumed constant with depth. Integrating Eqs 3.26–3.27 with
constant springs ($\int_0^Lz^2dz=L^3/3$, $\int_0^Lz\,dz=L^2/2$, $\int_0^L2k_c(-z)\,dz=-k_cL^2$) gives
[S18 Eq. 3.30; G p. 64]:

$$\begin{pmatrix}K_M-k_h^{\text{skirt}}\frac{L^3}{3}-k_m^{\text{skirt}}L-k_h^{\text{base}}L^2-k_m^{\text{base}}\\[2pt]
K_C+k_h^{\text{skirt}}\frac{L^2}{2}+k_h^{\text{base}}L\end{pmatrix}
=\begin{bmatrix}-L^2&-2L\\L&1\end{bmatrix}
\begin{pmatrix}k_c^{\text{skirt}}\\k_c^{\text{base}}\end{pmatrix}\qquad(3.30)$$

The matrix has determinant $-L^2+2L^2=L^2$, so for any skirt ($L>0$) the solution is unique (worked here) [G p. 64].

**The result** (Fig. 3.12) gives the base coupling a much larger share than the true springs do (compare Fig. 3.12b
with Fig. 3.7e,f). The back-calculated values reproduce $K_M$ and $K_C$ exactly, yet they put the coupling in the
wrong place [G p. 64]. The two spring columns in the video are a schematic of this, not the thesis figure.

**The lesson** [G p. 64]. Back-calculated springs are artificial constructs that change with the model's
assumptions; they are not obtained from the governing physics. Averaging the true local couplings (Eqs 3.28–3.29)
is not ideal, but agrees better with the true values than back-calculation (Fig. 3.9b against Figs 3.7e,f).
Getting the location of the resistance right matters as soon as the soil is layered (Chapter 4) or the skirt can
bend (Chapter 5). (Our explanation of why: in layered soil a spring placed in the wrong layer takes the wrong $G$;
for a flexible skirt, where the reaction acts changes how the skirt bends.)

---

## 18. Strengths, limits and summary (scene 18)

**Strengths and limits** [S18 §3.4.2; G p. 64]:

- **Speed with accuracy.** 3DFE took 36 hours for the 144 analyses behind Fig. 3.8 (6 skirt lengths × 6 Poisson's
  ratios × 4 displacement modes, worked here); oxCaisson-LE took under a second in total, allowing rapid design
  turnover, e.g. optimising a large foundation layout.
- **Validated only for homogeneous elastic soil.** Real profiles are usually non-homogeneous or layered;
  oxCaisson-LE can be run with such inputs, but its accuracy there is unproven, which Chapter 4 addresses.

The "why this matters" card in the video (natural frequency of a wind turbine) is our own background, not a claim
of the thesis.

## Summary (10 points) [G pp. 64–65]

1. A rigid caisson in elastic soil has a 6×6 stiffness matrix with $K_V$, $K_Q$, $K_H$, $K_M$ and the coupling
   $K_C$ (Eq. 3.1); $K_C$ is negative because RP lies above the soil resistance.
2. Each global stiffness is the skirt springs integrated down the skirt plus the base spring; $K_M$ also collects
   $k_hz^2$ lever-arm terms (Eqs 3.4–3.9).
3. The 3DFE model (rigid caisson, 100 $D$ domain, $L/D=0$–2, $\nu=0$–0.49, four modes) agrees with Doherty et al.
   (2005) within 3.2%.
4. Springs come from contact nodal forces, ring by ring, converted from global to local displacements with
   $\mathbf J^{-1}$ (Eq. 3.10).
5. Skirt thickness changes global stiffness by at most 0.81%; local coupling springs exist; springs are idealised as
   constant with depth except a linear $k_{ch}^{\text{skirt}}$, and fall then plateau with $L/D$.
6. $\hat h_1$ fits all six skirt springs; $\hat h_2$ and $\hat h_3$, anchored on surface solutions (Table 3.3), fit
   the base springs.
7. RMSPE against 3DFE: $K_V$ 2.06%, $K_Q$ 0.9%, $K_H$ 2.62%, $K_M$ 5.43%, $K_{CH}$ 6.47%, $K_{CM}$ 7.89%.
8. Energy requires $K_{CH}=K_{CM}$; averaging the local couplings (Eqs 3.28–3.29) leaves $K_M$ unchanged and gives
   $K_C$ an RMSPE of 5.49%.
9. Earlier back-calculated models do worse (Gerolymos & Gazetas $K_M$ RMSPE 67.41%) and can misplace resistance
   (Eq. 3.30; the spurious "trench effect").
10. oxCaisson-LE takes under a second against 36 hours of 3DFE, but is validated only for homogeneous soil.

## Check your understanding [G p. 65]

1. *Why does a horizontal force at RP also rotate the caisson?* RP is at the lid, while the soil resisting the push
   acts lower down, along the skirt and under the base. Force and resistance form a moment, so sliding and rocking
   are coupled through $K_C$.
2. *Why does a deep lateral spring matter more for $K_M$ than for $K_H$?* In $K_H$ each lateral spring counts once;
   in $K_M$ it is multiplied by its lever arm squared, $z^2$. For constant springs the skirt adds
   $k_h^{\text{skirt}}L^3/3$ to $K_M$.
3. *Why is the change of variables of Eq. 3.10 needed?* Each 3DFE run moves RP, giving $\partial\vec p/\partial\vec S$,
   where a slice's reaction mixes several springs (a rotation also slides the deeper slices). Multiplying by
   $\mathbf J^{-1}$ separates them into the local springs $\partial\vec p/\partial\vec s$.
4. *Why must $K_{CH}$ equal $K_{CM}$, and how is this enforced without spoiling $K_M$?* With a strain energy the
   stiffness matrix is symmetric; otherwise a closed loading cycle would create or lose work. The local couplings are
   replaced by their average, and since $K_M$ depends only on $k_{ch}+k_{cm}$, it is unchanged.
5. *What is risky about back-calculated springs?* Many spring sets reproduce the same global stiffness, so the chosen
   set depends on assumptions, not physics; such springs can misplace the resistance, as in Eq. 3.30 and Varun et
   al.'s "trench effect".

Extra check questions asked in the video (answers in the sections above): moving RP down to the depth of the
lateral resistance would make $K_C$ shrink towards zero (Section 1); which way the caisson rotates under a pure
horizontal load (Section 2); the factor 8 for doubling the skirt length (Section 4); why any non-zero $u_0$ works
(Section 6); the $K_H$ deviation of 2.42% (Section 7); the mixed reaction $k_{ch}-k_hz$ in the rotation mode
(Section 8); which skirt spring does not depend on $\nu$ ($k_q$, Section 9); the half-way point $L/D=1/c$
(Section 10); the plateau of about $2.04\,G$ (Section 11); both base forms give $k_0$ at $L/D=0$ (Section 12); the
skirt's share of about three quarters of $K_H$ (Section 13); errors of +4% and −4% give 0% and 4% (Section 14);
$K_M$ unchanged by averaging (Section 15); Gerolymos & Gazetas (Section 16); determinant $L^2$ (Section 17).

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. PDF page = printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018).
  (Cited as G with its printed page numbers; Chapter 3 is on pp. 50–65.)

**Works cited by the thesis and mentioned in these notes** (author–year as the guide gives them; full details are
in the thesis's own reference list): Doherty et al. 2005; Gerolymos & Gazetas 2006c; Varun et al. 2009; Byrne et
al. 2015, 2017; Gazetas 1991; Russell & Norvig 2005; Poulos & Davis 1974; Spence 1968; Mindlin 1949;
Borowicka 1943; Reissner 1944; Novak et al. 1978; Kraft et al. 1981; API 2002; DNV 2013.

**Background material** (strain energy and symmetry of stiffness, least squares, overfitting, L'Hôpital's rule,
volumetric locking and hybrid elements) is standard textbook content explained in the guide and written out in this
course; no textbook page numbers are given, because they could not be checked here.
