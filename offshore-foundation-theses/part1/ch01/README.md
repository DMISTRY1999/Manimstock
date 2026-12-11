# Part I, Chapter 1: The big picture (Suryasentana 2018)

About 91 minutes with captions only (longer with the spoken narration), 18 scenes. Source: guide lines 254-805 (thesis Chapter 1).

| # | Scene | What it covers |
|---|---|---|
| 0 | `S00_Intro` | how the lecture works, the thesis in one picture, the oxCaisson family and FLS/SLS/ULS, reading map |
| 1 | `S01_OffshoreWind` | onshore vs offshore, P = ½ρAv³Cp and why v³ matters, bigger rotors, cost fall to £97/MWh, thrust and M ∝ D³ |
| 2 | `S02_Foundations` | monopiles, jackets on caissons (Borkum Riffgrund 1), push-pull ΔV ≈ M/s, 6DoF loads |
| 3 | `S03_Caisson` | caisson anatomy, 4-step installation, why suction pushes down, lid force (5030 kN worked example), suction limits, seepage in sand, removal |
| 4 | `S04_EffectiveStress` | Terzaghi σ' = σ − u, σ'v with upward flow (γ' − iγw)z, seepage force, critical gradient, piping |
| 5 | `S05_WhyCaissons` | the thesis's four reasons; weather windows |
| 6 | `S06_TheProblem` | fast vs accurate, candidate space, shortlisting, lost opportunity cost (Fig 1.4 idea), 100 000-analysis example, what "accuracy" means |
| 7 | `S07_OxCaisson` | oxCaisson as a surrogate of 3DFE, ground conditions, 6DoF notation [Hx, Hy, V, Mx, My, Q], speed-ups (36 h vs <1 s, 1.7 h vs 14 s ≈ 440×) |
| 8 | `S08_LimitStates` | Definition 1.1, limit-state table, Fig 1.5, natural frequency and 1P/3P, Miner's rule, SLS tilt, ULS envelopes |
| 9 | `S09_Hyperbola` | hyperbolic F–u law, secant K(1−f) and tangent K(1−f)² derived, the 81× displacement, limit analysis bound theorems |
| 10 | `S10_ContinuumPrimer` | stress, strain, Hooke, G = E/2(1+ν), undrained ν = 0.5, LE / NLE / LEPP, unloading, G/G0 curve, von Mises with σy = √3 su |
| 11 | `S11_MacroElement` | force resultant model, yield surface / flow rule / hardening in load space, strengths, overfitting (Doherty et al. 2005) |
| 12 | `S12_Winkler` | Winkler hypothesis, p-y and t-z, springs vs jelly, beam on elastic foundation, strengths, four-spring model and PISA, the gap |
| 13 | `S13_FiniteElements` | 3DFE uses and drawbacks; FE primer: mesh, bar element, assembly K u = F, size, Newton–Raphson; comparison table |
| 14 | `S14_Family` | the five hierarchical steps, Table 1.1 and why it looks that way |
| 15 | `S15_Limitations` | wished in place, rigid lid, monotonic loading, cyclic ratcheting, clay only |
| 16 | `S16_OutlineNotation` | Section 1.4 outline, Abaqus v6.13, notation, work conjugacy (2 kJ example) |
| 17 | `S17_Summary` | the 13-point summary and the 7 check-your-understanding questions |

Render the whole chapter (4K, with narration) with `python tools/render_chapter.py part1/ch01 --quality 4k --out videos`
from the `offshore-foundation-theses` folder; the playing order is in `SCENES`. The full narration is in `narration.md` (written by the render tool).
