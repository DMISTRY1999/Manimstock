# Two offshore foundation theses, explained in Manim lectures

Long, animated lecture videos (one per chapter) for the guide *Two Offshore Foundation Theses, Fully Explained*:

- **Part I**: J. Suryasentana (2018), suction caissons and the oxCaisson design methods (Chapters 1-11 + appendix)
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

| Chapter | Video length | Code |
|---|---|---|
| Part I, Ch 1: The big picture | ~91 min | [`part1/ch01`](part1/ch01) |
| everything else | to do (after review of Ch 1) | |

## Layout

```
common/lecture.py    the Lecture base scene: captions, headers, source labels, WHY? cards, boxes, tables
common/drawings.py   reusable drawings: springs, caissons, sea and seabed, turbines, jackets, grains
partN/chXX/          one folder per chapter: scene files, SCENES (playing order), README, narration.md
tools/render_chapter.py   renders every scene of a chapter, joins them, writes subtitles and narration
```

## Rendering

```bash
python -m venv venv && . venv/bin/activate
pip install -r requirements.txt          # needs LaTeX (texlive + extras), ffmpeg and pango installed
python tools/render_chapter.py part1/ch01 --quality 4k --out videos --jobs 4   # 3840x2160, 30 fps
# quick preview of one scene:
manim -pql part1/ch01/ch01_a.py S00_Intro
```

There is no voice-over. The narration is shown as on-screen captions, paced at about 2.6 words per second, and
is also written out with timestamps in each chapter's `narration.md` and as an `.srt` subtitle file.
