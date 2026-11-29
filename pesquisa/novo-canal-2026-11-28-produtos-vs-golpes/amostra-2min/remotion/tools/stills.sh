#!/usr/bin/env bash
# Stills de teste com UM navegador (tools/remotion_stills.cjs da fábrica). Bundle e saída bruta no $TMPDIR (nunca /tmp).
# Uso: tools/stills.sh [composição=Demo] [lista "nome quadro" = stills/quadros.txt]   → stills/<nome>.jpg
set -euo pipefail
cd "$(dirname "$0")/.."
COMP=${1:-Demo}; LISTA=${2:-stills/quadros.txt}
: "${TMPDIR:=$HOME/cache/tmp}"; export TMPDIR
FAB=/home/hermes/workspace/fabrica-youtube
B="$TMPDIR/pfs-bundle"; O="$TMPDIR/pfs-stills-$COMP"
rm -rf "$O"; mkdir -p "$O" stills
npx remotion bundle src/index.jsx --out-dir "$B" --log error >/dev/null
QS=$(awk '{print $2}' "$LISTA" | paste -sd,)
node "$FAB/tools/remotion_stills.cjs" . "$B" "$COMP" "$O" swangle 1 "$QS"
while read -r nome q; do
  [ -n "$nome" ] && ffmpeg -y -loglevel error -i "$O/$q.png" -q:v 3 "stills/$nome.jpg"
done < "$LISTA"
echo "ok: $(wc -l < "$LISTA") stills em stills/"
