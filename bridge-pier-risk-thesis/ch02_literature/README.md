# Chapter 2: Review of literature

One narrated lecture covering every section, table, equation and figure of Chapter 2 of the
thesis (thesis text lines 2297 to 4876). Every scene opens with a hook (a puzzle, a question
or a teaser), uses "but why?" cards wherever a step needs its reason, and ends sections with a
quick recap. Background is taught where the chapter assumes it.

| Scene | File | Thesis content | Background taught |
|---|---|---|---|
| C2S00_Opening | scenes_a.py | chapter title, roadmap, the design loop | |
| C2S01_SevenAttributes | scenes_a.py | 2.1, Fig 2.1 seven attributes of an ideal earthquake-resistant structure | stiffness, strength, ductility, regularity, redundancy |
| C2S02_Evolution | scenes_a.py | 2.1 stiffness → force → capacity → displacement → energy design | capacity design, equal displacement and energy ideas |
| C2S03_PerformanceBased | scenes_a.py | performance-based design, Tables 2.1 and 2.2, prescriptive vs deterministic PBD | performance level, objective, hazard level |
| C2S04_LessonsTop | scenes_b.py | 2.2 lessons from past earthquakes: superstructure, bearings | seat width, restrainers, shock transmission units |
| C2S05_LessonsBottom | scenes_b.py | 2.2.3 to 2.2.5 substructure, foundation, soil | flexure vs shear failure, bar curtailment, liquefaction |
| C2S06_Standards | scenes_b.py | 2.3 design standards of six countries, Tables 2.3 to 2.7 | reliability index β and probability of failure |
| C2S07_DEHA | scenes_c.py | 2.4.1 deterministic hazard assessment | response spectrum, fault geometry, attenuation |
| C2S08_PEHA | scenes_c.py | 2.4.2 probabilistic hazard assessment, Eqs 2.2 to 2.5, Fig 2.22 | Gutenberg-Richter, logic tree, lognormal GMPE, uniform hazard spectrum |
| C2S09_DEHAvsPEHA | scenes_c.py | 2.4.3 DEHA versus PEHA, maximum considered earthquake | |
| C2S10_IndianHazard | scenes_c.py | 2.4.4 Indian hazard, Table 2.8, Eqs 2.6 to 2.8 | hazard curve slope k |
| C2S11_PerformanceAndModels | scenes_d.py | 2.5 performance evaluation, Figs 2.27 and 2.28, Eq 2.9 plastic hinge length | lumped vs fibre models, moment-curvature |
| C2S12_SteelLaws | scenes_d.py | 2.5.2 constitutive laws for steel | Ramberg-Osgood, Menegotto-Pinto, Bauschinger effect |
| C2S13_ConcreteLaws | scenes_d.py | 2.5.2 constitutive laws for concrete | Hognestad, Kent-Park, Mander confinement, tension laws |
| C2S14_StaticDynamicAnalysis | scenes_e.py | 2.5.3 to 2.5.4 pushover and nonlinear response history analysis, record selection and scaling | SDOF time stepping, damping, hysteresis |
| C2S15_EvaluationTypes | scenes_e.py | 2.5.5 intensity-, scenario- and time-based evaluation | total probability |
| C2S16_DamageEvaluation | scenes_f.py | 2.5.6 damage states, codes, Fig 2.36 damage indices, modern methods, three-fold inadequacy | each index computed live on one SDOF response, neutral-axis demo |
| C2S17_RiskEvaluation | scenes_f.py | 2.6 risk, Eqs 2.10 and 2.11, Fig 2.37, cloud, stripe, multiple-stripe and IDA methods | return period, regression, maximum-likelihood fragility |
| C2S18_GapsObjectivesScope | scenes_f.py | 2.7 to 2.9 gaps, objectives, Fig 2.42, Fig 2.43 scope, chapter close | |

Numbers worked out on screen (damage index values, cloud and stripe results, fragility fits)
come from small calculations in the scene files and the shared helpers in `common/`; they are
teaching examples, and the screen says so. The thesis describes the classical damage indices in
words; the formulas shown are the standard forms from the papers it cites. The thesis figures
were not available as images, so figures are rebuilt from the text.

## Files

- `scenes_a.py` to `scenes_f.py`: the scenes above, grouped by thesis section.
- `common/lecture.py`: the `LectureScene` base class (narration sync, titles, why cards, recaps).
- `common/structures.py`: ground motions, spectra, tables, bridge sketches, lognormal helpers.
- `common/materials.py`: steel and concrete laws, fibre moment-curvature, bilinear SDOF.
- `common/narration.py`: the narration voice (see the top-level README to change it).

## Rendering

Fast silent preview of one scene (no voice, low resolution):

```
cd ch02_literature
LECTURE_SILENT=1 manim -ql scenes_f.py C2S16_DamageEvaluation
```

Full 4K render with narration, then join the chapter:

```
cd ch02_literature
for s in scenes_a:C2S00_Opening scenes_a:C2S01_SevenAttributes ...; do
  manim --resolution 3840,2160 --frame_rate 30 --media_dir ../media ${s%%:*}.py ${s##*:}
done
python ../tools/build_chapter.py ../media 2160p30 ../build "Chapter 2 Review of Literature" \
  scenes_a:C2S00_Opening scenes_a:C2S01_SevenAttributes scenes_a:C2S02_Evolution \
  scenes_a:C2S03_PerformanceBased scenes_b:C2S04_LessonsTop scenes_b:C2S05_LessonsBottom \
  scenes_b:C2S06_Standards scenes_c:C2S07_DEHA scenes_c:C2S08_PEHA scenes_c:C2S09_DEHAvsPEHA \
  scenes_c:C2S10_IndianHazard scenes_d:C2S11_PerformanceAndModels scenes_d:C2S12_SteelLaws \
  scenes_d:C2S13_ConcreteLaws scenes_e:C2S14_StaticDynamicAnalysis scenes_e:C2S15_EvaluationTypes \
  scenes_f:C2S16_DamageEvaluation scenes_f:C2S17_RiskEvaluation scenes_f:C2S18_GapsObjectivesScope
```

`build_chapter.py` writes the joined MP4, a chapter `.srt` and the narration script
(`narration_script.md`), which will be added to this folder after the narrated render.
