#!/bin/bash
# roda as fichas em sequência; retomável (pula as com .txt). Uso: timeout 580 ./rodar-fichas.sh
cd "$(dirname "$0")"; export TMPDIR=$HOME/cache/tmp; PY=../../tools/.venv/bin/python
while read id rot; do
  [ -f fichas/$rot.txt ] && continue
  [ -f fichas/$rot-cortes.json ] || $PY ficha2.py media $id $rot --max-min 15 </dev/null >/dev/null 2>&1 || { echo "media falhou $id"; continue; }
  $PY ficha2.py trans $id $rot --orcamento 900 --max-min 15 </dev/null >/dev/null 2>&1 && $PY ficha2.py fim $id $rot </dev/null && echo "ok $rot"
done < lista-fichas.txt
