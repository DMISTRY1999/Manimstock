"""Join a chapter's rendered scenes into one MP4 with merged subtitles, and write the
narration script from the narration logs that LectureScene saves.

usage: python build_chapter.py <media_dir> <quality_dir e.g. 1080p30> <out_dir> <title> file:Scene ...
"""
import json
import re
import subprocess
import sys
from pathlib import Path


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode().strip())


def ts(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def parse_ts(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def main():
    media, qual, out, title = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4]
    items = [a.split(":") for a in sys.argv[5:]]
    out.mkdir(parents=True, exist_ok=True)
    stem = out / re.sub(r"[^A-Za-z0-9]+", "_", title).strip("_")
    lst, srt, md = [], [], [f"# {title}: narration script\n"]
    t0, n = 0.0, 1
    for f, scene in items:
        mp4 = media / "videos" / f / qual / f"{scene}.mp4"
        lst.append(f"file '{mp4}'")
        sp = mp4.with_suffix(".srt")
        if sp.exists():
            for block in sp.read_text().strip().split("\n\n"):
                lines = block.splitlines()
                if len(lines) < 3:
                    continue
                a, b = [parse_ts(x.strip()) for x in lines[1].split("-->")]
                srt.append(f"{n}\n{ts(a + t0)} --> {ts(b + t0)}\n" + "\n".join(lines[2:]))
                n += 1
        log = media / "narration" / f"{scene}.json"
        md.append(f"\n## {scene}  (starts at {ts(t0)[:8]})\n")
        if log.exists():
            md += [p + "\n" for p in json.loads(log.read_text())]
        t0 += dur(mp4)
    (out / "concat.txt").write_text("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(out / "concat.txt"),
                    "-c", "copy", "-movflags", "+faststart", str(stem) + ".mp4"], check=True)
    Path(str(stem) + ".srt").write_text("\n\n".join(srt) + "\n")
    Path(str(stem) + "_narration.md").write_text("\n".join(md))
    print(f"{stem}.mp4  total {t0/60:.1f} min, {n-1} subtitles")


if __name__ == "__main__":
    main()
