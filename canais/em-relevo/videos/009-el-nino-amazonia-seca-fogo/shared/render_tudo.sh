#!/bin/bash
# Em Relevo 009: render do vídeo inteiro (mudo) numa única passagem no Runpod; áudio junto por junta2.sh. Uso (raiz do repo): canais/.../shared/render_tudo.sh
cd ~/workspace/fabrica-youtube; V=$PWD/canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo
export PATH=$HOME/.hermes/tools/node-26.12.1-linux-x64/bin:$PATH TMPDIR=$HOME/cache/tmp GPUS='"NVIDIA GeForce RTX 3090","NVIDIA RTX A4000","NVIDIA RTX A5000","NVIDIA RTX A4500"'
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('$V/shared/cues9.json'))['duracao']*30))")
VIDEO=74 PROJETO=em-relevo MUDO=1 BUNDLE=$HOME/cache/tmp/b9 REFS=$V/work/refs PROVAS="900 3000 6000 9000 12000 15000" BLOCO_S=60 tools/render_runpod.sh $V/remotion Video9 $V/out/mudo.mp4 0-$((N-1)) > $V/logs/render_tudo.log 2>&1
echo "codigo $?" >> $V/logs/render_tudo.log
