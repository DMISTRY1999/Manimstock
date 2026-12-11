#!/usr/bin/env python3
"""Render one chapter's scenes, join them into one MP4, and export the narration script.

Usage (from the offshore-foundation-theses folder):
    python tools/render_chapter.py part1/ch01 --quality 4k --out /path/to/videos --jobs 3 \
        --voice bf_emma --lang en-gb --speed 1.0

    --voice none          captions only (no spoken narration), much faster
    --only S05 S06        render just these scenes (handy after editing one scene); no joining
    --quality low|medium|high|4k

Voice settings can also come from the environment (LECTURE_VOICE, LECTURE_BLEND, LECTURE_LANG,
LECTURE_SPEED, KOKORO_DIR); see common/voice.py.

The chapter folder must contain a SCENES file listing "module.py SceneName" lines in playing order.
Each scene renders in its own media folder (so parallel renders do not collide), the captions are
logged to a JSON-lines file via $LECTURE_LOG, and at the end:
  <out>/<name>.mp4      the full lecture
  <out>/<name>.srt      subtitles (one line per on-screen caption)
  <chapter>/narration.md  the full narration script with timestamps
"""
import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

QUAL = {"low": ["-ql"], "medium": ["-qm"],
        "high": ["--resolution", "1920,1080", "--frame_rate", "30"],
        "4k": ["--resolution", "3840,2160", "--frame_rate", "30"]}


def render(args, chap, work, module, scene):
    log = work / f"{scene}.jsonl"
    media = work / f"media_{scene}"
    if args.resume and log.exists() and media.exists():
        # a finished scene: Manim writes the full scene MP4 only after all partial movies are joined
        done = [p for p in media.rglob(f"{scene}*.mp4") if "partial" not in str(p)]
        if done:
            mp4 = next((p for p in done if p.stem.endswith("_a")), done[0])
            print("kept", scene, flush=True)
            return (mp4 if has_audio(mp4) else _add_silence(mp4)), log
    if log.exists():
        log.unlink()
    env = dict(os.environ, LECTURE_LOG=str(log))
    cmd = [sys.executable, "-m", "manim", *QUAL[args.quality], "--media_dir", str(media),
           "--disable_caching", str(chap / module), scene]
    with open(work / f"{scene}.log", "w") as f:
        r = subprocess.run(cmd, env=env, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode:
        raise SystemExit(f"{scene} failed, see {work / (scene + '.log')}")
    mp4 = next(p for p in media.rglob(f"{scene}.mp4") if "partial" not in str(p))
    if not has_audio(mp4):                     # keep every part with an audio track so joining works
        mp4 = _add_silence(mp4)
    print("rendered", scene, flush=True)
    return mp4, log


def _add_silence(mp4):
    fixed = mp4.with_name(f"{mp4.stem}_a.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest",
                    str(fixed)], check=True)
    return fixed


def has_audio(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                          "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout
    return bool(out.strip())


def duration(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout
    return float(out.strip())


def ts(t, srt=True):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",") if srt else f"{int(h):d}:{int(m):02d}:{int(s):02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter")
    ap.add_argument("--quality", default="high", choices=QUAL)
    ap.add_argument("--out", default="videos")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--name", default=None)
    ap.add_argument("--voice", default=None, help="Kokoro voice, e.g. bf_emma; 'none' = captions only")
    ap.add_argument("--blend", default=None, help="voice blend, e.g. bf_emma:0.6,bf_isabella:0.4")
    ap.add_argument("--lang", default=None, help="Kokoro language code, e.g. en-gb")
    ap.add_argument("--speed", default=None, help="speaking speed, 1.0 = normal")
    ap.add_argument("--resume", action="store_true",
                    help="keep scenes that already finished in the work folder (after an interrupted run)")
    ap.add_argument("--only", nargs="*", default=None, help="render only these scenes (prefix match)")
    args = ap.parse_args()
    for opt, env in (("voice", "LECTURE_VOICE"), ("blend", "LECTURE_BLEND"), ("lang", "LECTURE_LANG"),
                     ("speed", "LECTURE_SPEED")):
        if getattr(args, opt) is not None:
            os.environ[env] = getattr(args, opt)
    chap = Path(args.chapter).resolve()
    name = args.name or chap.parent.name + "_" + chap.name
    work = Path(args.out).resolve() / f"_work_{name}"
    work.mkdir(parents=True, exist_ok=True)
    scenes = [l.split() for l in (chap / "SCENES").read_text().splitlines() if l.strip() and not l.startswith("#")]
    if args.only:
        scenes = [ms for ms in scenes if any(ms[1].startswith(o) for o in args.only)]
    with ThreadPoolExecutor(args.jobs) as ex:
        results = list(ex.map(lambda ms: render(args, chap, work, *ms), scenes))
    if args.only:
        for mp4, _ in results:
            print("scene video:", mp4)
        return
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{mp4}'\n" for mp4, _ in results))
    final = Path(args.out).resolve() / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final)], check=True)
    # narration + subtitles
    offset, n, srt, md = 0.0, 1, [], [f"# Narration script: {name}\n",
                                       "Timestamps are positions in the joined video. These are the same words "
                                       "that appear as on-screen captions.\n"]
    for (mp4, log), (_, scene) in zip(results, scenes):
        d = duration(mp4)
        ev = [json.loads(l) for l in log.read_text().splitlines() if l.strip()] if log.exists() else []
        md.append(f"\n## {scene}  ({ts(offset, False)})\n")
        for e in ev:
            if e["kind"] == "section":
                md.append(f"\n**{e['text']}**\n")
            elif e["kind"] in ("say", "why"):
                md.append(f"- `{ts(offset + e['t'], False)}` {e['text']}")
        # subtitles: one per caption chunk ("cap"); older logs without chunks fall back to "say"
        subs = [e for e in ev if e["kind"] in ("cap", "section")]
        if not any(e["kind"] == "cap" for e in subs):
            subs = [e for e in ev if e["kind"] != "why"]
        for i, e in enumerate(subs):
            start = offset + e["t"]
            end = offset + (subs[i + 1]["t"] if i + 1 < len(subs) else d)
            srt.append(f"{n}\n{ts(start)} --> {ts(max(end - 0.05, start + 0.5))}\n{e['text']}\n")
            n += 1
        offset += d
    (Path(args.out).resolve() / f"{name}.srt").write_text("\n".join(srt))
    (chap / "narration.md").write_text("\n".join(md) + "\n")
    print(f"done: {final}  ({offset / 60:.1f} min)")


if __name__ == "__main__":
    main()
