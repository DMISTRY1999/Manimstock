# Part I, Chapter 8: A recipe for convex failure envelopes (Suryasentana 2018)

22 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 118–142 (guide text lines 6272–7635), thesis Sections 8.1–8.8,
Definitions 8.1–8.7, Eqs 8.1–8.27, Tables 8.1–8.6, Figs 8.1–8.6. Lecture notes:
[`notes/PartI_Ch08.md`](../../notes/PartI_Ch08.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | where we are, the promise of the chapter, plan | chapter intro | 118 |
| 1 | `S01_Polynomials` | reading Eq. 8.1, monomials and degree, homogeneous polynomials, why polynomials | Eq. 8.1, Defs 8.1–8.2 | 118–119 |
| 2 | `S02_Ellipsoid` | the ellipsoid as a bounded 0-level set, why "bounded", a careful note | Def. 8.3 | 119 |
| 3 | `S03_ModelA` | two families of old formulas, Model A (the cigar), its radius and shape | Eq. 8.2 | 119–120 |
| 4 | `S04_ModelB` | Model B, β̄ = 3.116, peak at Ṽ = 0.464, numerical forms Eqs 8.4–8.5, squaring adds ghosts | Eqs 8.3–8.5 | 120–121 |
| 5 | `S05_HMBased` | scale-then-fit HM formulas, the guide's complex example, four complaints, five wishes | Eq. 8.6 | 121–122 |
| 6 | `S06_ConvexDefinition` | convex sets, Eq. 8.7 (chords above), Model A along the V axis (chord −0.1296 vs −0.2048) | Eq. 8.7 | 122–123 |
| 7 | `S07_FirstOrder` | tangents stay below, tangent lines under x² | Eq. 8.8 | 123 |
| 8 | `S08_Hessian` | the Hessian, two worked matrices, "globally convex" | Eq. 8.9 | 124–125 |
| 9 | `S09_WhyConvexity` | implicit integration, how CPPM uses convexity, yield surface vs yield function | §8.4 | 125 |
| 10 | `S10_ModelAHessian` | Eq. 8.10, eigenvalue −32(6Ṽ² − 6Ṽ + 1), roots 0.2113 / 0.7887, Eq. 8.5 is convex, proving is hard | Eq. 8.10, Fig. 8.1 | 125–127 |
| 11 | `S11_WellBehaved` | the definition, why each part is needed, Eq. 8.11 complex for M̃ < 0, blow-up at Ṽ = 1 | Eq. 8.11 | 127–128 |
| 12 | `S12_SumsOfSquares` | three wishes, Def. 8.4, ellipsoid Eq. 8.12 (Hessian 2A), degree table, Def. 8.5, Gram/Cholesky, (x − y)² + y², Motzkin | Eq. 8.12, Defs 8.4–8.5 | 128–129 |
| 13 | `S13_SOSConvex` | SOS-convexity, when it equals convexity, semidefinite programming, worked conversion 0 ≤ a ≤ 6 with level sets | §8.5 | 129–130 |
| 14 | `S14_Thermodynamics` | Defs 8.6–8.7, dissipation ≥ 0, plastic work Eq. 8.13, flow rule Eq. 8.14, Eqs 8.15–8.16, normalising derivation | Eqs 8.13–8.16 | 130–131 |
| 15 | `S15_ConvexIsConsistent` | proof via Eqs 8.17–8.18, the normal-angle animation, worked 4Ṽ², the notched envelope, watch-out | Eqs 8.17–8.18 | 132 |
| 16 | `S16_RecipeSteps` | the five steps, Eq. 8.19 and Fig. 8.2, affine invariance, rounding, Eq. 8.20, monomial counts, homogeneity trade-off, Steps 3–4 | Eqs 8.19–8.20, Fig. 8.2 | 132–134 |
| 17 | `S17_Step5` | Eqs 8.21–8.23, why it is convex, YALMIP → SeDuMi, worked fit a = 0.753, the binding a = 6 case | Eqs 8.21–8.23 | 134 |
| 18 | `S18_Example1` | Chapter 7 data, Eqs 8.24–8.25, reduced f₄, Tables 8.1 and 8.3, HM sections, H̄ = 0.959 / 0.881, diagonals, Euler check | Eqs 8.24–8.25, Tables 8.1–8.3, Figs 8.3–8.5 | 135–137 |
| 19 | `S19_Example2` | shifted centroid, Tables 8.4–8.6, mirror symmetry, VH section vs Model B, vertical tips, forced symmetry 0.838 / 0.737 vs 0.788 | Tables 8.4–8.6, Fig. 8.6 | 137–138 |
| 20 | `S20_Certificates` | higher degree isn't always better (with the circle correction), f_obj scaling 2.25×, Eqs 8.26–8.27 with checks, Hilbert | Eqs 8.26–8.27 | 138–140 |
| 21 | `S21_Summary` | five strengths, four limitations, the recipe in one picture, summary, guide questions 1, 5 and 7 | §8.8 | 140–142 |

Files: `ch08_common.py` (all numbers: Models A and B, Tables 8.1–8.6, f₄ / f₆ evaluation, sections, the
certificates of Eqs 8.26–8.27 and their checks, drawing helpers), `ch08_a.py` (scenes 0–5), `ch08_b.py` (6–11),
`ch08_c.py` (12–17), `ch08_d.py` (18–21). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch08 --quality high --out videos_out --jobs 4 --name PartI_Ch08_Convex_envelopes_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch08/ch08_d.py S19_Example2`.

## What `ch08_common.py` checks

Every value below was recomputed from the thesis tables and agrees with the guide:

- Model A: cigar radius 0.75 at Ṽ = 0.5 for M̃ = 0.45; Hessian eigenvalues −32(6Ṽ² − 6Ṽ + 1) and 16, roots 0.2113 and 0.7887.
- Model B: β̄ = 3.116, peak at Ṽ = 0.464, H̃ = 0.9958 at Ṽ = 0.5.
- Small examples: x² − 2xy + 2y² = (x − y)² + y²; x₁⁴ + a x₁²x₂² + x₂⁴ SOS-convex for 0 ≤ a ≤ 6; three-row fit a = 0.753, f_obj = 0.0495; a row at (0.55, 0.55) would need a = 8.93.
- Example 1: H̄ at V̄ = 0.5 is 0.959 (footing) and 0.881 (caisson); diagonal reaches 0.974 / 0.680 and 0.515 / 2.02.
- Example 2: at M̃ = 0, Model B 0.838 / 0.737 at Ṽ = 0.25 / 0.75; f₄ 0.788 and f₆ 0.809 at both.
- Eq. 8.27 expands to every coefficient of Table 8.4 (V̄⁴ 1.000, H̄²V̄² 3.48); Eq. 8.26 matches the true Hessian condition at random points to within the printed rounding.

Not reproduced: the SOS programs themselves (YALMIP with SeDuMi in MATLAB). The scenes use the thesis's fitted
coefficients and check them, rather than re-solving.
