#!/bin/bash
# Em Relevo 009: render no Runpod em 6 partes de 3.000 quadros (cada uma < 10 min) e junção com o áudio. Uso (raiz do repo): canais/.../shared/render_partes.sh [partes...]
cd ~/workspace/fabrica-youtube; V=$PWD/canais/em-relevo/videos/009-el-nino-amazonia-seca-fogo
export PATH=$HOME/.hermes/tools/node-26.12.1-linux-x64/bin:$PATH TMPDIR=$HOME/cache/tmp GPUS='"NVIDIA GeForce RTX 3090","NVIDIA RTX A4000","NVIDIA RTX A5000","NVIDIA RTX A4500"'
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('$V/shared/cues9.json'))['duracao']*30))")
for i in ${@:-0 1 2 3 4 5}; do
  a=$((i*3000)); b=$((a+2999)); [ $b -ge $N ] && b=$((N-1))
  VIDEO=74 PROJETO=em-relevo MUDO=1 BUNDLE=$HOME/cache/tmp/b9 REFS=$V/work/refs PROVAS="$((a+900)) $((a+2100))" tools/render_runpod.sh $V/remotion Video9 $V/out/p$i.mp4 $a-$b > $V/logs/render_p$i.log 2>&1 || { echo "parte $i falhou"; exit 1; }
  echo "parte $i ok"
done
