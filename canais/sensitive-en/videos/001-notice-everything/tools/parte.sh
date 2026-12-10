#!/usr/bin/env bash
# uso: tools/parte.sh N  (partes de 6000 quadros; Runpod; mudo; áudio junta-se no fim com tools/juntar.sh)
set -uo pipefail
cd "$(dirname "$0")/.."; N=$1; P=6000; A=$(( (N-1)*P )); B=$(( N*P-1 )); TOT=$(python3 -c "import json;print(json.load(open('src/timeline.json'))['durationInFrames'])")
[ $B -ge $TOT ] && B=$((TOT-1))
[ -s out/parte$N.mp4 ] && { echo "parte$N ja existe"; exit 0; }
mkdir -p logs out
export PATH=$HOME/.hermes/tools/node-26.12.1-linux-x64/bin:$PATH
export LIMIAR_MP4=${LIMIAR_MP4:-0.92} TMPDIR=$HOME/cache/tmp VIDEO=83 PROJETO=sensitive-en MUDO=1 REFS=$HOME/cache/tmp/s001-refs ENTRY=src/index.jsx
../../../../tools/render_runpod.sh . Video out/parte$N.mp4 $A-$B > logs/render_p$N.log 2>&1; echo "parte$N codigo $?"; tail -4 logs/render_p$N.log
