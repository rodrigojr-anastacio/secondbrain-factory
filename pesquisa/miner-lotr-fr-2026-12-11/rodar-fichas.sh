#!/bin/bash
# roda as fichas em sequência; retomável. Uso: ./rodar-fichas.sh [orcamento_total_s]
cd "$(dirname "$0")"; export TMPDIR=$HOME/cache/tmp; PY=../../tools/.venv/bin/python; T0=$(date +%s); LIM=${1:-540}
while read id _ rot lang; do
  [ -z "$id" ] && continue
  [ -f fichas/$rot.txt ] && continue
  [ $(( $(date +%s) - T0 )) -gt $LIM ] && { echo "tempo"; exit 3; }
  [ -f fichas/$rot-cortes.json ] || timeout 400 $PY ficha2.py media $id $rot --max-min 15 </dev/null >/dev/null 2>&1 || { echo "media falhou $id"; continue; }
  REST=$(( LIM - ($(date +%s) - T0) )); [ $REST -lt 60 ] && { echo tempo; exit 3; }
  $PY ficha2.py trans $id $rot --orcamento $REST --max-min 15 --lang $lang </dev/null >/dev/null 2>&1 && $PY ficha2.py fim $id $rot </dev/null && echo "ok $rot" || { echo "parcial $rot"; exit 3; }
done < lista-fichas.txt
echo fim; exit 0
