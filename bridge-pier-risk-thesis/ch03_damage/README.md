# Chapter 3: Identification and quantification of structural damage

One narrated lecture covering every section, table, equation and figure of Chapter 3 of the
thesis (thesis text lines 4876 to 7504): the material laws, the six strain-based damage states,
the damage envelope, the UDIN / QDI / DSN scheme, the new damage index (Eq 3.18), the
verification against tests, the Park-Ang comparison and the design application. The chapter
opens with a hook (a pier whose damage index reads 22.47) that is paid off in C3S10.

| Scene | File | Thesis content | Background taught |
|---|---|---|---|
| C3S00_Opening | scenes_a.py | chapter opening, Sozen quote, three-fold inadequacy recap, idea of the damage envelope, three steps | |
| C3S01_SteelTension | scenes_a.py | 3.1 six damage states, scope (flexure, Timoshenko, H/d > 3, shear check), Fig 3.1, Eq 3.1 and 3.1.1 Ramberg-Osgood | 0.2% proof stress, mild versus HYSD steel |
| C3S02_BarBuckling | scenes_a.py | 3.1.1.2 Eqs 3.2 to 3.6, Figs 3.2 to 3.4 (seven-step iteration), Fig 3.3 | Euler buckling, effective length, ties as springs, reduced modulus |
| C3S03_PostBuckling | scenes_a.py | Dhakal-Maekawa Eqs 3.7 to 3.7.2, Fig 3.5 | post-buckling softening |
| C3S04_ConcreteLaws | scenes_b.py | 3.1.1.3 to 3.1.1.4 Reinhardt (Eqs 3.8.x), Carreira-Chu (Eq 3.9), fcp = 0.67 fck, Mander (Eqs 3.10 to 3.10.5, Fig 3.6), hysteresis rules | confinement, arching, effectiveness factor Ke |
| C3S05_DamageStrains | scenes_b.py | 3.1.2 Eqs 3.11 to 3.15, fracture strain 0.05, Fig 3.7 | Kent-Park 50% strain, low-cycle fatigue |
| C3S06_Verification | scenes_b.py | 3.1.3 five column tests, Fig 3.8, Table 3.1 (strains recomputed live), Fig 3.9 | |
| C3S07_AnalyticalModel | scenes_c.py | 3.2 cantilever pier, Fig 3.10 fibre hinge model, Eq 3.16 hinge length, Fig 3.11 Tri-NRHA masses and damping, Eq 3.17 shear check, Fig 3.12 eccentric cap | P-delta, fibre sections, Rayleigh-type damping |
| C3S08_DamageEnvelope | scenes_c.py | 3.3 steps of 3.3.1, Figs 3.13 and 3.14 (recomputed), 3.3.2 interpretation, damage order changing with axial load | why square sections are weak along the diagonal |
| C3S09_DamageIdentification | scenes_c.py | 3.4.1 values 1, 3, 6, 12, 14, 21, Table 3.2 (UDIN, live uniqueness check), collapse rule, QDI, Fig 3.15 routes, Table 3.3 (64 DSNs counted live) | |
| C3S10_DamageQuantification | scenes_c.py | 3.4.2 Eq 3.18, Fig 3.16 (an animated path with a live DI counter), use by designer, analyst and inspector | |
| C3S11_TestVerification | scenes_d.py | 3.5 Table 3.4, Figs 3.17 and 3.18, Table 3.5, DSN 19 and 21, Fig 3.19 | model scaling in shake-table tests |
| C3S12_ParkAngComparison | scenes_d.py | 3.5.3 Eq 3.19, Fig 3.20, Table 3.6, the three shortcomings | |
| C3S13_DesignApplication | scenes_d.py | 3.6 Fig 3.21, Tables 3.7 and 3.8, Figs 3.22 to 3.25 results, 3.7 highlights, bridge to Chapter 4 | 84th percentile |

## What is computed, and what is a sketch

- `common/damage.py` holds every Chapter 3 formula as plain Python: Ramberg-Osgood, the buckling
  iteration, Dhakal-Maekawa, Reinhardt, Carreira-Chu, Mander (circular and rectangular), the
  damage strains, the Table 3.1 check, the plastic hinge length, a fibre section of the 1.3 m
  pier, Table 3.2, Table 3.3, the QDI ranges and Eq 3.18 (`di_history`).
- The Table 3.1 strains are recomputed from the equations and match the thesis.
- The damage envelope (Figs 3.13 and 3.14) is this lecture's own recomputation of the method:
  `tools/ch3_envelope.py` pushes the fibre section of the thesis's representative pier
  (1.3 m x 1.3 m, 10 m, M35, Fe500) in 19 directions at 13 axial loads and records the top
  displacement when each damage strain is first reached. It leaves out P-delta and uses a
  simple hinge model, so the shapes and trends follow the thesis but the millimetres are
  teaching values. The scene says so on screen. The data is in `data/envelope.json`, with
  compression positive (the screen shows the thesis's sign, compression negative).
- Fig 3.16 uses a made-up displacement path at P/fckAg = -0.102, scaled so the final DI lands on
  22.47 (the opening hook).
- Three rows of Table 3.3 as printed (DSN 25, 29 and 30) break the one-state-at-a-time rule;
  `common/damage.py` uses the corrected routes (they are exactly the three missing from the
  printed table) and keeps the printed ones in `DSN_PRINTED_TYPOS`. The video points this out.
- Where the thesis gives a figure's data only as an image (Figs 3.9, 3.17, 3.19, 3.20, 3.22 to
  3.25), the scenes draw only what the text states (step times, final values, percentages) and
  label anything else as a sketch.

## Rendering

Regenerate the damage envelope (about 25 minutes on one core):

```
python tools/ch3_envelope.py
```

Fast silent preview of one scene (no voice, low resolution):

```
cd ch03_damage
LECTURE_SILENT=1 manim -ql scenes_c.py C3S10_DamageQuantification
```

Full 4K render with narration, then join the chapter:

```
cd ch03_damage
for s in scenes_a:C3S00_Opening scenes_a:C3S01_SteelTension ...; do
  manim --resolution 3840,2160 --frame_rate 30 --media_dir ../media ${s%%:*}.py ${s##*:}
done
python ../tools/build_chapter.py ../media 2160p30 ../build "Chapter 3 Identification and Quantification of Damage" \
  scenes_a:C3S00_Opening scenes_a:C3S01_SteelTension scenes_a:C3S02_BarBuckling scenes_a:C3S03_PostBuckling \
  scenes_b:C3S04_ConcreteLaws scenes_b:C3S05_DamageStrains scenes_b:C3S06_Verification \
  scenes_c:C3S07_AnalyticalModel scenes_c:C3S08_DamageEnvelope scenes_c:C3S09_DamageIdentification \
  scenes_c:C3S10_DamageQuantification scenes_d:C3S11_TestVerification scenes_d:C3S12_ParkAngComparison \
  scenes_d:C3S13_DesignApplication
```
