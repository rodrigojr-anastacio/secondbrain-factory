#!/usr/bin/env bash
# uso: tools/parte.sh N  (partes de 3600 quadros; Runpod; mudo)
set -uo pipefail
cd "$(dirname "$0")/.."; N=$1; A=$(( (N-1)*3600 )); B=$(( N*3600-1 )); TOT=$(python3 -c "import json;print(json.load(open('src/timeline.json'))['durationInFrames'])")
[ $B -ge $TOT ] && B=$((TOT-1))
[ -s out/parte$N.mp4 ] && { echo "parte$N ja existe"; exit 0; }
export LIMIAR_MP4=${LIMIAR_MP4:-0.92} TMPDIR=$HOME/cache/tmp VIDEO=80 PROJETO=come-again MUDO=1 REFS=$HOME/cache/tmp/c3-refs ENTRY=src/index.jsx
../../../../tools/render_runpod.sh . Video out/parte$N.mp4 $A-$B > logs/render_p$N.log 2>&1; echo "parte$N codigo $?"; tail -4 logs/render_p$N.log
