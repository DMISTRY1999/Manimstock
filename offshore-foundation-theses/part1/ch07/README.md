# Part I, Chapter 7: Finding failure envelopes numerically (Suryasentana 2018)

18 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 105–117 (guide text lines 5719–6271), thesis Sections 7.1–7.6, Definitions
7.1–7.4, Eq. 7.1, Tables 7.1–7.2, Figs 7.1–7.12. Lecture notes: [`notes/PartI_Ch07.md`](../../notes/PartI_Ch07.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | hook (edge of a cliff in the dark), road map Ch 3–9, the four procedures, the winner up front, plan | chapter intro | 105 |
| 1 | `S01_LevelSets` | f: ℝⁿ → ℝ, Definitions 7.1–7.2 on the board, landscape and flood picture, the three regions | Defs 7.1–7.2 | 106 |
| 2 | `S02_Envelope` | Definition 7.3, hypersurfaces, hardening vs perfectly plastic (animated), Definition 7.4, normalising | Defs 7.3–7.4 | 106–107 |
| 3 | `S03_WhyCompare` | bearing capacity formulas, Roscoe & Schofield, the gap, the study, undrained / von Mises / Tresca | §7.1 | 107 |
| 4 | `S04_FEAvsFELA` | loads and displacements (Fig. 7.1), the two families, FEA history vs FELA bracket | §7.3, Fig. 7.1 | 107–108 |
| 5 | `S05_DisplacementProbe` | recipe, a probe on our toy, elastic start (board), rigid-disc 0.68 → 3.7 → 75°, normality, corner fan | §7.3, Fig. 7.2 | 108–109 |
| 6 | `S06_LoadProbe` | straight paths, why FEA can't converge beyond capacity, FELA LB/UB band | §7.3, Fig. 7.2 | 109 |
| 7 | `S07_SingleSwipe` | Tan (1990), two probes in a row, our toy's sag, the hardening argument, Bransby & Randolph | §7.3 | 109–110 |
| 8 | `S08_WhyDrift` | the two conflicting explanations, probes forget / swipes remember, nᵀK δS (board), convexity in our toy | §7.3 | 110 |
| 9 | `S09_SequentialSwipe` | loop / modified / sequential swipe, ψ, Eq. 7.1 (board), m = 8 table, 0.092D / 0.038D, m = 1, 2, 8, 16 on our toy | Eq. 7.1 | 110–111 |
| 10 | `S10_StripFooting` | Fig. 7.3 set-up, property values, Green (1954) and point A, Fig. 7.4 findings, cost 19/24/28 %, 2D limitation | Figs 7.3–7.4 | 111–112 |
| 11 | `S11_SetUp` | footing and caisson (L = D, t_s = 0.005D), soil, FEA models and the C3D8R naming slip, FELA meshes, bound theorems | §7.4, Figs 7.5–7.6 | 112–113 |
| 12 | `S12_LoadingPlan` | order of dimensions, symmetry, what each procedure does, the HM correction, 120 and 22, mixed control | §7.4, Fig. 7.7 | 113 |
| 13 | `S13_Uniaxial` | Table 7.1, FEA dots in FELA boxes, why H₀ = A sᵤ, Shield / Eason & Shield, bound gaps, skirt gain | Table 7.1 | 113–114 |
| 14 | `S14_Combined` | the three-quadrant puzzle (tilted envelope), Figs 7.8–7.10 sketched, markers and resolution, Figs 7.11–7.12 | Figs 7.7–7.12 | 114–115 |
| 15 | `S15_ComputingTime` | Table 7.2, bars to scale, 2.7× and 2.6×, why swipes are cheaper per point, FELA and single-swipe notes | Table 7.2 | 115 |
| 16 | `S16_Verdict` | accuracy / efficiency / resolution table, the winner, why not FELA | §7.6 | 115–116 |
| 17 | `S17_Summary` | ten-point summary, guide questions 1 and 2 plus two of our own, recap | summary | 116–117 |

Files: `ch07_common.py` (numbers, tables, Green's envelope, Eq. 7.1, the toy model, drawings), `ch07_a.py`
(scenes 0–4), `ch07_b.py` (5–8), `ch07_c.py` (9–12), `ch07_d.py` (13–17). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch07 --quality high --out videos_out --jobs 4 --name PartI_Ch07_Failure_envelopes_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch07/ch07_c.py S09_SequentialSwipe`.

## What `ch07_common.py` computes

- Definitions 7.1–7.2 example: `f_circle`.
- Elastic start of a probe: `disc_kV`, `disc_kH` (rigid disc, background) and `probe_start` → (0.68, 3.7, 75°).
- Eq. 7.1: `swipe_angles(m, psi_t)` (angles and tan values), `swipe_increment(i, m, length)`.
- Green (1954): `green_V(h)`, `green_curve()` in normalised loads, `POINT_A = (0.5, 1)`.
- Tables: `TABLE_71`, `TABLE_72`, and the numbers worked from them: `bound_gaps`, `fea_vs_fela`, `skirt_gain`,
  `probe_counts` → (120, 22), `HM_LEVELS`.

## The toy model (for illustration)

The thesis's FE models can't be run here, so `ToyFoundation` is a deliberately small stand-in that shows the
*behaviour* the chapter describes. It is five elastic, perfectly plastic elements working in parallel. Each has
the same normalised envelope, the parabola |H̃| = 4Ṽ(1 − Ṽ), scaled by its share of the capacity (0.10 … 0.30,
adding to 1), and its own elastic stiffnesses, with V/H stiffness ratios spread over a factor of 100. Each element
returns to its envelope by the closest-point projection in the energy norm (associated flow). Because the elements
are in parallel, the total envelope is exactly the parabola, but the elements reach it at different times, as zones
of real soil do.

- `toy_probe(angle)`: a displacement probe from zero load.
- `toy_swipe(m)`: a vertical push to failure, then an m-step sequential swipe from Eq. 7.1 (m = 1 is the single swipe).
- `gap(P)`, `max_gap(m)`: how far below the envelope a swipe sags. With the defaults: m = 1 → 0.12, m = 2 → 0.06,
  m = 8 → 0.016, m = 16 → 0.004.

Pushes use geometrically growing sub-steps, because the load changes fastest just after the direction changes; with
equal sub-steps the first swipe states are skipped and the sag looks smaller than it is. Everything drawn from the toy
is labelled "illustration" on screen and "Our calculation" in the notes. Change `ToyFoundation(spread=...)` to see the
sag change: spread = 30 gives a single-swipe sag of about 0.15, and spread = 1 about 0.05 (the elements then share
one V/H stiffness ratio but still differ in stiffness per unit capacity, so they still yield at different times).
