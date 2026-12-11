# Part I, Chapter 6 — Small-strain, non-linear elastic soil: oxCaisson-NLE

*Lecture notes to read alongside the video "Part I, Chapter 6: Non-linear elastic soil"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 6.9]**, **[S18 Table 6.2]**, **[S18 Fig. 6.6]**, **[S18 Def. 6.2]**, **[S18 §6.3]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, table, figure, definition or section *as numbered in the thesis*. |
| **[G p. 98]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 98, where the item is explained. Chapter 6 is on guide pp. 91–104. |
| **[cited in S18, via G p. 92]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation or check written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A worked example with assumed numbers that only shows how a formula behaves. |
| **Our calculation** | A number or curve computed for this course with the small model in `ch06_common.py` ("our mini oxCaisson-NLE"). It uses the thesis's own formulas, but it is not the thesis's code, and its numbers are not printed in the thesis or the guide. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure and section numbers, but not
the printed thesis page of each item. So every item below is cited by its thesis number together with the
**guide page** that explains it. If you have the thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** $D$ is the caisson diameter and $L$ the skirt length. $G$ is the current (secant) shear modulus and
$G_0$ its small-strain value; $\nu$ is Poisson's ratio. $\gamma$ is engineering shear strain, $\gamma_\text{ref}$
the reference shear strain, $\kappa$ the curvature parameter. $q$ is the von Mises (deviatoric) stress and
$\varepsilon_q$ the equivalent (deviatoric) strain, with reference value $\varepsilon_{q,\text{ref}}$. A spring's
secant stiffness is $\chi$, and $\chi_{LE}$ is the same spring in linear elastic soil with $G = G_0$. The
displacement scaling factors are $\beta_v, \beta_q, \beta_h, \beta_m$ (vertical, torsional, lateral, rotational),
separately for skirt and base, and $\beta_c$ for the coupling springs. Settlement is $s_z$, lateral movements
$s_x, s_y$, twist $\theta_z$ and rotations $\theta_x, \theta_y$.

**About "our calculation".** To *show* what the thesis's figures show (global curves, spring curves sliding onto
the soil curve, the Newton–Raphson solver), this course built a small model in
[`part1/ch06/ch06_common.py`](../part1/ch06/ch06_common.py): the Chapter 3 linear springs for uniform soil, softened
with Eq. 6.10 and the $\beta$ of Eqs 6.13–6.14, on a rigid caisson. At very small displacements it returns exactly the
Chapter 3 global stiffnesses. Its curves are sketches, not thesis data, and every number from it is labelled
**Our calculation**.

---

## Learning objectives

By the end of this chapter you should be able to:

1. State what "small strain" means for soil and why it matters for foundations under working loads (Definition 6.1).
2. Tell the secant modulus from the tangent modulus, and say which one the thesis uses.
3. Use the Hardin & Drnevich and Darendeli degradation laws (Eqs 6.1–6.2), and explain what $\gamma_\text{ref}$ and
   $\kappa$ do to the curve.
4. Explain why p-y curves for piles are rescaled soil curves (Eqs 6.3–6.5), and why caissons need their own scaling.
5. Define the invariants $q$ and $\varepsilon_q$ (Eqs 6.6–6.7), convert triaxial and simple shear strains to
   $\varepsilon_q$, and write the 3D soil law (Eq. 6.8).
6. Describe what the 3DFE analyses showed: non-linear global responses, HM-coupling responses that stop being equal,
   and spring curves that are shifted copies of $G/G_0$ (Figs 6.2–6.6).
7. Define the equivalent deviatoric strain (Definition 6.2) and write a non-linear spring (Eqs 6.9–6.12).
8. Compute a scaling factor from Eq. 6.13 or 6.14 and Tables 6.2–6.3, and know the calibration range.
9. Summarise the validation, the comparison with earlier work, and the three limitations of oxCaisson-NLE.

---

## 0. Introduction (video scene S00)

Chapters 3 and 4 built oxCaisson-LE, the Winkler (spring) model of a rigid suction caisson in linear elastic soil,
and Chapter 5 let the skirt bend. In all of these the soil has **one stiffness, however much it is strained**
[G p. 91]. Real soil gets softer as it strains, and most of that softening happens at strains far below those that
cause failure. A linear model is therefore reliable only at low load levels, or where one "representative" shear
modulus can be assumed [G p. 91].

Chapter 6 asks how each spring of oxCaisson-LE should soften with displacement. The answer is surprisingly simple
[G p. 91]: 3DFE analyses of rigid caissons in small-strain, non-linear elastic soil show that every spring's secant
stiffness, divided by its linear elastic value, falls with displacement **exactly as the soil's shear modulus falls
with strain in a laboratory test**, once the displacement is turned into an "equivalent strain" by a scaling factor
$\beta$. So the non-linear springs come straight from the linear ones: keep the Chapter 3 formulas, replace $G$ by
the strain-dependent $G$ of the laboratory curve, and use $\beta$ times the normalised displacement as the strain.
The new model, **oxCaisson-NLE**, reproduces 3DFE in seconds instead of hours. Its limits (monotonic,
single-direction loading and no failure) lead to the plasticity-based models of Chapters 7 onwards [G p. 91].

The video opens with the question "push a caisson twice as hard: does it move twice as far?" In a linear model,
yes; in real soil, no, it moves *more* than twice as far, because the soil has softened. The rest of the chapter
is about how much more.

---

## 1. Small strain (video scene S01)

**Definition 6.1 (small strain)** [S18 Def. 6.1; G p. 92]: the small-strain range for soil is
$\varepsilon_e \le \varepsilon \le 10^{-3}$, where $\varepsilon_e \approx 10^{-6}$ is the elastic strain limit
(Atkinson 2000 [cited in S18, via G p. 92]). This is the range in which soil stiffness usually falls the most.

It helps to keep three ranges apart [G p. 92]:

- **Below $\varepsilon_e$** (about one millionth): the soil is truly linear elastic and its shear modulus has its
  largest value, $G_0$.
- **Between $\varepsilon_e$ and $10^{-3}$** (0.1 %), the small-strain range: the stiffness falls steeply, often to a
  fraction of $G_0$.
- **Beyond about $10^{-3}$**: the soil is moving towards failure, and its stiffness is low.

In plain words, "small strain" does not mean "unimportant strain": it is the window in which soil changes from very
stiff to fairly soft, so it is where a foundation's response under working loads is decided [G p. 92].

**Background** [G p. 92, marked as not from the thesis]: strains around well-designed foundations under working
loads are typically of order $10^{-4}$ to $10^{-3}$, inside the small-strain range. A linear model must pick one
modulus from a curve that can vary by a factor of two to five over the strains actually present in the ground:
$G_0$ overestimates the stiffness, a large-strain modulus underestimates it. And the right choice changes with the
load level.

**Background (added): why does soil soften at all?** Soil is grains touching grains, and its stiffness comes from
the contacts. At tiny strains the contacts deform elastically and nothing slips. As strain grows, some contacts slip
and rearrange, and a slipped contact stops contributing stiffness. More strain means more slipping contacts, so the
secant stiffness falls gradually, not all at once, because different contacts carry different loads. (This is a
simplified physical picture added in the video, not a claim of the thesis.)

*Video check:* a foundation strains the soil by about $5\times10^{-4}$. That is inside the small-strain range, so
the stiffness there is already well below $G_0$.

---

## 2. Secant and tangent moduli (video scene S02)

On a stress–strain curve there are two slopes [G p. 92]:

- the **secant modulus**, the slope of the straight line from the origin to the current point, $G = \tau/\gamma$ in
  shear: the single stiffness that, applied to the whole strain, gives the current stress;
- the **tangent modulus**, $d\tau/d\gamma$, the slope of the curve itself.

Both equal $G_0$ at very small strain; after that, on a curve that bends over, the tangent is the smaller of the two
[G p. 92]. *Why* (explanation added in the video): the secant is the average slope from zero to here, and on a curve
that keeps getting flatter, the slope right here is the flattest so far, so it lies below the average.

Non-linear soil behaviour is most commonly described by **how the secant shear modulus varies with strain**
(Hardin & Drnevich 1972; Fahey & Carter 1993; Vardanega & Bolton 2013; Oztoprak & Bolton 2013 [cited in S18, via
G p. 92]). The thesis's springs will also be secant stiffnesses: reaction divided by displacement.

*Video check:* where the secant $G/G_0$ is 0.5 on a softening curve, the tangent is below 0.5; for the hyperbola of
Eq. 6.1 it is exactly $0.25$ (next section).

---

## 3. Hardin & Drnevich: Eq. 6.1 (video scene S03)

Eq. 6.1 answers: by how much has the shear modulus fallen at a given shear strain? Hardin & Drnevich (1972)
proposed this one-parameter model for sand and clay [S18 Eq. 6.1; G p. 92]:

$$\frac{G}{G_0} = \frac{1}{1 + \gamma/\gamma_\text{ref}} \qquad (6.1)$$

where $G$ is the secant shear modulus (kPa) at shear strain $\gamma$; $G_0$ (also written $G_\text{max}$) is the
initial, small-strain shear modulus (kPa); $\gamma$ is the engineering shear strain (dimensionless), for example the
change of a right angle in a simple shear test; and $\gamma_\text{ref}$ is the reference shear strain, which governs
the shape of the degradation curve [G p. 92].

**The hyperbola behind Eq. 6.1 (worked in the guide)** [G p. 92]. Multiply by $\gamma$:

$$\tau = G\gamma = \frac{G_0\,\gamma}{1 + \gamma/\gamma_\text{ref}}.$$

This starts with slope $G_0$ and bends over towards the asymptote $\tau = G_0\gamma_\text{ref}$. In Hardin &
Drnevich's original paper the reference strain was defined this way, as the maximum shear stress divided by
$G_\text{max}$. Differentiating gives the tangent modulus

$$\frac{d\tau}{d\gamma} = \frac{G_0}{(1 + \gamma/\gamma_\text{ref})^2},$$

which at $\gamma = \gamma_\text{ref}$ is $G_0/4$: half the secant value $G_0/2$.

So $\gamma_\text{ref}$ has a physical meaning: it is the strain at which the stiffness has halved, and (for this
hyperbola) the maximum stress divided by $G_0$.

*Video check:* with $\gamma_\text{ref} = 0.001$, at $\gamma = 0.003$: $G/G_0 = 1/(1+3) = 0.25$.

---

## 4. Darendeli: Eq. 6.2 and $\kappa$ (video scene S04)

Darendeli (2001) proposed a two-parameter variant to match his laboratory data better [S18 Eq. 6.2; G p. 93]:

$$\frac{G}{G_0} = \frac{1}{1 + (\gamma/\gamma_\text{ref})^{\kappa}} \qquad (6.2)$$

where $\kappa$ is the non-linearity (curvature) parameter, dimensionless; $\kappa = 1$ recovers Eq. 6.1.

**What the laboratory databases say** [G p. 93]:

- At $\gamma = \gamma_\text{ref}$, $G/G_0 = 0.5$ whatever $\kappa$ is: $\gamma_\text{ref}$ is the strain at half
  stiffness.
- Darendeli (2001): best-fit $\kappa = 0.8$–$0.9$ for sand and $0.9$–$1.0$ for clay and silt; $\gamma_\text{ref}$
  depends on the plasticity index (PI), the overconsolidation ratio (OCR) and the mean confining stress.
- Vardanega & Bolton (2013), a large database of clays and silts: $\kappa = 0.5$–$0.88$ for clay (excluding the
  London Clay outliers) and $0.73$–$0.94$ for silt; $\gamma_\text{ref}$ depends only on PI. Vardanega & Bolton (2014)
  found OCR has an insignificant influence on $\gamma_\text{ref}$, in contrast with Darendeli.
- Oztoprak & Bolton (2013) used a similar equation for a large database of tests on sand.

(All [cited in S18, via G p. 93].)

**$G/G_0$ from Eq. 6.2 for the three $\kappa$ used later** [G p. 93, computed in the guide; illustration]:

| $\gamma/\gamma_\text{ref}$ | $\kappa = 0.4$ | $\kappa = 0.7$ | $\kappa = 1$ |
|---|---|---|---|
| 0.01 | 0.863 | 0.962 | 0.990 |
| 0.1 | 0.715 | 0.834 | 0.909 |
| 1 | 0.500 | 0.500 | 0.500 |
| 10 | 0.285 | 0.166 | 0.091 |
| 100 | 0.137 | 0.038 | 0.010 |

**What $\kappa$ does (derivation worked in the guide)** [G p. 93]. On the usual plot of $G/G_0$ against the
logarithm of strain, all curves pass through 0.5 at $\gamma_\text{ref}$. With $x = \gamma/\gamma_\text{ref}$, the
slope is

$$\frac{d(G/G_0)}{d(\ln x)} = -\frac{\kappa x^\kappa}{(1+x^\kappa)^2},$$

which is $-\kappa/4$ at $x = 1$. A small $\kappa$ gives a gentle S-curve: the stiffness starts falling at smaller
strains but falls more slowly afterwards. A large $\kappa$ concentrates the drop around $\gamma_\text{ref}$. So
**$\gamma_\text{ref}$ says where the drop happens, and $\kappa$ how wide it is.**

Note also the stress, $\tau = G_0\gamma/(1+x^\kappa)$: for large $x$ it grows like $x^{1-\kappa}$, so for
$\kappa < 1$ **it never levels off** [G p. 93]. This matters for the limitations at the end of the chapter.

*Video check:* two soils share $\gamma_\text{ref}$; soil A has $\kappa = 0.5$, soil B $\kappa = 1$. At
$\gamma = 0.1\gamma_\text{ref}$, A has $1/(1+0.316) = 0.76$ and B has $0.91$, so B is stiffer there (A softens
earlier, but more gradually).

---

## 5. Worked example: a clay softening (video scene S05)

**Illustration, not from the thesis** [G p. 93]. A clay has $G_0 = 60$ MPa, $\gamma_\text{ref} = 0.0005$ and
$\kappa = 0.7$.

- At $\gamma = 10^{-4}$: $x = 0.2$, $x^{0.7} = 0.324$, $G/G_0 = 1/1.324 = 0.755$, so $G = 45$ MPa.
- At $\gamma = 10^{-3}$: $x = 2$, $x^{0.7} = 1.625$, $G/G_0 = 0.381$, so $G = 23$ MPa.

Within one decade of strain, both well inside the small-strain range, the modulus halves [G p. 93]. Because soil
stiffness starts to degrade at such small strains, non-linearity matters in soil–structure interaction, and for
piles it is built into the design springs [G p. 93].

*Video check:* at $\gamma = \gamma_\text{ref}$ the same clay has $G = 0.5 \times 60 = 30$ MPa, whatever $\kappa$.

---

## 6. p-y curves: rescaled soil curves (video scene S06)

The **p-y method** for laterally loaded piles (API 2002; DNV 2013 [cited in S18, via G p. 94]) is a Winkler model:
the soil is a column of independent springs along the pile, each giving the lateral soil reaction $p$ (force per metre
of pile) as a non-linear elastic function of the local lateral displacement $y$ [G p. 94]. Numerical studies
(Bransby 1999; Zhang & Andersen 2017 [cited in S18, via G p. 94]) found that the p-y curve is in fact a **scaled
copy of the stress–strain curve of a soil element**.

Bransby (1999) found this with plane-strain finite element analyses of a slice of a laterally loaded pile ("plane
strain": the slice deforms only in its own horizontal plane, a fair model of a slice of a long pile far from its
ends) [G p. 94]. His soil followed a power law [S18 Eq. 6.3; G p. 94]:

$$q = a\,\varepsilon_q^{\,b} \qquad (6.3)$$

where $q$ is the deviatoric stress (kPa), $\varepsilon_q$ the deviatoric strain (Eqs 6.6–6.7), and $a$ (kPa) and
$b$ (dimensionless) are constants. The secant stiffness $q/\varepsilon_q = a\varepsilon_q^{\,b-1}$ falls with strain
when $b < 1$ (worked in the guide). Unlike Eq. 6.2, the power law has **no small-strain plateau** [G p. 94].

Bransby found that the p-y response is identical to the stress–strain relationship once the normalised displacement
is suitably scaled [S18 Eq. 6.4; G p. 94]:

$$\frac{y}{D} = \beta\,\varepsilon_q \qquad (6.4)$$

with $D$ the pile diameter and $\beta$ a scaling factor. Combined with $p/D = q$ (the reaction per metre divided by
the width is an average stress), the p-y curve follows by a change of variables (worked in the guide: from Eq. 6.4,
$\varepsilon_q = (y/D)/\beta$; substitute into Eq. 6.3) [S18 Eq. 6.5; G p. 94]:

$$\frac{p}{D} = a\left(\frac{y}{D}\,\frac{1}{\beta}\right)^{b} \qquad (6.5)$$

So site-specific p-y curves can be generated directly from laboratory stress–strain data [G p. 94].

**Why a scaling should exist** [G p. 94, background, not from the thesis]. For a fixed soil law, a pile slice of
diameter $D$ displaced by $y$ produces a strain field that depends on $y/D$ and on position measured in diameters. If
the pattern of deformation keeps roughly the same shape as $y$ grows, a "representative" strain in the soil that
matters is proportional to $y/D$, and the reaction per unit width is proportional to a representative stress. The
load–displacement curve is then the stress–strain curve with both axes rescaled. The same idea underlies the
"mobilisable strength design" method of Bolton and co-workers for shallow foundations.

**Worked example** [G p. 94, illustration]: a lab test gives $q = 100$ kPa at $\varepsilon_q = 0.002$, and
$\beta = 0.5$ in the form of Eq. 6.4. Then $y/D = 0.5\times0.002 = 0.001$, so a 2 m pile displaced by 2 mm has
$p = 100\ \text{kPa}\times 2\ \text{m} = 200$ kN per metre.

*Video check:* for $b = 0.5$, four times the strain gives $4^{-0.5} = 0.5$ times the secant stiffness.

---

## 7. Other scalings, and why caissons need their own (video scene S07)

Other scaling relationships [G p. 95]:

- **Zhang & Andersen (2017)**, 3DFE of a pile slice in elasto-plastic soil: $p/p_u = \tau/s_u$ and
  $y/D = \xi_1\gamma_e + \xi_2\gamma_p$, where $p_u$ is the maximum $p$, $s_u$ the undrained shear strength,
  $\gamma_e$ and $\gamma_p$ the elastic and plastic shear strains, and $\xi_1, \xi_2$ scaling factors. The force
  axis is scaled by strength, and the elastic and plastic strains are scaled separately.
- Scaling is not exclusive to deep foundations or to numerical studies: **Atkinson (2000)** related laboratory
  stress–strain curves to field load–settlement curves of surface foundations, and **Osman et al. (2007)** related a
  soil element to a surface foundation on Tresca soil in 3DFE (Tresca soil: elastic–perfectly plastic, yielding when
  the maximum shear stress reaches $s_u$).

**Why none of these fits oxCaisson** [G p. 95]: they assume plane strain, which does not hold for caissons with low
$L/D$ (a short, wide caisson moves the soil around *and beneath* it in a fully three-dimensional way), and they cover
only the lateral reaction, whereas oxCaisson has vertical, torsional, lateral, rotational and coupling springs on both
skirt and base. So the chapter derives new non-linear soil reactions, calibrated against 3DFE of rigid caissons in
small-strain, non-linear elastic soil, by mapping between the reaction–displacement space and the soil element's
strain space. They form a new non-linear elastic Winkler model, oxCaisson-NLE.

**Watch out: which way round is $\beta$?** [G p. 95, note worked in the guide]. In Eq. 6.4, $\beta$ multiplies a
*strain* to give a normalised displacement. The thesis's own factors (Definition 6.2) work the other way: $\beta$
multiplies a normalised displacement to give a strain. The thesis's comparison in Section 6.4.1 quotes Zhang &
Andersen's factor as $1/2.8 = 0.36$, which fits their $\xi_1 = 2.8$ inverted into the thesis's convention. Check the
convention before comparing factors from different papers.

*Video check:* a paper writing $y/D = 4\varepsilon_q$ has $\beta = 0.25$ in the thesis's convention.

---

## 8. Invariants: $q$ and $\varepsilon_q$ (video scene S08)

The 3DFE model is that of Chapter 3, including its boundary conditions (rigid caisson tied to the soil, mesh bottom
fixed, radial movement fixed on the side); only the soil model is new. $D$ is unit length,
$d_\text{skirt} = 0.005D$, and five skirt lengths are analysed: $L/D = 0, 0.25, 0.5, 1, 2$ [G p. 95].

The soil model is a custom non-linear elastic model based on Eq. 6.2, chosen because Eq. 6.2 is widely used for many
soils, clay and sand included (Darendeli 2001; Vardanega & Bolton 2013) [G p. 95]. But Eq. 6.2 is one-dimensional:
$\gamma$ is the shear strain in one chosen plane. It is therefore generalised to 3D with the deviatoric stress $q$ and
the deviatoric strain $\varepsilon_q$, also called the von Mises stress and the equivalent strain. They answer: how
much shape-changing (distortional) stress and strain is there at a point, measured by one number that does not depend
on the axes? [S18 Eqs 6.6–6.7; G p. 95]

$$q = \sqrt{3J_2} \qquad (6.6) \qquad\qquad \varepsilon_q = \sqrt{\tfrac43 J_2^{e}} \qquad (6.7)$$

where (standard definitions, background [G pp. 95–96]):

- $J_2 = \tfrac12 s_{ij}s_{ij}$ is the second invariant of the deviatoric stress $s_{ij} = \sigma_{ij} - p\,\delta_{ij}$,
  with $p = \sigma_{kk}/3$ the mean stress;
- $J_2^e = \tfrac12 e_{ij}e_{ij}$ is the second invariant of the deviatoric strain
  $e_{ij} = \varepsilon_{ij} - (\varepsilon_{kk}/3)\delta_{ij}$, with tensor shear components
  $\varepsilon_{xy} = \gamma_{xy}/2$;
- an **invariant** is a quantity whose value does not change when the coordinate axes are rotated.

**Why $\varepsilon_q$ and not $\gamma$** [G p. 96]: $\varepsilon_q$ is an *objective* strain measure, independent
of the coordinate system. $\gamma_{xy}$ depends on how the axes are drawn (pure stretching shows no $\gamma_{xy}$ in
its principal axes but a large one in axes turned by 45°), while the stiffness of a material point cannot depend on
the analyst's choice of axes.

**Demonstration in the video (our calculation).** Pure stretching $\varepsilon_{xx} = 0.001$,
$\varepsilon_{yy} = -0.001$ has $\gamma_{xy} = 0$ and $\varepsilon_q = \sqrt{4/3}\times0.001 = 1.155\times10^{-3}$.
Turn the axes by 45° and $\gamma_{xy} = -0.002$, while $\varepsilon_q$ stays $1.155\times10^{-3}$.

*Video check:* $\gamma_{xy} = 0$ in one set of axes does not mean there is no shape-changing strain; $\varepsilon_q$
answers that question.

---

## 9. From lab strains to $\varepsilon_q$ (video scene S09)

Strains from laboratory tests convert easily (derived in thesis Appendix A.2) [G p. 96]: for a **triaxial test**
$\varepsilon_q = \tfrac23|\varepsilon_a - \varepsilon_r|$, and for a **simple shear test**
$\varepsilon_q = |\gamma|/\sqrt3$, where $\varepsilon_a$ and $\varepsilon_r$ are the axial and radial strains.

**Triaxial (derivation worked in the guide)** [G p. 96]. The principal strains are $\varepsilon_a, \varepsilon_r,
\varepsilon_r$, so the deviatoric strains are $\tfrac23(\varepsilon_a - \varepsilon_r)$ and twice
$-\tfrac13(\varepsilon_a-\varepsilon_r)$. Then
$J_2^e = \tfrac12\left(\tfrac49+\tfrac19+\tfrac19\right)(\varepsilon_a-\varepsilon_r)^2 = \tfrac13(\varepsilon_a-\varepsilon_r)^2$
and $\varepsilon_q = \sqrt{\tfrac49(\varepsilon_a-\varepsilon_r)^2} = \tfrac23|\varepsilon_a-\varepsilon_r|$. In an
undrained (constant-volume) test $\varepsilon_r = -\varepsilon_a/2$, so $\varepsilon_q = \varepsilon_a$.

**Simple shear (worked in the guide)** [G p. 96]. Only $\varepsilon_{xy} = \varepsilon_{yx} = \gamma/2$ is non-zero,
so $J_2^e = \tfrac12\cdot2\cdot\gamma^2/4 = \gamma^2/4$ and $\varepsilon_q = |\gamma|/\sqrt3$.

**Consistency check** [G p. 96]: in linear elasticity $s_{ij} = 2Ge_{ij}$, so $J_2 = 4G^2J_2^e$ and
$q = 3G\varepsilon_q$. In simple shear $q = \sqrt3\,\tau$, so $G = q/(3\varepsilon_q) = \tau/\gamma$: the secant
modulus defined through $q$ and $\varepsilon_q$ is the same $G$ as in Eq. 6.2.

The video checks both conversions numerically with the invariant code in `ch06_common.py` (our calculation): a
triaxial state with $\varepsilon_a = 0.001$, $\varepsilon_r = -0.0002$ gives $\varepsilon_q = 0.0008$, and simple
shear gives $\varepsilon_q = \gamma/\sqrt3$.

*Video check:* an undrained triaxial test at $\varepsilon_a = 0.0004$ has $\varepsilon_q = 0.0004$.

---

## 10. Eq. 6.8: the 3D soil law (video scene S10)

The adopted 3D form of Eq. 6.2 answers: what is the current shear modulus at a point strained by $\varepsilon_q$?
[S18 Eq. 6.8; G p. 96]

$$\frac{G}{G_0} = \frac{1}{1 + (\varepsilon_q/\varepsilon_{q,\text{ref}})^{\kappa}} \qquad (6.8)$$

where $\varepsilon_{q,\text{ref}}$ is the reference deviatoric strain, at which $G/G_0 = 0.5$, and $\kappa$ is the
curvature parameter as in Eq. 6.2. In simple shear $\varepsilon_q = \gamma/\sqrt3$, so Eq. 6.8 is Eq. 6.2 with
$\gamma_\text{ref} = \sqrt3\,\varepsilon_{q,\text{ref}}$ and the same $\kappa$ (worked in the guide). Multiplying the
strain by a constant only slides the curve along a logarithmic strain axis; it does not change its shape [G p. 96].

**The model's other features** [G p. 96]:

- Apart from the strain dependence of the shear (and bulk) modulus, it is an isotropic, linear **hypoelastic** model
  with constant $\nu$. Hypoelastic means it is written in increments: stress increment = current stiffness × strain
  increment, here Hooke's law built from the current $G$ and $\nu$ (background). Because $\nu$ is constant, the bulk
  modulus $K = 2G(1+\nu)/[3(1-2\nu)]$ degrades in proportion to $G$.
- The soil is **weightless and homogeneous**, with constant $G_0$, so the only strains are those caused by the
  caisson.
- Values analysed: $\nu = 0, 0.2, 0.4, 0.49$; $\varepsilon_{q,\text{ref}} = 0.0001, 0.0005, 0.002$;
  $\kappa = 0.4, 0.7, 1$. The $\varepsilon_{q,\text{ref}}$ and $\kappa$ values approximate the minimum, mean and
  maximum found by Vardanega & Bolton (2013). $\nu = 0.49$ stands in for undrained, nearly incompressible soil;
  exactly 0.5 would make $K$ infinite (background).

**Validation of the implementation** [S18 §6.2.2, Fig. 6.1; G pp. 96–97]: a 3DFE model of one cubic element (C3D8:
first-order, fully integrated, eight-node linear brick) was subjected to triaxial and to unconsolidated simple shear
boundary conditions. A single element with these boundary conditions strains uniformly, so it behaves like an ideal
laboratory sample. For $\varepsilon_{q,\text{ref}} = 0.0005$ and $\kappa = 1$, both tests reproduce Eq. 6.8 closely
over $\varepsilon_q = 10^{-7}$ to $10^{-1}$. Two different strain paths giving one curve also confirm that the
degradation depends only on $\varepsilon_q$. (The video draws a sketch of Fig. 6.1 from the equation itself.)

**Worked example** [G p. 97, illustration]: a drained triaxial test reaches $\varepsilon_a = 0.001$ with
$\varepsilon_r = -0.0002$. Then $\varepsilon_q = \tfrac23(0.0012) = 0.0008$. With $\varepsilon_{q,\text{ref}} =
0.0005$ and $\kappa = 0.7$: $(0.0008/0.0005)^{0.7} = 1.6^{0.7} = 1.39$, so $G/G_0 = 1/2.39 = 0.42$.

*Video check:* simple shear data with $\gamma_\text{ref} = 0.0009$ give $\varepsilon_{q,\text{ref}} =
0.0009/\sqrt3 = 0.00052$.

---

## 11. Global behaviour (video scene S11)

**Thesis Fig. 6.2** shows the normalised global load–displacement curves under the displacement boundary conditions
of thesis Table 3.1 (rigid axial translation, lateral translation, rotation and torsion of the reference point), for
$L/D = 0.5$, $\nu = 0.2$, $\varepsilon_{q,\text{ref}} = 0.0005$ and $\kappa = 0.7$. Forces are divided by $G_0D^2$
and moments by $G_0D^3$, and the movements go up to $S/D = 0.1$ and $0.1$ rad. As expected, the responses are
non-linear [S18 §6.3, Fig. 6.2; G p. 97].

**Our calculation (illustration).** The video sketches these curves with our mini oxCaisson-NLE for the same case.
Its linear stiffnesses (the Chapter 3 values) are $K_V = 3.949$, $K_H = 4.578$, $K_M = 2.124$, $K_Q = 2.455$. The
secant stiffness kept, as a fraction of the linear value:

| mode | $10^{-4}$ | $10^{-3}$ | $10^{-2}$ | $10^{-1}$ |
|---|---|---|---|---|
| vertical | 0.87 | 0.57 | 0.21 | 0.05 |
| lateral | 0.86 | 0.54 | 0.19 | 0.05 |
| rotation | 0.63 | 0.39 | 0.15 | 0.04 |
| torsion | 0.78 | 0.41 | 0.12 | 0.03 |

(Movement as $S/D$ or $\theta$ in radians. These are our numbers, not thesis data.)

**The surprise: the HM coupling** [G p. 97]. Panels (e) and (f) of Fig. 6.2, the moment caused by a lateral
translation and the lateral force caused by a rotation, are **equal in elastic soil but drift apart** as the
displacement grows. The same amount of rotation or lateral displacement induces different amounts of $\varepsilon_q$,
and so different current shear and bulk moduli.

**Why the coupling was symmetric before** [G p. 97, background]. In any linear elastic body, the **Maxwell–Betti
reciprocal theorem** makes the stiffness matrix symmetric: the moment per unit lateral displacement equals the lateral
force per unit rotation (Chapter 3 enforced this). In non-linear soil the lateral-translation and rotation analyses
strain the soil differently, so each test is effectively run in a soil with its own pattern of current moduli, and
reciprocity between the two no longer applies.

Our mini-model shows the same effect (our calculation): at $10^{-3}$ the moment from a lateral push keeps 45 % of its
linear value, but the lateral force from a rotation keeps 67 %.

---

## 12. Soil reactions (video scene S12)

The skirt and base reactions are non-linear too, with secant stiffness falling as displacement grows (thesis Fig. 6.3,
same parameters) [G p. 97]. Skirt reactions are per metre, so they carry one power of $D$ less in their normalisation
($v^\text{skirt}/G_0D$ against $v^\text{base}/G_0D^2$).

**Fig. 6.4** divides each secant stiffness by its linear elastic counterpart from the Chapter 3 3DFE results. The
normalised stiffness **falls with displacement just as $G/G_0$ falls with strain** [S18 Fig. 6.4; G p. 97]. The video
sketches four spring curves (vertical skirt and base, torsional skirt, horizontal base) from the thesis's final
formulas: each is an S-curve like $G/G_0$, shifted sideways.

**The exception** [S18 Fig. 6.5; G p. 97]: the hm-coupling reactions $k_{cm}^\text{skirt}$ and $k_{cm}^\text{base}$
do not degrade like $G/G_0$, and the skirt one even changes sign before recovering. A coupling term is a cross effect
that depends on how the softening is distributed around the caisson, not simply on how much the soil has softened
[G p. 97, interpretation, not from the thesis].

---

## 13. Displacement scaling factors $\beta$ (video scene S13)

Fig. 6.4 suggests that scaling factors applied in the displacement space could bring the curves into agreement
[G p. 97]. **On a logarithmic axis, multiplying by $\beta$ slides a curve sideways by $\log\beta$ without changing its
shape** (worked: $\log(\beta x) = \log x + \log\beta$). **Least-squares (LS) regression**, which chooses the factor
that minimises the sum of squared differences between the two curves, gave $\beta_v, \beta_q, \beta_h$ and
$\beta_m$ for $s_z$, $\theta_z$, $s_y$ (and $s_x$) and $\theta_x$ (and $\theta_y$). **Skirt and base have different
factors.** After scaling, the agreement with $G/G_0$ is excellent [S18 Fig. 6.6; G p. 97]: the normalised secant
stiffnesses are just scaled versions of $G/G_0$. The video animates this slide.

**Definition 6.2 (equivalent deviatoric strain)** [S18 Def. 6.2; G p. 98]: the amount of deviatoric strain
"equivalent" to a normalised displacement, found by multiplying it by the displacement scaling factor $\beta$:

$$\varepsilon_{q,eq} = \beta_v\left|\frac{s_z}{D}\right| \ \text{(vertical)},\quad \beta_q|\theta_z| \ \text{(torsion)},
\quad \beta_h\frac{\sqrt{s_x^2+s_y^2}}{D} \ \text{(lateral)},\quad \beta_m\sqrt{\theta_x^2+\theta_y^2}\ \text{(rotation)}.$$

Translations are divided by $D$; rotations are already dimensionless. The absolute values and the resultants make the
degradation independent of the direction of movement, as it must be for an axisymmetric caisson in isotropic soil
[G p. 98].

**In plain words** [G p. 98]: $\beta$ is the representative strain in the soil per unit normalised displacement of the
spring. A **large $\beta$** means the deformation is concentrated in a small zone of soil, so the spring softens
early. A **small $\beta$** means it is spread through a large volume, so the spring stays stiff longer. The spring's
stiffness **halves when $\varepsilon_{q,eq} = \varepsilon_{q,\text{ref}}$**, that is, at
$s/D = \varepsilon_{q,\text{ref}}/\beta$ or $\theta = \varepsilon_{q,\text{ref}}/\beta$.

*Video check:* spring A ($\beta = 0.8$) softens at smaller displacements than spring B ($\beta = 0.2$): its half
stiffness comes four times earlier.

---

## 14. The non-linear springs (video scene S14)

Eq. 6.9 answers: how does a spring's secant stiffness fall with its displacement? It is Eq. 6.8 with a change of
variables, $G/G_0 \to \chi/\chi_{LE}$ and $\varepsilon_q \to \varepsilon_{q,eq}$ [S18 Eq. 6.9; G p. 98]:

$$\frac{\chi}{\chi_{LE}} = \frac{1}{1 + (\varepsilon_{q,eq}/\varepsilon_{q,\text{ref}})^{\kappa}} \qquad (6.9)$$

where $\chi$ is the secant stiffness of the non-linear spring (reaction divided by displacement); $\chi_{LE}$ the
stiffness of the same spring in linear elastic soil with $G = G_0$; $\varepsilon_{q,eq}$ the equivalent deviatoric
strain of Definition 6.2; and $\varepsilon_{q,\text{ref}}$ and $\kappa$ the soil's own parameters from Eq. 6.8:
**the springs need no new soil parameters** [G p. 98]. Rearranged [S18 Eq. 6.10; G p. 98]:

$$\chi = \frac{\chi_{LE}}{1 + (\varepsilon_{q,eq}/\varepsilon_{q,\text{ref}})^{\kappa}} \qquad (6.10)$$

with $\chi_{LE}$ from Eqs 3.12–3.17 (skirt) and 3.20–3.25 (base). The reaction is the secant stiffness times the
displacement, for example $v = \chi s_z$.

**Why it works** [G pp. 98–99]. Every linear elastic spring of Chapter 3 is a dimensionless function of $L/D$ and
$\nu$ times $G$ (times a power of $D$). If the soil had one uniform current modulus, the spring would simply be
$\chi_{LE}\,G/G_0$. Real soil is soft near the caisson, where strains are high, and stiff far away. $\beta$ finds the
single representative strain whose $G/G_0$ gives the right overall stiffness, and the spring inherits the soil's own
degradation law.

**Example: the vertical skirt spring** [S18 Eqs 6.11–6.12; G p. 99]. With the Chapter 3 approximating function

$$\hat h_1(a_1,\dots,a_6) = (a_1+a_2\nu)\left(1 - \frac{(a_3+a_4\nu)L/D}{(a_5+a_6\nu)L/D+1}\right),$$

$$k^\text{skirt}_{v,LE} = \hat h_1(10.8, 14.4, 4.2, 5.2, 5, 5.8)\,G_0 \qquad (6.11)$$

$$k^\text{skirt}_{v} = \frac{\hat h_1(10.8, 14.4, 4.2, 5.2, 5, 5.8)\,G_0}{1 + \left(\beta_v|s_z/D|/\varepsilon_{q,\text{ref}}\right)^{\kappa}} \qquad (6.12)$$

where $k_v^\text{skirt}$ is per metre of skirt (kN/m per m, that is kPa) and $\beta_v$ is the vertical skirt factor of
Eq. 6.13. Eq. 6.11 is Eq. 3.12 with $G = G_0$: the linear spring is the small-strain spring.

**The key insight** [G p. 99]: the non-linear springs come directly from the linear elastic formulas: replace the
linear $G$ by the strain-dependent $G$ of Eq. 6.8, and find $\varepsilon_{q,eq}$ with the factors $\beta$.

**Worked example** [G p. 99, illustration]. $D = 8$ m, $L = 4$ m ($L/D = 0.5$), $\nu = 0.2$, $G_0 = 50$ MPa,
$\varepsilon_{q,\text{ref}} = 0.0005$, $\kappa = 0.7$.

1. $\hat h_1 = 13.68\times(1 - 2.62/4.08) = 4.90$, so $k^\text{skirt}_{v,LE} = 245$ MPa.
2. Eq. 6.13 with Table 6.2 gives $\beta_v = 0.411$ for the skirt.
3. A settlement of 8 mm is $s_z/D = 0.001$, so $\varepsilon_{q,eq} = 0.000411$.
4. $(0.822)^{0.7} = 0.871$, so $\chi/\chi_{LE} = 1/1.871 = 0.534$.
5. $k_v^\text{skirt} = 131$ MPa, and each metre of skirt carries $v = 131\,000\times0.008 = 1050$ kN/m instead of
   the linear 1960 kN/m.
6. The base spring ($\beta_v = 0.248$) keeps 62 % of its stiffness at the same settlement.

**Where the curve ends up (derivation worked in the guide)** [G p. 99]. The force–displacement curve
$v = \chi_{LE}s_z/[1 + (\beta_v|s_z/D|/\varepsilon_{q,\text{ref}})^\kappa]$ levels off at
$\chi_{LE}D\varepsilon_{q,\text{ref}}/\beta_v$ when $\kappa = 1$ and keeps rising like $s_z^{1-\kappa}$ when
$\kappa < 1$. **Neither limit is the soil's strength.**

*Video check (guide question 6)* [G p. 104]: at $s_z/D = 0.002$, $\varepsilon_{q,eq} = 0.000822$, ratio 1.644,
$1.644^{0.7} = 1.416$, so $\chi/\chi_{LE} = 1/2.416 = 0.41$.

---

## 15. Coupling springs and the solver (video scene S15)

For simplicity, the hm-coupling springs ($k_c^\text{skirt}$ and $k_c^\text{base}$ of Eqs 3.28–3.29) are made to
**degrade very fast**, so that they contribute little at larger displacements: their scaling factor is set to
**$\beta_c = 1000$**. The validation shows that this gives reasonably accurate global predictions [G p. 99].

For scale (worked in the guide, $\varepsilon_{q,\text{ref}} = 0.0005$, $\kappa = 0.7$) [G p. 99]: the coupling
stiffness halves at a normalised displacement of only $5\times10^{-7}$, keeps 2.4 % of its value at $10^{-4}$ and
0.5 % at $10^{-3}$.

*Is that acceptable?* (Explanation added in the video, building on [G pp. 97, 99, 102].) The coupling springs'
secant stiffness does not follow $G/G_0$, so no single $\beta$ fits. Removing them almost at once only matters at
displacements where they are small next to the main springs, and the test is the global response, which stays
reasonably accurate; the price shows in the H-coupling response (Section 18).

**Solving the model** [G p. 99]. Because the springs now depend on the displacements, oxCaisson-NLE applies the
external load in increments and solves equilibrium iteratively with the **Newton–Raphson method** of Chapter 2
(Algorithm 1). The video animates the idea on our vertical curve (our calculation): for $V/G_0D^2 = 0.004$, the
linear guess $s_z/D = 0.00101$ is out of balance; following the tangent to the applied load and re-reading the true
spring force converges to $s_z/D = 0.00246$ in four to five iterations.

*Video check:* oxCaisson-NLE can't be solved in one linear step because $\chi$ depends on $\varepsilon_{q,eq}$, which
depends on the displacement being solved for.

---

## 16. The scaling-factor dataset (video scene S16)

The best-fit factors were found by LS regression for the 3DFE dataset of **thesis Table 6.1** [S18 Table 6.1;
G pp. 99–100]:

| Parameter | Values analysed |
|---|---|
| $L/D$ | 0, 0.25, 0.5, 1, 2 |
| $\nu$ | 0, 0.2, 0.4, 0.49 |
| $\kappa$ (the table's header says $\alpha$, but these are the $\kappa$ values) | 0.4, 0.7, 1 |
| $\varepsilon_{q,\text{ref}}$ | 0.0001, 0.0005, 0.002 |

That is $5\times4\times3\times3 = 180$ combinations (count worked in the guide). **$\varepsilon_{q,\text{ref}}$ was
found to have a negligible effect on $\beta$**, so the factors depend only on $L/D$, $\nu$ and $\kappa$ [G p. 100].

**Why $\varepsilon_{q,\text{ref}}$ drops out (derivation worked in the guide)** [G p. 100]. Take a solution of the
caisson problem for reference strain $\varepsilon_{q,\text{ref}}$, and multiply all displacements by a constant $c$
while using $c\,\varepsilon_{q,\text{ref}}$. Every strain is multiplied by $c$, so
$\varepsilon_q/\varepsilon_{q,\text{ref}}$, and hence every current modulus, is unchanged. The stresses are therefore
multiplied by $c$, and equilibrium still holds because the soil is weightless. So the reaction at displacement $cs$
in the new soil is $c$ times the reaction at $s$ in the old one, and the secant stiffness depends on the displacement
only through $s/\varepsilon_{q,\text{ref}}$: exactly the form of Eq. 6.9 with a $\beta$ free of
$\varepsilon_{q,\text{ref}}$. In the same way $G_0$ only scales all stresses. The small residual effect seen in the
thesis is numerical.

**Trends** [S18 Figs 6.7–6.10; G p. 100] ($\kappa = 0.7$ for the $\nu$ trends, $\nu = 0.2$ for the $\kappa$ trends):

- For skirt and base alike, $\beta_v, \beta_q, \beta_h$ **fall** as $L/D$ grows, while $\beta_m$ **rises**. All four
  rise with $\kappa$.
- Skirt (Fig. 6.7): $\beta_v$ and $\beta_h$ generally rise with $\nu$; $\beta_q$ does not depend on $\nu$; $\beta_m$
  shows no consistent trend.
- Base (Fig. 6.8): $\beta_v$ falls with $\nu$; $\beta_q$ does not depend on $\nu$; $\beta_h$ rises marginally with
  $\nu$ (the thesis text writes $\beta_h^\text{skirt}$ here, but the sentence is about the base factors); $\beta_m$
  shows no consistent trend.

**A physical reading** [G p. 101, interpretation, not from the thesis]. A short caisson loads a compact zone of soil,
so a given $s/D$ strains it hard; as $L/D$ grows, the deformation spreads over more soil and $\beta_v, \beta_q,
\beta_h$ settle towards a long-caisson value, like a pile slice. In rotation, a slice at depth $z$ also moves sideways
by about $\theta z$, so the strain per unit rotation grows with $L/D$, which fits the rising, straight-line $\beta_m$.
Torsion strains a thin zone next to the wall: in elasticity the shear strain round a twisted cylinder decays like
$1/r^2$, but round an axially pushed one only like $1/r$, which is why the torsional factors are large.

---

## 17. Formulas for $\beta$: Eqs 6.13–6.14 (video scene S17)

Two functional forms fit all the factors. They answer: what is $\beta$ for a given $L/D$, $\nu$ and $\kappa$?
Eq. 6.14 is used for $\beta_m$ (skirt and base) and Eq. 6.13 for the rest [S18 Eqs 6.13–6.14; G p. 100]:

$$\hat\beta_1 = (a_1+a_2\nu+a_3\kappa) + \frac{a_4+a_5\nu+a_6\kappa}{(a_7+a_8\nu+a_9\kappa)\,L/D+1} \qquad (6.13)$$

$$\hat\beta_2 = (a_1+a_2\nu+a_3\kappa) + (a_4+a_5\nu+a_6\kappa)\,L/D \qquad (6.14)$$

where $a_1,\dots,a_9$ are constants fitted by LS regression (Tables 6.2 and 6.3), and every bracket is linear in
$\nu$ and $\kappa$.

**How to read them (worked in the guide)** [G p. 100]. Eq. 6.13 equals the sum of the first two brackets at
$L/D = 0$ and falls towards the first bracket alone as $L/D$ grows; the second term has halved when
$L/D = 1/(a_7+a_8\nu+a_9\kappa)$. That matches the falling $\beta_v, \beta_q, \beta_h$. Eq. 6.14 is a straight line in
$L/D$, matching the rising $\beta_m$.

**Thesis Table 6.2** (constants for Eq. 6.13) [S18 Table 6.2; G p. 101]. Each cell lists one bracket's constant,
$\nu$ coefficient and $\kappa$ coefficient.

| Factor | $a_1, a_2, a_3$ | $a_4, a_5, a_6$ | $a_7, a_8, a_9$ |
|---|---|---|---|
| $\beta_v^\text{skirt}$ | 0.066, 0.072, 0.032 | 0.158, 0.252, 0.82 | 7.63, −1.17, −6.16 |
| $\beta_q^\text{skirt}$ | 0.367, 0, 0.424 | 0.141, 0, 1.25 | 3.04, 0, 6.01 |
| $\beta_h^\text{skirt}$ | 0.038, −0.028, 0.116 | −0.125, 0.316, 1.22 | 2.13, 1.03, 2.21 |
| $\beta_v^\text{base}$ | 0.092, −0.041, 0.1 | 0.062, −0.076, 0.351 | 5.99, 5.40, −4.04 |
| $\beta_q^\text{base}$ | 0.371, 0, 0.271 | 0.228, 0, 0.379 | 8.97, 0, 5.03 |
| $\beta_h^\text{base}$ | 0.04, 0.007, 0.35 | −0.035, 0.238, 0.762 | 2.96, 2.09, 4.85 |

**Thesis Table 6.3** (constants for Eq. 6.14) [S18 Table 6.3; G p. 101]:

| Factor | $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_6$ |
|---|---|---|---|---|---|---|
| $\beta_m^\text{skirt}$ | 0.402 | 0.005 | 0.379 | 0.13 | 0.007 | −0.05 |
| $\beta_m^\text{base}$ | 0.323 | −0.157 | 0.142 | 0.265 | 0.22 | 0.33 |

The fitted curves match the computed factors reasonably well (dashed lines in Figs 6.7–6.10) [G p. 101].

**Worked example** [G p. 101, illustration using the thesis's tables]: $\beta_v^\text{skirt}$ for $L/D = 0.5$,
$\nu = 0.2$, $\kappa = 0.7$.

- First bracket: $0.066 + 0.0144 + 0.0224 = 0.1028$.
- Numerator: $0.158 + 0.0504 + 0.574 = 0.7824$.
- Denominator: $(7.63 - 0.234 - 4.312)\times0.5 + 1 = 2.542$.
- So $\beta_v = 0.1028 + 0.7824/2.542 = 0.411$.

The skirt's vertical springs halve their stiffness at $s_z/D = 0.0005/0.411 = 0.0012$, about 10 mm for an 8 m
caisson.

**All eight factors at $\nu = 0.2$, $\kappa = 0.7$** [G p. 101, computed in the guide; illustration]. There is no
skirt at $L/D = 0$.

| Factor | $L/D = 0$ | 0.5 | 1 | 2 | half-stiffness $s/D$ or $\theta$ at $L/D = 0.5$ |
|---|---|---|---|---|---|
| $\beta_v^\text{skirt}$ | n/a | 0.411 | 0.294 | 0.212 | 0.00122 |
| $\beta_q^\text{skirt}$ | n/a | 0.884 | 0.787 | 0.729 | 0.00057 |
| $\beta_h^\text{skirt}$ | n/a | 0.383 | 0.276 | 0.204 | 0.00131 |
| $\beta_m^\text{skirt}$ | n/a | 0.717 | 0.765 | 0.861 | 0.00070 |
| $\beta_v^\text{base}$ | 0.446 | 0.248 | 0.210 | 0.185 | 0.00202 |
| $\beta_q^\text{base}$ | 1.054 | 0.629 | 0.597 | 0.580 | 0.00080 |
| $\beta_h^\text{base}$ | 0.832 | 0.411 | 0.357 | 0.324 | 0.00122 |
| $\beta_m^\text{base}$ | 0.391 | 0.661 | 0.931 | 1.471 | 0.00076 |

The code in `ch06_common.py` (`beta()`) reproduces every value in this table.

**Watch out** [G p. 102]. The thesis lists $\alpha$ among the arguments of Eqs 6.13–6.14, but the formulas use
$\kappa$. Use the formulas only inside the calibrated ranges ($L/D \le 2$, $\kappa = 0.4$–$1$, $\nu = 0$–$0.49$):
for example, the $\beta_v^\text{skirt}$ decay coefficient $7.63 - 1.17\nu - 6.16\kappa$ falls to zero at
$\kappa \approx 1.15$–$1.24$ (worked in the guide), beyond which Eq. 6.13 can blow up.

*Video check:* at $L/D = 0$ the denominator is 1, so $\beta_v^\text{base} = $ bracket 1 + bracket 2 $= 0.446$.

---

## 18. Validation and speed (video scene S18)

oxCaisson-NLE is the non-linear elastic version of oxCaisson: its springs follow Eq. 6.10, with equivalent strains
from the $\beta$ of Eqs 6.13–6.14 and Tables 6.2–6.3 [S18 §6.3.5; G p. 102]. **Thesis Fig. 6.11** compares its global
predictions with the 3DFE results of Fig. 6.2 ($L/D = 0.5$, $\nu = 0.2$, $\varepsilon_{q,\text{ref}} = 0.0005$,
$\kappa = 0.7$). They agree **very well**, a little less so for the **H-coupling** response (Fig. 6.11f), which is
where the crude treatment of the coupling springs ($\beta_c = 1000$) would be expected to show [G p. 102,
interpretation].

**The key advantage is efficiency** [G p. 102]: the 3DFE results of Fig. 6.11 took **5 hours**, the oxCaisson-NLE
predictions **2 seconds**, a computational time saving of **99.99 %** ($1 - 2/18\,000 = 0.9999$, worked in the guide).

*Why this matters (added in the video):* design means hundreds of analyses (load cases, soil profiles, sizes); at
5 hours each that is weeks, at 2 seconds it is minutes. *Video check:* $18\,000/2 = 9\,000$ oxCaisson-NLE runs fit in
the time of one 3DFE run.

---

## 19. Discussion (video scene S19)

The non-linear springs are simply **scaled versions of the soil element's stress–strain behaviour**: Eqs 6.8 and 6.9
share one functional form. Site-specific springs can therefore be built directly from laboratory tests on soil
samples, which should give more realistic predictions in the field [S18 §6.4; G p. 102].

**Comparison with previous work** [S18 §6.4.1; G p. 102]. For laterally loaded piles in undrained soil
($\nu = 0.49$), Bransby (1999) proposed a lateral factor $\beta_h^\text{skirt}$ of 0.14–0.5, depending on the
non-linearity of the soil law, and Zhang & Andersen (2017) a constant $1/2.8 = 0.36$, assuming elastic displacement
only. Eq. 6.13 with Table 6.2 gives 0.13–0.26 for $\nu = 0.49$ and $L/D = 2$, depending on $\kappa$ (worked in the
guide: 0.135, 0.200 and 0.257 for $\kappa = 0.4$, 0.7 and 1), closer to Bransby's values. The disparity is probably
due to the very different constitutive laws used in the three studies.

*Who's right?* (Explanation added in the video.) A scaling factor only has meaning together with the stress–strain law
it was derived with; comparing the numbers alone is like comparing prices in different currencies.

**Strengths** [S18 §6.4.2; G p. 102]:

- To use any set of scaling factors, the laboratory data must first be expressed in the soil law the factors were
  derived with. Bransby's factors need the $a$ and $b$ of Eq. 6.3 fitted first. Here Eq. 6.8 is nearly the
  laboratory-standard Eq. 6.2, so only a conversion of the triaxial or simple shear strains to $\varepsilon_q$ is
  needed (Appendix A.2).
- **Example (from the thesis):** simple shear results with best-fit $\kappa = 0.7$ and $\gamma_\text{ref} = 0.0006$
  give spring parameters $\kappa = 0.7$ and $\varepsilon_{q,\text{ref}} = 0.0006/\sqrt3 \approx 0.00035$. For an
  undrained triaxial test fitted against axial strain, $\varepsilon_q = \varepsilon_a$, so the reference strain
  carries over unchanged (worked in the guide).
- Eq. 6.2 describes both sand and clay test results, so Eq. 6.10 works for both sand and clay profiles.

*Video check (guide question 3)* [G p. 104]: $\gamma_\text{ref} = 0.0009$, $\kappa = 0.8$ gives $\kappa = 0.8$ and
$\varepsilon_{q,\text{ref}} = 0.0009/\sqrt3 = 0.00052$.

---

## 20. Limitations (video scene S20)

[S18 §6.4.2; G p. 103]

1. **Uniaxial loading only.** The displacement scaling factors suit individual (uniaxial) loading only. They were
   calibrated in single-mode tests, and each spring softens with its own displacement only, whereas real soil softens
   under the combined strains of all the movements (reasoning added in the guide).
2. **Monotonic loading only, not cyclic.** A non-linear elastic spring unloads back down its loading curve, with no
   hysteresis and no permanent displacement (background). The video animates this: load up the curve, unload, and
   the spring slides straight back to zero.
3. **No upper bound, so no ULS.** The response has no strength cap (see the asymptotes under Eq. 6.10), so ultimate
   limit state conditions cannot be assessed. Most of the data used to calibrate Eq. 6.2 lie in the small-strain
   range, well before failure.

To address ULS, the next chapters explore a new class of Winkler models in which **linear elastic soil reactions are
coupled with plastic yield surfaces**, which represent the local failure states of the soil [G p. 103].

---

## 21. Summary (video scene S21)

The chapter in fourteen points [G p. 103]:

1. Small strain means $\varepsilon_e \approx 10^{-6} \le \varepsilon \le 10^{-3}$; soil stiffness falls most in this
   range, so oxCaisson-LE is reliable only at low loads.
2. Stiffness degradation: $G/G_0 = 1/[1 + (\gamma/\gamma_\text{ref})^\kappa]$ (Darendeli 2001); $\kappa = 1$ is
   Hardin & Drnevich (1972). $\gamma_\text{ref}$ is the strain at half stiffness and $\kappa$ the steepness; typical
   $\kappa$ is 0.5–1.
3. p-y curves of piles are scaled soil stress–strain curves (Bransby 1999; Zhang & Andersen 2017), but those scalings
   are plane-strain and lateral-only.
4. The 3D model uses $q = \sqrt{3J_2}$ and $\varepsilon_q = \sqrt{4J_2^e/3}$; triaxial
   $\varepsilon_q = \tfrac23|\varepsilon_a - \varepsilon_r|$, simple shear $\varepsilon_q = |\gamma|/\sqrt3$. With
   constant $\nu$, the bulk modulus degrades with $G$.
5. 3DFE dataset: $L/D = 0$–$2$, $\nu = 0$–$0.49$, $\varepsilon_{q,\text{ref}} = 0.0001$–$0.002$, $\kappa = 0.4$–$1$;
   a single C3D8 element reproduces Eq. 6.8 (Fig. 6.1).
6. Global responses are non-linear and the HM-coupling responses are no longer equal.
7. Each spring's normalised secant stiffness $\chi/\chi_{LE}$ is $G/G_0$ evaluated at $\varepsilon_{q,eq} = \beta\times$
   normalised displacement, with separate $\beta$ for skirt and base. The coupling springs do not follow $G/G_0$ and
   get $\beta_c = 1000$.
8. Non-linear spring: $\chi = \chi_{LE}/[1 + (\varepsilon_{q,eq}/\varepsilon_{q,\text{ref}})^\kappa]$, for example
   $k_v^\text{skirt}$ from $\hat h_1(10.8, 14.4, 4.2, 5.2, 5, 5.8)\,G_0$.
9. $\beta$ depends only on $L/D$, $\nu$, $\kappa$; Eq. 6.13 (Table 6.2) fits $\beta_v, \beta_q, \beta_h$ and Eq. 6.14
   (Table 6.3) fits $\beta_m$.
10. $\beta_v, \beta_q, \beta_h$ fall with $L/D$, $\beta_m$ rises; all rise with $\kappa$.
11. oxCaisson-NLE matches 3DFE very well (less so for H-coupling): 2 seconds against 5 hours, a 99.99 % saving.
12. $\beta_h^\text{skirt}$ for $\nu = 0.49$, $L/D = 2$ is 0.13–0.26, against 0.14–0.5 (Bransby) and 0.36 (Zhang &
    Andersen).
13. Laboratory parameters carry over directly: same $\kappa$, and $\varepsilon_{q,\text{ref}} = \gamma_\text{ref}/\sqrt3$
    from simple shear (0.0006 gives about 0.00035).
14. Limits: uniaxial and monotonic loading only, and no ULS; Chapters 7 onwards add plastic yield surfaces.

---

## Check your understanding

The guide's eight questions [G p. 104], with its answers in brief:

1. **Why do all the curves of Eq. 6.2 pass through one point, and what does $\kappa$ change?** At
   $\gamma = \gamma_\text{ref}$, $(\gamma/\gamma_\text{ref})^\kappa = 1$ for any $\kappa$, so $G/G_0 = 0.5$. $\kappa$
   sets the steepness there (slope $-\kappa/4$ per unit of $\ln\gamma$): a small $\kappa$ softens earlier but more
   gradually. (Video scene S04.)
2. **Why is the 3D soil model written with $\varepsilon_q$ rather than $\gamma$?** $\gamma$ depends on the chosen
   axes, whereas $\varepsilon_q$ is an invariant, so the stiffness of a point does not depend on the coordinate
   system. It also converts simply from triaxial and simple shear strains. (S08.)
3. **A simple shear test gives $\gamma_\text{ref} = 0.0009$ and $\kappa = 0.8$. What goes into oxCaisson-NLE?**
   $\kappa = 0.8$ and $\varepsilon_{q,\text{ref}} = 0.0009/\sqrt3 = 0.00052$. (S10, S19.)
4. **What does a large $\beta$ mean physically?** A large representative strain per unit normalised displacement: the
   deformation is concentrated in a small zone, so the spring softens early; its stiffness halves at
   $s/D = \varepsilon_{q,\text{ref}}/\beta$. (S13.)
5. **Why does $\beta$ not depend on $\varepsilon_{q,\text{ref}}$?** In weightless soil whose moduli depend only on
   $\varepsilon_q/\varepsilon_{q,\text{ref}}$, scaling $\varepsilon_{q,\text{ref}}$ and all displacements by one factor
   scales strains and stresses by that factor and leaves the moduli unchanged. (S16.)
6. **With $\beta_v = 0.411$, $\varepsilon_{q,\text{ref}} = 0.0005$, $\kappa = 0.7$, what fraction of its linear
   stiffness does the vertical skirt spring keep at $s_z/D = 0.002$?** 0.41. (S14.)
7. **Why can oxCaisson-NLE not check ULS or cyclic loading?** Its reactions have no strength cap: for $\kappa < 1$
   they keep rising, for $\kappa = 1$ they level off at a value unrelated to the strength. Being elastic, it also
   unloads along its loading curve, with no hysteresis or permanent displacement. (S20.)
8. **Why were the coupling springs given $\beta_c = 1000$?** Their 3DFE secant stiffness does not follow $G/G_0$
   ($k_{cm}^\text{skirt}$ even changes sign), so no single $\beta$ fits. Making them degrade almost at once removes
   their contribution at larger displacements, and the validation shows the global predictions stay reasonably
   accurate. (S15.)

The video's own checks, with their answers, are given at the end of each section above.

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. PDF page = printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018).
  (Cited as G with its printed page numbers; Chapter 6 is on pp. 91–104.)

**Works cited by the thesis and mentioned in these notes** (author–year as the guide gives them; full details are in
the thesis's own reference list): Atkinson 2000; Hardin & Drnevich 1972; Fahey & Carter 1993; Darendeli 2001;
Vardanega & Bolton 2013, 2014; Oztoprak & Bolton 2013; API 2002; DNV 2013; Bransby 1999; Zhang & Andersen 2017;
Osman et al. 2007.

**Background material** (secant and tangent moduli, the hyperbolic stress–strain curve, deviatoric invariants and
von Mises stress, hypoelasticity, the bulk modulus formula, the Maxwell–Betti reciprocal theorem, least-squares
fitting, the Newton–Raphson method, the grain-contact picture of softening, mobilisable strength design) is standard
textbook content written out in this course or in the guide; no textbook page numbers are given, because they could
not be checked here.

**Our calculations** come from [`part1/ch06/ch06_common.py`](../part1/ch06/ch06_common.py). They are illustrations,
not results of the thesis.
