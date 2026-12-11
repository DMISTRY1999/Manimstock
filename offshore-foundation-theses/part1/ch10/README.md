# Part I, Chapter 10: Case study, sizing a caisson by optimisation (Suryasentana 2018)

23 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 180–186 (guide text lines 9959–10239), thesis Sections 10.1–10.4,
Eqs 10.1–10.3, Table 10.1, Figs 10.1–10.8. Lecture notes: [`notes/PartI_Ch10.md`](../../notes/PartI_Ch10.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | the tools used, the headline results, objectives, plan | chapter intro | 180 |
| 1 | `S01_DesignLoop` | SLS and ULS only (FLS left out); the manual guess–check loop; why it is an optimisation | §10.1 | 180–181 |
| 2 | `S02_OptPrimer` | background: objective, constraints, feasible region, tangency, active and slack, KKT | background | 181 |
| 3 | `S03_SpeedMatters` | one analysis per trial; oxCaisson vs 3DFE times; Doherty & Lehane (2017); CPT background | §10.1 | 181 |
| 4 | `S04_Unknowns` | decision variables D and L/D; why installability matters for caissons | §10.1 | 181 |
| 5 | `S05_Loads` | London Array loads, ULS = 1.35 × SLS, M/H ≈ 41 m, the load ray | Table 10.1 | 181 |
| 6 | `S06_Soil` | why Cowden clay (PISA) instead of sand; rough G₀ and sᵤ profiles | Fig. 10.1 | 181 |
| 7 | `S07_Degradation` | Eq. 6.8 fit: ε_ref = 0.00031, κ = 0.77; G/G₀ = 0.5 at 0.031 %, 0.29 at 0.1 % | Fig. 10.2 | 182 |
| 8 | `S08_Eq101` | deriving the steel volume from a ring and a disc | Eq. 10.1 | 182 |
| 9 | `S09_VolumeInsight` | cubic in D, linear in L/D; volume contours; lid share 56 % and 77 %; checks 18.5, 71.4, 94.9 m³ | Eq. 10.1 | 182 |
| 10 | `S10_SLS` | θ_M ≤ 0.5° (DNV 2013), why NLE is used for rotation | §10.3 | 182–183 |
| 11 | `S11_DistanceToFailure` | d_ULS = \|OX\|/\|OA\|, d = 1/λ\*, scale independence, local quadratic fit | Fig. 10.3 | 183 |
| 12 | `S12_Eq102` | the design problem | Eq. 10.2 | 183 |
| 13 | `S13_Eq103` | fmincon's standard form, the mapping, bounds and start; the bound L/D = 2 | Eq. 10.3 | 183–184 |
| 14 | `S14_HowSolversWork` | background: gradient-based iterations, grid vs gradient cost, local minima | background | 183 |
| 15 | `S15_Graphical` | 42-design grid, timings, Figs 10.4–10.6 (drawn from a made-up surface with the same trends) | Figs 10.4–10.6 | 184 |
| 16 | `S16_TopLeftCorner` | why the optimum is in the corner; active and slack constraints | — | 184 |
| 17 | `S17_Solver` | (12, 1) → (6.4, 2) in 11 trials, 13 min; demo SciPy run; 6.7 vs 6.4 m and 1.047³ | — | 184 |
| 18 | `S18_Check3DFE` | graphical vs solver; 3DFE check of the optimum; why the load quadrant matters | Fig. 10.7, §10.4 | 184–185 |
| 19 | `S19_Installability` | how suction installation works; the 350 kPa ceiling (water + atmosphere, cavitation) | §10.4 | 185 |
| 20 | `S20_RequiredSuction` | 962 kPa; the guide's rough check s ≈ 4 s̄ᵤ L/D − V/A; suction contours | Fig. 10.8a | 185 |
| 21 | `S21_Reoptimise` | 11.2 m, L/D = 0.74, 71.4 m³; active ULS and installability; limitations | Fig. 10.8b | 185 |
| 22 | `S22_Summary` | the chapter in seven points and the guide's four questions | — | 185–186 |

Files: `ch10_common.py` (Table 10.1, the Cowden inputs, Eq. 10.1, the reported results, the rough suction formula,
the made-up demonstration surface and SciPy run, drawing helpers), `ch10_a.py` (scenes 0–4), `ch10_b.py` (5–9),
`ch10_c.py` (10–14), `ch10_d.py` (15–18), `ch10_e.py` (19–22). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch10 --quality high --out videos_out --jobs 4 --name PartI_Ch10_Optimisation_case_study_1080p
```

Add `--resume` to keep scenes that already rendered. Quick test of one scene without voice:
`LECTURE_VOICE=none manim -ql part1/ch10/ch10_c.py S11_DistanceToFailure`.

## What is the thesis's and what is ours

- **From the thesis (via the guide):** Table 10.1, the Cowden fit (0.00031, 0.77), Eq. 10.1–10.3, the grid and
  timings, every optimum (6.7 / 21.2, 6.4 / 18.5, 11.2 / 0.74 / 71.4), d_ULS 0.9996, θ_M 0.22°, 962 and 349.9 kPa,
  the 3DFE check.
- **Worked in the guide:** the 1.35 ratio and 41 m lever arm, G/G₀ = 0.29, the ring-area derivation, the lid
  shares, 94.9 m³ at the start, 1.047³ ≈ 1.15, the 350 kPa breakdown, the rough suction formula and its numbers.
- **Ours (marked ILLUSTRATION on screen):** the drawn G₀ and sᵤ profiles (from the guide's rough readings), the
  d_ULS and θ_M contour maps (a smooth made-up surface `toy_dULS` fitted to pass through d = 10 at (6, 0) and d = 1
  at both reported optima, so it has the thesis's trends but not its data), the SciPy SLSQP demonstration run on
  that surface, the toy optimisation problem and the local-minimum curve. The thesis's real contours come from
  oxCaisson runs that this course does not repeat.

## Checks made in `ch10_common.py`

- `steel_volume(6.4, 2) = 18.49`, `(11.2, 0.74) = 71.42`, `(12, 1) = 94.87`, `(6.7, 2) = 21.21` m³.
- Lid share 0.557 at L/D = 2 and 0.772 at 0.74; `G_ratio(0.001) = 0.289`; ULS/SLS = 1.350; M/H = 41.09 and 41.06 m.
- Rough suction: 951 kPa at (6.4, 2) and 333 kPa at (11.2, 0.74) with our piecewise reading of Fig. 10.1
  (average sᵤ 130.6 and 122.7 kPa; the guide reads ≈ 128 and ≈ 121 and gets ≈ 930 and ≈ 330).
