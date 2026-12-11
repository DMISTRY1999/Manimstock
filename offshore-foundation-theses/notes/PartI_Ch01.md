# Part I, Chapter 1 — The big picture: why fast caisson design matters

*Lecture notes to read alongside the video "Part I, Chapter 1: The big picture"
(`offshore-foundation-theses/videos/`). They follow the video section by section and say where
every idea, number and formula comes from, so you can check it and cite it.*

---

## How to read the citations

| Tag | Meaning |
|---|---|
| **[S18 §1.2]**, **[S18 Fig. 1.3]**, **[S18 Table 1.1]** | Suryasentana, S. K. (2018), the DPhil thesis this Part explains: the section, figure or table *as numbered in the thesis*. |
| **[G p. 15]** | The study guide *Two Offshore Foundation Theses, Fully Explained* (the source these lectures were built from), printed page 15. |
| **[cited in S18, via G p. 14]** | A work the thesis cites. The guide gives author and year only, so the full reference is not reproduced here. |
| **Background (added)** | Standard textbook material added in this course to help you follow the thesis. It is not a claim of the thesis. |
| **Worked here / Illustration** | A calculation done in the guide or in this course. "Illustration" means made-up numbers that only show how a formula behaves. |

**About thesis page numbers.** The guide gives equation, figure, table and section numbers of the
thesis, but for Chapter 1 it does not give the printed thesis page of each item. So these notes cite
the thesis by section, figure or table number, and give the **guide page** where the material is
explained. If you have the thesis PDF: PDF page = printed thesis page + 7 [G p. 6]; Chapter 1 runs
over roughly the first twenty printed pages of the thesis. (The original thesis page for each item
was not available when these notes were written.)

**Equations in this chapter.** Chapter 1 of the thesis contains **no numbered equations** [G p. 13–24].
Every formula below is either an illustration from the guide or background added in this course,
and is labelled as such. Numbered thesis equations start in Chapter 2.

---

## Learning objectives

By the end of this chapter you should be able to:

1. Explain why offshore wind farms need foundation design methods that are both quick and accurate.
2. Describe a suction caisson, and how suction pushes it into the seabed.
3. Name the three limit states (FLS, SLS, ULS) and say what each one needs from a model.
4. Explain what oxCaisson is, and why it comes as a family of three models.
5. Read the thesis notation for loads, displacements and work.

**The chapter in one paragraph.** A large offshore wind farm needs hundreds of foundations, and
finding the best size for each one, and the best layout, means evaluating a huge number of
candidate designs. The accurate method, three-dimensional finite element analysis (3DFE), is far
too slow to run thousands of times; the fast methods are accurate only for the idealised soils and
loads they were built for. Chapter 1 explains this gap and introduces the thesis's answer,
**oxCaisson**: a family of spring (Winkler) models that run in seconds yet give nearly the same
answers as 3DFE, because they are calibrated against it [G p. 13].

---

## 1. Why offshore wind?

### Onshore versus offshore

Wind turbines turn the energy of moving air into electricity, and they are grouped into wind farms.
Onshore farms are cheaper to build and maintain; offshore farms have less visual impact, and the
wind at sea is **steadier and stronger** [S18 §1.1; G p. 13]. That second point is the reason the
industry accepts the higher cost of working at sea.

### The cost story

In 2012 the UK government set a target to cut the cost of offshore wind power by a third, to
**£100/MWh by 2020**. By 2016, four years early, the average had already fallen to **£97/MWh**
[ORE Catapult 2017, cited in S18, via G p. 14].

*Worked here [G p. 14].* "Down by a third to £100/MWh" means the 2012 starting point was about
£150/MWh, because two thirds of £150 is £100. Then 97/150 = 0.65, so the cost had fallen by about
35 % — slightly more than the one-third target, and four years early.

**Why did the cost fall?** Mainly through *economies of scale*: bigger turbines and larger projects.
Fewer, bigger turbines produce the same energy, so there are fewer foundations to install and fewer
machines to maintain [S18 §1.1; G p. 14].

### Why bigger turbines are good news for power and bad news for foundations

> **Background (added; standard wind-energy physics, not from the thesis) [G p. 14].**
> The power a rotor of diameter $D$ extracts from wind of speed $v$ and air density $\rho$ is
> $$P = \tfrac12\,\rho\,A\,v^3\,C_p, \qquad A = \frac{\pi D^2}{4},$$
> where $C_p$ is the power coefficient of the rotor. Substituting the swept area,
> $$P = \frac{\pi}{8}\,\rho\,v^3\,C_p\,D^2 \;\propto\; D^2 .$$
> Everything except $D^2$ is set by the wind and the blade design, so **power grows with the
> square of the diameter**: double $D$ and you get about four times the power from one foundation.

> **Background (added) — the catch.** The thrust on the rotor has the same area in it,
> $T = \tfrac12\rho A v^2 C_T \propto D^2$, and a bigger rotor sits on a taller tower, so the lever
> arm $h$ to the seabed also grows roughly with $D$. The overturning moment at the seabed is
> $$M = T\,h \;\propto\; D^2 \cdot D = D^3 \quad\text{(roughly)}.$$
> So the moment the foundation must resist grows *faster* than the power. The guide states the same
> conclusion in words: "a bigger rotor on a taller tower also pushes harder with a longer lever arm,
> so the overturning moment at the seabed grows quickly, and the foundation must grow with it"
> [G p. 14].

**Definition (added): overturning moment.** The turning effect of the horizontal wind and wave loads
about the seabed: the horizontal force times the height at which it acts, $M = T\,h$.

*Illustration (video).* A rotor with $D = 220$ m in an 11 m/s wind with $C_T \approx 0.8$:
$A \approx 38\,000$ m², $T \approx \tfrac12(1.225)(38\,000)(11^2)(0.8) \approx 2.3$ MN, and with a lever
arm of about 150 m, $M \approx 340$ MN m. *Worked example (illustration):* a rotor 20 % bigger gives
$1.2^2 = 1.44$ times the power but about $1.2^3 \approx 1.73$ times the moment.

---

## 2. How do you hold a turbine up at sea?

**Monopiles.** Most offshore turbines stand on monopiles [WindEurope 2017, cited in S18, via G p. 14]:
a single large-diameter steel tube driven (hammered) or drilled into the seabed. As turbines grow and
water gets deeper (more than about **40 m**), monopiles become uneconomically large [S18 §1.1; G p. 14].

**Jackets on suction caissons.** The alternative studied in the thesis is a multi-legged steel frame
(a *jacket*) standing on suction caissons [S18 Fig. 1.1; G p. 14]. Ørsted (then DONG Energy) installed
the first "suction bucket jacket" for offshore wind in **2014**, at the **Borkum Riffgrund 1** wind farm:
a three-legged jacket on suction caissons [S18 Fig. 1.2; G p. 14]. Oil and gas had used suction caissons
for years, mainly as anchors [Bye et al. 1995; Byrne & Houlsby 2003; Houlsby, Ibsen & Byrne 2005, cited
in S18, via G p. 14].

**Definition (added): jacket.** A steel lattice frame on three or four legs, each leg resting on its own
foundation (a pile or a suction caisson).

**Other options** are gravity-based foundations (heavy bases that rely on their own weight), piled
jackets and floating foundations; the choice depends on water depth, soil, turbine size and more
[S18 §1.1; G p. 14].

### Why several small feet can beat one big pile

A monopile resists the whole overturning moment by bending and by pushing sideways on the soil. A
jacket turns most of that moment into a **push–pull pair of vertical loads** on its feet [G p. 14,
background box]. The guide adds an important caution: each caisson still sees **all six load
components**, which is why the thesis insists on full six-degree-of-freedom (6DoF) loading [G p. 14].

> **Derivation (added in this course): $\Delta V \approx M/s$.**
> Take two rows of jacket feet a distance $s$ apart, and take moments about the centre of the base.
> The windward feet are pulled up by $\Delta V$ and the leeward feet pushed down by $\Delta V$, each a
> distance $s/2$ from the centre. Moment equilibrium gives
> $$M = \Delta V\,\frac{s}{2} + \Delta V\,\frac{s}{2} = \Delta V\, s
> \quad\Longrightarrow\quad \Delta V = \frac{M}{s}.$$
> Doubling the leg spacing halves the push–pull load on each foot, which is why jackets are wide at
> the base. *Illustration:* $M = 340$ MN m and $s = 30$ m give $\Delta V \approx 11$ MN. (This is a
> simplified planar picture; a real three- or four-legged jacket shares the load between legs
> according to its geometry and the load direction.)

---

## 3. What a suction caisson is, and how it goes in

A suction caisson (also called a suction bucket, bucket foundation or skirted foundation) is a
circular steel **"upside-down bucket"** [S18 §1.1; G p. 14]. Its parts:

- the **skirt** — the thin cylindrical wall;
- the **lid** — the top plate;
- the **soil plug** — the soil trapped inside the skirt.

It is short and wide: in this course we describe it as having skirt length $L$ about equal to or less
than its diameter $D$ (the guide's "at a glance" figure shows this stubby shape; the thesis treats
caissons with low $L/D$).

### Installation (thesis Fig. 1.3)

The key advantage over a monopile is the way it is installed [S18 Fig. 1.3; G pp. 14–15]:

1. It first sinks partway into the seabed under its **own weight**.
2. Pumps remove the water trapped under the lid. The pressure inside drops below the pressure outside,
   and this pressure difference pushes the caisson the rest of the way down.
3. In sand, the suction also drives water to **seep upward** through the soil plug. This lowers the
   resistance at the skirt tip and along the inner wall, which helps installation
   [Houlsby & Byrne 2005b, cited in S18, via G p. 15].
4. Pumping water back in reverses the process, so **decommissioning is easy**.

### Why suction pushes the caisson down

Once the skirt tip has sealed itself into the seabed, the water under the lid is trapped. Pumping some
of it out lowers the pressure inside by the **suction** $s$. The water above the lid is still at full
pressure, so the lid feels a net downward force equal to the suction times the lid area: in effect the
caisson is pressed in by the weight of the sea above it [G p. 15].

> **Derivation (added in this course).** Let the water depth above the lid be $h$. Outside, the
> pressure on the lid is $p_\text{out} = \gamma_w h$; inside, the pump lowers it to
> $p_\text{in} = \gamma_w h - s$. The net downward force on a lid of area $A$ is
> $$F_\text{down} = (p_\text{out} - p_\text{in})\,A = \big[\gamma_w h - (\gamma_w h - s)\big]A
> = s\,A = s\,\frac{\pi D^2}{4}.$$
> The hydrostatic parts cancel: **the water depth drops out**, and only the suction matters.

*Worked example (illustration from the guide) [G p. 15].* $D = 8$ m, $s = 100$ kPa:
$A = \pi(8)^2/4 = 50.3$ m², so $F \approx 100 \times 50.3 \approx 5030$ kN, about the weight of
510 tonnes — from a pump rather than ballast or a hammer.

*Worked example (illustration, this course).* $D = 12$ m, $s = 60$ kPa: $A = 113.1$ m²,
$F \approx 6790$ kN ≈ 690 tonnes. Doubling $D$ at the same suction multiplies the force by four,
because the area goes with $D^2$.

---

## 4. Background: why upward seepage weakens sand

The guide explains the seepage effect through the **principle of effective stress** and marks it as
background [G p. 15]. This section of the video builds that background in full.

**Definition (background): effective stress.** The part of the total stress carried by the soil grains
through their contacts. Terzaghi's principle:
$$\sigma' = \sigma - u,$$
where $\sigma$ is the total stress and $u$ the pore water pressure. The friction and bearing resistance
of sand depend on $\sigma'$ [G p. 15]. (Friction on an interface, for example, is about
$\tau_\text{max} = \sigma'\tan\delta$, with $\delta$ the interface friction angle — background.)

**Definition (background): hydraulic gradient.** The loss of water head per unit length of flow path,
$i = \Delta h / L$. It is what drives water through soil.

> **Derivation (background, added in this course).** At depth $z$ below the top of the soil plug:
> 1. Total vertical stress: $\sigma_v = \gamma_\text{sat}\,z$.
> 2. With upward flow at gradient $i$, the pore pressure is the hydrostatic value plus the extra head:
>    $u = \gamma_w z + i\,\gamma_w z$.
> 3. Effective stress: $\sigma'_v = \sigma_v - u = (\gamma_\text{sat} - \gamma_w)\,z - i\,\gamma_w z$.
> 4. With the submerged unit weight $\gamma' = \gamma_\text{sat} - \gamma_w$:
>    $$\sigma'_v = (\gamma' - i\,\gamma_w)\,z .$$
> 5. Setting $\sigma'_v = 0$ gives the **critical hydraulic gradient**
>    $$i_c = \frac{\gamma'}{\gamma_w} \approx 1 .$$
>    At $i_c$ the grains carry nothing: the sand "boils". The guide notes this failure, called
>    **piping**, as the reason suction cannot be raised without limit [G p. 15, background].

*Illustrations (this course).* With $\gamma' = 10.2$ kN/m³ and $\gamma_w = 9.81$ kN/m³,
$i_c = 1.04$; at $z = 3$ m and $i = 0.5$, $\sigma'_v = (10.2 - 4.9)(3) \approx 16$ kPa against 31 kPa with no
flow, so the friction is roughly halved. With $\gamma' = 8.5$, $i = 0.6$, $z = 4$ m: $i_c = 0.87$ and
$\sigma'_v \approx 10.5$ kPa against 34 kPa with no flow.

**Why this helps installation.** Water flowing upward inside the caisson carries part of the weight of
the grains, so the effective stress next to the inner skirt and at the tip falls, and so does the
penetration resistance [G p. 15].

---

## 5. Why suction caissons suit offshore wind

The thesis gives four reasons [S18 §1.1; G p. 15]:

1. **Turbines keep getting larger**, which pushes monopiles towards uneconomic sizes.
2. **Deeper water**: as farms move further out, installing monopiles can cost more than installing caissons.
3. **Fast installation**: a caisson foundation can be installed within a few hours, in one operation,
   with cheaper equipment. A monopile needs several operations that can take days, and weather delays
   make this worse [Byrne et al. 2000, cited in S18, via G p. 15].
4. **Quiet installation**: some countries, such as Germany, limit underwater noise. Pile driving needs
   expensive noise-reduction equipment; suction installation stays below the limits.

**Definition (added): weather window.** A stretch of time when wind and waves are calm enough for a
vessel to work safely. *Why speed matters (added reasoning):* installation vessels cost a great deal per
day whether working or waiting, so a job that fits in one short window avoids waiting for the next one.

---

## 6. The problem the thesis tackles

Existing caisson design methods are **either accurate but slow, or fast but accurate only for limited
ground profiles and load cases** [S18 §1.2; G p. 15]. For oil and gas this hardly matters: a few one-off
caissons can afford a slow method. A wind farm has hundreds of foundations, so computational efficiency
becomes a core requirement [G p. 15].

**Candidate space and shortlist.** Optimising a farm (foundation sizes, layout and so on) needs many
iterations over the set of all feasible designs, the **candidate space** [G p. 15]. Because accurate
checks are slow, engineers first cut it down — by judgement or by fast, rough methods — to a
**shortlisted space**, and only the shortlist is checked with 3DFE. If the rough step throws out the
true optimum, the final design is sub-optimal and the saving a better design would have brought is lost:
a **lost opportunity cost** [S18 Fig. 1.4; G p. 16].

*Worked example (illustration from the guide) [G p. 16].* 100 locations × 1000 combinations of diameter
and skirt length = 100 000 analyses. At 10 h per 3DFE analysis: $10^6$ h ≈ 114 years. At 1 s per
analysis: 100 000 s ≈ 28 hours.

*Worked example (illustration, this course).* 50 locations × 400 pairs = 20 000 analyses:
200 000 h ≈ 23 years with 3DFE, about 5.6 h with a 1-second method.

**A note on the word "accuracy"** [G p. 16]. In the thesis, "accuracy" means how correctly a method solves
its *own assumed, idealised model* of the problem, not how well it matches reality. When oxCaisson is
called accurate, it means it reproduces the 3DFE solution of the same idealised soil–caisson problem.

---

## 7. The proposed solution: oxCaisson

oxCaisson is a **family of computationally efficient design methods** for suction caissons, meant for
time-critical applications such as large-scale design optimisation — hence the thesis title,
"time-critical design methods" [G p. 16]. Unlike existing fast methods, they work for most ground
conditions of practical importance [G p. 16]:

- homogeneous (uniform) soil;
- non-homogeneous soil, whose stiffness changes with depth;
- multi-layered soil;

and they handle the complete **six-degree-of-freedom loading**: two horizontal forces, a vertical force,
two overturning moments and a torque [G p. 16].

**Definition (background): surrogate model.** A cheap model trained to imitate the input–output behaviour
of an expensive one [G p. 16, background]. Each oxCaisson method is calibrated against 3DFE results, which
makes it a surrogate of 3DFE: about the same accuracy in a small fraction of the time, so the candidate
space can be searched thoroughly and the true optimum is less likely to be missed [S18 Fig. 1.4; G p. 16].
Unlike a blind curve fit, the surrogate has the structure of a mechanical model (Winkler springs).

**The six load components and their partners.** The video writes the load and displacement vectors as
$$\vec P = [\,H_x,\ H_y,\ V,\ M_x,\ M_y,\ Q\,]^\top, \qquad
\vec S = [\,S_x,\ S_y,\ S_z,\ \Theta_x,\ \Theta_y,\ \Theta_z\,]^\top,$$
each load paired with the displacement in its own direction. (The symbols for the displacement
components follow the thesis's notation as introduced in its Chapter 2; the guide lists them in the
Part I symbols list.)

**How much faster?** (Forward pointers to later chapters, reported in the thesis) [G p. 16]:

| Thesis chapter | 3DFE | oxCaisson | Speed-up (worked in the video) |
|---|---|---|---|
| Ch. 3 (oxCaisson-LE, 144 analyses) | 36 h | < 1 s in total | > 130 000× |
| Ch. 6 (oxCaisson-NLE) | 5 h | 2 s | 9000× |
| Ch. 9 (oxCaisson-LEPP) | 1.7 h | 14 s | ≈ 440× |

---

## 8. Limit states: the three checks every foundation must pass

**Definition 1.1 (thesis): limit state.** "A condition beyond which a structure, or part of it, exceeds a
specified design requirement" [S18 Definition 1.1; G p. 17]. Note that a limit state need not be a
collapse: excessive tilt is a failure too.

| Limit state | What it checks [S18 §1.2; G p. 17] | How the foundation behaves | Typical design question (added in the guide) |
|---|---|---|---|
| **FLS**, fatigue | Damage that builds up from repeated loads | Loads small, behaviour close to linear elastic | Is the stiffness right, and does repeated loading stay harmless? |
| **SLS**, serviceability | Displacement stays within what normal use allows | Loads pass the linear range; the curve bends | Will the turbine tilt or settle more than allowed? |
| **ULS**, ultimate | The foundation carries the load without failing | Load reaches the ultimate capacity; displacements become excessive | Can it survive the extreme storm? |

Thesis **Fig. 1.5** draws all three on one idealised load–displacement curve: straight at first (FLS),
then curving over (SLS), then flattening at the capacity (ULS) [S18 Fig. 1.5; G p. 17].

> **Background (from the guide, not from the thesis) [G p. 17]: why each limit state needs a different
> model.** A turbine sees millions of small load cycles, so the fatigue check mainly needs the
> small-strain, linear elastic stiffness, which also sets the natural frequency of the
> turbine–tower–foundation system. The serviceability check needs the curved, non-linear part. The
> ultimate check needs a model that knows when the soil fails under combined loads. A linear spring
> cannot answer the last two; a pure capacity calculation cannot answer the first two.

> **Background (added in the video).** The natural frequency of a mass $m$ on a spring of stiffness $k$
> is $f_n = \frac{1}{2\pi}\sqrt{k/m}$, which is why foundation stiffness matters for FLS: it moves the
> frequency of the whole structure.

The thesis reviews only methods that can assess **all three** limit states, so it leaves out methods such as
**limit analysis**, which assesses only ULS [Aubeny et al. 2003; Aubeny & Murff 2005, cited in S18, via
G p. 17]. *Background (guide p. 17–18):* limit analysis uses the bound theorems of plasticity to bracket
the collapse load and never computes displacements before collapse, so it says nothing about FLS or SLS.

---

## 9. Worked example: one curve, three regions

*This whole section is an illustration from the guide, not from the thesis* [G p. 17].
Let load $F$ and displacement $u$ follow the hyperbola
$$F = \frac{K\,u}{1 + K u / F_u},$$
with initial stiffness $K$ and capacity $F_u$, and define the load ratio $f = F/F_u$.

**Definitions (added).** *Secant stiffness* $K_s = F/u$: slope of the line from the origin to the current
point. *Tangent stiffness* $K_t = dF/du$: slope of the curve itself at that point.

> **Derivation (worked in the video) — secant stiffness.**
> $$F\Big(1 + \frac{Ku}{F_u}\Big) = Ku \;\Rightarrow\; F + \frac{F}{F_u}Ku = Ku \;\Rightarrow\;
> F = Ku - fKu = Ku(1-f) \;\Rightarrow\; \boxed{\;\frac{F}{u} = K(1-f)\;}$$
> This is the guide's result $F/u = K(1-f)$ [G p. 17].

> **Derivation (worked in the video) — displacement.** From $F = Ku(1-f)$,
> $$u = \frac{F}{K(1-f)} = \frac{F_u}{K}\,\frac{f}{1-f}.$$

> **Derivation (added in the video) — tangent stiffness.** By the quotient rule,
> $$\frac{dF}{du} = \frac{K(1 + Ku/F_u) - Ku\,(K/F_u)}{(1 + Ku/F_u)^2} = \frac{K}{(1+Ku/F_u)^2},$$
> and since $1 + Ku/F_u = 1/(1-f)$ (from $F = Ku(1-f)$),
> $$\boxed{\;\frac{dF}{du} = K(1-f)^2\;}$$

**Reading the three regions** [G p. 17]. At 10 % of capacity the secant stiffness is $0.9K$ (nearly linear:
FLS); at 50 % it is $0.5K$ (clearly non-linear: SLS); at 90 % it is $0.1K$. The displacement at 90 % is
$9F_u/K$, against $0.11F_u/K$ at 10 %: **nine times the load gives about 81 times the displacement** —
the "excessive displacement" that marks ULS.

*Worked example (illustration, this course).* $K = 500$ MN/m, $F_u = 50$ MN, $F = 40$ MN: $f = 0.8$,
$F_u/K = 0.1$ m, $u = 0.1 \times 0.8/0.2 = 0.4$ m, $K_s = 100$ MN/m, $K_t = 20$ MN/m.

---

## 10. Background primer: stress, strain and three soil models

*This section is background added in the course, so that the soil-model names used in Table 1.1
(linear elastic; small-strain non-linear elastic; linear elastic, perfectly plastic with von Mises
yield) [S18 Table 1.1; G p. 21] make sense.*

**Stress and strain.** Normal stress $\sigma$ and shear stress $\tau$ act on a small soil element.
Normal strain $\varepsilon = \Delta L/L$; shear strain $\gamma$ is the change of a right angle.

**Linear elasticity (Hooke's law).** $\sigma = E\varepsilon$, $\tau = G\gamma$, with
$$G = \frac{E}{2(1+\nu)}.$$
**Poisson's ratio** $\nu = -\varepsilon_\text{lateral}/\varepsilon_\text{axial}$. For undrained clay
(no volume change) $\nu \to 0.5$, so $E \approx 3G$. *Illustration:* $E = 30$ MPa, $\nu = 0.49$ give
$G = 30/2.98 \approx 10.1$ MPa.

**Three soil models.**
- **Linear elastic (LE):** straight stress–strain line; unloading retraces it.
- **Non-linear elastic (NLE):** the stiffness falls as strain grows (the video shows a typical
  degradation curve of the form $G/G_0 = 1/[1 + (\gamma/\gamma_r)^a]$, an illustration), but unloading
  still retraces the same curve: no permanent strain.
- **Linear elastic, perfectly plastic (LEPP):** linear up to yield, then constant stress; unloading
  leaves a **permanent strain**. The soil "remembers".

**Undrained shear strength** $s_u$: the largest shear stress clay can carry when loaded too fast for water
to drain.

> **Derivation (background): von Mises yield in pure shear.** Von Mises yield occurs when
> $\sqrt{3J_2} = \sigma_y$, with
> $J_2 = \tfrac16\big[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\big]$.
> In pure shear $\tau$: $\sigma_1 = \tau$, $\sigma_2 = 0$, $\sigma_3 = -\tau$, so
> $J_2 = \tfrac16(\tau^2 + \tau^2 + 4\tau^2) = \tau^2$ and $\sqrt{3J_2} = \sqrt3\,\tau$.
> Choosing $\sigma_y = \sqrt3\,s_u$ makes the clay yield exactly when $\tau = s_u$.
> (Standard plasticity; for a textbook treatment see any text on plasticity or soil mechanics. No page
> reference is given here.)

---

## 11. Existing approach 1: the macro-element model

The macro-element (or force resultant) model describes the whole foundation only through its resultant
global forces and moments and the matching global displacements and rotations; it does not model the
soil element by element [S18 §1.2; G p. 18]. Its three key parts [G p. 18]:

1. A **yield surface** (failure envelope) that sets the largest allowable load combinations, usually with
   a hardening law that lets it grow or shrink.
2. A **flow rule** that sets the plastic (permanent) displacements during yielding.
3. A **linear elastic stiffness matrix** for the response inside the yield surface.

*In plain words (guide's Idea Box) [G p. 18]:* picture the loads as a point in "load space"; the yield
surface is a closed surface around the origin, a bit like a rugby ball. Inside it the foundation is an
elastic spring; on it, it yields, and the flow rule says which way it moves permanently. Chapter 2 uses
the same three ingredients for each *slice* of the caisson.

**Strengths** [G p. 18]: few inputs and outputs (simple), low-dimensional input space (fast), easy to couple
with structural analysis programs. Models exist for clay [Martin 1994; Martin & Houlsby 2001] and sand
[Byrne 2000; Houlsby & Cassidy 2002; Cassidy et al. 2002, 2004; Bienen et al. 2006], and for suction
caissons in clay [Cassidy et al. 2006] and sand [Foglia et al. 2015] (all cited in S18, via G p. 18).

**Weaknesses** [G p. 18]:
- It tends to be **overfitted** to its calibration data, which usually comes from idealised soil profiles.
  Example: the Doherty et al. (2005) model, calibrated for stiffness varying continuously with depth,
  performs poorly in multi-layered soil [see Suryasentana et al. 2017, cited in S18, via G p. 18].
- Its parameters **mix soil and foundation properties**, so a model calibrated for a rigid foundation is not
  accurate for a flexible one.

*Why overfitting happens (guide's reasoning) [G p. 19]:* a whole 3D soil body is squeezed into a handful of
global parameters, which quietly absorb features of the calibration family (such as stiffness rising
smoothly with depth). A layered profile redistributes the reactions along the skirt differently, and a few
global numbers cannot "know" about that.

---

## 12. Existing approach 2: the Winkler (spring) model

The Winkler model is widely used for deep foundations: the **p-y** method (piles loaded sideways; $p$ is the
lateral soil reaction per unit length, $y$ the lateral displacement) and the **t-z** method (axial loading;
$t$ shaft friction, $z$ axial displacement) are Winkler models [Kraft et al. 1981; Murchison & O'Neill 1983;
API 2002; DNV 2013, cited in S18, via G p. 19].

**Winkler hypothesis** [S18 §1.2; G p. 19]: the soil continuum is replaced by independent springs along the
foundation, and *each local soil reaction depends only on the local displacement*. In symbols (added):
$p(x) = k\,y(x)$. In most existing Winkler models the spring law is non-linear and shaped like thesis
Fig. 1.5 [G p. 19].

*In plain words (guide) [G p. 19]: a bed of springs versus a block of jelly.* Press jelly and the surface
dips around your finger too; press one spring in a bed of springs and only that spring moves. Real soil is
the jelly; careful calibration of the springs (against 3DFE, in oxCaisson) keeps the error small.

> **Derivation (background, added in the video): beam on elastic foundation.** For a beam of bending
> stiffness $EI$ carrying a distributed load $q(x)$, $EI\,y'''' = q(x)$. If the only load is the soil
> pushing back, $q = -p = -k\,y$, so
> $$EI\,\frac{d^4y}{dx^4} + k\,y = 0,$$
> with decaying solutions $y = e^{-\beta x}(A\cos\beta x + B\sin\beta x)$, where
> $\beta = \sqrt[4]{k/(4EI)}$. The length $1/\beta$ sets how far along the beam a load is felt.
> *Illustration:* $k = 10$ MN/m², $EI = 1000$ MN m² give $\beta \approx 0.224$ m⁻¹, $1/\beta \approx 4.5$ m.
> (This is the classical Winkler beam result; no textbook page is cited here.)

**Strengths** [G p. 19]: more general than macro-elements; springs can be calibrated to be approximately
independent of the foundation's own properties; a flexible foundation can be modelled with deformable
structural elements and the same springs; local calibration allows local optimisation (e.g. varying the
wall thickness down a monopile [Kallehave et al. 2015, cited in S18, via G p. 19]); applies directly to any
soil profile. **Weakness:** it ignores the interaction between springs, so its prediction can drift from
true continuum behaviour [G p. 19].

**The gap in the literature** [S18 §1.2; G p. 19]. A four-spring Winkler model for laterally loaded caissons
existed [Gerolymos & Gazetas 2006a,b,c; Varun et al. 2009], similar to the PISA method for short monopiles
[Byrne et al. 2015, 2017] (cited in S18, via G p. 19). But it was calibrated for **solid caissons without
skirts**, so it ignores the deformation of the soil plug inside a suction caisson. At the time of writing,
**no Winkler model for suction caissons existed**; filling this gap is the starting point of the thesis.

---

## 13. Existing approach 3: 3D finite element analysis (3DFE)

3DFE models the soil as a three-dimensional continuum [S18 §1.2; G p. 20]. It is versatile and rigorous and
has been used widely for suction caissons: capacity in clay and sand [Palix et al. 2010; Vulpe 2015; Achmus
et al. 2013], transient vertical loads in sand [Thieken et al. 2014; Cerfontaine et al. 2016], and seepage
during installation or extraction [Erbrich & Tjelta 1999; Tran & Randolph 2008; Vásquez et al. 2010; Lehane
et al. 2014] (all cited in S18, via G p. 20). Its drawbacks are a **complex set-up and low computational
efficiency**, which make it unsuitable for time-critical work [G p. 20]. In the thesis, 3DFE is the
"truth" against which oxCaisson is calibrated and checked [G p. 20].

> **Background (added in the video): how the finite element method works.**
> 1. **Chop up** (discretise) the body into elements joined at nodes.
> 2. **Element stiffness.** For a bar element of length $L$, area $A$ and modulus $E$, $k = EA/L$ and
>    $$\begin{bmatrix} f_1 \\ f_2 \end{bmatrix} = \frac{EA}{L}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
>    \begin{bmatrix} u_1 \\ u_2 \end{bmatrix}.$$
> 3. **Assemble** the element matrices into the global system $\mathbf K\,\vec u = \vec F$. For two bars
>    in series, $\mathbf K = \begin{bmatrix} k_a & -k_a & 0 \\ -k_a & k_a + k_b & -k_b \\ 0 & -k_b & k_b \end{bmatrix}$.
> 4. **Solve** after applying the supports.
>
> *Worked example (this course).* With $k_a = k_b = k$, node 1 fixed and load $P$ at node 3, striking out
> row and column 1 leaves $\begin{bmatrix} 2k & -k \\ -k & k \end{bmatrix}\begin{bmatrix} u_2 \\ u_3 \end{bmatrix}
> = \begin{bmatrix} 0 \\ P \end{bmatrix}$. Row 1 gives $u_3 = 2u_2$; row 2 then gives $u_2 = P/k$ and
> $u_3 = 2P/k = P(2L)/(EA)$ — exactly the textbook extension of a bar of length $2L$.
>
> **Why 3DFE is slow:** a 3D caisson mesh has of the order of $10^5$ nodes × 3 displacement components ≈
> $3\times10^5$ unknowns, and non-linear soil needs the system solved many times (Newton–Raphson
> iterations) [video illustration].

---

## 14. How the oxCaisson family is organised

oxCaisson is a family built on the Winkler framework of Chapter 2. Soil reactions are either spread along
the skirt or concentrated at the base, and the methods are **hierarchical** [S18 §1.3; G pp. 20–21]:

1. **oxCaisson-LE** — homogeneous, linear elastic soil (thesis Chapter 3).
2. An **energy-based method** for stiffness that changes with depth (Chapter 4).
3. **Flexible caissons** — the skirt modelled with deformable beam elements (Chapter 5).
4. **oxCaisson-NLE** — small-strain non-linear elastic soil (Chapter 6).
5. **oxCaisson-LEPP** — linear elastic springs combined with plastic yield surfaces calibrated against
   3DFE in linear elastic, perfectly plastic soil with a von Mises yield criterion (Chapter 9).

**Thesis Table 1.1 — which limit states each method can check** [S18 Table 1.1; G p. 21]:

| Method | FLS | SLS | ULS | Soil model (added by guide) | Main chapter (added by guide) |
|---|---|---|---|---|---|
| oxCaisson-LE | Yes | No | No | Linear elastic | 3 (with 4 and 5) |
| oxCaisson-NLE | Yes | Yes | No | Small-strain non-linear elastic | 6 |
| oxCaisson-LEPP | Yes | Yes | Yes | Linear elastic, perfectly plastic (von Mises) | 9 (with 7 and 8) |

All three cover FLS because NLE and LEPP extend LE and keep its small-strain stiffness [G p. 21].
*Why the table looks this way (guide's reasoning) [G p. 21]:* a linear model gives a straight line — the FLS
part of Fig. 1.5 — and can never curve over; NLE reproduces the curved SLS part but has no yield surface, so
it cannot say when the soil fails or leave permanent displacement; only LEPP has a yield surface defining
the ultimate soil reactions, so only it reaches ULS. Items 2 and 3 of the list are extensions of
oxCaisson-LE, not separately named methods in Table 1.1.

---

## 15. Limitations the author states

[S18 §1.3; G pp. 21–22]

- **Wished in place.** Only post-installation behaviour is studied; installation and its effect on the soil
  are not modelled. (In reality installation disturbs the soil around the skirt — guide's note.)
- **Rigid lid**, although field measurements suggest it may not be [Shonberg et al. 2017, cited in S18, via
  G p. 21].
- **Monotonic loading only** (loads increasing steadily in one direction). Cyclic loading matters: studies of
  cyclic lateral [Zhu et al. 2013] and vertical loads [Kelly et al. 2006; Bienen et al. 2018a,b] found that
  accumulated settlement grows with the number of cycles and the amplitude, and tensile loading comes with
  large displacements, so SLS may govern under cyclic loading [cited in S18, via G pp. 21–22]. LEPP could be
  extended to cyclic loading, but that is not done. **Dynamic effects** are not considered either.
- **Simplified soil models; cohesive (clay-like) soils only** — no results for sand [G p. 22].
- **Complexity added one step at a time, on purpose**, so that the mapping from 3DFE to oxCaisson is clear at
  every step [G p. 22].

*Watch out (guide's Caution box) [G p. 22]:* real turbine loads are cyclic, many sites are sandy, and
installation changes the soil; the calibrated formulas cover monotonic loading of wished-in-place caissons
in idealised cohesive soil.

---

## 16. The road ahead: outline, software and notation

**Thesis outline** [S18 §1.4; G p. 22]:

| Chapter | What it does |
|---|---|
| 2 | The Winkler framework on which all oxCaisson models are based, and its finite element implementation |
| 3 | Linear elastic soil reaction formulas for oxCaisson-LE |
| 4 | Energy-based design method for soil whose stiffness changes with depth |
| 5 | oxCaisson-LE with deformable skirt elements (flexible caissons) in non-homogeneous linear elastic soil |
| 6 | Non-linear elastic soil reaction formulas for oxCaisson-NLE |
| 7 | Numerical procedures for finding failure envelopes (also giving soil-reaction yield surfaces) |
| 8 | Framework for globally convex failure envelopes and thermodynamically consistent plastic potentials |
| 9 | Yield surfaces of the soil reactions in LEPP soil with von Mises criterion (undrained clay) |
| 10 | Example case study |
| 11 | Contributions and future research |

**Software.** Unless stated otherwise, all finite element analyses use **Abaqus v6.13** [Dassault Systèmes
2014, cited in S18, via G p. 22].

**Notation** [S18 §1.4; G p. 23]:
- Vectors carry an arrow ($\vec x$) and are **column vectors**: $\vec x = [x_1, x_2, x_3]^\top$; $\top$ means
  transpose.
- Matrices are **bold**; lower case ($\mathbf k$) for one slice (local), upper case ($\mathbf K$) for the whole
  caisson (global).
- A **tilde** marks a normalised, dimensionless variable ($\tilde x$), e.g. force ÷ (soil modulus × $D^2$).
- The dot product is written either way: $\vec x\cdot\vec y = \vec y^\top\vec x$.
- "Displacements" include rotations; "loads" include moments.

**Work conjugacy.** Each load is paired with its own displacement, so their dot product is work
[G p. 23]. *Illustration from the guide [G p. 23]:* $\vec P = [100, 0, 500]^\top$ kN and
$\vec S = [0.01, 0, 0.002]^\top$ m give $W = \vec P\cdot\vec S = 1 + 0 + 1 = 2$ kJ.
*Illustration (this course), all six components:* $\vec P = [200, 50, 1000, 0, 300, 0]^\top$ (kN, kN m) and
$\vec S = [0.005, 0.002, 0.001, 0, 0.004, 0]^\top$ (m, rad) give $W = 1 + 0.1 + 1 + 1.2 = 3.3$ kJ. A force pairs
with a displacement in its own direction; a moment pairs with a rotation (kN m × rad = kJ). Chapter 2 uses
work conjugacy all the time [G p. 23].

---

## Chapter summary

Thirteen points, as summarised in the guide [G pp. 23–24]:

1. Offshore wind costs fell fast: the UK target of £100/MWh by 2020 was beaten in 2016 at £97/MWh, mainly
   through bigger turbines and larger projects.
2. Monopiles become uneconomic for large turbines in deep water (> about 40 m); jackets on suction caissons
   (first used for offshore wind at Borkum Riffgrund 1, 2014) are a promising alternative.
3. A suction caisson sinks under its own weight and is then sucked in; in sand, upward seepage lowers the
   penetration resistance; reversing the pumping removes it. Installation is fast, cheap and quiet.
4. Wind farm design is a large optimisation; slow methods force a rough shortlist that can discard the true
   optimum (lost opportunity cost).
5. "Accuracy" means solving the assumed idealised model correctly, not matching reality.
6. FLS (near-linear), SLS (non-linear, displacement limits), ULS (capacity); limit analysis is excluded
   because it covers only ULS.
7. Macro-element models: simple, fast, easy to couple; but overfitted and mixing soil and foundation.
8. Winkler models: general, separate soil from structure; but ignore spring interaction, and none existed for
   suction caissons (the four-spring model ignores the soil plug).
9. 3DFE: rigorous and versatile, but complex and slow.
10. oxCaisson: hierarchical family of Winkler methods calibrated against 3DFE; LE → FLS, NLE → FLS + SLS,
    LEPP → all three (Table 1.1).
11. Speed-ups: 36 h vs < 1 s (Ch. 3); 1.7 h vs 14 s (Ch. 9).
12. Limitations: wished in place, rigid lid, monotonic loading, no dynamics, cohesive soils only.
13. Abaqus v6.13; vectors with arrows (columns), bold matrices, tilde = normalised.

---

## Check your understanding

The first seven questions and answers are from the guide [G p. 24]; the rest match the video.

1. **Why must a caisson design method be fast as well as accurate, when oil and gas managed with slow
   methods?** — Oil and gas uses a few one-off caissons; a wind farm has hundreds, and optimisation needs many
   iterations over a huge candidate space. A slow method forces a rough shortlist that may discard the true
   optimum.
2. **What does suction do in sand, besides pushing the caisson down?** — It drives upward seepage through the
   plug, lowering the effective stress and so the resistance at the tip and inner skirt.
3. **Match each limit state to the curve in thesis Fig. 1.5.** — FLS: initial straight part; SLS: curved part;
   ULS: where it flattens at capacity and displacements become excessive.
4. **Two reasons a macro-element calibrated for one situation may fail in another.** — Overfitting to idealised
   calibration profiles; parameters that mix soil and foundation properties.
5. **What is the Winkler hypothesis, and its main shortcoming?** — Each local reaction depends only on the local
   displacement; it ignores interaction between neighbouring points of the continuum.
6. **Why couldn't the four-spring model be used for suction caissons?** — It was calibrated for solid caissons
   without skirts, so it ignores soil-plug deformation.
7. **Why can NLE not be used for ULS, while LEPP can?** — NLE has no yield surface; LEPP couples elastic springs
   with yield surfaces representing the ultimate soil reactions.
8. *A rotor's diameter grows by 50 %; roughly how much bigger is the seabed moment?* — About $1.5^3 \approx 3.4$
   times (power grows only $1.5^2 = 2.25$ times).
9. *Same suction, caisson diameter doubled: the downward force?* — Four times bigger ($\propto D^2$).
10. *Upward flow at $i = 0.5$ in sand with $\gamma' = 10$ kN/m³: critical?* — No; $i_c \approx 1.02$.
11. *3DFE 2 h, oxCaisson 3 s: speed-up?* — 7200/3 = 2400×.
12. *At $f = 0.5$, tangent stiffness as a fraction of $K$?* — $(1-0.5)^2 = 0.25$.
13. *Partner displacement of the torque $Q$?* — The twist about the vertical axis.

---

## References

**Primary sources**

- Suryasentana, S. K. (2018). *Time-critical design methods for suction caisson foundations.* DPhil thesis in
  Engineering Science, Balliol College, University of Oxford. (Cited as S18. Thesis PDF: 253 pages; PDF page =
  printed page + 7.)
- *Two Offshore Foundation Theses, Fully Explained* — study guide to Suryasentana (2018) and Joseph (2018),
  prepared October 2026. (Cited as G with its printed page numbers; Chapter 1 is on pp. 13–24.)

**Works cited by the thesis and mentioned in these notes** (author–year as given in the guide; full details
are in the thesis's own reference list): Achmus et al. 2013; API 2002; Aubeny et al. 2003; Aubeny & Murff 2005;
Bienen et al. 2006, 2018a,b; Bye et al. 1995; Byrne 2000; Byrne et al. 2000; Byrne et al. 2015, 2017; Byrne &
Houlsby 2003; Cassidy et al. 2002, 2004, 2006; Cerfontaine et al. 2016; Dassault Systèmes 2014; DNV 2013;
Doherty et al. 2005; Erbrich & Tjelta 1999; Foglia et al. 2015; Gerolymos & Gazetas 2006a,b,c; Houlsby & Byrne
2005b; Houlsby & Cassidy 2002; Houlsby, Ibsen & Byrne 2005; Kallehave et al. 2015; Kelly et al. 2006; Kraft et
al. 1981; Lehane et al. 2014; Martin 1994; Martin & Houlsby 2001; Murchison & O'Neill 1983; ORE Catapult 2017;
Palix et al. 2010; Shonberg et al. 2017; Suryasentana et al. 2017; Thieken et al. 2014; Tran & Randolph 2008;
Varun et al. 2009; Vásquez et al. 2010; Vulpe 2015; WindEurope 2017; Zhu et al. 2013.

**Background material** (effective stress, wind power, beams on elastic foundations, finite elements,
von Mises plasticity) is standard textbook content written out in this course; no textbook page numbers are
given, because they could not be checked here.
