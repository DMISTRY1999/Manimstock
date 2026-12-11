# Part I, Chapter 5: Flexible caisson skirts (Suryasentana 2018)

17 scenes, university-lecture style (objectives, definitions, board derivations, worked examples, checks, recaps),
narrated in Voice B. Source: guide pages 87–90 (guide text lines 4827–4993), thesis Sections 5.1–5.4, Eq. 5.1,
Tables 5.1–5.2, Fig. 5.1. Lecture notes: [`notes/PartI_Ch05.md`](../../notes/PartI_Ch05.md).

| # | Scene | What it covers | Thesis items | Guide pages |
|---|---|---|---|---|
| 0 | `S00_Intro` | hook (does a bending skirt break the springs?), answer up front, definition, objectives, plan | §5.1 | 87 |
| 1 | `S01_ThinSkirt` | the 30 mm skirt to scale, thin-ring A and I, EA ≈ 151 GN, EI ≈ 1206 GN m² | §5.2 | 89 |
| 2 | `S02_RigidVsFlexible` | earlier studies, Doherty et al. 2005, between footing and rigid caisson, 29 % | §5.1 | 87–88 |
| 3 | `S03_BeamOnSprings` | background: Winkler beam, λ, axial bar μ, λL ≈ 0.58 and μL ≈ 0.19, caution | background | — |
| 4 | `S04_RelativeStiffness` | J, why only E·d matters (πJ/2, πJ/16, πJ/16(1+ν)), stiffer soil ⇒ smaller J | Eq. 5.1 | 88 |
| 5 | `S05_Eq51` | Eq 5.1, limits, halfway at J_m, weighted-average reading, p animated, J > 1000 rule | Eq. 5.1 | 88 |
| 6 | `S06_WorkedJ` | 420 and 1050, 42 and 105, J = 75, our % kept table, J = 336 check | Eq. 5.1 | 88–90 |
| 7 | `S07_PilesVirtualWork` | Dobry 1982, Karatzia & Mylonakis 2017, Rayleigh–Ritz toy model (10.1 / 8.9 / 8.2) | §5.1 | 88 |
| 8 | `S08_Hypothesis` | the hypothesis, frame elements, removing the rigid body constraint, no ovalisation | §5.2, Eqs 2.52–2.55 | 89 |
| 9 | `S09_FrameModel` | Eq 2.55 recap, static condensation, K_flex ≤ K_rigid, our mini-model, rigid vs flexible table | §2.6, §5.2 | 89 |
| 10 | `S10_CaseSetup` | D = 8 m, d/D = 0.00375, L/D, ν, α, J = 75, 32 cases, why so flexible | §5.2 | 89 |
| 11 | `S11_DeflectedShapes` | our pushed-mode profiles for L/D = 1 and 2, the sliding skirt animated | — (ours) | — |
| 12 | `S12_Table51` | Table 5.1, our comparison and losses, why K_V barely moves, Doherty's 29 % vs our 21 % | Table 5.1 | 89 |
| 13 | `S13_StiffnessVsJ` | our ratio vs log J curves for L/D = 1 and 2, the J > 1000 rule tested | — (ours) | 88 |
| 14 | `S14_AllProfiles` | Fig 5.1, Table 5.2, the K_C detective story, Fig 4.18e | Fig. 5.1, Table 5.2 | 89 |
| 15 | `S15_WhyItWorks` | §5.4, spring integrals, moving springs with same rigid stiffness, so what | §5.4 | 90 |
| 16 | `S16_Summary` | six-point summary, four check questions, what's next | summary | 90 |

Files: `ch05_common.py` (Eq. 5.1 and J, thin-ring properties, the mini-model, drawings), `ch05_a.py` (scenes 0–3),
`ch05_b.py` (4–7), `ch05_c.py` (8–11), `ch05_d.py` (12–16). The playing order is in `SCENES`.

Render the whole chapter (1080p, with narration) from the `offshore-foundation-theses` folder:

```
python tools/render_chapter.py part1/ch05 --quality high --out videos_out --jobs 4 --name PartI_Ch05_Flexible_skirts_1080p
```

Quick test of one scene without voice: `LECTURE_VOICE=none manim -ql part1/ch05/ch05_b.py S05_Eq51`.

## The mini-model (our own, for illustration)

The thesis does not print its flexible-caisson code, so `ch05_common.py` builds a small model to show what a flexible
skirt does. It is not oxCaisson-LE and its numbers are labelled "our calculation" on screen and in the notes.

- Skirt: `m` two-noded Timoshenko elements (default 40) with EA, G_s J_s and EI of a thin steel ring, written in
  units of G_R and D through J (`skirt_to_soil`), and a one-point shear term with κ = (1 + ν_s)/(2 + ν_s).
- Soil: the Chapter 3 skirt springs (`ch03_common.skirt_springs`), integrated over each element with two-point Gauss,
  and the base springs lumped at the tip. Uniform soil only; no soil plug.
- Lid: rigid. `global_stiffnesses(..., rigid=True)` applies the rigid body constraint (RᵀKR) and returns exactly the
  Chapter 3 formulas; `rigid=False` uses static condensation onto the lid.
- Check: L/D = 1, ν = 0.49, J = 75 gives K_V 6.29, K_H 6.50, K_M 5.29, K_Q 3.64, K_C −3.20, against the thesis's
  6.29, 6.45, 5.25, 3.63, −3.18 (Table 5.1), and does not change with m = 20, 40 or 80.
- `shift=f` moves a fraction f of the horizontal skirt spring to the base while keeping the rigid K_H, K_M and K_C
  unchanged (used in scene 15).

To change the caisson or the soil, edit the arguments of `global_stiffnesses`, `pushed` or `deflected` in the scenes;
every number on screen is computed from these functions when the scene is rendered.
