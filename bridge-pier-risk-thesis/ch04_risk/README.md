# Chapter 4: Evaluation of risk

One narrated lecture covering every section, table, equation and figure of Chapter 4 of the
thesis (thesis text lines 7504 to 10695): the risk integral, the seismic hazard function, the
study pier, record selection, target spectra, the 16 scaling methods, the 1,920 tri-directional
analyses and their statistics, the most efficient scaling method, the fragility function by
Multiple Stripes Analysis and Maximum Likelihood, the efficient intensity measure, the cut-off
period and the record-to-record dispersion. The chapter opens with a hook (should the vertical
shaking help set the scale factor?) that is paid off in C4S10.

The silent previews add up to about 53 minutes; the narrated cut is usually a little longer.

| Scene | File | Thesis content | Background taught |
|---|---|---|---|
| C4S00_Opening | scenes_a.py | chapter opening, Newmark-Rosenblueth quote, the hook, map of the chapter | |
| C4S01_RiskIntegral | scenes_a.py | Eq 4.1 absolute risk = fragility x slope of the hazard | total probability theorem (with a weather example) |
| C4S02_Hazard | scenes_a.py | 4.1 Eq 4.2, seismic zones, return periods 73, 975 and 4,975 years and their 50-year probabilities | |
| C4S03_StudyPier | scenes_a.py | 4.2.1 Table 4.1, Eqs 4.3 to 4.5 (periods recomputed), Fig 4.1 deformabilities | cracked stiffness, axial period |
| C4S04_GroundMotions | scenes_b.py | 4.2.2 M and R criteria, Tables 4.2 and 4.3 (Fig 4.2 drawn from the real Mw and R), pulses and fling, data sources, baseline correction, PGA ranges | forward directivity, fling step |
| C4S05_TargetSpectra | scenes_b.py | 4.2.3 Fig 4.5 draft IS 1893 spectra, damage levels, Table 4.4 recomputed live | what a response spectrum is |
| C4S06_ScalingMethods | scenes_b.py | 4.2.4 one SF for three components, Table 4.5, Eqs 4.6 to 4.15, worked example, Table 4.7 excerpt | least squares in one line |
| C4S07_PeriodRange | scenes_b.py | Eqs 4.16 to 4.21 (TL1, TU1, TL2, TU2), method 3Cb fitted live | secant stiffness, the Target Displacement Method (N2) |
| C4S08_Statistics | scenes_b.py | 1,920 analyses, EDP, Eqs 4.22 to 4.26, sufficiency and efficiency bands | lognormal distribution, standard error |
| C4S09_Results | scenes_c.py | 4.2.5 Tables 4.12 and 4.13 against the TDM, deformability lines (Figs 4.9 to 4.14), findings 4.2.5.1 to 4.2.5.3 | |
| C4S10_Winner | scenes_c.py | Figs 4.15 to 4.20 combined σ, Tables 4.14 to 4.17, recommendations | |
| C4S11_Fragility | scenes_c.py | 4.3 MSA, Eqs 4.27 and 4.28, 240 analyses, record-to-record β only | maximum likelihood, fitted live |
| C4S12_EfficientIM | scenes_c.py | 4.3.1 steps i to vii, Eqs 4.29 to 4.31, Figs 4.21 to 4.27, three piers | geometric mean, period lengthening |
| C4S13_CutoffAndConclusions | scenes_c.py | 4.3.1.3 Figs 4.28 and 4.29, Figs 4.30 and 4.31, 4.4 conclusions, bridge to Chapter 5 | why a rarely-collapsing pier gives an odd β |

## What is computed, and what is a sketch

- `common/risk.py` holds the Chapter 4 maths and data as plain Python: the hazard function,
  the IS 1893 spectra, the pier periods, Table 4.4, the three scaling approaches (Minimum,
  Summation by least squares, Average), the lognormal statistics, Eqs 4.25 and 4.26, the
  vector-combined σ, the fragility function and its binomial maximum-likelihood fit, and the
  thesis tables the scenes read (Tables 4.2, 4.3, 4.7 excerpt, 4.12 to 4.17, the full 4.17).
- Recomputed live and checked against the thesis: the periods, Table 4.4 (x row within 0.1%),
  the worked scale-factor example, the combined σ of Table 4.15, every confidence level of
  Table 4.16, the method spreads of Section 4.2.5.3 (0.33, 0.82, 0.71, 0.62) and the ranks of
  3Cb in Table 4.17.
- Made-up but seeded data, labelled on screen: the record time histories (C4S04), the record
  spectrum (C4S07), the 20 drifts (C4S08, C4S09), the stripes and the fit (C4S11), the single
  points of C4S12.
- Sketches of image-only figures, labelled on screen: the capacity curve (Fig 4.1), the β
  against period curve (it passes the printed 0.1 s and 1.85 s values, the shape between is
  drawn), Figs 4.28 to 4.31.

## Typos and readings noted in the thesis

- Tables 4.9 to 4.11 (near-fault) label their rows EF01 to EF20; they are the EN records.
- Eq 4.10 shows no ½ on the average of x and y, while Eq 4.11 and the text ("averaging") do;
  the scenes use the ½ in both.
- Table 4.15 far-fault 4,975 yr combined σ is printed 1.3818; the three printed direction
  values give 1.3754. The other five combined values match exactly.
- Table 4.5 lists no Average sub-approach for SA(T1), and the thesis doesn't say why. The
  scene's reading: x and y are read at different periods (T1x, T1y), so averaging them would
  mix two periods.

## Rendering

Fast silent preview of one scene:

```
cd ch04_risk
LECTURE_SILENT=1 manim -ql scenes_c.py C4S10_Winner
```

Full 4K render with narration, then join the chapter:

```
cd ch04_risk
for s in scenes_a:C4S00_Opening scenes_a:C4S01_RiskIntegral ...; do
  manim --resolution 3840,2160 --frame_rate 30 --media_dir ../media ${s%%:*}.py ${s##*:}
done
python ../tools/build_chapter.py ../media 2160p30 ../build "Chapter 4 Evaluation of Risk" \
  scenes_a:C4S00_Opening scenes_a:C4S01_RiskIntegral scenes_a:C4S02_Hazard scenes_a:C4S03_StudyPier \
  scenes_b:C4S04_GroundMotions scenes_b:C4S05_TargetSpectra scenes_b:C4S06_ScalingMethods \
  scenes_b:C4S07_PeriodRange scenes_b:C4S08_Statistics \
  scenes_c:C4S09_Results scenes_c:C4S10_Winner scenes_c:C4S11_Fragility \
  scenes_c:C4S12_EfficientIM scenes_c:C4S13_CutoffAndConclusions
```
