# Part I, Chapter 9: Clay, yield surfaces and oxCaisson-LEPP (Suryasentana 2018)

29 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 143–179 (guide text lines 7636–9958), thesis Sections 9.1–9.3,
Definitions 9.1–9.5, Theorem 9.6, Eqs 9.1–9.30, Tables 9.1–9.5, Figs 9.1–9.25, Appendix A.3–A.4. Lecture notes:
[`notes/PartI_Ch09.md`](../../notes/PartI_Ch09.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | where we are, the two halves of the chapter (footing, then caisson springs), plan | chapter intro | 143 |
| 1 | `S01_TrescaVonMises` | undrained clay as Tresca or von Mises soil, matching in pure shear, why von Mises is never stronger | §9.1 | 143–144 |
| 2 | `S02_TaiebatCarter` | Eq. 9.1 and where it is undefined | Eq. 9.1 | 144–145 |
| 3 | `S03_Vulpe` | Eq. 9.2, the quadrant problem | Eq. 9.2 | 146 |
| 4 | `S04_Martin` | Eq. 9.3 (Model B in 6DoF), no capacity at V = 0 | Eq. 9.3 | 146–147 |
| 5 | `S05_Shen` | Eq. 9.4, singular at Ṽ = 1, ignores the HM direction; what was missing | Eq. 9.4 | 147–148 |
| 6 | `S06_FootingFE` | the 3DFE footing model: von Mises, ν = 0.49, E = 1000√3 sᵤ, C3D8H, tied contact | §9.1.2 | 148–149 |
| 7 | `S07_SwipeProgram` | 16-swipe sequential swipe tests, Definition 9.1 | Def. 9.1 | 148 |
| 8 | `S08_AlphaHM` | the direction angle α_HM′ and why H against M′ | Def. 9.2, Fig. 9.2 | 148–149 |
| 9 | `S09_Table91` | validation: V₀ 5.63, Q₀ 0.344, H₀ 1.04, M₀ 0.73 against exact solutions | Table 9.1, App. A.3 | 149–150 |
| 10 | `S10_FootingTrends` | how the footing envelopes change with V, α and Q | Figs 9.4–9.7 | 150–151 |
| 11 | `S11_Eq95` | the degree-4 SOS-convex envelope f₄ | Eq. 9.5, Table 9.2 | 151–153 |
| 12 | `S12_Eq96` | the degree-6 envelope f₆, f_obj 114.46 vs 86.26 | Eq. 9.6, Table 9.2 | 153–154 |
| 13 | `S13_Components` | rewriting in x–y components: H̃ᵧM̃ₓ − H̃ₓM̃ᵧ | Eqs 9.7–9.13 | 154–157 |
| 14 | `S14_FootingLEPP` | f₄ as the L/D = 0 base spring: 440× faster, Sz/D 0.0108 vs 0.00635; verdict on old formulas | Figs 9.8–9.10 | 157–158 |
| 15 | `S15_SkirtedFormulas1` | moving a moment's reference point; Eqs 9.14–9.16; ellipse or hyperbola | Eqs 9.14–9.16 | 158–160 |
| 16 | `S16_SkirtedFormulas2` | Eqs 9.17–9.18 and the two gaps | Eqs 9.17–9.18 | 160–161 |
| 17 | `S17_CaissonFE` | the caisson 3DFE study, Table 9.3 | Table 9.3, Fig. 9.11, App. A.4 | 161–162 |
| 18 | `S18_SpringDefs` | spring reactions, Definitions 9.3–9.5, why h₀, m₀ come from the hm surfaces, Fig. 9.12 trends | Defs 9.3–9.5, Fig. 9.12 | 162–163 |
| 19 | `S19_SpringCapacities` | Eqs 9.19–9.26, the saturating form, limits, N_c ≈ 9 and other checks, springs add up to V₀ and Q₀ | Eqs 9.19–9.26 | 163–165 |
| 20 | `S20_AssociatedFlow` | associated flow at the spring level, the evidence, why it is inherited | Figs 9.13–9.14 | 165 |
| 21 | `S21_SpringTrends` | embedment, V, direction and torque; base mobilised first (85 % → 20–40 % skirt) | Figs 9.15–9.23 | 165–166 |
| 22 | `S22_Eq927` | one formula for every spring, Tables 9.4–9.5, reading the coefficients | Eq. 9.27, Tables 9.4–9.5 | 166–167 |
| 23 | `S23_Blend` | Eqs 9.28–9.29, the weights, averaged coefficients, diagonal reaches, why the base switches at once | Eqs 9.28–9.29 | 167–170 |
| 24 | `S24_Theorem96` | Theorem 9.6 and its proof, Euler's theorem, thesis slips | Theorem 9.6 | 170–171 |
| 25 | `S25_Eq930` | the x–y component form, rotation invariance, worked example f = −0.934, λ = 1.97, gradient | Eq. 9.30 | 171–173 |
| 26 | `S26_LEPPRecipe` | the four ingredients, elasto-plastic integration, example caisson (V₀ ≈ 23,936 kN) | §9.2.5 | 173–174 |
| 27 | `S27_CaissonCheck` | 8-swipe check, settlement, load share inside the springs, statics of H and M, speed, comparisons, limits | Figs 9.24–9.25 | 174–177 |
| 28 | `S28_Summary` | the chapter in fifteen points, guide question 3 | §9.3 | 177–178 |

Files: `ch09_common.py` (all numbers: the published formulas, f₄ / f₆, Tables 9.1–9.5, spring capacities, Eq. 9.27 /
9.30, the blends, the worked examples and the checks, drawing helpers), `ch09_a.py` (scenes 0–5), `ch09_b.py` (6–10),
`ch09_c.py` (11–14), `ch09_d.py` (15–17), `ch09_e.py` (18–21), `ch09_f.py` (22–28). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch09 --quality high --out videos_out --jobs 4 --name PartI_Ch09_Clay_yield_surfaces_1080p
```

Add `--resume` to keep scenes that already rendered. Quick test of one scene without voice:
`LECTURE_VOICE=none manim -ql part1/ch09/ch09_f.py S25_Eq930`.

## What `ch09_common.py` checks

Every value below was recomputed from the thesis's tables and formulas and agrees with the guide:

- Spring capacities at L/D = 0, 0.25, 0.5, 1, 2 (Eqs 9.19–9.26); limits 9.43, 2.84, 0.166, 1.41.
- Springs add up: v₀ᵇ + 4L/D = 10.16 and 13.00 against 3DFE 10.09 and 13.12; Q₀ = 2L/D + 1/3.
- Blended skirt coefficients at L/D = 0.5 and 1 (Eq. 9.28); diagonal reaches 1.094 / 0.641 (blend) against
  1.118 / 0.665 (Set 2).
- Eq. 9.30 worked example: pure terms 0.0723, interactions −0.0063, p = 0.0660, f = −0.934, λ = 1.97; unchanged
  after turning both vectors 37°; gradient (0.342, 0.162, 0.078, 0.126, 0.248, 0.053); r̃·∇f = 0.264 = 4p.
- Example caisson D = 10 m, L = 5 m, sᵤ = 30 kPa: v₀ skirt 942 kN/m, v₀ base 19,224 kN, V₀ ≈ 23,936 kN.
- Load share in the swipe: 0.31 × 8.16 + 0.01 × 2.0 = 2.55 against applied 2.52.

Not reproduced: the finite element runs, the SOS fits and oxCaisson-LEPP itself. The scenes use the thesis's numbers and
check them, rather than re-running.
