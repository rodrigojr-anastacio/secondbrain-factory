#!/bin/bash
# Em Relevo 011: render no Runpod em 7 partes de 3.000 quadros (cada uma < 10 min) e junção com o áudio. Uso (raiz do repo): canais/.../shared/render_partes.sh [partes...]
cd ~/workspace/fabrica-youtube; V=$PWD/canais/em-relevo/videos/011-el-nino-nao-e-o-que-te-contaram
export PATH=$HOME/.hermes/tools/node-26.12.1-linux-x64/bin:$PATH TMPDIR=$HOME/cache/tmp GPUS='"NVIDIA GeForce RTX 3090","NVIDIA RTX A4000","NVIDIA RTX A5000","NVIDIA RTX A4500"'
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('$V/shared/cues11.json'))['duracao']*30))")
for i in ${@:-0 1 2 3 4 5 6}; do
  a=$((i*3000)); b=$((a+2999)); [ $b -ge $N ] && b=$((N-1))
  VIDEO=82 PROJETO=em-relevo MUDO=1 BUNDLE=$HOME/cache/tmp/b11 REFS=$V/work/refs PROVAS="$((a+900)) $([ $((a+2100)) -lt $b ] && echo $((a+2100)) || echo $((b-60)))" tools/render_runpod.sh $V/remotion Video11 $V/out/p$i.mp4 $a-$b > $V/logs/render_p$i.log 2>&1 || { echo "parte $i falhou"; tail -5 $V/logs/render_p$i.log; exit 1; }
  echo "parte $i ok"
done
