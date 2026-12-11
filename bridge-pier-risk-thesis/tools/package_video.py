"""Make a chapter video fit GitHub: every file under 95 MB, and every file a playable MP4.

GitHub refuses files over 100 MB in a repository. deb asked for playable parts of at least
30 minutes rather than byte chunks, so this script:

  1. keeps the video as one file if it is already under the limit;
  2. otherwise re-encodes only the audio (narration is speech, so 48 kb/s mono AAC is plenty)
     and copies the picture untouched; if that fits, it stays one file;
  3. otherwise cuts it into the fewest playable parts that fit (each at least 30 minutes
     where possible), cutting on key frames with stream copy, so the picture is not
     re-encoded;
  4. and only if a part is still too big, re-encodes that part's picture at the bitrate that
     fits.

Subtitles (.srt) are cut to match each part.

usage: python tools/package_video.py <in.mp4> <in.srt or -> <out_dir> <stem e.g. Ch01>
"""
from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

LIMIT = 95 * 1000 * 1000      # bytes; GitHub's hard limit is 100 MB
MIN_PART = 30 * 60            # seconds


def probe(p: Path) -> float:
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "json", str(p)])
    return float(json.loads(out)["format"]["duration"])


def run(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def srt_cut(srt: str, t0: float, t1: float) -> str:
    """Keep the cues between t0 and t1, shifted to start at zero."""
    def ts(s):
        h, m, r = s.split(":")
        sec, ms = r.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

    def fmt(t):
        t = max(0.0, t)
        h, r = divmod(t, 3600)
        m, s = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

    out, n = [], 1
    for block in re.split(r"\n\s*\n", srt.strip()):
        lines = block.splitlines()
        if len(lines) < 2 or "-->" not in lines[1]:
            continue
        a, b = [x.strip() for x in lines[1].split("-->")]
        a, b = ts(a), ts(b)
        if b <= t0 or a >= t1:
            continue
        out.append(f"{n}\n{fmt(a - t0)} --> {fmt(min(b, t1) - t0)}\n" + "\n".join(lines[2:]))
        n += 1
    return "\n\n".join(out) + "\n"


def main():
    src, srt_path, out_dir, stem = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4]
    out_dir.mkdir(parents=True, exist_ok=True)
    srt = Path(srt_path).read_text() if srt_path != "-" else None
    dur = probe(src)
    made = []

    one = out_dir / f"{stem}.mp4"
    if src.stat().st_size <= LIMIT:
        shutil.copy(src, one)
        made.append((one, 0.0, dur))
    else:
        light = out_dir / f"_{stem}_light.mp4"
        run("-i", src, "-c:v", "copy", "-c:a", "aac", "-b:a", "48k", "-ac", "1",
            "-movflags", "+faststart", light)
        if light.stat().st_size <= LIMIT:
            light.rename(one)
            made.append((one, 0.0, dur))
        else:
            size = light.stat().st_size
            n = math.ceil(size / (LIMIT * 0.97))
            while n > 1 and dur / n < MIN_PART and size / (n - 1) <= LIMIT:
                n -= 1
            cuts = [dur * k / n for k in range(n + 1)]
            for k in range(n):
                part = out_dir / f"{stem}_part{k + 1}.mp4"
                t0, t1 = cuts[k], cuts[k + 1]
                run("-ss", f"{t0:.3f}", "-i", light, "-t", f"{t1 - t0:.3f}", "-c", "copy",
                    "-avoid_negative_ts", "make_zero", "-movflags", "+faststart", part)
                if part.stat().st_size > LIMIT:   # last resort: re-encode the picture to fit
                    kbps = int(LIMIT * 0.95 * 8 / (t1 - t0) / 1000) - 48
                    tmp = part.with_suffix(".tmp.mp4")
                    run("-ss", f"{t0:.3f}", "-i", light, "-t", f"{t1 - t0:.3f}", "-c:v", "libx264",
                        "-preset", "slow", "-b:v", f"{kbps}k", "-maxrate", f"{2 * kbps}k",
                        "-bufsize", f"{4 * kbps}k", "-c:a", "copy", "-movflags", "+faststart", tmp)
                    tmp.replace(part)
                made.append((part, t0, t1))
            light.unlink()

    for f, t0, t1 in made:
        if srt:
            f.with_suffix(".srt").write_text(srt_cut(srt, t0, t1))
        print(f"{f.name}\t{f.stat().st_size / 1e6:.1f} MB\t{(t1 - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
