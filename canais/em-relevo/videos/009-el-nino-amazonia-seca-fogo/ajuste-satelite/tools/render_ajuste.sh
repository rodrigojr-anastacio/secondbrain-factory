#!/bin/bash
# Em Relevo 009 · ajuste satélite 03/12/2026: re-render do vídeo inteiro (mudo) no Runpod com o bundle novo e refs novas; áudio junto depois (shared/junta2: mix.wav + compressor/loudnorm).
cd ~/workspace/fabrica-youtube; V=$PWD/canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo
export PATH=$HOME/.hermes/tools/node-26.12.1-linux-x64/bin:$PATH TMPDIR=$HOME/cache/tmp GPUS='"NVIDIA GeForce RTX 3090","NVIDIA RTX A4000","NVIDIA RTX A5000","NVIDIA RTX A4500"'
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('$V/shared/cues9.json'))['duracao']*30))")
mkdir -p $V/work/refs-aj
VIDEO=74 PROJETO=em-relevo MUDO=1 BUNDLE=$HOME/cache/tmp/b9aj REFS=$V/work/refs-aj PROVAS="357 7388 10262 11662 13250 15363" BLOCO_S=60 tools/render_runpod.sh $V/remotion Video9 $V/out/mudo-aj.mp4 0-$((N-1)) > $V/logs/render_ajuste.log 2>&1
echo "codigo $?" >> $V/logs/render_ajuste.log
