# Part I, Chapter 8 — A recipe for convex failure envelopes

*Lecture notes to read alongside the video "Part I, Chapter 8: A recipe for convex failure envelopes"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, table, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 8.19]**, **[S18 Table 8.4]**, **[S18 Fig. 8.6]**, **[S18 Def. 8.5]**, **[S18 §8.6]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, table, figure, definition or section *as numbered in the thesis*. |
| **[G p. 129]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 129, where the item is explained. Chapter 8 is on guide pp. 118–142. |
| **[cited in S18, via G p. 130]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in the guide or in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation, check or number written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A picture or example with assumed numbers that only shows how an idea behaves. |
| **Our calculation** | A number or drawing computed for this course in `ch08_common.py` from the thesis's own tables (for example an HM section of the fitted $f_4$). The thesis prints the tables, not these particular numbers or pictures. |

**About thesis page numbers.** The guide gives the thesis's equation, table, figure, definition and section numbers,
but not the printed thesis page of each item. So every item below is cited by its thesis number together with the
**guide page** that explains it. If you have the thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** $V$, $H$, $M$, $Q$ are the vertical, horizontal, moment and torsional loads, with $H_x, H_y, M_x, M_y$
when two horizontal directions are needed. $V_0$, $H_0$, $M_0$ are the uniaxial capacities and
$\tilde V = V/V_0$, $\tilde H = H/H_0$, $\tilde M = M/M_0$ the normalised loads. $\bar\chi$ (for example $\bar V$,
$\bar H$, $\bar M$) is a **standardised** load (Eq. 8.19); $\chi_c$ is the centroid coordinate and $\chi_r$ the reach.
$\vec x$ is a point (a load state), $\vec s$ or $\vec y$ a direction, $\nabla f$ the gradient, $\nabla^2 f$ the
Hessian and $\mu$ an eigenvalue. $\mathbf A$, $\mathbf B$, $\mathbf V$, $\mathbf D$ are matrices; $\mathbf B$ is a
Gram matrix. $f_4$ and $f_6$ are the quartic and sextic forms of Eqs 8.24–8.25 and $a_i$ their coefficients.
$f_{\rm obj}$ is the least-squares objective (Eq. 8.21). $\vec P$ and $\vec S^{\,p}$ are the global loads and plastic
displacements, $g$ the plastic potential and $\delta\lambda$ the plastic multiplier (Eq. 8.14). SOS means "sum of
squares" and SDP "semidefinite program".

---

## Learning objectives

By the end of this chapter you should be able to:

1. use the words monomial, degree, homogeneous polynomial and ellipsoid precisely (Eq. 8.1, Definitions 8.1–8.3);
2. state Model A, Model B and the HM-based formula (Eqs 8.2–8.6) and say what is wrong with each;
3. test a function for convexity three ways: chords (Eq. 8.7), tangents (Eq. 8.8) and the Hessian (Eq. 8.9);
4. explain why an implicit integrator needs the yield *function*, not just the yield *surface*, to be convex;
5. show that Model A (Eq. 8.2) is convex only for $0.21 \le \tilde V \le 0.79$ (Eq. 8.10);
6. say what "well-behaved" means and why Eq. 8.11 is not;
7. write a polynomial as a sum of squares with a Gram matrix, and explain SOS-convexity and semidefinite programming;
8. derive Eq. 8.16 from the laws of thermodynamics and show why a convex yield function with associated flow
   satisfies it (Eqs 8.13–8.18);
9. carry out the five-step recipe (Eqs 8.19–8.23) and read Tables 8.1–8.6;
10. check the certificates of Eqs 8.26–8.27 by hand.

---

## 0. What the chapter is for (video scene 0)

Chapter 7 produced failure envelopes as **clouds of computed points**. To use an envelope in a design method, as the
yield surface of a spring or of a macro-element model, it has to be written as a **formula** $f(\vec P)$ with $f = 0$
on the envelope [G p. 118]. For decades such formulas were hand-crafted, one shape and one load space at a time. Many
turn out to be non-convex, or misbehave numerically: they become complex-valued for some loads or blow up at others
[G p. 118].

This chapter replaces the craft with a **recipe**. It fits a special kind of polynomial, an *SOS-convex* polynomial,
to the envelope data by convex optimisation. The result is guaranteed to be globally convex and smooth, and, when used
as a plastic potential with associated flow, thermodynamically consistent [G p. 118]. The chapter first builds the
vocabulary (polynomials, convexity, well-behaved functions, sums of squares, thermodynamic consistency), then gives the
five steps, applies them to the Chapter 7 footing and caisson and to the classical Model B envelope, and ends with the
"proof by squares" that certifies convexity. **Chapter 9 uses this recipe** to write the yield surfaces of the
oxCaisson-LEPP springs [G p. 118].

The main ideas, as the guide lists them [G p. 118]:

- Existing formulas fall into two families, "quasi-ellipsoid" (Models A and B) and "HM-based" (Vulpe et al. 2014 and
  successors). Neither is globally convex, and the HM-based ones are often not even real-valued.
- A function is convex when the chord between two points of its graph never dips below the graph; for a smooth
  function this is the same as a positive semidefinite Hessian everywhere.
- Convexity matters twice: implicit stress-integration algorithms rely on it, and with associated flow it guarantees
  that plastic work is never negative.
- Proving convexity of a general polynomial of degree 4 or more is intractable, but a sum of squares is obviously
  non-negative, and finding one is a semidefinite program.
- Asking the Hessian condition $\vec s^{\top}\nabla^2 f(\vec x)\vec s$ to be SOS turns curve fitting with a convexity
  guarantee into a convex optimisation problem, and the answer comes with its own certificate.

---

## 1. Polynomial vocabulary (video scene 1)

**Definition 8.1 (polynomial)** [S18 Def. 8.1; G p. 119]. A polynomial $f(x_1,\dots,x_n):\mathbb R^n\to\mathbb R$ is a
finite linear combination of monomials:

$$f(x_1,\dots,x_n)=\sum_{a_1,\dots,a_n} b_{a_1,\dots,a_n}\,x_1^{a_1}\cdots x_n^{a_n}\qquad\textbf{[S18 Eq. 8.1; G p. 119]}$$

Here $x_1,\dots,x_n$ are the variables (later the standardised loads), $a_1,\dots,a_n$ are non-negative integer
exponents, the sum runs over a finite set of such $n$-tuples, and $b_{a_1,\dots,a_n}$ is the real coefficient of the
monomial $x_1^{a_1}\cdots x_n^{a_n}$.

A **monomial** is a single product of powers, such as $x_1^2x_3x_5^3$. Its **degree** is the sum of its exponents:
$2+1+3 = 6$. The degree of a polynomial is the degree of its highest-degree monomial [G p. 119].

In plain words, a polynomial uses only adding, subtracting and multiplying: no square roots, fractional powers,
absolute values or division. That is exactly why polynomials are attractive as envelope formulas: they are defined,
real-valued and infinitely smooth for every load, positive or negative, and their derivatives are again polynomials
[G p. 119].

**Definition 8.2 (homogeneous polynomial)** [S18 Def. 8.2; G p. 119]. Every monomial has the same degree. Example:
$x^4 + x^2yz + xy^2z + x^2z^2 + y^2z^2 + z^4$ is homogeneous of degree 4.

**Two properties used later (Background, G p. 119).** If every term has degree $d$, then $f(t\vec x) = t^d f(\vec x)$:
once you know where the level set $f = 1$ is in one direction, you know $f$ along the whole ray. And if $d$ is even,
$f(-\vec x) = f(\vec x)$: the level set is centrally symmetric about the origin. Both facts shape the recipe of
Section 16 below.

---

## 2. The ellipsoid (video scene 2)

**Definition 8.3 (ellipsoid)** [S18 Def. 8.3; G p. 119]. An ellipsoid is a **bounded** quadric surface: the 0-level
set of a homogeneous polynomial of degree two that is bounded, so that it fits inside a large enough sphere.
"Bounded" rules out the other quadrics, such as cylinders, cones and hyperboloids, which run off to infinity.

**A careful note (Worked here, G p. 119).** Strictly, the zero set of a homogeneous quadratic on its own is a cone or a
single point. The ellipsoid is its level set at 1, that is, the 0-level set of the quadratic *minus 1*. That is exactly
how Eq. 8.12 writes it (Section 12).

---

## 3. Existing formulas, group 1: Model A (video scene 3)

Most formulas in the literature fall into two groups; a few do not (for example Taiebat & Carter 2000) [G p. 119]. All
are written in normalised loads.

**Group 1, "quasi-ellipsoid" formulas** are non-homogeneous polynomials, or close relatives, in which most terms are of
degree two. They were made to fit the **cigar-shaped** envelopes found in experiments on shallow foundations on sand
(Nova & Montrasio 1991; Gottardi & Butterfield 1993; Gottardi et al. 1999; Cassidy 1999; Bienen et al. 2006) and on
clay (Martin & Houlsby 2000) [cited in S18, via G p. 120]. The cigar runs along the $\tilde V$ axis from 0 to 1: a
foundation on sand carries no horizontal load or moment at zero vertical load, and none at full vertical capacity
either.

**Model A** (Martin 1994), first used for experimental envelopes of a spudcan in clay [G p. 120]:

$$f(\tilde V,\tilde H,\tilde M)=\tilde H^2+\tilde M^2-16\tilde V^2(1-\tilde V)^2\qquad\textbf{[S18 Eq. 8.2; G p. 120]}$$

Setting $f = 0$ gives $\sqrt{\tilde H^2+\tilde M^2} = 4\tilde V(1-\tilde V)$ for $0\le\tilde V\le1$. Each horizontal
cross-section is a **circle** in the $\tilde H$–$\tilde M$ plane whose radius grows from 0 at $\tilde V = 0$ to 1 at
$\tilde V = 0.5$ and back to 0 at $\tilde V = 1$: a symmetric cigar [G p. 120].

**Worked example (Illustration, G p. 120).** At $\tilde V = 0.25$ the radius is $4\times0.25\times0.75 = 0.75$. So with
no moment the foundation fails when $\tilde H$ reaches 0.75; with $\tilde H = 0.6$ the moment capacity is
$\sqrt{0.75^2-0.6^2} = 0.45$.

---

## 4. Model B, and one envelope with three functions (video scene 4)

For a better fit to experiments, Martin (1994) and Martin & Houlsby (2000) modified Model A into **Model B** [G p. 120]:

$$f=\tilde H^2+\tilde M^2-2\bar e\tilde H\tilde M-\bar\beta^2\tilde V^{2\beta_1}(1-\tilde V)^{2\beta_2},\quad
\bar e=e_1+e_2\tilde V(\tilde V-1),\quad \bar\beta=\frac{(\beta_1+\beta_2)^{\beta_1+\beta_2}}{\beta_1^{\beta_1}\beta_2^{\beta_2}}
\qquad\textbf{[S18 Eq. 8.3; G p. 120]}$$

$e_1, e_2, \beta_1, \beta_2$ are fitting parameters; the best fit to the experiments was $e_1 = 0.518$, $e_2 = 1.18$,
$\beta_1 = 0.764$, $\beta_2 = 0.882$ [S18 Eq. 8.3; G p. 120]. $\bar e$ is the eccentricity (tilt) of the
cross-sections and varies with $\tilde V$; $\bar\beta$ is a scaling constant.

**Two changes, two jobs** [G p. 120]. The $\tilde H\tilde M$ cross term tilts each cross-section into an ellipse,
because $\tilde H$ and $\tilde M$ combined in one sense are resisted better than the same magnitudes in the opposite
sense. The exponents $\beta_1\ne\beta_2$ make the cigar **lopsided**, fatter towards one end.

**Where $\bar\beta$ comes from (Worked here, G pp. 120–121).** $\tilde V^{\beta_1}(1-\tilde V)^{\beta_2}$ peaks where
its logarithmic derivative $\beta_1/\tilde V - \beta_2/(1-\tilde V)$ vanishes, at $\tilde V^* = \beta_1/(\beta_1+\beta_2)$.
Its maximum is $\beta_1^{\beta_1}\beta_2^{\beta_2}/(\beta_1+\beta_2)^{\beta_1+\beta_2} = 1/\bar\beta$. So $\bar\beta$
rescales the cigar so that its widest section has radius 1. With the best-fit values $\bar\beta = 3.116$ (3.12 in the
guide) and $\tilde V^* = 0.764/1.646 = 0.464$, slightly below the middle. *Our calculation* in `ch08_common.py`
reproduces both.

Slightly modified versions of Model B became the yield surfaces of macro-element models for sand (Cassidy 1999; Byrne
2000; Cassidy et al. 2002, 2004) and clay (Martin 1994; Martin & Houlsby 2001) [cited in S18, via G p. 121].

**Numerical forms.** For numerical work Martin & Houlsby (2001) recommended [G p. 121]:

$$f=(\tilde H^2+\tilde M^2-2\bar e\tilde H\tilde M)^{\frac1{2\beta_2}}-\bar\beta^{\frac1{\beta_2}}\tilde V^{\frac{\beta_1}{\beta_2}}(1-\tilde V)\qquad\textbf{[S18 Eq. 8.4; G p. 121]}$$

$$f=\sqrt{\tilde H^2+\tilde M^2}-4\tilde V(1-\tilde V)\qquad\textbf{[S18 Eq. 8.5; G p. 121]}$$

**Same envelope, different function (Worked here, G p. 121).** Eq. 8.4 is Eq. 8.3 set to zero with both sides raised
to the power $1/(2\beta_2)$, so the envelope is unchanged, but the function's values and gradient *away from* the
envelope differ, and numerical algorithms use those. The gradient of Eq. 8.3 vanishes at the tip $\tilde V = 1$
(factor $(1-\tilde V)^{2\beta_2-1}$ with $2\beta_2>1$), so the normal is undefined there; Eq. 8.4 has the plain factor
$(1-\tilde V)$, whose gradient at the tip points along the $\tilde V$ axis.

**Squaring adds ghosts (Worked here, G p. 121).** The 0-level set of Eq. 8.2 is $\pm\sqrt{\tilde H^2+\tilde M^2}\pm
4\tilde V(1-\tilde V) = 0$. Inside $0\le\tilde V\le1$, Eqs 8.2 and 8.5 give the same cigar. Outside it,
$4\tilde V(1-\tilde V)$ is negative, and Eq. 8.2 also vanishes on two flaring funnels beyond the tips, while Eq. 8.5
does not. Squaring has added spurious branches.

---

## 5. Existing formulas, group 2: HM-based (video scene 5)

**Group 2, "HM-based" formulas** fit numerically computed envelopes (Vulpe et al. 2014; Vulpe 2015; Feng & Gourvenec
2015; Shen et al. 2016, 2017) [cited in S18, via G p. 121]. First a formula for the HM envelope at zero $V$ and $Q$ is
found; then $V$ and $Q$ are folded in by scaling the loads, $\tilde H^* = \tilde H/f_1(\tilde V,\tilde Q)$,
$\tilde M^* = \tilde M/f_2(\tilde V,\tilde Q)$ with $f_1(0,0) = f_2(0,0) = 1$. The simplest, from Vulpe et al. (2014):

$$f=|\tilde H^*|^a+(\tilde M^*)^a+2b\,\tilde H^*\tilde M^*-1,\qquad \tilde H^*=\frac{\tilde H}{1-\tilde V^{4.69}},\quad
\tilde M^*=\frac{\tilde M}{1-\tilde V^{2.12}}\qquad\textbf{[S18 Eq. 8.6; G p. 121]}$$

with $a = 2.13$ or $1.63$ and $b = -0.26$ or $-0.05$ depending on $\tilde V$ (the second pair for $\tilde V>0.5$).

**In plain words** [G p. 122]: at zero vertical load the HM envelope is a rounded "superellipse", tilted by the
$2b\tilde H^*\tilde M^*$ term. Vertical load shrinks it, because dividing by $1-\tilde V^{4.69}$ and $1-\tilde V^{2.12}$
inflates the scaled loads. Since $\tilde V^{4.69}$ stays tiny until $\tilde V$ is large, horizontal capacity hardly
drops until the vertical load is high, while moment capacity drops sooner.

**Four complaints** [S18 §8.3; G p. 122]:

1. no systematic, general way to build formulas for $n$-dimensional loading: each shape and load space is customised by
   hand;
2. HM-based formulas have numerical problems from fractional exponents combined with the scaling;
3. neither group is globally convex, which rules out efficient implicit integration;
4. neither is guaranteed thermodynamically consistent as a plastic potential.

**Five wishes for the new framework** [G p. 122]: **systematic** (no ad hoc steps), **general** (any $n$-dimensional
data), **convex** (guaranteed globally), **thermodynamically consistent** (as a plastic potential), **well-behaved**
(continuous and real-valued on all of $\mathbb R^n$, with continuous gradient and Hessian).

---

## 6. What "convex" means (video scene 6)

A **convex set** contains the whole straight segment between any two of its points: a disc, a ball, a smooth cigar;
not a crescent or a kidney [G p. 122]. A **convex function** is defined through its graph [G pp. 122–123]:

$$f\big(\lambda\vec x+(1-\lambda)\vec y\big)\le\lambda f(\vec x)+(1-\lambda)f(\vec y)\quad\forall\,\vec x,\vec y,\ 0\le\lambda\le1
\qquad\textbf{[S18 Eq. 8.7; G p. 122]}$$

$\vec x,\vec y$ are any two points of the domain (here, load states). As $\lambda$ runs from 0 to 1 the point
$\lambda\vec x+(1-\lambda)\vec y$ slides along the segment from $\vec y$ to $\vec x$. The left side is the height of the
graph; the right side the height of the **chord**. The domain must itself be convex, or the segment could leave it. The
definition is the standard one of Boyd & Vandenberghe (2004) [G p. 123].

**In plain words:** stretch a string between any two points on the graph; it never passes below. The graph is a bowl,
possibly with flat parts, never a hill, a saddle or a wave [G p. 123].

**Worked examples (Illustration, G p. 123).** For $f = x^2$, $x = -1$, $y = 3$, $\lambda = 0.5$: the graph at the
midpoint is 1 and the chord is 5. Now Model A along the $\tilde V$ axis, $f = -16\tilde V^2(1-\tilde V)^2$: $f(0) = 0$,
$f(0.2) = -0.4096$, and at the midpoint $f(0.1) = -0.1296$, but the chord is at $-0.2048$. The graph is *above* the
chord, so **Eq. 8.2 is not a convex function**, and this one pair of points proves it.

---

## 7. Tangents stay below: the first-order condition (video scene 7)

For a differentiable $f$ [G p. 123]:

$$f(\vec y)\ge f(\vec x)+\nabla f(\vec x)^{\top}(\vec y-\vec x)\qquad\textbf{[S18 Eq. 8.8; G p. 123]}$$

$\nabla f(\vec x)$ is the gradient (on a yield surface, the outward normal); $\nabla f^{\top}(\vec y-\vec x)$ is the
slope towards $\vec y$ times the distance; the right side is the tangent plane at $\vec x$ evaluated at $\vec y$.

**Why it follows from Eq. 8.7 (Worked here, G pp. 123–124).** Put $\lambda = 1-t$:
$f(\vec x+t(\vec y-\vec x))\le(1-t)f(\vec x)+tf(\vec y)$. Subtract $f(\vec x)$, divide by $t$, and let $t\to0$: the left
side becomes the directional derivative $\nabla f(\vec x)^{\top}(\vec y-\vec x)$, which is Eq. 8.8. The reverse also
holds.

**Worked example (Illustration, G p. 124).** For $x^2$ at $x = 1$ the tangent is $2y-1$ and the gap is
$y^2-(2y-1) = (y-1)^2$: **a perfect square**, so never negative. Writing a quantity as a sum of squares is the simplest
proof that it is never negative, and that idea drives the whole chapter. Eq. 8.8 returns in Eq. 8.17 (Section 15).

---

## 8. The Hessian and the second-order condition (video scene 8)

The Hessian $\nabla^2 f(\vec x)$ is the symmetric $n\times n$ matrix of second partial derivatives
$\partial^2 f/\partial x_i\partial x_j$. The test [G p. 124]:

$$\vec y^{\top}\nabla^2 f(\vec x)\,\vec y\ge0\qquad\textbf{[S18 Eq. 8.9; G p. 124]}$$

for every point $\vec x$ and every **direction** $\vec y$. A symmetric matrix is **positive semidefinite** (PSD) if
$\vec y^{\top}\mathbf A\vec y\ge0$ for every $\vec y$, and positive definite if $>0$ for every non-zero $\vec y$. Eq. 8.9
says the Hessian is PSD everywhere; one check is that all its eigenvalues are non-negative.

**Why the Hessian measures convexity (Background, G p. 124).** Restrict $f$ to a line, $\varphi(t) = f(\vec x+t\vec y)$.
The chain rule gives $\varphi''(t) = \vec y^{\top}\nabla^2 f(\vec x+t\vec y)\vec y$. A one-variable function is convex
exactly when $\varphi''\ge0$, and a many-variable one is convex exactly when it is convex along every line. With
$c_i$ the components of $\vec y$ along the eigenvectors, $\vec y^{\top}\mathbf A\vec y = \sum\mu_i c_i^2$, non-negative
for all $\vec y$ exactly when every $\mu_i\ge0$.

**Two matrices (Illustration, G pp. 124–125).** $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ has eigenvalues 1 and 3:
positive definite. $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ has 3 and $-1$; the direction $(1,-1)$ gives $-2$. It is the
Hessian of the saddle $0.5x_1^2+2x_1x_2+0.5x_2^2$: $3t^2$ along $x_1 = x_2 = t$, $-t^2$ along $x_1 = -x_2 = t$. Quick
rule for $\begin{bmatrix}a&b\\b&c\end{bmatrix}$: PSD exactly when $a\ge0$, $c\ge0$ and $ac-b^2\ge0$.

**"Globally convex"** in this thesis means convex in the whole of $\mathbb R^n$, with $n$ the number of load components:
$n = 3$ for $(V,H,M)$, up to $n = 6$ for $(V,H_x,H_y,M_x,M_y,Q)$ [S18 §8.4; G p. 125].

---

## 9. Why computers need convexity (video scene 9)

In a macro-element model $f<0$ is elastic, $f = 0$ yielding and $f>0$ inadmissible. A convex yield function allows
efficient **implicit** integration algorithms such as the closest point projection method, CPPM (Simo & Taylor 1985)
[cited in S18, via G p. 125]. Panteghini & Lagioia (2014) and others reported instabilities when implicit algorithms
were used with yield functions that are not convex in their entire domain, **including where $f>0$** [G p. 125].

**How CPPM uses convexity (Background, G p. 125).** Each step assumes an elastic response and computes a trial state.
If it lies outside ($f>0$), a plastic correction returns it to the surface by solving non-linear equations, usually by
Newton's method; CPPM looks for the closest point on the surface, measured with the elastic stiffness. Those equations
use the gradient and Hessian of $f$, and the Newton iterates often lie outside the surface. If $f$ is convex everywhere
the closest point is unique and the iterations behave; if not, iterates can be pushed the wrong way.

**Yield surface versus yield function** [S18 §8.4; G p. 125]. The yield surface is the 0-level set of $f$; the set
$f\le0$ is a sublevel set. A convex yield *surface* does not mean $f$ is convex; but a convex $f$ always gives a convex
surface (Boyd & Vandenberghe 2004).

**Why (Worked here, G p. 125).** If $f(\vec x)\le0$ and $f(\vec y)\le0$, Eq. 8.7 gives
$f(\lambda\vec x+(1-\lambda)\vec y)\le0$. The converse fails because the surface records only where $f = 0$. Eqs 8.2 and
8.5 describe the same convex cigar, yet Eq. 8.2 is not a convex function and Eq. 8.5 is.

---

## 10. Model A fails the Hessian test; Eq. 8.5 passes (video scene 10)

With rows and columns in the order $(\tilde H,\tilde M,\tilde V)$ [G p. 126]:

$$\nabla^2 f=\begin{bmatrix}2&0&0\\0&2&0\\0&0&-32(6\tilde V^2-6\tilde V+1)\end{bmatrix}\qquad\textbf{[S18 Eq. 8.10; G p. 126]}$$

**Derivation (Worked here, G p. 126).** Each variable sits in its own term, so the matrix is diagonal. For the vertical
term, $\frac{d^2}{d\tilde V^2}\big[16(\tilde V^2-2\tilde V^3+\tilde V^4)\big] = 16(2-12\tilde V+12\tilde V^2) =
32(6\tilde V^2-6\tilde V+1)$, and the minus sign in $f$ gives the third entry.

The eigenvalues are 2, 2 and $-32(6\tilde V^2-6\tilde V+1)$. The quadratic has roots $(3\pm\sqrt3)/6 = 0.2113$ and
$0.7887$. Thesis **Fig. 8.1** plots the third eigenvalue over $0\le\tilde V\le1$: $-32$ at the ends, $+16$ at
$\tilde V = 0.5$ (values worked in the guide) [S18 Fig. 8.1; G p. 126]. So **Eq. 8.2 is convex only for
$0.21\le\tilde V\le0.79$**, which is why Eq. 8.5 is generally recommended for numerical modelling.

**In plain words** [G p. 126]: along $\tilde H$ and $\tilde M$, Eq. 8.2 is a bowl everywhere; along $\tilde V$ only in
the middle. Offshore wind foundations usually carry small vertical loads, exactly the region $\tilde V<0.21$ where the
test fails.

**Eq. 8.5.** Its Hessian eigenvalues are $0$, $8$ and $1/\sqrt{\tilde H^2+\tilde M^2}$ [S18 §8.4; G p. 126], so it is
convex except possibly on $\tilde H = \tilde M = 0$, where Eq. 8.7 can be used.

**Where they come from (Worked here, G p. 126).** With $r = \sqrt{\tilde H^2+\tilde M^2}$: the vertical part has
second derivative 8. For $r$, $\partial^2r/\partial\tilde H^2 = \tilde M^2/r^3$, $\partial^2r/\partial\tilde M^2 =
\tilde H^2/r^3$, $\partial^2r/\partial\tilde H\partial\tilde M = -\tilde H\tilde M/r^3$; this block has determinant 0
and trace $1/r$, so eigenvalues 0 (the radial direction, along which $r$ grows like the side of a cone) and $1/r$. On
the axis $r = 0$, the triangle inequality $\|\lambda\vec a+(1-\lambda)\vec b\|\le\lambda\|\vec a\|+(1-\lambda)\|\vec b\|$
*is* Eq. 8.7, so Eq. 8.5 is convex everywhere. Its weak point: the gradient is undefined at the tip of the cone. Eqs
8.3, 8.4 and 8.6 can be shown not to be globally convex [G p. 126].

**Proving convexity is the hard direction** [G pp. 126–127]. One counterexample disproves convexity. Proving it needs the
Hessian PSD over infinitely many points; no finite check, however large, is a proof. An analytical approach is needed,
and the rest of the chapter builds one in which the proof comes out together with the formula. A few 2D sections that
"look convex" prove nothing about the full surface or the function behind it.

---

## 11. Well-behaved functions (video scene 11)

A **well-behaved** function is continuous and real-valued on all of $\mathbb R^n$, with gradient and Hessian also
continuous and real-valued [S18 §8.5; G p. 127]. Continuity eases implementation; real values are needed to compare $f$
with zero (inside or outside?); the gradient and Hessian are needed wherever an integrator's iterates go.

The HM-based formulas tend not to be. For $\tilde V>0.5$, Eq. 8.6 uses $a = 1.63$, $b = -0.05$ [G p. 127]:

$$f=|\tilde H^*|^{1.63}+(\tilde M^*)^{1.63}-0.1\,\tilde H^*\tilde M^*-1,\qquad
\tilde H^*=\frac{\tilde H}{1-\tilde V^{4.69}},\ \tilde M^*=\frac{\tilde M}{1-\tilde V^{2.12}}\qquad\textbf{[S18 Eq. 8.11; G p. 127]}$$

Two defects [G p. 127]: (1) it is **not real-valued** for $\tilde M<0$ or $\tilde V<0$, since a negative number to a
fractional power is complex (the absolute value protects $\tilde H^*$ but not $\tilde M^*$); (2) the scaling creates a
**singularity** in $f$ and its gradient at $\tilde V = 1$, where both denominators vanish.

**Worked example (Illustration, G p. 127).** $\tilde V = 0.6$, $\tilde M = -0.1$: $1-0.6^{2.12} = 0.661$,
$\tilde M^* = -0.151$, and $(-0.151)^{1.63} = 0.018-0.042i$ (the principal value MATLAB returns). So $f$ is complex and
can't say inside or outside. As $\tilde V\to1$, $\tilde H^*$ grows without bound for any non-zero $\tilde H$. *Our
calculation* reproduces all three numbers.

**Note (Worked here, G p. 127):** by this definition even Eq. 8.5 is not quite well-behaved: on the $\tilde V$ axis
$\partial f/\partial\tilde H = \tilde H/\sqrt{\tilde H^2+\tilde M^2}$ jumps from $-1$ to $+1$, so the gradient is
undefined under pure vertical loading. Example 2 returns to this.

---

## 12. Ellipsoids, degrees and sums of squares (video scene 12)

Ideally an envelope formula is (1) globally convex, (2) well-behaved and (3) easy to extend to any number of loads.
Polynomials give (2) and (3) for free; the difficulty is (1) [G p. 128].

**Definition 8.4 (non-negative polynomial)** [S18 Def. 8.4; G p. 128]: $f(x_1,\dots,x_n)\ge0$ for all
$(x_1,\dots,x_n)\in\mathbb R^n$.

**The ellipsoid** meets all three wishes [G p. 128]:

$$\vec x^{\top}\mathbf A\,\vec x=1\qquad\textbf{[S18 Eq. 8.12; G p. 128]}$$

with $\vec x$ one component per load and $\mathbf A$ symmetric positive definite. $\mathbf A = {\rm diag}(1/a^2,1/b^2)$
gives $x^2/a^2+y^2/b^2 = 1$; off-diagonal entries tilt it, like Model B's cross term. The gradient is $2\mathbf A\vec x$,
so the Hessian is the **constant** matrix $2\mathbf A$: convex everywhere, checked with one matrix. Yet it is rarely
used: it can't form the pointed tips of a cigar or the skewed shapes of caisson envelopes [G p. 128].

**Raising the degree** adds expressiveness but makes convexity hard to prove (Ahmadi et al. 2013) [cited in S18, via G
p. 128]:

| Degree | Proving convexity |
|---|---|
| 1 | always convex (Hessian zero) |
| 2 | easy: one constant matrix PSD? |
| odd $\ge3$ | never convex |
| even $\ge4$ | NP-hard: no known algorithm decides it efficiently for every polynomial |

**Why odd degree $\ge3$ is never convex (Worked here, G p. 128).** Along a line on which the top-degree part doesn't
vanish, $f$ is a one-variable polynomial of odd degree $d$; its second derivative has odd degree $d-2\ge1$, so it turns
negative far out on one side.

**Definition 8.5 (sum of squares, SOS)** [S18 Def. 8.5; G p. 129]. A polynomial $f$ of degree $2m$ is SOS if
$f = \sum_{i=1}^k g_i^2$ with each $g_i$ of degree $m$. Then $f\ge0$ for every real input. Equivalently, $f$ is SOS iff
there is a PSD **Gram matrix** $\mathbf B$ with $f = \vec y^{\top}\mathbf B\vec y$, where
$\vec y = [1,x_1,\dots,x_n,x_1x_2,\dots,x_n^m]$ lists all monomials of degree up to $m$. A Cholesky factorisation
$\mathbf B = \mathbf V^{\top}\mathbf V$ shows why: $f = (\mathbf V\vec y)^{\top}(\mathbf V\vec y) = \|\mathbf V\vec y\|^2$,
and each entry of $\mathbf V\vec y$ is one $g_i$ [G p. 129].

**Worked example (Illustration, G pp. 129–130).** Is $x^2-2xy+2y^2$ ever negative? With $\vec y = [x,y]$,
$\mathbf B = \begin{bmatrix}1&-1\\-1&2\end{bmatrix}$, eigenvalues 0.38 and 2.62. Cholesky gives $\mathbf V$ with rows
$(1,-1)$ and $(0,1)$, so $f = (x-y)^2+y^2\ge0$. For degree 4 and higher the Gram matrix is **not unique**
($x^2\cdot y^2 = xy\cdot xy$), and that freedom is what a solver searches over.

**Background (G p. 130):** not every non-negative polynomial is SOS. Hilbert proved this in 1888; Motzkin's
$x^4y^2+x^2y^4-3x^2y^2+1$ is non-negative but not SOS. So SOS is sufficient, not necessary.

---

## 13. SOS-convex polynomials and semidefinite programming (video scene 13)

Convexity is $\vec s^{\top}\nabla^2 f(\vec x)\vec s\ge0$ for all $\vec x,\vec s$. For a polynomial this expression is
itself a polynomial in the $2n$ variables $(\vec x,\vec s)$. A tractable, **sufficient** condition is that it be SOS:
such $f$ are **SOS-convex** (Ahmadi & Parrilo 2012) [cited in S18, via G p. 130].

- SOS-convex implies convex, but not the reverse, except for univariate or quadratic polynomials [G p. 130].
- **Background (later results, not in the thesis, G p. 130):** Ahmadi & Parrilo (2013) showed that for homogeneous
  polynomials the two classes coincide exactly for two variables, for degree 2, or for degree 4 in three variables. The
  quartic $f_4(\bar V,\bar H,\bar M)$ is the last case, so the SOS restriction excludes no convex candidate; for $f_6$
  it may.
- Finding SOS-convex polynomials is a **semidefinite program** (Parrilo 2003): $\mathbf B\succeq0$ plus linear equality
  constraints on the coefficients [G p. 130].

**What an SDP is (Background, G p. 130).** It minimises a linear or convex quadratic function of unknowns, one of which
is a symmetric matrix, subject to linear equations and that matrix being PSD. The PSD matrices form a convex set (an
average of two is PSD), so an SDP is convex: any local optimum is global, and interior-point solvers find it reliably.
The equality constraints are linear because matching the coefficient of each monomial on both sides of
$f = \vec y^{\top}\mathbf B\vec y$ equates a coefficient of $f$ to a sum of entries of $\mathbf B$.

**Worked conversion (Illustration, G p. 130).** $f = x_1^4+ax_1^2x_2^2+x_2^4$:

$$\vec s^{\top}\nabla^2f\,\vec s=(12x_1^2+2ax_2^2)s_1^2+8a\,x_1x_2s_1s_2+(2ax_1^2+12x_2^2)s_2^2$$

With $\vec z = [x_1s_1,x_2s_2,x_1s_2,x_2s_1]$ the Gram diagonal is $12,12,2a,2a$. The cross term comes from two pairs,
so their entries $c$, $d$ satisfy $2c+2d = 8a$. The matrix splits into two $2\times2$ blocks, PSD iff $|c|\le12$ and
$|d|\le2a$. Such $c,d$ exist iff $0\le a\le6$. Ends: $x_1^4+x_2^4$ ($a = 0$) and $[(x_1+x_2)^4+(x_1-x_2)^4]/2$
($a = 6$); $a = 2$ gives $(x_1^2+x_2^2)^2$. The video draws the level sets $f = 1$ for $a = 0, 2, 6, 9$ (*Our
calculation*): at $a = 6$ the diagonal reach is $(2+6)^{-1/4} = 0.595$; at $a = 9$ the sides dent inwards.

---

## 14. Thermodynamic consistency (video scene 14)

A constitutive model is **thermodynamically consistent** if it can never violate the laws of thermodynamics [G p. 130].

- **Definition 8.6 (first law)** [S18 Def. 8.6; G p. 130]: for an isolated system, the change in internal energy
  equals the heat absorbed plus the work done on it.
- **Definition 8.7 (second law)** [S18 Def. 8.7; G p. 130]: for an isolated system, total entropy never decreases. The
  **Clausius–Duhem inequality** expresses it in continuum mechanics.

For **rate-independent** and **isothermal** deformation, as assumed in the thesis, the two laws combine into the
**dissipation inequality**: mechanical dissipation $\ge0$ (Ottosen & Ristinmaa 2005). For non-hardening elasto-plastic
materials it equals the rate of plastic work [G p. 130].

**Why (Background, G p. 131).** For isothermal processes Clausius–Duhem reduces to
$\gamma = \boldsymbol\sigma:\dot{\boldsymbol\varepsilon}-\rho\dot\psi\ge0$ ($\rho$ density, $\psi$ free energy per unit
mass). With $\boldsymbol\varepsilon = \boldsymbol\varepsilon^e+\boldsymbol\varepsilon^p$ and no hardening,
$\rho\dot\psi = \boldsymbol\sigma:\dot{\boldsymbol\varepsilon}^e$, so $\gamma = \boldsymbol\sigma:\dot{\boldsymbol\varepsilon}^p$.
In a macro-element, stress and strain become global loads and displacements.

A **macro-element** describes the whole foundation by its global loads and the **work-conjugate** displacements ($V$
with settlement, $H$ with sliding, $M$ with rotation) [G p. 131]. Then:

$$\dot W^p=\vec P\cdot\dot{\vec S}^{\,p}\ge0\qquad\textbf{[S18 Eq. 8.13; G p. 131]}$$

$$\delta\vec S^{\,p}=\delta\lambda\,\frac{\partial g}{\partial\vec P}\qquad\textbf{[S18 Eq. 8.14; G p. 131]}$$

$g$ is the plastic potential (its gradient gives the direction), $\delta\lambda\ge0$ the plastic multiplier (the size).
If $g = f$ the flow is **associated**: plastic displacement normal to the yield surface. In increments and normalised
quantities:

$$\tilde{\vec P}\cdot\delta\tilde{\vec S}^{\,p}\ge0\qquad\textbf{[S18 Eq. 8.15; G p. 131]}$$

and since $\delta\lambda\ge0$ this holds if

$$\tilde{\vec P}\cdot\frac{\partial g}{\partial\tilde{\vec P}}\ge0\qquad\textbf{[S18 Eq. 8.16; G p. 131]}$$

**Normalising doesn't change plastic work (Worked here, G p. 131).** With $\tilde P_i = P_i/c_i$, $c_i>0$, the chain
rule gives $\partial g/\partial\tilde P_i = c_i\,\partial g/\partial P_i$, so $\delta\tilde S_{p,i} = c_i\,\delta S_{p,i}$
and $\tilde P_i\,\delta\tilde S_{p,i} = P_i\,\delta S_{p,i}$. Eq. 8.15 is exactly Eq. 8.13 in increments.

---

## 15. Convex + associated flow ⇒ consistent (video scene 15)

Apply Eq. 8.8 to a convex potential $g$ with $\vec x = \tilde{\vec P}$ (on the surface, $f(\tilde{\vec P}) = 0$) and
$\vec y = \tilde{\vec P}_0$ (inside or on, $f(\tilde{\vec P}_0)\le0$), and rearrange [G p. 132]:

$$\nabla g(\tilde{\vec P})^{\top}(\tilde{\vec P}-\tilde{\vec P}_0)\ge g(\tilde{\vec P})-g(\tilde{\vec P}_0)\qquad\textbf{[S18 Eq. 8.17; G p. 132]}$$

With associated flow $g = f$, the right side is $0-f(\tilde{\vec P}_0)\ge0$, so

$$\nabla g(\tilde{\vec P})^{\top}(\tilde{\vec P}-\tilde{\vec P}_0)\ge0\qquad\textbf{[S18 Eq. 8.18; G p. 132]}$$

and $\tilde{\vec P}_0 = \vec 0$ (zero load) recovers Eq. 8.16. So with associated flow, Eq. 8.16 holds whenever the yield
function is globally convex [G p. 132].

**In plain words** [G p. 132]: a convex envelope lies behind each tangent plane, so the outward normal makes at most 90°
with the line from any safe state to the point. Zero load is safe, so the plastic displacement can't point backwards
against the load, and the foundation can't release energy by yielding. The video animates this angle around an
ellipse (*Illustration*).

**Worked example (Illustration, G p. 132).** Eq. 8.5 on $\tilde M = 0$, $\tilde H>0$: surface $\tilde H =
4\tilde V(1-\tilde V)$, $\nabla f = (8\tilde V-4,1,0)$, so $\tilde{\vec P}\cdot\nabla f = \tilde V(8\tilde V-4)+
4\tilde V(1-\tilde V) = 4\tilde V^2$: 1 at $\tilde V = 0.5$, 0.04 at $\tilde V = 0.1$. At 0.1 the vertical component
$-3.2$ means heave while sliding, so the vertical load does negative work, but the horizontal load does slightly more
positive work. The total vanishes only at the tip.

**A notched envelope (Illustration, G p. 132).** Along a line from zero load the boundary could be crossed outwards,
back in, and out again; at the re-entry the outward normal points back towards zero load, Eq. 8.16 fails, and the
second law is violated.

**Watch out** [G p. 132]: the guarantee needs **associated flow**, a **convex** yield function and **zero load inside
or on** the envelope (for a foundation with no tension capacity, on it, at the tip). With a shifted centroid
(Example 2), $\tilde{\vec P}_0 = \vec 0$ means the zero-load point, not the centroid.

---

## 16. The recipe, Steps 1 to 4 (video scene 16)

The five steps (thesis Section 8.6) [G p. 132]: (1) standardise the data; (2) choose an SOS-convex form; (3) fix the
uniaxial coefficients; (4) remove coefficients by symmetry; (5) solve a convex optimisation for the rest.

**Step 1: standardise** [G p. 133]:

$$\bar\chi=\frac{\chi-\chi_c}{\chi_r}\qquad\textbf{[S18 Eq. 8.19; G p. 133]}$$

$\chi$ is any load ($H_x, H_y, M_x, M_y, V$ or $Q$); $\chi_c$ the coordinate of the adopted **centroid**; $\chi_r$ the
distance from it to the envelope along the $\chi$ axis (thesis **Fig. 8.2**, drawn for an ellipsoid-shaped VHM
envelope) [S18 Fig. 8.2; G p. 133]. The standardised data cross each axis at $\pm1$.

Eq. 8.19 is **affine**, and composition with an affine map preserves convexity (Boyd & Vandenberghe 2004). In matrix form
$\bar{\vec\chi} = \mathbf D\vec\chi+\vec b$, and the Hessian with respect to $\vec\chi$ is
$\mathbf D^{\top}\nabla^2 f\,\mathbf D$, still PSD (Worked here, G p. 133). With the centroid at the origin and symmetric
capacities ($\chi_{0-} = -\chi_0$), $\chi_r = \chi_0$ and $\bar\chi = \tilde\chi$. Optional: round to one or two decimals
and drop duplicate rows, e.g. (0.4637, 0.2512) and (0.4649, 0.2488) both become (0.46, 0.25) [G p. 133].

**Step 2: choose the form.** An SOS-convex polynomial of even degree $2m$; only homogeneous ones are used, for
simplicity. For $m = 2$ and two variables [G p. 133]:

$$f(x_1,x_2)=x_1^4a_1+x_1^3x_2a_2+x_1^2x_2^2a_3+x_1x_2^3a_4+x_2^4a_5\qquad\textbf{[S18 Eq. 8.20; G p. 133]}$$

The envelope is $f = 1$ (or $f-1 = 0$), reached when one standardised load alone reaches $\pm1$.

**What homogeneity buys and costs (Worked here, G p. 133).** $f(t\vec u) = t^{2m}f(\vec u)$, so along any ray from the
centroid the envelope is crossed exactly once, at $t = f(\vec u)^{-1/(2m)}$: the capacity in any direction, directly.
The cost: $f(-\vec x) = f(\vec x)$, so every envelope is point-symmetric about its centroid (Example 2). The number of
monomials of degree $d$ in $n$ variables is $\binom{d+n-1}{n-1}$: 5 for Eq. 8.20, 15 and 28 for degrees 4 and 6 in three
variables, 462 for degree 6 in all six loads.

**Step 3: uniaxial loading** [G p. 134]. Every single-variable coefficient is 1: on the $x_1$ axis only $a_1x_1^4$
survives, and it equals 1 at $\pm1$ only if $a_1 = 1$. In Eq. 8.20, $a_1 = a_5 = 1$.

**Step 4: symmetry** [G p. 134]. If $f(x_1,x_2) = f(-x_1,x_2)$, then $f(x_1,x_2)-f(-x_1,x_2) = 2(a_2x_1^3x_2+a_4x_1x_2^3)$
must vanish, so $a_2 = a_4 = 0$ and $f = x_1^4+a_3x_1^2x_2^2+x_2^4$, with only $a_3$ left: exactly the form of Section 13.

---

## 17. Step 5: the convex optimisation (video scene 17)

$$f_{\rm obj}=\sum_{i=1}^k\big(f(\vec x_i)-1\big)^2\qquad\textbf{[S18 Eq. 8.21; G p. 134]}$$

$$\vec s^{\top}\big(\nabla^2f(\vec x)\big)\vec s\ \text{is SOS}\ \ \forall\,\vec x,\vec s\qquad\textbf{[S18 Eq. 8.22; G p. 134]}$$

$$\min_{a_1,\dots,a_n}f_{\rm obj}\quad\text{subject to Eq. 8.22}\qquad\textbf{[S18 Eq. 8.23; G p. 134]}$$

$k$ is the number of rows; $f(\vec x_i)-1$ is the residual of row $i$.

**Why it is convex (Worked here, G p. 134).** Each $f(\vec x_i)$ is linear in the coefficients, so $f_{\rm obj}$ is a
convex quadratic; the constraint (a PSD Gram matrix with linear equalities) is a convex set. The global best fit is
found with no initial guess and no local minima.

**In practice** [G p. 134]: most solvers can't take SOS constraints directly, so the MATLAB toolbox **YALMIP** (Löfberg
2004) converts the SOS program into an SDP automatically (Löfberg 2009); the examples use the **SeDuMi** solver (Sturm
1999) [cited in S18, via G pp. 134–135].

**Worked fit (Illustration, G p. 134).** $f = x_1^4+ax_1^2x_2^2+x_2^4$ through (0.9, 0.5), (0.5, 0.9), (0.8, 0.8):
residual $p_i+aq_i-1$ with $p_i = x_1^4+x_2^4$, $q_i = x_1^2x_2^2$; least squares gives
$a = \sum q_i(1-p_i)/\sum q_i^2 = 0.753$, residuals $-0.129, -0.129, +0.128$, $f_{\rm obj} = 0.0495$. The SOS
constraint ($0\le a\le6$) is inactive. A row at (0.55, 0.55) would need $a = 1/0.55^4-2 = 8.93$; the constraint binds at
$a = 6$, the quartic pinches in only to 0.595 on the diagonal, and the fit passes outside that point. A richer family
would be needed. *Our calculation* reproduces every number.

---

## 18. Example 1: the Chapter 7 footing and caisson (video scene 18)

Thesis Section 8.7 applies the recipe to two very different shapes, using YALMIP with SeDuMi [G p. 135].

**Step 1** [G p. 135]. The data are the **sequential swipe** results for the VHM envelopes of Chapter 7 (a swipe first
drives the foundation to failure in one direction, then swipes it in another displacement direction, so the load path
traces the envelope). Capacities are symmetric, so the centroid is $[0,0,0]$, the reach $[V_0,H_0,M_0]$ and
$\bar\chi = \tilde\chi$. Two datasets (surface, caisson), rounded to two decimals, duplicates removed.

**Step 2** [G p. 135]: homogeneous forms of degree 4 and 6 in three variables, with 15 and 28 terms:

$$f_4=\bar H^4a_1+\bar H^3\bar Ma_2+\bar H^2\bar M^2a_3+\bar H\bar M^3a_4+\bar M^4a_5+\bar H^3\bar Va_6+\bar H^2\bar M\bar Va_7
+\bar H\bar M^2\bar Va_8+\bar M^3\bar Va_9+\bar H^2\bar V^2a_{10}+\bar H\bar M\bar V^2a_{11}+\bar M^2\bar V^2a_{12}
+\bar H\bar V^3a_{13}+\bar M\bar V^3a_{14}+\bar V^4a_{15}\qquad\textbf{[S18 Eq. 8.24; G p. 135]}$$

$$f_6=\bar H^6a_1+\bar H^5\bar Ma_2+\dots+\bar M^6a_7+\bar H^5\bar Va_8+\dots+\bar V^6a_{28}\qquad\textbf{[S18 Eq. 8.25; G p. 135]}$$

(Eq. 8.25 in full lists all 28 sextic monomials in the order $\bar H^6,\bar H^5\bar M,\dots,\bar M^6$, then those with
$\bar V$, $\bar V^2$, … up to $\bar V^6$; see `F6_MONOS` in `ch08_common.py`.)

**Step 3** [G p. 135]: $a_1 = a_5 = a_{15} = 1$ in $f_4$; $a_1 = a_7 = a_{28} = 1$ in $f_6$.

**Step 4** [G p. 135]: reversing $H$ and $M$ together is the same problem seen from the other side,
$f(\bar V,\bar M,\bar H) = f(\bar V,-\bar M,-\bar H)$. Terms with an odd combined power of $\bar H$ and $\bar M$ vanish:
$a_6,a_7,a_8,a_9,a_{13},a_{14}$ in $f_4$ and $a_8$–$a_{13}$, $a_{19}$–$a_{22}$, $a_{26},a_{27}$ in $f_6$. So

$$f_4=\bar H^4+a_2\bar H^3\bar M+a_3\bar H^2\bar M^2+a_4\bar H\bar M^3+\bar M^4+a_{10}\bar H^2\bar V^2+a_{11}\bar H\bar M\bar V^2+a_{12}\bar M^2\bar V^2+\bar V^4$$

with six unknowns; $f_6$ keeps 13 [G p. 135]. **Note (Worked here, G p. 135):** every surviving term has an even power
of $\bar V$, so the envelopes are symmetric between compression and tension, which suits these data.

**Step 5 results.**

| Thesis Table 8.1 ($f_4$) | $a_2$ | $a_3$ | $a_4$ | $a_{10}$ | $a_{11}$ | $a_{12}$ |
|---|---|---|---|---|---|---|
| Surface | −0.36 | 0.9 | −1.43 | 0.4 | 0.84 | 1.64 |
| Caisson | 3.55 | 5.12 | 3.51 | 1.72 | 3.59 | 2.07 |

[S18 Table 8.1; G p. 136]

| Thesis Table 8.2 ($f_6$) | Monomial | Surface | Caisson |
|---|---|---|---|
| $a_2$ | $\bar H^5\bar M$ | −0.33 | 5.18 |
| $a_3$ | $\bar H^4\bar M^2$ | 1.22 | 11.9 |
| $a_4$ | $\bar H^3\bar M^3$ | −2.17 | 15.45 |
| $a_5$ | $\bar H^2\bar M^4$ | 2.34 | 11.96 |
| $a_6$ | $\bar H\bar M^5$ | −1.86 | 5.2 |
| $a_{14}$ | $\bar H^4\bar V^2$ | 0.03 | 2.72 |
| $a_{15}$ | $\bar H^3\bar M\bar V^2$ | 0.34 | 10.86 |
| $a_{16}$ | $\bar H^2\bar M^2\bar V^2$ | 1.1 | 17.27 |
| $a_{17}$ | $\bar H\bar M^3\bar V^2$ | 0.29 | 13.23 |
| $a_{18}$ | $\bar M^4\bar V^2$ | 0.84 | 4.21 |
| $a_{23}$ | $\bar H^2\bar V^4$ | 1.97 | 2.13 |
| $a_{24}$ | $\bar H\bar M\bar V^4$ | 1.52 | 2.93 |
| $a_{25}$ | $\bar M^2\bar V^4$ | 4.72 | 1.04 |

[S18 Table 8.2, transposed in the guide; G p. 136]

| Thesis Table 8.3: minimised $f_{\rm obj}$ | $f_4$ | $f_6$ |
|---|---|---|
| Surface | 36.96 | 31.05 |
| Caisson | 20.3 | 20.35 |

[S18 Table 8.3; G p. 136]

**What the thesis reports** [S18 Figs 8.3–8.5; G p. 136]. Figs 8.3 and 8.4 compare the VH, VM and HM envelopes of $f_4$
and $f_6$ with the 3DFE results (HM sections at $\tilde V = 0, 0.25, 0.5, 0.625, 0.75, 0.875$). Both approximate them
reasonably well, with a slight under-prediction of the caisson's VM envelope (Fig. 8.4b). Fig. 8.5 shows the complete
HM envelopes, properly defined in all quadrants. $f_6$ agrees better for the footing, $f_4$ marginally better for the
caisson (Fig. 8.4c), as Table 8.3 shows. The video draws HM sections of the fitted $f_4$ at
$\bar V = 0, 0.25, 0.5, 0.75$ from Table 8.1 (*Our calculation*); it does not reproduce the 3DFE points.

**Using the fitted formulas (Worked here, G p. 136).** At $\bar V = 0.5$, $\bar M = 0$, $f_4 = 1$ becomes
$\bar H^4+0.25a_{10}\bar H^2-0.9375 = 0$, a quadratic in $\bar H^2$: $\bar H = 0.959$ for the footing ($a_{10} = 0.4$)
and $0.881$ for the caisson ($a_{10} = 1.72$). Along $\bar H = \bar M = t$, $f_4 = t^4(2+a_2+a_3+a_4)$; along
$\bar H = -\bar M = t$, $f_4 = t^4(2-a_2+a_3-a_4)$. Footing brackets 1.11 and 4.69 give reaches 0.974 and 0.680;
caisson 14.18 and 0.06 give 0.515 and 2.02: long, thin and strongly tilted, consistent with the $\pm2$ axes of Fig. 8.4c.

**Euler's theorem (Worked here, G p. 137).** Differentiating $f(t\vec x) = t^{2m}f(\vec x)$ at $t = 1$ gives
$\vec x\cdot\nabla f = 2mf$. With the centroid at zero load, $\tilde{\vec P}\cdot\nabla f = 4$ ($f_4$) or 6 ($f_6$) on
the envelope: a direct check of Eq. 8.16. The video checks it numerically at one point (*Our calculation*).

---

## 19. Example 2: Model B made globally convex (video scene 19)

**Step 1** [G p. 137]. Data generated from Eq. 8.3: the $\tilde V\tilde H$ and $\tilde V\tilde M$ envelopes plus HM
sections at $\tilde V = 0.125, 0.25, \dots, 0.875$. Now $\bar\chi\ne\tilde\chi$: centroid $[0.5,0,0]$, reach
$[0.5, 0.995, 0.995]$, so $\bar V = (\tilde V-0.5)/0.5$, $\bar H = \tilde H/0.995$, $\bar M = \tilde M/0.995$, and
$\tilde V = 0, 0.25, 1$ become $\bar V = -1, -0.5, 1$. **Checked (Worked here, G p. 137):** $\bar\beta = 3.116$, Eq. 8.3
gives $\tilde H = 0.9958$ at $\tilde V = 0.5$ (quoted 0.995), and the peak of exactly 1 is at $\tilde V = 0.464$.

**Steps 2–5** as before [G p. 137]:

| Thesis Table 8.4 ($f_4$) | $a_2$ | $a_3$ | $a_4$ | $a_{10}$ | $a_{11}$ | $a_{12}$ |
|---|---|---|---|---|---|---|
| Model B | −0.86 | 2 | −0.86 | 3.48 | −2.93 | 3.48 |

| Thesis Table 8.5 ($f_6$) | Monomial | Value | Mirror partner |
|---|---|---|---|
| $a_2$ | $\bar H^5\bar M$ | −1.35 | $a_6$ |
| $a_3$ | $\bar H^4\bar M^2$ | 3.59 | $a_5$ |
| $a_4$ | $\bar H^3\bar M^3$ | −2.74 | itself |
| $a_5$ | $\bar H^2\bar M^4$ | 3.59 | $a_3$ |
| $a_6$ | $\bar H\bar M^5$ | −1.35 | $a_2$ |
| $a_{14}$ | $\bar H^4\bar V^2$ | 3.56 | $a_{18}$ |
| $a_{15}$ | $\bar H^3\bar M\bar V^2$ | −4.94 | $a_{17}$ |
| $a_{16}$ | $\bar H^2\bar M^2\bar V^2$ | 8.94 | itself |
| $a_{17}$ | $\bar H\bar M^3\bar V^2$ | −4.94 | $a_{15}$ |
| $a_{18}$ | $\bar M^4\bar V^2$ | 3.56 | $a_{14}$ |
| $a_{23}$ | $\bar H^2\bar V^4$ | 7.37 | $a_{25}$ |
| $a_{24}$ | $\bar H\bar M\bar V^4$ | −6.59 | itself |
| $a_{25}$ | $\bar M^2\bar V^4$ | 7.37 | $a_{23}$ |

| Thesis Table 8.6: minimised $f_{\rm obj}$ | $f_4$ | $f_6$ |
|---|---|---|
| Model B (Eq. 8.3) | 8.23 | 11.22 |

[S18 Tables 8.4–8.6; G p. 137]

**Results** [S18 Fig. 8.6; G p. 138]. $f_4$ agrees better than $f_6$. The coefficients come out **mirror-symmetric** in
$\bar H$ and $\bar M$ ($a_{10} = a_{12}$, $a_2 = a_4$), because Model B treats $\tilde H$ and $\tilde M$ alike; the
optimiser found this without being told. Fig. 8.6 compares the VH, VM and HM envelopes (HM at
$\tilde V = 0.5, 0.75, 0.875$) with Model B: both are reasonable. The ends at $\tilde V = 0$ and 1 are more rounded than
Model B's, and their gradients point along the $\tilde V$ axis, so with associated flow pure vertical loading gives
purely vertical plastic displacement, which took much effort to achieve with Model B (Martin 1994). The video draws the
VH section of Model B and of the Table 8.4 quartic mapped back to normalised loads (*Our calculation*).

**Why the tips have vertical normals (Worked here, G p. 138).** After Step 4, every term except $\bar V^4$ contains
$\bar H$, $\bar M$ to a combined power $\ge2$, so their $\bar H$- and $\bar M$-derivatives vanish on the $\bar V$ axis.
There $\nabla f_4 = (4\bar V^3,0,0)$, non-zero at $\bar V = \pm1$. Eq. 8.3's gradient vanishes at the tip; Eq. 8.5's is
undefined on the axis.

**Watch out: forced symmetry (Worked here, G p. 138).** A homogeneous envelope is point-symmetric about its centroid and,
after Step 4, symmetric in $\bar V$, so $f_4$ and $f_6$ are symmetric about $\tilde V = 0.5$. Model B is not
($\beta_1\ne\beta_2$): with $\tilde M = 0$ its horizontal capacity is **0.838** at $\tilde V = 0.25$ and **0.737** at
$\tilde V = 0.75$. Table 8.4's $f_4$ gives **0.788** at both and $f_6$ **0.809** at both. No centroid avoids this; a
non-homogeneous SOS-convex polynomial, which the theory allows, would. *Our calculation* reproduces all six numbers.

---

## 20. Degree, fairness and certificates (video scene 20)

**Higher degree is not automatically better** [S18 §8.7.3; G p. 138]. $f_6$ beats $f_4$ for the footing but not for the
caisson. In one-dimensional curve fitting a lower degree is a special case of a higher one (set the extras to zero), but
a homogeneous polynomial can't contain lower-degree terms, so a degree-6 form can't in general reproduce a quartic
envelope. The thesis's advice: **try a lower degree first** in Step 2.

**Correction to the thesis's example (Worked here, G p. 138).** The thesis says the unit circle $x^2+y^2 = 1$ can't be
represented by a degree-4 homogeneous polynomial. It can: $(x^2+y^2)^2 = 1$, and the same works for any multiple of the
lower degree. The principle holds when the higher degree is *not* a multiple, as from 4 to 6: by homogeneity along each
ray, a sextic equal to 1 on $f_4$'s envelope would have to equal $f_4^{3/2}$, generally not a polynomial. For example,
$x^4+y^4 = 1$ has no degree-6 homogeneous form. The conclusion and recommendation stand.

**Comparing $f_{\rm obj}$ across degrees (Worked here, rough first-order estimate, G pp. 138–139).** A row a small
fraction $\varepsilon$ outside the envelope along the ray gives $f = (1+\varepsilon)^{2m}\approx1+2m\varepsilon$, so its
residual is about $2m\varepsilon$. The same geometric misfit costs $(6/4)^2 = 2.25$ times more for $f_6$. Dividing
$\sqrt{f_{\rm obj}}$ by $2m$ makes $f_6$'s misfit the smaller in all three cases, by about 0.61 (footing), 0.67
(caisson) and 0.78 (Model B). So Tables 8.3 and 8.6 are not like-for-like; the figures are the fairer guide.

**Eq. 8.26: the convexity certificate** [G p. 139]. For Model B's $f_4$, with $\vec x = [\bar V,\bar M,\bar H]^{\top}$ and
$\vec s = [\bar V_1,\bar M_1,\bar H_1]^{\top}$, YALMIP gives nine squares:

$$\begin{aligned}\vec s^{\top}\nabla^2f_4(\vec x)\,\vec s={}&(-3.2753\bar V\bar V_1-3.0429\bar M\bar M_1+0.9482\bar M\bar H_1+0.9482\bar H\bar M_1-3.0429\bar H\bar H_1)^2\\
&+(-2.0892\bar V\bar M_1+2.0892\bar V\bar H_1-2.0892\bar M\bar V_1+2.0892\bar H\bar V_1)^2\\
&+(-1.1810\bar V\bar M_1-1.1810\bar V\bar H_1-1.1810\bar M\bar V_1-1.1810\bar H\bar V_1)^2\\
&+(1.5231\bar M\bar M_1-1.5231\bar H\bar H_1)^2+(-1.2962\bar M\bar H_1+1.2962\bar H\bar M_1)^2\\
&+(0.1446\bar V\bar V_1+0.2929\bar M\bar M_1+1.1897\bar M\bar H_1+1.1896\bar H\bar M_1+0.2929\bar H\bar H_1)^2\\
&+(0.7876\bar V\bar M_1+0.7875\bar V\bar H_1-0.7876\bar M\bar V_1-0.7875\bar H\bar V_1)^2\\
&+(0.7618\bar V\bar M_1-0.7619\bar V\bar H_1-0.7618\bar M\bar V_1+0.7619\bar H\bar V_1)^2\\
&+(1.1186\bar V\bar V_1-0.5788\bar M\bar M_1+0.0746\bar M\bar H_1+0.0745\bar H\bar M_1-0.5788\bar H\bar H_1)^2\end{aligned}
\qquad\textbf{[S18 Eq. 8.26; G p. 139]}$$

The left side is a polynomial in six variables, quadratic in $\vec x$ and in $\vec s$. Each bracket combines the nine
products $x_is_j$, so the squares come from factorising a $9\times9$ Gram matrix. A sum of squares can't be negative, so
$f_4$ is convex [G p. 139]. **Checked (Worked here, G p. 139):** the coefficient of $\bar V^2\bar V_1^2$ must be
$\partial^2(\bar V^4)/\partial\bar V^2 = 12$, and $3.2753^2+0.1446^2+1.1186^2 = 12.000$; expanding all nine squares
reproduces $\vec s^{\top}\nabla^2 f_4\vec s$ for the Table 8.4 coefficients to within 0.0004. *Our calculation*
compares both sides at 200 random $(\vec x,\vec s)$ and finds agreement to the rounding of the printed digits.

**Eq. 8.27: $f_4$ itself is a sum of squares** [G pp. 139–140]:

$$\begin{aligned}f_4={}&(1.4695\bar H\bar V-1.4695\bar M\bar V)^2+(-0.4415\bar H^2+1.3770\bar H\bar M-0.4415\bar M^2-0.3958\bar V^2)^2\\
&+(1.0047\bar H\bar V+1.0047\bar M\bar V)^2+(0.7205\bar H^2-0.7205\bar M^2)^2\\
&+(0.1189\bar H^2+0.3311\bar H\bar M+0.1189\bar M^2+0.8867\bar V^2)^2+(-0.5214\bar H^2-0.2656\bar H\bar M-0.5214\bar M^2+0.2390\bar V^2)^2\end{aligned}
\qquad\textbf{[S18 Eq. 8.27; G p. 139]}$$

So $f_4$ is itself non-negative. **Checks (G p. 140; further checks Worked here):** the $\bar V^4$ coefficient is
$0.3958^2+0.8867^2+0.2390^2\approx1.000 = a_{15}$; the $\bar H^4$ coefficient is
$0.4415^2+0.7205^2+0.1189^2+0.5214^2 = 1.000$; the $\bar H^2\bar V^2$ coefficient is
$1.4695^2+1.0047^2+2(0.4415)(0.3958)+2(0.1189)(0.8867)-2(0.5214)(0.2390) = 3.48 = a_{10}$. A full expansion reproduces all
nine coefficients of the reduced $f_4$ in Table 8.4 to three decimals (*Our calculation* agrees).

**Why this is no accident (Background, not in the thesis, G p. 140).** A convex homogeneous polynomial of even degree has
$f(\vec 0) = 0$ and $f(-\vec x) = f(\vec x)$, so Eq. 8.7 with $\lambda = 1/2$ gives $0\le f(\vec x)$. Hilbert (1888)
proved every non-negative homogeneous quartic in three variables is a sum of (three) squares. So any convex $f_4$ in
$(\bar V,\bar M,\bar H)$ is SOS; the solver's version has six squares because it factorises a $6\times6$ Gram matrix,
one row per degree-2 monomial. For $f_6$ there's no such guarantee. Either way, **Eqs 8.26 and 8.27 are certificates:
anyone can expand them and check, without trusting the solver** [G p. 140].

---

## 21. Strengths, limitations and summary (video scene 21)

**Five strengths** [S18 §8.8; G p. 140]:

1. **Systematic**: the same five steps for any envelope; little guesswork.
2. **General**: any number of load dimensions; once standardised, a general multi-dimensional convex hypersurface fit
   for any point cloud.
3. **Globally convex**, guaranteed: the SOS constraint certifies a PSD Hessian and standardisation is affine.
4. **Thermodynamically consistent** as plastic potentials with associated flow, by Eqs 8.17–8.18.
5. **Well-behaved** polynomials, easily differentiated and integrated.

**Limitations (Worked here, not from the thesis, G p. 140).** The thesis section is titled "Strengths and Limitations"
but lists only strengths. Keep in mind: homogeneous forms are point-symmetric about the centroid (Example 2);
SOS-convexity is stricter than convexity for degree $\ge6$ in $\ge3$ variables; $f_{\rm obj}$ measures an algebraic, not
geometric, misfit; and the thermodynamic guarantee assumes associated flow, so a separate plastic potential needs its own
check.

**Chapter summary** (after the guide's fourteen points [G pp. 140–141]):

1. Existing formulas are hand-crafted: quasi-ellipsoid (Model A, Eq. 8.2; Model B, Eq. 8.3 with $e_1 = 0.518$,
   $e_2 = 1.18$, $\beta_1 = 0.764$, $\beta_2 = 0.882$; numerical forms Eqs 8.4–8.5) and HM-based (Eq. 8.6, $a = 2.13$ or
   1.63, $b = -0.26$ or $-0.05$). None is systematic, globally convex and guaranteed consistent.
2. Vocabulary: monomial degree, homogeneous polynomial, ellipsoid (Eq. 8.1, Definitions 8.1–8.3).
3. Convexity: chords above (Eq. 8.7), tangents below (Eq. 8.8), Hessian PSD everywhere (Eq. 8.9). "Globally convex" means
   on all of $\mathbb R^n$, which CPPM needs also where $f>0$.
4. A convex function gives a convex surface, not conversely. Eq. 8.2 is convex only for $0.21\le\tilde V\le0.79$
   (Eq. 8.10); Eq. 8.5 is convex; Eqs 8.3, 8.4 and 8.6 are not globally convex.
5. One counterexample disproves convexity; proof needs an analytical argument.
6. Well-behaved: continuous, real-valued, with continuous real gradient and Hessian everywhere. Eq. 8.11 is complex for
   $\tilde M<0$ or $\tilde V<0$ and singular at $\tilde V = 1$.
7. The ellipsoid (Eq. 8.12, Hessian $2\mathbf A$) is convex but too rigid; odd degree $\ge3$ never convex; even degree
   $\ge4$ NP-hard.
8. SOS, $\sum g_i^2 = \vec y^{\top}\mathbf B\vec y$ with $\mathbf B\succeq0$, is non-negative; SOS-convex polynomials are
   convex, and finding them is an SDP.
9. Non-hardening, rate-independent, isothermal: non-negative plastic work (Eq. 8.13); with Eq. 8.14 this becomes Eq. 8.16,
   which holds for associated flow and a convex $f$ containing zero load (Eqs 8.15–8.18).
10. The recipe: Eq. 8.19, Eq. 8.20, uniaxial coefficients 1, symmetry, then Eqs 8.21–8.23 with YALMIP and SeDuMi.
11. Example 1: $f_4$ (15 terms, 6 unknowns), $f_6$ (28, 13); $f_{\rm obj}$ 36.96 / 31.05 (footing), 20.3 / 20.35 (caisson).
12. Example 2: centroid $[0.5,0,0]$, reach $[0.5,0.995,0.995]$; $f_{\rm obj}$ 8.23 ($f_4$), 11.22 ($f_6$); globally convex,
    well-behaved, vertical tip normals.
13. Higher degree isn't automatically better for homogeneous polynomials; Eq. 8.26 (nine squares) proves convexity and
    Eq. 8.27 (six squares) shows $f_4\ge0$.
14. Strengths: systematic, general, globally convex, consistent under associated flow, well-behaved.

---

## Check your understanding

The guide's seven questions [G pp. 141–142], with its answers in brief:

1. **Eqs 8.2 and 8.5 give the same envelope for $0\le\tilde V\le1$. Why does it matter which is coded?** Integrators use
   values, gradient and Hessian off the surface too, including where $f>0$. Eq. 8.2's eigenvalue
   $-32(6\tilde V^2-6\tilde V+1)$ is negative outside $0.21\le\tilde V\le0.79$ (Eq. 8.10), which can destabilise CPPM;
   Eq. 8.5 is convex.
2. **A million random Hessian checks, all PSD: proved?** No. A non-convex pocket could lie between samples. A certificate
   such as Eq. 8.26 proves it for every $\vec x$ and $\vec s$.
3. **Show $2x^2+2xy+y^2\ge0$ and give its Gram matrix.** $x^2+(x+y)^2$; $\mathbf B = \begin{bmatrix}2&1\\1&1\end{bmatrix}$,
   positive diagonal and determinant 1, so positive definite.
4. **Why does convex $f$ + associated flow give non-negative plastic work?** Eq. 8.8 at a surface point vs zero load gives
   $\nabla f(\tilde{\vec P})\cdot\tilde{\vec P}\ge f(\tilde{\vec P})-f(\vec 0)\ge0$; with $\delta\tilde{\vec S}^{\,p} =
   \delta\lambda\nabla f$, $\delta\lambda\ge0$, the work is non-negative (Eqs 8.15–8.18).
5. **With $f(\bar V,\bar M,\bar H) = f(\bar V,-\bar M,-\bar H)$, which of $\bar H^3\bar V$, $\bar H^2\bar M^2$,
   $\bar H\bar M\bar V^2$, $\bar M\bar V^3$ survive, and why $a_{15} = 1$?** $\bar H^2\bar M^2$ and $\bar H\bar M\bar V^2$
   (even combined power); $a_6$ and $a_{14}$ vanish. On the $\bar V$ axis only $a_{15}\bar V^4$ remains and must equal 1
   at $\bar V = \pm1$; Eq. 8.27 confirms it.
6. **Why can $f_6$ fit worse than $f_4$?** No lower-degree terms, so a sextic can't in general reproduce a quartic
   envelope (it would be $f_4^{3/2}$); and $f_{\rm obj}$ penalises the same misfit about 2.25 times more for $f_6$.
7. **How would you fit an envelope clearly asymmetric about its centroid?** Homogeneous forms are point-symmetric ($f_4$
   gives 0.788 at both $\tilde V = 0.25$ and 0.75, where Model B gives 0.838 and 0.737). Use a non-homogeneous SOS-convex
   polynomial, keeping the SOS Hessian constraint; Step 3 becomes linear equality constraints (Worked here).

Two more from the video (Worked here):

8. **For $f = x_1^4+ax_1^2x_2^2+x_2^4$, which $a$ is not SOS-convex: 0, 3, 6 or 8?** 8, since the range is
   $0\le a\le6$.
9. **At $\bar V = 0.5$, $\bar M = 0$, why is the caisson's $\bar H$ (0.881) smaller than the footing's (0.959)?** Its
   $a_{10}$ is larger (1.72 vs 0.4), and a larger $a_{10}$ makes the positive root of
   $\bar H^4+0.25a_{10}\bar H^2-0.9375 = 0$ smaller.

---

## References

Works the thesis cites, as listed in the guide (author and year; see the thesis's bibliography for full details):
Ahmadi et al. (2013); Ahmadi & Parrilo (2012); Bienen et al. (2006); Boyd & Vandenberghe (2004); Byrne (2000); Cassidy
(1999); Cassidy et al. (2002, 2004); Feng & Gourvenec (2015); Gottardi & Butterfield (1993); Gottardi et al. (1999);
Löfberg (2004, 2009); Martin (1994); Martin & Houlsby (2000, 2001); Nova & Montrasio (1991); Ottosen & Ristinmaa (2005);
Panteghini & Lagioia (2014); Parrilo (2003); Shen et al. (2016, 2017); Simo & Taylor (1985); Sturm (1999); Taiebat &
Carter (2000); Vulpe (2015); Vulpe et al. (2014).

Background in these notes (CPPM, the Clausius–Duhem reduction, semidefinite programming, Hilbert 1888, Motzkin's
polynomial, Ahmadi & Parrilo 2013 on when SOS-convexity equals convexity) follows the guide's background boxes
[G pp. 124–140] and standard texts on convex optimisation and plasticity.

Primary sources: Suryasentana, S. K. (2018), DPhil thesis, University of Oxford; *Two Offshore Foundation Theses, Fully
Explained* (study guide), Part I Chapter 8, pp. 118–142.
