# Chapter 1: Introduction

One narrated lecture covering every section, table and figure of Chapter 1 of the thesis,
with "but why?" cards wherever a step needs its reason, and background teaching
(structural dynamics, probability, random processes, nonlinear behaviour, risk) where the
chapter assumes it.

| Scene | File | Thesis content | Background taught |
|---|---|---|---|
| C1S00_Opening | scenes_a.py | 1.0 title, roadmap, Newmark and Rosenblueth quote | why earthquakes are a special load |
| C1S01_EighteenLoads | scenes_a.py | the 18 loadings, force vs displacement loading, Table 1.1 | stiffness, imposed force vs imposed displacement, ground-motion rig |
| C1S02_StaticDynamic | scenes_a.py | 1.1 static vs dynamic, Table 1.2 | SDOF equation of motion, natural period, ramp and harmonic amplification, effective earthquake force |
| C1S03_DeterministicRandom | scenes_a.py | Fig 1.1 periodic, aperiodic and random loading | |
| C1S04_Uncertainty | scenes_b.py | aleatory vs epistemic uncertainty, wind example | random variable, histogram to PDF, mean, standard deviation, Gumbel extremes |
| C1S05_Stationarity | scenes_b.py | Fig 1.2 stationary vs non-stationary, funnel to "earthquake" | random processes, ensembles, modulated noise a(t) = e(t) w(t) |
| C1S06_History | scenes_b.py | history of earthquake-resistant design | |
| C1S07_DesignPhilosophy | scenes_c.py | 1.1.1 no-collapse philosophy, Fig 1.3 | pushover/backbone curve, cracking, yield, plastic hinge, force vs displacement control |
| C1S08_ForceDemand | scenes_c.py | Fig 1.4, force demand from displacement demand | equal displacement rule, R and ductility |
| C1S09_BridgesBuildings | scenes_c.py | 1.1.2 seven differences between bridges and buildings | vibration units, modes, damping, redundancy, P-Delta, capacity design |
| C1S10_CollapseProof | scenes_d.py | 1.1.3 can no-collapse be collapse-proof? | demand/capacity overlap, return period, Poisson exceedance, 475 and 2475 years, hazard x fragility preview |
| C1S11_RiskBased | scenes_d.py | 1.2 risk-based design, 1.2.1 risk-targeted vs uniform risk | |
| C1S12_IntentOrganisation | scenes_d.py | 1.3 intent (Tri-NRHA), 1.4 organisation, recap, questions | what tri-directional nonlinear response history analysis means |

The thesis PDF's figures were not available as images, so Figures 1.1 to 1.4 are rebuilt
from the text's descriptions. Numbers marked "illustrative" on screen are teaching examples,
not values from the thesis.

## Rendering

Needs Manim Community 0.19+ with LaTeX, plus `kokoro-onnx` and `soundfile` for the offline
narration voice (model files `kokoro-v1.0.onnx` and `voices-v1.0.bin` in `/opt/kokoro`, or set
`KOKORO_DIR`). Set `LECTURE_SILENT=1` for a fast silent preview.

```
cd ch01_introduction
manim --resolution 1920,1080 --frame_rate 30 --media_dir ../media scenes_a.py C1S00_Opening
# ...each scene, then join them:
python ../tools/build_chapter.py ../media 1080p30 ../build "Chapter 1 Introduction" \
  scenes_a:C1S00_Opening scenes_a:C1S01_EighteenLoads scenes_a:C1S02_StaticDynamic \
  scenes_a:C1S03_DeterministicRandom scenes_b:C1S04_Uncertainty scenes_b:C1S05_Stationarity \
  scenes_b:C1S06_History scenes_c:C1S07_DesignPhilosophy scenes_c:C1S08_ForceDemand \
  scenes_c:C1S09_BridgesBuildings scenes_d:C1S10_CollapseProof scenes_d:C1S11_RiskBased \
  scenes_d:C1S12_IntentOrganisation
```

`narration_script.md` in this folder is the full spoken text, scene by scene.
