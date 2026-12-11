# Part I, Chapter 5 — Flexible caisson skirts

*Lecture notes to read alongside the video "Part I, Chapter 5: Flexible skirts"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 5.1]**, **[S18 Table 5.1]**, **[S18 Fig. 5.1]**, **[S18 §5.3]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, table, figure or section *as numbered in the thesis*. |
| **[G p. 88]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 88, where the item is explained. Chapter 5 is on guide pp. 87–90. |
| **[cited in S18, via G p. 87]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation or check written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A worked example with assumed numbers that only shows how a formula behaves. |
| **Our calculation** | A number computed for this course with the small skirt model in `ch05_common.py`. It is not printed in the thesis or the guide, and it is not the thesis's oxCaisson code. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure and section numbers, but not
the printed thesis page of each item. So every item below is cited by its thesis number together with the
**guide page** that explains it. If you have the thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** $D$ is the caisson diameter, $L$ the skirt length, $d_\text{skirt}$ (or just $d$) the skirt wall
thickness, $E_\text{skirt}$ and $\nu_\text{skirt}$ the steel's Young's modulus and Poisson's ratio, $G_R$ the soil's
reference shear modulus at depth $D/2$ (Eq. 4.27), $\nu$ the soil's Poisson's ratio and $\alpha$ the depth exponent
of the soil profile. The five global stiffnesses are written in normalised form: $K_V/G_RD$, $K_H/G_RD$,
$K_M/G_RD^3$, $K_Q/G_RD^3$ and $K_C/G_RD^2$ (vertical, horizontal, rocking, torsional and the horizontal–rocking
coupling). In the video and below, "$K_V$" etc. always mean these normalised numbers.

**About "our calculation".** The thesis does not print its flexible-caisson code, so to *show* you what a
flexible skirt does (deflected shapes, curves against $J$, the effect of moving springs) this course built a small
model in [`part1/ch05/ch05_common.py`](../part1/ch05/ch05_common.py): Timoshenko beam elements for the skirt, the
Chapter 3 skirt and base springs for uniform soil, and a rigid lid. It reproduces thesis Table 5.1 to within about
1 %, which is why it is used for illustration, but its numbers are ours, not the thesis's. Every such number is
labelled **Our calculation**.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Explain why a real caisson skirt is flexible, and why a flexible caisson is softer than a rigid one but stiffer
   than a surface footing [S18 §5.1; G p. 87].
2. Compute the relative skirt stiffness $J = 2(E_\text{skirt}/G_R)(d_\text{skirt}/D)$ and use the rule of thumb
   "skirt deformation can typically be ignored if $J > 1000$, but check" [S18 Eq. 5.1; G p. 88].
3. Read Eq. 5.1 of Doherty et al. (2005) as a weighted average of two rigid limits, and say what $J_m$ and $p$ do
   [S18 Eq. 5.1; G p. 88].
4. Describe how oxCaisson-LE turns a rigid caisson into a flexible one: remove the rigid body constraint on the
   skirt's frame elements and keep the same soil springs [S18 §5.2; G p. 89].
5. Read Tables 5.1 and 5.2 and explain why the large $K_C$ error in non-uniform soil is blamed on modulus weighting,
   not on the skirt model [S18 §5.3; G pp. 89–90].
6. Explain why springs measured from true soil stresses can be reused for a caisson of any stiffness, while
   back-calculated springs might not [S18 §5.4; G p. 90].

**The chapter in one paragraph.** Chapters 3 and 4 calibrated oxCaisson-LE against 3DFE analyses of a fully rigid
caisson. But a real skirt is a steel tube a few centimetres thick and several metres across, and it bends. Chapter 5
asks one question: can the soil springs found for rigid caissons simply be reused for a caisson whose skirt
deforms? The thesis's hypothesis is that the soil reactions on a flexible caisson are similar to those on a rigid
one. So it keeps the springs, removes the rigid body constraint on the skirt's frame elements, and compares the
result with the published flexible-caisson stiffnesses of Doherty et al. (2005). Agreement is within 1.8 % for
their undrained clay example, and good overall, except the coupling stiffness $K_C$ in non-uniform soil, which is
most likely an artefact of the modulus weighting of Chapter 4. The pay-off: the springs describe the soil, not the
caisson used to calibrate them [G pp. 87, 89–90].

---

## 0. Introduction (video scene S00)

The video opens with a question: if the steel skirt bends, do all the springs of Chapters 3 and 4 have to be
thrown away? It gives the answer up front, as the guide does: no. Keeping the springs and letting the skirt deform
predicts flexible-caisson stiffness within about 2 % of published results in uniform soil [G p. 87].

**Definition (flexible caisson).** A suction caisson with a deformable skirt [S18 §5.1; G p. 87]. By contrast, a
*rigid* caisson is one whose skirt is tied to the lid so that the whole caisson moves as one body; that is what
Chapters 3 and 4 used.

**Why this matters.** If the springs only worked for the rigid caisson they were calibrated on, every new skirt
thickness would need new 3DFE analyses. If they describe the soil itself, one calibration serves every caisson. The
chapter tests exactly that.

---

## 1. How thin is a skirt? (video scene S01)

**The thesis caisson.** $D = 8$ m and $d_\text{skirt}/D = 0.00375$ [S18 §5.2; G p. 89]. So
$d_\text{skirt} = 0.00375 \times 8 = 0.03$ m $= 30$ mm (worked in the guide, G p. 89).

**For scale (Illustration, rough figures).** A drinks can has a wall-to-diameter ratio of roughly 0.0015, and a
sheet of A4 paper rolled into a tube roughly 0.004. The thesis skirt, at 0.00375, is in the same range. These
comparisons are approximate and only meant to give a feel; they are not from the thesis.

**Background (added): properties of a thin ring.** For a thin circular tube of diameter $D$ and wall thickness
$d \ll D$, the wall is a band of length $\pi D$ and thickness $d$, so

$$A \approx \pi D d, \qquad I \approx \frac{\pi}{8} D^3 d, \qquad J_\text{polar} = 2I.$$

The second-moment result comes from adding up $y^2\,dA$ around the ring: each element sits at
$y = (D/2)\sin\theta$, and the average of $\sin^2\theta$ around a circle is $1/2$, so
$I = (D/2)^2 \cdot \tfrac12 \cdot \pi D d = \pi D^3 d/8$.

**Worked here (our calculation).** For $D = 8$ m, $d = 0.03$ m and $E_\text{skirt} = 200$ GPa:
$A = 0.754$ m², $I \approx 6.03$ m⁴, $EA \approx 151$ GN and $EI \approx 1206$ GN m². (The exact thick-ring
formulas give the same values to three figures, which confirms the thin-ring approximation.)

**But why does such a stiff-sounding number still bend?** Because what matters is not $EI$ on its own but $EI$
compared with the stiffness of the soil pushing on the skirt, over the skirt's length. That comparison is what $J$
measures (Section 4).

---

## 2. Rigid and flexible caissons in earlier studies (video scene S02)

**What the literature did** [S18 §5.1; G p. 87]:

- Most numerical studies treat the caisson as rigid, for speed (Bransby & Yun 2009; Hung & Kim 2014; Vulpe 2015;
  Mehravar et al. 2016) [cited in S18, via G p. 87].
- Only a few model a flexible caisson. Thieken et al. (2014) studied the tensile behaviour of flexible caissons in
  sand at different loading rates. Doherty et al. (2005) computed the global stiffness of rigid and flexible
  caissons in non-homogeneous linear elastic soil with $G = G_R(2z/D)^\alpha$ (Eq. 4.27) [cited in S18, via
  G p. 87].
- Doherty et al. found that a flexible caisson behaves **between a fully rigid caisson and a rigid circular surface
  footing**. In their homogeneous undrained clay example, a flexible caisson with $d_\text{skirt}/D = 0.00375$ and
  $L/D = 1$ has **29 % less rotational stiffness** than a rigid caisson of the same size [G p. 87].

**Why a flexible skirt loses stiffness (background reasoning, from the guide, not from the thesis)** [G pp. 87–88].
The loads arrive at the lid. A rigid skirt carries the lid's movement unchanged to the tip, so every slice of soil
along the skirt is fully pushed. A flexible skirt bends and stretches on the way down, so deeper slices move less
than the lid; the deep soil is only partly mobilised, and the same load causes more lid movement, which means a
lower stiffness. With no skirt stiffness at all, only the lid and the soil just below it take load: that is the
rigid surface footing. So

$$K_\text{surface footing} \;\le\; K_\text{flexible caisson} \;\le\; K_\text{rigid caisson}.$$

The video animates this with springs along the skirt: the rigid skirt compresses every spring equally, the
flexible one compresses the deep springs less.

---

## 3. Background (added): a beam on springs (video scene S03)

This section is not in the thesis. It is the classical theory you need to understand why the length and the
stiffness of the skirt both matter.

**Winkler (1867) and Hetényi (1946).** A beam of bending stiffness $EI$ resting on a bed of springs of stiffness
$k$ per unit length obeys

$$EI\,\frac{d^4y}{dz^4} + k\,y = 0, \qquad \lambda = \left(\frac{k}{4EI}\right)^{1/4}.$$

The solutions are $e^{\pm\lambda z}(\cos\lambda z, \sin\lambda z)$: a deflection that decays and oscillates with
depth. $1/\lambda$ is a "decay length". If the beam is much shorter than $1/\lambda$ (small $\lambda L$) it moves
almost as a rigid body; if it is much longer, the bottom hardly moves at all.

**The axial version.** A bar of axial stiffness $EA$ with springs $k_v$ per unit length obeys
$EA\,u'' - k_v u = 0$, with $\mu = \sqrt{k_v/EA}$, and the same reading: small $\mu L$ means the bar moves as one
piece.

**Worked here (our calculation) for the thesis skirt** ($L/D = 1$, $\nu = 0.49$, $J = 75$): the Chapter 3
horizontal skirt spring is about $6.4\,G_R$, and the skirt's normalised bending stiffness is about
$14.7\,G_RD^4$ (derived in Section 4). That gives $\lambda L \approx 0.58$. For the axial case $\mu L \approx 0.19$.
Both are "small", so you might expect the skirt to behave almost rigidly.

**Caution (our calculation).** It does not. Our model still loses 15–21 % of $K_M$ at $\lambda L$ below $\pi/4$,
because a caisson is not a lone beam: the lid holds the top, the skirt also shears, and the coupling between
sliding and rocking matters. So simple beam-on-springs thresholds are a guide to the *trend* only. The steel tube's
huge axial stiffness ($\mu L \approx 0.19$) does explain one result you will meet in Table 5.1: the vertical
stiffness hardly changes.

---

## 4. The relative skirt stiffness $J$ (video scene S04)

**Definition** [S18 Eq. 5.1; G p. 88]:

$$J = 2\left(\frac{E_\text{skirt}}{G_R}\right)\left(\frac{d_\text{skirt}}{D}\right).$$

$J$ is the skirt's Young's modulus over the soil's reference shear modulus, times the thickness ratio. It is
dimensionless, so $E_\text{skirt}$ and $G_R$ must be in the same units [G p. 88].

**Why only $E\cdot d$ matters (background, from the guide)** [G p. 88]. The thin tube's axial stiffness
$E_\text{skirt}\pi D d$ and bending stiffness $E_\text{skirt}(\pi/8)D^3 d$, divided by soil stiffnesses of matching
units ($G_RD^2$ and $G_RD^4$), are both proportional to $J$: the usual "structure over soil stiffness" ratio of pile
design. **Worked here:**

$$\frac{EA}{G_RD^2} = \frac{\pi}{2}J, \qquad \frac{EI}{G_RD^4} = \frac{\pi}{16}J, \qquad
\frac{G_sJ_s}{G_RD^4} = \frac{\pi J}{16(1+\nu_\text{skirt})}.$$

At $J = 75$ these are about 118, 14.7 and 11.8 (with $\nu_\text{skirt} = 0.25$). The factor 2 in the definition of
$J$ is Doherty et al.'s convention; the guide does not explain it, and it does not change the physics, because all
three ratios scale with $J$ anyway.

**Consequences.**

- From Section 3, $\lambda \propto (k/EI)^{1/4}$, so $\lambda L \propto J^{-1/4}$: a smaller $J$ means a skirt that
  is effectively longer and more flexible.
- **Stiffer soil makes a skirt relatively more flexible** [G p. 88]: $G_R$ is in the denominator, so the same steel
  tube has a smaller $J$ in stiff soil than in soft clay.

---

## 5. Eq. 5.1: how skirt flexibility changes stiffness (video scene S05)

**Equation** [S18 Eq. 5.1, after Doherty et al. 2005; G p. 88]. For any normalised global stiffness $K(J)$ (which
can be $K_V/G_RD$, $K_H/G_RD$, $K_M/G_RD^3$, $K_Q/G_RD^3$ or $K_C/G_RD^2$):

$$K(J) = \frac{K_0 + (J/J_m)^p\,K_\infty}{1 + (J/J_m)^p}.$$

- $K_0$ is the stiffness of a rigid **surface footing**, and $K_\infty$ that of a **rigid caisson** of the same
  diameter and skirt length.
- $J_m$ and $p$ are best-fit parameters, found separately for each stiffness [G p. 88].

**The limits (in plain words, G p. 88).** As $J \to 0$ the skirt is floppy and $K \to K_0$. As $J \to \infty$ the
skirt is rigid and $K \to K_\infty$. At $J = J_m$, $(J/J_m)^p = 1$ and $K = (K_0 + K_\infty)/2$, exactly halfway.
$p$ sets how sharp the change is.

**Reading Eq. 5.1 as a weighted average (worked in the guide, G p. 88).** Write

$$w = \frac{(J/J_m)^p}{1 + (J/J_m)^p}, \qquad K = (1-w)K_0 + wK_\infty.$$

So $K$ is a blend of the two rigid limits, with weight $w$ between 0 and 1. With $p = 1$, $w$ is 0.09 at
$J = 0.1J_m$, 0.5 at $J_m$ and 0.91 at $10J_m$; a larger $p$ makes the transition sharper.

**But why does the possible loss grow with skirt length?** The most stiffness flexibility can remove is
$K_\infty - K_0$. $K_\infty$ grows with skirt length, because a longer rigid caisson mobilises more soil; $K_0$ does
not, because the surface footing has no skirt [G p. 88]. So long skirts have more to lose.

**Illustration.** The video animates Eq. 5.1 with assumed values $K_0 = 1$, $K_\infty = 3$, $J_m = 100$ and lets $p$
change. These numbers only show the shape of the curve; they are not fitted values from the thesis or from Doherty
et al.

**The rule of thumb** [S18 §5.1; G p. 88]. According to Eq. 5.1, the deformation of a caisson depends on the
skirt-to-soil stiffness ratio $E_\text{skirt}/G_R$ and the normalised thickness $d_\text{skirt}/D$. Skirt deformation
can typically be ignored if $J > 1000$, **but this must be checked carefully before it is ignored**.

---

## 6. Worked examples of $J$ (video scene S06)

**The thesis's numbers** [S18 §5.1; G p. 88]. A steel skirt has $E_\text{skirt} = 210\,000$ MPa.

- Soft clay, $G_R = 2$ MPa, $d/D = 0.002$: $J = 2(210\,000/2)(0.002) = 420 < 1000$. Ignoring skirt deformation would
  overestimate the global stiffness.
- Same soil, thicker skirt, $d/D = 0.005$: $J = 1050 > 1000$, so skirt deformation can be ignored.

**Worked in the guide** [G p. 88]. Stiffer soil makes a skirt relatively more flexible: with $G_R = 20$ MPa the same
two skirts give $J = 42$ and $J = 105$.

**The thesis caisson** [S18 §5.2; G p. 89]: $J = 2(200\,000/20)(0.00375) = 75$ (worked in the guide). A very
flexible skirt, far below 1000.

**Our calculation: how much stiffness is kept** (flexible ÷ rigid, uniform soil, $\nu = 0.49$):

| $J$ | $L/D$ | $K_V$ | $K_H$ | $K_M$ | $K_Q$ | $K_C$ |
|---|---|---|---|---|---|---|
| 42 | 1 | 96 % | 79 % | 68 % | 82 % | 59 % |
| 75 | 1 | 97 % | 86 % | 79 % | 89 % | 73 % |
| 105 | 1 | 98 % | 90 % | 84 % | 92 % | 80 % |
| 420 | 1 | 99 % | 97 % | 95 % | 98 % | 94 % |
| 1000 | 1 | 100 % | 99 % | 98 % | 99 % | 98 % |
| 1000 | 2 | 100 % | 94 % | 90 % | 97 % | 89 % |

Two lessons. First, the vertical stiffness barely changes at any $J$ (stretching a steel tube is very hard; Section 3).
The bending-related stiffnesses $K_M$ and $K_C$ lose the most. Second, the "$J > 1000$" rule is good for $L/D = 1$,
but a long caisson ($L/D = 2$) at $J = 1000$ still keeps only about 90 % of its rocking stiffness in our model. That
is exactly why the thesis says the rule must be checked [G p. 88].

**Check question from the guide** [G p. 90]. A steel skirt ($E = 210\,000$ MPa) with $d/D = 0.004$ in clay with
$G_R = 5$ MPa: $J = 2(210\,000/5)(0.004) = 336$, well below 1000, so its deformation cannot be ignored.

---

## 7. Related work on piles, and virtual work (video scene S07)

**What the thesis says** [S18 §5.1; G p. 88]. Related work on piles (Dobry et al. 1982; Karatzia & Mylonakis 2017)
uses the principle of virtual work to estimate the pile-head stiffness from the pile's bending stiffness and the
soil stiffness. It does not apply directly to caissons.

**Background (added): the Rayleigh–Ritz idea.** The principle of minimum potential energy says that, among all
deflected shapes that satisfy the supports, the true one makes the total potential energy smallest. If you *guess*
a shape with a few free parameters and minimise over them, you get an *upper bound* on the stiffness: the guess is
too stiff, never too soft, because a guessed shape is a constraint the real structure does not have.

**Illustration (our toy model).** A beam with $k = 5.06$, $EI = 14.7$ and $L = 2$ (in normalised units), pushed
sideways at the top:

- Rigid shape (no bending allowed): stiffness 10.1.
- One-parameter Ritz shape, $y = y_0(1 - c\,z/L)$ with the best $c \approx 0.36$: 8.9.
- Exact beam-on-springs solution: 8.2.

So the rigid guess overestimates by about 24 %, and one free parameter already recovers most of the difference.

**But why can't this be used for caissons directly? (interpretation, ours)** A pile is a slender solid line in the
soil, with one family of springs along it. A caisson has a lid, a base and five coupled springs per slice, and its
"rigid" stiffness already comes from the 3DFE-calibrated springs of Chapter 3. A one-shape pile formula would miss
the lid, the base and the coupling. The thesis therefore models the skirt with frame elements instead.

---

## 8. The hypothesis and the model change (video scene S08)

**Hypothesis** [S18 §5.2; G p. 89]: the soil reactions on a flexible caisson are similar to those on a rigid one.
The springs of Chapters 3–4 are therefore reused unchanged, and the skirt is modelled with deformable frame
elements (Section 2.6 of the thesis): two-noded Timoshenko beam elements that stretch, twist, bend and shear with
the stiffness of the steel ring.

**The one change** [S18 §5.2; G p. 89]. In the other chapters, a rigid body constraint (Eqs 2.52–2.55) ties every
node to the reference point RP, so the skirt cannot deform. Here that constraint is removed. Mathematically, the
rigid caisson imposes $\mathbf{u} = \mathbf{R}\,\mathbf{S}$ (every node's movement follows from the six movements
$\mathbf{S}$ of RP); the flexible caisson lets the skirt nodes have their own movements.

**What is kept** [G p. 89]. The lid stays rigid, and each cross section stays rigid in its own plane, so the skirt
bends as a beam but does not ovalise.

**But why is "no ovalisation" reasonable? (interpretation, ours)** A circular ring resists in-plane distortion
through its hoop stiffness and the soil on both faces of the skirt; under the global loads considered here (a
single resultant on the lid), the dominant deformation is beam-like. The thesis does not discuss ovalisation, so
treat this as a plausible reason, not a finding.

---

## 9. How the frame model works (video scene S09)

**Recap of Chapter 2** [S18 §2.6]. The skirt is split into $m$ elements (the thesis uses $m = 20$), giving one node
per element end; each node has six degrees of freedom, so the skirt has $(m+1) \times 6 = 126$ unknowns.

**Rigid caisson (Eq. 2.55, recap).** With the constraint $\mathbf{u} = \mathbf{R}\mathbf{S}$, the global stiffness
is $\mathbf{K}_\text{rigid} = \mathbf{R}^\mathsf{T}\mathbf{K}\,\mathbf{R}$, a $6\times6$ matrix.

**Background (added): static condensation.** For the flexible caisson the skirt nodes below the lid carry no
external load. Split the unknowns into "top" (t, the lid) and "rest" (r). Setting the forces on r to zero and
eliminating $\mathbf{u}_r$ gives

$$\mathbf{K}_\text{flex} = \mathbf{K}_{tt} - \mathbf{K}_{tr}\mathbf{K}_{rr}^{-1}\mathbf{K}_{rt}.$$

**But why is $K_\text{flex} \le K_\text{rigid}$, always?** Because the rigid caisson is the flexible one with extra
constraints. By minimum potential energy, adding constraints can only raise the stiffness (Section 7). So a flexible
skirt can never be stiffer than a rigid one.

**Our mini-model (how this course's numbers are made).** Skirt: Timoshenko elements with $EA$, $G_sJ_s$ and $EI$
from Section 4, plus a shear term with shear factor $\kappa = (1+\nu_s)/(2+\nu_s)$ (our choice for a thin tube).
Soil: the Chapter 3 skirt springs, integrated along each element with two-point Gauss, and the Chapter 3 base springs
lumped at the tip. Lid rigid. With the constraint, the model returns exactly the Chapter 3 rigid formulas.

**Our calculation, $L/D = 1$, $\nu = 0.49$, $J = 75$:**

| | $K_V$ | $K_H$ | $K_M$ | $K_Q$ | $K_C$ |
|---|---|---|---|---|---|
| Rigid (= Chapter 3 formulas) | 6.46 | 7.53 | 6.72 | 4.09 | −4.37 |
| Flexible (our model) | 6.29 | 6.50 | 5.29 | 3.64 | −3.20 |

Every stiffness drops, as condensation promised. The results do not change when the mesh is refined
($m = 20, 40, 80$).

---

## 10. The case set-up (video scene S10)

**Caisson** [S18 §5.2; G p. 89]: $D = 8$ m, $d_\text{skirt}/D = 0.00375$ (30 mm), $L/D = 0.25, 0.5, 1, 2$,
$E_\text{skirt} = 200$ GPa (steel), $\nu_\text{skirt} = 0.25$.

**Soil** [S18 §5.2; G p. 89]: $G_R = 20$ MPa, $\nu = 0.2$ and 0.499, $\alpha = 0, 0.2, 0.6, 1$ (Eq. 4.27). With
Eq. 5.1 this gives $J = 75$ (worked in the guide).

That is $4 \times 2 \times 4 = 32$ combinations (worked here).

**But why test with such a flexible skirt?** Because a stiff skirt would behave almost rigidly and would not test the
hypothesis at all. At $J = 75$ the skirt bends a lot, so if the rigid-caisson springs still give the right answer,
the hypothesis has passed a hard test. It is also the case Doherty et al. (2005) published, so there is a benchmark to
compare with.

---

## 11. What the deflected skirt looks like (video scene S11)

**Our calculation.** Push the lid in one mode at a time, with the other lid movements held at zero, and plot how much
of the lid's movement reaches each depth of the skirt ($\nu = 0.49$, $J = 75$):

| Mode | Fraction reaching the tip, $L/D = 1$ | Fraction reaching the tip, $L/D = 2$ |
|---|---|---|
| Settle (vertical) | 96 % | 91 % |
| Slide (horizontal) | 81 % | 47 % |
| Tilt (rocking) | 82 % | 37 % |
| Twist (torsion) | 84 % | 58 % |

For the squat caisson the skirt loses about a fifth of the movement on the way down in bending and twisting, and
almost nothing in settlement. Doubling the length changes everything: the tip of the long skirt gets less than half
of the lid's slide. A long, thin skirt really is flexible, and this is the picture behind the guide's explanation of
partly mobilised deep soil (Section 2).

---

## 12. Table 5.1: the benchmark (video scene S12)

**Doherty et al.'s homogeneous undrained clay example**, $L/D = 1$, $\nu = 0.49$, $\alpha = 0$
[S18 Table 5.1; G p. 89]:

| Stiffness | Doherty et al. (2005) | oxCaisson-LE | Deviation (%) |
|---|---|---|---|
| $K_V/G_RD$ | 6.39 | 6.29 | 1.55 |
| $K_H/G_RD$ | 6.34 | 6.45 | 1.8 |
| $K_M/G_RD^3$ | 5.26 | 5.25 | 0.31 |
| $K_Q/G_RD^3$ | 3.58 | 3.63 | 1.38 |
| $K_C/G_RD^2$ | −3.19 | −3.18 | 0.26 |

Agreement is excellent: the largest deviation is 1.8 % [G p. 89].

**Our calculation, for comparison.** Our mini-model gives 6.29, 6.50, 5.29, 3.64 and −3.20, within about 1 % of the
thesis's oxCaisson-LE column. Compared with our rigid values (Section 9), the losses are about 3 % ($K_V$), 14 %
($K_H$), 21 % ($K_M$), 11 % ($K_Q$) and 27 % ($K_C$).

**But why is $K_V$ almost unchanged while $K_C$ drops by a quarter?** The skirt is extremely stiff axially
($\mu L \approx 0.19$, Section 3), so vertical movement reaches the tip almost in full. The coupling term $K_C$ links
sliding to rocking through the skirt's bending, which is exactly what a flexible skirt changes most.

**Care (our comparison).** Doherty et al. report 29 % less rotational stiffness for this caisson [G p. 87]; our
model gives about 21 % less $K_M$ than the Chapter 3 rigid value. The two "rigid" baselines are not the same
calculation (Doherty et al.'s rigid caisson versus oxCaisson-LE's rigid caisson), so the percentages need not match;
only the flexible values in Table 5.1 are directly compared.

---

## 13. Stiffness against $J$ (video scene S13)

**Our calculation.** The video plots flexible ÷ rigid against $\log_{10}J$ from $J = 10$ to $10^4$ for $L/D = 1$ and
2 ($\nu = 0.49$, uniform soil), marking $J = 75$ (the thesis caisson) and $J = 1000$ (the rule of thumb). The curves
have the S shape that Eq. 5.1 describes, and they confirm Section 6: at $J = 1000$ the squat caisson keeps at least
97.5 % of every stiffness, but the long one keeps only about 90 % of $K_M$ and $K_C$.

**Limitation (ours).** Our model has no soil plug inside the caisson and uses uniform-soil springs only. It shows
trends, not design values.

---

## 14. All soil profiles: Table 5.2 and the $K_C$ puzzle (video scene S14)

**Across all cases** [S18 Fig. 5.1 and Table 5.2; G p. 89], agreement is very good for uniform soil, especially for
$K_Q$, and reasonable for non-uniform soil, except $K_C$.

**Errors of oxCaisson-LE with deformable skirt relative to Doherty et al. (2005)** [S18 Table 5.2; G p. 89]:

| Stiffness | Uniform: avg. diff (%) | Uniform: RMSPE (%) | All profiles: avg. diff (%) | All profiles: RMSPE (%) |
|---|---|---|---|---|
| $K_V$ | 1.07 | 2.38 | −2.37 | 6.10 |
| $K_Q$ | 1.50 | 1.64 | 1.72 | 2.60 |
| $K_H$ | 0.17 | 3.82 | 1.64 | 7.69 |
| $K_M$ | 2.92 | 3.61 | −0.29 | 4.79 |
| $K_C$ | 1.71 | 7.09 | 17.58 | 24.20 |

(RMSPE is the root-mean-square percentage error.) The $K_C$ errors jump from 1.71 % (average) and 7.09 % (RMSPE) in
uniform soil to 17.58 % and 24.20 % over all profiles [G p. 89].

**The detective work** [S18 §5.3; G p. 89]. Two suspects could cause the $K_C$ error: the flexible-skirt model, or
the modulus weighting of Chapter 4. The clues:

1. $K_C$ is excellent in uniform soil, where no weighting is needed. So the skirt model handles $K_C$ well.
2. The modulus weighting method is already known to overestimate $K_C$ for **rigid** caissons in non-uniform soil
   (thesis Fig. 4.18e; Chapter 4).

Verdict: the $K_C$ error most likely comes from the weighting, not from the skirt model.

**But why would $K_C$ be the sensitive one? (interpretation, ours)** $K_C$ is a cross term: it depends on *where*
along the skirt the horizontal resistance acts (the first moment of the springs, Section 15), not only on how much
there is. A weighting that gets the total right but puts it at slightly the wrong depth disturbs $K_C$ most.

---

## 15. Why it works: true springs versus back-calculated springs (video scene S15)

**What the thesis concludes** [S18 §5.4; G p. 90]:

- It works because the springs were calibrated from the **true local soil stresses**. Back-calculated springs could
  put the soil resistance in the wrong places along the skirt, and then the skirt's bending, and so the stiffness,
  would be wrong.
- The hypothesis is indirectly confirmed: springs from rigid-caisson 3DFE are fairly independent of caisson
  stiffness, so they can predict caissons of any stiffness. A direct look at the soil reactions from
  flexible-caisson 3DFE is still needed to confirm it.

**Worked in the guide** [G p. 90]. For a rigid caisson only the spring **integrals** of Eqs 3.4–3.9 matter: the
rigid stiffnesses depend on $\int k\,dz$, $\int k\,z\,dz$ and $\int k\,z^2\,dz$. A flexible skirt's deflected shape,
however, depends on *where* the soil pushes. This is the practical pay-off of Chapter 3's warning (Eq. 3.30).

**Our demonstration.** Take $L/D = 2$, $\nu = 0.49$, $J = 75$. Move a fraction $f$ of the horizontal skirt spring to
the base, and add base springs chosen so that the three integrals above, and therefore the rigid $K_H$, $K_M$ and
$K_C$, stay exactly the same:

| Fraction moved $f$ | Rigid $K_H$ | Rigid $K_M$ | Flexible $K_H$ | Flexible $K_M$ |
|---|---|---|---|---|
| 0 | 11.18 | 26.67 | 7.20 | 10.61 |
| 0.5 | 11.18 | 26.67 | 6.39 | 10.36 |
| 0.9 | 11.18 | 26.67 | 5.24 | 10.04 |

The rigid caisson cannot tell these spring sets apart, but the flexible one can: its $K_H$ falls by over a quarter.
**So what?** A set of springs back-calculated to match rigid-caisson stiffness could be right for the rigid caisson
and wrong for a flexible one. Springs taken from the true soil stresses put the resistance where it really is, so
they transfer.

**Why this matters.** It is the reason oxCaisson-LE can be used for caissons of any skirt stiffness from one
calibration, which is what makes it a time-critical design tool.

---

## 16. Summary (video scene S16)

From the guide's chapter summary [G p. 90], in my own words:

1. Real skirts are thin and bend. A flexible caisson behaves between a rigid caisson and a rigid surface footing
   (Doherty et al. 2005: 29 % less rotational stiffness for $d_\text{skirt}/D = 0.00375$, $L/D = 1$).
2. Eq. 5.1 blends the two limits $K_0$ and $K_\infty$ through $J = 2(E_\text{skirt}/G_R)(d_\text{skirt}/D)$; $K$ is
   halfway at $J = J_m$. Skirt deformation can typically be ignored if $J > 1000$ (for example $J = 1050$), but not
   at $J = 420$.
3. oxCaisson models a flexible skirt by removing the rigid body constraint on its frame elements and keeping the
   rigid-caisson springs.
4. For $D = 8$ m, $d_\text{skirt}/D = 0.00375$ and $G_R = 20$ MPa ($J = 75$), agreement with Doherty et al. is within
   1.8 % in their clay example; uniform-soil RMSPE is 1.64–7.09 %.
5. Non-uniform soil is reasonable except $K_C$ (RMSPE 24.20 %), most likely an artefact of modulus weighting.
6. Springs from true soil stresses transfer to caissons of any stiffness; back-calculated springs might not.

**Next:** Chapter 6 (guide p. 91 onward).

---

## Check your understanding

From the guide [G p. 90], with answers:

1. *Why is a flexible caisson softer than a rigid one of the same size?* The skirt deforms, so the deeper slices
   move less than the lid and the deep soil is only partly mobilised; in the limit the caisson acts like a surface
   footing.
2. *A steel skirt ($E = 210\,000$ MPa) with $d/D = 0.004$ in clay with $G_R = 5$ MPa: can its deformation be
   ignored?* $J = 336$, well below 1000, so no: assuming a rigid skirt would overestimate the stiffness.
3. *What single change turns oxCaisson's rigid caisson into a flexible one?* Removing the rigid body constraint that
   ties all skirt nodes to RP, so the frame elements can stretch, twist, bend and shear; the soil springs stay the
   same.
4. *Why is the large $K_C$ error in non-uniform soil not blamed on the flexible-skirt model?* $K_C$ is excellent in
   uniform soil, and modulus weighting already overestimates $K_C$ for rigid caissons in non-uniform soil
   (Fig. 4.18e).

Extra check questions asked in the video (answers in the sections above): the area of a skirt with $D = 10$ m and
$d = 25$ mm (Section 1: $\pi D d \approx 0.79$ m²); which statement about a flexible caisson is true (Section 2: it lies
between a surface footing and a rigid caisson); $EI$ sixteen times larger doubles $1/\lambda$ (Section 3); a thicker
wall makes the skirt more rigid (Section 4); $K(J_m) = (K_0 + K_\infty)/2$ (Section 5); $J = 336$ (Section 6); a
guessed shape gives an upper bound, so the true stiffness is at most the estimate (Section 7); the one change is
removing the rigid body constraint (Section 8); static condensation eliminates the skirt nodes below the lid
(Section 9); $G_R = 10$ MPa gives $J = 150$ (Section 10); tilt reaches the tip least on the long caisson (Section 11);
$K_H$ has the largest deviation in Table 5.1 (Section 12); the long caisson keeps about 90 % of $K_M$ at $J = 1000$
(Section 13); the $K_C$ verdict (Section 14); a rigid caisson's stiffness depends only on the integrals (moments) of
the springs (Section 15).

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. PDF page = printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018).
  (Cited as G with its printed page numbers; Chapter 5 is on pp. 87–90.)

**Works cited by the thesis and mentioned in these notes** (author–year as the guide gives them; full details are
in the thesis's own reference list): Bransby & Yun 2009; Hung & Kim 2014; Vulpe 2015; Mehravar et al. 2016; Thieken
et al. 2014; Doherty et al. 2005; Dobry et al. 1982; Karatzia & Mylonakis 2017.

**Background material** (thin-ring section properties, the Winkler beam on elastic foundation as set out by Winkler
1867 and Hetényi 1946, the bar on axial springs, the principle of minimum potential energy and the Rayleigh–Ritz
method, static condensation, Timoshenko beam elements) is standard textbook content written out in this course; no
textbook page numbers are given, because they could not be checked here.

**Our calculations** come from [`part1/ch05/ch05_common.py`](../part1/ch05/ch05_common.py). They are illustrations,
not results of the thesis.
