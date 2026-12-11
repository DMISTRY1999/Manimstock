# Lecture videos

One folder per chapter. Each video is a normal, playable MP4 in 1080p: download it and open it
in any video player. GitHub refuses files over 100 MB, so a long chapter is stored as a few
playable parts of at least 30 minutes each (`Ch02_part1.mp4`, `Ch02_part2.mp4`, ...). Watch
them in order.

Each folder also has the subtitles (`.srt` with the same name as the video; most players load
it automatically) and the full narration script (`_narration.md`). The written lecture notes,
with page references to the thesis, are in [`../notes/`](../notes/).

| Chapter | Files, in order | Length | Notes |
|---|---|---|---|
| 1 Introduction | `ch01/Ch01_part1.mp4`, `ch01/Ch01_part2.mp4` | 61.3 min (30.7 + 30.8) | lecture version, Voice B, 1080p |
| 2 Review of literature | `ch02/Ch02_part1.mp4`, `ch02/Ch02_part2.mp4`, `ch02/Ch02_part3.mp4` | 138.9 min | lecture version, Voice B, 1080p |
| 3 Damage identification | `ch03/Ch03_part1.mp4`, `ch03/Ch03_part2.mp4` | 69.3 min | lecture version, Voice B, 1080p |
| 4 Risk evaluation | `ch04/Ch04.mp4` | 46.3 min | lecture version, Voice B, 1080p |

How the files are made: `tools/render_chapter.sh` renders a chapter, and
`tools/package_video.py` fits it under the size limit (it keeps the picture untouched and only
re-encodes the narration audio, or cuts on key frames if a chapter is still too big).
