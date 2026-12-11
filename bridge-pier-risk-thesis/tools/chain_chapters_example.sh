#!/bin/bash
# Example only: the unattended chain used on 11 Dec 2026 (paths under /home/claude are that machine's). Not needed to render one chapter; see render_chapter.sh.
# Waits for Ch2 render, then for each chapter: package -> repo -> push; renders Ch3..Ch6 one at a time.
R=/home/claude/render; REPO=/home/claude/manimstock/bridge-pier-risk-thesis
scenes() { grep -o "^| C${1}S[0-9A-Za-z_]* | scenes_[a-z]" $REPO/$2/README.md | sed 's/^| \(C[^ ]*\) | \(scenes_[a-z]\)/\2:\1/' | awk '!seen[$0]++' | tr '\n' ' '; }
package() {  # n chdir title
  n=$1; NN=$(printf %02d $n); out=$R/out_ch$n; pkg=$R/pkg_ch$n
  mp4=$(ls $out/*.mp4 | head -1); srt=${mp4%.mp4}.srt; nar=${mp4%.mp4}_narration.md
  mkdir -p $pkg
  python3 $REPO/tools/package_video.py "$mp4" "$srt" $pkg Ch$NN > $pkg/pkg.log 2>&1 || { echo "PKG FAIL ch$n"; return 1; }
  mkdir -p $REPO/videos/ch$NN; cp $pkg/Ch$NN* $REPO/videos/ch$NN/; cp "$nar" $REPO/videos/ch$NN/Ch${NN}_narration.md
  mkdir -p /mnt/project-files/manim-theses/bridge-pier/videos; cp $pkg/Ch$NN*.mp4 /mnt/project-files/manim-theses/bridge-pier/videos/
  files=$(cd $pkg && ls Ch$NN*.mp4 | sed "s|^|\`ch$NN/|;s|$|\`|" | paste -sd, - | sed 's/,/, /g')
  mins=$(python3 -c "import json,subprocess;print(round(float(json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json','$mp4']))['format']['duration'])/60,1))")
  python3 - "$n" "$3" "$files" "$mins" <<'PY'
import sys,re
n,title,files,mins=sys.argv[1:]
p='/home/claude/manimstock/bridge-pier-risk-thesis/videos/README.md'; s=open(p).read()
row=f"| {n} {title} | {files} | {mins} min | lecture version, Voice B, 1080p |"
lines=s.split('\n'); idx=[i for i,l in enumerate(lines) if l.startswith('| ') and re.match(r'\| \d ',l)]
lines=[l for l in lines if not l.startswith(f'| {n} ')]
idx=[i for i,l in enumerate(lines) if re.match(r'\| \d ',l)]
lines.insert(idx[-1]+1, row); open(p,'w').write('\n'.join(lines))
PY
  /home/claude/tools/gitpush.sh "Bridge pier: Chapter $n lecture video (Voice B, 1080p) as playable parts" > $pkg/push.log 2>&1
  echo "PUSHED ch$n $(tail -1 $pkg/push.log) $mins min $(date +%T)"
}
render() {  # n chdir title
  S=$(scenes $1 $2)
  bash $REPO/tools/render_chapter.sh $2 $R/m_ch$1 $R/out_ch$1 "Bridge Pier Thesis Chapter $1 $3" $S > $R/ch$1_run.log 2>&1
  grep "BUILD rc=" $R/m_ch$1/build.log; tail -1 $R/m_ch$1/build.log
}
while ! grep -q "BUILD rc=" $R/m_ch2/build.log 2>/dev/null; do sleep 30; done
grep "BUILD rc=0" $R/m_ch2/build.log && package 2 ch02_literature "Review of literature"
for spec in "3|ch03_damage|Identification and Quantification of Structural Damage|Damage identification" "4|ch04_risk|Evaluation of Risk|Risk evaluation" "5|ch05_design|Category-wise Uniform Risk-Based Design|Uniform risk-based design" "6|ch06_summary|Summary and Concluding Remarks|Summary and conclusions"; do
  IFS='|' read n d t short <<< "$spec"
  echo "RENDER ch$n start $(date +%T)"
  render $n $d "$t"
  grep -q "BUILD rc=0" $R/m_ch$n/build.log && package $n $d "$short" || echo "SKIP package ch$n"
done
echo CHAIN_DONE
