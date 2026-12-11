# Part I, Chapter 2: The Winkler model behind oxCaisson (Suryasentana 2018)

21 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 25–49 (guide text lines 806–2432), thesis Sections 2.1–2.6, Eqs 2.1–2.55,
Figs 2.1–2.4, Algorithm 1. Lecture notes: [`notes/PartI_Ch02.md`](../../notes/PartI_Ch02.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | 3D caisson → 1D line of slices with springs; three-layer roadmap | Fig. 2.3 | 25 |
| 1 | `S01_WinklerHypothesis` | Def 2.1 (Winkler 1867), springs vs continuum, calibration, Def 2.2 (6DoF) | Defs 2.1–2.2 | 26 |
| 2 | `S02_AxesAndLoads` | RP, z down, right-hand rule, S and P, work conjugacy, units, z-down caution | Fig. 2.1 | 26–27 |
| 3 | `S03_SlicesAndReactions` | cross sections, soil reactions, s and p at RC, reversed sign convention | Defs 2.3–2.4, Fig. 2.2 | 27 |
| 4 | `S04_TractionsToReactions` | Eqs 2.1–2.2, cross-product derivation, plug treated with caisson, two worked examples | Eqs 2.1–2.2 | 28–29 |
| 5 | `S05_RigidKinematics` | s = J S, ω × d derivation, sign check, small angles, pivot example, flexible skirt | Eq. 2.3 | 29–30 |
| 6 | `S06_VirtualWorkPrimer` | principle of virtual work (toy bar), Eq 2.4 for a skirt point, Def 2.5, Eq 2.5 | Eqs 2.4–2.5, Def 2.5 | 30–31 |
| 7 | `S07_WorkOnSoil` | work on the soil along the skirt and at the base | Eqs 2.6–2.11 | 31–33 |
| 8 | `S08_Equilibrium` | Eq 2.12–2.13, transpose step, six rows, lever arms, 500 kN / 2400 kNm example | Eqs 2.12–2.13, Fig. 2.3 | 33–34 |
| 9 | `S09_GlobalStiffness` | Def 2.6 (tangent stiffness), Eq 2.14, Jᵀ k J, K_HH/K_HM/K_MM example, coupling | Def 2.6, Eq. 2.14 | 34–35 |
| 10 | `S10_ElasticModels` | oxCaisson-LE and -NLE, path independence, why plasticity is needed | §§2.4.1–2.4.2 | 35–36 |
| 11 | `S11_YieldSurface` | Def 2.7, circle in (hx, hy), f signs, Eq 2.15 | Def 2.7, Eq. 2.15 | 36 |
| 12 | `S12_FlowAndConsistency` | elastic/plastic split, flow rule, Kuhn–Tucker, consistency | Eqs 2.16–2.19 | 37 |
| 13 | `S13_ElastoPlasticStiffness` | δλ, k_ep, rank-one checks, 45° example, associated flow, LEPP | Eqs 2.20–2.27, §2.5.2 | 37–39 |
| 14 | `S14_WeakForm` | why FE, weak form, four deformation modes, Timoshenko terms, section properties, shear ≈ 1.7 × bending | Eqs 2.28–2.33 | 39–41 |
| 15 | `S15_Discretisation` | mesh (Fig 2.4), 126 unknowns, shape functions, isoparametric mapping, gradients | Eqs 2.34–2.39, Fig. 2.4 | 41–42 |
| 16 | `S16_ElementStiffness` | Eq 2.40 blocks, bar-stiffness check, Eqs 2.41–2.43, Gauss points, shear locking | Eqs 2.40–2.43 | 42–44 |
| 17 | `S17_AssemblyAndNewton` | assembly operator, F_ext at RP, linearisation, Algorithm 1, Newton example (4 vs 12 solves) | Eqs 2.44–2.51, Alg. 1 | 44–46 |
| 18 | `S18_ReturnMapping` | reaction updates, CPPM, radial return (90, 90) → (70.7, 70.7), convexity, consistent tangent, displacement BCs | §2.6 | 46 |
| 19 | `S19_RigidInFE` | R_sys, condensation to 6 × 6, proof that it reproduces Eq 2.14 | Eqs 2.52–2.55 | 47 |
| 20 | `S20_Summary` | 14-point summary and the 8 check questions | — | 48–49 |

Files: `ch02_common.py` (shared drawings: caisson in oblique view, axes triad with z down, slice stack of
thesis Fig. 2.3, matrix helper), `ch02_a.py` (scenes 0–5), `ch02_b.py` (6–10), `ch02_c.py` (11–14),
`ch02_d.py` (15–20). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch02 --quality high --out videos_out --jobs 4 --name PartI_Ch02_Winkler_model_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch02/ch02_a.py S04_TractionsToReactions`.
Every numerical example in the scenes is from the guide (marked "illustration") and was re-checked by hand;
the Newton–Raphson residuals (50, 10.7, 0.88, 0.0076, 1e-6) were re-computed in Python.
