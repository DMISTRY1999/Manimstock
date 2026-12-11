# Uniform risk-based earthquake-resistant design of single-column RC bridge piers

> **Paused 11 Dec 2026.** Chapters 1–4 videos and all notes are done; Chapters 5–6 videos are not rendered yet. See [PAUSE_NOTE_2026-12-11.md](PAUSE_NOTE_2026-12-11.md) for the full status and restart steps.

Manim lecture series, one long narrated video per chapter, built from the PhD thesis of
Trishit Chandra (IIT Madras, 2025): "Uniform Risk-Based Earthquake-Resistant Design of
Single-Column RC Bridge Piers involving Tri-directional Nonlinear Analysis".

| Chapter | Topic | Folder | Status |
|---|---|---|---|
| 1 | Introduction | `ch01_introduction/` | lecture video done: 61 min, Voice B, 1080p, in `videos/ch01/` ([notes](notes/Ch01.md)) |
| 2 | Review of literature | `ch02_literature/` | lecture video done: 139 min in 3 parts, Voice B, 1080p, in `videos/ch02/` ([notes](notes/Ch02.md)) |
| 3 | Identification and quantification of structural damage | `ch03_damage/` | lecture video done: 69 min in 2 parts, Voice B, 1080p, in `videos/ch03/` ([notes](notes/Ch03.md)) |
| 4 | Evaluation of risk | `ch04_risk/` | lecture video done: 46 min in 1 part, Voice B, 1080p, in `videos/ch04/` ([notes](notes/Ch04.md)) |
| 5 | Category-wise uniform risk-based design | `ch05_design/` | all 16 scenes written; narrated 1080p render with Voice B next ([notes](notes/Ch05.md)) |
| 6 | Summary and concluding remarks | `ch06_summary/` | all 12 scenes written and checked; narrated 1080p render with Voice B next ([notes](notes/Ch06.md)) |

Each chapter folder holds its Manim scenes, a README with a scene-by-scene table, and (after
the narrated render) the narration script and subtitles.

- **Videos:** finished 1080p MP4s are in [`videos/`](videos/README.md), one folder per chapter. A video
  under 95 MB is one file; a longer one is split into playable parts of at least 30 minutes
  (`Ch02_part1.mp4`, `Ch02_part2.mp4`, ...), each with its own `.srt` subtitles.
  `tools/package_video.py` does the packaging.
- **Notes:** written lecture notes with page-numbered citations to the thesis are in
  [`notes/`](notes/README.md).

## Layout

```
bridge-pier-risk-thesis/
  common/
    lecture.py           LectureScene base class: say()/sync() narration timing, section
                         titles, headlines, "but why?" cards (why), recaps, colours, helpers
    narration.py         the narration voice: engine registry, breath pauses, cache, liveliness
    voice_settings.json  voice name, speed, pitch and pause lengths
    structures.py        ground motions, spectra, tables, bridge sketches, lognormal helpers
    materials.py         steel and concrete laws, fibre moment-curvature, bilinear SDOF
    risk.py              Chapter 4: hazard function, spectra, scaling, lognormal fragility, risk integral
    design.py            Chapter 5: bands, the 15 piers, Eq 5.2 and its gradient, Tables 5.7 to 5.22, IRC Eq 5.8
  chNN_<name>/
    scenes_a.py ...      the chapter's scenes, in thesis order
    README.md            what each scene covers, and the exact build command
  tools/
    build_chapter.py     joins rendered scenes into one MP4 + merged .srt + narration script
    render_chapter.sh    renders a whole chapter at 1080p in two parallel streams, then builds it
    package_video.py     fits a finished video into GitHub-sized playable MP4 parts (<95 MB each)
    thesis_index.py      maps every thesis line to its printed page; finds equations/figures/tables
  notes/                 written lecture notes, one Markdown file per chapter, with page citations
  videos/                finished MP4s and subtitles, one folder per chapter
```

## Setup

Tested with Python 3.11 on Linux.

```
# system packages (Debian/Ubuntu)
sudo apt install ffmpeg libpango1.0-dev texlive-latex-base texlive-latex-extra \
  texlive-fonts-recommended texlive-science dvisvgm cm-super

# Python packages
python -m venv .venv && . .venv/bin/activate
pip install manim==0.22.1 scipy kokoro-onnx soundfile praat-parselmouth
```

The narration voice is Kokoro, which runs offline. Download `kokoro-v1.0.onnx` and
`voices-v1.0.bin` from the `model-files-v1.0` release of the `thewh1teagle/kokoro-onnx`
GitHub project into `/opt/kokoro`, or put them anywhere and set `KOKORO_DIR`.

## Render one scene

Silent, low resolution, fast (good for checking layout; no voice needed):

```
cd ch02_literature
LECTURE_SILENT=1 manim -ql scenes_f.py C2S16_DamageEvaluation
```

With narration at 1080p:

```
manim --resolution 1920,1080 --frame_rate 30 --media_dir ../media scenes_f.py C2S16_DamageEvaluation
```

Each narrated render also writes a `.srt` next to the MP4 and a narration log in
`media/narration/`, which `build_chapter.py` uses.

## Render in 4K

Use `--resolution 3840,2160 --frame_rate 30` instead. Manim then writes to the quality
folder `2160p30`. Expect several times the 1080p render time.

## Rebuild a whole chapter

Render every scene listed in the chapter README with the same `--media_dir`, then:

```
python ../tools/build_chapter.py ../media 2160p30 ../build "Chapter 2 Review of Literature" \
  scenes_a:C2S00_Opening scenes_a:C2S01_SevenAttributes ...   # every scene, in order
```

This writes `../build/Chapter_2_Review_of_Literature.mp4`, the matching `.srt`, and
`..._narration.md` (the full spoken text with start times). The exact command for each
chapter, with every scene, is in that chapter's README.

To change one scene: edit it, re-render that scene only, and run `build_chapter.py` again.
Narration audio is cached per sentence chunk, so only changed lines are spoken again.

## Change the voice or the narration engine

Current voice: **Voice B**, picked by deb on 11 Dec 2026, a blend of 0.6 `bf_alice` and 0.4 `af_bella`,
speed 1.12, lifted 1.5 semitones with a wider melody (x1.35).

## Lecture structure

Each chapter is taught as a university lecture: learning objectives at the start
(`self.objectives`), derivations written line by line on the board (`self.board`), worked examples
(`self.example_badge`), pause-and-think questions (`self.check`), "but why?" cards (`self.why`) and a
recap (`self.recap`).

## Change the voice (details)

Everything about the voice lives in `common/narration.py` and `common/voice_settings.json`.

- **Voice, speed, pitch, pauses:** edit `voice_settings.json`. `voice` is a Kokoro voice name
  (for example `bf_lily`, `bf_alice`, `bf_emma`) or a blend such as
  `{"bf_alice": 0.6, "af_bella": 0.4}`. `speed` is the speaking rate. `pitch_semitones` lifts
  the voice and `pitch_spread` widens its rise and fall (0 and 1 switch that processing off).
  The `pause_*` values are the silences after commas, sentences and questions, in seconds.
- **Quick override** without editing files: `LECTURE_VOICE=bf_emma LECTURE_SPEED=1.0 manim ...`.
- **Another engine** (for example a cloud text-to-speech service): write
  `synth(text, settings) -> (samples, sample_rate)` in `narration.py`, add it to the `ENGINES`
  dictionary, and set `"engine"` in `voice_settings.json` to its name. The scenes don't change.

A shared copy of the settings at `/mnt/project-files/manim-theses/voice/voice_settings.json`
(or the path in `LECTURE_VOICE_SETTINGS`) overrides the repository copy when it exists.

## Writing a new scene

Subclass `LectureScene` and write the lecture as a sequence of `self.say(...)` lines and
animations; `self.sync()` waits until the narration for the current line has finished.
`self.why(question, answers)` shows a "but why?" card, `self.recap(items, say_text)` a spoken recap, and
`self.section_title(number, title)` a section card (call `self.clear_all()` afterwards before
new content). See any scene in `ch02_literature/` for examples.
