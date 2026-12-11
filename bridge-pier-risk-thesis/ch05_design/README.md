# Chapter 5: Category-wise uniform risk-based design

One narrated lecture covering every section, table, equation and figure of Chapter 5 of the
thesis (thesis text lines 10695 to 12337): the risk band per bridge category, the three design
knobs (P, ρL, ρT), the eight-step design procedure (Fig 5.1), the 15 code-designed piers and
their risks (Tables 5.1 to 5.4), the worked N-VI example, the 64-pier parametric study
(Table 5.5), the empirical risk surface (Eq 5.2, Table 5.6, Tables 5.23 to 5.27), the
gradient and sensitivities (Eqs 5.3 to 5.5, Fig 5.4), steepest descent and the revision factor
(Eqs 5.6, 5.7), the prescriptive charts and tables (Figs 5.5, 5.8 to 5.12, Tables 5.7 to 5.22),
the updated flowcharts (Figs 5.6, 5.7), the IRC 112 comparison (Eq 5.8, Figs 5.13 to 5.17)
and the conclusions. The chapter opens with a hook (two bridges, same code, very different
risk) that is paid off in C5S06.

| Scene | File | Thesis content | Background taught |
|---|---|---|---|
| C5S00_Opening | scenes_a.py | chapter opening, the hook, map of the chapter | |
| C5S01_RiskBounds | scenes_a.py | 5.0 uniform hazard vs uniform risk, Rco,T ≤ Rco,pier ≤ Rco,MA, scope | why a floor as well as a ceiling |
| C5S02_DesignKnobs | scenes_a.py | 5.0 the three knobs P = W/(fck Ag), ρL, ρT | what each knob does to a section |
| C5S03_Procedure | scenes_a.py | 5.1 Figure 5.1, steps #1 to #8 and sub-steps (i) to (vii) | why the procedure is a loop |
| C5S04_RiskEquation | scenes_a.py | 5.1 Eq 5.1 (Eqs 5.1.1, 5.1.2), the pier made stronger, zone slopes | fragility x hazard slope, felt live |
| C5S05_FifteenPiers | scenes_a.py | 5.1.1.1 the common recipe, Tables 5.1 to 5.3 (every ρL checked from bar counts) | why zones II and III come out identical |
| C5S06_Verdict | scenes_b.py | 5.1.1.2 Table 5.4, verdicts computed live, the two stories, the zone V puzzle | buckling / crushing / fracture race |
| C5S07_WorkedExample | scenes_b.py | 5.1.1.2 N-VI pier: three revisions by hand | |
| C5S08_Parametric | scenes_b.py | 5.2 Table 5.5, 64 piers, 1,22,820 analyses, risk surfaces (Figs 5.2, 5.3) | lakh, P-delta |
| C5S09_EmpiricalModel | scenes_b.py | 5.2.1 Eq 5.2 term by term, Table 5.6, R², test drive | why an exponential |
| C5S10_Gradient | scenes_b.py | 5.2.1 normalisation (NF_L, NF_T), Eq 5.3, Fig 5.4, Eqs 5.4 and 5.5 | gradient fields |
| C5S11_SteepestDescent | scenes_c.py | 5.2.1 Eq 5.6, Eq 5.7, the N-VI revision (1.06 % to 0.40 %), #8(a) to (c), Fig 5.6 | steepest descent (the foggy hill) |
| C5S12_Prescriptive | scenes_c.py | 5.2.2 Fig 5.5, Table 5.7, N-VI with no iteration (0.73 %) | where Table 5.7 comes from |
| C5S13_Recommendations | scenes_c.py | 5.3 scope, Fig 5.7, Rco,MA 0.75 / 0.28 / 0.08 %, Figs 5.8 to 5.12, Tables 5.8 to 5.22, compensation | balancing buckling and crushing |
| C5S14_IRCCheck | scenes_c.py | 5.4 Eq 5.8, Figs 5.13 to 5.17, trends (1) to (4) | why a code rule can be wrong both ways |
| C5S15_Conclusions | scenes_c.py | 5.5 (1)(a) to (g), (2)(a) to (c), (3)(a) to (d), recap, bridge to Chapter 6 | |

## What is computed, and what is a sketch

- `common/design.py` holds the Chapter 5 data and maths as plain Python: the bands, the 15
  piers of Tables 5.1 to 5.3, Table 5.4, the parametric levels of Table 5.5, the coefficients of
  Tables 5.6 and 5.23 to 5.27, Eq 5.2 (`r_emp`), the normalised gradient (Eq 5.3), the average
  sensitivities (Eqs 5.4, 5.5), the unit descent vector (Eq 5.6), the revision factor (Eq 5.7),
  all fifteen ρT,min tables (Tables 5.7 to 5.22, parsed from the thesis text) and IRC 112's
  Eq 5.8 (`irc_tmin`).
- `ch05_design/viz.py` draws the design-plane maps from Eq 5.2: colour maps, band maps
  (Figs 5.5, 5.8 to 5.12), level lines and hand-projected 3D wireframes (Fig 5.3).
- Recomputed live and checked against the thesis: every ρL of Tables 5.1 to 5.3 from the bar
  counts, P, ρT (with the full width B), the verdict counts of Table 5.4 (1 in the band, 11 too
  risky, 3 over-designed), the illustrative risks of C5S04 (Eq 4.1 with a lognormal fragility),
  the Eq 5.2 test drive, the IRC floor (0.43 %, as Annexure A's Eq A26 gives for N-VI), the R²
  median (0.78) and spread.
- Drawn from the fitted model, not from the analyses: the 3D surfaces and gradient fields
  (the thesis's Fig 5.2 shows analysis points, which are only printed as pictures). The
  buckling / crushing / fracture strain marks of C5S06 are schematic and labelled as such.

## Findings and typos noted while checking

- **Eq 5.2's form.** The printed equation is garbled in the text copy. The only reading that
  reproduces the thesis's own numbers is R = A·exp(B·ρL·ρT + C·ρL + D·ρT + E), with ρ in % and
  R in %. It gives 0.41 % at (2.0, 0.6) against the analysed 0.40 %.
- **Tables 5.7 to 5.22 come from 0.85 × Rco,MA.** Solving Eq 5.2 for R = 0.85 × Rco,MA reproduces
  every table (the median ratio is 0.85 in all of them): a 15 % margin the text doesn't state.
- **Table 5.10** (Normal, zone IV): the P = 0.10 and P = 0.15 rows are swapped against the
  Table 5.25 coefficients. The Important and Critical zone IV tables fit as printed.
- **Tables 5.14 and 5.18**, P = 0.15: the last two entries (ρL 3.8 and 4.0 %) fall to 0.20. The
  fitted surface turns over near ρL ≈ 3.9 %, where B·ρL + D = 0: a quirk of the formula.
- **N-VI gradient.** From the printed coefficients, RF = 3.33 (printed 3.25) and the unit descent
  vector is (0.55, 0.83). The average sensitivities come out 0.38 and 0.54 (printed 0.24 and
  0.49): the same winner (the ties), but a ratio of 1.4 rather than 2.
- **RF as a ratio of totals.** Strictly, the gradient gives the direction of a step; the thesis
  applies RF to the new totals. For N-VI the two agree, because 1.5 / 0.45 = 3.33 already.
- **Important V** is 0.91 % in the text and 0.94 % in Table 5.4; the scenes use the table.
- **R² spread**: the coefficient of variation of the 20 values is 0.20 (printed 0.19).

## Rendering

Fast silent preview of one scene:

```
cd ch05_design
LECTURE_SILENT=1 manim -ql scenes_c.py C5S12_Prescriptive
```

Full 4K render with narration, then join the chapter:

```
cd ch05_design
for s in scenes_a:C5S00_Opening scenes_a:C5S01_RiskBounds ...; do
  manim --resolution 3840,2160 --frame_rate 30 --media_dir ../media ${s%%:*}.py ${s##*:}
done
python ../tools/build_chapter.py ../media 2160p30 ../build "Chapter 5 Category-wise Uniform Risk-Based Design" \
  scenes_a:C5S00_Opening scenes_a:C5S01_RiskBounds scenes_a:C5S02_DesignKnobs scenes_a:C5S03_Procedure \
  scenes_a:C5S04_RiskEquation scenes_a:C5S05_FifteenPiers \
  scenes_b:C5S06_Verdict scenes_b:C5S07_WorkedExample scenes_b:C5S08_Parametric \
  scenes_b:C5S09_EmpiricalModel scenes_b:C5S10_Gradient \
  scenes_c:C5S11_SteepestDescent scenes_c:C5S12_Prescriptive scenes_c:C5S13_Recommendations \
  scenes_c:C5S14_IRCCheck scenes_c:C5S15_Conclusions
```
