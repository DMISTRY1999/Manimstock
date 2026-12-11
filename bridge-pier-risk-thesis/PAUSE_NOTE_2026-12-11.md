# Pause note, 11 December 2026: bridge pier thesis lecture series

Work was paused at deb's request on 11 Dec 2026, to restart on Monday after planning.
This note is a full preview of the project: what it is, what is finished, what is half done
and exactly where, the main ideas taught so far, open questions, and the first step to restart.

---

## 1. The project in brief

**Source.** Trishit Chandra (2025), *Uniform Risk-Based Earthquake-Resistant Design of
Single-Column RC Bridge Piers involving Tri-directional Nonlinear Analysis*, PhD thesis,
IIT Madras (roll CE21D015). Six chapters, 214 pages before the references.
A text copy is in the project folder: `/mnt/project-files/manim-theses/CE21D015_PhDThesis.txt`.

**What deb asked for.**
- One very detailed Manim lecture video per chapter, 45 min or more, covering every
  formula, table, figure and theory note, with the "why" and "how", in a university-lecture
  style (objectives, board derivations, worked examples, recap) that keeps the viewer hooked.
- Narration in **Voice B**: an energetic, soft British young female voice, with natural pauses.
- **1080p MP4** videos kept **in this GitHub repo**, split into playable parts of
  **at least about 30 min**, each **under 95 MB** (GitHub's file limit is 100 MB).
- All code kept in GitHub, well commented, so deb can change and re-render later.
- **Lecture notes** in Markdown for every chapter: full prose (not just equations), with the
  page, equation, figure and table number for everything taken from the thesis; own words,
  short quotes only; added material marked "Added explanation" or "Added example"; a
  reference list at the end.

**Where things live.**

| What | Where |
|---|---|
| Scene code, tools, notes, videos | GitHub `DMISTRY1999/Manimstock`, folder `bridge-pier-risk-thesis/` |
| Copies of the videos | `/mnt/project-files/manim-theses/bridge-pier/videos/` |
| Copies of subtitles and narration scripts | `/mnt/project-files/manim-theses/bridge-pier/subtitles/` and `narration/` |
| Per-scene narration timing and render logs | `/mnt/project-files/manim-theses/bridge-pier/render_state/ch1` to `ch4` |
| Voice settings | `common/voice_settings.json` (also `/mnt/project-files/manim-theses/voice/voice_settings.json`) |
| Working notes of the session | `/mnt/project-files/.task-notes/cmsg_01CasoXHA6iLQbmRJ2wt4P9cXTRvtSkFSB1C7RRnU1Yp9h/working-notes.md` |

The other series in the same repo (`offshore-foundation-theses/`) has its own pause note and
was not touched by this work.

---

## 2. Status at the pause

| Chapter | Scenes | Notes | Video | Where |
|---|---|---|---|---|
| 1 Introduction (pp. 1–10) | 13, done | `notes/Ch01.md` | **Done**: 61.3 min, 2 parts (52.5 + 47.8 MB) | `videos/ch01/` |
| 2 Review of literature (pp. 11–80) | 19, done | `notes/Ch02.md` | **Done**: 138.9 min, 3 parts (72.3 + 72.7 + 78.7 MB) | `videos/ch02/` |
| 3 Damage identification and quantification (pp. 81–128) | 14, done | `notes/Ch03.md` | **Done**: 69.3 min, 2 parts (51.5 + 60.2 MB) | `videos/ch03/` |
| 4 Evaluation of risk (pp. 129–172) | 14, done | `notes/Ch04.md` | **Done**: 46.3 min, 1 part (78.1 MB) | `videos/ch04/` |
| 5 Category-wise uniform risk-based design (pp. 173–207) | 16, written and dry-run tested | `notes/Ch05.md` | **Not rendered** (paused before it started) | `ch05_design/` |
| 6 Summary and concluding remarks (pp. 209–214) | 12, written and dry-run tested | `notes/Ch06.md` | **Not rendered** | `ch06_summary/` |

Every video folder also has a `.srt` subtitle file per part and a `ChNN_narration.md`
(the full spoken script with timings). `videos/README.md` lists the parts.

**Checks done on the finished videos.** Each is 1920×1080 H.264 with AAC 48 kHz mono
audio; a mid-video frame was inspected; mean volume about −22 dB (narration present);
parts were confirmed on GitHub through the API after each push.

**Half-done work.** None in the repo. The Chapter 5 render had not started when the work
was paused; nothing for Chapter 5 or 6 exists in temporary folders that is not regenerable.
All 56 scenes of Chapters 3 to 6 passed a silent dry run (`manim --dry_run`) on 11 Dec.

**Last commits (bridge pier).**
- `07ed611` Chapter 4 lecture video (Voice B, 1080p, 46 min)
- `215233b` Chapter 3 video listed in README; resume option for `render_chapter.sh`
- `5a83884` Chapter 3 lecture video as playable parts
- the pause-note commit that adds this file.

---

## 3. How the code works

- `common/lecture.py`: `LectureScene`, the base class every scene uses. A scene calls
  `self.say("...")` with narration text; the voice is generated (Kokoro TTS, offline),
  the animation waits for the audio, and a subtitle line is written. `LECTURE_SILENT=1`
  skips the voice for quick tests.
- `common/narration.py` + `voice_settings.json`: Voice B is the Kokoro blend
  `bf_alice` 0.6 + `af_bella` 0.4, `en-gb`, speed 1.12, pitch +1.5, with pauses at
  punctuation. Change the voice by editing the JSON only.
- `common/materials.py`, `damage.py`, `risk.py`, `design.py`, `structures.py`: the
  thesis's maths in Python (material laws, damage states, fragility and risk integral, the
  Eq. 5.2 empirical model and its gradient). Scenes compute numbers live from these, so a
  correction in one place flows to every scene.
- `chNN_*/scenes_a.py`, `scenes_b.py`, `scenes_c.py`: the scenes. Each chapter's
  `README.md` has a table of scenes, the thesis content each covers, and the background
  taught.
- `tools/render_chapter.sh`: renders a list of scenes in two parallel streams, then
  `tools/build_chapter.py` joins them into one MP4 with an SRT and a narration script.
  `SKIP_DONE=1` resumes a chapter after an interruption.
- `tools/package_video.py`: re-encodes the audio and, if the file is over 95 MB, cuts it
  on keyframes into parts of at least 30 min.
- `tools/chain_chapters_example.sh`, `chain_resume_example.sh`: the unattended chain
  used on 11 Dec (example only; paths are that machine's).
- `README.md` (this folder) has the full setup (apt packages, `pip install manim==0.22.1 …`,
  Kokoro model files) and re-render instructions.

---

## 4. What the lectures teach: themes, equations, concepts and logic

### Chapter 1: Introduction (video done)
- Of 18 design loads, the earthquake is the only **displacement** load that is also
  **dynamic, random and non-stationary** (pp. 1–4). Aleatory vs epistemic uncertainty.
- Because it imposes displacement, a structure may yield without collapsing: the basis of
  **damage-permitted, no-collapse** and reduced-force design (pp. 5–6, Figs 1.3–1.4).
- In a single-column bridge the **pier is the fuse** (p. 7). Collapse-proof design is
  impossible, so the right measure is the **probability of collapse**, i.e. risk (pp. 7–8).
- **Risk-targeted** design gives uneven risk; this thesis aims at **uniform risk within each
  bridge category**, between a target lower bound and an acceptable upper bound, using
  tri-directional nonlinear response history analysis (**Tri-NRHA**) (pp. 8–9).

### Chapter 2: Review of literature (video done)
- Design as a closed loop: hazard → linear analysis → design → nonlinear check → revise (p. 11).
- Evolution: stiffness → strength → capacity → displacement → energy → performance-based →
  risk-based design (pp. 13–16).
- Lessons from past earthquakes: seat width, restrainers, lap splices, curtailment, ties in the
  hinge, pile detailing, liquefaction (pp. 17–26).
- Six regions' standards: uniform **hazard** is not uniform **risk** (Table 2.7, pp. 26–31).
- Hazard: DEHA vs PEHA; the hazard curve by total probability (Eq. 2.5, p. 37); India's draft
  2,475-year PGA map and scaling to other return periods (Eqs. 2.6–2.8, pp. 44–45).
- Performance evaluation: plastic hinge length, fibre sections, material laws (Mander for
  confined concrete, which overestimates ultimate strain), NSA vs NRHA (pp. 45–68).
- Risk: return period to probability, $p = 1-(1-1/T_R)^{T_D} \approx 1-\exp(-T_D/T_R)$ (Eq. 2.10, p. 68);
  fragility × hazard (Eq. 2.11, p. 73); cloud vs stripe analysis; **MSA with binomial
  maximum likelihood** preferred (pp. 70–76).
- Gaps and objectives: tune axial load ratio and steel ratios by zone and category (p. 78).

### Chapter 3: Identifying and quantifying damage (video done)
- Damage is defined by **strain**, in six states: cracking, yielding, spalling, buckling,
  crushing, fracture.
- Five material laws, fine-tuned to work together: Ramberg-Osgood steel in tension;
  bar buckling (Papia-Russo-Zingone) and post-buckling (Dhakal-Maekawa with $f_b$);
  Reinhardt concrete in tension; Carreira-Chu cover concrete; Mander-Priestley-Park core
  concrete (pp. 83–94). Thresholds Eqs. 3.11–3.15, fracture strain 0.05 (Table 3.1).
- Plastic hinge length $L_p = (0.042 + 0.072\,P/P_c)H + 0.298\,d + 6.407\,\phi_L$ (Eq. 3.16).
- The **damage envelope**: from Uni-NSA in every direction, the top displacement at which each
  damage state is reached; the Tri-NRHA displacement path is read against it (pp. 103–107).
  Its shape changes with axial load, so the **order** of damage is not fixed.
- Damage values 1, 3, 6, 12, 14, 21 give a unique **UDIN** for each of **18 scenarios**;
  **64 damage sequences (DSN)**; the **QDI** turns a UDIN into words (pp. 107–110).
- New **damage index** (Eq. 3.18, p. 110): integer part = scenario, decimal part = how far
  between the previous and next envelope; $DI \ge 25$ is collapse.
- Verified on four shake-table piers; Park-Ang (Eq. 3.19) shown to be ambiguous where the
  new index is not; use in performance-based design (Fig 3.21, Table 3.7).

### Chapter 4: Evaluation of risk (video done)
- **Risk integral** (Eq. 4.1):
  $P(DS\ge ds;L)=\int_0^\infty P(DS\ge ds\mid im)\,\left|d\lambda(IM\ge im;L)/d\,im\right|\,d\,im$.
- **Hazard** from the draft Indian Standard (Eq. 4.2):
  $\lambda = 1-\exp[-(T_D/2475)(im/im_{2475})^{-1/k}]$, $k$ = 0.42 or 0.26 by zone.
- Study pier (Table 4.1); natural periods Eqs. 4.3–4.5, with
  $E_c = 22000\,((f_{ck}+10)/12.5)^{0.3}$ and vertical period about 0.042 s.
- **16 scaling methods** for three-component records (Eqs. 4.6–4.21): 3 strategies ×
  Minimum/Summation/Average × with or without the vertical, one scale factor for all three.
- **1,920 Tri-NRHA runs** judged by lognormal median and dispersion, sufficiency and
  efficiency (Eqs. 4.22–4.26). All methods are sufficient; **3Cb** is the best single choice;
  leave the vertical out of the scale factor; the Target Displacement Method underestimates drift.
- **Fragility** by MSA + binomial MLE (Eqs. 4.27–4.28): 240 records over 6 levels.
- **Efficient IM** (Eqs. 4.29–4.31): PGA for short-period piers, $SA_{avg}$ around
  2–3 × $T_1$ for longer ones, cut-off $5T_1$; record-to-record $\beta$ for collapse
  0.2–0.4 (mean 0.26).

### Chapter 5: Category-wise uniform risk-based design (notes and scenes done, video not yet)
- Risk stated as **50-year probability of collapse**; each category gets a band
  $R_{co,T} \le R_{co,pier} \le R_{co,MA}$: 0.75/0.38 % Normal, 0.28/0.14 % Important,
  0.08/0.04 % Critical (Section 5.3).
- Three design knobs: **axial stress ratio** $\eta_P = W/(f_{ck}A_g)$, **longitudinal**
  $\rho_L$, **transverse** $\rho_T$ steel ratios. 8-step loop (Fig 5.1) with risk by Eq. 5.1.
- 15 code-designed piers: only 1 inside its band; 11 too risky, 3 over-designed (Table 5.4).
- 64-pier parametric study (1,22,820 analyses) → **empirical model** (Eq. 5.2)
  $R = A\exp(B\rho_L\rho_T + C\rho_L + D\rho_T + E)$ (ρ and R in %, Table 5.6).
- Normalised **gradient / steepest descent** (Eqs. 5.3–5.7) says which steel to change and
  by how much: the N-VI pier goes from 1.06 % to 0.40 % in one revision.
- **Prescriptive** charts and minimum-$\rho_T$ tables (Tables 5.7–5.22) start a design inside
  the band (N-VI: 0.73 % with no iteration). Axial stress ratio is the strongest lever.
- IRC's minimum ties (Eq. 5.8) are too high in low zones and too low in high zones (Section 5.4).

### Chapter 6: Summary and concluding remarks (notes and scenes done, video not yet)
- Summary, conclusions, recommendations, limitations and future research (pp. 209–214),
  each tied back to the chapter where it was shown; a "thesis in one picture" table.

### Things in the thesis that do not add up (flagged in the notes, not "fixed")
- Ch 4: Eq. 4.10 is missing a ½; Tables 4.9–4.11 label EN records as "EF"; Table 4.15
  far-fault 4,975-yr combined value printed 1.3818, recomputes to 1.3754; the printed
  $\alpha_s$ form is garbled.
- Ch 5: sensitivities recompute to 0.38/0.54 (printed 0.24/0.49); RF 3.33 (printed 3.25);
  Important zone V 0.91 % in text vs 0.94 % in Table 5.4 (scenes use the table); R² CoV 0.20
  vs 0.19; Table 5.10 rows P = 0.10 and 0.15 look swapped; Tables 5.14 and 5.18 turn over
  near ρL ≈ 3.9; tables match 0.85 × $R_{MA}$.
- Ch 6: 6.3(2)(a) recommends 0.02–0.05 for zones V–VI, while 5.5(3) gives 0.05–0.10 for
  Normal and 0.02–0.05 for Important and Critical.

---

## 5. Open questions for deb (for Monday's planning)

1. Chapter 4's video is 46 min in a single 78 MB file (under 95 MB, so no split). Is that fine,
   or should every chapter be split the same way?
2. Chapter 6 covers only six thesis pages. Its 12 scenes recap the whole thesis; the finished
   length is likely under 45 min. Is a shorter Chapter 6 acceptable, or should it be expanded?
3. 4K: the earlier ask for 4K was replaced by "1080p is perfect". Should 4K versions be made
   later, kept outside GitHub?
4. Should the thesis inconsistencies in section 4 be raised with the author, or only stay
   flagged in the notes?
5. Order on Monday: finish Chapters 5 and 6 first, or review Chapters 1–4 first?

---

## 6. First step to restart

The cloud machine used on 11 Dec is temporary. On any machine:

1. Clone the repo and follow **Setup** in `bridge-pier-risk-thesis/README.md`
   (ffmpeg, LaTeX, `manim==0.22.1`, Kokoro model files).
2. Quick check (silent, low quality):
   `LECTURE_SILENT=1 manim -ql ch05_design/scenes_a.py C5S00_Opening`
3. Render Chapter 5 (scene list = the table in `ch05_design/README.md`, in order):

   ```
   bash tools/render_chapter.sh ch05_design /tmp/m_ch5 /tmp/out_ch5 \
     "Bridge Pier Thesis Chapter 5 Category-wise Uniform Risk-Based Design" \
     scenes_a:C5S00_Opening scenes_a:C5S01_RiskBounds scenes_a:C5S02_DesignKnobs \
     scenes_a:C5S03_Procedure scenes_a:C5S04_RiskEquation scenes_a:C5S05_FifteenPiers \
     scenes_b:C5S06_Verdict scenes_b:C5S07_WorkedExample scenes_b:C5S08_Parametric \
     scenes_b:C5S09_EmpiricalModel scenes_b:C5S10_Gradient scenes_c:C5S11_SteepestDescent \
     scenes_c:C5S12_Prescriptive scenes_c:C5S13_Recommendations scenes_c:C5S14_IRCCheck \
     scenes_c:C5S15_Conclusions
   ```
   Success = `BUILD rc=0` at the end of `/tmp/m_ch5/build.log`. If interrupted, rerun the
   same command with `SKIP_DONE=1` in front.
4. Package and copy:
   `python3 tools/package_video.py /tmp/out_ch5/<file>.mp4 /tmp/out_ch5/<file>.srt /tmp/pkg_ch5 Ch05`,
   then copy `/tmp/pkg_ch5/Ch05*` and the narration `.md` into `videos/ch05/`, add a row to
   `videos/README.md`, update the Chapter 5 row in this folder's `README.md`, commit and push.
5. Repeat for Chapter 6 (`ch06_summary`, scenes C6S00 to C6S11 from its README).

Rendering one chapter took about 30–60 min on a 4-CPU machine at 1080p.
