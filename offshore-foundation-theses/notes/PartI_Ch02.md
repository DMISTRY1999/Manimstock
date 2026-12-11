# Part I, Chapter 2 — The Winkler model behind oxCaisson

*Lecture notes to read alongside the video "Part I, Chapter 2: The Winkler model behind oxCaisson"
(`offshore-foundation-theses/videos/`). They follow the video scene by scene and say where every
definition, equation, figure and number comes from, so that you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 Eq. 2.13]**, **[S18 Def. 2.4]**, **[S18 Fig. 2.3]**, **[S18 §2.5]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: equation, definition, figure or section *as numbered in the thesis*. |
| **[G p. 33]** | The study guide *Two Offshore Foundation Theses, Fully Explained*, printed page 33, where the item is explained. |
| **[cited in S18, via G p. 41]** | A work the thesis cites (author and year as the guide gives them). |
| **Background (added)** | Standard material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here** | A derivation step written out in the guide or in this course that the thesis does not print. |
| **Illustration** | A worked example with made-up numbers (from the guide unless said otherwise) that only shows how a formula behaves. |

**About thesis page numbers.** The guide gives the thesis's equation, definition, figure and section
numbers, but not the printed thesis page of each item. So every item below is cited by its thesis
number together with the **guide page** that explains it; the original thesis page was not available
when these notes were written. If you have the thesis PDF, PDF page = printed thesis page + 7 [G p. 6].

**Notation.** Bold upright letters are matrices ($\mathbf J$, $\mathbf K$, $\mathbf k$); arrows are
vectors ($\vec S$, $\vec p$). Superscripts "skirt" and "base" tell the two kinds of soil reaction apart.

---

## Learning objectives

By the end of this chapter you should be able to:

1. State the Winkler hypothesis and the sign conventions of the thesis (axes, loads, displacements, reactions).
2. Derive how the slices of a rigid caisson move, $\vec s = \mathbf J\vec S$ (Eq. 2.3).
3. Use virtual work to derive the equilibrium (Eq. 2.13) and stiffness (Eq. 2.14) of the whole caisson.
4. Derive the elasto-plastic stiffness of a yielding soil spring (Eqs 2.15–2.27).
5. Explain the 1D finite element program that solves the model for flexible skirts and non-linear soil (Eqs 2.28–2.55).

**The chapter in one paragraph.** A suction caisson sits in a three-dimensional block of soil, and
a full three-dimensional finite element (3DFE) analysis of it takes hours. Chapter 2 builds the
mechanical skeleton of oxCaisson, which replaces that problem by a vertical line of rigid horizontal
slices, each held by soil reactions ("springs"), plus one reaction at the base [S18 Fig. 2.3; G p. 25].
It does so in three layers: a virtual-work derivation of equilibrium and stiffness for a rigid caisson
(Eqs 2.1–2.14), the spring laws, linear, non-linear and elasto-plastic (Eqs 2.15–2.27), and a small
1D finite element program for flexible skirts and non-linear soil (Eqs 2.28–2.55) [G p. 25]. Later
chapters only supply the springs: linear ones in Chapter 3, non-linear ones in Chapter 6 and yield
surfaces in Chapter 9 [G pp. 25, 35, 39].

---

## 1. The Winkler hypothesis (video scene 1)

**Definition 2.1 (Winkler model).** A model conforms to the Winkler hypothesis (Winkler 1867) if the
reactions at any point depend only on the displacements, including rotations, at that point
[S18 Def. 2.1; G p. 26]. In shorthand (ours): $\vec p(z) = \vec p\big(\vec s(z)\big)$.

Mechanically, this replaces the soil volume by independent springs: pushing one spring does not
move its neighbours. Real soil is a continuum, so pushing at one depth also strains the soil at
neighbouring depths. The thesis says plainly that the Winkler model misrepresents the soil and may
not be universally useful, but that it underlies many everyday design methods for shallow and deep
foundations, and that its simplicity and efficiency make it an excellent basis for modelling [G p. 26].

*Why can it still be accurate?* (Background, as explained in the guide.) oxCaisson does not derive its
springs from first principles. Later chapters **calibrate** the springs against 3DFE results for the
same caisson and soil, and the calibration folds the average effect of the missing soil continuity
into the spring values, so a simplified mechanical picture can still reproduce the 3DFE answer
closely [G p. 26].

**Definition 2.2 (6DoF).** Freedom of movement in three-dimensional space, made up of six displacement
components: translations along, and rotations about, three perpendicular axes [S18 Def. 2.2; G p. 26].
The sixth, rotation about the vertical axis, is a twist (torsion) for a caisson.

---

## 2. Axes, displacements and loads (scene 2)

**Geometry** [S18 Fig. 2.1a–c; G p. 26]. The caisson has diameter $D$, skirt length $L$ and skirt
thickness $d_\text{skirt}$. Its reference point **RP** is the centre of the underside of the lid (the
"lid base"); all loads and displacements of the caisson are measured there. Before any movement,
RP is at the origin of global axes $x, y, z$, with **$z$ pointing down** into the ground and
rotations and moments following the right-hand rule.

**Global displacements and loads** [G p. 26]:

$$\vec S = [S_x,\ S_y,\ S_z,\ \Theta_x,\ \Theta_y,\ \Theta_z]^\top,\qquad
\vec P = [H_x,\ H_y,\ V,\ M_x,\ M_y,\ Q]^\top .$$

$S_x, S_y, S_z$ (m) are translations of RP and $\Theta_x, \Theta_y, \Theta_z$ (rad) its rotations.
$S_z$ is positive downwards, so it is the settlement, and $\Theta_z$ is the twist. $H_x, H_y$ are
horizontal forces, $V$ the vertical force (positive down), $M_x, M_y$ overturning moments and $Q$
the torque.

**Work conjugacy** [G p. 26]. Each load pairs with one displacement, so that the work in a small
movement is

$$\vec P\cdot\delta\vec S = H_x\,\delta S_x + H_y\,\delta S_y + V\,\delta S_z + M_x\,\delta\Theta_x + M_y\,\delta\Theta_y + Q\,\delta\Theta_z .$$

Every term is in kJ (kN × m, or kNm × rad, the radian being dimensionless). This pairing is what
lets virtual work produce one equilibrium equation per load component later on.

**Watch out: $z$ points down** [G p. 27]. With $x$ and $y$ horizontal and $z$ downwards, the
right-hand rule makes a positive torque $Q$ and a positive twist $\Theta_z$ look **clockwise when
viewed from above**. A positive $V$ pushes the caisson into the ground and a positive $S_z$ is
settlement. Many textbooks put $z$ upwards, so signs copied from elsewhere can flip.

*Why $z$ down?* (Our reading.) Depth below the lid is then a positive $z$, and settlement, the usual
response of a foundation, is a positive displacement, which keeps every formula with depth in it
simple.

---

## 3. Slices, soil reactions and the sign convention (scene 3)

**Definition 2.3 (skirt and base cross sections).** The skirt cross sections are the horizontal cross
sections along the skirt length; the base cross section is the horizontal cross section at the base
of the caisson, at skirt-tip level, including the soil plug [S18 Def. 2.3, Fig. 2.1a; G p. 27].

**Definition 2.4 (soil reactions).** The resultant forces or moments that the soil applies to each
cross section [S18 Def. 2.4; G p. 27]. Skirt reactions come from integrating the soil tractions
around the external perimeter, so they are per unit skirt length (kN/m, kNm/m); base reactions come
from integrating over the whole base area, plug included, so they are concentrated (kN, kNm). Each
cross section is assumed **rigid in its own plane**; the possible influence of warping was not
investigated [G p. 27].

**Local kinematics and loads.** At the centre RC of each slice [S18 Fig. 2.2; G p. 27]:

$$\vec s = [s_x,\ s_y,\ s_z,\ \theta_x,\ \theta_y,\ \theta_z]^\top,\qquad
\vec p = [h_x,\ h_y,\ v,\ m_x,\ m_y,\ q]^\top .$$

**Reversed sign convention** [G p. 27]. Soil reactions are counted **positive in the direction opposite
to the axes**. Soil resists movement, so its push acts against the displacement; with this convention
a positive displacement gives a positive reaction, a spring law reads simply $\vec p = \mathbf k\,\vec s$
with positive stiffness, and positive reactions act against positive loads, which is how the soil
holds the caisson. Equilibrium (Eq. 2.13) can then equate them without minus signs.

---

## 4. From tractions to reactions: Eqs 2.1–2.2 (scene 4)

The soil traction $\vec t = [t_x, t_y, t_z]^\top$ (kPa) is the force per unit area the soil applies to the
caisson, with the same positive directions as the reactions. On the skirt, $t_x, t_y$ are the normal
pressure and shear on the wall and $t_z$ is the vertical shear (skirt friction) [G p. 28].

**Eq. 2.1 (skirt reactions)** [S18 Eq. 2.1; G p. 28]:

$$h^\text{skirt}_x=\oint t_x\,dl,\quad h^\text{skirt}_y=\oint t_y\,dl,\quad v^\text{skirt}=\oint t_z\,dl,$$
$$m^\text{skirt}_x=\oint y\,t_z\,dl,\quad m^\text{skirt}_y=\oint -x\,t_z\,dl,\quad q^\text{skirt}=\oint (x\,t_y-y\,t_x)\,dl,$$

where $dl$ is a piece of the external perimeter and $x, y$ are its coordinates relative to RC.

**Where the moment formulas come from** (worked here) [G p. 28]. The moment about RC of the
traction at lever arm $\vec r = [x, y, 0]^\top$ is

$$\vec r\times\vec t=\begin{pmatrix}y\,t_z\\ -x\,t_z\\ x\,t_y-y\,t_x\end{pmatrix},$$

so the three rows are exactly the integrands of $m_x$, $m_y$ and $q$; the minus sign in $m_y$ is just
the middle row of a cross product. Because forces and moments are both reversed, the same formula
holds in the reaction convention.

**Eq. 2.2 (base reactions)** [S18 Eq. 2.2; G p. 28]: the same expressions with $\int_A(\cdot)\,dA$ over
the base area, giving kN and kNm. On the base, $t_z$ is the bearing pressure and $t_x, t_y$ are shear
stresses on the horizontal plane at tip level.

**The plug belongs to the caisson** [G pp. 28–29]. Only the external skirt perimeter and the full base
disc appear; the tractions between the inner skirt wall and the plug do not. So the caisson and its
soil plug are treated together, as one body (Chapter 3 states this when it extracts the reactions
from 3DFE).

**Illustration 1 (tilting friction)** [G p. 29]. Slice of radius $R = 4$ m, friction $t_z = -\tau\cos\phi$
with $\tau = 10$ kPa (a rotation about $y$ lifts the $+x$ side). With $x = R\cos\phi$, $dl = R\,d\phi$:
$v^\text{skirt} = 0$ (cosine averages to zero) but
$m^\text{skirt}_y = \oint(-R\cos\phi)(-\tau\cos\phi)R\,d\phi = \pi R^2\tau \approx 503$ kNm per metre of
skirt. Upward and downward friction cancel as forces but add as a moment.

**Illustration 2 (tilted bearing pressure)** [G p. 29]. $t_z = t_0 - a x$ with $t_0 = 100$ kPa,
$a = 5$ kPa/m, $R = 4$ m: $v^\text{base} = t_0\pi R^2 \approx 5027$ kN, and
$m^\text{base}_y = a\int_A x^2\,dA = a\pi R^4/4 \approx 1005$ kNm (the second moment of area of the disc).

**Key point** [G p. 29]. Eqs 2.1–2.2 are **definitions, not models**: they say how to add tractions
up into six numbers, whatever they are. How large the reactions are for a given movement is the job
of the spring laws of later chapters.

---

## 5. Rigid-body kinematics: Eq. 2.3 (scene 5)

For a fully rigid caisson (thesis §2.2.1) the slice movements follow from those of RP [S18 Eq. 2.3; G p. 29]:

$$\vec s=\mathbf J\vec S,\qquad
\mathbf J=\begin{pmatrix}1&0&0&0&z&0\\0&1&0&-z&0&0\\0&0&1&0&0&0\\0&0&0&1&0&0\\0&0&0&0&1&0\\0&0&0&0&0&1\end{pmatrix},$$

with $z$ the depth of the slice below RP ($0 \le z \le L$). So $s_x = S_x + z\Theta_y$,
$s_y = S_y - z\Theta_x$, $s_z = S_z$ and $\vec\theta = \vec\Theta$.

**Derivation** (worked here) [G pp. 29–30]. A rigid body moves as a translation of one point plus a
rotation about it: $\Delta\vec r = \Delta\vec{OP} + \vec\omega\times\vec d$ with
$\vec\omega = [\Theta_x, \Theta_y, \Theta_z]^\top$. The slice centre lies on the axis, $\vec d = [0, 0, z]^\top$,
so $\vec\omega\times\vec d = [z\Theta_y,\ -z\Theta_x,\ 0]^\top$. Twist does not move the centre of a
slice, and tilting does not move it vertically, so $\mathbf J$ is the identity plus $+z$ (row 1,
column 5) and $-z$ (row 2, column 4). Sign check: with $z$ down, a positive $\Theta_y$ swings the base
towards $+x$, so $s_x$ grows linearly with depth.

**Small angles** (background) [G p. 30]. "Translation + $\vec\omega\times\vec d$" is the first-order
form of a rotation; the neglected terms are of order $\Theta^2/2$, only $5\times10^{-5}$ of the lever
arm at 0.01 rad.

**Illustration (pivot)** [G p. 30]. $L = 8$ m, $\vec S = [4\text{ mm}, 0, 2\text{ mm}, 0, 0.001, 0]^\top$:
$s_x = 4$, 8 and 12 mm at the lid, mid-depth and base; every slice settles 2 mm and rotates 0.001 rad;
$s_x = 0$ at $z = -S_x/\Theta_y = -4$ m, i.e. 4 m above the lid, so the whole skirt both translates and tilts.

**Flexible caisson** (thesis §2.2.2) [G p. 30]. A rigid lid with a deformable skirt; the cross
sections stay rigid in their own plane, but the skirt can bend, shear, stretch and twist, so
Eq. 2.3 no longer holds and the finite element model of §2.6 is needed.

---

## 6. Virtual work and the movement of a skirt point: Eqs 2.4–2.5 (scene 6)

**Principle of virtual work** [G p. 30]. A body is in equilibrium if, and only if, for every small
imagined movement that respects its constraints, the work done by the external loads equals the work
absorbed internally. *Background* [G p. 30]: if every part is in equilibrium, net force × any small
movement is zero; summing gives $\delta W_\text{ext} = \delta W_\text{int}$. Conversely, choosing the
movements one component at a time returns one equilibrium equation per choice, so "for all virtual
movements" means "all six equilibrium equations hold".

*Toy example (added in this course).* A rigid bar pushed by $P$ at its top and held by springs $f_1, f_2$
at depths $z_1, z_2$: a virtual slide $\delta u$ gives $P = f_1 + f_2$; a virtual tilt $\delta\theta$
about the top gives $f_1z_1 + f_2z_2 = 0$.

**Eq. 2.4 (movement of a skirt point)** [S18 Eq. 2.4; G pp. 30–31]. For a point C at
$\vec{PC} = [x, y, z]^\top$ relative to RP, ignoring caisson deformation:

$$\vec r=\Delta\vec{OP}+\vec\omega\times\vec{PC}=\begin{pmatrix}S_x+z\Theta_y-y\Theta_z\\ S_y+x\Theta_z-z\Theta_x\\ S_z+y\Theta_x-x\Theta_y\end{pmatrix}.$$

Compared with the slice centre, $-y\Theta_z$ and $x\Theta_z$ carry C around the circumference when the
caisson twists, and $y\Theta_x - x\Theta_y$ lifts one side and lowers the other when it tilts; these
are what the slice rotations stand for, which is why each slice needs rotations as well as
translations [G p. 31].

**Definition 2.5 (virtual displacement).** Any arbitrary, infinitesimally small change in a point's
position consistent with the constraints on its motion; it need only be kinematically admissible, not
related to the real displacement [S18 Def. 2.5; G p. 31]. A virtual $\delta\vec S$ gives C the
virtual movement **Eq. 2.5** (Eq. 2.4 with $\delta$ on every displacement) [S18 Eq. 2.5; G p. 31].
Eq. 2.5 holds for rigid **and** flexible caissons, because a flexible caisson can also move rigidly
and a virtual movement need not be the real one [G p. 31].

---

## 7. Work done on the soil: Eqs 2.6–2.11 (scene 7)

**Skirt** [S18 Eqs 2.6–2.8; G pp. 31–32]. With $dA = dl\,dz$:

$$\delta W^\text{skirt}_\text{soil}=\int_0^L\!\oint\vec t\cdot\delta\vec r\,dl\,dz \quad\text{(2.6)}$$

Substituting Eq. 2.5 and regrouping with Eq. 2.3 ($\delta s_x = \delta S_x + z\delta\Theta_y$, etc.)
gives Eq. 2.7, in which the brackets $(y t_z)$, $(-x t_z)$ and $(x t_y - y t_x)$ multiply the slice
rotations. The slice movements depend only on depth, so they leave the perimeter integral, and what
remains is Eq. 2.1:

$$\delta W^\text{skirt}_\text{soil}=\int_0^L\vec p^{\,\text{skirt}}\cdot\delta\vec s\,dz \quad\text{(2.8)}$$

*Why $\vec t\cdot\delta\vec r$ is work done* on *the soil* [G p. 31, interpretation]: $\vec t$ is the soil's
push counted against the axes; by Newton's third law the caisson pushes the soil with the same force
counted along them, so the dot product is the caisson's work on the soil with no minus sign. A rigid
caisson stores no energy, so all the work put in at RP passes into the soil.

*In plain words* [G p. 32]: packing a ring of tractions into six reactions per slice loses none of
their work; the reactions are the work-conjugate partners of the slice movements, which is why they
were defined as in Eq. 2.1.

**Base** [S18 Eqs 2.9–2.11; G pp. 32–33]. The same steps at $z = L$ over the base area give

$$\delta W^\text{base}_\text{soil}=\vec p^{\,\text{base}}\cdot\delta\vec s^{\,\text{base}} \quad\text{(2.11)}$$

with no depth integral, because the base is one cross section. Eq. 2.11 holds for rigid and flexible
caissons and for rigid and deformable plugs [G p. 33].

---

## 8. Equilibrium of the whole caisson: Eqs 2.12–2.13 (scene 8)

Internal virtual work = external virtual work [S18 Eq. 2.12; G p. 33]:

$$\vec p^{\,\text{base}}\cdot\delta\vec s^{\,\text{base}}+\int_0^L\vec p^{\,\text{skirt}}\cdot\delta\vec s\,dz=\vec P\cdot\delta\vec S
\ \Rightarrow\ \delta\vec S^\top\Big(\mathbf J_\text{base}^\top\vec p^{\,\text{base}}+\int_0^L\mathbf J^\top\vec p^{\,\text{skirt}}dz-\vec P\Big)=\vec 0,$$

with $\mathbf J_\text{base} = \mathbf J(z{=}L)$. *Transpose step* (worked here) [G p. 33]: a dot product is
a scalar and equals its own transpose, so $\vec p\cdot\mathbf J\delta\vec S = \delta\vec S^\top\mathbf J^\top\vec p$.
Since $\delta\vec S$ is arbitrary (choose each unit vector in turn), the bracket vanishes:

$$\vec P=\mathbf J_\text{base}^\top\vec p^{\,\text{base}}+\int_0^L\mathbf J^\top\vec p^{\,\text{skirt}}\,dz \quad\text{(2.13)}$$

[S18 Eq. 2.13; G p. 33]. **Multiplied out** (worked here) [G pp. 33–34], with
$\mathbf J^\top\vec p = [h_x,\ h_y,\ v,\ m_x - z h_y,\ m_y + z h_x,\ q]^\top$:

$$H_x=h^\text{b}_x+\int_0^L h_x\,dz,\quad H_y=h^\text{b}_y+\int_0^L h_y\,dz,\quad V=v^\text{b}+\int_0^L v\,dz,$$
$$M_x=m^\text{b}_x-L h^\text{b}_y+\int_0^L(m_x-z h_y)dz,\quad M_y=m^\text{b}_y+L h^\text{b}_x+\int_0^L(m_y+z h_x)dz,\quad Q=q^\text{b}+\int_0^L q\,dz .$$

So a horizontal reaction deep down also resists overturning, through its lever arm $z$; the 3D
caisson becomes a vertical line of reference points with the skirt reactions spread along it and the
base reactions at its tip [S18 Fig. 2.3; G p. 34]. *Why $\mathbf J^\top$* (background) [G p. 34]: if
$\mathbf J$ carries movements of RP down to a slice, virtual work forces the force map back up to be
$\mathbf J^\top$, so that the work is the same counted at RP or at the slice; it reproduces "moment about
RP = moment at the slice + force × lever arm".

**Illustration** [G p. 34]. $L = 8$ m, uniform $h^\text{skirt}_x = 50$ kN/m, $h^\text{base}_x = 100$ kN:
$H_x = 100 + 50\times8 = 500$ kN and $M_y = 8\times100 + \int_0^8 50z\,dz = 800 + 1600 = 2400$ kNm.

**Two readings** [G p. 34, interpretation]. Eq. 2.13 is just the six overall equilibrium equations of
the caisson and its plug; and because the virtual movement was rigid, the skirt's strain energy does
no virtual work, so Eq. 2.13 also holds for a flexible caisson. What fails for a flexible caisson is
the stiffness.

---

## 9. The global stiffness: Def. 2.6 and Eq. 2.14 (scene 9)

**Definition 2.6 (global and local stiffness).** $\mathbf K = \partial\vec P/\partial\vec S$ is the
instantaneous change in global loads per unit change in global displacements, and
$\mathbf k = \partial\vec p/\partial\vec s$ the same for one cross section [S18 Def. 2.6; G p. 34].
"Instantaneous" means tangent stiffness, the current slope of the load–displacement response; an
off-diagonal entry $K_{ij}$ describes coupling [G p. 34].

**Eq. 2.14** [S18 Eq. 2.14; G p. 35]. Differentiating Eq. 2.13 by the chain rule, with
$\partial\vec s/\partial\vec S = \mathbf J$ (Eq. 2.3) and $\mathbf J$ independent of $\vec S$:

$$\mathbf K=\mathbf J_\text{base}^\top\mathbf k^\text{base}\mathbf J_\text{base}+\int_0^L\mathbf J^\top\mathbf k^\text{skirt}\mathbf J\,dz .$$

$\mathbf k^\text{skirt}$ is per unit skirt length (a horizontal spring in kN/m per m = kPa) and
$\mathbf k^\text{base}$ is concentrated (kN/m) [G p. 35]. oxCaisson thus gets the global response
from a 1D integral down the skirt while still solving a 3D problem, because the 3D tractions on
each cross section are packed inside the reactions [G p. 35].

*Why "$\mathbf J^\top\mathbf k\mathbf J$"* (worked here) [G p. 35]: a slice stores $\tfrac12\vec s^\top\mathbf k\vec s$;
with $\vec s = \mathbf J\vec S$ this is $\tfrac12\vec S^\top(\mathbf J^\top\mathbf k\mathbf J)\vec S$, the slice's
stiffness seen from RP, and adding these transported stiffnesses is how element stiffnesses are assembled.

**Illustration** [G p. 35]. Only a uniform horizontal skirt spring $k_h$: in the $S_x$–$\Theta_y$ block,
$\mathbf J^\top\mathbf k\mathbf J = k_h\begin{pmatrix}1&z\\z&z^2\end{pmatrix}$, so
$K_{HH} = k_hL$, $K_{HM} = k_hL^2/2$, $K_{MM} = k_hL^3/3$. With $k_h = 20$ MPa and $L = 8$ m:
160 MN/m, 640 MN/rad and about 3.4 GNm/rad. The coupling $K_{HM}$ is why a pure horizontal push
rotates a caisson; the $z^2$ in $K_{MM}$ shows that deep springs resist rotation far more than shallow ones.

For a flexible caisson $\partial\vec s/\partial\vec S$ must include the skirt deformation, so Eq. 2.14
does not apply and $\mathbf K$ comes from the FE model of §2.6 [G p. 35].

---

## 10. Elastic Winkler models (scene 10)

[S18 §§2.4.1–2.4.2; G pp. 35–36]

- **oxCaisson-LE (linear elastic):** $\vec p = \mathbf k\vec s$ with constant $\mathbf k$; the caisson
  behaves linear elastically and $\mathbf K$ is constant (Chapter 3).
- **oxCaisson-NLE (non-linear elastic):** reactions are explicit, path-independent, non-linear
  functions of $\vec s$ (Chapter 6).

*Path-independent* means the reaction depends only on the current displacement, so unloading retraces
loading and no permanent displacement remains: that is what makes these models elastic, and also
their limitation [G p. 36]. Elastic Winkler models cannot easily account for combined loading at
failure and are unsuited to cyclic loading, which leaves permanent displacement; so an
elasto-plastic model is developed [G p. 36]. (The guide notes that the thesis text says "Section 2.2"
here, meaning the models of §2.4 [G p. 36].)

---

## 11. Yield surfaces: Def. 2.7 and Eq. 2.15 (scene 11)

**Definition 2.7 (yield surface).** In an elasto-plastic Winkler model, a yield surface $f$ is an
$n$-dimensional hypersurface in soil-reaction space ($n = 6$ for 6DoF loading) that restricts the
allowable reaction states to within it; it represents the ultimate soil reactions. Inside it the
response is linear elastic, on it elasto-plastic, and outside it inadmissible [S18 Def. 2.7; G p. 36].

This is standard elasto-plasticity, written in a different space: continuum mechanics uses
$(\sigma_{ij}, \varepsilon_{ij})$, the Winkler model $(\vec p, \vec s)$, and most macro-element models of
Chapter 1 $(\vec P, \vec S)$ [G p. 36].

**Illustration** [G p. 36]. With two components and the circle $\sqrt{h_x^2 + h_y^2} = h_\text{ult}$,
a push in $x$ alone can reach $h_\text{ult}$, but equal pushes in $x$ and $y$ reach only
$h_\text{ult}/\sqrt2$ each: a yield surface makes one component's capacity depend on the others,
which elastic springs cannot do. Convention: $f < 0$ inside (elastic), $f = 0$ on (yielding), $f > 0$
outside (not allowed).

**Eq. 2.15** [S18 Eq. 2.15; G p. 36]: inside the surface, $\delta\vec p = \mathbf k_e\,\delta\vec s$, with
$\mathbf k_e$ the 6×6 linear elastic stiffness of the reactions.

---

## 12. Flow rule and consistency: Eqs 2.16–2.19 (scene 12)

[S18 Eqs 2.16–2.19; G p. 37]

$$\delta\vec s=\delta\vec s_e+\delta\vec s_p\ \ (2.16),\qquad \delta\vec s_e=\mathbf k_e^{-1}\delta\vec p\ \ (2.17),\qquad
\delta\vec s_p=\delta\lambda\,\frac{\partial g}{\partial\vec p}\ \ (2.18).$$

$g(\vec p)$ is the plastic potential, whose gradient sets the direction of plastic flow, and
$\delta\lambda \ge 0$ the plastic multiplier, which sets its size. The direction of permanent movement
is fixed by the reaction state alone, whatever the step that caused it [G p. 37].
*Background* [G p. 37]: $\delta\lambda$ is zero inside the surface and during unloading and positive
only during plastic loading: $\delta\lambda \ge 0$, $f \le 0$, $\delta\lambda f = 0$ (Kuhn–Tucker).

**Consistency (Eq. 2.19)** for a fixed (non-hardening) surface:
$\delta f = (\partial f/\partial\vec p)^\top\delta\vec p = 0$. Geometrically, $\partial f/\partial\vec p$ is
the outward normal and $\delta\vec p$ is perpendicular to it: the reaction slides along the surface [G p. 37].

---

## 13. The elasto-plastic stiffness: Eqs 2.20–2.27 (scene 13)

[S18 Eqs 2.20–2.27; G pp. 37–39]. Eqs 2.17–2.18 in 2.16 give Eq. 2.20,
$\delta\vec s = \mathbf k_e^{-1}\delta\vec p + \delta\lambda\,\partial g/\partial\vec p$. Multiplying by
$(\partial f/\partial\vec p)^\top\mathbf k_e$ (Eq. 2.21) and using Eq. 2.19 (Eq. 2.22) gives

$$\delta\lambda=\frac{(\partial f/\partial\vec p)^\top\mathbf k_e\,\delta\vec s}{(\partial f/\partial\vec p)^\top\mathbf k_e\,(\partial g/\partial\vec p)}\quad(2.23).$$

The numerator is the outward component of the trial elastic change $\mathbf k_e\delta\vec s$: positive
means plastic loading, negative means elastic unloading with $\delta\lambda = 0$ [G p. 38].
Substituting back (Eqs 2.24–2.25) and solving for $\delta\vec p$:

$$\delta\vec p=\Big(\mathbf k_e-\frac{\mathbf k_e\frac{\partial g}{\partial\vec p}\big(\frac{\partial f}{\partial\vec p}\big)^\top\mathbf k_e}{\big(\frac{\partial f}{\partial\vec p}\big)^\top\mathbf k_e\frac{\partial g}{\partial\vec p}}\Big)\delta\vec s=\mathbf k_{ep}\,\delta\vec s\quad(2.26).$$

While yielding, the spring is softer than elastic; the subtracted term removes stiffness in the
direction of plastic flow [G p. 38].

**What the subtracted term does** (worked here) [G p. 39]. With $\vec n_f = \partial f/\partial\vec p$ and
$\vec n_g = \partial g/\partial\vec p$, the subtracted term is rank one, and
$\mathbf k_{ep}\vec n_g = \vec 0$ (a step along the flow direction changes nothing: perfect plasticity)
and $\vec n_f^\top\mathbf k_{ep} = \vec 0^\top$ (every reaction change is tangent to the surface, so
consistency is automatic). In every other direction the spring keeps its stiffness.

**Illustration** [G p. 39]. $\mathbf k_e = k\mathbf I_2$, the circle, associated flow, state at 45°:
$\vec n = [1, 1]^\top/\sqrt2$, $\vec n^\top\mathbf k_e\vec n = k$, and
$\mathbf k_{ep} = k\mathbf I_2 - k\vec n\vec n^\top = \tfrac k2\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$. A step along
$[1, 1]^\top$ gives $\delta\vec p = \vec 0$; along $[1, -1]^\top$ it gives $\delta\vec p = k\delta\vec s$. In 1D,
$k_{ep} = k - k = 0$: the plateau of an elastic–perfectly plastic spring.

**Associated flow (Eq. 2.27)**: $g = f$, so flow is normal to the yield surface and Eq. 2.26 takes the
form with $\partial f/\partial\vec p$ in both places [S18 Eq. 2.27; G p. 39]. *Background* [G p. 39]: if
$\mathbf k_e$ is symmetric, the associated $\mathbf k_{ep}$ is symmetric too; a non-associated one is
generally unsymmetric and costlier to solve.

For a rigid caisson the elasto-plastic global stiffness is again Eq. 2.14 with $\mathbf k_{ep}$
[G p. 39]. **oxCaisson-LEPP** (linear elastic, perfectly plastic; thesis §2.5.2) couples linear elastic
skirt and base reactions with yield surfaces $f^\text{skirt}$ and $f^\text{base}$ (Chapter 9); "perfectly
plastic" means the surfaces neither harden nor soften [G p. 39].

---

## 14. Finite elements, step 1: the weak form (scene 14)

The FE program is needed for a flexible skirt (Eq. 2.3 and 2.14 fail) and for non-linear soil (springs
change stiffness), and is built in six steps [S18 §2.6; G p. 39].

**Eq. 2.28 (weak form)** [S18 Eq. 2.28; G p. 39], ignoring body forces:

$$\delta W_\text{caisson}+\delta W^\text{skirt}_\text{soil}+\delta W^\text{base}_\text{soil}=\int_0^L\delta\vec s^\top\vec t\,dz,$$

where $\delta\vec s$ is now any admissible field, $\delta W_\text{caisson}$ is the work of skirt
deformation, and $\vec t$ here means **external** surface tractions, not the soil tractions of Eq. 2.1
[G p. 40]. A weak form states equilibrium in integral form rather than point by point (strong form),
needs only first derivatives, and so allows piecewise straight-line approximations; every FE method
starts from one [G p. 40].

**Eq. 2.29** splits the skirt work into axial (a), torsional (q), bending (b) and shear (s) parts
[S18 Eq. 2.29; G p. 40]. The skirt is linear elastic; Timoshenko beam theory (rotation not tied to the
slope) describes bending and shear; standard theory the axial and torsional parts [G p. 40]. Each term
is virtual strain × stiffness × real strain [S18 Eqs 2.30–2.33; G p. 40]:

$$\delta W^a=\int_0^L\frac{\partial\delta s_z}{\partial z}E_sA_s\frac{\partial s_z}{\partial z}dz,\quad
\delta W^q=\int_0^L\frac{\partial\delta\theta_z}{\partial z}G_sJ_s\frac{\partial\theta_z}{\partial z}dz,$$
$$\delta W^b=\int_0^L\frac{\partial\delta\theta_x}{\partial z}E_sI_s\frac{\partial\theta_x}{\partial z}dz,\quad
\delta W^s=\int_0^L\Big(\frac{\partial\delta s_y}{\partial z}+\delta\theta_x\Big)G_sA_s\kappa\Big(\frac{\partial s_y}{\partial z}+\theta_x\Big)dz .$$

Section properties of the annulus [G p. 41]: $A_s = \pi(R^2_\text{ext} - R^2_\text{int})$,
$J_s = \tfrac\pi2(R^4_\text{ext} - R^4_\text{int})$, $I_s = \tfrac\pi4(R^4_\text{ext} - R^4_\text{int})$,
$\kappa = (1+\nu)/(2+\nu)$ (Hutchinson 2001) [cited in S18, via G p. 41].

*Why the shear strain is $\partial s_y/\partial z + \theta_x$* (background) [G p. 41]: for a rigid rotation,
$s_y = S_y - z\Theta_x$ so $\partial s_y/\partial z = -\theta_x$ and the shear strain is zero, as it should be.
$J_s = 2I_s$ for a circular section. The $x$–$z$ plane uses $\theta_y = -\theta_x$, $s_x = s_y$, giving
shear strain $\partial s_x/\partial z - \theta_y$ (worked here).

**Illustration** [G p. 41]. Steel skirt, $R_\text{ext} = 4$ m, wall 25 mm, $E_s = 210$ GPa, $\nu = 0.3$:
$A_s = 0.626$ m², $I_s = 4.98$ m⁴, $J_s = 9.96$ m⁴, $G_s = 80.8$ GPa, $\kappa = 0.565$,
$E_sI_s \approx 1.0\times10^9$ kNm², $\kappa G_sA_s \approx 2.9\times10^7$ kN. For an 8 m cantilever the
shear deflection $HL/(\kappa G_sA_s)$ is about **1.7 times** the bending deflection $HL^3/(3E_sI_s)$, so
shear cannot be ignored.

---

## 15. Steps 2–3: discretisation and approximation (scene 15)

**Mesh** [S18 Fig. 2.4; G p. 41]. $0 \le z \le L$ is cut into $m$ equal two-noded elements ($m = 20$
unless stated). Frame elements (the skirt) and skirt soil elements (the skirt reactions) share the
nodes; a lumped element at the deepest node carries the base reactions. With $m = 20$: 21 nodes × 6 =
126 unknowns (worked here).

**Shape functions** [S18 Eqs 2.34–2.35; G pp. 41–42]: $s = N_1u_1 + N_2u_2$, $N_1 = 1-\xi$, $N_2 = \xi$
(Hughes 2000; Reddy 2015; local coordinate after Astley 1992) [cited in S18, via G p. 41]; and the
isoparametric mapping $z = N_1z_1 + N_2z_2$. Because $N_1 + N_2 = 1$, a rigid translation is reproduced
exactly [G p. 42].

**Gradients** [S18 Eqs 2.36–2.39; G p. 42]: $\partial s/\partial\xi = -u_1 + u_2$; with
$\partial z/\partial\xi = z_2 - z_1 = L_e$, $\partial s/\partial z = (u_2 - u_1)/L_e$, constant in the element.
In matrix form $\vec s_{el} = \mathbf N\vec u_{el}$, $\partial\vec s_{el}/\partial z = \mathbf B\vec u_{el}/L_e$,
with $\mathbf N = [N_1\mathbf I_6\ \ N_2\mathbf I_6]$ and $\mathbf B = [-\mathbf I_6\ \ \mathbf I_6]$ (6×12).

**Illustration** [G p. 42]. $L_e = 0.4$ m; top element with $s^{(1)}_x = 2$ mm, $s^{(2)}_x = 5$ mm:
at $\xi = 0.25$, $z = 0.1$ m and $s_x = 2.75$ mm; gradient $7.5$ mm/m. *Background* [G p. 42]: linear
rotations are allowed because in Timoshenko theory the rotation is a separate unknown; an
Euler–Bernoulli element would need cubic interpolation.

---

## 16. Step 4: element work and stiffness (scene 16)

**Eq. 2.40** [S18 Eq. 2.40; G pp. 42–43]:
$\delta W_\text{caisson} = L_e\int_0^1\delta\vec u_{el}^\top\mathbf k_\text{caisson}\vec u_{el}\,d\xi$ with

$$\mathbf k_\text{caisson}=\frac1{L_e^2}\mathbf B^\top\mathbf k_B\mathbf B+\mathbf N^\top\mathbf k_N\mathbf N+\frac1{L_e}\mathbf B^\top\mathbf k_{BN}\mathbf N+\frac1{L_e}\mathbf N^\top\mathbf k_{NB}\mathbf B,$$

$\mathbf k_B = \text{diag}(G_sA_s\kappa, G_sA_s\kappa, E_sA_s, E_sI_s, E_sI_s, G_sJ_s)$,
$\mathbf k_N = \text{diag}(0,0,0,G_sA_s\kappa,G_sA_s\kappa,0)$, $\mathbf k_{BN}$ with $-G_sA_s\kappa$ at (1,5) and
$+G_sA_s\kappa$ at (2,4), and $\mathbf k_{NB} = \mathbf k_{BN}^\top$ [G p. 43]. *Where the entries come from*
(worked here) [G p. 43]: axial strain, twist and curvatures are gradients only; the shear strains mix
gradients and values ($\gamma_{yz} = g_2 + s_4$, $\gamma_{xz} = g_1 - s_5$), and expanding the shear energy
gives the $\mathbf k_B$, $\mathbf k_N$ and cross blocks; each gradient brings $1/L_e$ and $dz$ brings $L_e$.
Check: the axial part alone is the bar stiffness $(E_sA_s/L_e)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$.

**Eqs 2.41–2.43** [S18; G p. 43]: skirt-reaction work per element
$L_e\int_0^1\delta\vec u_{el}^\top\mathbf N^\top\vec p^{\,\text{skirt}}d\xi$; base work
$\delta\vec u_\text{base}^\top\vec p^{\,\text{base}}$ at the deepest node; external tractions likewise.
$\mathbf N^\top$ shares a spread reaction between the two nodes; a uniform $p$ gives $pL_e/2$ at each.

**Integration** [G p. 44]. Two Gauss points per element, except Eq. 2.40, which uses one (reduced
integration) to prevent shear locking (Hughes 2000; Reddy 2015) [cited in S18, via G p. 44].
*Background* [G p. 44]: two Gauss points integrate any cubic exactly. Under pure bending the true shear
strain is zero, but with linear $s_y$ and $\theta_x$ the element's shear strain varies linearly and
cannot vanish everywhere, so the element stores spurious shear energy and is far too stiff (locking),
more so the more slender it is. Sampling at the midpoint lets bending pass with zero shear strain there.

---

## 17. Steps 5–6: assembly and Newton–Raphson (scene 17)

**Assembly** [S18 Eqs 2.44–2.48; G p. 44]. Summing over elements gives Eq. 2.44 and, in terms of all
nodal virtual displacements, $\delta\vec u_{sys}^\top(\vec F_{ext} - \vec F_{int}) = 0$ (Eq. 2.45), with
$\vec F_{int}$ and $\vec F_{ext}$ given by Eqs 2.46–2.47. The operator $\mathbb A$ slots each element's
12-entry vector into the global vector at its nodes; shared nodes add. All loads act at RP, the first
node, so $\vec F_{ext}$ is zero except there, where it equals $\vec P$ [G p. 44]. Equilibrium:
$\vec F_{ext} - \vec F_{int} = \vec 0$ (Eq. 2.48).

**Linearisation** [S18 Eqs 2.49–2.51; G p. 45]. With the residual $\vec F_{res} = \vec F_{ext} - \vec F_{int}$,
a first-order Taylor expansion about iteration $j$ (Eq. 2.49), $\partial\vec F_{res}/\partial\vec u_{sys} =
-\partial\vec F_{int}/\partial\vec u_{sys}$ (Eq. 2.50), gives $\mathbf K^{(j)}_{sys}\Delta\vec u_{sys} = \vec F^{(j)}_{res}$
(Eq. 2.51). oxCaisson-LE applies the load at once and solves in one iteration ($\vec F_{int}$ is linear, so
the expansion is exact); NLE and LEPP apply it in increments with Newton–Raphson (**Algorithm 1**) until
$\|\vec F_{res}\|_\infty < 10^{-4}\|\vec F_{ext}\|_\infty$ [S18 Alg. 1; G p. 45].

**Illustration** [G pp. 45–46]. $F_{int} = 100(1-e^{-u})$ kN ($u$ in mm), $F_{ext} = 50$ kN, exact
$u = \ln2 = 0.693$ mm. True tangent $100e^{-u}$: residuals 50, 10.7, 0.88, 0.0076, 0.000001 kN, criterion
(0.005 kN) met after 4 solves (quadratic convergence). Initial stiffness 100 kN/mm kept: 50, 10.7, 4.5,
2.1, 1.0, 0.5 …, 12 solves. (Re-computed for this course; the numbers agree.)

---

## 18. Updating LEPP reactions: return mapping (scene 18)

[G p. 46] LE and NLE reactions are explicit functions of displacement. LEPP reactions are integrated
incrementally, by the implicit closest point projection method, CPPM (Simo & Taylor 1985; Huang &
Griffiths 2009; default) or the explicit Runge–Kutta (4,5) method (Dormand & Prince 1980)
[cited in S18, via G p. 46]. CPPM first assumes a step is elastic and, if the trial reaction is outside
the surface, projects it back to the closest point.

*Background* [G p. 46]: $\vec p^{\,trial} = \vec p_n + \mathbf k_e\Delta\vec s$; if $f(\vec p^{\,trial}) \le 0$ accept;
otherwise find $\vec p_{n+1}$ on $f = 0$ with $\vec p_{n+1} = \vec p^{\,trial} - \Delta\lambda\,\mathbf k_e\,\partial g/\partial\vec p$
evaluated at the end point (implicit). For associated flow this is the closest point in the
$\mathbf k_e^{-1}$-weighted sense; for a circle and $\mathbf k_e = k\mathbf I$, a radial return.

**Illustration** [G p. 46]. Radius 100 kN/m, trial (90, 90): length 127.3 > 100, scale by 100/127.3 to
(70.7, 70.7); the difference (19.3, 19.3)/$k$ is the plastic displacement, along the outward normal.

**Convexity** [G p. 46]: thesis §8.2 explains that later yield surfaces are made convex because this
allows efficient implicit algorithms such as CPPM; instabilities have been reported for non-convex $f$
(Panteghini & Lagioia 2014) [cited in S18, via G p. 46].

**Consistent tangent** (background) [G p. 46]: quadratic convergence needs $\mathbf K_{sys}$ to be the exact
derivative of $\vec F_{int}$ as computed, which with a return mapping is the consistent (algorithmic)
tangent of Simo & Taylor (1985); $\mathbf k_{ep}$ still converges, more slowly. Chapter 2 does not state
which tangent oxCaisson assembles.

**Displacement boundary conditions** [G p. 46]: row $i$ of $\mathbf K_{sys}$ becomes zeros with 1 on the
diagonal, and $F_{ext,i}$, $F_{int,i}$ are set to the prescribed and current values, so row $i$ of
Eq. 2.51 reads $\Delta u_i$ = prescribed − current.

---

## 19. A rigid caisson inside the FE model: Eqs 2.52–2.55 (scene 19)

[S18 Eqs 2.52–2.55; G p. 47]. All nodal displacements are tied to RP:
$\vec u_{sys} = \mathbf R_{sys}\vec S$, $\mathbf R_{sys} = \partial\vec u_{sys}/\partial\vec S$ (Eq. 2.52); in
practice $\mathbf J$ at each node depth stacked, 126×6 for $m = 20$ (worked here). Then
$\delta\vec S^\top\mathbf R_{sys}^\top(\vec F_{ext} - \vec F_{int}) = 0$ (Eq. 2.53) and
$\mathbf R_{sys}^\top(\vec F_{ext} - \vec F_{int}) = \vec 0$ (Eq. 2.54): six equations; individual nodes
need not balance because the rigid caisson transmits forces between them. Linearising with
$\Delta\vec u_{sys} = \mathbf R_{sys}\Delta\vec S$ gives
$(\mathbf R_{sys}^\top\mathbf K_{sys}\mathbf R_{sys})\Delta\vec S = \vec F^{\,rigid}_{res}$ (Eq. 2.55), a 6×6 system.

**Consistency check** (worked here) [G p. 47]. A rigid motion strains nothing (e.g.
$\partial s_x/\partial z - \theta_y = \Theta_y - \Theta_y = 0$), so frame elements add nothing; linear shape
functions reproduce the linear $\mathbf J(z)$ exactly, so each soil element adds
$L_e\int_0^1\mathbf J^\top\mathbf k^\text{skirt}\mathbf J\,d\xi$ and the base element
$\mathbf J_\text{base}^\top\mathbf k^\text{base}\mathbf J_\text{base}$: Eq. 2.14 by Gauss quadrature. One
program covers rigid and flexible caissons.

---

## Summary (14 points) [G p. 48]

1. Winkler (1867): reaction at a point depends only on the displacement there; accuracy is regained by calibrating against 3DFE.
2. RP is the centre of the lid base, $z$ down, right-hand rule; $\vec S$ and $\vec P$ are work-conjugate; $\vec p$ is positive opposite to $\vec s$.
3. Skirt reactions integrate tractions around the outer perimeter (Eq. 2.1); base reactions over the area including the plug (Eq. 2.2).
4. Rigid caisson: $\vec s = \mathbf J\vec S$ (Eq. 2.3), identity plus $+z$, $-z$ from $\vec\omega\times[0,0,z]^\top$; a flexible skirt breaks it.
5. Virtual work with a rigid virtual movement gives $\vec P = \mathbf J_\text{base}^\top\vec p^{\,\text{base}} + \int\mathbf J^\top\vec p^{\,\text{skirt}}dz$ (Eqs 2.4–2.13).
6. Rigid stiffness $\mathbf K = \mathbf J_\text{base}^\top\mathbf k^\text{base}\mathbf J_\text{base} + \int\mathbf J^\top\mathbf k^\text{skirt}\mathbf J\,dz$ (Eq. 2.14).
7. LE (Ch 3) linear, NLE (Ch 6) path-independent; neither captures combined-load failure or permanent displacement.
8. Elasto-plastic springs: $f$, flow rule, consistency give $\delta\lambda$ (Eq. 2.23) and $\mathbf k_{ep}$ (Eqs 2.26–2.27); LEPP (Ch 9).
9. FE starts from the weak form (Eq. 2.28); axial, torsion, bending, shear (Eqs 2.29–2.33).
10. Mesh of 20 two-noded elements plus a base element; linear shape functions (Eqs 2.34–2.39).
11. Element stiffness from $\mathbf k_B, \mathbf k_N, \mathbf k_{BN}, \mathbf k_{NB}$ (Eq. 2.40); one Gauss point against shear locking.
12. Assembly gives $\vec F_{ext} = \vec F_{int}$ (Eq. 2.48); Newton–Raphson solves Eq. 2.51; LE needs one iteration.
13. LEPP reactions by CPPM (default) or Runge–Kutta (4,5).
14. A rigid caisson is $\vec u_{sys} = \mathbf R_{sys}\vec S$, condensed to 6×6 (Eqs 2.52–2.55).

## Check your understanding [G pp. 48–49]

1. **Why are reactions positive opposite to displacements?** So that $\vec p = \mathbf k\vec s$ with positive stiffness, and $\vec t\cdot\delta\vec r$ is directly the work done on the soil.
2. **Where do $z$ and $-z$ in $\mathbf J$ come from?** $\vec\omega\times[0,0,z]^\top = [z\Theta_y, -z\Theta_x, 0]^\top$.
3. **Why $\mathbf J^\top$ in Eq. 2.13?** $\vec P\cdot\delta\vec S = \delta\vec S^\top\sum\mathbf J^\top\vec p$ for every $\delta\vec S$; $\mathbf J^\top$ carries reactions up to RP, adding lever-arm moments such as $z h_x$ to $M_y$.
4. **Uniform $k_h$: $K_{HH}, K_{HM}, K_{MM}$?** $k_hL$, $k_hL^2/2$, $k_hL^3/3$; $K_{HM} \ne 0$ means a horizontal load also rotates the caisson.
5. **Consistency, and $\mathbf k_{ep}$ along the flow direction?** $\delta\vec p$ is perpendicular to the normal (slides along $f$); $\mathbf k_{ep}\,\partial g/\partial\vec p = \vec 0$.
6. **One Gauss point in Eq. 2.40, two for soil?** Full integration of the shear term locks; the soil integrals have no such problem.
7. **One LE iteration; the tangent for fast LEPP convergence?** LE: $\vec F_{int}$ linear, Eq. 2.49 exact. LEPP: the consistent tangent.
8. **Rigid caisson in the FE program?** $\vec u_{sys} = \mathbf R_{sys}\vec S$ with $\mathbf J$ stacked; a 6×6 system.

*Extra questions from the video (worked in this course):*
9. Uniform friction $\tau$ around a ring of radius $R$: only $v = 2\pi R\tau$ is non-zero.
10. A slice with $h_x = 0.8h_\text{ult}$ on the circle can add at most $h_y = 0.6h_\text{ult}$.
11. Uniform $h_x = 30$ kN/m over 10 m: $M_y = 1500$ kNm. Doubling $L$ multiplies $K_{MM}$ by 8.
12. Radial return of (60, 80) onto a circle of radius 50: (30, 40).

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. PDF page = printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018).
  (Cited as G with its printed page numbers; Chapter 2 is on pp. 25–49.)

**Works cited by the thesis and mentioned in these notes** (author–year as the guide gives them; full details
are in the thesis's own reference list): Winkler 1867; Hutchinson 2001; Hughes 2000; Reddy 2015; Astley 1992;
Simo & Taylor 1985; Huang & Griffiths 2009; Dormand & Prince 1980; Panteghini & Lagioia 2014.

**Background material** (virtual work, small rotations, Kuhn–Tucker conditions, Gauss quadrature, shear
locking, Newton–Raphson, return mapping) is standard textbook content explained in the guide and written out
in this course; no textbook page numbers are given, because they could not be checked here.
