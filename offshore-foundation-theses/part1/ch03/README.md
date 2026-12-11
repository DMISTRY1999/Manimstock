# Part I, Chapter 3: Linear elastic soil, oxCaisson-LE (Suryasentana 2018)

19 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 50–65 (guide text lines 2433–3513), thesis Sections 3.1–3.4, Eqs 3.1–3.30,
Definitions 3.1–3.2, Tables 3.1–3.5, Figs 3.1–3.12. Lecture notes: [`notes/PartI_Ch03.md`](../../notes/PartI_Ch03.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | hook, roadmap of the chapter, why start with linear elastic soil | — | 50 |
| 1 | `S01_StiffnessMatrix` | Def 3.1 and units, the 6×6 matrix, row by row, zeros, signs, why K_C is negative | Def. 3.1, Eq. 3.1 | 50–52 |
| 2 | `S02_CouplingExample` | H_x = 1000 kN example: S_x = 2.93 mm, Θ_y = −2.23e−4, +36%, tip 1.81 mm | Eq. 3.1, Table 3.2 | 52 |
| 3 | `S03_LocalSprings` | local matrices, what each spring measures, why local coupling exists | Eqs 3.2–3.3 | 52–53 |
| 4 | `S04_SumUp` | JᵀkJ entries, Eqs 3.4–3.9, k_ch + k_cm sum, L³ and the ×8 check | Eqs 3.4–3.9 | 53–54 |
| 5 | `S05_WhyNewModel` | earlier models, three limitations, non-uniqueness of back-calculation, the method | — | 54–55 |
| 6 | `S06_3DFEModel` | geometry, mesh, soil, elements, boundaries, why these choices, four modes | §3.2, Table 3.1, Fig. 3.1 | 55–56 |
| 7 | `S07_Validation` | Table 3.2 against Doherty et al. (2005), deviations, the 1.55% note, K_Q and K_V patterns | Table 3.2 | 56 |
| 8 | `S08_ExtractingReactions` | rings and plug, tractions, Eq 3.10, rotation-mode example, J⁻¹ = J with z → −z | Eq. 3.10, Fig. 3.2 | 56–57 |
| 9 | `S09_WhatResultsShow` | thickness, local coupling, idealisation, trends, the linear k_ch example (+0.90 vs −0.20) | §3.3, Figs 3.3–3.7 | 57–58 |
| 10 | `S10_FunctionApprox` | Def 3.2, overfitting, Eq 3.11, its shape, the half-way point 1/c | Def. 3.2, Eq. 3.11 | 58 |
| 11 | `S11_SkirtFits` | least squares, Eqs 3.12–3.17, k_v worked example, plots of the skirt springs | Eqs 3.12–3.17 | 59 |
| 12 | `S12_BaseFits` | ĥ₂ and ĥ₃, Table 3.3, the L'Hôpital check, Eqs 3.20–3.25 | Eqs 3.18–3.25, Table 3.3 | 59–60 |
| 13 | `S13_ByHand` | K_V 3.95 vs 3.94, K_H 4.58 vs 4.66, skirt shares, all six by hand | Eqs 3.4–3.9 | 60 |
| 14 | `S14_Accuracy` | PD, Avg. diff and RMSPE, Table 3.4, why K_M is low, the caution | Table 3.4, Fig. 3.8 | 61 |
| 15 | `S15_Symmetry` | energy ⇒ symmetry, the closed loop, the fix (Eqs 3.26–3.29), −3.74% check | Eqs 3.26–3.29, Fig. 3.9 | 61–62 |
| 16 | `S16_Comparison` | Table 3.5, Gerolymos & Gazetas K_M, p-y curves, Kraft et al. (1981), figure note | Table 3.5, Figs 3.10–3.11 | 63 |
| 17 | `S17_BackCalculation` | Novak et al. (1978), the "trench effect", Eq 3.30, determinant L², the lesson | Eq. 3.30, Figs 3.11–3.12 | 63–64 |
| 18 | `S18_Summary` | strengths and limits, ten-point summary, check questions, recap | §3.4.2 | 64–65 |

Files: `ch03_common.py` (the fitted formulas of Eqs 3.11–3.25 and Table 3.3 coded once as `h1`, `h2`, `h3`,
`skirt_springs`, `base_springs`, `global_stiffness`; drawings: seabed, ring stack, spring column, plot axes),
`ch03_a.py` (scenes 0–4), `ch03_b.py` (5–9), `ch03_c.py` (10–14), `ch03_d.py` (15–18). The playing order is in
`SCENES`. To change a formula constant, edit `ch03_common.py`; every scene that quotes a number recomputes it.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch03 --quality high --out videos_out --jobs 4 --name PartI_Ch03_oxCaisson_LE_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch03/ch03_b.py S08_ExtractingReactions`.
Every "worked here" number was taken from the guide and re-computed in Python with `ch03_common.py`; numbers marked
"our calc." (the full by-hand table in scene 13, the K_C average in scene 15) are not printed in the thesis.
