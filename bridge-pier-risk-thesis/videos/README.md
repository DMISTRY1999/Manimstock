# Lecture videos

Each chapter's MP4 is stored here in parts under 100 MB, because GitHub refuses larger files
in a repository. Join the parts back into one MP4, then check it against the SHA-256 below.

**Mac or Linux** (Terminal, inside the chapter's folder):

```
cat Bridge_Pier_Thesis_Chapter_1_Introduction.mp4.part* > Bridge_Pier_Thesis_Chapter_1_Introduction.mp4
shasum -a 256 Bridge_Pier_Thesis_Chapter_1_Introduction.mp4
```

**Windows** (Command Prompt, inside the chapter's folder):

```
copy /b Bridge_Pier_Thesis_Chapter_1_Introduction.mp4.part00+Bridge_Pier_Thesis_Chapter_1_Introduction.mp4.part01 Bridge_Pier_Thesis_Chapter_1_Introduction.mp4
certutil -hashfile Bridge_Pier_Thesis_Chapter_1_Introduction.mp4 SHA256
```

Each folder also has the subtitles (`.srt`, load it in your video player) and the full narration
script (`_narration.md`).

| Folder | Video | Length | Parts | SHA-256 of the joined MP4 |
|---|---|---|---|---|
| `ch01_1080p/` | Chapter 1, Introduction, 1080p (first voice; the 4K Voice B lecture version replaces it in `ch01_4k/`) | 55.7 min | 2 | `619496bb7fbf23707631c0dff6bd6eebd3db87490dc5e7e73014ad2c8b0ff68a` |

To split a new video the same way: `split -b 90M -d -a 2 video.mp4 video.mp4.part`.
