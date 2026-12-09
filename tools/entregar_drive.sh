#!/usr/bin/env bash
# Uso: tools/entregar_drive.sh <canal_slug> <pasta_do_video | identidade>
#   ex.: tools/entregar_drive.sh dossie-es 001-cia   (sobe canais/dossie-es/videos/001-cia/entrega/)
#        tools/entregar_drive.sh dossie-es identidade (sobe canais/dossie-es/identidade/)
# Destino: Drive do Rodrigo, Youtube/<nome do canal>/<NNN-slug>/ via rclone (remote "gdrive").
# Só copia (nunca apaga nada no Drive). Autorização do rclone: ver BLOQUEIO-drive.md.
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
slug="${1:?canal_slug}"; item="${2:?pasta_do_video ou identidade}"
raiz="$(cd "$(dirname "$0")/.." && pwd)"
canal="$raiz/canais/$slug"
nome="$(sed -n 's/^nome:[[:space:]]*\([^#]*[^# ]\).*/\1/p' "$canal/canal.yaml" | head -1)"
[ -n "$nome" ] || { echo "sem 'nome:' em $canal/canal.yaml" >&2; exit 1; }
if [ "$item" = identidade ]; then src="$canal/identidade"; else src="$canal/videos/$item/entrega"; fi
[ -d "$src" ] || { echo "não existe: $src" >&2; exit 1; }
if ! rclone listremotes | grep -qx 'gdrive:'; then
  echo "remote rclone 'gdrive' não configurado: veja BLOQUEIO-drive.md (autorização do Rodrigo)" >&2; exit 2
fi
# Endereça a pasta do canal pelo ID (nomes com aspas, como "Come Again?", não funcionam por caminho no rclone).
# Falha ao listar = aborta (nunca cria pasta nem sobe). ID vazio = pasta do canal não existe: caminho normal (cria).
nome="${nome%\"}"; nome="${nome#\"}"
raiz="$(python3 "$(dirname "$0")/rotinas/entrega_drive.py" --raiz-id "$slug" "$([ "$item" = identidade ] || echo "$item")")" \
  || { echo "ERRO: não consegui listar gdrive:Youtube (nada foi enviado)" >&2; exit 4; }
if [ -n "$raiz" ]; then dest="gdrive:$item"; rflags=(--drive-root-folder-id "$raiz"); else dest="gdrive:Youtube/$nome/$item"; rflags=(); fi
# Drive quase cheio (13/11/2026): só sobe se couber com folga de 300 MB.
precisa=$(du -sb --exclude='base' --exclude='fontes' --exclude='tools' "$src" | cut -f1)
livre=$(rclone about gdrive: --json 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin).get("free",0))' 2>/dev/null || true)
[ -n "$livre" ] || { echo "ERRO: não consegui ler o espaço livre do Drive (rclone about falhou). Nada foi enviado." >&2; exit 4; }
margem=$((300*1024*1024))
if [ "$livre" -lt $((precisa + margem)) ]; then
  echo "SEM ESPAÇO NO DRIVE: precisa $((precisa/1048576)) MB + 300 MB de folga, livre $(( ${livre:-0}/1048576 )) MB. Nada foi enviado." >&2; exit 3
fi
echo "Drive: livre $((livre/1048576)) MB, envio $((precisa/1048576)) MB"
echo "$src -> $dest"
rclone copy "$src" "$dest" "${rflags[@]}" --exclude 'base/**' --exclude 'fontes/**' --exclude 'tools/**' \
  --drive-chunk-size 64M --transfers 2 --progress --stats-one-line
rclone lsl "$dest" "${rflags[@]}" | head -50
