# Two offshore foundation theses, explained in Manim lectures

Long, animated lecture videos (one per chapter) for the guide *Two Offshore Foundation Theses, Fully Explained*:

- **Part I**: S. Suryasentana (2018), suction caissons and the oxCaisson design methods (Chapters 1-11 + appendix)
- **Part II**: Joseph (2018), jacket piles (Chapters 1-7 + appendices)

Every chapter covers every equation, table and figure of the thesis chapter, plus background teaching
(continuum mechanics, soil mechanics, finite elements, plasticity) wherever it is needed to follow the thesis.
The explanations are built around **"WHY?" cards**: a question appears, a think-timer runs so you can try to
answer, and then the reasoning is revealed step by step.

Each screen carries a small label saying whose statement it is:

| label | meaning |
|---|---|
| FROM THE THESIS | stated in the thesis |
| BACKGROUND | textbook material added to help you |
| DERIVATION | a derivation worked out here |
| ILLUSTRATION | made-up numbers to make an idea concrete |
| INTERPRETATION | our reading of what the thesis means |

## Status

| Chapter | Video (MP4 parts) | Lecture notes | Code |
|---|---|---|---|
| Part I, Ch 1: The big picture | [`videos/`](videos/README.md) (narrated 1080p version being rendered) | [`notes/PartI_Ch01.md`](notes/PartI_Ch01.md) | [`part1/ch01`](part1/ch01) |
| Part I, Ch 2: The Winkler model behind oxCaisson | scenes written and tested; 1080p render queued after Ch 1 | [`notes/PartI_Ch02.md`](notes/PartI_Ch02.md) | [`part1/ch02`](part1/ch02) |
| Part I, Ch 3: oxCaisson-LE in homogeneous soil | scenes written and tested; render queued | [`notes/PartI_Ch03.md`](notes/PartI_Ch03.md) | [`part1/ch03`](part1/ch03) |
| Part I, Ch 4: Soil whose stiffness changes with depth | scenes written and tested; render queued | [`notes/PartI_Ch04.md`](notes/PartI_Ch04.md) | [`part1/ch04`](part1/ch04) |
| Part I, Ch 5: Flexible skirts | scenes written and tested; render queued | [`notes/PartI_Ch05.md`](notes/PartI_Ch05.md) | [`part1/ch05`](part1/ch05) |
| Part I, Ch 6: Non-linear elastic soil (oxCaisson-NLE) | scenes written and tested; render queued | [`notes/PartI_Ch06.md`](notes/PartI_Ch06.md) | [`part1/ch06`](part1/ch06) |
| Part I, Ch 7: Failure envelopes (FEA vs FELA, skirts) | scenes written and tested; render queued | [`notes/PartI_Ch07.md`](notes/PartI_Ch07.md) | [`part1/ch07`](part1/ch07) |
| Part I, Ch 8: Convex, consistent envelope formulas | scenes written and tested; render queued | [`notes/PartI_Ch08.md`](notes/PartI_Ch08.md) | [`part1/ch08`](part1/ch08) |
| Part I, Ch 9: Clay yield surfaces and oxCaisson-LEPP | scenes written, tests running; render queued | [`notes/PartI_Ch09.md`](notes/PartI_Ch09.md) | [`part1/ch09`](part1/ch09) |
| Part I, Ch 10: Case study, sizing a caisson by optimisation | scenes written, tests running; render queued | [`notes/PartI_Ch10.md`](notes/PartI_Ch10.md) | [`part1/ch10`](part1/ch10) |
| Pause note, 11 Dec 2026 (status, themes, restart steps) | paused until planning | [`PAUSE_NOTE_2026-12-11.md`](PAUSE_NOTE_2026-12-11.md) | |
| everything else | in progress, chapter by chapter | | |

Finished videos are stored in [`videos/`](videos/README.md) as ordinary MP4 files of about 30 minutes
each (GitHub refuses single files over 100 MB, so a long lecture is cut into parts).

**Lecture notes** in [`notes/`](notes) follow each video section by section in full prose, and say
where every equation, figure, table and number comes from: the thesis equation/figure/table/section
number and the page of the guide (and the thesis page where the guide gives it). Material added to
help you (background, derivations, made-up examples) is labelled as such.

### Lecture style

Each section is taught like a university lecture: learning objectives, precise definitions on a card,
derivations written line by line on a chalkboard (`board()`), worked examples, "WHY?" questions with a
think timer, "Check your understanding" questions with the answer explained (`check()`), and a recap
of key points.

## Folder layout

```
common/lecture.py     the Lecture base scene that every scene inherits:
                      colours and fonts, captions, top header, source labels, WHY? cards,
                      the four guide boxes, section dividers, tables, and the lecture tools
                      objectives(), definition(), board() and check()
notes/                full-prose lecture notes with page citations, one file per chapter
videos/               the finished lectures as playable MP4 parts
common/voice.py       spoken narration: turns captions into speakable words (symbols, units)
common/narration.py   the voice engine (shared with the bridge-pier series): Kokoro TTS with a
                      voice blend, breath pauses between clauses, a pitch lift for a livelier
                      voice, and an audio cache
common/voice_settings.json   the voice ("Voice B": bf_alice 0.6 + af_bella 0.4, speed 1.12,
                      pitch +1.5 semitones). Edit this file to change the voice for every scene.
common/drawings.py    reusable drawings: springs, dashpots, caissons, sea and seabed,
                      turbines, monopiles, jackets, soil grains, arrows
partN/chXX/           one folder per chapter:
    chXX_a.py ...     scene files (each scene is one class, S00_..., S01_..., ...)
    SCENES            playing order ("file.py SceneName" per line)
    README.md         what each scene covers
    narration.md      the full narration with timestamps (written by the render tool)
tools/render_chapter.py   renders all scenes of a chapter, joins them, writes subtitles + narration.md
```

### How a scene is written

```python
class S04_EffectiveStress(Lecture):
    PART, CHAPTER, SECTION = "Part I", "Ch 1  The big picture", "Effective stress"

    def construct(self):
        self.tag("BACKGROUND")                       # source label, top right
        eq = Tex_(r"\sigma' = \sigma - u")
        self.say("Terzaghi's principle says ...",    # caption (+ voice), animations play with it
                 Write(eq))
        self.why("Why does upward flow weaken sand?",        # WHY? card with think timer
                 ["step 1 of the reasoning", "step 2 ..."])
        self.clear_stage()
```

`say()` is the heart of it: it shows the caption, speaks it (if a voice is on), plays any animations you
pass, and waits until both the reading time and the voice have finished. So if you change the words, the
timing adjusts itself on the next render.

## Setting up (once)

```bash
# system packages (Debian/Ubuntu): LaTeX, ffmpeg, pango for Manim
sudo apt install texlive-latex-extra texlive-fonts-extra texlive-science dvisvgm ffmpeg \
                 libpango1.0-dev libcairo2-dev pkg-config
# the Inter font is used for all text (install it, or change FONT in common/lecture.py)

python -m venv venv && . venv/bin/activate
pip install -r requirements.txt

# voice model for narration (about 350 MB), from the kokoro-onnx project's release page:
mkdir -p kokoro && cd kokoro
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd .. && export KOKORO_DIR=$PWD/kokoro
```

## Common jobs

All commands run from this `offshore-foundation-theses` folder.

**Preview one scene quickly (480p, captions only):**
```bash
LECTURE_VOICE=none manim -pql part1/ch01/ch01_a.py S03_Caisson
```

**Preview one scene with the voice:**
```bash
python tools/render_chapter.py part1/ch01 --only S03 --quality low --out videos
```

**Rebuild a whole chapter in 4K with narration (the final video):**
```bash
python tools/render_chapter.py part1/ch01 --quality 4k --out videos --jobs 4 --name PartI_Ch01_4K
# writes videos/PartI_Ch01_4K.mp4, videos/PartI_Ch01_4K.srt and part1/ch01/narration.md
```
`--quality` can be `low` (480p), `medium` (720p), `high` (1080p) or `4k` (2160p). A 4K chapter takes a few
hours on a 4-core machine; 1080p is much quicker for checking.

**Change the voice:** see "Narration voice" below; then re-run the chapter render.

**Edit a scene:** change the scene's `construct()` in `partN/chXX/*.py`, preview it with `--only`, then
rebuild the chapter. Shared looks (colours, fonts, caption box, card styles) live in `common/lecture.py`,
so a change there changes every scene in the series.

**Add a chapter:** make `partN/chXX/`, write scene classes that inherit `Lecture`, list them in `SCENES`,
add a README, and render with the tool.

## Narration voice

The narration is spoken by Kokoro, an offline text-to-speech model, with a cheerful British female voice
(deb's choice, "Voice A": `bf_lily`, `en-gb`, speed 1.0, with natural pauses; the same voice as the
bridge-pier series), and is also shown as on-screen captions and written to an `.srt` subtitle file.

Settings come from the command line of the render tool or from environment variables:

| setting | render tool flag | environment | meaning |
|---|---|---|---|
| voice | `--voice` | `LECTURE_VOICE` | Kokoro voice name (published videos: `bf_lily`); `none` = captions only |
| blend | `--blend` | `LECTURE_BLEND` | mix of voices, e.g. `bf_emma:0.6,bf_isabella:0.4` |
| language | `--lang` | `LECTURE_LANG` | `en-gb` for British pronunciation |
| speed | `--speed` | `LECTURE_SPEED` | 1.0 = normal; 1.1 = a bit quicker |
| pauses | | `LECTURE_PAUSE_CLAUSE`, `LECTURE_PAUSE_SENTENCE`, `LECTURE_PAUSE_QUESTION`, `LECTURE_PAUSE_TAIL` | silence (s) after a clause (0.28), a sentence (0.65), a question (0.85), each caption (0.35) |
| settings file | | `LECTURE_VOICE_SETTINGS` | a `voice_settings.json` with any of the keys of `DEFAULTS` in `common/voice.py` |
| model folder | | `KOKORO_DIR` | where `kokoro-v1.0.onnx` and `voices-v1.0.bin` are |
| cache | | `LECTURE_TTS_CACHE` | where spoken lines are cached (safe to delete) |

The defaults in `common/voice.py` are the voice used for the published videos.

If a formula or abbreviation is read out badly, add a rewrite to `PHRASES` or `SPELL` in `common/voice.py`
(for example `("Ku/Fu", "K u over F u")`). The caption on screen does not change; only what is spoken.
