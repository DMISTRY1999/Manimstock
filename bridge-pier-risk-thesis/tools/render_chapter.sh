#!/bin/bash
# Render one chapter (default 1080p, 30 fps; RES=3840,2160 QUAL=2160p30 for 4K) with narration, in two parallel streams,
# then join the scenes into one MP4 with subtitles and a narration script.
# --no_latex_cleanup: the two streams share one Tex folder, and manim's cleanup deletes every
# non-SVG file there, which can break a formula the other stream is compiling at that moment.
#
# usage: tools/render_chapter.sh <chapter_dir> <media_dir> <out_dir> "<title>" file:Scene file:Scene ...
# e.g.   tools/render_chapter.sh ch01_introduction /tmp/m4k /tmp/out "Bridge Pier Thesis Chapter 1 Introduction" \
#            scenes_a:C1S00_Opening scenes_a:C1S01_EighteenLoads ...
# Resume: set SKIP_DONE=1 to skip scenes whose log in <media_dir> already says "Rendered <Scene>"
# (handy after the machine stops halfway through a chapter).
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
CH=$1; MEDIA=$2; OUT=$3; TITLE=$4; shift 4
MANIM=${MANIM:-/opt/mv/bin/manim}
PY=${PY:-/opt/mv/bin/python}
mkdir -p "$MEDIA" "$OUT"
items=("$@")
run_stream() {   # every other scene, so the two streams share the work
  local start=$1
  for ((i=start; i<${#items[@]}; i+=2)); do
    f=${items[$i]%%:*}; s=${items[$i]##*:}
    if [ "${SKIP_DONE:-0}" = 1 ] && grep -q "Rendered $s" "$MEDIA/log_$s.txt" 2>/dev/null; then
        echo "SKIP $s (already rendered)"; continue
    fi
    echo "START $s $(date +%T)"
    (cd "$ROOT" && $MANIM --resolution ${RES:-1920,1080} --frame_rate 30 --no_latex_cleanup --media_dir "$MEDIA" \
        "$CH/$f.py" "$s" > "$MEDIA/log_$s.txt" 2>&1)
    echo "END $s rc=$? $(date +%T)"
  done
}
run_stream 0 > "$MEDIA/stream0.log" 2>&1 &
run_stream 1 > "$MEDIA/stream1.log" 2>&1 &
wait
args=()
for it in "${items[@]}"; do args+=("$it"); done
(cd "$ROOT" && $PY tools/build_chapter.py "$MEDIA" ${QUAL:-1080p30} "$OUT" "$TITLE" "${args[@]}") > "$MEDIA/build.log" 2>&1
echo "BUILD rc=$?" >> "$MEDIA/build.log"
