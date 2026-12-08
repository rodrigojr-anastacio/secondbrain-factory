# ETAPA2-PENDENTE · dossie-es 023 Provenzano (id 78) · 07/12/2026

Codex sem cota de imagem até **07/12 22:30** (CODEX_AGUARDAR, código 4). Não usei fallback pago nem placeholder.

## Feito
- Voz Fish s2.1-pro por frase: 67 blocos, US$ 0,149 (respellings em `tools/gera_blocos_voz.py` → `blocos-voz.json`). Whisper por bloco: média 95,9%; 17 blocos < 93%, todos só grafia de nome italiano (Liggio, Riina, Giuffrè, Mezzojuso…): conferir de ouvido, não regerar. N014 "acribillan a balazos" saiu "acribilla navalazos" no Whisper (conferir de ouvido).
- Pasta montada a partir do 022 (tools/, src/, package.json, node_modules symlink). Falta trocar textos fixos (`Video.jsx` placa "Nº 023", `labels.jsx`, `Thumbnail.jsx` só A e C).
- Imagens: 144 de 195 prontas (I001–I143 + 1 extra), todas Codex.

## Faltando (52)
I144–I193, thumb-A, thumb-C. Retomar com o mesmo comando:
`TMPDIR=$HOME/cache/tmp tools/.venv/bin/python tools/img_codex.py dossie-es canais/dossie-es/videos/023-provenzano/cenas.json canais/dossie-es/videos/023-provenzano/imagens --video 78 --prazo-min 9`

## Depois das imagens
checa_imagens.py → build.py → pré-QA → render Runpod → QA → thumbs A e C → pacote (2 pares A/C) → `entrega/`. Teto US$ 12 (gasto até aqui ~0,15).
