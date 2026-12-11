# Part I, Chapter 6: Small-strain, non-linear elastic soil, oxCaisson-NLE (Suryasentana 2018)

22 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 91–104 (guide text lines 4994–5718), thesis Sections 6.1–6.4, Definitions
6.1–6.2, Eqs 6.1–6.14, Tables 6.1–6.3, Figs 6.1–6.11. Lecture notes: [`notes/PartI_Ch06.md`](../../notes/PartI_Ch06.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | hook (twice the load, twice the movement?), where we are, the answer up front, plan | chapter intro | 91 |
| 1 | `S01_SmallStrain` | Definition 6.1, three strain ranges, why one linear G fails, grain-contact background | Def. 6.1 | 92 |
| 2 | `S02_SecantTangent` | secant vs tangent modulus animated, why tangent < secant, which one the thesis uses | §6.1 | 92 |
| 3 | `S03_HardinDrnevich` | Eq. 6.1, the hyperbola, asymptote G₀γ_ref, tangent G₀/4 at γ_ref | Eq. 6.1 | 92 |
| 4 | `S04_Darendeli` | Eq. 6.2, κ knob, G/G₀ table, slope −κ/4, lab databases | Eq. 6.2 | 92–93 |
| 5 | `S05_WorkedDegradation` | clay example 60 → 45 → 23 MPa | illustration | 93 |
| 6 | `S06_PyCurves` | p-y method, Bransby Eqs 6.3–6.5, two pairs of axes, why a scaling exists | Eqs 6.3–6.5 | 94 |
| 7 | `S07_OtherScalings` | Zhang & Andersen, Atkinson, Osman et al., plane strain vs caisson, which way round is β | §6.1 | 94–95 |
| 8 | `S08_Invariants` | 3DFE set-up, deviators, Eqs 6.6–6.7, rotate-the-axes demo | Eqs 6.6–6.7 | 95–96 |
| 9 | `S09_LabConversions` | triaxial and simple shear to ε_q, consistency check q = 3Gε_q | App. A.2 | 96 |
| 10 | `S10_Eq68Model` | Eq. 6.8, hypoelastic, constant ν, values analysed, single-element validation, worked example | Eq. 6.8, §6.2.2, Fig. 6.1 | 96–97 |
| 11 | `S11_GlobalResponse` | Fig. 6.2 set-up, our NLE curves, % kept table, HM coupling drift, Maxwell–Betti | Fig. 6.2 | 97 |
| 12 | `S12_SoilReactions` | Figs 6.3–6.5, spring curves look like G/G₀, coupling exception | Figs 6.3–6.5 | 97 |
| 13 | `S13_ScalingFactors` | log shift, curves sliding onto G/G₀ (animated), Definition 6.2, meaning of β | Fig. 6.6, Def. 6.2 | 97–98 |
| 14 | `S14_NonlinearSprings` | Eqs 6.9–6.12, why it works, worked 245 → 131 MPa, asymptotes | Eqs 6.9–6.12 | 98–99 |
| 15 | `S15_CouplingAndSolver` | β_c = 1000 for scale, is it OK, Newton–Raphson animated | §6.3, Algorithm 1 | 99 |
| 16 | `S16_BetaDataset` | Table 6.1, 180 runs, why ε_q,ref drops out (board), trends, physical reading | Table 6.1, Figs 6.7–6.10 | 99–101 |
| 17 | `S17_BetaFormulas` | Eqs 6.13–6.14, Tables 6.2–6.3, worked β_v = 0.411, all-factors table, κ blow-up | Eqs 6.13–6.14, Tables 6.2–6.3 | 100–102 |
| 18 | `S18_Validation` | Fig. 6.11, H-coupling weakest, 5 h vs 2 s bar to scale, 99.99 % | §6.3.5, Fig. 6.11 | 102 |
| 19 | `S19_Discussion` | scaled soil curves, Bransby / Zhang & Andersen / Eq. 6.13, lab carry-over | §6.4, §6.4.1 | 102 |
| 20 | `S20_Limitations` | uniaxial, monotonic (unloading animated), no ULS, what's next | §6.4.2 | 103 |
| 21 | `S21_Summary` | fourteen-point summary, four of the guide's check questions, recap | summary | 103–104 |

Files: `ch06_common.py` (soil laws, invariants, Tables 6.2–6.3 and β, the springs, our mini oxCaisson-NLE,
drawings), `ch06_a.py` (scenes 0–5), `ch06_b.py` (6–10), `ch06_c.py` (11–15), `ch06_d.py` (16–21). The playing order
is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch06 --quality high --out videos_out --jobs 4 --name PartI_Ch06_Nonlinear_soil_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch06/ch06_c.py S13_ScalingFactors`.

## What `ch06_common.py` computes

- Soil laws: `deg(x, kappa)` is Eq. 6.2/6.8 with x = strain/reference strain; `tangent_ratio`, `log_slope`.
- Invariants: `deviator`, `von_mises`, `eps_q`, `eps_q_triaxial`, `eps_q_simple_shear`, `rotate_strain`.
- Bransby: `bransby_q` (Eq. 6.3), `py_from_lab` (Eq. 6.5).
- Scaling factors: `TABLE_62`, `TABLE_63` (the thesis's constants), `beta1` (Eq. 6.13), `beta2` (Eq. 6.14),
  `beta(mode, where, nu, kappa, L/D)`, `BETA_C = 1000`, `half_stiffness_disp`. Every β in guide p. 101's table is
  reproduced.
- Springs: `eps_eq` (Definition 6.2), `chi_ratio` (Eq. 6.9), `kv_skirt_LE` (Eq. 6.11).

## Our mini oxCaisson-NLE (for illustration)

The thesis does not print its oxCaisson-NLE code, so `nle_vertical`, `nle_torsion`, `nle_lateral` and `nle_rotation`
build a small version from the thesis's formulas: the Chapter 3 uniform-soil springs (`ch03_common`), each softened
with Eq. 6.10 and its own β, on a rigid caisson with D = 1 and G₀ = 1. In rotation each skirt slice softens with its
own sideways movement zθ (numerical integral). The coupling springs use β_c = 1000; for rotation, θ is used as their
displacement measure, which is our choice (the guide does not say). As the displacement goes to zero, the model
returns exactly the Chapter 3 global stiffnesses. Its curves are sketches of what thesis Figs 6.2–6.6 show, labelled
"our calculation" on screen and in the notes; they are not thesis data.

To change the case, edit `NU, X, EREF, KAP` at the top of `ch06_c.py` and `ch06_d.py`; every number on screen is
recomputed when the scene is rendered.
