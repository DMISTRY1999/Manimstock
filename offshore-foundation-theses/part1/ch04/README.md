# Part I, Chapter 4: Soil whose stiffness changes with depth (Suryasentana 2018)

22 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 66–86 (guide text lines 3514–4826), thesis Sections 4.1–4.2, Eqs 4.1–4.43,
Definitions 4.1–4.2, Propositions 1a, 1b, 2a, 2b, Tables 4.1–4.5, Figs 4.1–4.19. Lecture notes:
[`notes/PartI_Ch04.md`](../../notes/PartI_Ch04.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | hook (two methods 41% apart), where we are, plan, five big ideas | — | 66 |
| 1 | `S01_WhyDepth` | Def 4.1, Eq 4.1, why pressed grains are stiffer, p′ ∝ z ⇒ G ∝ z^m, the 2 m → 8 m example | Def. 4.1, Eq. 4.1 | 67 |
| 2 | `S02_SurfaceFooting` | surface footing as L/D = 0, Eq 4.2, half-space, K_V ∝ D, 1/(1 − ν), 400 MN/m example, smooth vs rough | Eq. 4.2 | 67–68 |
| 3 | `S03_MaynePoulos` | Eq 4.3, derivation (App. A.1), uniform-soil and surface checks, the weight plotted, 1/G | Eq. 4.3, App. A.1 | 68–69 |
| 4 | `S04_Gao` | Eq 4.4, ends of I₀, 0.48/0.68/0.83, harmonic vs arithmetic, 18.1 vs 25.5 MPa (41%) | Eq. 4.4 | 69–70 |
| 5 | `S05_WorkEquivalence` | H₁ and H₂, Def 4.2, Clapeyron drawn, one G_eq per spring | Def. 4.2 | 70–71 |
| 6 | `S06_StrainEnergy` | Eqs 4.5–4.8, Hooke's law check, G out of each plane, meaning of u_σ | Eqs 4.5–4.8 | 71 |
| 7 | `S07_StressBased` | Eqs 4.9–4.14, Props 1a and 1b, harmonic mean, springs in series, 16 vs 25 MPa, AM–HM | Eqs 4.9–4.14 | 72–73 |
| 8 | `S08_MayneAsStress` | Eq 4.15, w_mayne adds up to 1, stress invariance is stronger than Prop 1a | Eq. 4.15 | 73 |
| 9 | `S09_StrainBased` | Eqs 4.16–4.26, Props 2a and 2b, springs in parallel, dz̃ correction, energy theorems | Eqs 4.16–4.26 | 73–75 |
| 10 | `S10_3DFESetup` | Eq 4.27 profiles, model and UMAT, Table 4.1, why Doherty gives 0 at α = 1 | Eq. 4.27, Table 4.1, Figs 4.1–4.2 | 75–76 |
| 11 | `S11_Booker` | Eq 4.28, K_V/G_R D = π, 3DFE 6% vs Doherty 18%, Gibson soil | Eq. 4.28 | 77 |
| 12 | `S12_TestingPropositions` | Fig 4.3 verdict, our trend table, Eqs 4.29–4.32, k² scaling, correction | Fig. 4.3, Eqs 4.29–4.32 | 77–78 |
| 13 | `S13_WhatEnergiesShow` | Figs 4.4–4.5 (30×), published weights, equilibrium argument, conclusion | Figs 4.4–4.5, §4.1.5 | 78 |
| 14 | `S14_CaissonsLiterature` | related pile work, Poulos (1979), the gaps, the naive assumption, caisson 3DFE | §4.2, Fig. 4.6 | 79 |
| 15 | `S15_NaiveAssumption` | k/G_z test, two-thirds error in k_v^skirt, naive predictions, torsion vs vertical | Figs 4.7–4.8 | 79–80 |
| 16 | `S16_BaseVsSkirt` | untie tests, base series / skirt parallel, why, Poulos's 5D | Figs 4.9–4.16 | 80 |
| 17 | `S17_ModulusWeighting` | Eqs 4.33–4.36, Weibull and uniform weights, κ, λ, b | Eqs 4.33–4.36 | 80–81 |
| 18 | `S18_Calibration` | Eq 4.37 (f cancels), Eqs 4.38–4.39, Table 4.2, λ example, Eqs 4.40–4.41, Table 4.3 | Eqs 4.37–4.41, Tables 4.2–4.3 | 81–83 |
| 19 | `S19_NonHomogeneityFactor` | Eqs 4.42–4.43, η = 2.33 example, G_eq^base ≈ 3.57 G_R, Fig 4.17, the recipe | Eqs 4.42–4.43, Fig. 4.17 | 83–84 |
| 20 | `S20_Validation` | Fig 4.18, Table 4.4 layers, Table 4.5 RMSPE bars, transferability | Tables 4.4–4.5, Figs 4.18–4.19 | 84–85 |
| 21 | `S21_Summary` | ten-point summary, five check questions, recap | summary | 85–86 |

Files: `ch04_common.py` (every formula a scene quotes a number from, coded once: the Boussinesq centreline stresses
and Mayne & Poulos weight, Gao's I₀, the profile of Eq. 4.27, the Weibull and uniform weights with Tables 4.2–4.3,
`G_mayne`, `G_gao`, `G_base_eq`, `G_skirt_eq`, `eta_skirt`; drawings: soil column, layer stack, springs in series
and in parallel, weight axes), `ch04_a.py` (scenes 0–4), `ch04_b.py` (5–9), `ch04_c.py` (10–13), `ch04_d.py`
(14–17), `ch04_e.py` (18–21). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch04 --quality high --out videos_out --jobs 4 --name PartI_Ch04_NonHomogeneous_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch04/ch04_b.py S07_StressBased`.

Numbers: the guide's worked examples were re-computed with `ch04_common.py` (I₀ = 0.48/0.68/0.83, G_mayne = 18.1 and
G_gao = 25.5 MPa, λ_v = 1.21, λ_q = 0.145, b_v = 2.33, η = 2.33, G_eq^base = 3.57 G_R). The guide prints
"27.3 × 0.25" in the λ example; it means 27.3 × 0.2⁵ (≈ 0.009), and its total of 1.21 is right. The Mayne & Poulos and
Gao trend table in scene 12 and the plots of Figs 4.4–4.5 in scene 13 are our own illustrations of the trends that
the thesis reports, not thesis data; they are labelled so on screen.
