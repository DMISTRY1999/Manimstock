#!/bin/bash
# Quick test of scenes without rendering video or voice (Manim --dry_run, low quality, no TTS).
# usage: OUT=results.txt tools/dry_run_scenes.sh part1/ch10/ch10_a.py S00_Intro S01_DesignLoop ...
# Runs two scenes at a time; writes "OK Scene" / "FAIL Scene" lines then ALLDONE to $OUT.
# A failing scene's full log is in /tmp/dry_<Scene>.log. Set MANIM=path/to/manim if it is not on PATH.
OUT=${OUT:-dry_run_results.txt}
MANIM=${MANIM:-manim}
WORK=${WORK:-/tmp/manim_dry}
f=$(realpath "$1"); shift
OUT=$(realpath -m "$OUT")
cd "$(dirname "$f")"
for s in "$@"; do
  ( LECTURE_VOICE=none timeout 1500 "$MANIM" --dry_run -ql --media_dir "$WORK/dm_$s" "$(basename "$f")" "$s" \
      > "/tmp/dry_$s.log" 2>&1 && echo "OK $s" || echo "FAIL $s" ) >> "$OUT" &
  while [ "$(jobs -r | wc -l)" -ge 2 ]; do sleep 2; done
done
wait; echo ALLDONE >> "$OUT"
