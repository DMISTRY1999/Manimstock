# Pause note, 11 December 2026: Offshore foundation theses lecture series

*A revision note and a detailed preview of the project, so the work can be checked quickly on Monday and restarted
after planning. Nothing has been rendered or started since this note was written.*

---

## 1. The project in brief

**What it is.** A series of narrated, university-style Manim lecture videos (plus written lecture notes) that teach,
chapter by chapter, the study guide *Two Offshore Foundation Theses, Fully Explained*:

- **Part I:** Suryasentana, S. K. (2018), DPhil thesis, University of Oxford: **oxCaisson**, fast spring (Winkler)
  models for suction caisson foundations of offshore wind turbines. Chapters 1–11 plus an appendix
  (guide pp. 13–190 and after).
- **Part II:** Joseph (2018): jacket piles. Chapters 1–7 plus appendices. **Not started.**

**How each chapter is built.**

| Piece | Where | What it is |
|---|---|---|
| Scenes | `part1/chXX/chXX_a.py`, `_b.py`, … | Manim CE 0.22.1 scenes. Each scene is a short lecture segment |
| Scene list | `part1/chXX/SCENES` | The scenes in playing order. The render tool joins them in this order |
| Chapter helpers | `part1/chXX/chXX_common.py` | Numbers, formulas and drawing helpers for that chapter |
| Shared lecture kit | `common/lecture.py`, `common/drawings.py`, `common/narration.py`, `common/voice.py` | Lecture layout (hooks, objectives, definitions, chalkboard derivations, "why?" cards, checks, recaps), drawings, captions and the text-to-speech voice |
| Chapter README | `part1/chXX/README.md` | Scene table, render command and what is thesis vs added |
| Lecture notes | `notes/PartI_ChXX.md` | Full prose notes for reading, scene by scene, citing every equation, figure and table |
| Render tool | `tools/render_chapter.py` | Renders a chapter's scenes in parallel, joins them into one MP4 with captions. `--resume` keeps scenes that are already done |
| Test tool | `tools/dry_run_scenes.sh` | Runs scenes without making video or voice, to catch errors fast (added today) |
| Videos | `videos/` | Playable MP4 parts of 30+ minutes, each under 95 MB, with a README |

**Agreed style (deb's rules, all still in force).**

- University lecture: learning objectives, definitions, chalkboard derivations, worked examples, "check your
  understanding" questions, recaps; plus hooks, teasers, humour and "this happened, but why? The answer is…"
  reasoning cards.
- Teach background beyond the thesis where needed (finite elements, continuum mechanics, plasticity, optimisation),
  always marked on screen as **background** or **worked here**.
- Voice B: a lively young British female voice with natural pauses (`common/voice_settings.json`, Kokoro TTS;
  samples in `/mnt/project-files/manim-theses/voice/`).
- Video: 1080p, MP4 parts of 30+ minutes and under 95 MB each in `videos/` (GitHub Releases are refused here).
- Notes: full prose, not just equations; every equation, figure and table cited with the thesis number **[S18 …]**
  and the guide page **[G p. …]**; added material marked; references at the end.
- All code kept on GitHub with comments and READMEs so it can be changed later.

---

## 2. Where everything stands

### 2.1 Status by chapter (Part I)

| Ch | Topic | Scenes | Code on GitHub | Scene tests | Notes | Narrated 1080p video |
|---|---|---|---|---|---|---|
| 1 | The big picture: why fast caisson design matters | 18 | yes | all pass | yes | **12 of 18 scenes rendered** (S00–S11), saved; not joined yet |
| 2 | The Winkler model behind oxCaisson | 21 | yes | all pass | yes | not rendered |
| 3 | Linear elastic soil: oxCaisson-LE | 19 | yes | all pass | yes | not rendered |
| 4 | Soil whose stiffness changes with depth | 22 | yes | all pass | yes | not rendered |
| 5 | Flexible caisson skirts | 17 | yes | all pass | yes | not rendered |
| 6 | Small-strain non-linear soil: oxCaisson-NLE | 22 | yes | all pass | yes | not rendered |
| 7 | Finding failure envelopes numerically | 18 | yes | all pass | yes | not rendered |
| 8 | A recipe for convex failure envelopes | 22 | yes | 21 pass; **S18_Example1** fixed, not re-tested | yes | not rendered |
| 9 | Clay: yield surfaces and oxCaisson-LEPP | 29 | yes | S00, S01 pass; **S03_Vulpe** fixed, not re-tested; **S02 and `ch09_b`–`ch09_f` not tested** | yes | not rendered |
| 10 | Case study: sizing a caisson by optimisation | 23 | yes | **not tested** (syntax and import checks pass) | yes | not rendered |
| 11 | Contributions and future work | 0 | – | – | – | guide text read (lines 10240–10380, pp. 187–190); plan below |
| App. | Appendix | 0 | – | – | – | not started (guide line 10381 on) |

Total so far: **211 scenes** across Chapters 1–10, and 10 sets of lecture notes.

### 2.2 Videos

- **On GitHub now:** `videos/PartI_Ch01_preview_part1.mp4` to `part3.mp4`: an older Chapter 1 preview (90.7 min,
  captions only, no voice, older script). It is to be replaced by the narrated version.
- **Narrated Chapter 1 (Voice B, 1080p), part done:** the 12 finished scenes S00_Intro to S11_MacroElement are saved
  in `/mnt/project-files/manim-theses/videos/render_progress/_work_PartI_Ch01_The_big_picture_1080p/` (312 MB), in
  the layout `tools/render_chapter.py --resume` expects. Scenes S12–S17 are still to render.
- Bridge-pier series videos (Ch 1–3) are in `bridge-pier-risk-thesis/videos/`; that series has its own thread and
  note.

### 2.3 Commits (newest first, offshore series)

| Commit | What |
|---|---|
| (this note) | Pause note; `tools/dry_run_scenes.sh` |
| `00a5ee7` | Ch 10 scenes, notes, README; Ch 8 colour fix; Ch 9 LaTeX spacing fix |
| `1e00d8d` | Ch 8 and Ch 9 scenes, notes, READMEs; `--resume` in the render tool |
| `3007371` | Ch 7 scenes (18) and notes |
| `258cbcb` | Ch 6 scenes (22) and notes |
| `127b3a5` | Ch 5 scenes (17), README, notes |
| `ad95e7b` | Ch 4 scenes (22), notes; more card kinds in `lecture.py` |
| `5e1381a` | Ch 3 scenes (19), notes |
| `aecaf7b` | Ch 2 scenes (21), notes |
| `15c21ae` | University-lecture style, Voice B, Ch 1 notes |
| `ead0099`, `524a4ff` | Ch 1 1080p preview parts |

### 2.4 Saved outside GitHub

All under `/mnt/project-files/manim-theses/` (this folder outlives the working computer):

- `Suryasentana_Joseph_2018_Theses_Explained.txt`: the guide text all scenes and notes are written from.
- `videos/`: the Ch 1 preview MP4 and subtitles, and `render_progress/` (the 12 finished narrated scenes).
- `voice/`: voice samples and the Kokoro voice files.
- `work_scripts/`: the helper scripts used for test runs and their logs.

The repository's `.git` folder is **714 MB** (the warning point agreed with deb is about 5 GB).

### 2.5 Fixes made today, waiting for a re-test

1. `part1/ch08/ch08_d.py` line 103: `interpolate_color` now gets `ManimColor(...)` values (it failed on plain hex
   strings).
2. `part1/ch09/ch09_a.py` line 329: `\quad` at the end of a LaTeX string ran into the next string's `b` and became
   the unknown command `\quadb`; a space was added. All chapters were searched for the same pattern; none left.

---

## 3. What the lectures teach: themes, equations and the logic

### The story of Part I in one paragraph

An offshore wind farm needs hundreds of foundations, and finding the best one means checking thousands of candidate
designs. Three-dimensional finite elements (3DFE) are accurate but take hours per run; quick methods are only right
for the idealised soils they were built for. Suryasentana's answer is **oxCaisson**: the caisson is a vertical line
of rigid slices held by soil "springs" (a Winkler model), and the springs are **measured from 3DFE soil reactions,
not back-calculated**. Linear springs give oxCaisson-LE (Ch 3), extended to soil that stiffens with depth (Ch 4) and
to flexible skirts (Ch 5); non-linear springs give oxCaisson-NLE (Ch 6); and yield surfaces for the springs give
oxCaisson-LEPP (Ch 7–9). Ch 10 puts the models inside an optimiser and sizes a real caisson in 13 minutes.

### Chapter 1: The big picture [G pp. 13–24]

- Why speed and accuracy both matter; suction caissons and suction installation; effective stress.
- Limit states: **FLS** (fatigue), **SLS** (serviceability), **ULS** (ultimate), and what each needs from a model.
- The oxCaisson family (LE, NLE, LEPP); macro-element and Winkler models; a first look at finite elements and
  continuum mechanics (background).
- Speed-ups: 36 h of 3DFE against under 1 s (Ch 3); 1.7 h against 14 s, about 440 times (Ch 9).

### Chapter 2: The Winkler model [G pp. 25–48]

- Loads and displacements: $\vec P=[H_x,H_y,V,M_x,M_y,Q]^\top$, $\vec S=[S_x,S_y,S_z,\Theta_x,\Theta_y,\Theta_z]^\top$;
  work $\vec P\cdot\delta\vec S$.
- Slice reactions are integrals of the skirt tractions around the circumference.
- Rigid-body kinematics: $\vec s=\mathbf J\vec S$ (Eq. 2.3).
- Virtual work gives equilibrium $\vec P=\mathbf J_{\rm base}^\top\vec p^{\,\rm base}+\int_0^L\mathbf J^\top\vec p^{\,\rm skirt}dz$
  (Eq. 2.13) and the stiffness (Eq. 2.14).
- Elasto-plastic spring stiffness (Eqs 2.15–2.27); a 1D finite element program for flexible skirts and non-linear
  soil (Eqs 2.28–2.55).

### Chapter 3: oxCaisson-LE [G pp. 50–65]

- The 6×6 stiffness $\vec P=\mathbf K_e\vec S$ (Eq. 3.1): its zeros, signs and the negative coupling $K_C$.
- Global stiffnesses as sums of skirt and base springs (Eqs 3.4–3.9).
- Springs measured from 3DFE contact forces; the change of variables of Eq. 3.10; fitted formulas (Eqs 3.11–3.25).
- Energy argument that $K_{CH}=K_{CM}$ (Eqs 3.26–3.29); why back-calculated springs mislead (Eq. 3.30).

### Chapter 4: Stiffness that grows with depth [G pp. 66–85]

- $G_0$ grows with mean effective stress; two classic footing methods, Mayne & Poulos (1999) and Gao et al. (1992).
- **Work-equivalence**: an equivalent modulus as a weighted average of $G$. Stress-based assumption → harmonic mean
  (springs in series, Eqs 4.13–4.14); strain-based → arithmetic mean (springs in parallel, Eqs 4.23–4.24).
- 3DFE shows the stress pattern stays put, so Mayne & Poulos wins for footings.
- Caissons: the base acts in series, the rigid skirt in parallel; the **modulus weighting method**
  (Eqs 4.33–4.43, Tables 4.2–4.5).

### Chapter 5: Flexible skirts [G pp. 87–90]

- Relative skirt stiffness $J=2(E_{\rm skirt}/G_R)(d_{\rm skirt}/D)$; Doherty et al.'s blend of two rigid limits
  (Eq. 5.1).
- Keep the rigid-caisson springs, free the skirt's beam elements: within 1.8 % of published results.
- Lesson: measured springs describe the soil, not the caisson.

### Chapter 6: oxCaisson-NLE [G pp. 91–104]

- Small strain; secant vs tangent modulus; degradation laws $G/G_0=1/(1+(\gamma/\gamma_{\rm ref})^\kappa)$
  (Eqs 6.1–6.2).
- p-y curves as rescaled soil curves (Eqs 6.3–6.5); invariants $q=\sqrt{3J_2}$, $\varepsilon_q$ (Eqs 6.6–6.7);
  the 3D law (Eq. 6.8).
- Spring curves are shifted copies of $G/G_0$; equivalent deviatoric strain and scaling factors (Eqs 6.9–6.14);
  so site-specific springs come straight from lab tests.

### Chapter 7: Failure envelopes [G pp. 105–117]

- Sublevel and level sets; for non-hardening soil the failure envelope is the yield surface; normalised loads
  $\tilde V=V/V_0$ etc.
- FEA vs finite element limit analysis (bounds); displacement probes end where the normal points; a single swipe can
  drift inside.
- The **sequential swipe test** (Eq. 7.1) is best (Tables 7.1–7.2).

### Chapter 8: Convex, consistent envelopes [G pp. 118–141]

- Polynomials, degree, homogeneous polynomials; Model A $\tilde H^2+\tilde M^2-16\tilde V^2(1-\tilde V)^2$
  (Eq. 8.2) and its relatives (Eqs 8.3–8.6).
- Convexity three ways: chords (8.7), tangents (8.8), Hessian (8.9). Model A is convex only for
  $0.21\le\tilde V\le0.79$ (Eq. 8.10).
- Why implicit return-mapping needs a convex yield *function*; plastic work $\dot W^p\ge0$ (Eq. 8.13) and
  thermodynamic consistency (Eqs 8.13–8.18).
- Sums of squares, Gram matrices, SOS-convexity and semidefinite programming; the five-step recipe
  (Eqs 8.19–8.23, Tables 8.1–8.6); certificates (Eqs 8.26–8.27).

### Chapter 9: Clay and oxCaisson-LEPP [G pp. 142–179]

- Tresca and von Mises undrained clay; published footing formulas (Eqs 9.1–9.4).
- Footing 3DFE and swipe-test programme; the degree-4 and degree-6 envelopes $f_4$, $f_6$ (Eqs 9.5–9.6) with
  H–M direction terms (Eqs 9.7–9.13).
- Caisson 3DFE (Table 9.3); spring capacities (Eqs 9.19–9.26); spring yield surfaces (Eq. 9.27) blended by
  $L/D$ (Eqs 9.28–9.29), Theorem 9.6, Eq. 9.30; the LEPP recipe and its check against 3DFE.

### Chapter 10: Sizing a caisson by optimisation [G pp. 180–186]

- Design = constrained optimisation. Steel volume $\pi D^3(0.004975\,L/D+0.0125)$ (Eq. 10.1): cubic in $D$.
- London Array loads (Table 10.1: SLS 5.33 MN, 219 MNm; ULS = 1.35 × SLS); Cowden clay
  ($\varepsilon_{q,\rm ref}=0.00031$, $\kappa=0.77$).
- SLS: $\theta_M\le0.5^\circ$; ULS: distance to failure $d_{\rm ULS}=|OX|/|OA|\le1$ (Fig. 10.3); Eqs 10.2–10.3
  (fmincon).
- Result: 6.4 m, $L/D=2$, 18.5 m³ in 11 trials and 13 minutes, but it needs 962 kPa of suction against about
  350 kPa; with installability: 11.2 m, $L/D=0.74$, 71.4 m³.
- Made-up contour surfaces and a SciPy demonstration are clearly marked "illustration" on screen and in the notes.

### Chapter 11 (planned, not written): Contributions and future work [G pp. 187–190]

- Contributions by chapter: validated 6DoF springs, also for short monopiles ($0.5\le L/D\le2$); work-equivalence
  and modulus weighting; reuse for flexible skirts; lab-test scaling; the sequential swipe test; convex,
  thermodynamically consistent envelopes; spring yield surfaces for layered ground.
- Future work: sand (Drucker–Prager, non-associated flow), non-uniform strength (plastic response is more local than
  elastic), interface gapping and roughness, multiple yield surfaces with kinematic hardening for cyclic loads.
- Plan: about 20 scenes, each contribution paired with a short animated revision of its chapter's key idea, so the
  chapter doubles as a revision lecture for all of Part I.

---

## 4. Open questions for deb (for Monday's planning)

1. **Order of work after restart.** Render the finished chapters first (Ch 1 needs 6 more scenes; Ch 2–10 not
   rendered), or finish writing Ch 11, the appendix and Part II first?
2. **Chapter 1 preview on GitHub.** Replace the older captions-only preview with the narrated version as soon as it
   is joined, or keep both for now?
3. **Length.** Chapter 9 has 29 scenes and will likely run well over an hour. Is a long chapter split into 30-minute
   parts still the right shape, or would you prefer separate videos per topic?
4. **Repository size.** At about 25–30 MB per narrated minute in parts, all of Part I may approach the 5 GB warning
   point. Start a second repository for Part II, or decide later?
5. **Chapter 11.** Is a "revision of the whole thesis" format for the closing chapter what you want?

---

## 5. How to restart (first steps)

1. **Bring back the Ch 1 render state** (only needed on a new computer):
   `cp -r /mnt/project-files/manim-theses/videos/render_progress/_work_PartI_Ch01_The_big_picture_1080p <render dir>/`
2. **Finish Chapter 1:**
   `python tools/render_chapter.py part1/ch01 --quality high --out <render dir> --jobs 3 --name PartI_Ch01_The_big_picture_1080p --resume`
   then split into parts (see `videos/README.md`), check each part is 30+ minutes and under 95 MB, and commit to
   `videos/`.
3. **Run the pending tests:** `tools/dry_run_scenes.sh` for `ch08_d.py S18_Example1`, all of `ch09_a`–`ch09_f`,
   and all of `ch10_a`–`ch10_e` (scene names are in each `SCENES` file). Fix any failure from `/tmp/dry_<Scene>.log`.
4. Then follow the order agreed on Monday (question 1).

**Known Manim/LaTeX pitfalls in this codebase:** the TeX template has no `cancel` package; `MathTex("")` fails; use an
ASCII minus inside `MathTex`; leave a space after a LaTeX command at the end of a string (`\quad `); pass
`ManimColor` values to `interpolate_color`; `stage_title` is a method.
